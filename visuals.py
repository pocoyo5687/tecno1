"""Figuras (matplotlib) para el juego de Streamlit y para el PDF."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, Ellipse, FancyArrowPatch

import content

OR = "#E8511A"   # naranja
NV = "#1F3A6E"   # azul marino
GR = "#2E8B57"   # verde
RD = "#B71C1C"   # rojo
BL = "#2F80ED"   # azul
GY = "#6B7280"
LT = "#FDF1EA"   # naranja muy claro
PU = "#6A3FA0"

plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})


# ------------------------------------------------------------ utilidades
def _canvas(w, h, xlim=(0, 100), ylim=(0, 100)):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis("off")
    return fig, ax


def _box(ax, x, y, w, h, text, fc=NV, tc="white", fs=10, ec=None, bold=True, ls="-", lw=1.5):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.5",
                       fc=fc, ec=ec or fc, lw=lw, ls=ls)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", color=tc, fontsize=fs,
            fontweight="bold" if bold else "normal", wrap=True, linespacing=1.25)


def _arrow(ax, x1, y1, x2, y2, color=GY, lw=2.2, style="-|>", ms=16, ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms,
                                 color=color, lw=lw, ls=ls, shrinkA=0, shrinkB=0))


def _title(fig, text):
    fig.suptitle(text, fontsize=12, fontweight="bold", color=NV, y=0.99)


# ------------------------------------------------------------ energía
def fig_energia_barras(m, h, v, g=9.81):
    ep, ec = m * g * h, 0.5 * m * v ** 2
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    bars = ax.bar(["Potencial\nEp = m·g·h", "Cinética\nEc = ½·m·v²"], [ep, ec], color=[OR, BL], width=0.55)
    for b, val in zip(bars, [ep, ec]):
        ax.text(b.get_x() + b.get_width() / 2, val, f"{val:,.0f} J".replace(",", " "), ha="center", va="bottom",
                fontweight="bold", color=NV)
    ax.set_ylabel("Energía (J)")
    ax.set_ylim(0, max(ep, ec, 1) * 1.2)
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    return fig


def fig_caida_libre(m, h0, g=9.81):
    h = np.linspace(h0, 0, 100)
    ep = m * g * h
    ec = m * g * (h0 - h)
    fig, ax = plt.subplots(figsize=(5.6, 3.3))
    ax.plot(h0 - h, ep, color=OR, lw=2.5, label="Energía potencial")
    ax.plot(h0 - h, ec, color=BL, lw=2.5, label="Energía cinética")
    ax.plot(h0 - h, ep + ec, color=GR, lw=2, ls="--", label="Energía total (constante)")
    ax.set_xlabel("Altura descendida (m)"); ax.set_ylabel("Energía (J)")
    ax.set_title("Caída libre: Ep se transforma en Ec", color=NV, fontweight="bold", fontsize=10)
    ax.legend(fontsize=8); ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def fig_ep_ec_curvas(m=1000):
    g = 9.81
    fig, axs = plt.subplots(1, 2, figsize=(7.6, 3.0))
    h = np.linspace(0, 100, 100)
    axs[0].plot(h, m * g * h / 1000, color=OR, lw=2.5)
    axs[0].set_title("Ep = m·g·h  (lineal con h)", fontsize=10, color=NV, fontweight="bold")
    axs[0].set_xlabel("Altura h (m)"); axs[0].set_ylabel("Ep (kJ)  [m = 1 000 kg]")
    v = np.linspace(0, 30, 100)
    axs[1].plot(v, 0.5 * m * v ** 2 / 1000, color=BL, lw=2.5)
    axs[1].set_title("Ec = ½·m·v²  (cuadrática con v)", fontsize=10, color=NV, fontweight="bold")
    axs[1].set_xlabel("Velocidad v (m/s)"); axs[1].set_ylabel("Ec (kJ)  [m = 1 000 kg]")
    for a in axs: a.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def fig_ec_ejemplos():
    labels = ["1 000 kg\n10 m/s", "1 000 kg\n20 m/s", "2 000 kg\n20 m/s"]
    vals = [0.5 * 1000 * 10 ** 2, 0.5 * 1000 * 20 ** 2, 0.5 * 2000 * 20 ** 2]
    fig, ax = plt.subplots(figsize=(5.6, 3.0))
    bars = ax.bar(labels, vals, color=[BL, BL, GR], width=0.55)
    for b, val in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, val, f"{val:,.0f} J".replace(",", " "), ha="center", va="bottom", fontweight="bold", color=NV)
    ax.set_ylabel("Ec (J)"); ax.set_ylim(0, 480000); ax.grid(axis="y", alpha=0.3)
    ax.set_title("Duplicar v → Ec ×4   |   Duplicar m → Ec ×2", fontsize=10, color=NV, fontweight="bold")
    fig.tight_layout()
    return fig


def fig_transformacion_coche(eficiencia=25):
    fig, ax = _canvas(7.4, 2.6)
    _box(ax, 1, 25, 26, 50, "Energía química\ndel combustible\n100 %", fc=GR, fs=9)
    _box(ax, 38, 35, 18, 30, "Motor", fc=NV, fs=11)
    _box(ax, 74, 62, 24, 26, f"Movimiento\n(cinética)\n≈ {eficiencia} %", fc=BL, fs=9)
    _box(ax, 74, 12, 24, 26, f"Calor y sonido\n(térmica)\n≈ {100 - eficiencia} %", fc=OR, fs=9)
    _arrow(ax, 29, 50, 37, 50); _arrow(ax, 58, 55, 73, 72); _arrow(ax, 58, 45, 73, 28)
    ax.text(50, 96, "Energía total ANTES = energía total DESPUÉS (valores ilustrativos)", ha="center", fontsize=9, color=NV, style="italic")
    return fig


# ------------------------------------------------------------ sistemas
def fig_sistemas(destacar=None):
    fig, ax = _canvas(8, 3.4, ylim=(0, 100))
    datos = [
        (17, "ABIERTO", "masa + energía", BL, "Reactor continuo, turbina"),
        (50, "CERRADO", "solo energía", GR, "Gas en cilindro con pistón"),
        (83, "AISLADO", "nada", GY, "Termo perfecto"),
    ]
    for cx, nombre, inter, col, ej in datos:
        ax.add_patch(Ellipse((cx, 55), 28, 46, fc="white", ec=col, lw=3, ls="-" if nombre == "AISLADO" else "--"))
        ax.text(cx, 59, nombre, ha="center", fontsize=11, fontweight="bold", color=col)
        ax.text(cx, 50, "Sistema", ha="center", fontsize=9, color=GY)
        ax.text(cx, 20, f"Intercambia:\n{inter}", ha="center", fontsize=9, color=NV, fontweight="bold")
        ax.text(cx, 6, ej, ha="center", fontsize=8, color=GY, style="italic")
    # abierto: entra y sale materia + energía
    _arrow(ax, 0.5, 55, 11, 55, RD, 3); _arrow(ax, 23, 55, 35, 55, RD, 3)
    ax.text(0.5, 61, "masa +\nenergía", fontsize=7, color=RD)
    # cerrado: solo energía
    _arrow(ax, 44, 96, 44, 80, OR, 3); _arrow(ax, 56, 80, 56, 96, OR, 3)
    ax.text(50, 98, "calor / trabajo", ha="center", fontsize=7, color=OR)
    # aislado: bloqueado
    _arrow(ax, 64, 55, 68.5, 55, GY, 3, style="-")
    ax.text(70, 55, "✕", fontsize=14, color=RD, fontweight="bold", va="center", ha="center")
    return fig


def fig_frontera():
    fig, ax = _canvas(7, 3.6)
    ax.add_patch(Ellipse((50, 50), 56, 78, fc="#F3F4F6", ec=NV, lw=3, ls="--"))
    ax.text(50, 88, "SISTEMA", ha="center", fontsize=12, fontweight="bold", color=NV)
    ax.text(50, 8, "ENTORNO (todo lo demás)", ha="center", fontsize=10, color=BL, fontweight="bold")
    ax.text(50, 76, "frontera del sistema", ha="center", fontsize=8, color=RD, style="italic")
    _box(ax, 38, 54, 24, 10, "Proceso", fc=OR, fs=10)
    _box(ax, 38, 36, 24, 10, "Equipo", fc=OR, fs=10)
    _arrow(ax, 4, 50, 22, 50, color=OR, lw=3); _arrow(ax, 78, 50, 96, 50, color=BL, lw=3)
    ax.text(3, 56, "ENTRADA\n(alimentación)", fontsize=9, color=OR, fontweight="bold")
    ax.text(79, 56, "SALIDA\n(producto)", fontsize=9, color=BL, fontweight="bold")
    return fig


def fig_jerarquia():
    fig, ax = _canvas(5.4, 3.4)
    cols = [OR, "#D9531E", "#B5451A", RD]
    for i, (n, c) in enumerate(zip(["SISTEMA", "PROCESOS", "ACTIVIDADES", "TAREAS"], cols)):
        w, h = 96 - i * 24, 92 - i * 24
        ax.add_patch(Ellipse((50, 50), w, h, fc="none", ec=c, lw=2.5))
        ax.text(50, 50 + h / 2 - 6 if i < 3 else 50, n, ha="center", va="center", fontsize=9, fontweight="bold", color=c)
    return fig


def fig_intensivas_extensivas():
    fig, axs = plt.subplots(1, 2, figsize=(7.6, 3.0))
    for ax in axs:
        ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
    ax = axs[0]
    ax.add_patch(Rectangle((1, 1), 3, 3, fc="#BFE0FF", ec=NV, lw=2))
    ax.text(2.5, 4.4, "Muestra completa", ha="center", fontsize=8, color=NV)
    ax.text(2.5, 0.3, "m = 2 kg\nV = 2 L\nT = 25 °C", ha="center", fontsize=8, color=NV)
    ax.add_patch(Rectangle((6, 1), 1.5, 3, fc="#BFE0FF", ec=NV, lw=2))
    ax.text(6.75, 4.4, "Mitad", ha="center", fontsize=8, color=NV)
    ax.text(6.75, 0.3, "m = 1 kg\nV = 1 L\nT = 25 °C", ha="center", fontsize=8, color=NV)
    _arrow2 = FancyArrowPatch((4.3, 2.5), (5.7, 2.5), arrowstyle="-|>", mutation_scale=14, color=OR, lw=2)
    ax.add_patch(_arrow2); ax.text(5, 3.0, "dividir", ha="center", fontsize=8, color=OR)
    ax.set_title("Masa y volumen cambian; T no", fontsize=9, color=NV, fontweight="bold")
    ax = axs[1]
    ax.axis("on"); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.text(0.02, 0.88, "INTENSIVAS (no dependen de la cantidad)", fontsize=9, color=RD, fontweight="bold")
    ax.text(0.02, 0.74, "Temperatura · Presión · Color\nDureza · Brillo · Punto de ebullición", fontsize=9, color=NV)
    ax.text(0.02, 0.48, "EXTENSIVAS (dependen de la cantidad)", fontsize=9, color=GR, fontweight="bold")
    ax.text(0.02, 0.34, "Masa · Volumen · Peso\nTamaño · Longitud", fontsize=9, color=NV)
    fig.tight_layout()
    return fig


# ------------------------------------------------------------ procesos
def fig_proceso():
    fig, ax = _canvas(7.4, 3.8)
    _box(ax, 33, 82, 34, 12, "MATERIAS PRIMAS", fc=NV, fs=10)
    _box(ax, 30, 56, 40, 14, "PROCESO INDUSTRIAL", fc=NV, fs=11)
    _box(ax, 38, 32, 24, 11, "PRODUCTOS", fc="#0E8A8A", fs=10)
    _box(ax, 38, 8, 24, 11, "MERCADO", fc=NV, fs=10)
    _box(ax, 2, 32, 22, 11, "RESIDUOS", fc=PU, fs=10)
    _box(ax, 76, 32, 22, 11, "SUBPRODUCTOS", fc=PU, fs=9)
    _box(ax, 2, 8, 22, 11, "UTILIZACIÓN", fc="#9BD36A", tc="#1B4D1B", fs=9)
    _arrow(ax, 50, 81, 50, 71, OR, 3); _arrow(ax, 50, 55, 50, 44, OR, 3); _arrow(ax, 50, 31, 50, 20, OR, 3)
    _arrow(ax, 33, 56, 18, 45, OR, 3); _arrow(ax, 67, 56, 82, 45, OR, 3)
    _arrow(ax, 37, 13, 25, 13, OR, 3); _arrow(ax, 13, 20, 13, 31, GR, 2)
    _arrow(ax, 88, 31, 88, 14, GY, 2); _arrow(ax, 88, 14, 63, 13, GY, 2, style="-")
    _arrow(ax, 88, 45, 88, 63, GR, 2, style="-"); _arrow(ax, 88, 63, 71, 63, GR, 2)
    return fig


def fig_clasificacion_procesos():
    fig, ax = _canvas(7.6, 3.6)
    ax.text(25, 96, "Según la FORMA de operación", ha="center", fontsize=10, fontweight="bold", color=OR)
    ax.text(75, 96, "Según el COMPORTAMIENTO temporal", ha="center", fontsize=10, fontweight="bold", color=OR)
    items_l = [("Intermitente (batch)", "Se carga, ocurre el proceso y se descarga.\nEj.: hornada de pan", BL),
               ("Continuo", "Alimentación y salida permanentes.\nEj.: producción de acero", GR),
               ("Semiintermitente", "Mezcla de continuo e intermitente", PU)]
    items_r = [("Estacionario", "Variables NO cambian con el tiempo.\nEj.: tubería con caudal constante", GR),
               ("Transitorio", "Una o más variables cambian.\nEj.: llenado de un tanque, arranque", RD)]
    for i, (t, d, c) in enumerate(items_l):
        y = 68 - i * 30
        _box(ax, 2, y, 44, 22, "", fc="white", ec=c, lw=2)
        ax.text(24, y + 16, t, ha="center", fontsize=9, fontweight="bold", color=c)
        ax.text(24, y + 7, d, ha="center", fontsize=7.5, color=NV)
    for i, (t, d, c) in enumerate(items_r):
        y = 68 - i * 30
        _box(ax, 54, y, 44, 22, "", fc="white", ec=c, lw=2)
        ax.text(76, y + 16, t, ha="center", fontsize=9, fontweight="bold", color=c)
        ax.text(76, y + 7, d, ha="center", fontsize=7.5, color=NV)
    ax.text(76, 12, "Intermitentes y semiintermitentes\nson siempre TRANSITORIOS", ha="center", fontsize=8, color=RD, style="italic")
    return fig


def fig_estacionario_transitorio():
    t = np.linspace(0, 10, 100)
    fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.8), sharey=True)
    axs[0].plot(t, np.full_like(t, 50), color=GR, lw=3)
    axs[0].set_title("Estacionario: tubería con caudal constante", fontsize=9, color=GR, fontweight="bold")
    axs[1].plot(t, 5 * t, color=RD, lw=3)
    axs[1].set_title("Transitorio: llenado de un tanque", fontsize=9, color=RD, fontweight="bold")
    for a in axs:
        a.set_xlabel("Tiempo"); a.grid(alpha=0.3); a.set_ylim(0, 60)
    axs[0].set_ylabel("Variable de proceso")
    fig.tight_layout()
    return fig


def fig_flujo_yogur(resuelto=True, orden=None):
    pasos = content.YOGUR_PASOS
    fig, ax = _canvas(7.6, 5.6)
    col1 = list(range(0, 7)); col2 = list(range(7, 13))
    for col, idxs, x in ((1, col1, 4), (2, col2, 54)):
        for k, i in enumerate(idxs):
            y = 90 - k * 13.2
            _box(ax, x, y - 4, 42, 9, f"{i + 1}. {pasos[i][0]}", fc=NV if i < 5 else (GR if i < 12 else OR), fs=8)
            if k < len(idxs) - 1:
                _arrow(ax, x + 21, y - 5, x + 21, y - 8.7, GY, 2, ms=12)
    _arrow(ax, 46, 90 - 6 * 13.2 - 4.5, 54 + 0, 90 + 0 - 4.5 + 0 - 0, GY, 0.01)  # (invisible, evita solapes)
    ax.text(25, 98, "Parte 1: recepción → pasteurización → fermentación", ha="center", fontsize=8, color=NV, style="italic")
    ax.text(75, 98, "Parte 2: acabado y conservación", ha="center", fontsize=8, color=GR, style="italic")
    _arrow(ax, 46, 14, 52, 90 - 4.5, GY, 2, ms=12, ls=":")
    return fig


def fig_benceno():
    fig, ax = _canvas(8, 3.8)
    _box(ax, 24, 52, 16, 28, "REACTOR", fc="white", tc=RD, ec=RD, fs=9)
    _box(ax, 48, 56, 18, 20, "SEPARADOR\nDE GAS", fc="white", tc=RD, ec=RD, fs=8)
    _box(ax, 74, 12, 10, 44, "COLUMNA", fc="white", tc=RD, ec=RD, fs=8)
    _arrow(ax, 3, 72, 23, 72, RD); ax.text(2, 80, "Tolueno\n(alimentación)", fontsize=8, color=RD)
    _arrow(ax, 3, 58, 23, 58, RD); ax.text(2, 46, "Hidrógeno\n(alimentación)", fontsize=8, color=RD)
    _arrow(ax, 41, 66, 47, 66, RD)
    _arrow(ax, 57, 77, 57, 92, RD); _arrow(ax, 57, 92, 98, 92, RD); ax.text(70, 94, "Mezcla de gases (H₂, CH₄)", fontsize=8, color=RD)
    _arrow(ax, 57, 55, 57, 40, RD); _arrow(ax, 57, 40, 73, 40, RD); ax.text(48, 31, "Mezcla de\nlíquidos", fontsize=8, color=RD)
    _arrow(ax, 79, 57, 79, 66, RD); _arrow(ax, 79, 66, 98, 66, RD); ax.text(85, 69, "Benceno", fontsize=8, color=RD, fontweight="bold")
    _arrow(ax, 79, 11, 79, 4, RD, style="-"); _arrow(ax, 79, 4, 32, 4, RD, style="-"); _arrow(ax, 32, 4, 32, 51, RD)
    ax.text(45, 6.5, "Reciclo de tolueno sin convertir", fontsize=8, color=RD)
    ax.text(0, 20, "Conversión: 75 % del tolueno", fontsize=8, color=NV, style="italic")
    ax.text(0, 12, "C$_7$H$_8$ + H$_2$ → C$_6$H$_6$ + CH$_4$", fontsize=9, color=NV)
    return fig


def fig_pfd_evaporador():
    fig, ax = _canvas(8, 3.4)
    for k, x in enumerate([12, 42, 72]):
        ax.add_patch(FancyBboxPatch((x, 22), 18, 50, boxstyle="round,pad=0.4,rounding_size=4", fc="#E8F0FE", ec=NV, lw=2))
        ax.text(x + 9, 46, f"EFECTO\n{k + 1}", ha="center", va="center", fontsize=9, fontweight="bold", color=NV)
        _arrow(ax, x + 9, 21, x + 9, 10, BL); ax.text(x + 10.5, 11, "Condensado", fontsize=7, color=BL)
    _arrow(ax, 1, 40, 11, 40, RD); ax.text(0, 44, "Vapor saturado\n(caldera)", fontsize=7, color=RD)
    _arrow(ax, 1, 28, 11, 28, GR); ax.text(0, 18, "Jugo a procesar", fontsize=7, color=GR)
    _arrow(ax, 31, 28, 41, 28, GR); _arrow(ax, 61, 28, 71, 28, GR)
    # vapor del efecto 1 -> calefacción del efecto 2; del 2 -> 3
    for x0 in (21, 51):
        _arrow(ax, x0, 73, x0, 88, RD, style="-"); _arrow(ax, x0, 88, x0 + 15, 88, RD, style="-")
        _arrow(ax, x0 + 15, 88, x0 + 15, 40, RD, style="-"); _arrow(ax, x0 + 15, 40, x0 + 20, 40, RD)
    ax.text(22, 90, "Vapor evap. 1", fontsize=7, color=RD); ax.text(52, 90, "Vapor evap. 2", fontsize=7, color=RD)
    _arrow(ax, 91, 36, 99, 36, GR); ax.text(87, 24, "Jugo\nconcentrado", fontsize=7, color=GR)
    ax.text(50, 99, "PFD: equipos mayores y corrientes (sin detalles de tuberías)", ha="center", fontsize=9, color=NV, fontweight="bold")
    return fig


# ------------------------------------------------------------ balances
def fig_ecuacion_balance():
    fig, ax = _canvas(8, 2.6)
    items = [("ENTRADA", "entra por la frontera", BL), ("+", "", GY), ("GENERACIÓN", "se produce dentro", GR),
             ("−", "", GY), ("SALIDA", "sale por la frontera", RD), ("−", "", GY),
             ("CONSUMO", "se consume dentro", OR), ("=", "", GY), ("ACUMULACIÓN", "se acumula dentro", PU)]
    xs = [1, 17, 21, 37, 41, 57, 61, 77, 81]
    ws = [15, 3, 15, 3, 15, 3, 15, 3, 18]
    for (t, d, c), x, w in zip(items, xs, ws):
        if d:
            _box(ax, x, 45, w, 26, t, fc=c, fs=8)
            ax.text(x + w / 2, 30, d, ha="center", va="top", fontsize=7.5, color=NV)
        else:
            ax.text(x + w / 2, 58, t, ha="center", va="center", fontsize=20, color=NV, fontweight="bold")
    ax.text(50, 92, "Ecuación general del balance", ha="center", fontsize=11, color=NV, fontweight="bold")
    return fig


def fig_cascada(ent, gen, sal, con, unidad="kg/h"):
    acu = ent + gen - sal - con
    etiquetas = ["Entrada", "+ Generación", "− Salida", "− Consumo", "Acumulación"]
    deltas = [ent, gen, -sal, -con]
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    base = 0
    for i, d in enumerate(deltas):
        color = GR if d >= 0 else RD
        ax.bar(i, d, bottom=base, color=color, width=0.55)
        ax.text(i, base + d / 2, f"{abs(d):g}", ha="center", va="center", color="white", fontweight="bold")
        base += d
    ax.bar(4, acu, color=PU if acu >= 0 else "#8E24AA", width=0.55)
    ax.text(4, acu / 2 if acu else 0.5, f"{acu:g}", ha="center", va="center", color="white", fontweight="bold")
    ax.axhline(0, color="black", lw=1)
    ax.set_xticks(range(5)); ax.set_xticklabels(etiquetas, fontsize=8)
    ax.set_ylabel(unidad); ax.grid(axis="y", alpha=0.3)
    ax.set_title(f"Resultado: acumulación = {acu:g} {unidad}", fontsize=10, color=NV, fontweight="bold")
    fig.tight_layout()
    return fig


def fig_conservacion_masa():
    fig, axs = plt.subplots(1, 2, figsize=(7.6, 3.0), gridspec_kw={"width_ratios": [1.3, 1]})
    ax = axs[0]; ax.set_xlim(0, 100); ax.set_ylim(0, 40); ax.axis("off")
    ax.text(50, 35, "CH$_4$ + 2 O$_2$  →  CO$_2$ + 2 H$_2$O", ha="center", fontsize=13, color=NV, fontweight="bold")
    _box(ax, 5, 8, 36, 16, "REACTIVOS\n1 C · 4 H · 4 O", fc=BL, fs=9)
    _box(ax, 59, 8, 36, 16, "PRODUCTOS\n1 C · 4 H · 4 O", fc=GR, fs=9)
    _arrow(ax, 43, 16, 57, 16, OR, 3)
    ax2 = axs[1]
    at = ["C", "H", "O"]; r = [1, 4, 4]; p = [1, 4, 4]
    x = np.arange(3)
    ax2.bar(x - 0.18, r, 0.36, color=BL, label="Reactivos"); ax2.bar(x + 0.18, p, 0.36, color=GR, label="Productos")
    ax2.set_xticks(x); ax2.set_xticklabels(at); ax2.set_ylabel("Nº de átomos"); ax2.legend(fontsize=8)
    ax2.set_title("Mismos átomos antes y después", fontsize=9, color=NV, fontweight="bold")
    fig.tight_layout()
    return fig


def fig_poblacion():
    return fig_cascada(80000, 30000, 95000, 18000, "personas/año")


def fig_naranja():
    fig, ax = _canvas(7.2, 2.4)
    _box(ax, 2, 35, 24, 30, "ENTRADA\n1000 kg/h\nde naranjas", fc=OR, fs=9)
    _box(ax, 38, 30, 24, 40, "EXTRACCIÓN\n(sin reacción:\ngeneración = 0\nconsumo = 0)", fc=NV, fs=8)
    _box(ax, 74, 56, 24, 28, "500 kg/h\nde jugo", fc=GR, fs=9)
    _box(ax, 74, 14, 24, 28, "500 kg/h cáscaras\ny pulpa", fc=PU, fs=8)
    _arrow(ax, 27, 50, 37, 50, GY); _arrow(ax, 63, 58, 73, 68, GY); _arrow(ax, 63, 42, 73, 30, GY)
    ax.text(50, 92, "Balance de masa: 1000 = 500 + 500", ha="center", fontsize=10, color=NV, fontweight="bold")
    return fig


def fig_energia_olla(e1, e2):
    e3 = e1 - e2
    fig, ax = plt.subplots(figsize=(5.2, 3.1))
    bars = ax.bar(["E1\nllama (entra)", "E2\npérdidas (sale)", "E3\nabsorbida\npor el agua"], [e1, -e2 if False else e2, e3],
                  color=[OR, RD, BL if e3 >= 0 else "#8E24AA"], width=0.55)
    for b, v in zip(bars, [e1, e2, e3]):
        ax.text(b.get_x() + b.get_width() / 2, v, f"{v:g} kW", ha="center", va="bottom", fontweight="bold", color=NV)
    ax.axhline(0, color="black", lw=1)
    ax.set_ylabel("Potencia (kW)"); ax.grid(axis="y", alpha=0.3)
    ax.set_title("E1 − E2 = E3", fontsize=10, color=NV, fontweight="bold")
    fig.tight_layout()
    return fig


def fig_bomba(Q=50, H=20, rho=1000, eta=75):
    fig, ax = _canvas(8, 3.4)
    ax.add_patch(Rectangle((2, 15), 22, 40, fc="#BFE0FF", ec=NV, lw=2.5))
    ax.text(13, 62, "Tanque de\nalmacenamiento", ha="center", fontsize=8, color=NV, fontweight="bold")
    ax.add_patch(Rectangle((70, 15), 16, 55, fc="#E5E7EB", ec=NV, lw=2.5))
    ax.text(78, 77, "Unidad de\nproceso", ha="center", fontsize=8, color=NV, fontweight="bold")
    ax.add_patch(Circle((42, 22), 5, fc=BL, ec=NV, lw=2)); ax.text(42, 12, "Bomba", ha="center", fontsize=8, color=NV, fontweight="bold")
    _arrow(ax, 24, 22, 36, 22, BL, 4, style="-"); _arrow(ax, 47, 22, 62, 22, BL, 4, style="-")
    _arrow(ax, 62, 22, 62, 68, BL, 4, style="-"); _arrow(ax, 62, 68, 69, 68, BL, 4)
    ax.annotate("", xy=(56, 68), xytext=(56, 22), arrowprops=dict(arrowstyle="<->", color=RD, lw=2))
    ax.text(50, 45, "H", fontsize=12, color=RD, fontweight="bold")
    P = rho * 9.81 * (Q / 3600) * H / (eta / 100)
    ax.text(50, 90, f"P = ρ·g·Q·H / η = {P / 1000:.2f} kW", ha="center", fontsize=11, color=NV, fontweight="bold")
    return fig


def fig_calentador(m_dot, T_e=25, T_s=80, cp=4.18):
    Q = m_dot * cp * (T_s - T_e)
    fig, ax = _canvas(7, 2.6)
    _box(ax, 3, 30, 20, 40, f"Agua fría\n{T_e} °C\n{m_dot:g} kg/s", fc=BL, fs=9)
    _box(ax, 38, 25, 24, 50, "CALENTADOR\nQ̇ = ṁ·Cp·ΔT", fc=OR, fs=9)
    _box(ax, 77, 30, 20, 40, f"Agua caliente\n{T_s} °C\n{m_dot:g} kg/s", fc=RD, fs=9)
    _arrow(ax, 24, 50, 37, 50, GY); _arrow(ax, 63, 50, 76, 50, GY)
    ax.text(50, 90, f"Q̇ = {Q:,.0f} kW".replace(",", " "), ha="center", fontsize=12, color=NV, fontweight="bold")
    ax.text(50, 10, f"Cp = {cp} kJ/(kg·K)   ΔT = {T_s - T_e} K", ha="center", fontsize=8, color=GY)
    return fig


def fig_unidades_temperatura(c):
    f = c * 1.8 + 32; k = c + 273; r = f + 460
    fig, ax = plt.subplots(figsize=(5.4, 2.4))
    names = ["°C", "°F", "K", "°R"]; vals = [c, f, k, r]
    bars = ax.barh(names[::-1], vals[::-1], color=[PU, BL, RD, OR])
    for b, v in zip(bars, vals[::-1]):
        ax.text(max(v, 0) + 5, b.get_y() + b.get_height() / 2, f"{v:g}", va="center", fontweight="bold", color=NV)
    ax.set_xlim(min(0, min(vals) - 20), max(vals) * 1.15 + 10); ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    return fig


def fig_densidad(rho_liq, rho_obj=1.015):
    fig, ax = _canvas(4.2, 3.2, (0, 10), (0, 10))
    ax.add_patch(Rectangle((2, 1), 6, 7, fc="none", ec=NV, lw=2.5))
    ax.add_patch(Rectangle((2, 1), 6, 5.5, fc="#BFE0FF", ec="none", alpha=0.8))
    flota = rho_liq > rho_obj
    y = 5.2 if flota else 1.5
    ax.add_patch(Ellipse((5, y), 1.6, 1.1, fc="#C8A06B", ec="#7A5A2A", lw=2))
    ax.text(5, 9.2, f"ρ líquido = {rho_liq:.3f} g/ml  |  ρ huevo ≈ {rho_obj:.3f}", ha="center", fontsize=8, color=NV, fontweight="bold")
    ax.text(5, 0.1, "FLOTA ✔" if flota else "SE HUNDE ✔", ha="center", fontsize=10, color=GR if flota else RD, fontweight="bold")
    return fig


def fig_masa_energia_importancia():
    fig, ax = _canvas(7.6, 2.8)
    _box(ax, 1, 35, 14, 30, "ENTRADA", fc=OR, fs=9)
    _box(ax, 19, 55, 22, 25, "Materias primas\ne insumos", fc="#B5651D", fs=8)
    _box(ax, 19, 20, 22, 25, "Energéticos,\nmano de obra,\ninfraestructura", fc="#B5651D", fs=8)
    _box(ax, 45, 32, 22, 36, "PROCESO\nPRODUCTIVO", fc=NV, fs=10)
    _box(ax, 71, 55, 18, 25, "Productos", fc=GR, fs=9)
    _box(ax, 71, 20, 18, 25, "Residuos", fc=RD, fs=9)
    _box(ax, 91, 35, 8.5, 30, "SALIDA", fc=OR, fs=7)
    _arrow(ax, 16, 50, 18, 50, GY, 2, ms=10)
    for y in (67, 32): _arrow(ax, 42, y, 44, 50, GY, 2, ms=10)
    for y in (67, 32): _arrow(ax, 68, 50, 70, y, GY, 2, ms=10)
    return fig
