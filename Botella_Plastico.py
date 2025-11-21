from Modelo_Botella import ModeloBotella

class BotellaPlastico(ModeloBotella):
    def __init__(self, contener_liquidos, facilitar_vertido, cierre_hermetico,
                 transporte, manejo, compatibilidad_bebidas, reutilizacion, transparencia):
        # Llamada al constructor de la clase padre
        super().__init__(contener_liquidos, facilitar_vertido, cierre_hermetico,
                         transporte, manejo, compatibilidad_bebidas, reutilizacion, transparencia)

    def material(self):
        return "Fabricada en plástico PET, ligera y económica."

    def capacidad(self):
        return "Generalmente entre 250 ml y 2 litros."

    def diseño(self):
        return "Transparente, flexible y con relieve para mejor agarre."

    def tapa(self):
        return "Tapa de rosca de plástico."

    def grabados(self):
        return "Suelen tener etiquetas adhesivas."

