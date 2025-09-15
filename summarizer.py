"""
this file for make news short, like summary. i use some ai, but not always, sometimes just simple way. i not pro, just try make it work for me.
"""

import config
import requests

 # i put model here, but now not real model, just for later maybe
summarizer_model = None

def init_huggingface_summarizer():
    """
    this for start the summary thing, but now i just fake it, not real model. maybe later i put real one.
    """
    global summarizer_model
    
    try:
        print("Initializing summarization system...")
    # now i just use euri ai, not real huggingface
        summarizer_model = "euri_ai"
        print("Summarization system ready!")
        return True
        
    except Exception as e:
        print(f"Error initializing summarization: {e}")
        return False

def summarize_extractive(text):
    """
    this make summary by just take important sentence, not use ai, just simple way. good for me, not need big computer.
    text: what i want make short
    return: short text
    """
    
    # i cut text to sentence, try make it easy
    sentences = [s.strip() for s in text.split('.') if s.strip()]
    
    if len(sentences) <= 2:
        return text
    
    # i just count word, if word come many time maybe important
    words = text.lower().split()
    word_freq = {}
    for word in words:
        if len(word) > 3:  # i skip small word, not important
            word_freq[word] = word_freq.get(word, 0) + 1
    
    # i give score to each sentence
    sentence_scores = []
    for i, sentence in enumerate(sentences):
        score = 0
        sentence_words = sentence.lower().split()
        
    # if word come many, score up
        for word in sentence_words:
            if word in word_freq:
                score += word_freq[word]
        
    # first sentence maybe important, i give bonus
        if i < 3:
            score += 2
        
    # if sentence too long, maybe not good, i minus score
        if len(sentence_words) > 30:
            score *= 0.8
            
        sentence_scores.append((score, sentence))
    
    # i pick sentence with most score, just one for short summary
    sentence_scores.sort(key=lambda x: x[0], reverse=True)
    top_sentence = sentence_scores[0][1] if sentence_scores else ''
    summary = top_sentence.strip()
    if summary and not summary.endswith('.'):
        summary += '.'
    return summary

def summarize_with_euri(text):
    """
    this use euri ai to make summary, need internet and key. if other way not work, i try this.
    text: what i want make short
    return: short text from ai
    """
    
    headers = {
        "Authorization": f"Bearer {config.EURI_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # i make question for ai, ask to make short
    prompt = f"""Summarize this news article in 2-3 sentences. 
    Focus on the key facts and main points.
    
    Article: {text[:2000]}  # i only send 2000 letter, too much is problem for ai
    
    Summary:"""
    
    payload = {
        "model": "gpt-3.5-turbo",  # Fast and effective model
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 150,
        "temperature": 0.3  # Low temperature for factual summaries
    }
    
    try:
        response = requests.post(
            config.EURI_API_URL,
            headers=headers,
            json=payload,
            timeout=10  # 10 second timeout
        )
        
        if response.status_code == 200:
            result = response.json()
            return result['choices'][0]['message']['content'].strip()
        else:
            print(f"Euri API error: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"Euri API exception: {e}")
        return None

def summarize_article(text, use_euri=False):
    """
    this is main function, i try make summary with many way. if one not work, try other. always try get some summary.
    text: what i want make short
    use_euri: if true, use ai first
    return: short text
    """
    
    # if user want, i use ai first
    if use_euri:
        summary = summarize_with_euri(text)
        if summary:
            return summary
    
    # if not, i use simple way
    summary = summarize_extractive(text)
    if summary:
        return summary
    
    # if still not work, i try ai again
    if not use_euri:  # Avoid trying twice
        summary = summarize_with_euri(text)
        if summary:
            return summary
    
    # if all not work, just take first 2 sentence, better than nothing
    sentences = text.split('.')[:2]
    return '. '.join(sentences) + '.'

def batch_summarize(articles):
    """
    this for make summary for many news, not just one. i do all in loop, show progress.
    articles: list of news
    return: list with summary
    """
    
    # i start model one time, but now not real model, just for later
    init_huggingface_summarizer()
    
    summarized = []
    total = len(articles)
    
    for i, article in enumerate(articles):
        print(f"Processing article {i+1}/{total}: {article['title']}")
        
    # i make summary for this news
        summary = summarize_article(article['content'])
        
    # i put summary in news
        article['summary'] = summary
        summarized.append(article)
    
    return summarized