def compute_basic_metrics(keywords, payload):
    total_search_volume = sum(k.get('avg_monthly_searches',0) for k in keywords)
    est_clicks = int(payload.get('search_budget',0) * 10)
    est_conversions = int(est_clicks * 0.02)
    est_revenue = est_conversions * 50
    roas = (est_revenue / payload.get('search_budget')) if payload.get('search_budget')>0 else 0
    return {
        'total_search_volume': total_search_volume,
        'estimated_clicks': est_clicks,
        'estimated_conversions': est_conversions,
        'estimated_revenue': est_revenue,
        'roas': round(roas,2)
    }
