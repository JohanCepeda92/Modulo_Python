#Validar nombre
def validar_nombre(nombre):
    if len(nombre) > 0:
        return True
    else:
        return False

#Edades menores a 10
#Edades mayores a 117

def validar_edad(edad):
    if (edad>=15 and edad<=117):
        return True
    else:
        return False

def validar_horas(horas):
    if (horas) >= 1 :
        return True
    else:
        return False
    