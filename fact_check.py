
import os
import re
import requests
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("GOOGLE_FACT_CHECK_API_KEY")

API_URL = "https://factchecktools.googleapis.com/v1alpha1/claims:search"

STOP_WORDS = {
    "the", "is", "a", "an", "and", "or", "of", "to", "in",
    "on", "for", "with", "by", "from", "at", "as", "it",
    "this", "that", "was", "were", "are", "be", "has", "have",
    "had", "will", "would", "could", "should", "about"
}


def interpret_rating(rating):
    """Convert fact-check ratings into understandable categories."""

    rating = rating.lower()

    if any(word in rating for word in [
        "false", "fake", "incorrect", "misleading", "pants on fire"
    ]):
        return "FALSE / MISLEADING"

    elif any(word in rating for word in [
        "true", "correct", "accurate"
    ]):
        return "TRUE"

    elif any(word in rating for word in [
        "mixed", "partly", "partially"
    ]):
        return "PARTLY TRUE / MIXED"

    elif any(word in rating for word in [
        "unproven", "unverified", "unsupported", "no evidence"
    ]):
        return "UNVERIFIED / UNSUPPORTED"

    return "OTHER / UNCLEAR"


def get_words(text):
    """Extract meaningful words from text."""

    words = re.findall(r"[a-z0-9]+", text.lower())

    return {
        word for word in words
        if word not in STOP_WORDS and len(word) > 1
    }


def calculate_similarity(headline, claim):
    """Calculate Jaccard similarity between two texts."""

    headline_words = get_words(headline)
    claim_words = get_words(claim)

    if not headline_words or not claim_words:
        return 0.0

    intersection = headline_words.intersection(claim_words)
    union = headline_words.union(claim_words)

    return len(intersection) / len(union)


def classify_relevance(score):
    """
    Classify how closely a fact-check result matches
    the submitted headline.

    These are heuristic thresholds, not proof of relevance.
    """

    if score >= 0.70:
        return "RELEVANT MATCH"

    elif score >= 0.25:
        return "RELATED MATCH"

    else:
        return "NOT RELEVANT"


def search_fact_checks(query, max_results=5):

    if not API_KEY:
        return {
            "status": "ERROR",
            "message": "Google Fact Check API key not found in .env file.",
            "reviews": []
        }

    if not query.strip():
        return {
            "status": "ERROR",
            "message": "Please enter a headline to search.",
            "reviews": []
        }

    params = {
        "query": query,
        "key": API_KEY,
        "pageSize": max_results
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        claims = data.get("claims", [])

        reviews = []
        seen = set()

        for claim_data in claims:

            claim_text = claim_data.get("text", "No claim text")

            claimant = claim_data.get("claimant", "Unknown")

            claim_reviews = claim_data.get("claimReview", [])

            for review in claim_reviews:

                publisher = review.get(
                    "publisher", {}
                ).get("name", "Unknown publisher")

                rating = review.get(
                    "textualRating", "No rating available"
                )

                review_title = review.get(
                    "title", "No title available"
                )

                review_url = review.get("url", "")

                review_date = review.get(
                    "reviewDate", "Date unavailable"
                )

                # Compare both the fact-check claim and its title.
                claim_score = calculate_similarity(
                    query, claim_text
                )

                title_score = calculate_similarity(
                    query, review_title
                )

                similarity_score = max(
                    claim_score, title_score
                )

                relevance = classify_relevance(
                    similarity_score
                )

                # Ignore unrelated fact-checks.
                if relevance == "NOT RELEVANT":
                    continue

                # Avoid duplicate results.
                unique_key = (
                    review_url if review_url
                    else publisher + claim_text
                )

                if unique_key in seen:
                    continue

                seen.add(unique_key)

                reviews.append({
                    "claim": claim_text,
                    "claimant": claimant,
                    "publisher": publisher,
                    "rating": rating,
                    "assessment": interpret_rating(rating),
                    "title": review_title,
                    "date": review_date,
                    "url": review_url,
                    "relevance": relevance,
                    "relevance_score": round(
                        similarity_score * 100, 2
                    )
                })

        # Show the closest matches first.
        reviews.sort(
            key=lambda item: item["relevance_score"],
            reverse=True
        )

        if any(
            review["relevance"] == "RELEVANT MATCH"
            for review in reviews
        ):
            status = "RELEVANT_MATCH_FOUND"
            message = (
                "A potentially relevant published fact-check was found. "
                "Read the original review before drawing a conclusion."
            )

        elif reviews:
            status = "RELATED_MATCH_FOUND"
            message = (
                "Related fact-checks were found, but they may not "
                "verify the submitted headline."
            )

        else:
            status = "NO_RELEVANT_MATCH"
            message = (
                "No sufficiently matching published fact-check was found. "
                "This does not mean the news is true."
            )

        return {
            "status": status,
            "message": message,
            "reviews": reviews
        }

    except requests.exceptions.HTTPError as error:
        return {
            "status": "ERROR",
            "message": f"Google API error: {error}",
            "reviews": []
        }

    except requests.exceptions.RequestException as error:
        return {
            "status": "ERROR",
            "message": f"Network error: {error}",
            "reviews": []
        }

    except ValueError:
        return {
            "status": "ERROR",
            "message": "Could not read the API response.",
            "reviews": []
        }


if __name__ == "__main__":

    headline = input("Enter news headline: ").strip()

    result = search_fact_checks(headline)

    print("\nFACT-CHECK RESULTS")
    print("=" * 50)

    print("\nStatus:", result["status"])
    print("Message:", result["message"])

    if result["reviews"]:

        for index, review in enumerate(
            result["reviews"], start=1
        ):

            print(f"\n--- Review {index} ---")
            print("Publisher:", review["publisher"])
            print("Claim:", review["claim"])
            print("Rating:", review["rating"])
            print("Assessment:", review["assessment"])
            print("Relevance:", review["relevance"])
            print(
                "Similarity:",
                str(review["relevance_score"]) + "%"
            )
            print("Title:", review["title"])
            print("Date:", review["date"])
            print("URL:", review["url"])

    else:
        print("\nNo relevant published fact-checks found.")
