with open('popular-names.txt', 'r') as f:
    count = sum(1 for line in f)

print(count)

#実行確認： wc -l popular-names.txt