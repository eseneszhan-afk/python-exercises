
import math

n = int(input("Введите натуральное число n: "))

if n <= 0:
    print("Ошибка: число должно быть натуральным.")
else:
    result = []

    for q in range(2, math.isqrt(n) + 1):
        if n % (q ** 2) == 0 and n % (q ** 3) != 0:
            result.append(q)

    if result:
        print("Подходящие значения q:", result)
    else:
        print("Подходящих значений q нет.")
