"""
lista_estudiantes =[
    {"nombre":"Elena", "apellido":"de troya", "edad": 22},
    {"nombre":"Juan", "apellido":"Segundo", "edad": 38},
    {"nombre":"luis", "apellido":"Moya", "edad": 58}
]

lista_estudiantes [0]["edad"] += 1
nuevo_alumno = {"nombre":"Alan", "apellido":"Brito", "edad": 49 }
lista_estudiantes.append(nuevo_alumno)

print (lista_estudiantes)
"""

## libreria para excel https://openpyxl.readthedocs.io/en/stable/

# r= leer / w = sobreescribir / a = editar / 
try:
    recetario = open("recetario.txt", "w", encoding= "UTF-8") # W sobre escribe y crea el archivo si no existe, si existe el archivo lo sobre escribe
    recetario.write("Empanda de Pino \n")
    recetario.write("Pastel de choclo \n")
   
except FileNotFoundError:
    print("El archivo no se encuentra")
except IOError:
    print("No se pudo leer/modificar el archivo")
finally:     
    recetario.close()
    
try:
    recetario = open("recetario.txt", "r", encoding= "UTF-8") # permisos de lectura
    contenido = recetario.read() #read lee todo el contenido
    print("recetario actual : \n", contenido)
except FileNotFoundError:
    print("El archivo no se encuentra")
except IOError:
    print("No se pudo leer/modificar el archivo")
finally:     
    recetario.close()
    
try:
    recetario = open("recetario.txt", "r", encoding= "UTF-8")
    recetas = recetario.readlines()
    print("receta en indice 1:", recetas[1])
    print(recetas)
except FileNotFoundError:
    print("El archivo no se encuentra")
except IOError:
    print("No se pudo leer/modificar el archivo")
finally:     
    recetario.close()
    
try:
    recetario = open("recetario.txt", "a", encoding= "UTF-8")
    recetario.write("ensalada \n")
    recetario.write("Mote con huesillo \n")
except FileNotFoundError:
    print("El archivo no se encuentra")
except IOError:
    print("No se pudo leer/modificar el archivo")
finally:     
    recetario.close()
    
try:
    recetario = open("recetario.txt", "r+", encoding= "UTF-8") #r+ permite leer y escribir
    contenido_existente = recetario.read()
    recetario.seek(0) #seek, posiciona en el caracter indicado
    recetario.write("MI RECETARIO \n"+ contenido_existente)
except FileNotFoundError:
    print("El archivo no se encuentra")
except IOError:
    print("No se pudo leer/modificar el archivo")
finally:     
    recetario.close()
    
try:
    recetario = open("recetario.txt", "r", encoding= "UTF-8")
    lineas = recetario.readlines()
    print("Lista de recetas:\n")
    for linea in lineas:
        print("Receta:", linea)
except FileNotFoundError:
    print("El archivo no se encuentra")
except IOError:
    print("No se pudo leer/modificar el archivo")
finally:     
    recetario.close()
    
    
