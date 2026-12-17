camelot = ["Arthur", "Merlin", "Lancelot", "Robin", "Perceval", "Karadoc"]

for knight in camelot:
    print(knight.upper())

for index, knight in enumerate(camelot):
    print(index, knight)

for _ in range(4):
    print(f"turn left")

print("----")

value = 1
previous = 1

while value < 5000:
    print(value / previous)

    previous, value = value, value + previous


camelot = [("Arthur", "king"), ("Merlin", "wizard"),
           ("Lancelot", "knight"), ("Robin", "knight"),
           ("Perceval", "knight"), ("Karadoc", "knight")]

for name, job in camelot:
    print("Hail", name)
    if job == "wizard":
        continue
    print("He is a mighty knight")

print("----")

for name, job in camelot:
    if job == "wiard":
        break
else:
    print("You need a wizard !!!")