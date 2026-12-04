
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents.news_analysis_agent import analyze_news
from agents.ml_detection_agent import detect_news
from agents.fact_checking_agent import run_fact_checking_agent
from agents.primary_source_agent import verify_primary_sources
from agents.evidence_verification_agent import verify_evidence
from agents.report_generation_agent import generate_investigation_report


# ==================================================
# SHARED INVESTIGATION STATE
# ==================================================

class InvestigationState(TypedDict, total=False):

    headline: str
    article: str

    news_analysis: dict
    ml_result: dict
    fact_check_result: dict
    primary_source_result: dict
    evidence_result: dict
    final_report: dict


# ==================================================
# AGENT 1: NEWS ANALYSIS
# ==================================================

def news_analysis_node(state: InvestigationState):

    print("\n[1/6] News Analysis Agent is working...")

    result = analyze_news(
        state["headline"],
        state["article"]
    )

    return {
        "news_analysis": result
    }


# ==================================================
# AGENT 2: MACHINE LEARNING DETECTION
# ==================================================

def ml_detection_node(state: InvestigationState):

    print("\n[2/6] ML Detection Agent is working...")

    result = detect_news(
        state["headline"],
        state["article"]
    )

    return {
        "ml_result": result
    }


# ==================================================
# AGENT 3: FACT CHECKING
# ==================================================

def fact_checking_node(state: InvestigationState):

    print("\n[3/6] Fact-Checking Agent is working...")

    result = run_fact_checking_agent(
        headline=state["headline"],
        article=state["article"],
        news_analysis=state["news_analysis"]
    )

    return {
        "fact_check_result": result
    }


# ==================================================
# AGENT 4: PRIMARY SOURCE ANALYSIS
# ==================================================

def primary_source_node(state: InvestigationState):

    print("\n[4/6] Primary Source Analysis Agent is working...")

    news_analysis = state.get("news_analysis", {})

    claims = news_analysis.get("claims", [])

    try:

        result = verify_primary_sources(
            headline=state["headline"],
            claims=claims
        )

    except Exception as error:

        print("Primary source analysis error:", error)

        result = {
            "status": "ERROR",
            "message": (
                "Primary source analysis could not be completed."
            ),
            "analysis": "",
            "sources": [],
            "external_search_performed": False,
            "error": str(error)
        }

    return {
        "primary_source_result": result
    }


# ==================================================
# AGENT 5: EVIDENCE VERIFICATION
# ==================================================

def evidence_verification_node(state: InvestigationState):

    print("\n[5/6] Evidence Verification Agent is working...")

    evidence_result = verify_evidence(
        state["news_analysis"],
        state["ml_result"],
        state["fact_check_result"]
    )

    primary_result = state.get(
        "primary_source_result",
        {}
    )

    # Attach preliminary AI analysis separately.
    # It is NOT independent evidence.

    evidence_result["primary_source_analysis"] = {
        "status": primary_result.get(
            "status",
            "UNAVAILABLE"
        ),
        "message": primary_result.get(
            "message",
            "Primary source analysis unavailable."
        ),
        "analysis": primary_result.get(
            "analysis",
            ""
        ),
        "sources": primary_result.get(
            "sources",
            []
        ),
        "external_search_performed": primary_result.get(
            "external_search_performed",
            False
        )
    }

    limitations = evidence_result.get("limitations", [])

    if not isinstance(limitations, list):
        limitations = [str(limitations)]

    limitations.append(
        "The primary-source agent currently provides "
        "preliminary AI analysis only. It does not perform "
        "independent external source verification."
    )

    evidence_result["limitations"] = limitations

    return {
        "evidence_result": evidence_result
    }


# ==================================================
# AGENT 6: REPORT GENERATION
# ==================================================

def report_generation_node(state: InvestigationState):

    print("\n[6/6] Report Generation Agent is working...")

    report = generate_investigation_report(
        state["news_analysis"],
        state["ml_result"],
        state["fact_check_result"],
        state["evidence_result"]
    )

    # Include the primary-source analysis in the report.

    report["primary_source_analysis"] = state.get(
        "primary_source_result",
        {}
    )

    return {
        "final_report": report
    }


# ==================================================
# BUILD LANGGRAPH WORKFLOW
# ==================================================

workflow = StateGraph(InvestigationState)

workflow.add_node(
    "news_analysis",
    news_analysis_node
)

workflow.add_node(
    "ml_detection",
    ml_detection_node
)

workflow.add_node(
    "fact_checking",
    fact_checking_node
)

workflow.add_node(
    "primary_source",
    primary_source_node
)

workflow.add_node(
    "evidence_verification",
    evidence_verification_node
)

workflow.add_node(
    "report_generation",
    report_generation_node
)


# ==================================================
# EXECUTION ORDER
# ==================================================

workflow.add_edge(
    START,
    "news_analysis"
)

workflow.add_edge(
    "news_analysis",
    "ml_detection"
)

workflow.add_edge(
    "ml_detection",
    "fact_checking"
)

workflow.add_edge(
    "fact_checking",
    "primary_source"
)

workflow.add_edge(
    "primary_source",
    "evidence_verification"
)

workflow.add_edge(
    "evidence_verification",
    "report_generation"
)

workflow.add_edge(
    "report_generation",
    END
)


# Compile workflow

investigation_graph = workflow.compile()


# ==================================================
# MAIN FUNCTION
# ==================================================

def investigate_news(headline, article):

    if not headline or not headline.strip():
        raise ValueError(
            "News headline cannot be empty."
        )

    if not article or not article.strip():
        raise ValueError(
            "News article cannot be empty."
        )

    initial_state = {
        "headline": headline.strip(),
        "article": article.strip()
    }

    print("\n" + "=" * 60)
    print("TRUTHLENS - MULTI-AGENT NEWS INVESTIGATION")
    print("=" * 60)

    result = investigation_graph.invoke(
        initial_state
    )

    print("\nInvestigation completed successfully.")

    return result["final_report"]
