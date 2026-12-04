
from agents.orchestrator_agent import investigate_news

# FICTIONAL TEST CASE — NOT A REAL GOVERNMENT ANNOUNCEMENT

headline = (
    "Government Announces Free Laptops and "
    "₹50,000 Cash for Every College Student in India"
)

article = """
A viral message claims that the Government of India has announced
a new scheme providing every college student with a free laptop
and ₹50,000 in cash.

According to the message, students can receive these benefits
by registering through a special website before December 15, 2026.

The message further claims that all students from government and
private colleges are eligible, regardless of their family income.

Applicants are allegedly required to submit their Aadhaar number,
bank account details, and college identification card.

The message urges students to register immediately because only
a limited number of applications will be accepted.
"""

try:

    print("\nTRUTHLENS AI - FULL INVESTIGATION")
    print("=" * 60)
    print("Test case: Fictional free laptop scheme")
    print("=" * 60)

    report = investigate_news(headline, article)

    print("\nFINAL INVESTIGATION REPORT")
    print("=" * 60)

    for section, content in report.items():
        print(f"\n{section.upper()}:")
        print(content)

    print("\n" + "=" * 60)
    print("INVESTIGATION COMPLETED SUCCESSFULLY!")
    print("=" * 60)

except Exception as error:

    print("\nINVESTIGATION FAILED:")
    print(str(error))
