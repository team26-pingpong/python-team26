class Character:
    def __init__(self, name, health=100, attack_power=15):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")
        if health <= 0:
            raise ValueError("Starting health must be greater than 0.")
        if attack_power < 0:
            raise ValueError("Attack power cannot be negative.")

        self._name = name.strip()
        self._health = health
        self._max_health = health
        self._attack_power = attack_power
        self._inventory = []

    def add_item(self, item):
        if not isinstance(item, str) or not item.strip():
            raise ValueError("Item must be a non-empty string.")
        self._inventory.append(item.strip())

    def take_damage(self, amount):
        if amount < 0:
            raise ValueError("Damage cannot be negative.")
        self._health = max(0, self._health - amount)

    def heal(self, amount):
        if amount < 0:
            raise ValueError("Heal amount cannot be negative.")
        if self._health == 0:
            raise RuntimeError(f"{self._name} is knocked out and cannot be healed.")
        self._health = min(self._max_health, self._health + amount)

    def attack(self, target):
        if not isinstance(target, Character):
            raise TypeError("Target must be a Character.")
        if self._health == 0:
            raise RuntimeError(f"{self._name} is knocked out and cannot attack.")
        target.take_damage(self._attack_power)
        return f"{self._name} hits {target._name} for {self._attack_power} damage!"

    def get_status(self):
        return (self._health, self._max_health, list(self._inventory))

    def __str__(self):
        return f"Character({self._name}, HP: {self._health}/{self._max_health})"


class Mage(Character):
    def __init__(self, name, health=80, attack_power=10, mana=50, spell_cost=15):
        super().__init__(name, health=health, attack_power=attack_power)
        if mana < 0 or spell_cost <= 0:
            raise ValueError("Mana must be >= 0 and spell_cost must be > 0.")
        self._mana = mana
        self._max_mana = mana
        self._spell_cost = spell_cost

    def restore_mana(self, amount):
        if amount < 0:
            raise ValueError("Mana amount cannot be negative.")
        self._mana = min(self._max_mana, self._mana + amount)

    def cast_fireball(self, target):
        if not isinstance(target, Character):
            raise TypeError("Target must be a Character.")
        if self._health == 0:
            raise RuntimeError(f"{self._name} is knocked out and cannot cast spells.")
        if self._mana < self._spell_cost:
            raise RuntimeError(f"{self._name} does not have enough mana.")

        self._mana -= self._spell_cost
        spell_damage = self._attack_power * 2
        target.take_damage(spell_damage)
        return (
            f"{self._name} casts Fireball on {target._name} for {spell_damage} damage! "
            f"(Mana left: {self._mana})"
        )

    def __str__(self):
        return (
            f"Mage({self._name}, HP: {self._health}/{self._max_health}, "
            f"MP: {self._mana}/{self._max_mana})"
        )


class Archer(Character):
    def __init__(self, name, health=50, attack_power=20, quiver=0.0):
        super().__init__(name=name, health=health, attack_power=attack_power)
        self._quiver = quiver
        if not isinstance(quiver, (float, int)):
            raise my_custom_err("Quiver cannot be negative and have to be a number.")
        if quiver < 0 or quiver > 100:
            raise ValueError("Quiver value have to be in between 0 and 100.")
    def shot_arrow(self, target):
        if not isinstance(target, Character):
            raise TypeError("Target must be a Character.")
        if self._health == 0:
            raise RuntimeError(f"{self._name} is knocked out and cannot attack.")
        ### important: dont touch general variables
        damage = self._attack_power - 15*(self._quiver / 100)
        target.take_damage(damage)
        return f"{self._name} hit {target._name} for {damage} damage!"

class my_custom_err(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)


# --- Example usage & edge-case checks ---
warrior = Character("Kael", health=120, attack_power=20)
mage = Mage("Lyra", health=80, attack_power=12, mana=35, spell_cost=15)
archer = Archer("Zet", health=50, attack_power=20, quiver= 0.0)
warrior.add_item("Iron Shield")
mage.add_item("Mana Potion")
archer.add_item("Arch and Arrows")

print(archer.shot_arrow(warrior))
print(warrior.attack(mage))
print(mage.cast_fireball(warrior))
print(warrior)
print(mage)

for action in [
    lambda: mage.cast_fireball(warrior),  # mana: 35 -> 20
    lambda: mage.cast_fireball(warrior),  # mana: 20 -> 5
    lambda: mage.cast_fireball(warrior),  # should raise RuntimeError (not enough mana)
]:
    try:
        print(action())
    except RuntimeError as err:
        print("Caught error:", err)