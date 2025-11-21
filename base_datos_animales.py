class base_datos_animales:
    def __init__(self):
        self.lista_animales = []
        
    def ingresar_animal(self,nuevo_animal):
        self.lista_animales.append(nuevo_animal)
        print("animal ingresado con exito")
        
    def eliminar_animal(self,indice):
        if 0 <= indice < len (self.lista_animales):
            self.lista_animales.pop(indice)
            print("el animal fue eliminado correctamente")
        else:
            print("no se encontro un animal registrado con ese numero")
            
    def mostar_informacion(self):
        if not self.lista_animales:
            print("no hay animales creados")
        else:
            for obj in self.lista_animales:
                print(obj.mostar_informacion()) 
