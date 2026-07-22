import os
import requests
import pandas as pd
from dotenv import load_dotenv
from services.sentiment_service import SentimentService


class NewsService:

    def __init__(self):
        load_dotenv()
        self.API_KEY = os.getenv("NEWS_API_KEY")
        self.BASE_URL = "https://newsapi.org/v2/everything"

        self.session = requests.Session()
        self.sentiment = SentimentService()

    def get_news(self, company: str):
        params = {
            "q": company,
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": 10,
            "apiKey": self.API_KEY,
        }

        try:
            response = self.session.get(self.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
        except (requests.RequestException, ValueError) as e:
            return {"error": f"Failed to fetch news: {str(e)}"}

        if data.get("status") != "ok":
            return {"error": data.get("message", "Unknown error")}

        articles = data.get("articles", [])
        
        # Early exit if no articles found for the query
        if not articles:
            return pd.DataFrame(columns=["date", "avg_sentiment_vader", "avg_sentiment_nltk", "article_count"])

        news = []
        for article in articles:
            title = article.get("title") or ""
            description = article.get("description") or ""
            text = title + " " + description
            # Score safely
            vader_score = self.sentiment.vader_analyze(text) if text else 0.0
            nltk_score = self.sentiment.nltk_analyze(text) if text else 0.0
            
            finBert_score = self.sentiment.finbert_analyze(text) if text else 0.0

            news.append({
                "title": title,
                "description": article.get("description"),
                "publishedAt": article.get("publishedAt"),
                "url": article.get("url"),
                "sentiment_vader": vader_score,
                "sentiment_nltk": nltk_score,
                "finBert_score": finBert_score
            })

        # Convert to DataFrame
        df = pd.DataFrame(news)
        df["date"] = pd.to_datetime(df["publishedAt"]).dt.date

        # Group by date for daily features (including both VADER and NLTK)
        daily_summary = (
            df.groupby("date")
            .agg(
                avg_sentiment_vader=("sentiment_vader", "mean"),
                avg_sentiment_nltk=("sentiment_nltk", "mean"),
                avg_sentiment_FinBert = ("finBert_score", "mean"),
                article_count=("title", "count"),
            )
            .reset_index()
        )
 
        return daily_summary.to_dict(orient="records")
       

#   
        






# # import requests
# # import time
# # from dotenv import load_dotenv
# # import os


# # class NewsService:

# #     # API_KEY = "62589628c7774ecaaaf2d64a29988090"
    
# #     load_dotenv()
# #     API_KEY = os.getenv("NEWS_API_KEY")
# #     BASE_URL = "https://newsapi.org/v2/everything"


# #     def get_news(self, company: str):

# #         params = {
# #             "q": company,
# #             "language": "en",
# #             "sortBy": "publishedAt",
# #             "pageSize": 10,
# #             "apiKey": self.API_KEY
# #         }
# #         start_fetch = time.time()
# #         response = requests.get(self.BASE_URL, params=params)
# #         print(f"newsapi download took: {(time.time() - start_fetch) * 1000:.2f} ms")

# #         start_format = time.time()
# #         articles = response.json()["articles"]

# #         news = []

        
# #         for article in articles:
# #             news.append({
# #                 "title": article["title"],
# #                 "description": article["description"],
# #                 "publishedAt": article["publishedAt"],
# #                 "url": article["url"]
# #             })

# #         print(f" formatting took: {(time.time() - start_format) * 1000:.2f} ms")

# #         return news