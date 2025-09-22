import os, requests
HF_API = os.getenv('HF_API')

def get_competitor_metrics(website=None):
    dom = website or 'competitor.example.com'
    return {
        'website': dom,
        'estimated_cpc': 1.23,
        'estimated_monthly_clicks': 1200,
        'estimated_impressions': 45000,
        'top_keywords': ['best protein powder', 'buy protein powder online', 'whey protein isolate']
    }

def generate_ad_copy(body):
    keywords = body.get('keywords', [])[:6]
    prompt = body.get('prompt') or ('Generate 3 ad headlines and descriptions for: ' + ', '.join(keywords))
    if HF_API:
        try:
            url = 'https://api-inference.huggingface.co/models/gpt2'
            headers = {'Authorization': f'Bearer {HF_API}'}
            payload = {'inputs': prompt, 'parameters': {'max_new_tokens': 120}}
            r = requests.post(url, headers=headers, json=payload, timeout=10)
            if r.ok:
                js = r.json()
                if isinstance(js, list) and js and 'generated_text' in js[0]:
                    return {'ad_copy': js[0]['generated_text']}
                return {'ad_copy': str(js)}
        except Exception as e:
            return {'ad_copy': 'HF error', 'error': str(e)}
    ad_copy = [{'headline': f'Buy {k.title()} Now', 'description': f'Great price on {k}.'} for k in keywords]
    return {'ad_copy': ad_copy}
