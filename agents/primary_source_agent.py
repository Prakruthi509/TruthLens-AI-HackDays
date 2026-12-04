
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-3.5-flash-lite"

client = genai.Client(api_key=API_KEY) if API_KEY else None


# --------------------------------------------------
# PRIMARY SOURCE RESEARCH AGENT
# --------------------------------------------------

def verify_primary_sources(headline, claims):

    if not isinstance(headline, str) or not headline.strip():
        raise ValueError("Headline cannot be empty.")

    if not isinstance(claims, list):
        claims = []

    claims = [
        claim.strip()
        for claim in claims
        if isinstance(claim, str) and claim.strip()
    ]

    if not claims:
        claims = [headline.strip()]

    if client is None:
        return {
            "status": "UNAVAILABLE",
            "message": "Gemini API key is not configured.",
            "analysis": "",
            "sources": [],
            "external_search_performed": False
        }

    claims_text = "\n".join(
        f"{i}. {claim}" for i, claim in enumerate(claims[:5], 1)
    )

    prompt = f"""
You are an evidence-analysis assistant for TruthLens AI.

Headline:
{headline}

Claims:
{claims_text}

Analyze these claims carefully.

For each claim:
1. Explain what evidence would be needed to verify it.
2. Identify which government department, institution,
   scientific organization, or original publisher could
   provide authoritative evidence.
3. Explain what would count as supporting evidence.
4. Explain what would count as contradictory evidence.
5. Identify possible warning signs or missing details.

IMPORTANT:
- You have NOT been given external search results.
- Do not claim that you searched the internet.
- Do not invent official announcements, sources, URLs,
  dates, or facts.
- Do not declare a claim true or false without evidence.
- Clearly explain that this is preliminary analysis,
  not independent verification.

Return a concise, structured report.
"""

    try:

        print("\nStarting preliminary claim analysis...")

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        analysis = response.text or ""

        return {
            "status": "AI_ANALYSIS_ONLY",
            "message": (
                "Preliminary AI analysis completed. "
                "External primary-source search is not available, "
                "so the claims remain independently unverified."
            ),
            "analysis": analysis,
            "sources": [],
            "external_search_performed": False,
            "model": MODEL_NAME
        }

    except Exception as error:

        error_message = str(error)

        if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
            status = "QUOTA_EXCEEDED"
            message = "Gemini API quota exceeded."

        elif "404" in error_message or "NOT_FOUND" in error_message:
            status = "MODEL_UNAVAILABLE"
            message = "The configured Gemini model is unavailable."

        else:
            status = "ERROR"
            message = "Preliminary AI analysis could not be completed."

        return {
            "status": status,
            "message": message,
            "analysis": "",
            "sources": [],
            "external_search_performed": False,
            "model": MODEL_NAME,
            "error": error_message
        }


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    headline = (
        "Government Announces Free Laptops and "
        "₹50,000 Cash for Every College Student in India"
    )

    claims = [
        "The Government of India announced free laptops.",
        "Every college student will receive ₹50,000.",
        "Students must register before December 15, 2026.",
        "Applicants must submit Aadhaar and bank details."
    ]

    print("\n" + "=" * 60)
    print("TRUTHLENS - PRIMARY SOURCE ANALYSIS")
    print("=" * 60)

    result = verify_primary_sources(headline, claims)

    print("\nSTATUS:")
    print(result["status"])

    print("\nMESSAGE:")
    print(result["message"])

    print("\nANALYSIS:")
    print(result["analysis"])

    print("\nSOURCES:")
    print(result["sources"])

    print("\nEXTERNAL SEARCH PERFORMED:")
    print(result["external_search_performed"])

    if result.get("error"):
        print("\nERROR:")
        print(result["error"])

    print("\n" + "=" * 60)
    print("TEST COMPLETED")
    print("=" * 60)
