# sentimentx_fatima_abdi.py
# SentimentX - Rule-based Sentiment Analysis App
# Author: Fatima Abdi

import string

# Try to use NLTK for better tokenization if available
try:
    import nltk
    from nltk.tokenize import word_tokenize
    nltk_available = True
except ImportError:
    nltk_available = False


# Weighted sentiment lexicon
# Positive words have positive scores, negative words have negative scores
SENTIMENT_LEXICON = {
    # positive
    "good": 1.0,
    "great": 1.5,
    "awesome": 2.0,
    "amazing": 2.0,
    "happy": 1.5,
    "love": 2.0,
    "excellent": 2.0,
    "nice": 1.0,
    "wonderful": 2.0,
    "fantastic": 2.0,
    "cool": 1.0,
    "enjoy": 1.0,
    "like": 1.0,
    "fun": 1.2,
    "satisfied": 1.5,

    # negative
    "bad": -1.0,
    "terrible": -2.0,
    "awful": -2.0,
    "sad": -1.5,
    "hate": -2.0,
    "angry": -1.5,
    "horrible": -2.0,
    "disappointing": -1.8,
    "disappointed": -1.8,
    "boring": -1.2,
    "annoying": -1.2,
    "worse": -1.5,
    "worst": -2.0,
    "frustrating": -1.6,
    "frustrated": -1.6,
}

NEGATION_WORDS = {
    "not", "never", "no", "neither", "barely", "hardly"
}


def simple_tokenize(text: str):
    """
    Tokenize text into lowercased words.
    Uses NLTK if available, otherwise falls back to a simple split.
    """
    if nltk_available:
        tokens = word_tokenize(text)
        return [t.lower() for t in tokens]
    else:
        translator = str.maketrans("", "", string.punctuation)
        cleaned = text.translate(translator)
        return cleaned.lower().split()


def analyze_sentiment(text: str):
    """
    Analyze sentiment using a small weighted lexicon and negation handling.

    Returns:
      label (str), score (float), details (list of (word, word_score, used_score))
    """
    tokens = simple_tokenize(text)

    score = 0.0
    details = []  # (word, base_score, final_score)
    negation_active = False

    for token in tokens:
        if token in NEGATION_WORDS:
            # Turn on negation for the next sentiment word
            negation_active = True
            details.append((token, 0.0, 0.0))
            continue

        base = SENTIMENT_LEXICON.get(token, 0.0)

        if base != 0.0:
            # If negation is active, flip the sign and reduce magnitude a bit
            if negation_active:
                used = -0.7 * base  # slightly weaker but flipped
                negation_active = False  # only applies once
            else:
                used = base

            score += used
            details.append((token, base, used))
        else:
            # Non-sentiment word
            details.append((token, 0.0, 0.0))

    # Determine label from total score
    if score > 1.5:
        label = "Very Positive"
    elif 0.2 < score <= 1.5:
        label = "Slightly Positive"
    elif -0.2 <= score <= 0.2:
        label = "Neutral"
    elif -1.5 <= score < -0.2:
        label = "Slightly Negative"
    else:  # score < -1.5
        label = "Very Negative"

    return label, score, details, tokens


def print_analysis(label, score, details, tokens):
    """
    Pretty-print the analysis result.
    """
    print("\n--- Analysis Result ---")
    print("Tokens:", tokens)
    print(f"Total sentiment score: {score:.2f}")
    print(f"Overall sentiment: {label}")
    print("\nWord contributions (word | base_score -> used_score):")

    for word, base, used in details:
        if base != 0.0 or used != 0.0 or word in NEGATION_WORDS:
            print(f"  {word:15s} | {base:5.2f} -> {used:5.2f}")

    print("------------------------\n")


def main():
    print("======================================")
    print("  SentimentX - Sentiment Analysis App")
    print("  Author: Fatima Abdi")
    print("======================================")
    print("This app uses a small rule-based model with:")
    print("- weighted sentiment words")
    print("- simple negation handling (not, never, no, etc.)")
    print()
    print("Type a sentence and I will analyze the sentiment.")
    print("Type 'q' or 'quit' to exit.\n")

    while True:
        user_text = input("Enter a sentence (or 'q' to quit): ").strip()

        if user_text.lower() in {"q", "quit", "exit"}:
            print("Goodbye! Thanks for using SentimentX.")
            break

        label, score, details, tokens = analyze_sentiment(user_text)
        print_analysis(label, score, details, tokens)


if __name__ == "__main__":
    main()
