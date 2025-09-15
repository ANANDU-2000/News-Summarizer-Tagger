this file for get news from internet, like live news. i try get news from some place, not always work but i try my best. not pro code, just for learn and try.


import requests
import json
import feedparser
from datetime import datetime, timedelta
import config
import time

def fetch_newsapi_news():
    """
    Fetch news from NewsAPI.
    """
  
    NEWSAPI_KEY = config.NEWSAPI_KEY  # get from .env via config.py
    
    if NEWSAPI_KEY == "euri-b124b483b1f0f500ce87e08bd19bc98631f42e352b2e1f4427fc888825fca93a":
        print("⚠️  NewsAPI key not configured. Get free key at: https://newsapi.org/register")
        return []
    
    try:
        url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWSAPI_KEY}&pageSize=20"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            articles = []
            
            for article in data.get('articles', []):
                if article.get('title') and article.get('content'):
                    articles.append({
                        'id': f"newsapi_{int(time.time())}_{len(articles)}",
                        'title': article['title'],
                        'content': article['content'] or article['description'] or article['title'],
                        'source': 'newsapi',
                        'url': article.get('url', ''),
                        'published_at': article.get('publishedAt', datetime.now().isoformat())
                    })
            
            print(f"✅ Fetched {len(articles)} articles from NewsAPI")
            return articles
            
    except Exception as e:
        print(f"❌ NewsAPI error: {e}")
        return []

def fetch_rss_news():
    """
    Fetch news from RSS feeds.
    """
    rss_feeds = [
        "https://feeds.bbci.co.uk/news/rss.xml",
        "https://rss.cnn.com/rss/edition.rss",
        "https://feeds.reuters.com/reuters/topNews",
        "https://feeds.npr.org/1001/rss.xml"
    ]
    
    all_articles = []
    
    for feed_url in rss_feeds:
        try:
            print(f"📡 Fetching from: {feed_url}")
            feed = feedparser.parse(feed_url)
            
            for entry in feed.entries[:5]:  # i only take 5 news from each feed, too much is confuse
                if hasattr(entry, 'title') and hasattr(entry, 'summary'):
                    # i try clean the text, sometimes have html stuff
                    content = entry.get('summary', entry.get('description', entry.title))
                    content = content.replace('<p>', '').replace('</p>', '')
                    content = content.replace('<br>', ' ').replace('<br/>', ' ')
                    
                    all_articles.append({
                        'id': f"rss_{int(time.time())}_{len(all_articles)}",
                        'title': entry.title,
                        'content': content[:2000],  # i only take 2000 letter, too long is boring
                        'source': 'rss',
                        'url': entry.get('link', ''),
                        'published_at': datetime.now().isoformat()
                    })
                    
        except Exception as e:
            print(f"❌ RSS feed error ({feed_url}): {e}")
            continue
    
    print(f"✅ Fetched {len(all_articles)} articles from RSS feeds")
    return all_articles

def fetch_reddit_news():
    """
    Fetch news from Reddit.
    """
    try:
    # reddit no need key for simple get, but maybe block if too much
        url = "https://www.reddit.com/r/worldnews/hot.json?limit=10"
        headers = {'User-Agent': 'NewsSummarizer/1.0'}
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            articles = []
            
            for post in data.get('data', {}).get('children', []):
                post_data = post.get('data', {})
                if post_data.get('title') and post_data.get('selftext'):
                    articles.append({
                        'id': f"reddit_{int(time.time())}_{len(articles)}",
                        'title': post_data['title'],
                        'content': post_data['selftext'][:2000],  # i only take 2000 letter, too long is boring
                        'source': 'reddit',
                        'url': f"https://reddit.com{post_data.get('permalink', '')}",
                        'published_at': datetime.fromtimestamp(post_data.get('created_utc', 0)).isoformat()
                    })
            
            print(f"✅ Fetched {len(articles)} articles from Reddit")
            return articles
            
    except Exception as e:
        print(f"❌ Reddit error: {e}")
        return []

def fetch_live_news():
    """
    Fetch and combine news from all sources.
    """
    print("🌐 Fetching live news from multiple sources...")
    
    all_articles = []
    
    # i try all my source, maybe some not work
    sources = [
        ("RSS Feeds", fetch_rss_news),
        ("Reddit", fetch_reddit_news),
        ("NewsAPI", fetch_newsapi_news)
    ]
    
    for source_name, fetch_func in sources:
        try:
            articles = fetch_func()
            all_articles.extend(articles)
            print(f"📰 {source_name}: {len(articles)} articles")
        except Exception as e:
            print(f"❌ {source_name} failed: {e}")
            continue
    
    # i try not put same news 2 time, check by title
    unique_articles = []
    seen_titles = set()
    
    for article in all_articles:
        title_lower = article['title'].lower()
        if title_lower not in seen_titles:
            seen_titles.add(title_lower)
            unique_articles.append(article)
    
    print(f"🎯 Total unique articles: {len(unique_articles)}")
    return unique_articles

def save_live_news_to_json(articles, filename="live_news.json"):
    """
    Save news articles to a JSON file.
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(articles, f, indent=2, ensure_ascii=False)
        print(f"💾 Saved {len(articles)} articles to {filename}")
    except Exception as e:
        print(f"❌ Error saving to JSON: {e}")

if __name__ == "__main__":

