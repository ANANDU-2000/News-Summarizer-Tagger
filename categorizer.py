import config
import re
# this file for find what type news is, like sport, tech, etc. i just check some word in news, not smart but work for me
def categorize_article(title,content):
    # i join title and content, make all small letter
    full_text=(title+" "+content).lower()

    matched_categories=[]

    # i check every category, see if news have some word from that
    for category,keywords in config.CATEGORY_KEYWORDS.items():
        match_count=0

        for keyword in keywords:
            # if i find keyword in news, i count it
            if re.search(r'\b'+keyword.lower() + r'\b',full_text):
                match_count+=1
        # if i find 2 or more, i say this news is that category
        if match_count>=2:
            matched_categories.append(category)
    # if i not find any, i just say general
    if not matched_categories:
        matched_categories=['general']
    return matched_categories
def extract_keywords(text,num_keywords=5):
    # this for find important word in news, i just count word, skip small word and common word
    words=text.lower().split()

    stop_words={'the','and','is','are','in','of','to','with','as','by','for','from','on','up','out','over','under','again','further','then','once','here','there','when','where','why','how','all','any','some','one','two','three','four','five','six','seven','eight','nine','ten'}

    word_freq={}
    for word in words:
        word=re.sub(r'[^\w\s]','',word)

        if len(word)>3 and word not in stop_words:
            word_freq[word]=word_freq.get(word,0)+1

    sorted_words=sorted(word_freq.items(),key=lambda x:x[1],reverse=True)
    return[word for word,freq in sorted_words[:num_keywords]]