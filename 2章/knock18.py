counts = {}

with open('popular-names.txt', 'r') as f:
    for row in f:
        name = row.split("\t")[0]
        counts[name] = counts.get(name,0) + 1

sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)

for name, count in sorted_counts:
    print(count, name)

#実行確認： cut -f 1 popular-names.txt | sort | uniq -c | sort -rn