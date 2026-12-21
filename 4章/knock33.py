!pip install -q ginza ja-ginza

import spacy
import ginza

text = """
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
"""

nlp = spacy.load("ja_ginza")

for line in text.strip().splitlines():
    doc = nlp(line)
    for token in doc:
        print(f"{token.text}\t{token.head.text}")
