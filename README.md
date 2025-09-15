
# News Summarizer & Tagger

A simple Flask web app that fetches news from multiple sources, summarizes articles using AI or extractive methods, categorizes them, and provides a searchable web interface.

## Features
- Fetches news from NewsAPI, RSS feeds, and Reddit,json input
- Summarizes articles using AI or simple extractive methods
- Categorizes news (tech, health, sports, etc.)
- Stores articles in a database
- Web interface for browsing, searching, and filtering news

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/ANANDU-2000/PortofolioAnandu.git
cd news-summarizer
```

### 2. Set up Python environment
```bash
python -m venv venv
# Activate the environment:
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure API keys
- Edit `apis.txt` and add your API keys for NewsAPI, HuggingFace, and Euri if needed.
- Make sure `config.py` loads these keys correctly.

### 5. Run the application
```bash
python app.py
```

### 6. Open the app
- Go to [http://localhost:5000](http://localhost:5000) in your browser.

---
