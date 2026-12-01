with open('popular-names.txt', 'r') as f:
    lines = f.readlines()

sorted_lines = sorted(lines, key=lambda x: int(x.split("\t")[2]), reverse=True)

for row in sorted_lines:
    print(row, end="")

#実行確認： sort -k 3,3 -rn popular-names.txt