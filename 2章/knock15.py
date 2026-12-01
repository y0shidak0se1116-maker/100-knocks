with open('popular-names.txt', 'r') as f:
    lines = f.readlines()
    n = 10
    a = len(lines) // n

    for i in range(n):
        with open(f"output_{i}.txt", 'w') as f1:
            f1.writelines(lines[0+a*i:a*(i+1)])

#実行確認： split -l 278 popular-names.txt