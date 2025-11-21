from Clase_Animal import Animal

# clase hija perro
class Animal_Perro(Animal):
    def __init__(self,Nombre,Edad,Habitat,Dieta,Tamaño,Color,Genero):
        super().__init__(Nombre,Edad,Habitat,Dieta,Tamaño,Color)
        self.Genero = Genero
        
    def instintos(self):
        print("el perro utiliza sus instintos")
        
    def descanso(self):
        print("el perro esta descansando")
        
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"el perro es: {self.Genero}")
