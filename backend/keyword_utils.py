import json
from typing import List, Dict, Any, Tuple
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

SAMPLE_KEYFILE = "sample_keywords.json"
DEFAULT_MIN_VOLUME = 500
DEFAULT_CONV_RATE = 0.02

def load_sample_keywords(path: str = SAMPLE_KEYFILE) -> List[Dict[str, Any]]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def consolidate_and_filter(keywords: List[Dict[str, Any]], min_volume: int = DEFAULT_MIN_VOLUME) -> List[Dict[str, Any]]:
    df = pd.DataFrame(keywords)
    df = df.drop_duplicates(subset=["keyword"])
    df = df[df["avg_monthly_searches"] >= min_volume]
    df = df.sort_values(by="avg_monthly_searches", ascending=False)
    return df.to_dict("records")

def cluster_keywords(keywords: List[Dict[str, Any]], n_clusters: int = 4) -> Tuple[List[int], List[str]]:
    texts = [k["keyword"] for k in keywords]
    if len(texts) == 0:
        return [], []
    vec = TfidfVectorizer(ngram_range=(1,2), stop_words="english")
    X = vec.fit_transform(texts)
    n_clusters = min(n_clusters, len(texts))
    if n_clusters <= 0:
        return [0]*len(texts), texts
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init="auto")
    labels = kmeans.fit_predict(X)
    return labels.tolist(), texts

def build_ad_groups(keywords: List[Dict[str, Any]], labels: List[int]) -> List[Dict[str, Any]]:
    df = pd.DataFrame(keywords)
    df["label"] = labels
    ad_groups = []
    for label in sorted(df["label"].unique()):
        group = df[df["label"] == label]
        name = group.iloc[0]["keyword"].split()[0].capitalize() + " Group"
        kw_list = group["keyword"].tolist()
        suggested_match_types = ["Exact", "Phrase", "Broad"]
        suggested_cpc_low = float(group["top_of_page_bid_low"].mean())
        suggested_cpc_high = float(group["top_of_page_bid_high"].mean())
        ad_groups.append({
            "name": name,
            "keywords": kw_list,
            "suggested_match_types": suggested_match_types,
            "suggested_cpc_low": round(suggested_cpc_low, 2),
            "suggested_cpc_high": round(suggested_cpc_high, 2)
        })
    return ad_groups

def build_pmax_themes(keywords: List[Dict[str, Any]], labels: List[int]) -> List[Dict[str, Any]]:
    df = pd.DataFrame(keywords)
    df["label"] = labels
    themes = []
    for label in sorted(df["label"].unique()):
        group = df[df["label"] == label]
        candidate = " / ".join([w for w in " ".join(group["keyword"].tolist()).split()[:3]])
        sample_keywords = group["keyword"].tolist()[:6]
        themes.append({"theme_name": candidate.title(), "sample_keywords": sample_keywords})
    return themes

def compute_shopping_bids(shopping_budget: float, keywords: List[Dict[str, Any]], conv_rate: float = DEFAULT_CONV_RATE) -> List[Dict[str, Any]]:
    bids = []
    if len(keywords) == 0:
        return bids
    total_volume = sum(k["avg_monthly_searches"] for k in keywords)
    for k in keywords:
        share = k["avg_monthly_searches"] / total_volume if total_volume > 0 else 1/len(keywords)
        allocated_budget = shopping_budget * share
        avg_top_bid = (k["top_of_page_bid_low"] + k["top_of_page_bid_high"]) / 2.0
        estimated_cpa = max(1.0, avg_top_bid * 3.0)
        est_conversions = allocated_budget / estimated_cpa if estimated_cpa > 0 else 0
        target_cpc = estimated_cpa * conv_rate
        bids.append({
            "product": k["keyword"],
            "suggested_cpc_low": round(k["top_of_page_bid_low"], 2),
            "suggested_cpc_high": round(max(k["top_of_page_bid_high"], target_cpc), 2),
            "reason": f"Allocated ${round(allocated_budget,2)}; est conversions {round(est_conversions,2)}; baseline CPC from top-of-page bids."
        })
    bids = sorted(bids, key=lambda x: -x["suggested_cpc_high"])
    return bids
