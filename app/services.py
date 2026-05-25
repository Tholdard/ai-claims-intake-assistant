import re


def detect_claim_type(text: str) -> str:
    lower_text = text.lower()

    if any(word in lower_text for word in ["roof", "storm", "water", "leak", "flood", "ceiling"]):
        return "property"
    if any(word in lower_text for word in ["car", "vehicle", "collision", "rear-ended", "accident", "bumper"]):
        return "auto"
    if any(word in lower_text for word in ["injury", "slip", "fall", "liability", "hospital"]):
        return "liability"
    return "general"


def detect_urgency(text: str) -> str:
    lower_text = text.lower()

    if any(word in lower_text for word in ["hospital", "injury", "fire", "severe", "emergency"]):
        return "high"
    if any(word in lower_text for word in ["water", "roof", "accident", "damage", "leak"]):
        return "medium"
    return "low"


def detect_missing_fields(text: str) -> list[str]:
    lower_text = text.lower()
    missing = []

    has_numeric_date = re.search(r"\b\d{1,2}/\d{1,2}/\d{2,4}\b", text)
    has_written_month = any(
        month in lower_text
        for month in [
            "january", "february", "march", "april", "may", "june",
            "july", "august", "september", "october", "november", "december"
        ]
    )
    if not has_numeric_date and not has_written_month:
        missing.append("incident_date")

    if "policy" not in lower_text:
        missing.append("policy_number")

    if "address" not in lower_text and "location" not in lower_text and "intersection" not in lower_text:
        missing.append("location")

    if not any(word in lower_text for word in ["damage", "leak", "injury", "collision", "crack", "water"]):
        missing.append("damage_description")

    return missing


def generate_summary(text: str, claim_type: str) -> str:
    cleaned = " ".join(text.strip().split())
    if len(cleaned) > 140:
        cleaned = cleaned[:140] + "..."
    return f"{claim_type.title()} claim submitted: {cleaned}"


def analyze_claim_text(text: str) -> dict:
    claim_type = detect_claim_type(text)
    urgency = detect_urgency(text)
    missing_fields = detect_missing_fields(text)
    summary = generate_summary(text, claim_type)

    return {
        "summary": summary,
        "claim_type": claim_type,
        "urgency": urgency,
        "missing_fields": missing_fields,
    }