class Hero:
    def __init__(self, name, health, damage, armor=0):
        self.name = name
        self.health = health
        self.damage = damage
        self.armor = armor

    def show_info(self):
        print(f"Герой: {self.name} | Здоров'я: {self.health} | Шкода: {self.damage} | Броня: {self.armor}")
