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
    if re.search(r'\[\[Category:.*\]\]', line):
        name = line.removeprefix("[[Category:").removesuffix("]]").split("|")[0]
        print(name)