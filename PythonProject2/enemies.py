class Enemy:
    def __init__(self, name, health, damage, armor=0, difficulty="Звичайний"):
        self.name = name
        self.health = health
        self.damage = damage
        self.armor = armor
        self.difficulty = difficulty

    def show_info(self):
        print(
            f"Ворог: {self.name} ({self.difficulty}) | "
            f"Здоров'я: {self.health} | Шкода: {self.damage} | Броня: {self.armor}"
        )
