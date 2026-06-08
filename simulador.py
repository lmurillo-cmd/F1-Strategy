import math

def simular (pista, piloto, clima_inicial, posicion_salida):
    vueltas_totales = int(pista["Vueltas"])
    factor_deg = float(pista["Degradacion_Base"]) * (float(pista["Longitud_km"]) / 5.0)

    tiempos = [] #Lista donde se guardaran los tiempo de cada vuelta
    v_actual = 1 #Empezamos la vuelta 1
    v_neumatico = 1
    daño_ala = False #El auto comienza sin daños
    lluvia = clima_inicial #Mira si la pista esta seca o mojada al iniciar la carrera
    paradas_reales = [] # Lista donde se guardaran las paradas

    configuracion = {'Blando': {'Base': 83.5, 'Limite': 15},  #Es más rapido pero dura menos
                     'Medio': {'Base': 85.0, 'Limite': 22},
                     'Duro': {'Base': 86.5, 'Limite': 35},
                     'Inter': {'Base': 88.5, 'Limite': 25}
                     }
    
    print(f"Ingeniero: Analizando condiciones en {pista['Circuito']}")

    #Evaluamos las condiciones de carrera
    #Si esta lloviendo, debe salir con Intermedios
    if lluvia:
        neumatico_actual = 'Inter'
        print("Estrategia a usar: La pista esta mojada, saldemos con neumaticos Intermedios.")

    elif posicion_salida <= 3:
        neumatico_actual = 'Blando'
        print(f"Estrategia agresiva: Salimos en p{posicion_salida}, saldremos con blandos. ")    

    elif posicion_salida > 10:
        neumatico_actual = 'Duro'
        print(f"Ingeniero: Salimos {posicion_salida}, saldremos con duros. Intentarmeeos el Overcut.")
    
    else:
        neumatico_actual = 'Medio'
        print(f"Estrategia a usar: Saldremos con neumaticos medios.")    

    #Creamos el ciclo de carrera
    while v_actual <= vueltas_totales:
        tiempo_vuelta = configuracion[neumatico_actual]['Base'] + (v_neumatico * factor_deg) #Coje el tiempo base del neumatico y le suma el tiempo que se pierde por el desgaste.

        #Verificamos los cambios de condiciones vuelta a vuelta
        if daño_ala:
            tiempo_vuelta += 3.5 #Como hubo dalo en el auto demora más en completar la vuelta

        if lluvia:
            tiempo_vuelta += 10

        tiempos.append(tiempo_vuelta) #Guardamos el tiempo de esa vuelta en la lista de tiempos

        #Creamos ahora el ciclo para que el ingeneiro se comunique cada 10 vultas y pregunte por los cambios de condiciones que afectan la carrera
        if v_actual % 10 == 0 and v_actual < vueltas_totales:
            print(f"Radio en la vuelta {v_actual}")
            print(f"Estado: Neumatico: {neumatico_actual}\n Vueltas {v_neumatico}\n Ala: {'Dañada' if daño_ala else 'Ok'}\n Clima: {'Lluvia' if lluvia else 'Seco'}")

            #Preguntamos cambios para evaluar si debe ir a boxes o no en las sig vueltas
            while True:
              choque = input("¿Hubo algún accidente o daño? (s/n)").strip().lower() #Limpiamos espacios con el .strip y lo volvemos minuscula con el .lower
              if choque in ['s', 'n']:
                  break
              else:
                  print("Entrada inválida. Ingresa 's' para si o 'n' para no.")

            while True:
              cambio_clima = input("¿Empezó o dejo de llover? (s/n)").strip().lower()
              if cambio_clima in ['s', 'n']:
                  break
              else:
                  print("Entrada inválida. Ingresa 's' para si o 'n' para no.")

            #Identificamos los cambios para el analisis
            if choque == 's':
                daño_ala = True #Cambia el bool
                
            if cambio_clima == 's':
                lluvia = not lluvia #Si estaba seco ahora esta mojado y viceversa
            
            print(f"Ingeniero: Estamos evaluando si debemos ir a boxes..")

            #Identificamos condiciones para saber si debe entrar o no a boxes
            boxes = False
            prox_neumatico = neumatico_actual #Asumimos que no debe entrar a boxes y permanece con los neumáticos

            if lluvia and neumatico_actual != 'Inter':
                boxes = True
                prox_neumatico = 'Inter'
                
            elif not lluvia and neumatico_actual == 'Inter':
                boxes = True
                prox_neumatico = 'Medio'

            elif v_neumatico >= configuracion[neumatico_actual]['Limite'] or daño_ala: #Si el nuemático supero su límite o hay daños debe entrar a boxes
                boxes = True
                prox_neumatico = 'Blando' if neumatico_actual in ['Medio', 'Duro'] else 'Duro'
    
            #Imprimimos mensaje 
            if boxes:
                print(f"¡BOX BOX! Entra ahora, cambiamos a neumaticos {prox_neumatico}")
                
                if daño_ala:
                    print("Cambiaremos también el ala delantera.\n")

                tiempos[-1] += 23.0  #Toma el ultimo tiempo y le suma los 23s por entrar al pit lane
                paradas_reales.append(v_actual) #Ahora lo guarda el número de la vuelta en la lista de paradas 

                #Ahora como hubo cambio de nuematico volvemos a empezar
                neumatico_actual = prox_neumatico
                daño_ala = False
                v_neumatico = 0

            else:
                print(f"Ingeniero: Quedate fuera, los neumáticos están bien.\n")

        v_actual += 1
        v_neumatico += 1

    return tiempos, paradas_reales, f"Estrategia finalizada con {neumatico_actual}"                  
