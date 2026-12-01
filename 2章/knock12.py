print("末尾から出力する行数を入力してください。")
n = int(input())

with open('popular-names.txt', 'r') as f:
    lines = f.readlines()
for  line in lines[-n:]:
    print(line, end = "")

#実行確認： tail -n 10 popular-names.txt