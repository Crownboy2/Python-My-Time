# Получаем текущее время от пользователя
try:
    hours = int(input("Введите часы (0-23): "))
    minutes = int(input("Введите минуты (0-59): "))
    
    # Проверяем корректность ввода
    if hours < 0 or hours > 23 or minutes < 0 or minutes > 59:
        print("Ошибка: введите корректное время!")
    else:
        # Вычисляем сколько минут прошло с начала дня
        minutes_passed = hours * 60 + minutes
        
        # Всего минут в дне
        total_minutes_in_day = 24 * 60
        
        # Вычисляем оставшиеся минуты
        minutes_left = total_minutes_in_day - minutes_passed
        
        print(f"До конца дня осталось: {minutes_left} минут")
        
except ValueError:
    print("Ошибка: введите числовые значения!")