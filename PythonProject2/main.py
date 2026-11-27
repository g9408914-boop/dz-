from heroes import Hero
from enemies import Enemy

# Створюємо 2 героїв
knight = Hero("Лицар", 140, 22, armor=12)
archer = Hero("Лучник", 90, 30, armor=4)

# Створюємо 3 ворогів з різними характеристиками
slime = Enemy("Слизень", 35, 5, armor=0, difficulty="Легкий")
vampire = Enemy("Вампір", 110, 24, armor=8, difficulty="Середній")
demon = Enemy("Повелитель безодні", 300, 50, armor=18, difficulty="Бос")

print("=== ГЕРОЇ ===")
knight.show_info()
archer.show_info()

print("\n=== ВОРОГИ ===")
slime.show_info()
vampire.show_info()
demon.show_info()
