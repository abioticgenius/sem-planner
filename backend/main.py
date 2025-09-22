from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import keyword_utils, export_utils, competitor_utils, sem_utils
from fastapi.responses import FileResponse, JSONResponse

app = FastAPI(title="SEM Planner Complete")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class GeneratePayload(BaseModel):
    brand_url: str
    competitor_url: Optional[str] = None
    locations: List[str]
    shopping_budget: float
    search_budget: float
    pmax_budget: float
    use_real_keyword_api: Optional[bool] = False

class AdCopyRequest(BaseModel):
    keywords: List[str]
    prompt: Optional[str] = None

@app.post("/api/generate")
def generate(payload: GeneratePayload):
    all_keywords = keyword_utils.load_sample_keywords()
    filtered = keyword_utils.consolidate_and_filter(all_keywords, min_volume=500)
    labels, _ = keyword_utils.cluster_keywords(filtered, n_clusters=4)
    ad_groups = keyword_utils.build_ad_groups(filtered, labels)
    pmax = keyword_utils.build_pmax_themes(filtered, labels)
    shopping = keyword_utils.compute_shopping_bids(payload.shopping_budget, filtered)
    analytics = sem_utils.compute_basic_metrics(filtered, payload.dict())
    return {
        "master_keyword_list": filtered,
        "ad_groups": ad_groups,
        "pmax_themes": pmax,
        "shopping_bids": shopping,
        "analytics": analytics
    }

@app.post("/api/export")
def export_plan(body: dict):
    out_zip = export_utils.export_all(body)
    return FileResponse(out_zip, media_type="application/zip", filename=out_zip.split("/")[-1])

@app.post("/api/adcopy")
def adcopy(req: AdCopyRequest):
    result = competitor_utils.generate_ad_copy({"keywords": req.keywords, "prompt": req.prompt})
    return JSONResponse(content=result)

@app.get("/api/competitor")
def competitor(website: Optional[str] = None):
    data = competitor_utils.get_competitor_metrics(website)
    return JSONResponse(content=data)

@app.get("/api/health")
def health():
    return {"status": "ok"}
