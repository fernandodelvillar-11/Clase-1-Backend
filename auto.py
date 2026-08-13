
class Auto:
    def __init__(self, marca, modelo, color, num_puertas, tiene_aire):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.num_puertas = num_puertas
        self.tiene_aire = tiene_aire

    def mostrar_info(self):
        print("Marca :", self.marca)
        print("Modelo :", self.modelo)
        print("Color :", self.color)
        print("Num Puertas :", self.num_puertas)
        print("Tiene Aire :", self.tiene_aire)


    def es_auto_familiar(self):
        if self.num_puertas >=4:
            return True
        else:
            return False




autoUno = Auto("Toyota", "Yaris", "Blanco", 4, True)
autoDos = Auto("Ford", "Mustang", "Amarillo", 2, True)    

autoUno.mostrar_info()

autoUno.es_auto_familiar()
resultado = autoUno.es_auto_familiar()
print(resultado)

autoDos.mostrar_info()
print(autoDos.es_auto_familiar())

autoUno.color = "verde"

autoUno.mostrar_info()