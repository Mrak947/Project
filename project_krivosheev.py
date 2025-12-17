def main():
    """Основная функция программы"""
    
    print("=== КАЛЬКУЛЯТОР ЗАРАБОТНОЙ ПЛАТЫ ===\n")
    
    # Бесконечный цикл для многократного использования калькулятора
    while True:
        print("\n" + "="*40)
        print("Введите данные для расчета (или 'выход' для завершения):")
        
        # Запрос часовой ставки
        while True:
            rate_input = input("Часовая ставка (руб./час): ").strip()
            if rate_input.lower() == 'выход':
                print("Программа завершена.")
                return
            try:
                hourly_rate = float(rate_input)
                if hourly_rate <= 0:
                    print("Ошибка: ставка должна быть больше 0")
                    continue
                break
            except ValueError:
                print("Ошибка: введите число")
        
        # Запрос количества отработанных часов
        while True:
            hours_input = input("Отработано часов: ").strip()
            if hours_input.lower() == 'выход':
                print("Программа завершена.")
                return
            try:
                hours_worked = float(hours_input)
                if hours_worked < 0:
                    print("Ошибка: часы не могут быть отрицательными")
                    continue
                break
            except ValueError:
                print("Ошибка: введите число")
        
        # Запрос премии (необязательно)
        while True:
            bonus_input = input("Премия (руб., оставьте пустым если нет): ").strip()
            if bonus_input.lower() == 'выход':
                print("Программа завершена.")
                return
            if bonus_input == "":
                bonus = 0.0
                break
            try:
                bonus = float(bonus_input)
                if bonus < 0:
                    print("Ошибка: премия не может быть отрицательной")
                    continue
                break
            except ValueError:
                print("Ошибка: введите число")
        
        # Расчет основной зарплаты
        if hours_worked <= 40:
            # Обычные часы (без сверхурочных)
            regular_pay = hours_worked * hourly_rate
            overtime_pay = 0.0
        else:
            # Расчет с сверхурочными (в 1.5 раза больше ставки)
            regular_pay = 40 * hourly_rate
            overtime_hours = hours_worked - 40
            overtime_pay = overtime_hours * hourly_rate * 1.5
        
        # Общая зарплата до вычетов
        total_before_tax = regular_pay + overtime_pay + bonus
        
        # Расчет налога НДФЛ (13%)
        tax_rate = 0.13
        tax_amount = total_before_tax * tax_rate
        
        # Зарплата на руки
        net_salary = total_before_tax - tax_amount
        
        # Вывод результатов
        print("\n" + "="*40)
        print("РАСЧЕТ ЗАРПЛАТЫ:")
        print(f"Часовая ставка: {hourly_rate:.2f} руб./час")
        print(f"Отработано часов: {hours_worked:.1f} ч")
        
        if hours_worked > 40:
            print(f"  - Обычные часы: 40 ч")
            print(f"  - Сверхурочные: {hours_worked - 40:.1f} ч")
        
        print(f"\nОбычные часы: {regular_pay:.2f} руб.")
        if overtime_pay > 0:
            print(f"Сверхурочные: {overtime_pay:.2f} руб.")
        if bonus > 0:
            print(f"Премия: {bonus:.2f} руб.")
        
        print(f"\nИтого до вычетов: {total_before_tax:.2f} руб.")
        print(f"НДФЛ (13%): {tax_amount:.2f} руб.")
        print("="*40)
        print(f"ЗАРПЛАТА К ВЫДАЧЕ: {net_salary:.2f} руб.")
        print("="*40)
        
        # Предложение продолжить
        while True:
            choice = input("\nРассчитать еще раз? (да/нет): ").strip().lower()
            if choice in ['да', 'д', 'yes', 'y']:
                break
            elif choice in ['нет', 'н', 'no', 'n', 'выход']:
                print("Спасибо за использование калькулятора!")
                return
            else:
                print("Пожалуйста, введите 'да' или 'нет'")

# Запуск программы
if __name__ == "__main__":
    main()