#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Aug  2 18:35:13 2026

@author: walter

Lab 4 fluidos 
"""
import statistics
import numpy as np
import pandas as pd
VISCOCIDAD_CINEMATICA = 1.0541 * 10**-6
DIAMETRO_TUBERIA = 0.01 #m
AREA_TUBERIA = np.pi * (DIAMETRO_TUBERIA**2) / 4 #en metros ciuadrdos

 # Para caudal 1
VOLUMEN_1 = [230, 240, 235, 230, 240] #en cm cubico
TIEMPO_1 = [21.84, 23.40, 22.67, 22.16, 23.26] #en segundos

 # Para caudal 1
VOLUMEN_2 = [460, 475, 470, 435, 465] #en cm cubico
TIEMPO_2 = [17.91, 18.74, 18.22, 16.99, 18.13] #en segundos

 # Para caudal 1
VOLUMEN_3 = [500, 475, 465, 475, 440] #en cm cubico
TIEMPO_3 = [10.74, 10.07, 9.84, 9.83, 9.09] #en segundos

#para sacar el caudal y el promedio
i = 0 
caudal_1 = []
while i < len(VOLUMEN_1):
    caudal = VOLUMEN_1[i] / TIEMPO_1[i]
    caudal_1.append(caudal)
    i = i + 1
caudal_promedio_1 = (sum(caudal_1)) / len(caudal_1) / 1000000
desviacion_caudal_1 = statistics.stdev(caudal_1)
velocidad_media_ = caudal_promedio_1 / AREA_TUBERIA
reynolds_ = (4 * caudal_promedio_1) / (np.pi * DIAMETRO_TUBERIA * 
                                      VISCOCIDAD_CINEMATICA)

i = 0 
caudal_2 = []
while i < len(VOLUMEN_2):
    caudal = VOLUMEN_2[i] / TIEMPO_2[i]
    caudal_2.append(caudal)
    i = i + 1
caudal_promedio_2 = (sum(caudal_2)) / len(caudal_2) / 1000000
desviacion_caudal_2 = statistics.stdev(caudal_2)
velocidad_media_2 = caudal_promedio_2 / AREA_TUBERIA
reynolds_2 = (4 * caudal_promedio_2) / (np.pi * DIAMETRO_TUBERIA * 
                                      VISCOCIDAD_CINEMATICA)


i = 0 
caudal_3 = []
while i < len(VOLUMEN_3):
    caudal = VOLUMEN_3[i] / TIEMPO_3[i]
    caudal_3.append(caudal)
    i = i + 1
caudal_promedio_3 = (sum(caudal_3)) / len(caudal_3) / 1000000
desviacion_caudal_3 = statistics.stdev(caudal_3)
velocidad_media_3 = caudal_promedio_3 / AREA_TUBERIA
reynolds_3 = (4 * caudal_promedio_3) / (np.pi * DIAMETRO_TUBERIA * 
                                      VISCOCIDAD_CINEMATICA)


prom_1 = sum(caudal_1) / len(caudal_1)
prom_2 = sum(caudal_2) / len(caudal_2)
prom_3 = sum(caudal_3) / len(caudal_3)

datos_aforos = {
    'Aforo 1': [caudal_1[0], caudal_2[0], caudal_3[0]],
    'Aforo 2': [caudal_1[1], caudal_2[1], caudal_3[1]],
    'Aforo 3': [caudal_1[2], caudal_2[2], caudal_3[2]],
    'Aforo 4': [caudal_1[3], caudal_2[3], caudal_3[3]],
    'Aforo 5': [caudal_1[4], caudal_2[4], caudal_3[4]],
    'Promedio': [prom_1, prom_2, prom_3],
    'Desv. Est.': [desviacion_caudal_1,
                   desviacion_caudal_2,
                   desviacion_caudal_3]
}

indices = ['Caudal 1', 'Caudal 2', 'Caudal 3']
df_aforos = pd.DataFrame(datos_aforos, index=indices)


datos_resumen = {
    'Q Prom [cm^3/s]': [caudal_promedio_1 * 1000000,
                        caudal_promedio_2 * 1000000,
                        caudal_promedio_3 * 1000000],
    'Velocidad [m/s]': [velocidad_media_,
                        velocidad_media_2,
                        velocidad_media_3],
    'Reynolds (Re)': [reynolds_,
                      reynolds_2,
                      reynolds_3]
}

df_resumen = pd.DataFrame(datos_resumen, index=indices)


tabla_1 = df_aforos.round(3)
tabla_2 = df_resumen.round(3)