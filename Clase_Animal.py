class Animal:
    def __init__(self,nombre, edad, habitat, dieta, tamaño, color):
        self.nombre = nombre
        self.edad = edad
        self.habitat = habitat
        self.dieta = dieta
        self.tamaño = tamaño 
        self.color = color
        
    def moverse(self):
        print("El animal se esta moviendo")
        
    def Comunicacion(self):
        print("el animal se esta comunicando")
        
    def reproduccion(self):
        print("el animal se reproduce normalmente")
        
    def Alimentarse(self):
        print("el animal se alimenta normal")
    
    def Adaptacion(self):
        print("el animal se esta adaptando") 
    
    def mostrar_informacion(self):
        print(f"nombre: {self.nombre}")
        print(f"edad: {self.edad}")
        print(f"habitat: {self.habitat}")
        print(f"dieta: {self.dieta}")
        print(f"tamaño: {self.tamaño}")
        print(f"color: {self.color}")
