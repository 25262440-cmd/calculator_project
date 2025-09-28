def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Неверный ввод. Введите число (например 3.14 или 5).")

def calculator():
    while True:
        print("\nВыберите операцию:")
        print("1) +  2) -  3) *  4) /  0) Выйти")
        op = input("Номер операции: ").strip()
        if op == '0':
            print("Выход.")
            break
        if op not in ('1','2','3','4'):
            print("Неправильный выбор. Попробуйте снова.")
            continue

        a = get_number("Введите первое число: ")
        b = get_number("Введите второе число: ")

        if op == '1':
            res = a + b
        elif op == '2':
            res = a - b
        elif op == '3':
            res = a * b
        elif op == '4':
            if b == 0:
                print("Ошибка: деление на ноль невозможно.")
                continue
            res = a / b

        print("Результат:", res)

if __name__ == "__main__":
    calculator()
