import gzip
import json
import re

with gzip.open('jawiki-country.json.gz', 'rt', encoding='utf-8') as f:
    for line in f:
        json_data = json.loads(line)
        if json_data["title"] == "イギリス":
            text = json_data["text"]
            break

result_dict = {}
tmp = 0

for line in text.splitlines():
    if re.search(r'\{\{基礎情報', line):
        tmp = 1
    elif tmp and re.search(r'^\}\}$', line):
        break
    elif tmp:
        a = re.search(r'^\|(.+?)\s*=\s*(.*)', line)
        if a:
            field = a.group(1)
            value = a.group(2)
            result_dict[field] = value
        else:
            result_dict[field] += "\n" + line

for key, value in result_dict.items():
    value = re.sub(r"'{2,5}","", value)

    links = re.findall(r'\[\[(.+?)\]\]', value)
    for link in links:
        word = link.split('|')[-1]
        value = value.replace(f'[[{link}]]',word)
    result_dict[key] = value
    print(key, ":", value)