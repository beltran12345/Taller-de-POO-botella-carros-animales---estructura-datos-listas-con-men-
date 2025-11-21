from clase_hija_animal_perro import Animal_Perro
from clase_hija_animal_gato import Animal_Gato

# codigo principal
# se crea la instancia del objeto
perro = Animal_Perro("perro","14","casa","pepas de perro","0.70 m","castaño","maculino")
gato = Animal_Gato("gato","12","casa","pepas de gato","0.30 m","negro","ratones")
# se llama el metodo del objeto

print("zona perro")
perro.mostrar_informacion()
perro.moverse()
perro.Comunicacion()
perro.reproduccion()
perro.Alimentarse()
perro.Adaptacion()
perro.instintos()
perro.descanso()
print("zona gato")
gato.mostar_informacion()
gato.moverse()
gato.Comunicacion()
gato.reproduccion()
gato.Alimentarse()
gato.Adaptacion()
gato.sueño()
gato.interaccion_social()
