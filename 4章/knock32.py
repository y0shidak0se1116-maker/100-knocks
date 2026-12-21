!pip install --no-cache-dir mecab-python3 unidic-lite

import MeCab

text = """メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。"""

tagger = MeCab.Tagger()
nodes = tagger.parseToNode(text)

tokens = []
while nodes:
    if nodes.surface:
        pos = nodes.feature.split(',')[0]
        tokens.append((nodes.surface, pos))
    nodes = nodes.next

for i in range(len(tokens) - 2):
    w1, pos1 = tokens[i]
    w2, pos2 = tokens[i + 1]
    w3, pos3 = tokens[i + 2]

    if pos1 == '名詞' and (w2 == 'の' and pos2 == '助詞') and pos3 == '名詞':
        print(w1 + w2 + w3)
