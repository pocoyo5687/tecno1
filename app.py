"""⚗️ Balance de Masa y Energía — juego didáctico con Streamlit.

Ejecutar:  streamlit run app.py
"""
import math
import random

import matplotlib.pyplot as plt
import streamlit as st

import content
import visuals as V

st.set_page_config(page_title="Balance de Masa y Energía · Juego", page_icon="⚗️", layout="wide")

# ============================================================ estado y puntuación
NIVELES = [(0, "Aprendiz 🌱"), (100, "Técnico 🔧"), (250, "Ingeniero ⚙️"), (450, "Maestro del balance 🏆")]


def init_state():
    st.session_state.setdefault("xp", 0)
    st.session_state.setdefault("done", set())      # ids que ya dieron puntos
    st.session_state.setdefault("results", {})      # id -> {"ok": bool, "tries": int}
    st.session_state.setdefault("seeds", {})        # semillas de retos numéricos
    st.session_state.setdefault("exam_seed", 0)
    st.session_state.setdefault("exam_best", None)


def award(uid, pts):
    if uid not in st.session_state.done:
        st.session_state.done.add(uid)
        st.session_state.xp += pts
        st.toast(f"+{pts} XP 🎉")
        return True
    return False


def nivel(xp):
    actual, siguiente = NIVELES[0], None
    for i, (lim, nom) in enumerate(NIVELES):
        if xp >= lim:
            actual = (lim, nom)
            siguiente = NIVELES[i + 1] if i + 1 < len(NIVELES) else None
    return actual, siguiente


def show(fig):
    st.pyplot(fig)
    plt.close(fig)


# ============================================================ motor de preguntas
def is_correct(q, ans):
    if q["type"] == "single":
        return ans == q["answer"]
    return set(ans or []) == set(q["answer"])


def render_question(q, key):
    if q["type"] == "single":
        return st.radio(q["q"], q["options"], index=None, key=key)
    return st.multiselect(q["q"], q["options"], key=key, placeholder="Elige una o varias opciones")


def quiz(module):
    bank = content.Q[module]
    for i, q in enumerate(bank, 1):
        with st.container(border=True):
            ans = render_question(q, f"ans_{q['id']}")
            if st.button("Comprobar", key=f"btn_{q['id']}"):
                if ans in (None, []):
                    st.warning("Elige una respuesta primero.")
                else:
                    r = st.session_state.results.setdefault(q["id"], {"ok": False, "tries": 0})
                    ok = is_correct(q, ans)
                    first = r["tries"] == 0
                    r["tries"] += 1
                    if ok and not r["ok"]:
                        r["ok"] = True
                        award(q["id"], 10 if first else 5)
            r = st.session_state.results.get(q["id"])
            if r and r["ok"]:
                st.success(f"✅ ¡Correcto! {q['why']}")
            elif r and r["tries"] > 0:
                st.error("❌ Todavía no. Revisa la teoría e inténtalo otra vez (puedes repetir).")
    hechas = sum(1 for q in bank if st.session_state.results.get(q["id"], {}).get("ok"))
    st.progress(hechas / len(bank), text=f"Progreso del módulo: {hechas}/{len(bank)} correctas")
    if hechas == len(bank):
        if award(f"badge_{module}", 25):
            st.balloons()
        st.success("🏅 ¡Insignia conseguida: " + content.NOMBRES_MODULOS[module] + "! (+25 XP)")


def reto_numerico(key, build, puntos=15, tol=0.01):
    """build(rng) -> (enunciado, respuesta, unidad, solucion_texto)."""
    seed = st.session_state.seeds.setdefault(key, 0)
    enun, resp, unidad, sol = build(random.Random(f"{key}-{seed}"))
    with st.container(border=True):
        st.markdown(enun)
        val = st.number_input(f"Tu respuesta ({unidad})", value=0.0, format="%.3f", key=f"num_{key}_{seed}")
        c1, c2, _ = st.columns([1, 1, 3])
        if c1.button("Comprobar", key=f"chk_{key}_{seed}"):
            if abs(val - resp) <= max(abs(resp) * tol, 0.01):
                st.success("✅ ¡Correcto!")
                award(f"{key}_{seed}", puntos)
                st.markdown(sol)
            else:
                st.error("❌ No coincide. Revisa las unidades y la ecuación e inténtalo de nuevo.")
        if c2.button("🔄 Nuevo reto", key=f"new_{key}_{seed}"):
            st.session_state.seeds[key] = seed + 1
            st.rerun()


# ============================================================ páginas
def page_inicio():
    st.title("⚗️ Balance de Masa y Energía")
    st.caption("Juego didáctico · Conceptos fundamentales, balances sin reacción química y más")
    (lim, nom), sig = nivel(st.session_state.xp)
    c1, c2, c3 = st.columns(3)
    c1.metric("Puntos de experiencia", f"{st.session_state.xp} XP")
    c2.metric("Nivel", nom)
    c3.metric("Siguiente nivel", f"{sig[1]} ({sig[0]} XP)" if sig else "¡Nivel máximo!")
    if sig:
        st.progress(min((st.session_state.xp - lim) / (sig[0] - lim), 1.0))

    st.subheader("🗺️ Ruta de aprendizaje")
    st.write("Visita los módulos del menú lateral. Cada uno mezcla **teoría visual**, **simuladores interactivos** y **retos**. "
             "Completa todas las preguntas de un módulo para ganar su insignia.")
    cols = st.columns(2)
    for i, m in enumerate(content.ORDEN_MODULOS):
        bank = content.Q[m]
        ok = sum(1 for q in bank if st.session_state.results.get(q["id"], {}).get("ok"))
        with cols[i % 2]:
            st.write(f"**{content.NOMBRES_MODULOS[m]}** {'🏅' if ok == len(bank) else ''}")
            st.progress(ok / len(bank), text=f"{ok}/{len(bank)}")
    st.info("🧠 Idea central: **Entrada + Generación − Salida − Consumo = Acumulación**. "
            "En procesos sin reacción química, generación y consumo valen 0.")
    st.pyplot(V.fig_ecuacion_balance())
    if st.button("↩️ Reiniciar progreso"):
        for k in list(st.session_state.keys()):
            if k != "nav":
                del st.session_state[k]
        st.rerun()


def page_energia():
    st.header("⚡ Tipos y formas de energía")
    t1, t2, t3, t4 = st.tabs(["📚 Tipos", "🎚️ Simulador Ep / Ec", "🍎 Caída libre", "🎯 Retos"])

    with t1:
        st.write("**Masa**: cantidad de materia de un cuerpo. **Energía**: capacidad de un sistema para producir trabajo.")
        sel = st.selectbox("Explora un tipo de energía", list(content.TIPOS_ENERGIA))
        st.info(f"**{sel}**: {content.TIPOS_ENERGIA[sel]}")
        st.divider()
        st.subheader("🃏 Juego de emparejar")
        seed = st.session_state.seeds.setdefault("match", 0)
        rng = random.Random(f"match{seed}")
        elegidos = rng.sample(list(content.TIPOS_ENERGIA), 4)
        defs = elegidos[:]
        rng.shuffle(defs)
        todos = ["—"] + sorted(content.TIPOS_ENERGIA)
        resp = {}
        for d in defs:
            resp[d] = st.selectbox(f"«{content.TIPOS_ENERGIA[d]}»", todos, key=f"match_{seed}_{d}")
        c1, c2 = st.columns([1, 1])
        if c1.button("Comprobar emparejamiento"):
            aciertos = sum(resp[d] == d for d in defs)
            if aciertos == 4:
                st.success("🎉 ¡4/4!")
                award("match", 15)
            else:
                st.warning(f"{aciertos}/4 correctas. Revisa las demás.")
        if c2.button("🔄 Nuevas tarjetas"):
            st.session_state.seeds["match"] = seed + 1
            st.rerun()

    with t2:
        st.write("Mueve los controles y observa cómo cambian la energía **potencial** (Ep = m·g·h) y la **cinética** (Ec = ½·m·v²).")
        c1, c2 = st.columns([1, 1.3])
        with c1:
            m = st.slider("Masa m (kg)", 1, 5000, 1000, step=10)
            h = st.slider("Altura h (m)", 0, 100, 10)
            v = st.slider("Velocidad v (m/s)", 0, 50, 10)
            ep, ec = m * 9.81 * h, 0.5 * m * v ** 2
            st.metric("Ep", f"{ep:,.0f} J".replace(",", " "))
            st.metric("Ec", f"{ec:,.0f} J".replace(",", " "))
            st.caption("¿Qué pasa si duplicas v? Ec se cuadruplica. ¿Y si duplicas m? Ec se duplica.")
        with c2:
            show(V.fig_energia_barras(m, h, v))
        st.subheader("Comparativa de ejemplos")
        show(V.fig_ec_ejemplos())

    with t3:
        st.write("Una bola cae desde una altura: la **energía potencial se transforma en cinética** y la energía total se conserva.")
        m = st.slider("Masa (kg)", 1, 100, 10, key="cl_m")
        h0 = st.slider("Altura inicial (m)", 1, 100, 50, key="cl_h")
        h_act = st.slider("Altura actual (m)", 0.0, float(h0), float(h0) / 2, key="cl_ha")
        d = h0 - h_act
        ep, ec = m * 9.81 * h_act, m * 9.81 * d
        a, b, c = st.columns(3)
        a.metric("Ep ahora", f"{ep:,.0f} J".replace(",", " "))
        b.metric("Ec ahora", f"{ec:,.0f} J".replace(",", " "))
        c.metric("Velocidad", f"{math.sqrt(2 * 9.81 * d):.1f} m/s")
        show(V.fig_caida_libre(m, h0))
        st.subheader("Primer principio de la termodinámica en un coche")
        show(V.fig_transformacion_coche())

    with t4:
        quiz("energia")
        st.subheader("🔢 Reto de cálculo")

        def build(rng):
            m = rng.choice([500, 800, 1000, 1200, 1500]); v = rng.choice([5, 10, 15, 20, 25])
            return (f"Un automóvil de **{m} kg** circula a **{v} m/s**. ¿Cuál es su energía cinética?",
                    0.5 * m * v ** 2, "J", f"Ec = ½·m·v² = ½·{m}·{v}² = **{0.5 * m * v ** 2:,.0f} J**")
        reto_numerico("ec", build)

        def build2(rng):
            m = rng.choice([2, 5, 10, 20]); h = rng.choice([10, 20, 50, 100])
            return (f"Una masa de **{m} kg** está a **{h} m** de altura (g = 9,81 m/s²). ¿Cuál es su energía potencial?",
                    m * 9.81 * h, "J", f"Ep = m·g·h = {m}·9,81·{h} = **{m * 9.81 * h:,.1f} J**")
        reto_numerico("ep", build2)


def page_sistemas():
    st.header("🔲 Sistemas y frontera")
    st.write("Para hacer un balance hay que **establecer la frontera del sistema**. Todo lo que no pertenece al sistema es el **entorno**.")
    c1, c2 = st.columns(2)
    with c1:
        show(V.fig_frontera())
    with c2:
        show(V.fig_sistemas())
    st.subheader("🛠️ Construye tu sistema")
    a, b = st.columns(2)
    masa = a.toggle("¿Atraviesa MASA la frontera?")
    energia = b.toggle("¿Atraviesa ENERGÍA la frontera?")
    if masa:
        st.success("Es un sistema **ABIERTO** (intercambia masa y energía). Ej.: reactor continuo, turbina.")
    elif energia:
        st.success("Es un sistema **CERRADO** (solo energía). Ej.: gas en un cilindro con pistón, vaso tapado.")
    else:
        st.success("Es un sistema **AISLADO** (nada). Ej.: un termo perfectamente aislado.")
    st.divider()
    quiz("sistemas")


def page_propiedades():
    st.header("🌡️ Propiedades y variables de proceso")
    show(V.fig_intensivas_extensivas())
    t1, t2, t3, t4 = st.tabs(["🎯 Retos", "🌡️ Temperatura", "📏 Presión", "🥚 Densidad y caudal"])
    with t1:
        quiz("propiedades")
    with t2:
        c = st.number_input("Temperatura en °C", value=25.0, step=1.0)
        f = c * 1.8 + 32
        st.write(f"°F = °C·1,8 + 32 = **{f:.1f}** · K = °C + 273 = **{c + 273:.1f}** · °R = °F + 460 = **{f + 460:.1f}**")
        show(V.fig_unidades_temperatura(c))
        st.caption("Nota: el valor exacto es K = °C + 273,15; en clase se usa 273.")
    with t3:
        valor = st.number_input("Valor de presión", value=1.0, min_value=0.0)
        u = st.selectbox("Unidad", ["bar", "Pa", "psi", "atm"])
        a_pa = {"bar": 1e5, "Pa": 1.0, "psi": 6894.757, "atm": 101325.0}[u]
        pa = valor * a_pa
        st.write(f"= **{pa:,.1f} Pa** · **{pa / 1e5:.4f} bar** · **{pa / 6894.757:.3f} psi** · **{pa / 101325:.4f} atm**")
        st.caption("P = F / A (fuerza perpendicular por unidad de superficie).")
        F = st.slider("Fuerza F (N)", 100, 10000, 1000, step=100)
        A = st.slider("Área A (m²)", 0.01, 1.0, 0.1, step=0.01)
        st.metric("P = F/A", f"{F / A:,.0f} Pa".replace(",", " "))
    with t4:
        c1, c2 = st.columns(2)
        with c1:
            rho = st.slider("Densidad del líquido (g/ml)", 0.900, 1.100, 1.000, step=0.005)
            st.caption("Agua = 1,000 g/ml · agua con sal = 1,025 g/ml. El huevo (≈1,015) flota si el líquido es más denso.")
            show(V.fig_densidad(rho))
        with c2:
            st.subheader("Caudal másico")
            rho2 = st.number_input("Densidad ρ (kg/m³)", value=1000.0)
            Q = st.number_input("Caudal volumétrico Q (m³/h)", value=50.0)
            mdot = rho2 * Q / 3600
            st.metric("ṁ = ρ·Q", f"{mdot:.3f} kg/s")
            st.caption("Caudal másico: kg/s · caudal volumétrico: m³/s.")


def page_procesos():
    st.header("🏭 Tipos de proceso")
    show(V.fig_proceso())
    st.write("**Proceso**: secuencia de etapas que transforma materias primas en productos con valor agregado.")
    show(V.fig_clasificacion_procesos())
    show(V.fig_estacionario_transitorio())
    st.divider()
    st.subheader("🎯 Retos")
    quiz("procesos")


def page_flujo():
    st.header("🧭 Diagramas de flujo")
    t1, t2, t3, t4 = st.tabs(["🥛 Ordena el yogur", "⚗️ Benceno", "🏗️ PFD", "🎯 Retos"])
    with t1:
        st.write("Ordena las etapas de la producción de yogur. Arrastrar no es necesario: elige qué etapa va en cada posición.")
        parte = st.radio("Parte", ["Parte 1 (pasos 1–5)", "Parte 2 (pasos 6–13)"], horizontal=True)
        idx = list(range(0, 5)) if parte.startswith("Parte 1") else list(range(5, 13))
        nombres = [content.YOGUR_PASOS[i][0] for i in idx]
        sh = nombres[:]
        random.Random(len(idx)).shuffle(sh)
        st.caption("Etapas desordenadas: " + " · ".join(sh))
        elegido = []
        for k in range(len(idx)):
            elegido.append(st.selectbox(f"Posición {idx[k] + 1}", ["—"] + sh, key=f"ord_{parte}_{k}"))
        if st.button("Comprobar orden"):
            marcas = ["✅" if e == nombres[k] else "❌" for k, e in enumerate(elegido)]
            st.write(" ".join(f"{idx[k] + 1}{m}" for k, m in enumerate(marcas)))
            if all(m == "✅" for m in marcas):
                st.success("🎉 ¡Orden perfecto!")
                award("orden_" + parte[:7], 20)
                for i in idx:
                    st.write(f"**{i + 1}. {content.YOGUR_PASOS[i][0]}** — {content.YOGUR_PASOS[i][1]}")
            else:
                st.warning("Hay posiciones incorrectas. Piensa: filtrar antes de pasteurizar, fermentar antes de envasar…")
        with st.expander("Ver el diagrama completo"):
            show(V.fig_flujo_yogur())
    with t2:
        show(V.fig_benceno())
        st.caption("Nota: en la diapositiva original las cifras de salida no cierran con las de entrada; aquí usamos retos con datos coherentes.")

        def build(rng):
            t = rng.choice([800, 1000, 1200]); h = rng.choice([400, 600, 820]); g = rng.choice([500, 700, 1000])
            return (f"Entran **{t} kg/h** de tolueno y **{h} kg/h** de hidrógeno. Salen **{g} kg/h** de mezcla de gases. "
                    "En estado estacionario y sin acumulación, ¿cuántos kg/h de benceno salen?",
                    t + h - g, "kg/h", f"Entrada = Salida → {t} + {h} = {g} + B → **B = {t + h - g} kg/h**")
        reto_numerico("benceno_global", build)

        def build2(rng):
            fresco = rng.choice([600, 800, 1000, 1500]); X = rng.choice([60, 75, 80])
            F = fresco / (X / 100)
            return (f"El reactor convierte el **{X} %** del tolueno que recibe y todo el no convertido se recircula. "
                    f"Entran **{fresco} kg/h** de tolueno fresco. ¿Cuántos kg/h se recirculan?",
                    F - fresco, "kg/h",
                    f"F = fresco / X = {fresco}/{X / 100:.2f} = {F:.1f} kg/h → reciclo = F − fresco = **{F - fresco:.1f} kg/h**")
        reto_numerico("benceno_reciclo", build2, puntos=20)
    with t3:
        show(V.fig_pfd_evaporador())
    with t4:
        quiz("flujo")


def page_balance_masa():
    st.header("⚖️ Balance de masa")
    show(V.fig_ecuacion_balance())
    t1, t2, t3, t4 = st.tabs(["🎚️ Simulador", "🎯 Retos", "🧪 Conservación de la masa", "❓ Preguntas"])
    with t1:
        sin_rx = st.checkbox("Proceso SIN reacción química (generación = consumo = 0)", value=True)
        preset = st.selectbox("Ejemplos", ["Personalizado", "Población de una ciudad (personas/año)", "Planta de zumo (kg/h)"])
        base = {"Personalizado": (100, 0, 80, 0), "Población de una ciudad (personas/año)": (80000, 30000, 95000, 18000),
                "Planta de zumo (kg/h)": (1000, 0, 500, 0)}[preset]
        mx = max(1000, int(max(base) * 1.5))
        c1, c2 = st.columns([1, 1.4])
        with c1:
            ent = st.slider("Entrada", 0, mx, base[0], key=f"e{preset}")
            gen = 0 if sin_rx and preset != "Población de una ciudad (personas/año)" else st.slider("Generación", 0, mx, base[1], key=f"g{preset}")
            sal = st.slider("Salida", 0, mx, base[2], key=f"s{preset}")
            con = 0 if sin_rx and preset != "Población de una ciudad (personas/año)" else st.slider("Consumo", 0, mx, base[3], key=f"c{preset}")
            acu = ent + gen - sal - con
            st.metric("Acumulación", f"{acu:,}".replace(",", " "))
            if acu == 0:
                st.success("Estado **estacionario**: Entrada = Salida.")
            elif acu > 0:
                st.info("El sistema **acumula** material (régimen transitorio).")
            else:
                st.warning("El sistema **pierde** material: sale más de lo que entra.")
        with c2:
            show(V.fig_cascada(ent, gen, sal, con, "personas/año" if "Población" in preset else "kg/h"))
    with t2:
        tipo = st.radio("Elige un reto", ["Población", "Planta de zumo", "Llenado de un tanque"], horizontal=True)
        if tipo == "Población":
            def build(rng):
                a, b, c, d = rng.randint(50, 100) * 1000, rng.randint(50, 100) * 1000, rng.randint(10, 40) * 1000, rng.randint(10, 30) * 1000
                A = a + c - b - d
                return (f"Cada año llegan **{a:,} personas** a una ciudad, se van **{b:,}**, nacen **{c:,}** y mueren **{d:,}**. "
                        "¿Cuál es la acumulación (personas/año)? Usa signo negativo si disminuye.".replace(",", " "),
                        A, "personas/año", f"A = {a} + {c} − {b} − {d} = **{A:,}**".replace(",", " "))
            reto_numerico("poblacion", build)
        elif tipo == "Planta de zumo":
            def build(rng):
                F = rng.choice([800, 1000, 1200, 1500]); j = rng.choice([40, 50, 60])
                jug = F * j / 100
                return (f"Una planta recibe **{F} kg/h** de naranjas y obtiene **{j} %** en jugo; el resto son cáscaras y pulpa. "
                        "Sin reacción química y en estado estacionario, ¿cuántos kg/h de cáscaras y pulpa salen?",
                        F - jug, "kg/h", f"Entrada = Salida → {F} = {jug:g} + C → **C = {F - jug:g} kg/h**")
            reto_numerico("zumo", build)
        else:
            def build(rng):
                qi, qo, t = rng.choice([40, 50, 60]), rng.choice([10, 20, 30]), rng.choice([5, 10, 20])
                return (f"A un tanque entran **{qi} kg/min** y salen **{qo} kg/min**. ¿Cuántos kg se acumulan tras **{t} min**?",
                        (qi - qo) * t, "kg", f"Acumulación = ({qi} − {qo})·{t} = **{(qi - qo) * t} kg**")
            reto_numerico("tanque", build)
    with t3:
        st.write("**Lomonósov (1748) y Lavoisier (1770-1780)**: la masa de reactivos = la masa de productos. "
                 "Excepción: reacciones nucleares, donde masa y energía se convierten (E = m·c²).")
        show(V.fig_conservacion_masa())
        st.subheader("🧮 Balancea la ecuación:  CH₄ + a·O₂ → CO₂ + b·H₂O")
        c1, c2 = st.columns(2)
        a = c1.number_input("a (coeficiente de O₂)", 1, 6, 1)
        b = c2.number_input("b (coeficiente de H₂O)", 1, 6, 1)
        o_l, o_r, h_l, h_r = 2 * a, 2 + b, 4, 2 * b
        st.write(f"**C**: 1 → 1 ✅ · **H**: {h_l} → {h_r} {'✅' if h_l == h_r else '❌'} · **O**: {o_l} → {o_r} {'✅' if o_l == o_r else '❌'}")
        if h_l == h_r and o_l == o_r:
            st.success("¡Balanceada! Los mismos átomos antes y después.")
            award("balancear", 15)
    with t4:
        quiz("balance_masa")


def page_balance_energia():
    st.header("🔥 Balance de energía")
    st.write("Convención: lo que **entra** al sistema es **positivo (+)** y lo que **sale** es **negativo (−)**. Potencia = energía / tiempo.")
    t1, t2, t3, t4 = st.tabs(["🍲 La olla", "💧 La bomba", "🚿 El calentador", "🎯 Retos"])
    with t1:
        c1, c2 = st.columns([1, 1.3])
        with c1:
            e1 = st.slider("E1: energía aportada por la llama (kW)", 0.0, 10.0, 5.0, step=0.5)
            e2 = st.slider("E2: energía perdida al entorno (kW)", 0.0, 10.0, 1.5, step=0.5)
            e3 = e1 - e2
            st.metric("E3 = E1 − E2 (absorbida por el agua)", f"{e3:.1f} kW")
            if e3 > 0:
                st.info("El agua **se calienta** (régimen transitorio).")
            elif e3 == 0:
                st.success("Equilibrio: la temperatura se mantiene.")
            else:
                st.warning("El agua se **enfría**: pierde más de lo que recibe.")
        with c2:
            show(V.fig_energia_olla(e1, e2))
    with t2:
        c1, c2 = st.columns([1, 1.6])
        with c1:
            Q = st.slider("Caudal Q (m³/h)", 5, 150, 50)
            H = st.slider("Altura de bombeo H (m)", 1, 60, 20)
            rho = st.slider("Densidad ρ (kg/m³)", 700, 1500, 1000, step=10)
            eta = st.slider("Eficiencia η (%)", 30, 95, 75)
        with c2:
            show(V.fig_bomba(Q, H, rho, eta))
        P = rho * 9.81 * (Q / 3600) * H / (eta / 100)
        st.metric("Potencia de la bomba", f"{P:,.0f} W  ({P / 1000:.2f} kW)".replace(",", " "))
        st.caption("Con los valores por defecto (50 m³/h, 20 m, 1000 kg/m³, 75 %): ≈ 3,63 kW.")
    with t3:
        c1, c2 = st.columns([1, 1.4])
        with c1:
            md = st.slider("Caudal másico ṁ (kg/s)", 0.1, 5.0, 2.0, step=0.05)
            te = st.slider("Temperatura de entrada (°C)", 5, 40, 25)
            ts = st.slider("Temperatura de salida (°C)", 41, 95, 80)
        with c2:
            show(V.fig_calentador(md, te, ts))
        st.caption("Q̇ = ṁ·Cp·ΔT con Cp del agua ≈ 4,18 kJ/(kg·K).")
    with t4:
        quiz("balance_energia")
        st.subheader("🔢 Retos de cálculo")

        def bomba(rng):
            Q = rng.choice([30, 50, 80, 100]); H = rng.choice([10, 20, 30]); eta = rng.choice([60, 70, 75, 80])
            P = 1000 * 9.81 * (Q / 3600) * H / (eta / 100) / 1000
            return (f"Bomba de agua (ρ = 1000 kg/m³, g = 9,81): **Q = {Q} m³/h**, **H = {H} m**, **η = {eta} %**. ¿Qué potencia (kW) requiere?",
                    P, "kW", f"P = ρ·g·Q·H/η = 1000·9,81·({Q}/3600)·{H}/{eta / 100:.2f} = **{P:.2f} kW**")
        reto_numerico("bomba", bomba, puntos=20)

        def calent(rng):
            Q = rng.choice([300, 400, 500, 600]); Te = rng.choice([20, 25]); Ts = rng.choice([70, 80, 90])
            m = Q / (4.18 * (Ts - Te))
            return (f"Un calentador aporta **{Q} kW** al agua (sin pérdidas), que pasa de **{Te} °C a {Ts} °C** (Cp = 4,18 kJ/kg·K). ¿Qué caudal másico (kg/s) puede calentar?",
                    m, "kg/s", f"ṁ = Q/(Cp·ΔT) = {Q}/(4,18·{Ts - Te}) = **{m:.3f} kg/s**")
        reto_numerico("calentador", calent, puntos=20)

        def olla(rng):
            e1 = rng.choice([4, 5, 6, 8]); e2 = rng.choice([1, 1.5, 2])
            return (f"La llama aporta **E1 = {e1} kW** y se pierden **E2 = {e2} kW** al entorno. ¿Cuánta potencia E3 absorbe el agua?",
                    e1 - e2, "kW", f"E3 = E1 − E2 = {e1} − {e2} = **{e1 - e2:g} kW**")
        reto_numerico("olla", olla)


def page_examen():
    st.header("🏆 Examen final")
    st.write("10 preguntas aleatorias de todos los módulos. Con **8 o más** aciertos ganas la insignia de **Ingeniero/a de procesos** (+50 XP).")
    seed = st.session_state.exam_seed
    todas = [q for m in content.ORDEN_MODULOS for q in content.Q[m]]
    preguntas = random.Random(f"examen{seed}").sample(todas, 10)
    resp = {}
    for i, q in enumerate(preguntas, 1):
        with st.container(border=True):
            st.markdown(f"**Pregunta {i}**")
            resp[q["id"]] = render_question(q, f"ex_{seed}_{q['id']}")
    c1, c2 = st.columns(2)
    if c1.button("📨 Entregar examen", type="primary"):
        pts = 0
        for q in preguntas:
            ok = is_correct(q, resp[q["id"]])
            pts += ok
            (st.success if ok else st.error)(f"{'✅' if ok else '❌'} {q['q']} — {q['why']}")
        st.subheader(f"Nota: {pts}/10")
        prev = st.session_state.exam_best
        st.session_state.exam_best = pts if prev is None else max(prev, pts)
        if pts >= 8:
            if award("examen_aprobado", 50):
                st.balloons()
            st.success("🎓 ¡Insignia conseguida: Ingeniero/a de procesos!")
        else:
            st.info("Repasa los módulos y vuelve a intentarlo con un examen nuevo.")
    if c2.button("🔄 Examen nuevo"):
        st.session_state.exam_seed += 1
        st.rerun()
    if st.session_state.exam_best is not None:
        st.caption(f"Mejor nota: {st.session_state.exam_best}/10")


def page_formulas():
    st.header("📘 Formulario rápido")
    st.table({
        "Concepto": ["Energía potencial", "Energía cinética", "Balance general", "Estado estacionario", "Sin reacción química",
                     "Presión", "Densidad", "Caudal másico", "Temperatura", "Calor sensible", "Potencia de bomba", "Conservación de la masa"],
        "Expresión": ["Ep = m·g·h", "Ec = ½·m·v²", "Entrada + Generación − Salida − Consumo = Acumulación", "Acumulación = 0 → Entrada = Salida",
                      "Generación = Consumo = 0", "P = F / A", "ρ = masa / volumen", "ṁ = masa / tiempo = ρ·Q (kg/s)",
                      "°F = °C·1,8 + 32 · K = °C + 273 · °R = °F + 460", "Q̇ = ṁ·Cp·ΔT", "P = ρ·g·Q·H / η", "Masa de reactivos = masa de productos"],
        "Unidades": ["J (m en kg, g = 9,81 m/s², h en m)", "J (m en kg, v en m/s)", "kg/h, mol/s, personas/año…", "—", "—", "Pa, bar, psi",
                     "kg/m³, g/cm³", "kg/s", "°C, °F, K, °R", "kW", "W (Q en m³/s)", "—"],
    })
    st.subheader("Tipos de sistema")
    show(V.fig_sistemas())


# ============================================================ navegación
init_state()
PAGINAS = {
    "🏠 Inicio": page_inicio,
    "⚡ Energía": page_energia,
    "🔲 Sistemas": page_sistemas,
    "🌡️ Propiedades": page_propiedades,
    "🏭 Procesos": page_procesos,
    "🧭 Diagramas de flujo": page_flujo,
    "⚖️ Balance de masa": page_balance_masa,
    "🔥 Balance de energía": page_balance_energia,
    "🏆 Examen final": page_examen,
    "📘 Formulario": page_formulas,
}
with st.sidebar:
    st.title("⚗️ Menú")
    nav = st.radio("Módulos", list(PAGINAS), key="nav", label_visibility="collapsed")
    st.divider()
    (_, nom), _s = nivel(st.session_state.xp)
    st.metric("XP", st.session_state.xp)
    st.write(f"Nivel: **{nom}**")
PAGINAS[nav]()
