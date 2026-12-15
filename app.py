import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import re

st.set_page_config(
    page_title='QuimLab I - UPTOS Clodosbaldo Russián | Lic. Jesús Martín Ruiz González',
    page_icon='⚛️',
    layout='wide'
)

st.title('⚛️ QuimLab I: Laboratorio Virtual de Química General')
st.markdown(
    '🏛️ **Universidad Politécnica Territorial del Oeste de Sucre "Clodosbaldo Russián" (UPTOS)**  \n'
    '**Unidad Curricular:** Química I | **Estrategia:** *"Hacer en casa, defender en clases"*  \n'
    '👨‍🏫 **Autor y Facilitador:** Licenciado Jesús Martín Ruiz González'
)

st.sidebar.header('🧭 Navegación de QuimLab I')
st.sidebar.info(
    '**© Derechos de Autor**\n\n'
    'Desarrollado por:\n'
    '**Licenciado Jesús Martín Ruiz González**\n\n'
    '🏛️ **UPTOS "Clodosbaldo Russián"**\n'
    '*Software Educativo de Química General*'
)

# --- ELEMENTOS QUÍMICOS PRINCIPALES (IUPAC + PAULING) ---
elementos_data = [
    (1, 'H', 'Hidrógeno', 1.008, 1, 1, 'No metal', 2.20, '1s1'),
    (2, 'He', 'Helio', 4.003, 18, 1, 'Gas noble', None, '1s2'),
    (3, 'Li', 'Litio', 6.940, 1, 2, 'Metal alcalino', 0.98, '[He] 2s1'),
    (4, 'Be', 'Berilio', 9.012, 2, 2, 'Metal alcalinotérreo', 1.57, '[He] 2s2'),
    (5, 'B', 'Boro', 10.810, 13, 2, 'Metaloide', 2.04, '[He] 2s2 2p1'),
    (6, 'C', 'Carbono', 12.011, 14, 2, 'No metal', 2.55, '[He] 2s2 2p2'),
    (7, 'N', 'Nitrógeno', 14.007, 15, 2, 'No metal', 3.04, '[He] 2s2 2p3'),
    (8, 'O', 'Oxígeno', 15.999, 16, 2, 'No metal', 3.44, '[He] 2s2 2p4'),
    (9, 'F', 'Flúor', 18.998, 17, 2, 'Halógeno', 3.98, '[He] 2s2 2p5'),
    (10, 'Ne', 'Neón', 20.180, 18, 2, 'Gas noble', None, '[He] 2s2 2p6'),
    (11, 'Na', 'Sodio', 22.990, 1, 3, 'Metal alcalino', 0.93, '[Ne] 3s1'),
    (12, 'Mg', 'Magnesio', 24.305, 2, 3, 'Metal alcalinotérreo', 1.31, '[Ne] 3s2'),
    (13, 'Al', 'Aluminio', 26.982, 13, 3, 'Otros metales', 1.61, '[Ne] 3s2 3p1'),
    (14, 'Si', 'Silicio', 28.085, 14, 3, 'Metaloide', 1.90, '[Ne] 3s2 3p2'),
    (15, 'P', 'Fósforo', 30.974, 15, 3, 'No metal', 2.19, '[Ne] 3s2 3p3'),
    (16, 'S', 'Azufre', 32.060, 16, 3, 'No metal', 2.58, '[Ne] 3s2 3p4'),
    (17, 'Cl', 'Cloro', 35.450, 17, 3, 'Halógeno', 3.16, '[Ne] 3s2 3p5'),
    (18, 'Ar', 'Argón', 39.948, 18, 3, 'Gas noble', None, '[Ne] 3s2 3p6'),
    (19, 'K', 'Potasio', 39.098, 1, 4, 'Metal alcalino', 0.82, '[Ar] 4s1'),
    (20, 'Ca', 'Calcio', 40.078, 2, 4, 'Metal alcalinotérreo', 1.00, '[Ar] 4s2'),
    (24, 'Cr', 'Cromo', 51.996, 6, 4, 'Metal de transición', 1.66, '[Ar] 3d5 4s1'),
    (25, 'Mn', 'Manganeso', 54.938, 7, 4, 'Metal de transición', 1.55, '[Ar] 3d5 4s2'),
    (26, 'Fe', 'Hierro', 55.845, 8, 4, 'Metal de transición', 1.83, '[Ar] 3d6 4s2'),
    (27, 'Co', 'Cobalto', 58.933, 9, 4, 'Metal de transición', 1.88, '[Ar] 3d7 4s2'),
    (28, 'Ni', 'Níquel', 58.693, 10, 4, 'Metal de transición', 1.91, '[Ar] 3d8 4s2'),
    (29, 'Cu', 'Cobre', 63.546, 11, 4, 'Metal de transición', 1.90, '[Ar] 3d10 4s1'),
    (30, 'Zn', 'Zinc', 65.380, 12, 4, 'Metal de transición', 1.65, '[Ar] 3d10 4s2'),
    (33, 'As', 'Arsénico', 74.922, 15, 4, 'Metaloide', 2.18, '[Ar] 3d10 4s2 4p3'),
    (35, 'Br', 'Bromo', 79.904, 17, 4, 'Halógeno', 2.96, '[Ar] 3d10 4s2 4p5'),
    (36, 'Kr', 'Kriptón', 83.798, 18, 4, 'Gas noble', 3.00, '[Ar] 3d10 4s2 4p6'),
    (38, 'Sr', 'Estroncio', 87.620, 2, 5, 'Metal alcalinotérreo', 0.95, '[Kr] 5s2'),
    (47, 'Ag', 'Plata', 107.870, 11, 5, 'Metal de transición', 1.93, '[Kr] 4d10 5s1'),
    (50, 'Sn', 'Estaño', 118.710, 14, 5, 'Otros metales', 1.96, '[Kr] 4d10 5s2 5p2'),
    (53, 'I', 'Yodo', 126.900, 17, 5, 'Halógeno', 2.66, '[Kr] 4d10 5s2 5p5'),
    (54, 'Xe', 'Xenón', 131.290, 18, 5, 'Gas noble', 2.60, '[Kr] 4d10 5s2 5p6'),
    (56, 'Ba', 'Bario', 137.330, 2, 6, 'Metal alcalinotérreo', 0.89, '[Xe] 6s2'),
    (78, 'Pt', 'Platino', 195.080, 10, 6, 'Metal de transición', 2.28, '[Xe] 4f14 5d9 6s1'),
    (79, 'Au', 'Oro', 196.970, 11, 6, 'Metal de transición', 2.54, '[Xe] 4f14 5d10 6s1'),
    (80, 'Hg', 'Mercurio', 200.590, 12, 6, 'Metal de transición', 2.00, '[Xe] 4f14 5d10 6s2'),
    (82, 'Pb', 'Plomo', 207.200, 14, 6, 'Otros metales', 2.33, '[Xe] 4f14 5d10 6s2 6p2'),
    (92, 'U', 'Uranio', 238.030, 6, 7, 'Actínido', 1.38, '[Rn] 5f3 6d1 7s2')
]

df_elem = pd.DataFrame(
    elementos_data,
    columns=['Z', 'Simbolo', 'Nombre', 'Masa_Atomica', 'Grupo', 'Periodo', 'Categoria', 'Electronegatividad', 'Configuracion']
)
df_elem['Etiqueta'] = df_elem['Z'].astype(str) + ' - ' + df_elem['Simbolo'] + ' (' + df_elem['Nombre'] + ')'
masas_dict = dict(zip(df_elem['Simbolo'], df_elem['Masa_Atomica']))
nombres_dict = dict(zip(df_elem['Simbolo'], df_elem['Nombre']))

def analizar_formula(formula_str):
    f = formula_str.strip().replace(' ', '')
    if not f:
        return None, 'Ingresa una fórmula química.'
    def expandir(m):
        tokens = re.findall(r'([A-Z][a-z]*)(\d*)', m.group(1))
        mult = int(m.group(2)) if m.group(2) else 1
        return ''.join(f'{el}{(int(c) if c else 1) * mult}' for el, c in tokens)
    while '(' in f:
        nueva = re.sub(r'\(([^()]+)\)(\d*)', expandir, f)
        if nueva == f:
            return None, 'Error de paréntesis.'
        f = nueva
    tokens = re.findall(r'([A-Z][a-z]*)(\d*)', f)
    if not tokens or ''.join(t[0] + t[1] for t in tokens) != f:
        return None, 'Fórmula inválida. Usa mayúsculas/minúsculas (ej. H2SO4, Ca(OH)2).'
    conteo = {}
    for el, c in tokens:
        if el not in masas_dict:
            return None, f"El elemento '{el}' no está en la base de datos."
        conteo[el] = conteo.get(el, 0) + (int(c) if c else 1)
    return conteo, None

tab_guia, tab_tp, tab_esteq, tab_sol = st.tabs([
    '📖 Guía y Teoría',
    '⚛️ U1: Tabla Periódica',
    '⚖️ U2: Estequiometría',
    '🧪 U3: Soluciones'
])

with tab_guia:
    st.subheader('Manual Teórico-Práctico de Química General — UPTOS')
    st.markdown('Bienvenido a **QuimLab I**, desarrollado para la **UPTOS "Clodosbaldo Russián"** por el **Licenciado Jesús Martín Ruiz González**.')
    with st.expander('📘 1. Tabla Periódica y Enlace Químico', expanded=False):
        st.markdown('''
        * **Número Atómico (Z):** Cantidad de protones en el núcleo.
        * **Electronegatividad (Pauling):** Capacidad de un átomo para atraer electrones en un enlace.
        * **Tipo de Enlace según ΔEN:** `< 0.4` Covalente Apolar | `0.4 a 1.69` Covalente Polar | `≥ 1.7` Iónico.
        ''')
    with st.expander('⚖️ 2. Estequiometría y Reactivo Limitante', expanded=False):
        st.markdown('''
        * **Masa Molar (g/mol):** Suma de masas atómicas de la fórmula.
        * **Reactivo Limitante (RL):** Se agota primero y determina cuánto producto máximo se forma.
        * **Rendimiento (%):** `(Producto Real / Producto Teórico) × 100`.
        ''')
    with st.expander('🧪 3. Soluciones y Diluciones', expanded=False):
        st.markdown('''
        * **Molaridad (M):** Moles de soluto / Litros de solución.
        * **Normalidad (N):** `M × θ` (equivalentes por mol).
        * **Dilución:** `C1 · V1 = C2 · V2`.
        ''')
    with st.expander('🛠️ 4. Práctica Autónoma ("Hacer en casa, defender en clases")', expanded=True):
        st.markdown('''
        1. **Unidad 1:** Evalúa el enlace entre `Na` y `Cl`, y entre `H` y `O`.
        2. **Unidad 2:** Calcula la masa molar de `Al2(SO4)3` y prueba `20 g` de `H2SO4` con `20 g` de `NaOH`.
        3. **Unidad 3:** Calcula cuántos mL de `HCl` comercial (37%, d=1.19 g/mL) necesitas para `250 mL` a `0.5 M`.
        ''')

with tab_tp:
    st.subheader('Tabla Periódica Interactiva y Enlace Químico')
    fig_tp = go.Figure()
    for cat in df_elem['Categoria'].unique():
        sub = df_elem[df_elem['Categoria'] == cat]
        fig_tp.add_trace(go.Scatter(
            x=sub['Grupo'], y=sub['Periodo'], mode='markers+text', name=cat,
            text=sub['Simbolo'], textposition='middle center',
            marker=dict(size=28, symbol='square', line=dict(width=1, color='#333')),
            customdata=np.stack((sub['Z'], sub['Nombre'], sub['Masa_Atomica'], sub['Electronegatividad'].fillna(0)), axis=-1),
            hovertemplate='<b>%{customdata[1]} (%{text})</b><br>Z: %{customdata[0]}<br>Masa: %{customdata[2]} g/mol<br>Electronegatividad: %{customdata[3]}<extra></extra>'
        ))
    fig_tp.update_yaxes(autorange='reversed', tickvals=list(range(1, 8)), title='Período')
    fig_tp.update_xaxes(tickvals=list(range(1, 19)), title='Grupo')
    fig_tp.update_layout(title='Elementos Químicos Principales<br><sub>UPTOS "Clodosbaldo Russián" | Lic. Jesús Martín Ruiz González</sub>', height=420)
    st.plotly_chart(fig_tp, use_container_width=True)

    el_sel = st.selectbox('Ficha Técnica del Elemento:', df_elem['Etiqueta'], index=10)
    f_el = df_elem[df_elem['Etiqueta'] == el_sel].iloc[0]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric('Número Atómico (Z)', f"{f_el['Z']}")
    c2.metric('Masa Atómica', f"{f_el['Masa_Atomica']} g/mol")
    c3.metric('Electronegatividad', f"{f_el['Electronegatividad']}" if pd.notna(f_el['Electronegatividad']) else 'N/D')
    c4.metric('Configuración', f"{f_el['Configuracion']}")

    st.divider()
    st.markdown('#### ⚡ Predictor de Enlace Químico (Pauling)')
    ce1, ce2 = st.columns(2)
    with ce1:
        a_lbl = st.selectbox('Elemento A:', df_elem['Etiqueta'], index=10, key='ea')
    with ce2:
        b_lbl = st.selectbox('Elemento B:', df_elem['Etiqueta'], index=16, key='eb')
    ea = df_elem[df_elem['Etiqueta'] == a_lbl].iloc[0]
    eb = df_elem[df_elem['Etiqueta'] == b_lbl].iloc[0]

    if pd.isna(ea['Electronegatividad']) or pd.isna(eb['Electronegatividad']):
        st.warning('Uno de los elementos es un gas noble sin electronegatividad definida.')
    else:
        den = abs(float(ea['Electronegatividad']) - float(eb['Electronegatividad']))
        m1, m2, m3 = st.columns(3)
        m1.metric(f"Electronegatividad {ea['Simbolo']}", f"{ea['Electronegatividad']}")
