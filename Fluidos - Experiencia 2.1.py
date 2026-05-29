# -*- coding: utf-8 -*-
"""
Created on Sat May 23 01:00:52 2026

@author: wsher
"""

import numpy as np
import matplotlib.pyplot as plt

#medida 1
gradiente_1 = [0.029,
               #0.029,
               0.02175,
               0.0174,
               0.0145,
               0.010875,
               0.006692308,
               0.00435]
zg_1 = [5.964,
        #6.296,
        6.628,
        6.96,
        7.292,
        7.624,
        7.956,
        8.288]



coeficientes = np.polyfit(gradiente_1, zg_1, 1)
pendiente = coeficientes[0]
metacentro = coeficientes[1]


x_extrapola = np.linspace(0, 0.032, 100)
y_extrapola = (pendiente * x_extrapola) + metacentro


plt.figure(figsize=(8, 6))

# Puntos medidos
plt.scatter(gradiente_1, zg_1, color="red", edgecolor="black",
            label="Datos Experimentales")

# Línea de tendencia
plt.plot(x_extrapola, y_extrapola, color="blue", linestyle="--",
         label="Regresión Lineal")


etiqueta_metacentro = "Metacentro = " + str(np.round(metacentro, 2)) + " cm"


plt.scatter(0, metacentro, color="green", edgecolor="black", marker="p", s=100,
            label=etiqueta_metacentro)
plt.scatter(0.029, 6.296, color="black", marker="X", s=70, label="Punto anómalo")


plt.title("Determinación Gráfica del Metacentro - Medición 1")
plt.xlabel("Gradiente de Estabilidad [mm/°]")
plt.ylabel("Centro de Gravedad Vertical Zg [cm]")
plt.xlim(left=-0.001)
plt.grid(True, linestyle=":")

# agrupar leyenda
plt.legend(loc="upper right")


print("Valor de la pendiente ajustada:", pendiente)
print("Cota del Metacentro (M) extrapolada:", metacentro, "cm")

plt.show()