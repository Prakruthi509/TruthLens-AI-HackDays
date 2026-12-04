
from datetime import datetime


def generate_investigation_report(
    news_analysis,
    ml_result,
    fact_check_result,
    evidence_result
):
    """
    TruthLens AI - Report Generation Agent

    Combines outputs from all six agents into
    one structured investigation report.
    """

    # --------------------------------------------------
    # EXTRACT PRIMARY SOURCE ANALYSIS
    # --------------------------------------------------

    primary_source = evidence_result.get(
        "primary_source_analysis",
        {}
    )

    if not isinstance(primary_source, dict):
        primary_source = {}

    # --------------------------------------------------
    # EXTRACT FACT CHECK RESULTS
    # --------------------------------------------------

    fact_check = fact_check_result.get(
        "fact_check_result",
        {}
    )

    if not isinstance(fact_check, dict):
        fact_check = {}

    # --------------------------------------------------
    # EXTRACT EVIDENCE INFORMATION
    # --------------------------------------------------

    limitations = evidence_result.get(
        "limitations",
        []
    )

    if not isinstance(limitations, list):
        limitations = [str(limitations)]

    # --------------------------------------------------
    # GENERATE FINAL REPORT
    # --------------------------------------------------

    report = {

        "report_title": (
            "TruthLens AI - News Investigation Report"
        ),

        "generated_at": datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        ),

        # ----------------------------------------------
        # NEWS ANALYSIS
        # ----------------------------------------------

        "news_summary": news_analysis.get(
            "summary",
            "Summary unavailable"
        ),

        "extracted_claims": news_analysis.get(
            "claims",
            []
        ),

        "identified_entities": news_analysis.get(
            "entities",
            {}
        ),

        # ----------------------------------------------
        # MACHINE LEARNING RESULT
        # ----------------------------------------------

        "ml_analysis": {

            "prediction": ml_result.get(
                "prediction",
                "UNKNOWN"
            ),

            "confidence": ml_result.get(
                "confidence",
                0
            ),

            "method": ml_result.get(
                "method",
                "Unknown"
            ),

            "disclaimer": (
                "ML confidence represents the model's "
                "prediction confidence. It is not proof "
                "of factual accuracy."
            )
        },

        # ----------------------------------------------
        # INTERNET FACT CHECKING
        # ----------------------------------------------

        "fact_check_results": fact_check,

        # ----------------------------------------------
        # PRIMARY SOURCE ANALYSIS
        # ----------------------------------------------

        "primary_source_analysis": {

            "status": primary_source.get(
                "status",
                "UNAVAILABLE"
            ),

            "message": primary_source.get(
                "message",
                "Primary-source analysis unavailable."
            ),

            "analysis": primary_source.get(
                "analysis",
                ""
            ),

            "sources": primary_source.get(
                "sources",
                []
            ),

            "external_search_performed": primary_source.get(
                "external_search_performed",
                False
            ),

            "model": primary_source.get(
                "model",
                "Unknown"
            ),

            "disclaimer": (
                "AI-generated preliminary analysis is not "
                "independent verification. Check original "
                "sources before accepting a claim."
            )
        },

        # ----------------------------------------------
        # EVIDENCE VERIFICATION
        # ----------------------------------------------

        "evidence_assessment": evidence_result.get(
            "assessment",
            "NOT AVAILABLE"
        ),

        "supporting_evidence": evidence_result.get(
            "supporting_evidence",
            []
        ),

        "contradictory_evidence": evidence_result.get(
            "contradictory_evidence",
            []
        ),

        # ----------------------------------------------
        # LIMITATIONS
        # ----------------------------------------------

        "limitations": limitations,

        # ----------------------------------------------
        # FINAL ASSESSMENT
        # ----------------------------------------------

        "final_note": evidence_result.get(
            "final_note",
            "Further independent verification is recommended."
        )
    }

    return report
