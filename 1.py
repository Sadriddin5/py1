# 1
def task1():
    arr = list(map(int, input().split()))
    res = []
    for i in range(len(arr)):
        left = arr[i - 1] if i > 0 else -10 ** 9
        right = arr[i + 1] if i < len(arr) - 1 else -10 ** 9
        if arr[i] > left and arr[i] > right:
            res.append(i + 1)
    print(*res if res else [])


# 2
def task2():
    rows = int(input())
    cols = int(input())
    matrix = [list(map(int, input().split())) for _ in range(rows)]

    for j in range(cols):
        neg_idx = None
        zero_idx = None

        for i in range(rows):
            if matrix[i][j] < 0 and neg_idx is None:
                neg_idx = i

        for i in range(rows - 1, -1, -1):
            if matrix[i][j] == 0:
                zero_idx = i
                break

        if neg_idx is not None and zero_idx is not None:
            matrix[neg_idx][j], matrix[zero_idx][j] = matrix[zero_idx][j], matrix[neg_idx][j]

    for row in matrix:
        print(*row)


# 3
def task3():
    arr = list(map(int, input().split()))
    cnt = 0
    for i in range(len(arr)):
        if i == 0 or arr[i] != arr[i - 1]:
            cnt += 1
    print(cnt)


# 4
def task4():
    n = int(input())
    langs_list = []

    for _ in range(n):
        data = input().split()
        cnt = int(data[0])
        langs_list.append(set(data[1:]))

    all_know = set.intersection(*langs_list) if langs_list else set()
    at_least_one = set.union(*langs_list) if langs_list else set()

    print(len(all_know))
    for lang in sorted(all_know):
        print(lang)
    print(len(at_least_one))
    for lang in sorted(at_least_one):
        print(lang)


# 5
def task5():
    n = int(input())
    lat_dict = {}

    for _ in range(n):
        line = input().strip()
        eng, trans_part = line.split(" - ")
        lat_words = [w.strip() for w in trans_part.split(", ")]

        for lat in lat_words:
            if lat not in lat_dict:
                lat_dict[lat] = set()
            lat_dict[lat].add(eng)

    print(len(lat_dict))
    for lat in sorted(lat_dict.keys()):
        eng_words = sorted(lat_dict[lat])
        print(f"{lat} - {', '.join(eng_words)}")