# Superclase
class Dispositivo:
    def __init__(self, marca):
        self.marca = marca

    def encender(self):
        print(f"Encendiendo {self.marca}")


# Clase hija
class Smartwatch(Dispositivo):
    def __init__(self, marca, pasos):
        super().__init__(marca)
        self.pasos = pasos

    def encender(self):
        super().encender()
        print(f"Pasos de hoy: {self.pasos}")


# Programa principal
if __name__ == "__main__":
    # Crear objetos
    dispositivo = Dispositivo("Samsung")
    smartwatch = Smartwatch("Apple", 8500)

    # Lista con ambos objetos
    lista_dispositivos = [dispositivo, smartwatch]

    # Recorrer la lista
    for d in lista_dispositivos:
        d.encender()
        print("------")