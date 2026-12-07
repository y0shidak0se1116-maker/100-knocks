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
    if re.search(r'\{\{基礎情報', line): #knock 25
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
    value = re.sub(r"'{2,5}","", value) #knock 26

    templates = re.findall(r'\{\{(.+?)\}\}', value) #knock 28 (先に{{...}}を処理する)
    for temp in templates:
        if temp.startswith('lang|'):
            value = value.replace('{{' + temp + '}}', temp.split('|')[-1])
        elif temp.startswith('仮リンク|'):
            value = value.replace('{{' + temp + '}}',temp.split('|')[1])
    value = re.sub(r'\{\{.+?\}\}', "", value)

    links = re.findall(r'\[\[(.+?)\]\]', value) #knock 27
    for link in links:
        word = link.split('|')[-1]
        value = value.replace(f'[[{link}]]',word)

    value = re.sub(r'\<.+?\>', "", value)
    value = re.sub(r'\[.+?\]', "", value)
    value = re.sub(r'\*+', "", value)
    
    result_dict[key] = value
    print(key, ":", value)