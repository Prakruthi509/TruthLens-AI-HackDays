
from agents.news_analysis_agent import analyze_news

headline = "Scientists Discover a New Species of Butterfly"

article = """
Researchers in a fictional study announced the discovery
of a new butterfly species in a protected forest.
The research team says further studies are needed to
understand its habitat and population.
"""

try:
    result = analyze_news(headline, article)

    print("\nNEWS ANALYSIS RESULT")
    print("=" * 40)
    print(result)

except Exception as error:
    print("Agent test failed:")
    print(error)
