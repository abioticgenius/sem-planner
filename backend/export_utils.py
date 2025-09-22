import os, tempfile
import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from zipfile import ZipFile

def export_all(body: dict):
    base = tempfile.mkdtemp(prefix="sem_exports_")
    df = pd.DataFrame(body.get('master_keyword_list', []))
    csv_path = os.path.join(base, 'master_keywords.csv')
    df.to_csv(csv_path, index=False)
    adg = body.get('ad_groups', [])
    adg_path = os.path.join(base, 'ad_groups.xlsx')
    pd.DataFrame([{'group':g['name'], 'keywords': ', '.join(g['keywords']), 'cpc_low': g['suggested_cpc_low'], 'cpc_high': g['suggested_cpc_high']} for g in adg]).to_excel(adg_path, index=False)
    pdf_path = os.path.join(base, 'summary.pdf')
    c = canvas.Canvas(pdf_path, pagesize=letter)
    c.setFont('Helvetica-Bold', 14)
    c.drawString(40, 750, 'SEM Planner - Summary')
    y = 720
    c.setFont('Helvetica', 10)
    c.drawString(40, y, f"Total keywords: {len(df)}"); y -= 20
    c.drawString(40, y, f"Total ad groups: {len(adg)}"); y -= 30
    for g in adg:
        c.drawString(40, y, f"Group: {g['name']} - {len(g['keywords'])} keywords")
        y -= 14
        if y < 60:
            c.showPage()
            y = 750
    c.save()
    zip_path = os.path.join(base, 'sem_exports.zip')
    with ZipFile(zip_path, 'w') as zf:
        zf.write(csv_path, os.path.basename(csv_path))
        zf.write(adg_path, os.path.basename(adg_path))
        zf.write(pdf_path, os.path.basename(pdf_path))
    return zip_path
