from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from nltk.sentiment import SentimentIntensityAnalyzer as nk
from transformers import pipeline


class SentimentService :
    def __init__(self):
        
        self.analyzer = SentimentIntensityAnalyzer()
        self.nltk = nk()
        self.finbert = pipeline(
            "sentiment-analysis",
            model="ProsusAI/finbert"
        )

    
    def vader_analyze(self, text: str) -> float:
        if not text:
            return 0.0
        scores = self.analyzer.polarity_scores(text)
        return float(scores["compound"])

    def nltk_analyze(self, text: str) -> float:
        if not text:
            return 0.0
        scores = self.nltk.polarity_scores(text)
        return float(scores["compound"])
    

    def finbert_analyze(self, text):

        result = self.finbert(text)[0]
        label = result["label"].lower()
        score = result["score"]

        if label == "positive":
         return score

        elif label == "negative":
         return -score

        else:
         return 0.0

         









    # def vader_analyze(self, text: str):
    #     scores = self.analyzer.polarity_scores(text)
    #     return {
    #         "negative": scores["neg"],
    #         "neutral": scores["neu"],
    #         "positive": scores["pos"],
    #         "compound": scores["compound"]
    #     }
    # def nltk_analyze(self, text):
    #     scores = self.nltk.polarity_scores(text)
    #     return {
    #         "negative": scores["neg"],
    #         "neutral": scores["neu"],
    #         "positive": scores["pos"],
    #         "compound": scores["compound"]
    #     }
    
# import ssl
# import nltk

# ssl._create_default_https_context = ssl._create_unverified_context

# nltk.download("vader_lexicon")