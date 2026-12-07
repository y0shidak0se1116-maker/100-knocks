import gzip
import json
import re

with gzip.open('jawiki-country.json.gz', 'rt', encoding='utf-8') as f:
    for line in f:
        json_data = json.loads(line)
        if json_data["title"] == "イギリス":
            text = json_data["text"]
            break

for line in text.splitlines():
    for name in re.findall(r'\[\[ファイル:([^|\]]+)', line):
        print(name)
    
    for name in re.findall(r'\[\[File:([^|\]]+)', line):
        print(name)