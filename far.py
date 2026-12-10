import random
import math

# Размерность тестового набора
N = 7

# Количество тестовых наборов
q = 5

# Список для хранения тестовых наборов
tests = []

# Генерируем первый случайный набор
first_test = [random.randint(0, 1) for _ in range(N)]
tests.append(first_test)

print("Начальный набор T0:", first_test)

# Генерируем остальные тестовые наборы
for i in range(1, q):

    centroid = []
    binary_centroid = []
    new_test = []

    for j in range(N):

        # Вычисляем среднее значение столбца
        average = sum(test[j] for test in tests) / len(tests)
        centroid.append(average)

        # Округляем значение центроида
        if average < 0.5:
            bit = 0
        elif average > 0.5:
            bit = 1
        else:
            # При равенстве 0.5 выбираем бит случайно
            bit = random.randint(0, 1)

        binary_centroid.append(bit)

        # Инвертируем полученный бит
        new_test.append(1 - bit)

    # Добавляем новый набор в список
    tests.append(new_test)

    # Выводим промежуточные результаты
    print(f"\nФормирование T{i}:")
    print("Центроид:", [round(x, 3) for x in centroid])
    print("Двоичный центроид:", binary_centroid)
    print("Новый набор:", new_test)

# Выводим итоговые тестовые наборы
print("\nТестовые наборы FAR:")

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
print("\nОценка тестовых наборов FAR:")
print(f"Количество наборов: {q}")
print(f"Количество уникальных наборов: {unique_tests}")
print(f"Минимальное расстояние: {min(distances)}")
print(f"Максимальное расстояние: {max(distances)}")
print(f"Среднее расстояние: {THD / len(distances):.3f}")
print(f"Суммарное расстояние Хэмминга (THD): {THD}")
print(f"Суммарное декартово расстояние (TCD): {TCD:.3f}")