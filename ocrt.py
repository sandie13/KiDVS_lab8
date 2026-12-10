import random
import math

# Размерность тестового набора
N = 8

# Определяем количество тестовых наборов
m = int(math.log2(N))
q = 2 * (m + 1)

# Формируем исходную матрицу масок
M = []

# Размер первого блока равен N
block_size = N

while block_size >= 1:

    # Формируем строку из чередующихся
    # нулевых и единичных блоков
    row = [(j // block_size) % 2 for j in range(N)]

    # Добавляем строку в матрицу
    M.append(row)

    # Добавляем инверсию строки
    M.append([1 - bit for bit in row])

    # Уменьшаем размер блока в два раза
    block_size //= 2

print("Исходная матрица M:")

for row in M:
    print(*row)

# Формируем случайный порядок столбцов
columns = list(range(N))
random.shuffle(columns)

# Перемешиваем столбцы матрицы
M_star = [[row[j] for j in columns] for row in M]

print("\nПеремешанная матрица M*:")

for row in M_star:
    print(*row)

# Генерируем первый случайный тестовый набор
T0 = [random.randint(0, 1) for _ in range(N)]

print("\nНачальный набор T0:")
print(*T0)

# Формируем тестовые наборы операцией XOR
tests = []

for row in M_star:

    # Выполняем XOR начального набора и маски
    test = [T0[j] ^ row[j] for j in range(N)]
    tests.append(test)

# Выводим итоговые тестовые наборы
print("\nТестовые наборы OCRT:")

for i, test in enumerate(tests):
    print(f"T{i}: {''.join(map(str, test))}")


# Функция вычисления расстояния Хэмминга
def hamming_distance(test1, test2):
    distance = 0

    # Сравниваем соответствующие биты двух наборов
    for j in range(N):
        if test1[j] != test2[j]:
            distance += 1

    return distance


# Формируем матрицу расстояний Хэмминга
matrix = []

for i in range(q):
    row = []

    for j in range(q):
        distance = hamming_distance(tests[i], tests[j])
        row.append(distance)

    matrix.append(row)

# Выводим матрицу расстояний
print("\nМатрица расстояний Хэмминга:")

print("     ", end="")
for i in range(q):
    print(f"T{i: <4}", end="")
print()

for i in range(q):
    print(f"T{i:<4}", end="")

    for distance in matrix[i]:
        print(f"{distance:<5}", end="")

    print()

# Собираем расстояния между всеми парами наборов
distances = []

for i in range(q):
    for j in range(i + 1, q):
        distances.append(matrix[i][j])

# Вычисляем суммарное расстояние Хэмминга
THD = sum(distances)

# Вычисляем суммарное декартово расстояние
TCD = sum(math.sqrt(d) for d in distances)

# Определяем количество уникальных наборов
unique_tests = len(set(tuple(test) for test in tests))

# Выводим итоговые характеристики
print("\nОценка тестовых наборов OCRT:")
print(f"Количество наборов: {q}")
print(f"Количество уникальных наборов: {unique_tests}")
print(f"Минимальное расстояние: {min(distances)}")
print(f"Максимальное расстояние: {max(distances)}")
print(f"Среднее расстояние: {THD / len(distances):.3f}")
print(f"Суммарное расстояние Хэмминга (THD): {THD}")
print(f"Суммарное декартово расстояние (TCD): {TCD:.3f}")