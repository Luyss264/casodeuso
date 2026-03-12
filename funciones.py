
# funciones.py

def calcular_promedio_coder(nombre_coder, diccionario_coders):
    # Accedemos a los datos usando el diccionario que le pasamos
    datos = diccionario_coders[nombre_coder]
    
    # Aplicamos los porcentajes
    resultado = (datos['nota_desarrollo'] * 0.60) + (datos['nota_habilidades'] * 0.20) + (datos['nota_ingles'] * 0.20)
    return resultado

def calcular_promedio_general(diccionario_coders):
    suma_total = 0
    
    for nombre_coder in diccionario_coders:
        suma_total += calcular_promedio_coder(nombre_coder, diccionario_coders)
        
    return suma_total / len(diccionario_coders)
        