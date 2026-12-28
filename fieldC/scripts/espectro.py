"""
Espectro del campo C alrededor de 40 Hz, tal como lo vería un interferómetro.

Dibuja dos figuras y escribe los números derivados:
  1. La línea del halo de materia oscura (física real): la señal de 2030.
  2. El codo de baja frecuencia (física inventada: auras libres y remolino).
Todo lo inventado sale de los pocos parámetros de la sección 2.

Uso:  python scripts/espectro.py           (desde fieldC/)
      python scripts/espectro.py --en      (rótulos formales en inglés, sufijo _en)
      python scripts/espectro.py --es      (rótulos formales en español, sufijo _es)
Sale: figs/linea_halo.{pdf,png}, figs/codo.{pdf,png}
"""

import sys
from pathlib import Path
from math import erfc

import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# 1. Datos reales
# ---------------------------------------------------------------------------
C_LUZ = 299_792.458          # km/s
H_EV = 4.135_667_7e-15       # constante de Planck, eV s
ANIO = 3.156e7               # s

V0 = 238.0                   # km/s, velocidad circular local (dispersión del halo)
V_SOL = 250.0                # km/s, velocidad media del detector respecto al halo
V_ANUAL = 15.0               # km/s, modulación anual (30 km/s de la Tierra, proyectados)
V_ESCAPE = 544.0             # km/s, velocidad de escape de la galaxia

MUERTES_ANIO = 6.0e7         # muertes humanas al año, hoy
NACIDOS = 1.17e11            # humanos nacidos en toda la historia
VIVOS = 8.5e9                # vivos en 2030

# ---------------------------------------------------------------------------
# 2. Parámetros inventados (todos los que hay)
# ---------------------------------------------------------------------------
F0 = 40.0                    # Hz, frecuencia de la masa de C
F_NACE = 37.0                # Hz, frecuencia de un aura recién liberada
SIGMA_NACE = 0.25            # dispersión entre individuos (en ln de la ligadura)
R_REMOLINO = 27_000.0        # km, tamaño del remolino
TAU1 = 100.0                 # años, tiempo en que un aura libre pierde ligadura
TAU2 = 1.0e5                 # años, vida media del remolino
A_CODO = 1.0e-2              # potencia del codo / potencia de la línea del halo

# Del experimento (2030)
T_OBS = 1.0                  # años de datos
RUIDO = 1.0e-4               # suelo de ruido, en unidades de la figura

# ---------------------------------------------------------------------------
# 3. Lo que se deriva
# ---------------------------------------------------------------------------
LAMBDA_BAR = C_LUZ / (2 * np.pi * F0)            # km, alcance mínimo


def alcance(f):
    """Alcance (y tamaño) de una configuración ligada que oscila a f < F0, en km."""
    return LAMBDA_BAR / np.sqrt(1.0 - (f / F0) ** 2)


def frecuencia_de_tamano(r_km):
    """Inversa de alcance(): frecuencia de una configuración de tamaño r_km."""
    return F0 * np.sqrt(1.0 - (LAMBDA_BAR / r_km) ** 2)


F_REMOLINO = frecuencia_de_tamano(R_REMOLINO)
D_NACE = 1.0 - F_NACE / F0                       # ligadura al nacer (fracción de mc2)
D_REM = 1.0 - F_REMOLINO / F0                    # ligadura del remolino

# Un aura libre radia y pierde ligadura: d(t) = D_NACE exp(-t/TAU1).
# Se funde con el remolino cuando su ligadura baja hasta la de este.
T_FUSION = TAU1 * np.log(D_NACE / D_REM)         # años
# Se usa el ritmo de muertes actual para todo el periodo: es una cota superior.
N_SEPARADAS = MUERTES_ANIO * T_FUSION            # auras libres aún separadas
N_FUNDIDAS = NACIDOS - VIVOS - N_SEPARADAS       # auras ya en el remolino

# La señal de cada aura es proporcional a su ligadura. Entonces:
#   ala  = suma sobre auras separadas  -> MUERTES_ANIO * TAU1 * (D_NACE - D_REM)
#   pico = auras fundidas * D_REM
P_ALA_REL = MUERTES_ANIO * TAU1 * (D_NACE - D_REM)
P_PICO_REL = N_FUNDIDAS * D_REM
P_ALA = A_CODO * P_ALA_REL / (P_ALA_REL + P_PICO_REL)
P_PICO = A_CODO * P_PICO_REL / (P_ALA_REL + P_PICO_REL)

RESOLUCION = 1.0 / (T_OBS * ANIO)                # Hz


def linea_halo(delta, v_lab):
    """Densidad espectral de la línea del halo a f = F0 + delta (delta > 0).

    Modelo estándar del halo: maxwelliana de dispersión V0 vista desde un
    detector que se mueve a v_lab, cortada en la velocidad de escape.
    Normalizada a potencia total 1.
    """
    v = C_LUZ * np.sqrt(2.0 * delta / F0)
    s = (C_LUZ ** 2 / (F0 * np.sqrt(np.pi) * V0 * v_lab)) * (
        np.exp(-((v - v_lab) / V0) ** 2) - np.exp(-((v + v_lab) / V0) ** 2)
    )
    return np.where(v < V_ESCAPE + v_lab, s, 0.0)


def ala(delta):
    """Densidad espectral del ala a f = F0 - delta (delta > 0).

    Con la señal proporcional a la ligadura y la ligadura decayendo
    exponencialmente, la potencia por hercio es constante entre el remolino
    y la frecuencia de nacimiento. El borde de nacimiento se suaviza con la
    dispersión entre individuos.
    """
    d = delta / F0
    plano = P_ALA / (F0 * (D_NACE - D_REM))
    nacidas = np.array([0.5 * erfc(np.log(x / D_NACE) / (np.sqrt(2) * SIGMA_NACE)) for x in d])
    return np.where(d > D_REM, plano * nacidas, 0.0)


# ---------------------------------------------------------------------------
# 4. Números
# ---------------------------------------------------------------------------
def numeros():
    v_pico = np.sqrt(V0 ** 2 / 2 + V_SOL ** 2)   # orden de magnitud del máximo
    filas = [
        ("Masa de C", f"{H_EV * F0:.2e} eV"),
        ("Alcance mínimo", f"{LAMBDA_BAR:.0f} km"),
        ("Anchura de la línea del halo", f"{F0 * (v_pico / C_LUZ) ** 2 / 2:.1e} Hz"),
        ("Fin de la línea (velocidad de escape)", f"{F0 * ((V_ESCAPE + V_SOL) / C_LUZ) ** 2 / 2:.1e} Hz sobre F0"),
        ("Resolución con %.0f año de datos" % T_OBS, f"{RESOLUCION:.1e} Hz"),
        ("Aura recién liberada", f"{F_NACE:.1f} Hz, tamaño {alcance(F_NACE):.0f} km"),
        ("Remolino", f"{F_REMOLINO:.3f} Hz ({F0 - F_REMOLINO:.3f} Hz bajo F0), tamaño {R_REMOLINO:.0f} km"),
        ("Ligadura al nacer / del remolino", f"{D_NACE:.3f} / {D_REM:.1e}  (cociente {D_NACE / D_REM:.0f})"),
        ("Tiempo hasta fundirse con el remolino", f"{T_FUSION:.0f} años"),
        ("Auras libres separadas", f"{N_SEPARADAS:.1e}"),
        ("Auras fundidas en el remolino", f"{N_FUNDIDAS:.1e}"),
        ("Potencia pico / ala", f"{P_PICO / P_ALA:.2f}"),
        ("Auras por elemento de resolución en el ala", f"{N_SEPARADAS / T_FUSION * TAU1 / (F0 * (D_NACE - D_REM)) * RESOLUCION:.0f}"),
        ("Aura de 3 años: frecuencia", f"{F0 * (1 - D_NACE * np.exp(-3 / TAU1)):.2f} Hz"),
        ("Aura de 3 años: tamaño", f"{alcance(F0 * (1 - D_NACE * np.exp(-3 / TAU1))):.0f} km"),
        ("Edad a la que un aura supera el radio de la Tierra", f"{TAU1 * np.log(D_NACE / (1 - frecuencia_de_tamano(6371.0) / F0)):.0f} años"),
        ("Años de datos para separar las auras del ala", f"{N_SEPARADAS / T_FUSION * TAU1 / (F0 * (D_NACE - D_REM)) / ANIO:.0f}"),
    ]
    ancho = max(len(a) for a, _ in filas)
    for a, b in filas:
        print(f"{a:<{ancho}}  {b}")


# ---------------------------------------------------------------------------
# 5. Figuras
# ---------------------------------------------------------------------------
AZUL, NARANJA, AGUA = "#257de0", "#f47230", "#00b894"
AZUL_CLARO = "#84b9f3"
TEXTO, TEXTO2, REJILLA = "#191919", "#666666", "#e6e6e6"
MICRO = 1e-6                 # Hz
INGLES = "--en" in sys.argv  # rótulos formales en inglés; sufijo _en
FORMAL = "--es" in sys.argv  # rótulos formales en español; sufijo _es

# Versión española de los rótulos formales (los que son solo símbolos no cambian)
ES_FORMAL = {
    "simulated data, 1 yr": "datos simulados, 1 año",
    "June": "junio",
    "December": "diciembre",
    "annual mean": "media anual",
    r"$S_h(f)$ ($\mu$Hz$^{-1}$, unit total power)": r"$S_h(f)$ ($\mu$Hz$^{-1}$, potencia total unidad)",
    r"$S_h = 0$ for $f < f_0$": r"$S_h = 0$ para $f < f_0$",
    r"halo line, $f_0$": r"línea del halo, $f_0$",
    r"$S(f)$ (Hz$^{-1}$, unit halo power)": r"$S(f)$ (Hz$^{-1}$, potencia del halo unidad)",
    "Maelstrom": "Remolino",
    "Free auras": "Auras libres",
    "detector noise": "ruido del detector",
    "age (yr)": "edad (años)",
}


def T(es, en):
    """Rótulo en el idioma y registro elegidos."""
    if INGLES:
        return en
    if FORMAL:
        return ES_FORMAL.get(en, en)
    return es


def estilo():
    plt.rcParams.update({
        "font.size": 9, "axes.edgecolor": TEXTO2, "axes.labelcolor": TEXTO,
        "xtick.color": TEXTO2, "ytick.color": TEXTO2, "axes.linewidth": 0.6,
    })


def guardar(fig, salida, nombre):
    salida.mkdir(exist_ok=True)
    if INGLES:
        nombre += "_en"
    elif FORMAL:
        nombre += "_es"
    fig.savefig(salida / f"{nombre}.pdf", bbox_inches="tight")
    fig.savefig(salida / f"{nombre}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def figura_halo(salida):
    """La señal de materia oscura: la forma de la línea junto a 40 Hz."""
    estilo()
    fig, eje = plt.subplots(figsize=(8, 4.4))

    x = np.linspace(-40, 170, 4000)                      # microhercios respecto a F0
    def modelo(v_lab):
        d = np.maximum(x, 1e-9) * MICRO
        return np.where(x > 0, linea_halo(d, v_lab), 0.0) * MICRO   # por microhercio

    media = modelo(V_SOL)

    # Datos simulados: un año, promediando 50 elementos de resolución por punto.
    # La potencia de un campo estocástico fluctúa en cada elemento; al promediar
    # M elementos la dispersión relativa es 1/sqrt(M).
    M = 50
    paso = M * RESOLUCION / MICRO
    xd = np.arange(-40 + paso / 2, 170, paso)
    dd = np.maximum(xd, 1e-9) * MICRO
    esperado = np.where(xd > 0, linea_halo(dd, V_SOL), 0.0) * MICRO + RUIDO * MICRO
    rng = np.random.default_rng(2030)
    datos = esperado * rng.gamma(M, 1.0 / M, size=xd.size)

    eje.plot(xd, datos, ls="none", marker="o", ms=2.6, color="#9c9c9c", zorder=2,
             label=T("datos simulados, un año", "simulated data, 1 yr"))
    eje.plot(x, modelo(V_SOL + V_ANUAL), color=AZUL_CLARO, lw=1.4, zorder=3, label=T("junio", "June"))
    eje.plot(x, modelo(V_SOL - V_ANUAL), color=AZUL_CLARO, lw=1.4, ls=(0, (4, 2)), zorder=3,
             label=T("diciembre", "December"))
    eje.plot(x, media, color=AZUL, lw=2, zorder=4, label=T("media anual", "annual mean"))

    eje.axvline(0, color=TEXTO, lw=1.0)
    eje.set_xlim(-40, 170)
    eje.set_ylim(0, 1.25 * media.max())
    eje.set_xlabel(T("Frecuencia respecto a 40 Hz (millonésimas de Hz)", r"$f - f_0$ ($\mu$Hz)"))
    eje.set_ylabel(T("Densidad espectral (potencia de la línea = 1, por µHz)", r"$S_h(f)$ ($\mu$Hz$^{-1}$, unit total power)"))

    y_top = media.max()
    eje.annotate(T("nada por debajo\nde 40 Hz", r"$S_h = 0$ for $f < f_0$"), (-20, 0.16 * y_top), color=TEXTO2, ha="center", fontsize=8)
    eje.annotate(T("40 Hz: la masa", r"$f_0 = mc^2/h$"), (0, 1.25 * y_top), xytext=(-5, -4), textcoords="offset points",
                 color=TEXTO, va="top", ha="right", fontsize=8)
    i_max = int(np.argmax(media))
    eje.annotate(T(f"máximo a {x[i_max]:.0f} µHz", rf"$f_0 + {x[i_max]:.0f}\ \mu$Hz"), (x[i_max], y_top), xytext=(18, 10),
                 textcoords="offset points", color=TEXTO, fontsize=8,
                 arrowprops=dict(arrowstyle="-", color=TEXTO2, lw=0.6))
    fin = F0 * ((V_ESCAPE + V_SOL) / C_LUZ) ** 2 / 2 / MICRO
    eje.annotate(T("fin: velocidad\nde escape", r"$v_{\rm esc} + v_{\rm lab}$"), (fin, 0), xytext=(0, 26), textcoords="offset points",
                 color=TEXTO2, ha="center", fontsize=8,
                 arrowprops=dict(arrowstyle="-", color=TEXTO2, lw=0.6))

    arriba = eje.twiny()
    arriba.set_xlim(eje.get_xlim())
    vel = np.array([200, 300, 400, 500, 600, 700, 800])
    arriba.set_xticks(F0 * (vel / C_LUZ) ** 2 / 2 / MICRO)
    arriba.set_xticklabels([str(v) for v in vel])
    arriba.set_xlabel(T("Velocidad de la materia oscura respecto al detector (km/s)", r"$v$ (km/s)"), color=TEXTO2)
    for lado in ("top", "right", "left"):
        arriba.spines[lado].set_visible(False)

    eje.grid(True, axis="y", color=REJILLA, lw=0.6)
    eje.set_axisbelow(True)
    for lado in ("top", "right"):
        eje.spines[lado].set_visible(False)
    eje.legend(frameon=False, loc="upper right", fontsize=8, labelcolor=TEXTO2)
    guardar(fig, salida, "linea_halo")


def figura_codo(salida):
    """El codo: lo que hay por debajo de 40 Hz."""
    estilo()
    fig, eje = plt.subplots(figsize=(8, 4.6))
    y_min, y_max = 3e-6, 3e6

    d = np.logspace(-3, 1, 2000)                         # Hz por debajo de F0
    eje.plot(d, np.where(ala(d) > 0, ala(d), np.nan), color=AGUA, lw=2)
    altura_pico = P_PICO / RESOLUCION
    eje.vlines(F0 - F_REMOLINO, y_min, altura_pico, color=NARANJA, lw=2)
    eje.axhline(RUIDO, color=TEXTO2, lw=0.8, ls=(0, (4, 3)))

    # La línea del halo queda en el borde derecho: a esta escala no tiene anchura.
    altura_halo = linea_halo(np.array([2e-5]), V_SOL)[0]
    eje.vlines(2e-3, y_min, altura_halo, color=AZUL, lw=4)
    eje.annotate(T("40 Hz\nlínea del halo", r"halo line, $f_0$"), (2e-3, 3e1), xytext=(-6, 0), textcoords="offset points",
                 color=TEXTO, ha="right", va="center", fontsize=8)

    eje.set_xscale("log")
    eje.set_yscale("log")
    eje.set_xlim(10, 2e-3)
    eje.set_ylim(y_min, y_max)
    eje.set_xlabel(T("Hz por debajo de 40 Hz", r"$f_0 - f$ (Hz)"))
    eje.set_ylabel(T("Densidad espectral (potencia del halo = 1, por Hz)", r"$S(f)$ (Hz$^{-1}$, unit halo power)"))

    plano = ala(np.array([0.5]))[0]
    eje.annotate(T("Remolino", "Maelstrom"), (F0 - F_REMOLINO, altura_pico), xytext=(-6, -2),
                 textcoords="offset points", color=TEXTO, va="top", ha="right")
    eje.annotate(T("Auras libres", "Free auras"), (0.4, plano), xytext=(0, 26),
                 textcoords="offset points", color=TEXTO, ha="center")
    eje.annotate(T("ruido del detector", "detector noise"), (6e-3, RUIDO), xytext=(0, 4),
                 textcoords="offset points", color=TEXTO2, ha="center", fontsize=8)

    # Edad típica de un aura a cada frecuencia: t = TAU1 ln(D_NACE / d)
    for edad in (0, 50, 100, 200, 300, 400):
        dx = F0 * D_NACE * np.exp(-edad / TAU1)
        eje.plot([dx], [plano], marker="|", ms=7, color=TEXTO, zorder=5)
        eje.annotate(T("recién\nliberada", "0") if edad == 0 else f"{edad}", (dx, plano), xytext=(0, 7),
                     textcoords="offset points", color=TEXTO2, ha="center", fontsize=8)
    eje.annotate(T("edad del aura (años)", "age (yr)"), (0.4, plano), xytext=(0, -15),
                 textcoords="offset points", color=TEXTO2, ha="center", fontsize=8)

    tam = np.array([2e3, 3e3, 5e3, 1e4, 3e4, 1e5])
    arriba = eje.twiny()
    arriba.set_xscale("log")
    arriba.set_xlim(eje.get_xlim())
    arriba.set_xticks(F0 - frecuencia_de_tamano(tam))
    arriba.set_xticklabels(["2000", "3000", "5000", "10 000", "30 000", "100 000"])
    arriba.minorticks_off()
    arriba.set_xlabel(T("Tamaño (km)", r"$R(f)$ (km)"), color=TEXTO2)
    for lado in ("top", "right", "left"):
        arriba.spines[lado].set_visible(False)

    eje.grid(True, which="major", color=REJILLA, lw=0.6)
    eje.set_axisbelow(True)
    for lado in ("top", "right"):
        eje.spines[lado].set_visible(False)
    guardar(fig, salida, "codo")


if __name__ == "__main__":
    numeros()
    figs = Path(__file__).resolve().parent.parent / "figs"
    figura_halo(figs)
    figura_codo(figs)
