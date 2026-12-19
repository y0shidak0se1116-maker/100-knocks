!pip install -q ginza ja-ginza

import gzip
import json
import re
from collections import Counter
import spacy
import ginza
from google.colab import drive
drive.mount('/content/drive')

nlp = spacy.load("ja_ginza", disable=["parser", "ner"])

texts = []
with gzip.open('/content/drive/MyDrive/4章/jawiki-country.json.gz', 'rt', encoding='utf-8') as f:
    for line in f:
        json_data = json.loads(line)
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

        text = re.sub(r'={2,}', "", text)
        text = re.sub(r'<.+?>', "", text)
        text = re.sub(r'\[.+?\]', "", text)
        text = re.sub(r'^\*+', "", text, flags=re.MULTILINE)

        for paragraph in text.splitlines():
          if paragraph.strip():
            texts.append(paragraph)

counter = Counter()
for doc in nlp.pipe(texts, batch_size=50):
    for token in doc:
        if not token.is_space and token.pos_ != "PUNCT":
            counter[token.text] += 1

for word, count in counter.most_common(20):
    print(f"{word}\t{count}")

noun_counter = Counter()
for doc in nlp.pipe(texts, batch_size=50):
    for token in doc:
        if token.pos_ in ["NOUN", "PROPN"]:
            noun_counter[token.text] += 1

for word, count in noun_counter.most_common(20):
    print(f"{word}\t{count}")
