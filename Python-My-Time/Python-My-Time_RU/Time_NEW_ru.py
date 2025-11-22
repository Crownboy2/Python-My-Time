def calculate_minutes_left():
    try:
        hours = int(input("Введите часы (0-23): "))
        minutes = int(input("Введите минуты (0-59): "))
        
        if hours < 0 or hours > 23 or minutes < 0 or minutes > 59:
            print("Ошибка: введите корректное время!\n")
            return False
        
        minutes_passed = hours * 60 + minutes
        minutes_left = 24 * 60 - minutes_passed
        
        print(f"До конца дня осталось: {minutes_left} минут\n")
        return True
        
    except ValueError:
        print("Ошибка: введите числовые значения!\n")
        return False

# Основной цикл программы
print("Программа для расчета минут до конца дня")
print("Для выхода введите 'выход'\n")

while True:
    result = calculate_minutes_left()
    
    # Спрашиваем, хочет ли пользователь продолжить
    if result:
        continue_calc = input("Хотите выполнить еще один расчет? (да/нет): ").lower()
        if continue_calc != 'да':
            print("До свидания!")
            break