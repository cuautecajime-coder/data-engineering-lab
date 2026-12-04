Comando importantes 

1. Hacer un . tar de una imagen que ya esta en la computadora 

```bash
    docker save -o <nombre_del_archivo>.tar <nombre_de_la_imagen>
```
2. cargar la imagen desde un archivo .tar

```bash
    docker load -i <nombre_del archivo>.tar
```

lista -> []
tupla -> ()
Diccionario:{ clave:valor}
Set = {"id_alumno"} -> conjunto 

#  Tomar dos listas de columas 
-> convertir en un set
-> comprobar A-B B-A
Un set es una coleccion donde:
1- no importa  el orden
2- No se permiten duplicados
3-Son utiles para responder preguntas de pertenencia

¿Esta esto? ¿Que falta? ¿Que sobra?

Columnas = ["id_alumno","nommbre","fecha","id_alumno"]
set _columnas=set(columnas)

# Diferencia entre cargas 

- **FULL:** eL ARCHIVO CONTIENE EL ESTADO COMPLETO QUE DEHE REMPLAZAR EN LAS TABLAS 
  PODEMOS VACIAS Y VOLVER A INSERTAR

- **APPEND** Se reciben registros adicionales no se borran los existentes pero se debe definir 
  que hacer con duplicados si llega de nuevo el mismo archivo

- **INCREMENTAL** Tambien considera modificaciones de ventas existentes 