class GatoDAAC:
    def __init__(self, nombre, energia=80):
        self.nombre = nombre
        self.energia = energia

    def maullar(self):
        print(f"{self.nombre}: Miau!")
        self.energia -= 3

    def comer(self):
        print(f"{self.nombre} está comiendo...")
        self.energia += 10

    def estado(self):
        print(f"{self.nombre} tiene {self.energia}% de energía")

mi_gatoDAAC = GatoDAAC("Misu")
mi_gatoDAAC.estado()
mi_gatoDAAC.maullar()
mi_gatoDAAC.maullar()
mi_gatoDAAC.estado()
mi_gatoDAAC.comer()
mi_gatoDAAC.estado()
