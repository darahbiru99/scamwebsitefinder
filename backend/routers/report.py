from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from database import get_db
import models
import io
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors

router = APIRouter(prefix="/report", tags=["Report"])

@router.get("/{evidence_id}")
def generate_report(evidence_id: int, db: Session = Depends(get_db)):
    e = db.query(models.Evidence).filter(models.Evidence.id == evidence_id).first()
    if not e:
        raise HTTPException(status_code=404, detail="Evidence not found")

    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Immigration Forensic Intelligence Report (IFWIS)")
    
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 80, "Case Summary")
    c.setFont("Helvetica", 10)
    c.drawString(50, height - 100, f"Evidence ID:    #{e.id}")
    c.drawString(50, height - 115, f"Domain:         {e.domain}")
    c.drawString(50, height - 130, f"Target URL:     {e.url}")
    c.drawString(50, height - 145, f"Date Acquired:  {e.timestamp.isoformat()}")
    
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 175, "Risk Analysis & Metrics")
    c.setFont("Helvetica", 10)
    
    # Risk Level
    if e.risk_level == "High":
        c.setFillColor(colors.red)
    elif e.risk_level == "Medium":
        c.setFillColor(colors.orange)
    else:
        c.setFillColor(colors.green)
        
    c.drawString(50, height - 195, f"Risk Level:     {e.risk_level} (Score: {e.risk_score}/100)")
    c.setFillColor(colors.black)
    
    c.drawString(50, height - 210, f"Risk Flags:     {e.risk_flags}")
    c.drawString(50, height - 225, f"Resolved IP:    {e.ip_address}")
    
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 255, "Evidence Immutable Hash (SHA-256)")
    c.setFont("Courier", 9)
    c.drawString(50, height - 275, e.sha256_hash or "N/A")
    
    c.setFont("Helvetica", 10)
    c.setFillColor(colors.darkblue)
    c.drawString(50, height - 305, "Visual capture saved to local repository.")
    c.setFillColor(colors.black)
    
    # Footer Disclaimer
    c.setFont("Helvetica-Oblique", 9)
    c.drawString(50, 50, "Aplikasi ini digunakan untuk analisis awal dan investigasi digital forensik.")
    c.drawString(50, 35, "Hasil harus diverifikasi sebelum digunakan dalam proses hukum.")
    
    c.save()
    buffer.seek(0)
    
    # Audit trail
    audit = models.AuditLog(
        user_id="investigator", 
        action_type="GENERATE_REPORT", 
        details=f"Exported PDF for Evidence #{e.id}"
    )
    db.add(audit)
    db.commit()

    return Response(content=buffer.getvalue(), media_type="application/pdf", headers={
        "Content-Disposition": f"attachment; filename=IFWIS_Report_{e.domain.replace('.', '_')}.pdf"
    })
