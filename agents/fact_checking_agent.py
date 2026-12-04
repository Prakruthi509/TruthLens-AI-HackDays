
from fact_check import search_fact_checks


def run_fact_checking_agent(headline, article, news_analysis=None):
    """
    Fact-Checking Agent:
    Searches published fact-checks using the headline
    and individual claims extracted by the News Analysis Agent.
    """

    if not headline or not headline.strip():
        raise ValueError("News headline cannot be empty.")

    if not article or not article.strip():
        raise ValueError("News article cannot be empty.")

    # Start with the headline as the first search query.
    search_queries = [headline.strip()]

    # Add factual claims extracted by the News Analysis Agent.
    if news_analysis:
        claims = news_analysis.get("claims", [])

        for claim in claims:
            if isinstance(claim, str) and claim.strip():
                search_queries.append(claim.strip())

    # Remove duplicate search queries.
    search_queries = list(dict.fromkeys(search_queries))

    all_reviews = []
    seen_reviews = set()
    successful_searches = 0
    failed_searches = []

    # Search each query using the existing Google API function.
    for query in search_queries:

        print(f"\nSearching fact-checks for: {query}")

        try:
            result = search_fact_checks(
                query=query,
                max_results=5
            )

            if not isinstance(result, dict):
                failed_searches.append(query)
                continue

            status = result.get("status", "UNKNOWN")

            if status == "ERROR":
                failed_searches.append(query)
                continue

            successful_searches += 1

            reviews = result.get("reviews", [])

            for review in reviews:

                # Avoid adding the same review multiple times.
                review_url = review.get("url", "")

                unique_key = (
                    review_url if review_url
                    else (
                        review.get("publisher", "")
                        + review.get("claim", "")
                    )
                )

                if unique_key in seen_reviews:
                    continue

                seen_reviews.add(unique_key)

                # Record which claim produced this result.
                review_copy = review.copy()
                review_copy["matched_query"] = query

                all_reviews.append(review_copy)

        except Exception as error:
            print("Search error:", str(error))
            failed_searches.append(query)

    # Sort all collected reviews by relevance.
    all_reviews.sort(
        key=lambda item: item.get("relevance_score", 0),
        reverse=True
    )

    # Determine the overall fact-check status.
    if any(
        review.get("relevance") == "RELEVANT MATCH"
        for review in all_reviews
    ):
        overall_status = "RELEVANT_MATCH_FOUND"

        message = (
            "Potentially relevant published fact-checks were found. "
            "Read the original reviews before drawing a conclusion."
        )

    elif all_reviews:
        overall_status = "RELATED_MATCH_FOUND"

        message = (
            "Related fact-checks were found, but they may not "
            "directly verify the submitted claims."
        )

    elif successful_searches > 0:
        overall_status = "NO_RELEVANT_MATCH"

        message = (
            "No sufficiently matching published fact-check was found. "
            "This does not mean the news is true."
        )

    else:
        overall_status = "ERROR"

        message = (
            "Fact-check searches could not be completed. "
            "Check API availability and network connectivity."
        )

    # Return a structured result for the other agents.
    return {
        "fact_check_result": {
            "status": overall_status,
            "message": message,
            "reviews": all_reviews,
            "total_searches": len(search_queries),
            "successful_searches": successful_searches,
            "failed_searches": failed_searches
        },
        "source": "Google Fact Check Tools API",
        "search_queries": search_queries
    }
