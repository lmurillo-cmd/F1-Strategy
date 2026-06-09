import datos
from simulador import *
import graficas
import pandas as pd

def main():
    pistas = datos.cargar_pistas() #Llamamos la funcion cargar pistas del archivo datos.py y lo guardamos en la funcion pistas

    print("=======================")
    print("     F1 Strategy       ")
    print("=======================")

    #Creamos el buble de la simulación    
    while True:
        print("\nNueva Simulación")

        piloto = input("Nombre del poloto: ")
        equipo = input("Escuderia: ")

        for idx, row in pistas.iterrows():
            print(f"[{idx}] {row['Circuito']} [Lluvia: {row['Prob_Lluvia']*100:.0f}%]") #Lista de los 22 circutos para elegir


        while True:
            try:
                idx = int(input("\nSelecciona el número de pista donde vas a correr: "))
                pista = pistas.iloc[idx]
                break 
            except (ValueError, IndentationError):
                print("Seleccion inválida. Ingrese un número de la lista (0-22)")

        print("\n Configuración de la parilla ")

        #Preguntamos los datos dinamicos y verificamos posibles errores de entrada
        while True:
            try:
                posicion_salida = int(input("Ingresa la posición de salida: (1-22): "))
                if 1 <= posicion_salida <= 22:
                    break
                else:
                    print("Entrada inválida. Ingresa un numero entre 1 y 22.")
            except ValueError:
                print("Entra inválida. Debes ingresar un número entero.")

        while True:
          clima_inicial = input("¿Hay lluvia en la parrilla de salida? (s/n)").strip().lower()
          if clima_inicial in ['s', 'n']:
              break
          else:
              print("Entrada inválida. Ingresa 's' para si o 'n' para no.")

        lluvia_bool = True if clima_inicial == 's' else False       

        #Iniciamos con la simulación
        print("\n¡LIGHTS OUT AND AWAY WE GO!")

        #Llamamos al simulador
        tiempos, box, msg = simular(pista, piloto, lluvia_bool, posicion_salida)

        #Generamos gráficas con los resultados
        ruta_img = graficas.generar_grafica_rendimiento(tiempos, box, pista['Circuito'], piloto, equipo, posicion_salida)

        #Imprimimos la consola con los resultados
        print("REPORTE FINAL DE CARRERA")
        print(f"Piloto: {piloto.upper()}({equipo}) - Posición salida: p{posicion_salida} ")
        print(f"Nota técnica: {msg}")
        print(f"Gráfica guardada en: {ruta_img}")

        #Bucle para saber si se continua con la simulacion
        while True:
            continuar = input("\n¿Quieres simular otra carrera? (s/n): ").strip().lower()
            if continuar in ['s', 'n']:
                break
            else:
                print("Entrada inválida. Ingresa 's' para si o 'n' para no.")

        if continuar == 'n':
            print("¡Gracias por usar F1 Strategy!\nHasta la proxima carrera.")
            break

if __name__ == "__main__":
    main()        
