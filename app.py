

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import json
import os
from datetime import datetime

import config
from models import Article, get_session, init_database
from summarizer import summarize_article, init_huggingface_summarizer
from categorizer import categorize_article
from news_fetcher import fetch_live_news, save_live_news_to_json

app = Flask(__name__)
CORS(app)  # so my web page can talk to backend, not block. maybe security problem? idk

print("Initializing database...")
init_database()

def load_json_articles():
    """
    Load news from newsArticles.json file.
    """
    try:
        with open('newsArticles.json', 'r', encoding='utf-8') as f:
            articles = json.load(f)
            print(f"Loaded {len(articles)} articles from JSON")
            return articles
    except FileNotFoundError:
        print("newsArticles.json not found!")
        return []
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON: {e}")
        return []

def process_and_store_articles():
    """
    Process and store articles in the database.
    """
    session = get_session()
    
    # i check if already have news in database, if yes, i skip. maybe not best way, but i lazy to check more
    existing_count = session.query(Article).count()
    if existing_count > 0:
        print(f"Database already has {existing_count} articles")
        return
    
    # i load news from file. why not api? i not know how yet
    articles = load_json_articles()
    
    if not articles:
        print("No articles to process")
        return
    
    # i start ai model, but now just fake. why fake? i not have gpu, ai is hard
    print("Initializing AI models...")
    init_huggingface_summarizer()
    
    # i do for every news, one by one. maybe slow, but i not know batch way
    for i, article_data in enumerate(articles):
        print(f"\nProcessing article {i+1}/{len(articles)}: {article_data['title']}")
        
        try:
            # i make summary. why not use better ai? i not know how
            print("  Generating summary...")
            summary = summarize_article(article_data['content'])
            
            # i find what type news. maybe wrong sometimes, i just check keyword
            print("  Categorizing...")
            categories = categorize_article(
                article_data['title'], 
                article_data['content']
            )
            
            # i make new row in database. why not update? i not sure how
            article = Article()
            article.id = article_data['id']
            article.title = article_data['title']
            article.content = article_data['content']
            article.summary = summary
            article.categories = ','.join(categories)
            article.source = 'json'
            # i save to database. hope not error
            session.add(article)
            session.commit()
            
            print(f"  ✓ Saved: Categories: {categories}")
            
        except Exception as e:
            print(f"  ✗ Error processing article: {e}")
            session.rollback()
            continue
    
    session.close()
    print("\n✓ All articles processed successfully!")

def process_live_news():
    """
    Fetch live news, summarize, categorize, and store in database.
    """
    print("\n🌐 Fetching live news...")
    
    try:
        # Fetch live news
        live_articles = fetch_live_news()
        
        if not live_articles:
            return {
                'success': False,
                'message': 'No live news articles fetched',
                'count': 0
            }
        
        # Save to JSON backup
        save_live_news_to_json(live_articles, "live_news.json")
        
        # Initialize AI model
        print("Initializing AI models...")
        init_huggingface_summarizer()
        
        # Process each live article
        session = get_session()
        processed_count = 0
        
        for i, article_data in enumerate(live_articles):
            print(f"\nProcessing live article {i+1}/{len(live_articles)}: {article_data['title']}")
            
            try:
                # Check if article already exists
                existing = session.query(Article).filter_by(title=article_data['title']).first()
                if existing:
                    print("  ⏭️  Article already exists, skipping...")
                    continue
                
                # Generate summary
                print("  Generating summary...")
                summary = summarize_article(article_data['content'])
                
                # Categorize article
                print("  Categorizing...")
                categories = categorize_article(
                    article_data['title'], 
                    article_data['content']
                )
                
                # Create database entry
                article = Article()
                article.id = article_data['id']
                article.title = article_data['title']
                article.content = article_data['content']
                article.summary = summary
                article.categories = ','.join(categories)
                article.source = article_data.get('source', 'live')
                # Save to database
                session.add(article)
                session.commit()
                processed_count += 1
                print(f"  ✓ Saved: Categories: {categories}")
                
            except Exception as e:
                print(f"  ✗ Error processing live article: {e}")
                session.rollback()
                continue
        
        session.close()
        
        return {
            'success': True,
            'message': f'Successfully processed {processed_count} live news articles',
            'count': processed_count
        }
        
    except Exception as e:
        print(f"❌ Error fetching live news: {e}")
        return {
            'success': False,
            'message': f'Error fetching live news: {str(e)}',
            'count': 0
        }



@app.route('/')
def index():
    """
    Main page, shows web UI.
    """
    return render_template('index.html')

@app.route('/api/summaries')
def get_summaries():
    """
    Get all news with summary as JSON.
    """
    session = get_session()
    
    try:
    # i get all news from database. why not cache? i not know how
        articles = session.query(Article).all()
        
    # i make news to dict, so can send as json. maybe slow if too many news
        result = [article.to_dict() for article in articles]
        
        return jsonify({
            'success': True,
            'count': len(result),
            'articles': result
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
        
    finally:
        session.close()

@app.route('/api/search')
def search_articles():
    """
    Search news by category or keyword.
    """
    session = get_session()
    
    try:
    # i get what user want to search. maybe can do better with form
        category = request.args.get('category', '').lower()
        keyword = request.args.get('keyword', '').lower()
        
    # i start with all news. maybe slow if too much
        query = session.query(Article)
        
    # if user want type, i filter by type. why like this? i copy from stackoverflow
        if category and category != 'all':
            # Use SQL LIKE for partial matching
            query = query.filter(Article.categories.like(f'%{category}%'))
    # if user want word, i filter by word. maybe not safe, but i not know better
        if keyword:
            # Search in title and summary
            query = query.filter(
                Article.title.like(f'%{keyword}%') |
                Article.summary.like(f'%{keyword}%')
            )
        
    # i run the search. hope not error
        articles = query.all()
        
    # i make news to dict. maybe can use list comprehension, but i not sure
        result = [article.to_dict() for article in articles]
        
        return jsonify({
            'success': True,
            'count': len(result),
            'articles': result
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
        
    finally:
        session.close()

@app.route('/api/article/<int:article_id>')
def get_article(article_id):
    """
    Get one news article by ID.
    """
    session = get_session()
    
    try:
        # Find article by ID
        article = session.query(Article).filter_by(id=article_id).first()
        
        if article:
            return jsonify({
                'success': True,
                'article': article.to_dict()
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Article not found'
            }), 404
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
        
    finally:
        session.close()

@app.route('/api/process', methods=['POST'])
def process_new_articles():
    """
    Process news again and update database.
    """
    try:
        process_and_store_articles()
        
        return jsonify({
            'success': True,
            'message': 'Articles processed successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/live-news', methods=['POST'])
def fetch_and_process_live_news():
    """
    Fetch and process live news from internet.
    """
    try:
        result = process_live_news()
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error processing live news: {str(e)}',
            'count': 0
        }), 500

@app.route('/api/refresh', methods=['POST'])
def refresh_news():
    """
    Refresh all news and show total.
    """
    try:
        # First fetch live news
        live_result = process_live_news()
        
        # Get updated stats
        session = get_session()
        total_articles = session.query(Article).count()
        session.close()
        
        return jsonify({
            'success': True,
            'live_news': live_result,
            'total_articles': total_articles,
            'message': f'News refreshed! Total articles: {total_articles}'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/stats')
def get_stats():
    """
    Show stats like news count and categories.
    """
    session = get_session()
    
    try:
        # Count articles per category
        all_articles = session.query(Article).all()
        
        category_counts = {}
        for article in all_articles:
            if article.categories:
                for cat in article.categories.split(','):
                    category_counts[cat] = category_counts.get(cat, 0) + 1
        
        return jsonify({
            'success': True,
            'total_articles': len(all_articles),
            'categories': category_counts
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
        
    finally:
        session.close()

# Main execution
if __name__ == '__main__':
    """
    Start the Flask app.
    """
    
    print("=" * 50)
    print("NEWS SUMMARIZER & TAGGER")
    print("=" * 50)
    
    # i process news when app start. maybe slow, but i want all ready
    print("\nChecking articles...")
    process_and_store_articles()
    
    # i start web server. why port 5000? i see in flask doc
    print("\nStarting web server...")
    print("Access the app at: http://localhost:5000")
    print("=" * 50)
    
    # i use debug so i see error and auto reload. maybe not safe for prod, but i just test
    app.run(debug=True, port=5000)