
from agents.ml_detection_agent import detect_news

headline = "Scientists Discover a New Species of Butterfly"

article = """
Researchers announced the discovery of a new butterfly species
within a protected forest. Further studies are needed to
understand its habitat and population.
"""

try:
    result = detect_news(headline, article)

    print("\nML DETECTION AGENT RESULT")
    print("=" * 40)
    print(result)

except Exception as error:
    print("ML Agent test failed:")
    print(error)
