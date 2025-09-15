

## step 1 must
#  config.py apis models keys and news_fetcher.py newsapi key in apis.txt file check make it coorect


# COMPLETE SETUP & RUN INSTRUCTIONS

##  Setup Python Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
or 
pip install -r requirements.txt --no-cache-dir -i https://pypi.tuna.tsinghua.edu.cn/simple

```

##  Run the Application
```bash
python app.py
```

##  Open Browser
- Go to: http://localhost:5000
- You'll see the news articles being processed
- Click categories to filter
- Use search to find specific articles
### If you get import errors:
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### If database errors:
- Delete news.db file
- Run app.py again

### If port 5000 is busy:
- Change port in app.py last line to 5001

## 📊 EXPECTED OUTPUT

When running successfully, you'll see:
```
==================================================
NEWS SUMMARIZER & TAGGER
==================================================

Checking articles...
Loaded 15 articles from JSON
Initializing AI models...
Loading HuggingFace model... This may take a minute on first run.

Processing article 1/15: AI Boosts Healthcare Diagnostics
  Generating summary...
  Categorizing...
  ✓ Saved: Categories: ['tech', 'health']

[... continues for all 15 articles ...]

✓ All articles processed successfully!

Starting web server...
Access the app at: http://localhost:5000
==================================================
```