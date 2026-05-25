from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, SessionLocal, engine
from app.models import ClaimAnalysis
from app.schemas import ClaimRequest, ClaimResponse
from app.services import analyze_claim_text

app = FastAPI(title="AI Claims Intake Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)


@app.get("/")
def read_root():
    return {"message": "AI Claims Intake Assistant API is running"}


@app.post("/analyze", response_model=ClaimResponse)
def analyze_claim(request: ClaimRequest):
    result = analyze_claim_text(request.claim_text)

    db = SessionLocal()
    try:
        record = ClaimAnalysis(
            claim_text=request.claim_text,
            summary=result["summary"],
            claim_type=result["claim_type"],
            urgency=result["urgency"],
            missing_fields=",".join(result["missing_fields"])
        )
        db.add(record)
        db.commit()
    finally:
        db.close()

    return ClaimResponse(**result)


@app.get("/claims")
def get_claims():
    db = SessionLocal()
    try:
        records = db.query(ClaimAnalysis).all()
        return [
            {
                "id": record.id,
                "claim_text": record.claim_text,
                "summary": record.summary,
                "claim_type": record.claim_type,
                "urgency": record.urgency,
                "missing_fields": record.missing_fields.split(",") if record.missing_fields else [],
                "created_at": record.created_at,
            }
            for record in records
        ]
    finally:
        db.close()