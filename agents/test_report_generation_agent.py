
from agents.report_generation_agent import generate_investigation_report

news_analysis = {
    "summary": "Researchers discovered a new butterfly species in a protected forest.",
    "claims": [
        "Researchers discovered a new butterfly species.",
        "The discovery took place in a protected forest."
    ],
    "entities": {
        "people": [],
        "organizations": [],
        "locations": [],
        "dates": []
    }
}

ml_result = {
    "prediction": "REAL NEWS",
    "confidence": 97.23,
    "method": "Calibrated SGD + TF-IDF"
}

fact_check_result = {
    "fact_check_result": {
        "status": "NO_RELEVANT_MATCH",
        "message": "No matching published fact-check found.",
        "reviews": []
    },
    "source": "Google Fact Check Tools API"
}

evidence_result = {
    "assessment": "INSUFFICIENT EVIDENCE",
    "supporting_evidence": [],
    "contradictory_evidence": [],
    "limitations": [
        "No matching published fact-check was found.",
        "ML confidence is not proof of factual accuracy."
    ],
    "final_note": (
        "This assessment is based on available evidence. "
        "It is not a guarantee that the news is true or false."
    )
}

try:
    report = generate_investigation_report(
        news_analysis,
        ml_result,
        fact_check_result,
        evidence_result
    )

    print("\nTRUTHLENS AI INVESTIGATION REPORT")
    print("=" * 50)

    for section, content in report.items():
        print(f"\n{section.upper()}:")
        print(content)

except Exception as error:
    print("Report Generation Agent test failed:")
    print(error)
