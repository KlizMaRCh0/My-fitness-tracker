from models import FitnessTracker

def main():
    print("--- ДОБРЕ ДОШЛИ ВЪВ ВАШИЯ ПЕРСОНАЛЕН ФИТНЕС ТРАКЕР ---")
    user_name = input("Моля, въведете Вашето име: ")
    
    # Създаване на обект от класа FitnessTracker
    tracker = FitnessTracker(user_name)

    while True:
        print(f"\n--- МЕНЮ ЗА {user_name.upper()} ---")
        print("1. Добави упражнение")
        print("2. Добави крачки (Крачкомер)")
        print("3. Изчисли ИТМ (BMI)")
        print("4. Виж статистика и сортирани упражнения")
        print("5. Изход")
        
        choice = input("Изберете опция (1-5): ")

        if choice == "1":
            try:
                name = input("Име на упражнение: ")
                weight = float(input("Тежест (кг): "))
                reps = int(input("Повторения: "))
                print(tracker.add_exercise(name, weight, reps))
            except ValueError:
                print("Грешка: Въведете валидни числа!")

        elif choice == "2":
            try:
                steps = int(input("Брой нови крачки: "))
                if tracker.add_steps(steps):
                    print(f"Общо крачки до момента: {tracker.total_steps}")
                else:
                    print("Моля, въведете положително число.")
            except ValueError:
                print("Грешка: Въведете цяло число!")

        elif choice == "3":
            try:
                w = float(input("Тегло (кг): "))
                h = float(input("Височина (метра, напр. 1.85): "))
                bmi_value, cat = tracker.calculate_bmi(w, h)
                print(f"Вашият ИТМ е {bmi_value:.2f} - Категория: {cat}")
            except ValueError:
                print("Грешка: Въведете валидни стойности!")

        elif choice == "4":
            print(f"\nСТАТИСТИКА ЗА {user_name}:")
            print(f"Общо крачки: {tracker.total_steps}")
            
            # Условна проверка за целта от крачки
            if tracker.total_steps >= 10000:
                print("Браво! Постигнахте целта от 10,000 крачки!")
            
            exercises = tracker.get_sorted_exercises()
            if not exercises:
                print("Все още няма добавени упражнения.")
            else:
                print("Упражнения (сортирани по обем):")
                for ex in exercises:
                    print(f"- {ex['name']}: {ex['volume']} кг обем ({ex['weight']}кг x {ex['reps']})")

        elif choice == "5":
            print("Благодарим Ви, че използвахте приложението. Успешна тренировка!")
            break
        else:
            print("Невалиден избор. Опитайте отново.")

if __name__ == "__main__":
    main() 