#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 13 21:21:27 2026
@author: Walter

"""
import math as mt
import statistics
# Q = 0.0367 * (lectura_pitot)**(1/2) si lectura_pitot >= 60 mm
# Q = 0.0354 * (lectura_pitot)**(1/2) si lectura_pitot < 60 mm y >= 16 mm
# de lo contrario usar aforo volumetrico

lista = [[10, 7, 409],
         [10, 18, 901],
         [10, 13, 632],
         [13, 46, 650],
         [13, 28, 413],
         [13, 20, 306],
         [19, 203, 420],
         [19, 107, 230],
         [19, 43, 108],
         [25, 242, 121],
         [25, 183, 95],
         [25, 51, 33]] #[[diametro, lectura_pitot, perdida tramo]]

volumen_1 = [1980, 1960, 1880, 1920, 1860]
tiempo_1 = [20.04, 20.12, 19.26, 19.26, 17.97]
volumen_2 = [1920, 1940, 1880, 1980, 1880]
tiempo_2 = [15.14, 15.34, 14.88, 15.10, 14.85]


i = 0
caudal_1 = []
caudal_2 = []
while i < len(volumen_1):
    caudal_1.append(volumen_1[i] / tiempo_1[i])
    caudal_2.append(volumen_2[i] / tiempo_2[i])
    i = i + 1

caudal_1 = statistics.mean(caudal_1)
caudal_2 = statistics.mean(caudal_2)


i = 0
while i < len(lista):
    area_tubo = mt.pi * (lista[i][0] / 2) ** 2
    lista[i].append(area_tubo)
    if lista[i][1] >= 60:
        caudal = 0.0367 * (lista[i][1])**(1/2)
        lista[i].append(caudal)
    if lista[i][1] < 60 and lista[i][1] >= 16:
        caudal = 0.0354 * (lista[i][1])**(1/2)
        lista[i].append(caudal)
    i = i + 1

#medisante ispeccion visual usando aforos volumetricos
lista[0].append(caudal_1 / 1000)
lista[2].append(caudal_2 / 1000)

i = 0
while i < len(lista):
    #[diametro, pitot, perdida, area, caudal, v media, perdida por largo, ]
    lista[i].append((lista[i][-1] / 1000) / (lista[i][-2] / 1000000)) #velocidad media
    lista[i].append(lista[i][2] / 1000 /2.4) #perdida por largo
    lista[i].append((2 * 9.8 * (lista[i][0] / 1000) * lista[i][-1]) / lista[i][5] ** 2)
    i = i + 1
    
# Viscosidad cinematica del agua a 17 °C (m2/s)
nu = 1.0798e-6  

i = 0
while i < len(lista):
    v_media = lista[i][5]           # Velocidad media en m/s
    diametro_m = lista[i][0] / 1000  # Diámetro en metros
    
    reynolds = (v_media * diametro_m) / nu
    if reynolds < 2000:
        regimen = "Laminar"
    elif reynolds <= 4000:
        regimen = "Transicion"
    else:
        regimen = "Turbulento"
        
    
    lista[i].append(reynolds)       # Agrega Reynolds (lista[i][8])
    lista[i].append(regimen)  # lista[i][11]: Régimen de escurrimiento
    i = i + 1

# Rugosidad absoluta del cobre (mm)
e_mm = 0.0015  

i = 0
while i < len(lista):
    d_mm = lista[i][0]       # Diámetro en mm
    reynolds = lista[i][8]   # Número de Reynolds
    f_exp = lista[i][7]      # Coeficiente de fricción experimental
    
    # Parámetro de clasificación hidrodinámica
    param_pared = (e_mm / d_mm) * reynolds * (f_exp ** 0.5)
    
    # Clasificación mediante condicionales
    if param_pared < 14:
        clasificacion = "Pared Lisa"
    elif param_pared <= 200:
        clasificacion = "Transicion"
    else:
        clasificacion = "Pared Rugosa"
        
    lista[i].append(param_pared)    # lista[i][9]: Valor numérico del parámetro
    lista[i].append(clasificacion)  # lista[i][10]: Texto con la clasificación
    i = i + 1

import pandas as pd

# Construcción de diccionarios con valores extraídos de la lista
datos_hidraulicos = {
    "Diámetro [mm]": [
        lista[0][0], lista[1][0], lista[2][0], lista[3][0],
        lista[4][0], lista[5][0], lista[6][0], lista[7][0],
        lista[8][0], lista[9][0], lista[10][0], lista[11][0]
    ],
    "Lectura Pitot [mm]": [
        lista[0][1], lista[1][1], lista[2][1], lista[3][1],
        lista[4][1], lista[5][1], lista[6][1], lista[7][1],
        lista[8][1], lista[9][1], lista[10][1], lista[11][1]
    ],
    "Pérdida Tramo [mm]": [
        lista[0][2], lista[1][2], lista[2][2], lista[3][2],
        lista[4][2], lista[5][2], lista[6][2], lista[7][2],
        lista[8][2], lista[9][2], lista[10][2], lista[11][2]
    ],
    "Área [mm²]": [
        lista[0][3], lista[1][3], lista[2][3], lista[3][3],
        lista[4][3], lista[5][3], lista[6][3], lista[7][3],
        lista[8][3], lista[9][3], lista[10][3], lista[11][3]
    ],
    "Caudal [L/s]": [
        lista[0][4], lista[1][4], lista[2][4], lista[3][4],
        lista[4][4], lista[5][4], lista[6][4], lista[7][4],
        lista[8][4], lista[9][4], lista[10][4], lista[11][4]
    ],
    "Velocidad Media [m/s]": [
        lista[0][5], lista[1][5], lista[2][5], lista[3][5],
        lista[4][5], lista[5][5], lista[6][5], lista[7][5],
        lista[8][5], lista[9][5], lista[10][5], lista[11][5]
    ],
    "J [m/m]": [
        lista[0][6], lista[1][6], lista[2][6], lista[3][6],
        lista[4][6], lista[5][6], lista[6][6], lista[7][6],
        lista[8][6], lista[9][6], lista[10][6], lista[11][6]
    ],
    "f Experimental": [
        lista[0][7], lista[1][7], lista[2][7], lista[3][7],
        lista[4][7], lista[5][7], lista[6][7], lista[7][7],
        lista[8][7], lista[9][7], lista[10][7], lista[11][7]
    ]
}

datos_clasificacion = {
    "Diámetro [mm]": datos_hidraulicos["Diámetro [mm]"],
    "Caudal [L/s]": datos_hidraulicos["Caudal [L/s]"],
    "Reynolds (Re)": [
        lista[0][8], lista[1][8], lista[2][8], lista[3][8],
        lista[4][8], lista[5][8], lista[6][8], lista[7][8],
        lista[8][8], lista[9][8], lista[10][8], lista[11][8]
    ],
    "Régimen": [
        lista[0][9], lista[1][9], lista[2][9], lista[3][9],
        lista[4][9], lista[5][9], lista[6][9], lista[7][9],
        lista[8][9], lista[9][9], lista[10][9], lista[11][9]
    ],
    "Parámetro Pared": [
        lista[0][10], lista[1][10], lista[2][10], lista[3][10],
        lista[4][10], lista[5][10], lista[6][10], lista[7][10],
        lista[8][10], lista[9][10], lista[10][10], lista[11][10]
    ],
    "Tipo de Pared": [
        lista[0][11], lista[1][11], lista[2][11], lista[3][11],
        lista[4][11], lista[5][11], lista[6][11], lista[7][11],
        lista[8][11], lista[9][11], lista[10][11], lista[11][11]
    ]
}

# Creación de DataFrames
df_hidraulica = pd.DataFrame(datos_hidraulicos)
df_clasificacion = pd.DataFrame(datos_clasificacion)

# Aplicar redondeo directo a los DataFrames
df_hidraulica_redondeado = df_hidraulica.round({
    "Área [mm²]": 2,
    "Caudal [L/s]": 4,
    "Velocidad Media [m/s]": 3,
    "J [m/m]": 4,
    "f Experimental": 4
})

df_clasificacion_redondeado = df_clasificacion.round({
    "Caudal [L/s]": 4,
    "Reynolds (Re)": 1,
    "Parámetro Pared": 3
})

# Configuración de ancho de consola de pandas
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

# Impresión de tablas mediante llamadas simples
print("--- TABLA DE PARÁMETROS HIDRÁULICOS ---")
print(df_hidraulica_redondeado)
print("--- TABLA DE CLASIFICACIÓN DE RÉGIMEN Y PARED ---")
print(df_clasificacion_redondeado)

df_hidraulica_redondeado.to_excel(
    "/home/deck/Desktop/tabla_hidraulica.xlsx", 
    index=False
)
df_clasificacion_redondeado.to_excel(
    "/home/deck/Desktop/tabla_clasificacion.xlsx", 
    index=False
)

