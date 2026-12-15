import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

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

# --- BASE DE DATOS DE ELEMENTOS QUÍMICOS (IUPAC + PAULING + COORDENADAS TABLA PERIÓDICA) ---
# (Z, Simbolo, Nombre, Masa, Grupo, Periodo, Categoria, Electronegatividad, Configuracion)
elementos_data = [
    (1, 'H', 'Hidrógeno', 1.008, 1, 1, 'No metal', 2.20, '1s1'),
    (2, 'He', 'Helio', 4.0026, 18, 1, 'Gas noble', None, '1s2'),
    (3, 'Li', 'Litio', 6.94, 1, 2, 'Metal alcalino', 0.98, '[He] 2s1'),
    (4, 'Be', 'Berilio', 9.0122, 2, 2, 'Metal alcalinotérreo', 1.57, '[He] 2s2'),
    (5, 'B', 'Boro', 10.81, 13, 2, 'Metaloide', 2.04, '[He] 2s2 2p1'),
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
    (16, 'S', 'Azufre', 32.06, 16, 3, 'No metal', 2.58, '[Ne] 3s2 3p4'),
    (17, 'Cl', 'Cloro', 35.45, 17, 3, 'Halógeno', 3.16, '[Ne] 3s2 3p5'),
    (18, 'Ar', 'Argón', 39.948, 18, 3, 'Gas noble', None, '[Ne] 3s2 3p6'),
    (19, 'K', 'Potasio', 39.098, 1, 4, 'Metal alcalino', 0.82, '[Ar] 4s1'),
    (20, 'Ca', 'Calcio', 40.078, 2, 4, 'Metal alcalinotérreo', 1.00, '[Ar] 4s2'),
    (21, 'Sc', 'Escandio', 44.956, 3, 4, 'Metal de transición', 1.36, '[Ar] 3d1 4s2'),
    (22, 'Ti', 'Titanio', 47.867, 4, 4, 'Metal de transición', 1.54, '[Ar] 3d2 4s2'),
    (23, 'V', 'Vanadio', 50.942, 5, 4, 'Metal de transición', 1.63, '[Ar] 3d3 4s2'),
    (24, 'Cr', 'Cromo', 51.996, 6, 4, 'Metal de transición', 1.66, '[Ar] 3d5 4s1'),
    (25, 'Mn', 'Manganeso', 54.938, 7, 4, 'Metal de transición', 1.55, '[Ar] 3d5 4s2'),
    (26, 'Fe', 'Hierro', 55.845, 8, 4, 'Metal de transición', 1.83, '[Ar] 3d6 4s2'),
    (27, 'Co', 'Cobalto', 58.933, 9, 4, 'Metal de transición', 1.88, '[Ar] 3d7 4s2'),
    (28, 'Ni', 'Níquel', 58.693, 10, 4, 'Metal de transición', 1.91, '[Ar] 3d8 4s2'),
    (29, 'Cu', 'Cobre', 63.546, 11, 4, 'Metal de transición', 1.90, '[Ar] 3d10 4s1'),
    (30, 'Zn', 'Zinc', 65.38, 12, 4, 'Metal de transición', 1.65, '[Ar] 3d10 4s2'),
    (31, 'Ga', 'Galio', 69.723, 13, 4, 'Otros metales', 1.81, '[Ar] 3d10 4s2 4p1'),
    (32, 'Ge', 'Germanio', 72.630, 14, 4, 'Metaloide', 2.01, '[Ar] 3d10 4s2 4p2'),
    (33, 'As', 'Arsénico', 74.922, 15, 4, 'Metaloide', 2.18, '[Ar] 3d10 4s2 4p3'),
    (34, 'Se', 'Selenio', 78.971, 16, 4, 'No metal', 2.55, '[Ar] 3d10 4s2 4p4'),
    (35, 'Br', 'Bromo', 79.904, 17, 4, 'Halógeno', 2.96, '[Ar] 3d10 4s2 4p5'),
    (36, 'Kr', 'Kriptón', 83.798, 18, 4, 'Gas noble', 3.00, '[Ar] 3d10 4s2 4p6'),
    (37, 'Rb', 'Rubidio', 85.468, 1, 5, 'Metal alcalino', 0.82, '[Kr] 5s1'),
    (38, 'Sr', 'Estroncio', 87.62, 2, 5, 'Metal alcalinotérreo', 0.95, '[Kr] 5s2'),
    (39, 'Y', 'Itrio', 88.906, 3, 5, 'Metal de transición', 1.22, '[Kr] 4d1 5s2'),
    (40, 'Zr', 'Circonio', 91.224, 4, 5, 'Metal de transición', 1.33, '[Kr] 4d2 5s2'),
    (41, 'Nb', 'Niobio', 92.906, 5, 5, 'Metal de transición', 1.60, '[Kr] 4d4 5s1'),
    (42, 'Mo', 'Molibdeno', 95.95, 6, 5, 'Metal de transición', 2.16, '[Kr] 4d5 5s1'),
    (43, 'Tc', 'Tecnecio', 98.0, 7, 5, 'Metal de transición', 1.90, '[Kr] 4d5 5s2'),
    (44, 'Ru', 'Rutenio', 101.07, 8, 5, 'Metal de transición', 2.20, '[Kr] 4d7 5s1'),
    (45, 'Rh', 'Rodio', 102.91, 9, 5, 'Metal de transición', 2.28, '[Kr] 4d8 5s1'),
    (46, 'Pd', 'Paladio', 106.42, 10, 5, 'Metal de transición', 2.20, '[Kr] 4d10'),
    (47, 'Ag', 'Plata', 107.87, 11, 5, 'Metal de transición', 1.93, '[Kr] 4d10 5s1'),
    (48, 'Cd', 'Cadmio', 112.41, 12, 5, 'Metal de transición', 1.69, '[Kr] 4d10 5s2'),
    (49, 'In', 'Indio', 114.82, 13, 5, 'Otros metales', 1.78, '[Kr] 4d10 5s2 5p1'),
    (50, 'Sn', 'Estaño', 118.71, 14, 5, 'Otros metales', 1.96, '[Kr] 4d10 5s2 5p2'),
    (51, 'Sb', 'Antimonio', 121.76, 15, 5, 'Metaloide', 2.05, '[Kr] 4d10 5s2 5p3'),
    (52, 'Te', 'Telurio', 127.60, 16, 5, 'Metaloide', 2.10, '[Kr] 4d10 5s2 5p4'),
    (53, 'I', 'Yodo', 126.90, 17, 5, 'Halógeno', 2.66, '[Kr] 4d10 5s2 5p5'),
    (54, 'Xe', 'Xenón', 131.29, 18, 5, 'Gas noble', 2.60, '[Kr] 4d10 5s2 5p6'),
    (55, 'Cs', 'Cesio', 132.91, 1, 6, 'Metal alcalino', 0.79, '[Xe] 6s1'),
    (56, 'Ba', 'Bario', 137.33, 2, 6, 'Metal alcalinotérreo', 0.89, '[Xe] 6s2'),
    (57, 'La', 'Lantano', 138.91, 3, 9, 'Lantánido', 1.10, '[Xe] 5d1 6s2'),
    (58, 'Ce', 'Cerio', 140.12, 4, 9, 'Lantánido', 1.12, '[Xe] 4f1 5d1 6s2'),
    (59, 'Pr', 'Praseodimio', 140.91, 5, 9, 'Lantánido', 1.13, '[Xe] 4f3 6s2'),
    (60, 'Nd', 'Neodimio', 144.24, 6, 9, 'Lantánido', 1.14, '[Xe] 4f4 6s2'),
    (61, 'Pm', 'Prometio', 145.0, 7, 9, 'Lantánido', 1.13, '[Xe] 4f5 6s2'),
    (62, 'Sm', 'Samario', 150.36, 8, 9, 'Lantánido', 1.17, '[Xe] 4f6 6s2'),
    (63, 'Eu', 'Europio', 151.96, 9, 9, 'Lantánido', 1.20, '[Xe] 4f7 6s2'),
    (64, 'Gd', 'Gadolinio', 157.25, 10, 9, 'Lantánido', 1.20, '[Xe] 4f7 5d1 6s2'),
    (65, 'Tb', 'Terbio', 158.93, 11, 9, 'Lantánido', 1.10, '[Xe] 4f9 6s2'),
    (66, 'Dy', 'Disprosio', 162.50, 12, 9, 'Lantánido', 1.22, '[Xe] 4f10 6s2'),
    (67, 'Ho', 'Holmio', 164.93, 13, 9, 'Lantánido', 1.23, '[Xe] 4f11 6s2'),
    (68, 'Er', 'Erbio', 167.26, 14, 9, 'Lantánido', 1.24, '[Xe] 4f12 6s2'),
    (69, 'Tm', 'Tulio', 168.93, 15, 9, 'Lantánido', 1.25, '[Xe] 4f13 6s2'),
    (70, 'Yb', 'Iterbio', 173.05, 16, 9, 'Lantánido', 1.10, '[Xe] 4f14 6s2'),
    (71, 'Lu', 'Lutecio', 174.97, 17, 9, 'Lantánido', 1.27, '[Xe] 4f14 5d1 6s2'),
    (72, 'Hf', 'Hafnio', 178.49, 4, 6, 'Metal de transición', 1.30, '[Xe] 4f14 5d2 6s2'),
    (73, 'Ta', 'Tantalio', 180.95, 5, 6, 'Metal de transición', 1.50, '[Xe] 4f14 5d3 6s2'),
    (74, 'W', 'Wolframio', 183.84, 6, 6, 'Metal de transición', 2.36, '[Xe] 4f14 5d4 6s2'),
    (75, 'Re', 'Renio', 186.21, 7, 6, 'Metal de transición', 1.90, '[Xe] 4f14 5d5 6s2'),
    (76, 'Os', 'Osmio', 190.23, 8, 6, 'Metal de transición', 2.20, '[Xe] 4f14 5d6 6s2'),
    (77, 'Ir', 'Iridio', 192.22, 9, 6, 'Metal de transición', 2.20, '[Xe] 4f14 5d7 6s2'),
    (78, 'Pt', 'Platino', 195.08, 10, 6, 'Metal de transición', 2.28, '[Xe] 4f14 5d9 6s1'),
    (79, 'Au', 'Oro', 196.97, 11, 6, 'Metal de transición', 2.54, '[Xe] 4f14 5d10 6s1'),
    (80, 'Hg', 'Mercurio', 200.59, 12, 6, 'Metal de transición', 2.00, '[Xe] 4f14 5d10 6s2'),
    (81, 'Tl', 'Talio', 204.38, 13, 6, 'Otros metales', 1.62, '[Xe] 4f14 5d10 6s2 6p1'),
    (82, 'Pb', 'Plomo', 207.2, 14, 6, 'Otros metales', 2.33, '[Xe] 4f14 5d10 6s2 6p2'),
    (83, 'Bi', 'Bismuto', 208.98, 15, 6, 'Otros metales', 2.02, '[Xe] 4f14 5d10 6s2 6p3'),
    (84, 'Po', 'Polonio', 209.0, 16, 6, 'Metaloide', 2.00, '[Xe] 4f14 5d10 6s2 6p4'),
    (85, 'At', 'Astato', 210.0, 17, 6, 'Halógeno', 2.20, '[Xe] 4f14 5d10 6s2 6p5'),
    (86, 'Rn', 'Radón', 222.0, 18, 6, 'Gas noble', 2.20, '[Xe] 4f14 5d10 6s2 6p6'),
    (87, 'Fr', 'Francio', 223.0, 1, 7, 'Metal alcalino', 0.70, '[Rn] 7s1'),
    (88, 'Ra', 'Radio', 226.0, 2, 7, 'Metal alcalinotérreo', 0.90, '[Rn] 7s2'),
    (89, 'Ac', 'Actinio', 227.0, 3, 10, 'Actínido', 1.10, '[Rn] 6d1 7s2'),
    (90, 'Th', 'Torio', 232.04, 4, 10, 'Actínido', 1.30, '[Rn] 6d2 7s2'),
    (91, 'Pa', 'Protactinio', 231.04, 5, 10, 'Actínido', 1.50, '[Rn] 5f2 6d1 7s2'),
    (92, 'U', 'Uranio', 238.03, 6, 10, 'Actínido', 1.38, '[Rn] 5f3 6d1 7s2'),
    (93, 'Np', 'Neptunio', 237.0, 7, 10, 'Actínido', 1.36, '[Rn] 5f4 6d1 7s2'),
    (94, 'Pu', 'Plutonio', 244.0, 8, 10, 'Actínido', 1.28, '[Rn] 5f6 7s2'),
    (95, 'Am', 'Americio', 243.0, 9, 10, 'Actínido', 1.13, '[Rn] 5f7 7s2'),
    (96, 'Cm', 'Curio', 247.0, 10, 10, 'Actínido', 1.28, '[Rn] 5f7 6d1 7s2'),
    (97, 'Bk', 'Berkelio', 247.0, 11, 10, 'Actínido', 1.30, '[Rn] 5f9 7s2'),
    (98, 'Cf', 'Californio', 251.0, 12, 10, 'Actínido', 1.30, '[Rn] 5f10 7s2'),
    (99, 'Es', 'Einstenio', 252.0, 13, 10, 'Actínido', 1.30, '[Rn] 5f11 7s2'),
    (100, 'Fm', 'Fermio', 257.0, 14, 10, 'Actínido', 1.30, '[Rn] 5f12 7s2'),
    (101, 'Md', 'Mendelevio', 258.0, 15, 10, 'Actínido', 1.30, '[Rn] 5f13 7s2'),
    (102, 'No', 'Nobelio', 259.0, 16, 10, 'Actínido', 1.30, '[Rn] 5f14 7s2'),
    (103, 'Lr', 'Lawrencio', 266.0, 17, 10, 'Actínido', 1.30, '[Rn] 5f14 7s2 7p1'),
    (104, 'Rf', 'Rutherfordio', 267.0, 4, 7, 'Metal de transición', None, '[Rn] 5f14 6d2 7s2'),
    (105, 'Db', 'Dubnio', 268.0, 5, 7, 'Metal de transición', None, '[Rn] 5f14 6d3 7s2'),
    (106, 'Sg', 'Seaborgio', 269.0, 6, 7, 'Metal de transición', None, '[Rn] 5f14 6d4 7s2'),
    (107, 'Bh', 'Bohrio', 270.0, 7, 7, 'Metal de transición', None, '[Rn] 5f14 6d5 7s2'),
    (108, 'Hs', 'Hassio', 277.0, 8, 7, 'Metal de transición', None, '[Rn] 5f14 6d6 7s2'),
    (109, 'Mt', 'Meitnerio', 278.0, 9, 7, 'Propiedades desconocidas', None, '[Rn] 5f14 6d7 7s2'),
    (110, 'Ds', 'Darmstadtio', 281.0, 10, 7, 'Propiedades desconocidas', None, '[Rn] 5f14 6d9 7s1'),
    (111, 'Rg', 'Roentgenio', 282.0, 11, 7, 'Propiedades desconocidas', None, '[Rn] 5f14 6d10 7s1'),
    (112, 'Cn', 'Copernicio', 285.0, 12, 7, 'Metal de transición', None, '[Rn] 5f14 6d10 7s2'),
    (113, 'Nh', 'Nihonio', 286.0, 13, 7, 'Propiedades desconocidas', None, '[Rn] 5f14 6d10 7s2 7p1'),
    (114, 'Fl', 'Flerovio', 289.0, 14, 7, 'Otros metales', None, '[Rn] 5f14 6d10 7s2 7p2'),
    (115, 'Mc', 'Moscovio', 290.0, 15, 7, 'Propiedades desconocidas', None, '[Rn] 5f14 6d10 7s2 7p3'),
    (116, 'Lv', 'Livermorio', 293.0, 16, 7, 'Propiedades desconocidas', None, '[Rn] 5f14 6d10 7s2 7p4'),
    (117, 'Ts', 'Teneso', 294.0, 17, 7, 'Propiedades desconocidas', None, '[Rn] 5f14 6d10 7s2 7p5'),
    (118, 'Og', 'Oganesón', 294.0, 18, 7, 'Propiedades desconocidas', None, '[Rn] 5f14 6d10 7s2 7p6')
]

df_elem = pd.DataFrame(
    elementos_data,
    columns=['Z', 'Simbolo', 'Nombre', 'Masa_Atomica', 'Grupo', 'Periodo_Y', 'Categoria', 'Electronegatividad', 'Configuracion']
)
df_elem['Etiqueta_Select'] = df_elem['Z'].astype(str) + ' - ' + df_elem['Simbolo'] + ' (' + df_elem['Nombre'] + ')'
df_elem['Periodo_Real'] = df_elem['Periodo_Y'].replace({9: '6 (Lantánido)', 10: '7 (Actínido)'})

# Pestañas de QuimLab I
tab_guia, tab_tp, tab_esteq, tab_sol = st.tabs([
    '📖 Guía y Teoría',
    '⚛️ U1: Tabla Periódica y Enlaces',
    '⚖️ U2: Estequiometría (Paso 2)',
    '🧪 U3: Soluciones (Paso 3)'
])

# ==========================================
# PESTAÑA 0: GUÍA TEÓRICO-PRÁCTICA
# ==========================================
with tab_guia:
    st.subheader('Manual Teórico-Práctico de Química General — UPTOS')
    st.markdown(
        'Bienvenido a **QuimLab I**, laboratorio virtual desarrollado para los estudiantes de la '
        '**Universidad Politécnica Territorial del Oeste de Sucre "Clodosbaldo Russián" (UPTOS)** por el **Licenciado Jesús Martín Ruiz González**.'
    )

    with st.expander('📘 1. Fundamentos Teóricos: Tabla Periódica y Enlace Químico', expanded=True):
        st.markdown('''
        * **Número Atómico ($Z$):** Indica la cantidad de protones en el núcleo del átomo y define la identidad del elemento químico.
        * **Masa Atómica ($u$ o $g/mol$):** Masa promedio ponderada de los isótopos de un elemento. Es la base para convertir gramos a moles ($n = \frac{m}{MM}$).
        * **Propiedades Periódicas (Electronegatividad de Pauling):** Es la tendencia de un átomo a atraer hacia sí los electrones cuando forma un enlace químico. Aumenta de izquierda a derecha en un período y de abajo hacia arriba en un grupo (el Flúor es el más electronegativo: $3.98$).
        * **Predicción del Tipo de Enlace Químico según Diferencia de Electronegatividad ($\Delta EN = |EN_A - EN_B|$):**
          * **Enlace Covalente Apolar ($\Delta EN < 0.4$):** Compartición equitativa de electrones (ej. $H_2$, $Cl_2$, $C-H$).
          * **Enlace Covalente Polar ($0.4 \leq \Delta EN < 1.7$):** Compartición desigual de electrones, generando polos parciales $\delta^+$ y $\delta^-$ (ej. $H_2O$, $HCl$).
          * **Enlace Iónico ($\Delta EN \geq 1.7$):** Transferencia completa de electrones, generalmente entre un metal y un no metal, formando cationes y aniones (ej. $NaCl$, $CaO$).
        ''')

    with st.expander('🛠️ 2. Instructivo de Práctica Autónoma ("Hacer en casa, defender en clases")', expanded=False):
        st.markdown('''
        1. **Exploración Atómica (Pestaña U1):** Busca 3 elementos asignados por el profesor (un metal alcalino, un metal de transición y un halógeno), registra su masa atómica, configuración electrónica y ubicación (grupo y período).
        2. **Laboratorio de Enlaces:** Utiliza el **Simulador de Enlace Químico** para evaluar las siguientes parejas: `(Na y Cl)`, `(H y O)`, `(C y H)` y `(Mg y O)`.
        3. **Defensa en el Aula:** Anota el valor de $\Delta EN$ obtenido para cada pareja y prepárate para explicar en clase por qué tienen diferentes puntos de fusión y solubilidad en agua según su tipo de enlace.
        ''')

# ==========================================
# PESTAÑA 1: TABLA PERIÓDICA Y ENLACES
# ==========================================
with tab_tp:
    st.subheader('Explorador Interactivo de los 118 Elementos (IUPAC)')

    # Tabla Periódica Interactiva Visual con Plotly
    fig_tp = go.Figure()

    categorias_unicas = df_elem['Categoria'].unique()
    paleta = px.colors.qualitative.Set3

    for idx_cat, cat in enumerate(categorias_unicas):
        sub_df = df_elem[df_elem['Categoria'] == cat]
        color_cat = paleta[idx_cat % len(paleta)]
        fig_tp.add_trace(go.Scatter(
            x=sub_df['Grupo'],
            y=sub_df['Periodo_Y'],
            mode='markers+text',
            name=cat,
            text=sub_df['Simbolo'],
            textposition='middle center',
            textfont=dict(size=10, color='black', family='Arial Black'),
            marker=dict(size=26, symbol='square', color=color_cat, line=dict(width=1, color='#333333')),
            customdata=np.stack((sub_df['Z'], sub_df['Nombre'], sub_df['Masa_Atomica'], sub_df['Electronegatividad'].fillna(0), sub_df['Configuracion']), axis=-1),
            hovertemplate=(
                '<b>%{customdata[1]} (%{text})</b><br>'
                'Número Atómico (Z): %{customdata[0]}<br>'
                'Masa Atómica: %{customdata[2]} g/mol<br>'
                'Electronegatividad: %{customdata[3]}<br>'
                'Configuración: %{customdata[4]}<extra></extra>'
            )
        ))

    fig_tp.update_yaxes(
        autorange='reversed',
        tickvals=[1, 2, 3, 4, 5, 6, 7, 9, 10],
        ticktext=['1', '2', '3', '4', '5', '6', '7', 'Lant.', 'Act.'],
        title='Período',
        showgrid=False
    )
    fig_tp.update_xaxes(
        tickvals=list(range(1, 19)),
        title='Grupo (IUPAC 1 - 18)',
        showgrid=False
    )
    fig_tp.update_layout(
        title='Tabla Periódica Interactiva de los Elementos<br><sub>UPTOS "Clodosbaldo Russián" | Lic. Jesús Martín Ruiz González</sub>',
        height=520,
        plot_bgcolor='rgba(245,247,250,0.6)',
        legend=dict(orientation='h', yanchor='bottom', y=-0.35, xanchor='center', x=0.5)
    )
    st.plotly_chart(fig_tp, use_container_width=True)

    st.divider()

    # Ficha detallada de un elemento seleccionado
    st.markdown('#### 🔍 Ficha Técnica de Elemento Químico')
    elem_sel_label = st.selectbox('Selecciona o escribe el nombre/símbolo del elemento:', df_elem['Etiqueta_Select'], index=10)
    fila_el = df_elem[df_elem['Etiqueta_Select'] == elem_sel_label].iloc[0]

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric('Número Atómico (Z)', f"{fila_el['Z']}")
    c2.metric('Masa Atómica', f"{fila_el['Masa_Atomica']} g/mol")
    c3.metric('Grupo / Período', f"{fila_el['Grupo']} / {fila_el['Periodo_Real']}")
    en_txt = f"{fila_el['Electronegatividad']}" if pd.notna(fila_el['Electronegatividad']) else 'N/D (Gas Noble)'
    c4.metric('Electronegatividad', en_txt)
    c5.metric('Clasificación', f"{fila_el['Categoria']}")
    st.info(f"**Configuración Electrónica de {fila_el['Nombre']} ({fila_el['Simbolo']}):** `{fila_el['Configuracion']}`")

    st.divider()

    # --- SIMULADOR DE ENLACE QUÍMICO ---
    st.markdown('#### ⚡ Laboratorio Interactivo: Predictor de Enlace Químico (Pauling)')
    col_e1, col_e2 = st.columns(2)
    with col_e1:
        el_a_label = st.selectbox('Selecciona el Elemento A:', df_elem['Etiqueta_Select'], index=10, key='enlace_a') # Na
    with col_e2:
        el_b_label = st.selectbox('Selecciona el Elemento B:', df_elem['Etiqueta_Select'], index=16, key='enlace_b') # Cl

    el_a = df_elem[df_elem['Etiqueta_Select'] == el_a_label].iloc[0]
    el_b = df_elem[df_elem['Etiqueta_Select'] == el_b_label].iloc[0]

    if pd.isna(el_a['Electronegatividad']) or pd.isna(el_b['Electronegatividad']):
        st.warning(f"⚠️ Uno de los elementos seleccionados (**{el_a['Nombre']}** o **{el_b['Nombre']}**) es un gas noble o elemento sintético sin valor definido de electronegatividad de Pauling (capa de valencia completa, baja reactividad).")
    else:
        delta_en = abs(float(el_a['Electronegatividad']) - float(el_b['Electronegatividad']))
        
        m_en1, m_en2, m_en3 = st.columns(3)
        m_en1.metric(f"EN de {el_a['Simbolo']}", f"{el_a['Electronegatividad']}")
        m_en2.metric(f"EN de {el_b['Simbolo']}", f"{el_b['Electronegatividad']}")
        m_en3.metric("Diferencia (ΔEN)", f"{delta_en:.2f}")

        if delta_en >= 1.7:
            st.error(f"🧲 **Resultado: ENLACE IÓNICO ($\Delta EN = {delta_en:.2f} \geq 1.7$)** — Existe transferencia de electrones desde el elemento menos electronegativo hacia el más electronegativo, formando una red cristalina de cationes y aniones (sólido cristalino, alto punto de fusión, conduce electricidad fundido o en solución acuosa).")
        elif delta_en >= 0.4:
            mas_en = el_a['Simbolo'] if el_a['Electronegatividad'] > el_b['Electronegatividad'] else el_b['Simbolo']
            st.warning(f"💧 **Resultado: ENLACE COVALENTE POLAR ($0.4 \leq \Delta EN = {delta_en:.2f} < 1.7$)** — Los electrones se comparten de forma desigual, generando un dipolo eléctrico con densidad de carga negativa ($\delta^-$) sobre **{mas_en}**.")
        else:
            st.success(f"⚖️ **Resultado: ENLACE COVALENTE APOLAR / NO POLAR ($\Delta EN = {delta_en:.2f} < 0.4$)** — Los electrones se comparten de manera prácticamente equitativa entre **{el_a['Simbolo']}** y **{el_b['Simbolo']}** (molécula simétrica sin polos marcados).")

# ==========================================
# PESTAÑAS SIGUIENTES (PASO 2 Y PASO 3)
# ==========================================
with tab_esteq:
    st.info('🚧 **En construcción (Paso 2):** Aquí integraremos la Calculadora de Masa Molar automática, el Balanceador de Ecuaciones Químicas y el Simulador de Reactivo Limitante.')

with tab_sol:
    st.info('🚧 **En construcción (Paso 3):** Aquí integraremos el Laboratorio de Preparación de Soluciones (Molaridad, Normalidad, % m/m, % m/v y Diluciones C1V1 = C2V2).')

st.divider()
st.caption('© 2026 QuimLab I | 🏛️ **Universidad Politécnica Territorial del Oeste de Sucre "Clodosbaldo Russián" (UPTOS)** | Autoría y Diseño Pedagógico: **Licenciado Jesús Martín Ruiz González**')
