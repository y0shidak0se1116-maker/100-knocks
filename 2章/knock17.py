names = set()

with open('popular-names.txt', 'r') as f:
    for row in f:
        name = row.split("\t")[0]
        names.add(name)

for name in sorted(names):
    print(name)

#実行確認： cut -f 1 popular-names.txt | sort | uniq