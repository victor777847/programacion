"""Porcentaje de aprobados por grupo"""

m_daw_d, a_daw_d = 30, 24
m_daw_v, a_daw_v = 28, 19
m_asir, a_asir = 31, 27

# 2. Cálculo de totales y porcentajes
porc_daw_d = (a_daw_d / m_daw_d) * 100
porc_daw_v = (a_daw_v / m_daw_v) * 100
porc_asir = (a_asir / m_asir) * 100

tot_m = m_daw_d + m_daw_v + m_asir
tot_a = a_daw_d + a_daw_v + a_asir
porc_tot = (tot_a / tot_m) * 100

# Formateo de los porcentajes: 1 decimal, coma decimal y " %" al final
p_daw_d_str = f"{porc_daw_d:.1f}".replace(".", ",") + " %"
p_daw_v_str = f"{porc_daw_v:.1f}".replace(".", ",") + " %"
p_asir_str = f"{porc_asir:.1f}".replace(".", ",") + " %"
p_tot_str = f"{porc_tot:.1f}".replace(".", ",") + " %"

# 3. Muestra de la tabla alineada a la derecha
separador = "-" * 53

print(f"{'Grupo':<16}{'Matriculados':>13} {'Aprobados':>9} {'Porcentaje':>12}")
print(separador)
print(f"{'1.º DAW D':<16}{m_daw_d:>13} {a_daw_d:>9} {p_daw_d_str:>12}")
print(f"{'1.º DAW V':<16}{m_daw_v:>13} {a_daw_v:>9} {p_daw_v_str:>12}")
print(f"{'1.º ASIR':<16}{m_asir:>13} {a_asir:>9} {p_asir_str:>12}")
print(separador)
print(f"{'Total':<16}{tot_m:>13} {tot_a:>9} {p_tot_str:>12}")