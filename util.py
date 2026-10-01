import subprocess
subprocess.run("cls",shell=True)
def Mostrar_menu(lista):
    while True:
        try:
            op = int(input("Elija una opcion entre 1 y 4: "))
            if 1<= op <= len(lista):
                opcion =lista[op - 1]
                return opcion
        except ValueError:
            pass
    print("Opcion invalida. intente de nuevo")