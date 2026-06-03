import pandas as pd

df = pd.read_csv("comments.csv")

positive_words = ["love", "amazing", "good", "excellent", "fantastic"]
negative_words = ["hate", "worst", "bad"]

def sentiment(text):
    text = str(text).lower()

    for word in positive_words:
        if word in text:
            return "Positive"

    for word in negative_words:
        if word in text:
            return "Negative"

    return "Neutral"

df["Sentiment"] = df["Comment"].apply(sentiment)

print(df)