
import os

# get keys from environment variables (see .env.example)
NEWSAPI_KEY = os.environ.get("NEWSAPI_KEY")
HUGGINGFACE_API_KEY = os.environ.get("HUGGINGFACE_API_KEY")
EURI_API_KEY = os.environ.get("EURI_API_KEY")

DATABASE_URL = "sqlite:///news.db"

 # this for model setting, i just pick one i see online
SUMMARIZATION_MODEL = "facebook/bart-large-cnn"  # i use this model for make summary, i see it good in google
MAX_SUMMARY_LENGTH = 150  # 150 word max
MIN_SUMMARY_LENGTH = 30   #  30 word min

CATEGORY_KEYWORDS = {
    'tech': ['AI', 'artificial intelligence', 'technology', 'software', 'computing', 
             'digital', 'quantum', 'autonomous', 'SpaceX', 'satellite', 'tech giants'],
    
    'health': ['medical', 'healthcare', 'disease', 'treatment', 'research', 
               'cancer', 'diagnostics', 'Alzheimer', 'patient', 'therapy'],
    
    'sports': ['Olympic', 'games', 'athletes', 'competition', 'sports', 
               'stadium', 'tournament', 'championship'],
    
    'politics': ['government', 'policy', 'regulation', 'law', 'antitrust', 
                 'nations', 'coalition', 'global cooperation'],
    
    'environment': ['climate', 'renewable', 'sustainability', 'green', 'energy',
                    'solar', 'wind', 'emissions', 'sea levels', 'plastic waste'],
    
    'business': ['stock', 'market', 'investors', 'sales', 'economic', 
                 'prices', 'supply chain', 'inflation', 'costs']
}

 # this is link for euri ai, i use it for ask ai to make summary
EURI_API_URL = "https://api.euri.ai/v1/chat/completions"