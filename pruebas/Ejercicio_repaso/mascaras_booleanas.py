import pandas as pd

datos = {
    "Nombre": ["AnaLuis", "Pedro", "Arcadia", "Maximina", "Carlos"],
    "Edad": [22, 35, 28, 19, 40],
    "Ciudad": ["Puebla", "CDMX", "Toluca", "Puebla", "CDMX"],
    "Salario": [12000.0, 18000.0, 15000.0, 22000.0, 30000.0],
}

print(datos)
# Convertir este diccionario a un DataFrame
df = pd.DataFrame(datos)
print(df)

# guardar en una variable la mascara booleana de todos aquellos registros donde la edad se mayor a 25
mascara_edad = df["edad"] > 25
print(mascara_edad)

print(df.loc[mascara_edad])

print(df.loc[df["Edad"]>25])

print(df.loc[mascara_edad,["Nombre", "Edad"]])
print(df.loc[df["Edad"] > 25, ["Nombre", "Salario"]])

print("================================ query ==============================")

print(df.where(df["edad"]> 25 "))
    
# que utilizando esa mascara booleana meustren los registros con todas sus columnas que cumplen esa condición

# Supongamos que se necesitan los empleados con edad mayor a 25 años y salario superior 16000, utiizar dos variables, una para almacenar
# la mascara booleana de los empleados mayores a 25 y otra variable para almacenar ls salarios superiores a 16000, posteriormente combinarlas
# para mostrar todos los registros que cumplen esas dos condiciones

# Propuesta de nombre de variables:

# mascara_edad
# mascara_salario
# resultado

# finalmente imprimirla

# Convertir este diccionario a un DataFrame
df = pd.DataFrame(datos)

# guardar en una variable la mascara booleana de todos aquellos registros donde la edad se mayor a 25
mascara_edad = df["Edad"] > 25

# que utilizando esa mascara booleana muestren los registros con todas sus columnas que cumplen esa condición
print(df[mascara_edad])

# Supongamos que se necesitan los empleados con edad mayor a 25 años y salario superior 16000, utiizar dos variables, una para almacenar
# la mascara booleana de los empleados mayores a 25 y otra variable para almacenar ls salarios superiores a 16000, posteriormente combinarlas
# para mostrar todos los registros que cumplen esas dos condiciones
mascara_salario = df["Salario"] > 16000

# Propuesta de nombre de variables:

# mascara_edad
# mascara_salario
# resultado
resultado = mascara_edad & mascara_salario

# finalmente imprimirla
print(df[resultado])

print(df.loc[df['Edad'] > 25, ["Nombre", "ciudad"]])

mascara = df ["edad"] > 25

print(df.loc[mascara, ["Edad", "Salario"]])