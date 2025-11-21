botellas = []  # Lista de registros

def guardar_datos():
    """Guarda los datos actuales en este archivo .py"""
    with open("Base_Datos.py", "w", encoding="utf-8") as f:
        f.write("# Base_Datos.py\n")
        f.write("# Archivo autogenerado con los registros de botellas\n\n")
        f.write(f"botellas = {botellas}\n\n")
        f.write("def guardar_datos():\n")
        f.write("    pass\n")

