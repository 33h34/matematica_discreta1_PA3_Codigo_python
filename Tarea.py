
"""
CURSO: MATEMATICA DISCRETA 1
PROYECTO: CASO PRACTICO 01 y 02
OBJETIVO: Implementacion de teoria de Conjuntos y Funciones en Python.
"""

import matplotlib.pyplot as plt #** para mostrar y generar graficos en pantalla
import numpy as np #** es para manejo de arreglos numericos



#UTILIDADES
def leer_numero(mensaje):
  #**Esta funcion asaegura que el programa no falle ante entradas no numericas ,por ejemplo si el ususario ingresa un caracter en vez 
  #** de un numero ,con esto nos aseguramos de controlar errores
  
  while True:
    #** repetir pedir numero al usuario ,hasta que ingrese un numero 
    try:
      return float(input(mensaje))
    except ValueError:
      print("[!] Error de entrada: Por favor ,ingrese un numero real")




#CASO PRACTICO 01: TEORIA DE CONJUNTOS

#Definicion de conjuntos usando la estructura nativa 'set' para asegurar
#que se apliquen correctamente las propiedades matematicas de conjuntos
#Evita duplicidad y permite operaciones de pertenencia eficientes.

Lista1_raw=[1,2,3,4,-4,-5,-6,23,25,27,100,200,240,240]
Lista2_raw=[-4,-5,-6,300,400,600,500,500] 

def Conjuntos():
  """
  Resuelve las operaciones de cardinalidad,union,diferencia,interseccion.
  """
  
  while True:
    print("\n" + "-"*40)
    print(" MENU: CASO PRACTICO 01 (CONJUNTOS)") 
    print("\n" + "-"*40)
    print("a) Cardinal 1                b) Cardinal 2")
    print("c) Union                     d) Diferencia 1 (L1 - L2)")
    print("e) Diferencia 2 (L2 - L1)    f) Interseccion")
    print("g) Volver al menu Principal")

    opcionSelecccionada = input("\nSeleccione una opcion: ").lower()

    if opcionSelecccionada == "a":
      print(f"[*] El Cardinal de la Lista 1 es: {len(Lista1_raw)} ")
    elif opcionSelecccionada == "b":
      print(f"[*] El Cardinal de la Lista 2 es: {len(Lista2_raw)} ")
    elif opcionSelecccionada == "c":
      union=Lista1_raw + [x for x in Lista2_raw if x not in Lista1_raw]
      print(f"[*] Union: {union}")
    elif opcionSelecccionada == "d":
      diferencia1 = [x for x in Lista1_raw if x not in Lista2_raw]
      print(f"\n[*] Diferencia 1 (L1 - L2): {diferencia1}")
    elif opcionSelecccionada == "e":
      diferencia2 = [x for x in Lista2_raw if x not in Lista1_raw]
      print(f"\n[*] Diferencia 2 (L2 - L1): {diferencia2}")
    elif opcionSelecccionada == "f":
      interseccion = [x for x in Lista1_raw if x in Lista2_raw]
      print(f"\n[*] Intersección: {interseccion}")
    elif opcionSelecccionada == "g":
      break#**stop ,dar un stop al bucle
    else:
      print("[!] Opcion invalida,intente de nuevo")







#CASO PRACTICO 02: TEORIA DE FUNCIONES

def f_simple(x): return (x**2) + 3

def f_doble(x, y): return x**2 + y**2

def g_comp(x): return x**2

def f_comp(x): return 2*x+1

def Funciones():
  """
  Resuelve  el calculo de funciones simples,dobles,compuestas,y graficas
  """
  while True:
      print("\n" + "-"*40)
      print(" MENU: CASO PRACTICO 02 (FUNCIONES)") 
      print("\n" + "-"*40)
      print("1. Función de una sola variable")

      print("2. Función de dos variables")

      print("3. Función compuesta")

      print("4. Gráfica de funciones")

      print("0. Regresar")

      sub_opcion =input("\nSeleccione una sub-opción: ")

      if sub_opcion == "1":

        x=leer_numero("ingrese un valor para x: ")
        
        print(f"Resultado f({x}): {f_simple (x)}")

        #Valores fijos solicitados

        print(f"f(-5)={f_simple (-5)}, f(-1)={f_simple(-1)}, f(4)+f(3)={f_simple(4)+f_simple(3)}")

      elif sub_opcion == "2":

        vx= leer_numero("Ingrese x: ")

        vy=leer_numero("Ingrese y: ")

        print(f"Resultado f({vx}, {vy}): {f_doble(vx, vy)}")

      elif sub_opcion== "3":

        x=leer_numero("Ingrese valor para x en f(g(x)): ")
        res = f_comp(g_comp(x))
        print(f"Resultado f(g({x})): {res}")

      elif sub_opcion == "4":

        graficar()

      elif sub_opcion == "0":

        break

def graficar():
  """
  Genera y crea la grafica de f(x)= x**2 + 2 usando ,matplotlib.
  """
  
  try:
    #f(x) = x^2 + 2

    x = np.linspace(-10, 10, 400)

    y=(x**2)+2

    plt.plot(x, y, label="f(x) = x² + 2")

    plt.title("Gráfica de la función cuadrática")

    plt.xlabel("x")

    plt.ylabel("f(x)")

    plt.grid(True)

    plt.legend()

    plt.show()
  except Exception as e:
    print(f"[!] Error al generar la grafica: {e}")

  


#*** SECCION DE CONTROL DE FLUJO(AQUI EMPIEZA TODO)
def motrar_menu():
  """
  Punto de entrada principal del sistema (UI),
  """
  
  while True:
    print("\n" + "="*45)
    print("TEORIA DE CONJUNTOS , RELACIONES Y FUNCIONES")
    print("="*45)
    print("1. Caso Practico 01 (conjuntos)")
    print("2. Caso Practico 02 (funciones)")
    print("3. Salir")
    opcion = input("seleccione una opcion: ")
    if opcion == '1':
        Conjuntos()
    elif opcion == '2':
        Funciones()
    elif opcion == '3':
        print("\nSaliendo del programa...")
        break
    else:
        print("\n[!] Opción no válida.")
        
if __name__ == "__main__":
  #todo ejecucion del programa ,en este casao llamamos al control de flujo
  motrar_menu()
  
  


