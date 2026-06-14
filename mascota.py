# Clase Mascota

class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método 1
    def presentarse(self):
        print(f"Hola, soy {self.nombre}, un(a) {self.especie} de {self.edad} años.")

    # Método 2
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(f"{self.nombre} dice: ¡Guau guau!")
        elif self.especie.lower() == "gato":
            print(f"{self.nombre} dice: ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido.")


# Creación de objetos
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Luna", "Gato", 2)

# Uso de los métodos
mascota1.presentarse()
mascota1.hacer_sonido()

print()

mascota2.presentarse()
mascota2.hacer_sonido()