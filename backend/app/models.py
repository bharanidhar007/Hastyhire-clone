
from sqlalchemy import Column, Integer, String, ForeignKey, JSON, DateTime, Boolean, Text, func
from .db import Base
from sqlalchemy.orm import relationship
class User(Base):
    __tablename__='users'
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String, default='recruiter')
class Organization(Base):
    __tablename__='organizations'
    id = Column(Integer, primary_key=True)
    name = Column(String)
class Job(Base):
    __tablename__='jobs'
    id = Column(Integer, primary_key=True)
    org_id = Column(Integer, ForeignKey('organizations.id'), nullable=True)
    title = Column(String)
    description = Column(Text)
    skill_tags = Column(JSON)
    org = relationship('Organization')
class Candidate(Base):
    __tablename__='candidates'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, index=True)
    resume_path = Column(String)
    metadata = Column(JSON)
class InterviewSession(Base):
    __tablename__='interview_sessions'
    id = Column(Integer, primary_key=True)
    job_id = Column(Integer, ForeignKey('jobs.id'))
    candidate_id = Column(Integer, ForeignKey('candidates.id'), nullable=True)
    candidate_email = Column(String, nullable=True)
    status = Column(String, default='pending')
    recording_path = Column(String)
    started_at = Column(DateTime, server_default=func.now())
    ended_at = Column(DateTime)
class BillingCustomer(Base):
    __tablename__='billing_customers'
    id = Column(Integer, primary_key=True)
    user_email = Column(String, index=True)
    stripe_customer_id = Column(String, index=True)
    stripe_subscription_id = Column(String, nullable=True)
    plan = Column(String, nullable=True)
    price_id = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
