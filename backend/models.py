from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base
import datetime

class SearchResult(Base):
    __tablename__ = "search_results"

    id = Column(Integer, primary_key=True, index=True)
    query = Column(String, index=True)
    title = Column(String)
    url = Column(String, unique=True, index=True)
    description = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class Evidence(Base):
    __tablename__ = "evidences"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, index=True)
    domain = Column(String, index=True)
    
    # Forensic Metadata
    ip_address = Column(String, nullable=True)
    geolocation = Column(String, nullable=True)
    dns_records = Column(Text, nullable=True) # JSON string
    whois_info = Column(Text, nullable=True) # JSON string
    ssl_info = Column(Text, nullable=True) # JSON string
    http_headers = Column(Text, nullable=True) # JSON string
    html_source = Column(Text, nullable=True)
    
    # Files & Hashes
    screenshot_path = Column(String, nullable=True)
    sha256_hash = Column(String, nullable=True)
    
    # Risk
    risk_score = Column(Integer, default=0)
    risk_level = Column(String, default="Low") # Low, Medium, High
    risk_flags = Column(Text, nullable=True) # JSON array string of flags
    
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True) # e.g. "admin"
    action_type = Column(String, index=True) # "SEARCH", "ACQUIRE_EVIDENCE", "GENERATE_REPORT"
    details = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
