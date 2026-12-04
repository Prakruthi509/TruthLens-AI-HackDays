
from agents.evidence_verification_agent import verify_evidence

# Sample output from News Analysis Agent
news_analysis = {
    "summary": "A new butterfly species was discovered in a protected forest.",
    "claims": [
        "Researchers discovered a new butterfly species.",
        "The discovery took place in a protected forest."
    ],
    "entities": {
        "people": [],
        "organizations": [],
        "locations": [],
        "dates": []
    },
    "verification_questions": [
        "Which protected forest was involved?"
    ]
}

# Sample output from ML Detection Agent
ml_result = {
    "prediction": "REAL NEWS",
    "confidence": 97.23,
    "method": "Calibrated SGD + TF-IDF"
}

# Sample output from Fact-Checking Agent
fact_check_result = {
    "fact_check_result": {
        "status": "NO_RELEVANT_MATCH",
        "message": "No matching fact-check found.",
        "reviews": []
    },
    "source": "Google Fact Check Tools API"
}

try:
    result = verify_evidence(
        news_analysis,
        ml_result,
        fact_check_result
    )

    print("\nEVIDENCE VERIFICATION AGENT RESULT")
    print("=" * 50)

    for key, value in result.items():
        print(f"\n{key}: {value}")

except Exception as error:
    print("Evidence Verification Agent test failed:")
    print(error)
