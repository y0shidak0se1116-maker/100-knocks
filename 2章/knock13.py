with open('popular-names.txt', 'r') as f:
    for _ in range(10):
        line = f.readline()
        result_line = line.replace("\t", " ")
        print(result_line, end="")

#実行確認： head -n 10 popular-names.txt | sed 's/\t/ /g'