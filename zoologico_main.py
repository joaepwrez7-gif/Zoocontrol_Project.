# -------------------------------
# CLASE BASE
# -------------------------------
class Animal:
    def __init__(self, identificador, especie, peso):
        self.__identificador = identificador
        self.__especie = especie
        self.__peso = peso

    def get_identificador(self):
        return self.__identificador

    def get_especie(self):
        return self.__especie

    def get_peso(self):
        return self.__peso

    def set_peso(self, nuevo_peso):
        if nuevo_peso > 0:
            self.__peso = nuevo_peso
        else:
            print("Error: Peso inválido")

    def mostrar_info(self):
        return f"[{self.__identificador}] {self.__especie} - {self.__peso} kg"

    def calcular_racion_diaria(self):
        return 0


# -------------------------------
# MAMIFERO
# -------------------------------
class Mamifero(Animal):
    def __init__(self, identificador, especie, peso, meses_gestacion):
        super().__init__(identificador, especie, peso)
        self.__meses_gestacion = meses_gestacion

    def calcular_racion_diaria(self):
        return self.get_peso() * 0.05


# -------------------------------
# REPTIL
# -------------------------------
class Reptil(Animal):
    def __init__(self, identificador, especie, peso, es_venenoso):
        super().__init__(identificador, especie, peso)
        self.__es_venenoso = es_venenoso

    def calcular_racion_diaria(self):
        return 2


# -------------------------------
# INVENTARIO
# -------------------------------
class ItemInventario:
    def __init__(self, codigo, nombre, cantidad):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__cantidad = cantidad

    def get_nombre(self):
        return self.__nombre

    def get_cantidad(self):
        return self.__cantidad

    def set_cantidad(self, nueva_cantidad):
        if nueva_cantidad >= 0:
            self.__cantidad = nueva_cantidad

    def gestionar_uso(self):
        return "Uso genérico"


# -------------------------------
# ALIMENTO
# -------------------------------
class Alimento(ItemInventario):
    def __init__(self, codigo, nombre, cantidad, tipo_dieta):
        super().__init__(codigo, nombre, cantidad)
        self.__tipo_dieta = tipo_dieta

    def consumir(self, cantidad_usada):
        stock = self.get_cantidad()
        if cantidad_usada <= stock:
            self.set_cantidad(stock - cantidad_usada)
            return f"Se consumieron {cantidad_usada}. Stock restante: {self.get_cantidad()}"
        else:
            return "No hay suficiente alimento"


# -------------------------------
# FUNCIÓN PRINCIPAL
# -------------------------------
def alimentar_animal(animal, alimento):
    print("\n--- PROCESO DE ALIMENTACIÓN ---")
    print(animal.mostrar_info())

    racion = animal.calcular_racion_diaria()
    print("Ración:", racion)

    resultado = alimento.consumir(racion)
    print(resultado)


# -------------------------------
# PRUEBA
# -------------------------------
leon = Mamifero("M001", "León", 200, 3)
cobra = Reptil("R001", "Cobra", 5, True)

carne = Alimento("AL01", "Carne", 100, "Carnívoro")

alimentar_animal(leon, carne)
alimentar_animal(cobra, carne)