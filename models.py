class FitnessTracker:
    def __init__(self, user_name):
        """Инициализиране на обекта с име и празни данни."""
        self.user_name = user_name
        self.exercises = []  # Списък за тренировките
        self.total_steps = 0  # Променлива за крачкомера

    def add_exercise(self, name, weight, reps):
        """Метод за добавяне на упражнение в списъка."""
        exercise = {
            "name": name,
            "weight": weight,
            "reps": reps,
            "volume": weight * reps
        }
        self.exercises.append(exercise)
        return f"Успешно добавено: {name}"

    def add_steps(self, steps):
        """Метод за актуализиране на крачкомера."""
        if steps > 0:
            self.total_steps += steps
            return True
        return False

    def calculate_bmi(self, weight, height):
        """Метод за изчисляване на Индекс на телесна маса (ИТМ)."""
        if height <= 0:
            return "Невалидна височина."
        bmi = weight / (height ** 2)
        
        if bmi < 18.5:
            category = "Поднормено тегло"
        elif 18.5 <= bmi < 25:
            category = "Нормално тегло"
        elif 25 <= bmi < 30:
            category = "Наднормено тегло"
        else:
            category = "Затлъстяване"
        return bmi, category

    def get_sorted_exercises(self):
        """Метод за сортиране на упражненията по повдигнат обем (от най-тежкото)."""
        return sorted(self.exercises, key=lambda x: x['volume'], reverse=True)