class ModeloBotella:
    def __init__(self, contener_liquidos, facilitar_vertido, cierre_hermetico,
                 transporte, manejo, compatibilidad_bebidas, reutilizacion, transparencia):
        self.contener_liquidos = contener_liquidos
        self.facilitar_vertido = facilitar_vertido
        self.cierre_hermetico = cierre_hermetico
        self.transporte = transporte
        self.manejo = manejo
        self.compatibilidad_bebidas = compatibilidad_bebidas
        self.reutilizacion = reutilizacion
        self.transparencia = transparencia

    # Métodos
    def material(self):
        return "El material base depende del tipo de botella."

    def capacidad(self):
        return "La capacidad varía según el modelo."

    def forma(self):
        return "Forma cilíndrica ergonómica."

    def diseño(self):
        return "Diseño estándar."

    def tapa(self):
        return "Tapa a presión o rosca."

    def grabados(self):
        return "Puede incluir logotipos o medidas grabadas."

    def mostrar_info(self):
        """Retorna la información básica del envase"""
        return {
            "contener_liquidos": self.contener_liquidos,
            "facilitar_vertido": self.facilitar_vertido,
            "cierre_hermetico": self.cierre_hermetico,
            "transporte": self.transporte,
            "manejo": self.manejo,
            "compatibilidad_bebidas": self.compatibilidad_bebidas,
            "reutilizacion": self.reutilizacion,
            "transparencia": self.transparencia
        }
