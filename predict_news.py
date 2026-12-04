
import re
import joblib
import nltk

from pathlib import Path
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

VECTORIZER_PATH = BASE_DIR / "dataset" / "tfidf_vectorizer.pkl"
MODEL_PATH = BASE_DIR / "dataset" / "calibrated_sgd_model.pkl"

# --------------------------------------------------
# LOAD NLTK RESOURCES
# --------------------------------------------------

def prepare_nltk():
    resources = [
        ("corpora/stopwords", "stopwords"),
        ("corpora/wordnet", "wordnet"),
        ("corpora/omw-1.4", "omw-1.4")
    ]

    for resource_path, package in resources:
        try:
            nltk.data.find(resource_path)
        except LookupError:
            nltk.download(package, quiet=True)

prepare_nltk()

# --------------------------------------------------
# LOAD TRAINED MODEL AND VECTORIZER
# --------------------------------------------------

tfidf = joblib.load(VECTORIZER_PATH)
model = joblib.load(MODEL_PATH)

stop_words = set(stopwords.words("english"))
stop_words.difference_update({"no", "nor", "not"})

lemmatizer = WordNetLemmatizer()

# --------------------------------------------------
# TEXT PREPROCESSING
# --------------------------------------------------

def clean_text(text):

    text = str(text).lower()

    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()

    tokens = text.split()

    tokens = [
        word for word in tokens
        if word not in stop_words
    ]

    tokens = [
        lemmatizer.lemmatize(word)
        for word in tokens
    ]

    return " ".join(tokens)

# --------------------------------------------------
# NEWS PREDICTION
# --------------------------------------------------

def predict_news(title, article):

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Please enter a valid news headline.")

    if not isinstance(article, str) or not article.strip():
        raise ValueError("Please enter a valid news article.")

    combined_text = title.strip() + " " + article.strip()

    cleaned_news = clean_text(combined_text)

    if not cleaned_news:
        raise ValueError("News text contains no usable words.")

    news_vector = tfidf.transform([cleaned_news])

    prediction = model.predict(news_vector)[0]

    probabilities = model.predict_proba(news_vector)[0]

    class_index = list(model.classes_).index(prediction)

    confidence = float(probabilities[class_index] * 100)

    result = "FAKE NEWS" if prediction == 0 else "REAL NEWS"

    return result, confidence

# --------------------------------------------------
# COMMAND-LINE TESTING
# --------------------------------------------------

if __name__ == "__main__":

    print("\n========== TRUTHLENS NEWS DETECTION ==========")

    headline = input("\nEnter news headline: ")
    article = input("\nEnter news article: ")

    try:

        prediction, confidence = predict_news(headline, article)

        print("\n========== MACHINE LEARNING RESULT ==========")
        print("Prediction:", prediction)
        print(f"Model confidence: {confidence:.2f}%")

        print("\nIMPORTANT:")
        print("Confidence is not proof of factual accuracy.")
        print("Use independent evidence and published fact-checks.")

    except ValueError as error:
        print("\nInput Error:", error)

    except Exception as error:
        print("\nPrediction Error:", error)
