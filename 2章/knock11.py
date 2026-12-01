print("出力する行数を入力してください。")
n = int(input())

with open('popular-names.txt', 'r') as f:
    for _ in range(n):
        print(f.readline(), end = "")

#実行確認： head -n 10 popular-names.txt