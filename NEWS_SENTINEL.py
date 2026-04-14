import requests
import time
from transformers import pipeline

class NewsSentinel:
    def __init__(self, newsapi_key, finnhub_key):
        self.newsapi_key = newsapi_key
        self.finnhub_key = finnhub_key
        self.sentiment_analyzer = pipeline("sentiment-analysis")

    def fetch_news(self):
        url = f"https://newsapi.org/v2/everything?q=finance&apiKey={self.newsapi_key}"
        response = requests.get(url)
        return response.json()

    def analyze_sentiment(self, news_articles):
        sentiments = []
        for article in news_articles:
            sentiment = self.sentiment_analyzer(article['title'])[0]
            sentiments.append((article['title'], sentiment))
        return sentiments

    def monitor_news(self):
        while True:
            news = self.fetch_news()
            sentiments = self.analyze_sentiment(news['articles'])
            self.detect_high_impact_events(sentiments)
            time.sleep(60)  # Check every minute

    def detect_high_impact_events(self, sentiments):
        for title, sentiment in sentiments:
            if sentiment['label'] == 'NEGATIVE' and sentiment['score'] > 0.7:
                print(f"High-impact negative news detected: {title}")
                self.pause_trades()  # Implement Red Folder Protection

    def pause_trades(self):
        print("Pausing trades for high-impact news...")
        time.sleep(300)  # Pause for 5 minutes

# Usage Example
if __name__ == '__main__':
    news_api_key = 'YOUR_NEWSAPI_KEY'
    finnhub_key = 'YOUR_FINNHUB_KEY'
    sentinel = NewsSentinel(news_api_key, finnhub_key)
    sentinel.monitor_news()