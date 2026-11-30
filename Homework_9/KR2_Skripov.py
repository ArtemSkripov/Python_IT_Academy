class Warrior:
    def __init__(self):
        self._health = 30
        self.attack = 5

    @property
    def health(self):
        return self._health

    @health.setter
    def health(self, new_health):
        if new_health < 0:
            self._health = 0
        else:
            self._health = new_health

    @property
    def is_alive(self):
        if self._health > 0:
            return True
        else:
            return False

    def take_damage(self, damage):
        self.health = self._health - damage

    def attack_target(self, target):
        target.take_damage(self.attack)
        
    def __str__(self):
        return f'Warrior HP {self.health}, ATK {self.attack}'
    
    def __add__(self, number):
        if isinstance(self, Fighter):
            new_warrior = Fighter()
        elif isinstance(self, Mage):
            new_warrior = Mage()
        elif isinstance(self, Paladin):
            new_warrior = Paladin()
        else:
            new_warrior = Warrior()
        new_warrior.health = self.health + number
        new_warrior.attack = self.attack + number
        return new_warrior

    def __mul__(self, number):
        if isinstance(self, Fighter):
            new_warrior = Fighter()
        elif isinstance(self, Mage):
            new_warrior = Mage()
        elif isinstance(self, Paladin):
            new_warrior = Paladin()
        else:
            new_warrior = Warrior()
        new_warrior.health = self.health * number
        new_warrior.attack = self.attack * number
        return new_warrior


class Fighter(Warrior):
    def __init__(self):
        super().__init__()
        self.attack = 7
        
    def __str__(self):
        return f'Fighter HP {self.health}, ATK {self.attack}'

class Mage(Warrior):
    def __init__(self):
        super().__init__()
        self.magic = 6

    def take_damage(self, damage):
        resist_damage = damage - self.magic
        if resist_damage < 0:
            resist_damage = 0
        super().take_damage(resist_damage)

    def attack_target(self, target):
        if target.attack < self.magic:
            total_damage = self.attack + self.magic
        else:
            total_damage = self.attack
        target.take_damage(total_damage)
    
    def __str__(self):
        return f'Mage HP {self.health}, ATK {self.attack}, MAG {self.magic}'


class Paladin(Warrior):
    def __init__(self):
        super().__init__()
        self._health = 50
        self.attack = 6

    def attack_target(self, target):
        super().attack_target(target)
        heal = self.attack * 0.2
        new_health = self.health + heal
        if new_health > 50:
            self.health = 50
        else:
            self.health = new_health
    
    def __str__(self):
        return f'Paladin HP {self.health}, ATK {self.attack}'

def fight(unit1, unit2):
    while unit1.is_alive and unit2.is_alive:
        unit1.attack_target(unit2)
        if unit2.is_alive:
            unit2.attack_target(unit1)
    if unit1.is_alive:
        return True
    else:
        return False

class Army:
    def __init__(self):
        self.members = []

    def add_members(self, unit_class, count):
        for i in range(count):
            warrior = unit_class()
            self.members.append(warrior)

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index < len(self.members):
            warrior = self.members[self.index]
            self.index = self.index + 1
            return warrior
        else:
            raise StopIteration

    def __len__(self):
        return len(self.members)

    def __getitem__(self, index):
        return self.members[index]

    def __add__(self, number):
        new_army = Army()
        for warrior in self.members:
            new_warrior = warrior + number
            new_army.members.append(new_warrior)
        return new_army

    def __mul__(self, number):
        new_army = Army()
        for warrior in self.members:
            new_warrior = warrior * number
            new_army.members.append(new_warrior)
        return new_army

    @property
    def total_health(self):
        total = 0
        for warrior in self.members:
            total = total + warrior.health
        return total

    @property
    def total_attack(self):
        total = 0
        for warrior in self.members:
            total = total + warrior.attack
        return total

    @property
    def alive_members(self):
        count = 0
        for warrior in self.members:
            if warrior.is_alive:
                count = count + 1
        return count

War = Warrior()
Fig = Fighter()
Mag = Mage()
Pal = Paladin()
print(War, Fig, Mag, Pal)
War.health = -15
print(War.health)
# Fig.take_damage(100)
# print(Fig.health)
# print(Fig.is_alive)
Mag.take_damage(10)
print(Mag.health)
Mag.take_damage(3)
print(Mag.health)

Pal.take_damage(10)
print(Pal.health)
Pal.attack_target(Mag)
print(Pal.health)

Pal.attack_target(Mag)
print(Pal.health)

print(fight(Pal, Fig))
print(Pal.is_alive)
print(Fig.is_alive)

up_Mag = Mag + 5
print(Mag)
print(up_Mag)

army = Army()
army.add_members(Fighter, 2)
army.add_members(Mage, 4)
army.add_members(Paladin, 3)

print(len(army))
for unit in army:
    print(unit)

print(army[0])
print(len(army[1:3]))

orda = army * 2
print(army.total_health)
print(orda.total_health)
print(orda.total_attack)
print(orda.alive_members)
orda[0].health = 0
print(orda.total_health)
print(orda.alive_members)