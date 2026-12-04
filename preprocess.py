
import pandas as pd
import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download required NLTK resources
nltk.download("stopwords")
nltk.download("wordnet")
nltk.download("omw-1.4")

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_news.csv")

print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)

# Get English stop words
stop_words = set(stopwords.words("english"))

# Preserve important negative words
stop_words.difference_update({"no", "nor", "not"})

# Initialize lemmatizer
lemmatizer = WordNetLemmatizer()


# Text preprocessing function
def clean_text(text):

    # Convert text to lowercase
    text = str(text).lower()

    # Remove punctuation and special characters
    # Preserve numbers because they may contain useful news information
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    # Tokenization
    tokens = text.split()

    # Remove stop words
    tokens = [
        word for word in tokens
        if word not in stop_words
    ]

    # Lemmatization
    tokens = [
        lemmatizer.lemmatize(word)
        for word in tokens
    ]

    # Join tokens back into text
    return " ".join(tokens)


# Apply preprocessing to all news articles
df["cleaned_content"] = df["content"].apply(clean_text)


# Display original and processed examples
print("\nORIGINAL NEWS:")
print(df["content"].iloc[0][:500])

print("\nPREPROCESSED NEWS:")
print(df["cleaned_content"].iloc[0][:500])


# Save preprocessed dataset
df.to_csv("dataset/preprocessed_news.csv", index=False)

print("\nPREPROCESSING COMPLETED SUCCESSFULLY!")

print("Final dataset shape:", df.shape)

print("Saved file: dataset/preprocessed_news.csv")
