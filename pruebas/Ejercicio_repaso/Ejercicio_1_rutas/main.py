'''
Ejercicio - path.cwd() y__file__

objetivo:

entender la diferencia entre path.cwd() y __file__


'''

from pathlib import Path
print("Directorioactual: ")
print (Path.cwd())

print("\nARCHIVO ACTUAL:")
print(__file__)

print("\nDirectorio del Archivo")
print(Path(__file__).resolve().parent)

