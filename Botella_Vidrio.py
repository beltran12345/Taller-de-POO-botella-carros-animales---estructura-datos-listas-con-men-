
from Modelo_Botella import ModeloBotella

class BotellaVidrio(ModeloBotella):
    def __init__(self, contener_liquidos, facilitar_vertido, cierre_hermetico,
                 transporte, manejo, compatibilidad_bebidas, reutilizacion, transparencia):
        # Llamada al constructor de la clase padre
        super().__init__(contener_liquidos, facilitar_vertido, cierre_hermetico,
                         transporte, manejo, compatibilidad_bebidas, reutilizacion, transparencia)
    def material(self):
        return "Hecha de vidrio templado o reciclado, resistente y elegante."

    def capacidad(self):
        return "Usualmente entre 500 ml y 1 litro."

    def diseño(self):
        return "Diseño más pesado con superficie lisa y transparente."

    def tapa(self):
        return "Tapa metálica o de corcho."

    def grabados(self):
        return "Puede tener grabados en relieve o serigrafías."
