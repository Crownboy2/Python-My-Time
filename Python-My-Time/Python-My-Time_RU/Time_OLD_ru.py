try:
    hours = int(input("Введите часы (0-23): "))
    minutes = int(input("Введите минуты (0-59): "))
    
    if hours < 0 or hours > 23 or minutes < 0 or minutes > 59:
        print("Ошибка: введите корректное время!")
    else:
        
        minutes_passed = hours * 60 + minutes
        
        total_minutes_in_day = 24 * 60
        
        minutes_left = total_minutes_in_day - minutes_passed
        
        print(f"До конца дня осталось: {minutes_left} минут")
        
except ValueError:
    print("Ошибка: введите числовые значения!")