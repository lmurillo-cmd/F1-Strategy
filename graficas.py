import matplotlib.pyplot as plt
import numpy as np
import os

def generar_grafica_rendimiento(tiempos, paradas, circuito, piloto, equipo, posicion_salida):
    plt.style.use('dark_background') # Fondo oscuro
    fig = plt.figure(figsize=(15, 7), facecolor = 'k') #Figura

    vueltas_reales = list(range(1, len(tiempos) + 1))

    #Panel 1
    plt.subplot(1, 2, 1)
    plt.plot(vueltas_reales, tiempos, color= 'cyan', linewidth= 2, marker='o', markersize= 3, label= 'Tendencia de Tiempo por Vuelta')

    for i, pit_lap in enumerate(paradas):
        plt.axvline(x=pit_lap, color= 'cyan', linestyle= '--', alpha= 0.7, linewidth= 1.5)
        plt.text(pit_lap + 0.5, max(tiempos) * 0.95, f'PARADA BOXES {i+1}\n(Vuelta {pit_lap})', 
                color='cyan', rotation=90, fontsize=8, fontweight='bold', va='top')


    titulo_izq = f"DEGRADACIÓN DE NEUMÁTICOS vs. TIEMPO POR VUELTA\n{piloto.upper()} - {equipo.upper()} ({circuito.upper()})"
    plt.title(titulo_izq, color='white', fontsize=11, fontweight='bold', pad=15)
    plt.xlabel('VUELTAS COMPLETADAS', color='gray', fontsize=9, fontweight='bold', labelpad=10)
    plt.ylabel('TIEMPO POR VUELTA (segundos)', color='gray', fontsize=9, fontweight='bold', labelpad=10)
    plt.grid(True, which='both', color= 'gray', linestyle='-', linewidth=0.5)

    #Panel 2 
    plt.subplot(1, 2, 2) #Fila 1, columna 2, grafico 2
    vueltas_teoricas = np.linspace(0, 60, 100) #Rango de 0 a 60 vueltas


    tiempo_blando = 83.5 + 0.05 * vueltas_teoricas + 0.0015 * (vueltas_teoricas ** 2)
    tiempo_medio = 85.0 + 0.07 * vueltas_teoricas + 0.0002 * (vueltas_teoricas ** 2)

    #Ahora graficamos
    plt.plot(vueltas_teoricas, tiempo_medio, color= 'lime', linewidth=2, label='MEDIO (Óptimo)')
    plt.plot(vueltas_teoricas, tiempo_blando, color='crimson', linewidth=2, label='BLANDO (Agresivo)')


    idx_cruce = np.argwhere(np.diff(tiempo_blando > tiempo_medio)).flatten()
    if len(idx_cruce) > 0:
        v_cruce = vueltas_teoricas[idx_cruce[0]]
        t_cruce = tiempo_blando[idx_cruce[0]]
        
    
        plt.axvline(x=v_cruce, color= 'cyan', linestyle= '--', alpha= 0.6, linewidth= 1.2)
        plt.text(v_cruce + 3, t_cruce -0.6, "PUNTO DE\nCRUCE", color='cyan', fontsize= 8, fontweight= 'bold')

 
    plt.axhline(y=88, color='cyan', linestyle=':', alpha=0.4, linewidth=1)
    plt.text(2, 88.2, "VENTANA DE PARADA EN BOXES\n", color='cyan', fontsize=8, alpha=0.7)

    
    titulo_der = "COMPARACIÓN Y OPTIMIZACIÓN DE ESTRATEGIA\nCURVAS DE RENDIMIENTO: BLANDO vs MEDIO"
    plt.title(titulo_der, color='white', fontsize=11, fontweight='bold', pad=15)
    plt.xlabel('VUELTAS COMPLETADAS', color='grey', fontsize=9, fontweight='bold', labelpad=10)
    plt.grid(True, which='both', color='grey', linestyle='-', linewidth=0.5)
    plt.legend(loc='upper right', facecolor='k', edgecolor='grey', fontsize=8)

    
    if not os.path.exists('outputs'):
        os.makedirs('outputs')

    nombre_archivo = f"outputs/{piloto.lower()}_{circuito.lower()}_telemetria_completa.png"
    
    plt.tight_layout()
    plt.savefig(nombre_archivo, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()

    return nombre_archivo
