# EJERCICIO: Recetario Interactivo con Archivos
# Requerimientos:
# 1. Toda la información debe guardarse en el archivo "nuevas_recetas.txt"
# 2. El usuario puede:
#    - Ver todas las recetas.
#    - Agregar una nueva receta (se guarda en el archivo).
#    - Buscar recetas por posición.
#    - Salir del programa.
# 3. Se deben utilizar:
#    - Manejo de archivos con open(), read(), write(), y close().
#    - Bucles para el menú interactivo.
#    - Condicionales para controlar las opciones del menú.
#    - Manejo de excepciones (FileNotFoundError, IOError).
# 4. Todas las recetas están almacenadas como una receta por línea.

def menu_principal():
    """Muestra el menú principal del sistema"""
    
    try:
        while True:
            print("\n--- Gestor de recetas---")
            print("1. Ver recetas")
            print("2. Agregar recetas")
            print("3. Buscar recetas")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    recetario = open("recipe.txt", "r", encoding= "UTF-8") # W sobre escribe y crea el archivo si no existe, si existe el archivo lo sobre escribe
                    lineas = recetario.readlines()
                    print("Lista de recetas:\n")
                    for linea in lineas:
                        if not recetario:
                            print("No existen recetas en el recetario.")
                        else:
                            print("Receta:", linea)

                except FileNotFoundError:
                    print("El archivo no se encuentra")
                except IOError:
                    print("No se pudo leer/modificar el archivo")
                finally:     
                    recetario.close()
                
            
            elif opcion == "2":
                try:
                    recetario = open("recipe.txt", "a", encoding= "UTF-8") # W sobre escribe y crea el archivo si no existe, si existe el archivo lo sobre escribe
                    receta = input("Ingresa una receta: \n ")
                    recetario.write(f"{receta} \n")
                except FileNotFoundError:
                    print("El archivo no se encuentra")
                except IOError:
                    print("No se pudo leer/modificar el archivo")
                finally:     
                    recetario.close()

            elif opcion == "3":
                try:
                    recetario = open("recipe.txt", "r", encoding= "UTF-8") # W sobre escribe y crea el archivo si no existe, si existe el archivo lo sobre escribe
                    posicion = int(input("Ingresa la numeración del indice de la receta: "))
                    lineas = recetario.readlines()
                    if lineas[posicion]:
                        print(f"La receta es {lineas[posicion]}.")
                    
                except IndexError:
                    print("El indice no se encuentra.")
                    
                except FileNotFoundError:
                    print("El archivo no se encuentra")
                except IOError:
                    print("No se pudo leer/modificar el archivo")
                finally:     
                    recetario.close()
                

            elif opcion == "4":
                print("Gracias por usar el gestor de recetas. ¡Hasta pronto!")
                break
        
            else:
                print("Opción no válida. Por favor, intente de nuevo.")
    except KeyboardInterrupt:
        print("\n\nProceso interrumpido por el usuario (Ctrl+C).")
        # Asegurar los datos guardados antes de salir
        print("Datos guardados antes de salir. ¡Hasta pronto!")
# Ejecutar el programa
if __name__ == "__main__":
    menu_principal()