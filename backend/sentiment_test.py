from services.sentiment_service import SentimentService

text = "Apple stock reaches a new all-time high after strong earnings."

sentiment = SentimentService()
result = sentiment.vader_analyze(text)
result2 = sentiment.nltk_analyze(text)
print(result) 
print(result2)
