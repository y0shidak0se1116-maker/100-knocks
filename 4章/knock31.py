!pip install --no-cache-dir mecab-python3 unidic-lite

import MeCab

text = """
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
"""

tagger = MeCab.Tagger()

nodes = tagger.parseToNode(text)

while nodes:
    if nodes.feature.split(',')[0] == '動詞':
        print(nodes.surface, nodes.feature.split(',')[7])
    nodes = nodes.next
