from funciones import *

coders = {}
counter = 0
reprobados = 0
regulares = 0
excelentes = 0
contador_inutil = 0

while True:
    modulo = input("Ingrese el nombre del MODULO: ")
    coder = input("Ingrese nombre y apellido del CODER: ")
    
    while True:
        try:
            nota_desarrollo = int(input("Ingrese las NOTA DE DESARROLLO: "))
            if 0 <= nota_desarrollo <= 100: break
            print("Ingrese un numero entre 0 y 100")
        except:
            print("Ingrese un numero valido")

    while True:
        try:
            nota_habilidades = int(input("Ingrese las NOTA DE HABILIDADES EMOCIONALES: "))
            if 0 <= nota_habilidades <= 100: break
            print("Ingrese un numero entre 0 y 100")
        except:
            print("Ingrese un numero valido")

    while True:
        try:
            nota_ingles = int(input("Ingrese las NOTA DE INGLES: "))
            if 0 <= nota_ingles <= 100: break
            print("Ingrese un numero entre 0 y 100")
        except:
            print("Ingrese un numero valido")

    coders[coder] = {
        "modulo": modulo, 
        "nota_desarrollo": nota_desarrollo, 
        "nota_habilidades": nota_habilidades, 
        "nota_ingles": nota_ingles
    }
    
    counter += 1
    promedio_actual = calcular_promedio_coder(coder, coders)
    
    if promedio_actual < 60:
        reprobados += 1
    elif 60 <= promedio_actual < 80:
        regulares += 1
    else:
        excelentes += 1

    retornar = input("Desea ingresar otro coder? ingrese 'si' o 'no': ")
    if retornar.lower() == "si":
        continue
    
    print("\nOpciones de consulta: ")
    print("1. Consultar promedio de un coder")
    print("2. Consultar notas del coder en un modulo")
    print("3. Salir")
    
    while True:
        try:
            opcion = int(input("Ingrese el numero de la opcion que desea: "))
            break
        except:
            print("Ingrese un numero valido")
        
    if opcion == 1:
        nombre_coder = input("Ingrese el nombre del coder que desea consultar: ")
        if nombre_coder in coders:
            promediocoder = calcular_promedio_coder(nombre_coder, coders)
            print(f"Promedio: {promediocoder}")
            if promediocoder < 60:
                print("Estado: REPROBADO")
            elif 60 <= promediocoder < 80:
                print("Estado: REGULAR")
            else:
                print("Estado: EXCELENTE")
        else:
            print("El coder no se encuentra registrado.")
    
    elif opcion == 2:
        nombre_coder = input("Ingrese el nombre del coder que desea consultar: ")
        if nombre_coder in coders:
            print(f"Modulo: {coders[nombre_coder]['modulo']}")
            print(f"Nota de desarrollo: {coders[nombre_coder]['nota_desarrollo']}")
            print(f"Nota de habilidades emocionales: {coders[nombre_coder]['nota_habilidades']}")
            print(f"Nota de ingles: {coders[nombre_coder]['nota_ingles']}")
            if coders[nombre_coder]['nota_desarrollo'] <= 60:
                print("Debe reforzar el fuente técnico principal.")
        else:
            print("El coder no se encuentra registrado.")
            
    elif opcion == 3:
        break

if coders:
    promedio_global = calcular_promedio_general(coders)
    print(f"\nCoders procesados: {counter}")
    print(f"El promedio del modulo es de: {promedio_global}")
    print(f"El número de reprobados fueron: {reprobados}")
    print(f"El número de regulares fueron: {regulares}")
    print(f"El número de excelentes fueron: {excelentes}")