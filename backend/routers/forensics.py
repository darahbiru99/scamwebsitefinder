from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
import models
import json

from services.forensics import acquire_evidence
from services.risk_engine import calculate_risk_score

router = APIRouter(prefix="/forensics", tags=["Forensics"])

class AcquireRequest(BaseModel):
    url: str

@router.post("/acquire")
def trigger_acquisition(request: AcquireRequest, db: Session = Depends(get_db)):
    # Check if already acquired
    existing = db.query(models.Evidence).filter(models.Evidence.url == request.url).first()
    if existing:
        return {"id": existing.id, "message": "Already acquired", "risk_level": existing.risk_level}

    # Acquire data
    ev_data = acquire_evidence(request.url)
    
    # Calculate Risk
    risk_data = calculate_risk_score(ev_data)

    # Save to DB
    new_evidence = models.Evidence(
        url=ev_data["url"],
        domain=ev_data["domain"],
        ip_address=ev_data.get("ip_address"),
        dns_records=json.dumps(ev_data.get("dns_records", {})),
        whois_info=ev_data.get("whois_info"),
        http_headers=json.dumps(ev_data.get("http_headers", {})),
        html_source=ev_data.get("html_source", ""),
        screenshot_path=ev_data.get("screenshot_path", ""),
        sha256_hash=ev_data.get("sha256_hash", ""),
        risk_score=risk_data["score"],
        risk_level=risk_data["level"],
        risk_flags=json.dumps(risk_data["flags"]),
    )
    
    db.add(new_evidence)
    
    # Log Audit
    audit = models.AuditLog(
        user_id="system", 
        action_type="ACQUIRE_EVIDENCE", 
        details=f"Acquired forensic evidence for {ev_data['domain']}"
    )
    db.add(audit)
    
    db.commit()
    db.refresh(new_evidence)

    return {
        "id": new_evidence.id,
        "message": "Acquisition successful",
        "risk_level": risk_data["level"],
        "risk_score": risk_data["score"]
    }

@router.get("/dashboard")
def get_dashboard(db: Session = Depends(get_db)):
    evidences = db.query(models.Evidence).order_by(models.Evidence.risk_score.desc()).all()
    # Serialize for frontend
    results = []
    for e in evidences:
        results.append({
            "id": e.id,
            "url": e.url,
            "domain": e.domain,
            "risk_score": e.risk_score,
            "risk_level": e.risk_level,
            "risk_flags": json.loads(e.risk_flags) if e.risk_flags else [],
            "timestamp": e.timestamp.isoformat()
        })
    return {"results": results}

@router.get("/detail/{evidence_id}")
def get_detail(evidence_id: int, db: Session = Depends(get_db)):
    e = db.query(models.Evidence).filter(models.Evidence.id == evidence_id).first()
    if not e:
        raise HTTPException(status_code=404, detail="Evidence not found")
        
    return {
        "id": e.id,
        "url": e.url,
        "domain": e.domain,
        "ip_address": e.ip_address,
        "dns_records": json.loads(e.dns_records) if e.dns_records else {},
        "whois_info": e.whois_info,
        "http_headers": json.loads(e.http_headers) if e.http_headers else {},
        "sha256_hash": e.sha256_hash,
        "risk_score": e.risk_score,
        "risk_level": e.risk_level,
        "risk_flags": json.loads(e.risk_flags) if e.risk_flags else [],
        "timestamp": e.timestamp.isoformat()
    }
