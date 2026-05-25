from pydantic import BaseModel, field_validator


class ClaimRequest(BaseModel):
    claim_text: str

    @field_validator("claim_text")
    @classmethod
    def validate_claim_text(cls, value: str) -> str:
        if not value or not value.strip():
            raise ValueError("claim_text cannot be empty")
        return value.strip()


class ClaimResponse(BaseModel):
    summary: str
    claim_type: str
    urgency: str
    missing_fields: list[str]