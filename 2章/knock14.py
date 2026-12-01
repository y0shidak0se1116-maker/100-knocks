with open('popular-names.txt', 'r') as f:
    for _ in range(10):
        row = f.readline()
        list = row.split("\t")
        print(list[0])

#実行確認： head -n 10 popular-names.txt | cut -f 1