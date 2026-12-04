
def verify_evidence(news_analysis, ml_result, fact_check_result):
    """
    Evidence Verification Agent:
    Evaluates news analysis, ML prediction,
    and published fact-check evidence.
    """

    claims = news_analysis.get("claims", [])

    prediction = ml_result.get("prediction", "UNKNOWN")
    confidence = ml_result.get("confidence", 0)

    fact_check = fact_check_result.get(
        "fact_check_result", {}
    )

    status = fact_check.get("status", "UNKNOWN")
    reviews = fact_check.get("reviews", [])

    supporting_evidence = []
    contradictory_evidence = []
    limitations = []

    # Examine published fact-check results.
    for review in reviews:
        rating = str(review.get("rating", "")).lower()
        relevance = review.get("relevance", "")

        evidence = {
            "publisher": review.get("publisher", "Unknown"),
            "claim": review.get("claim", ""),
            "rating": review.get("rating", ""),
            "url": review.get("url", "")
        }

        if relevance == "RELEVANT MATCH":
            if any(word in rating for word in [
                "false", "fake", "incorrect", "misleading"
            ]):
                contradictory_evidence.append(evidence)

            elif any(word in rating for word in [
                "true", "correct", "accurate"
            ]):
                supporting_evidence.append(evidence)

            else:
                limitations.append(
                    "A relevant fact-check was found, "
                    "but its rating needs manual interpretation."
                )

        else:
            limitations.append(
                "Some published fact-checks are related, "
                "but do not directly verify the submitted claims."
            )

    # Explain limitations.
    if not reviews:
        limitations.append(
            "No matching published fact-check was found. "
            "This does not establish that the news is true."
        )

    if confidence >= 90:
        limitations.append(
            "The ML model has high confidence, but model "
            "confidence is not proof of factual accuracy."
        )

    if not claims:
        limitations.append(
            "No factual claims were extracted for verification."
        )

    # Produce a cautious evidence assessment.
    if contradictory_evidence and supporting_evidence:
        assessment = "CONFLICTING EVIDENCE"

    elif contradictory_evidence:
        assessment = "EVIDENCE AGAINST CLAIMS FOUND"

    elif supporting_evidence:
        assessment = "SUPPORTING EVIDENCE FOUND"

    else:
        assessment = "INSUFFICIENT EVIDENCE"

    return {
        "assessment": assessment,
        "claims_examined": claims,
        "ml_prediction": prediction,
        "ml_confidence": confidence,
        "fact_check_status": status,
        "supporting_evidence": supporting_evidence,
        "contradictory_evidence": contradictory_evidence,
        "limitations": limitations,
        "final_note": (
            "This assessment is based on available evidence. "
            "It is not a guarantee that the news is true or false."
        )
    }
