import random

# Target
hp = 100
shield = "light" # "light", "medium", or "heavy"

# Weapon
weapon_damage = 40
headshot_multi = 1
rpm = 60

# It makes a fraction (doesn't have to add to 100)
enable_accuracy = True
head_shots = 20
body_shots = 75
missed_shots = 50

def bc(string, color):
    return f"\033[1;{color}m{string}\033[0m"
def c(string, color):
    return f"\033[{color}m{string}\033[0m"

def f(n):
    if n == int(n):
        return int(n)
    else:
        return n


b = "\033[38;2;122;122;122m"
n = "\033[0m"
orange = "38;2;255;165;0"
# Raider
shields_dict = {"light": [40, 40], "medium": [70, 42.5], "heavy": [80, 52.5]}
shield_hp = shields_dict[shield][0]
shield_eff = shields_dict[shield][1]
print("\033[1mTarget:\033[0m")
print(f"{b}HP: {bc(hp, 91)}")
print(f"{b}Shield Type: {bc(shield.title(), 34)}")
print(f"{b}Shield HP: {bc(shield_hp, 34)}")
print(f"{b}Shield Effectiveness: {bc(shield_eff, 34)}")
print()


shot_time = 1/(rpm/60)

# Weapon
print("\033[1mWeapon:\033[0m")
print(f"{b}Damage: {bc(weapon_damage, 91)}")
print(f"{b}RPM: {bc(rpm, 34)}")
print(f"{b}Time per Shot: {bc(f(shot_time), 34)} {b}seconds")
print(f"{b}Headshot Multiplier: {bc(headshot_multi, orange)}")
print()

def shot(damage):
    global hp
    global shield_hp
    global counter

    shield_damage = damage * (shield_eff/100)
    projected_shield_hp = shield_hp - shield_damage
    damage_after_shield = damage - shield_damage
    shield_hp = projected_shield_hp
    if projected_shield_hp < 0:
        damage_after_shield -= projected_shield_hp
        shield_hp = 0
    
    hp -= damage_after_shield
    counter += 1
    print(f"{b}Damage:{n}", f(damage))
    print(f"{b}Health Remaining:{n}", f(hp))
    print(f"{b}Shield Remaining:{n}", f(shield_hp))


shooting = dict(head_shots=head_shots, body_shots=body_shots, missed_shots=missed_shots)
print("\033[1mProcess:\033[0m")
counter = 0
while hp > 1 and enable_accuracy:
    shot_type = random.choices(list(shooting.keys()), weights=list(shooting.values()))[0]

    if shot_type == "head_shots":
        print("Headshot!")
        shot(weapon_damage*headshot_multi)

    elif shot_type == "body_shots":
        print("Bodyshot!")
        shot(weapon_damage)

    else:
        print("Missed :(")
        counter += 1

while hp > 1 and not enable_accuracy:
    shot(weapon_damage)



print()
print("\033[1mResults:\033[0m")
print(f"{b}Shots to Kill: {bc(counter, 31)}")
print(f"{b}TTK: {bc(f(counter*shot_time), 31)}")