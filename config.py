
import os

 
NEWSAPI_KEY = os.environ.get("NEWSAPI_KEY")
HUGGINGFACE_API_KEY = os.environ.get("HUGGINGFACE_API_KEY")
EURI_API_KEY = os.environ.get("EURI_API_KEY")

DATABASE_URL = "sqlite:///news.db"

 
SUMMARIZATION_MODEL = "facebook/bart-large-cnn"
MAX_SUMMARY_LENGTH = 150
MIN_SUMMARY_LENGTH = 30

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

 
EURI_API_URL = "https://api.euri.ai/v1/chat/completions"