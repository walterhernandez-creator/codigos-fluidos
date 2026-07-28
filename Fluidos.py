#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jul 27 21:22:35 2026
@author: Walter

"""
import math

# ==========================================
# 1. DATOS DE ENTRADA E INSTALACIÓN
# ==========================================

# Aceleracion de gravedad y propiedades del agua
g = 9.81  # m/s^2
nu = 1.005e-6  # m^2/s (viscosidad cinematica a 20°C)
factor_hg = 12.6  # (rho_Hg - rho) / rho

# Geometria Venturi Piezometrico (m)
d_vent_p = 0.038
d_garg_p = 0.019
a2_piezo = (math.pi / 4.0) * (d_garg_p ** 2)
fact_geo_piezo = 1.0 - ((d_garg_p / d_vent_p) ** 4)

# Geometria Venturi Manometrico (m)
d_vent_m = 0.038
d_garg_m = 0.013
a2_mano = (math.pi / 4.0) * (d_garg_m ** 2)
fact_geo_mano = 1.0 - ((d_garg_m / d_vent_m) ** 4)

# Geometria Tubo Pitot (m)
d_pitot = 0.019
a_pitot = (math.pi / 4.0) * (d_pitot ** 2)

# Caudales promedios aforados (cm^3/s)
q_aforo_cm3 = [380.77, 312.66, 220.82, 335.89]

# Convertir caudales a m^3/s
q_aforo = []
i = 0
while i < len(q_aforo_cm3):
    q_aforo.append(q_aforo_cm3[i] / 1000000.0)
    i = i + 1

# Lecturas piezometricas delta h (m)
dh_piezo = [0.373, 0.240, 0.126, 0.282]
dh_mano = [0.042, 0.026, 0.012, 0.028]
dh_pitot = [0.159, 0.103, 0.053, 0.120]


# ==========================================
# 2. PROCESAMIENTO VENTURI PIEZOMÉTRICO
# ==========================================

cd_piezo_list = []
i = 0
while i < 3:
    num = 2.0 * g * dh_piezo[i]
    q_teor = a2_piezo * math.sqrt(num / fact_geo_piezo)
    cd = q_aforo[i] / q_teor
    cd_piezo_list.append(cd)
    i = i + 1

# Promedio Cd piezometrico
suma = 0.0
i = 0
while i < len(cd_piezo_list):
    suma = suma + cd_piezo_list[i]
    i = i + 1
cd_piezo_prom = suma / len(cd_piezo_list)

# Validacion Venturi Piezometrico
num_val = 2.0 * g * dh_piezo[3]
q_teor_val_p = a2_piezo * math.sqrt(num_val / fact_geo_piezo)
q_calc_val_p = cd_piezo_prom * q_teor_val_p
err_p = abs(q_aforo[3] - q_calc_val_p) / q_aforo[3] * 100.0


# ==========================================
# 3. PROCESAMIENTO VENTURI MANOMÉTRICO
# ==========================================

cd_mano_list = []
i = 0
while i < 3:
    num = 2.0 * g * dh_mano[i] * factor_hg
    q_teor = a2_mano * math.sqrt(num / fact_geo_mano)
    cd = q_aforo[i] / q_teor
    cd_mano_list.append(cd)
    i = i + 1

# Promedio Cd manometrico
suma = 0.0
i = 0
while i < len(cd_mano_list):
    suma = suma + cd_mano_list[i]
    i = i + 1
cd_mano_prom = suma / len(cd_mano_list)

# Validacion Venturi Manometrico
num_val_m = 2.0 * g * dh_mano[3] * factor_hg
q_teor_val_m = a2_mano * math.sqrt(num_val_m / fact_geo_mano)
q_calc_val_m = cd_mano_prom * q_teor_val_m
err_m = abs(q_aforo[3] - q_calc_val_m) / q_aforo[3] * 100.0


# ==========================================
# 4. PROCESAMIENTO TUBO DE PITOT Y REYNOLDS
# ==========================================

v_max_list = []
v_med_list = []
re_list = []
n_list = []

i = 0
while i < 4:
    v_max = math.sqrt(2.0 * g * dh_pitot[i])
    v_med = q_aforo[i] / a_pitot
    re = (v_med * d_pitot) / nu

    v_max_list.append(v_max)
    v_med_list.append(v_med)
    re_list.append(re)

    # Despeje de n para los 3 primeros casos
    if i < 3:
        k = q_aforo[i] / ((math.pi * (d_pitot ** 2) / 2.0) * v_max)
        # Ecuacion cuadratica: (2K - 1)n^2 + 3Kn + K = 0
        a_eq = (2.0 * k) - 1.0
        b_eq = 3.0 * k
        c_eq = k

        disc = (b_eq ** 2) - (4.0 * a_eq * c_eq)
        n_val = (-b_eq - math.sqrt(disc)) / (2.0 * a_eq)
        n_list.append(n_val)

    i = i + 1

# Promedio exponente n
suma = 0.0
i = 0
while i < len(n_list):
    suma = suma + n_list[i]
    i = i + 1
n_prom = suma / len(n_list)

# Validacion Pitot
v_max_val = v_max_list[3]
factor_n = (n_prom ** 2) / ((2.0 * (n_prom ** 2)) + (3.0 * n_prom) + 1.0)
q_calc_val_pitot = (math.pi * (d_pitot ** 2) / 2.0) * v_max_val * factor_n
err_pitot = abs(q_aforo[3] - q_calc_val_pitot) / q_aforo[3] * 100.0


# ==========================================
# 5. PRESENTACIÓN DE RESULTADOS
# ==========================================

print("=== RESULTADOS EXPERIENCIA N° 3 ===")
print("")

print("--- Venturi Piezometrico ---")
i = 0
while i < 3:
    text = "Calibracion " + str(i + 1) + " -> Cd: "
    print(text + str(round(cd_piezo_list[i], 4)))
    i = i + 1
print("Cd Promedio: " + str(round(cd_piezo_prom, 4)))
print("Q_calc Validacion: " + str(round(q_calc_val_p * 1000000.0, 2)) + " cm^3/s")
print("Error Validacion: " + str(round(err_p, 2)) + " %")
print("")

print("--- Venturi Manometrico ---")
i = 0
while i < 3:
    text = "Calibracion " + str(i + 1) + " -> Cd: "
    print(text + str(round(cd_mano_list[i], 4)))
    i = i + 1
print("Cd Promedio: " + str(round(cd_mano_prom, 4)))
print("Q_calc Validacion: " + str(round(q_calc_val_m * 1000000.0, 2)) + " cm^3/s")
print("Error Validacion: " + str(round(err_m, 2)) + " %")
print("")

print("--- Tubo de Pitot Estatico ---")
i = 0
while i < 4:
    if i < 3:
        tag = "Calibracion " + str(i + 1)
    else:
        tag = "Validacion"

    print(tag + ":")
    print("  V_max: " + str(round(v_max_list[i], 3)) + " m/s")
    print("  V_med: " + str(round(v_med_list[i], 3)) + " m/s")
    print("  Reynolds: " + str(round(re_list[i], 1)))
    if i < 3:
        print("  n (Prandtl): " + str(round(n_list[i], 3)))
    i = i + 1

print("n Promedio: " + str(round(n_prom, 3)))
print("Q_calc Validacion: " + str(round(q_calc_val_pitot * 1000000.0, 2)) + " cm^3/s")
print("Error Validacion: " + str(round(err_pitot, 2)) + " %")