
import os
import json
from dotenv import load_dotenv
from google import genai

# Load API key from the project's .env file
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


def analyze_news(headline, article):
    """
    Analyze a news article and extract its main claims,
    entities, summary, and verification questions.
    """

    if not headline.strip() or not article.strip():
        raise ValueError("Headline and article cannot be empty.")

    prompt = f"""
You are the News Analysis Agent in TruthLens AI,
a multi-agent fake news investigation system.

Analyze the submitted news carefully.

Your tasks:
1. Summarize the article objectively.
2. Extract the important factual claims.
3. Identify people, organizations, locations and dates.
4. Identify claims that require external verification.
5. Do not decide whether the article is true or false.
6. Do not invent facts that are not in the article.
7. If information is missing, mention that clearly.

HEADLINE:
{headline}

ARTICLE:
{article}

Return ONLY valid JSON in this structure:

{{
    "summary": "Short objective summary",
    "claims": [
        "Important factual claim 1",
        "Important factual claim 2"
    ],
    "entities": {{
        "people": [],
        "organizations": [],
        "locations": [],
        "dates": []
    }},
    "verification_questions": [
        "Question that should be checked using external evidence"
    ]
}}
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    result_text = response.text.strip()

    # Remove Markdown code fences if Gemini includes them
    if result_text.startswith("```"):
        result_text = result_text.split("\n", 1)[1]
        result_text = result_text.rsplit("```", 1)[0].strip()

    try:
        result = json.loads(result_text)
    except json.JSONDecodeError as error:
        raise ValueError(
            "News Analysis Agent returned invalid JSON."
        ) from error

    return result
