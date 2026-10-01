import subprocess
subprocess.run("cls",shell=True)
from util import Mostrar_menu
elementos = ["naranjo", "manzano" , "dia" , "judio"]
seleccion = Mostrar_menu(elementos)
print(f"seleccionaste: {seleccion}")