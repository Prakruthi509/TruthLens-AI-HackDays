
from agents.fact_checking_agent import run_fact_checking_agent
import pprint

headline = (
    "Government Announces Free Laptops for All College Students "
    "in India Starting Next Month"
)

article = """
A viral social media message claims that the Government of India
will distribute free laptops to every college student starting
next month. It claims the scheme has been approved by the Ministry
of Education but provides no official government notification.
"""

print("\nTESTING FACT-CHECKING AGENT")
print("=" * 50)

result = run_fact_checking_agent(headline, article)

pprint.pp(result)

print("\nFACT-CHECKING TEST COMPLETED")
