import requests
import time
from dotenv import load_dotenv
import os


class NewsService:

    def __init__(self):
        # Load environment variables
        load_dotenv()

        # Initialize object attributes
        self.API_KEY = os.getenv("NEWS_API_KEY")
        self.BASE_URL = "https://newsapi.org/v2/everything"

        # Create a reusable HTTP session
        self.session = requests.Session()


    def get_news(self, company: str):

        params = {
            "q": company,
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": 10,
            "apiKey": self.API_KEY
        }

        start_fetch = time.time()

        # Use the session instead of requests.get()
        response = self.session.get(
            self.BASE_URL,
            params=params
        )

        # print(
        #     f"newsapi download took: {(time.time() - start_fetch) * 1000:.2f} ms"
        # )


        # start_format = time.time()

        data = response.json()

        # Check if API returned an error
        if data["status"] != "ok":
            return {
                "error": data.get("message", "Unknown error")
            }


        articles = data["articles"]

        news = []

        for article in articles:
            news.append({
                "title": article["title"],
                "description": article["description"],
                "publishedAt": article["publishedAt"],
                "url": article["url"]
            })


        # print(
        #     f"formatting took: {(time.time() - start_format) * 1000:.2f} ms"
        # )

        return news






# import requests
# import time
# from dotenv import load_dotenv
# import os


# class NewsService:

#     # API_KEY = "62589628c7774ecaaaf2d64a29988090"
    
#     load_dotenv()
#     API_KEY = os.getenv("NEWS_API_KEY")
#     BASE_URL = "https://newsapi.org/v2/everything"


#     def get_news(self, company: str):

#         params = {
#             "q": company,
#             "language": "en",
#             "sortBy": "publishedAt",
#             "pageSize": 10,
#             "apiKey": self.API_KEY
#         }
#         start_fetch = time.time()
#         response = requests.get(self.BASE_URL, params=params)
#         print(f"newsapi download took: {(time.time() - start_fetch) * 1000:.2f} ms")

#         start_format = time.time()
#         articles = response.json()["articles"]

#         news = []

        
#         for article in articles:
#             news.append({
#                 "title": article["title"],
#                 "description": article["description"],
#                 "publishedAt": article["publishedAt"],
#                 "url": article["url"]
#             })

#         print(f" formatting took: {(time.time() - start_format) * 1000:.2f} ms")

#         return news