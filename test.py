import random
elegir=""
name = "Juans"
salir ="no"
if name == "Juans": 
    print("Hola Juans")

lista = ["Pizza", "Pollo", "Tacos", "Ensalada", "Pupusas", "Fruta"]
print(name)

for comida in lista:
    print (comida)

while salir=="no":
    option = random.randint(0, len(lista)-1)
    print(lista[option])
    salir=input("Deseas salir: ")
