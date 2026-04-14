a = set(open("a.txt").read().strip().split(","))
b = set(open("b.txt").read().strip().split(","))

list_oper = ["Пересечение", "Объединение", "Разность", "Симметрическая разность"]

print("Выберите операцию:")
for n, i in enumerate(list_oper, 1):
    print(f"{n}. {i}")

print("Для остановки вычислений введите 0")
while True:
    try:
        choice = int(input("Введите номер операции (1-4): "))
        if choice == 1:
            result = a & b
        elif choice == 2:
            result = a | b
        elif choice == 3:
            result = a - b
        elif choice == 4:
            result = a ^ b
        elif choice == 0:
            break
        print(f"Результат: {result}")
    except ValueError:
        print("Неверный ввод!")
