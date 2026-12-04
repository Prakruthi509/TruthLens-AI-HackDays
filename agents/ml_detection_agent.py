
from predict_news import predict_news


def detect_news(headline, article):
    """
    ML Detection Agent:
    Uses the existing trained TruthLens model
    to predict whether the submitted news is fake or real.
    """

    if not headline.strip() or not article.strip():
        raise ValueError("Headline and article cannot be empty.")

    # Pass headline and article separately to the existing model
    prediction, confidence = predict_news(headline, article)

    return {
        "prediction": prediction,
        "confidence": round(float(confidence), 2),
        "method": "Calibrated SGD + TF-IDF"
    }
