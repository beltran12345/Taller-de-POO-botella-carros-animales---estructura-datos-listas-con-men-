from Clase_Animal import Animal

# clase hija gato
class Animal_Gato(Animal):
    def __init__(self,Nombre,Edad,Habitat,Dieta,Tamaño,Color,que_caza):
        super().__init__(Nombre,Edad,Habitat,Dieta,Tamaño,Color)
        self.que_caza = que_caza
        
    def sueño(self):
        print("el gato duerme aveces")
    
    def interaccion_social(self):
        print("el gato interactua con otros gatos ")
    
    def mostar_informacion(self):
        super().mostrar_informacion()
        print(f"el gato caza {self.que_caza} ")
