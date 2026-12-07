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
    if re.search(r'^====.+====$', line):
        name = line.strip('=').strip()
        print(name, ": 3")
    elif re.search(r'^===.+===$', line):
        name = line.strip('=').strip()
        print(name, ": 2")
    elif re.search(r'^==.+==$', line):
        name = line.strip('=').strip()
        print(name, ": 1")