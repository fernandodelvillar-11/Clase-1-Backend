

class Libro:
    def __init__(self, titulo, autor, genero, num_paginas):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.num_paginas = num_paginas


    def mostrar_libro(self):
        print("Título :", self.titulo)
        print("Autor :", self.autor)
        print("Género :", self.genero)
        print("Num Páginas :", self.num_paginas)

    def libro_extenso(self):
        if self.num_paginas > 1000:
            print(f'El libro es súper extenso, tiene: {self.num_paginas} páginas ')
        else:
            print(f'El libro no es tan extenso, solo tiene: {self.num_paginas} páginas')
    
libroUno = Libro("Spiderman Libro", "Stan Lee", "Comic", 1100)

libroUno.mostrar_libro()

# print(libroUno.libro_extenso())
# print(libroUno.mostrar_libro())