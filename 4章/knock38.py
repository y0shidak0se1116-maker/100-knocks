!pip install -q ginza ja-ginza

import gzip
import json
import math
import re
from collections import Counter
import spacy
import ginza
from google.colab import drive
drive.mount('/content/drive')

nlp = spacy.load("ja_ginza", disable=["parser", "ner"])

article_counter = {}
with gzip.open('/content/drive/MyDrive/4章/jawiki-country.json.gz', 'rt', encoding='utf-8') as f:
    for line in f:
        json_data = json.loads(line)
        title = json_data["title"]
        text = json_data["text"]

        text = re.sub(r"'{2,5}", "", text)
        templates = re.findall(r'\{\{(.+?)\}\}', text)
        for temp in templates:
            if temp.startswith('lang|'):
                text = text.replace('{{' + temp + '}}', temp.split('|')[-1])
            elif temp.startswith('仮リンク|'):
                text = text.replace('{{' + temp + '}}', temp.split('|')[1])
        text = re.sub(r'\{\{.+?\}\}', "", text)

        links = re.findall(r'\[\[(.+?)\]\]', text)
        for link in links:
            word = link.split('|')[-1]
            text = text.replace(f'[[{link}]]', word)

        counter = Counter()
        paragraphs = text.splitlines()
        for doc in nlp.pipe(paragraphs, batch_size=200):
          for token in doc:
            if token.pos_ in ["NOUN", "PROPN"]:
              counter[token.text] += 1

        article_counter[title] = counter

total_docs = len(article_counter)

df = Counter()
for counter in article_counter.values():
    for word in counter.keys():
        df[word] += 1

japan_count = article_counter["日本"]
total_words_japan = sum(japan_count.values())

results = []
for word, count in japan_count.items():
    tf = count / total_words_japan
    idf = math.log(total_docs / df[word]) + 1
    tfidf = tf * idf
    results.append((word, tf, idf, tfidf))

results.sort(key=lambda x: x[3], reverse=True)

print("単語\tTF\tIDF\tTF-IDF")
for word, tf, idf, tfidf in results[:20]:
    print(f"{word}\t{tf:.6f}\t{idf:.6f}\t{tfidf:.6f}")

import matplotlib.pyplot as plt
from collections import Counter

total_counter = Counter()
for counter in article_counter.values():
    total_counter.update(counter)
freqs = sorted(total_counter.values(), reverse=True)

plt.loglog(range(1, len(freqs) + 1), freqs)
plt.show()
