# =============================================================================
#  OBSERVATORIO ECONÓMICO Y SOCIAL DE NARIÑO
#  Interfaz web en Streamlit con el asistente virtual Galeras
#
#  Este archivo arma la página. Todos los cálculos, datos oficiales, gráficos y
#  textos están en nucleo.py, que se carga una sola vez cuando arranca el servidor.
# =============================================================================
import base64
import glob
import os
import re

import numpy as np
import streamlit as st

st.set_page_config(page_title="Observatorio Económico y Social de Nariño", page_icon="🏛️", layout="wide")

CARPETA = os.path.dirname(os.path.abspath(__file__))


@st.cache_resource(show_spinner="Cargando la cartografía MGN-DANE y los datos oficiales del observatorio…")
def cargar_nucleo():
    # Importo el núcleo una sola vez por servidor, así los datos no se descargan en cada clic
    import nucleo
    return nucleo


n = cargar_nucleo()
A0, AM = n.A0, n.ANIO_MAX


# -----------------------------------------------------------------------------
#  Estilos
# -----------------------------------------------------------------------------
CSS_STREAMLIT = """
.stApp{background:#f8fafc;}
.stApp, .stApp p, .stApp label, .stApp li{font-family:'Inter',system-ui,-apple-system,sans-serif;}
.block-container{max-width:1440px;padding-top:2.2rem;}
/* Pestañas con el mismo estilo de botones que tenía la versión anterior */
.stTabs [role="tablist"]{gap:6px;flex-wrap:wrap;background:#fff;border:1px solid #cbd5e1;border-radius:14px;padding:8px 10px;box-shadow:0 2px 8px rgba(15,23,42,.08);}
.stTabs [data-testid="stTab"]{background:#f1f5f9;border:1px solid #cbd5e1;border-radius:10px;padding:6px 12px;}
.stTabs [data-testid="stTab"] p{font-weight:700;font-size:13.5px;color:#1e3a8a;}
.stTabs [data-testid="stTab"]:hover{background:#dbeafe;border-color:#2563eb;}
.stTabs [data-testid="stTab"][aria-selected="true"]{background:linear-gradient(135deg,#1e3a8a,#2563eb);border-color:#1e3a8a;box-shadow:0 4px 12px rgba(30,58,138,.30);}
.stTabs [data-testid="stTab"][aria-selected="true"] p{color:#fff;}
.stTabs .react-aria-SelectionIndicator{display:none;}
/* Reglas de la pestaña Investigación que antes dependían del contenedor de Gradio */
.inv-ficha h2{color:#fff !important;font-size:28px;margin:6px 0 4px;font-weight:800;}
.inv-ficha p,.inv-ficha b,.inv-ficha h5{color:#e2e8f0 !important;}
.inv-ficha a{color:#93c5fd !important;font-size:12px;}
.inv-sub{font-size:16px;color:#cbd5e1 !important;margin:0 0 8px;}
.inv-aut{font-size:13.5px;margin:0 0 14px;}
.inv-grid h5{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#93c5fd !important;margin:0 0 6px;}
.inv-grid p{font-size:13.5px;line-height:1.5;margin:0 0 6px;}
.inv-pie{font-size:12px;color:#94a3b8 !important;margin:14px 0 0;}
.inv-texto h4{color:#1e3a8a !important;margin:10px 0 6px;font-size:16px;}
.inv-texto li{margin:0 0 6px;color:#1e293b !important;}
.inv-texto b{color:#0f172a !important;}
/* Recuadros desplegables de detalles, descargas e informes */
[data-testid="stExpander"] details{background:#fff;border:1px solid #e2e8f0;border-radius:12px;}
[data-testid="stExpander"] summary p{font-weight:700;color:#1e3a8a;}
/* Burbuja del asistente Galeras, fija abajo a la derecha y un poco elevada */
.st-key-burbuja{position:fixed !important;bottom:90px;right:24px;z-index:99999;width:auto !important;}
.st-key-burbuja button{border-radius:999px !important;padding:0.65rem 1.2rem !important;background:#1f4e79 !important;
  color:#fff !important;border:none !important;box-shadow:0 6px 18px rgba(0,0,0,.25) !important;font-weight:600 !important;}
.st-key-burbuja button *{color:#fff !important;}
.st-key-burbuja button:hover{background:#163a5a !important;}
[data-testid="stPopoverBody"]{width:min(400px,92vw) !important;}
@media (max-width:640px){.st-key-burbuja{bottom:80px;right:14px;}.st-key-burbuja button{padding:.5rem .9rem !important;font-size:.9rem !important;}}
"""
st.html(f"<style>{n.CSS}\n{CSS_STREAMLIT}</style>")


# -----------------------------------------------------------------------------
#  Utilidades de la interfaz
# -----------------------------------------------------------------------------
def html_ok(h):
    # Streamlit limpia los dibujos SVG escritos dentro del HTML, así que los convierto en imágenes
    # para que se sigan viendo los íconos de la bienvenida y las minigráficas de los indicadores
    def a_imagen(m):
        svg = m.group(0).replace("currentColor", "#ffffff")
        if "xmlns=" not in svg:
            svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
        ancho = re.search(r'<svg[^>]*\swidth="(\d+)"', svg)
        alto = re.search(r'<svg[^>]*\sheight="(\d+)"', svg)
        medida = (f'width="{ancho.group(1)}" height="{alto.group(1)}"' if ancho and alto
                  else 'style="width:100%;height:100%;display:block"')
        return f'<img {medida} alt="" src="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}">'
    return re.sub(r"<svg.*?</svg>", a_imagen, h, flags=re.S)


def H(h):
    if h and h.strip():
        st.html(html_ok(h))


def etiquetas(claves):
    # Convierto las opciones del núcleo (nombre visible, clave) en una lista de claves con su nombre
    pares = n.opciones(claves)
    return [k for _, k in pares], dict((k, t) for t, k in pares).get


def elegir(etiqueta, claves, defecto, key):
    valores, nombre_de = etiquetas(claves)
    if st.session_state.get(key) not in valores:
        st.session_state[key] = defecto if defecto in valores else valores[0]
    return st.selectbox(etiqueta, valores, format_func=nombre_de, key=key)


def elegir_varios(etiqueta, claves, defecto, key):
    valores, nombre_de = etiquetas(claves)
    if key not in st.session_state:
        st.session_state[key] = [v for v in defecto if v in valores]
    return st.multiselect(etiqueta, valores, format_func=nombre_de, key=key, placeholder="Elija una o varias opciones")


def lista(etiqueta, opciones, defecto, key):
    if st.session_state.get(key) not in opciones:
        st.session_state[key] = defecto if defecto in opciones else opciones[0]
    return st.selectbox(etiqueta, opciones, key=key)


def mostrar(obj):
    # Muestro cada resultado según su tipo, sea texto HTML, gráfico o resultado oculto
    if isinstance(obj, dict) and obj.get("__actualizar__"):
        if obj.get("visible") is False:
            return
        obj = obj.get("value")
    if obj is None:
        return
    if isinstance(obj, str):
        H(obj)
        return
    st.plotly_chart(obj, theme=None, config={"displayModeBar": False, "displaylogo": False})


def fila(*objs, pesos=None):
    visibles = [o for o in objs if not (isinstance(o, dict) and o.get("visible") is False)]
    if not visibles:
        return
    for col, o in zip(st.columns(pesos or [1] * len(visibles)), visibles):
        with col:
            mostrar(o)


@st.cache_data(max_entries=60, show_spinner=False)
def calcular(funcion, *args):
    # Guardo cada resultado según las opciones elegidas, así al volver a una opción no se recalcula
    return getattr(n, funcion)(*args)


def ejecutar(funcion, *args):
    with st.spinner("Calculando…"):
        try:
            return calcular(funcion, *args)
        except Exception as e:
            st.error(f"No fue posible calcular esta sección. {e}")
            return None


def bloque_descarga(pestana, propias, fn_tab, controles):
    with st.expander("⬇️ Descargar datos de esta pestaña (Excel o CSV)"):
        st.html('<div class="obs-selector-ayuda">Los datos salen con los filtros aplicados en el panel de control (subregiones, municipios y años). '
                'En Excel cada tabla va en una hoja y se agrega una hoja de información. En CSV, si elige varias tablas, se entregan en un archivo .zip.</div>')
        c1, c2 = st.columns([3, 1])
        elegidas = c1.multiselect("¿Qué quiere descargar?", propias + n.GENERALES, default=propias[:1], key=f"dl_sel_{pestana}")
        formato = c2.selectbox("Formato", ["Excel (.xlsx)", "CSV"], key=f"dl_fmt_{pestana}")
        clave = f"dl_arch_{pestana}"
        if c2.button("⬇️ Preparar descarga", key=f"dl_btn_{pestana}", type="primary"):
            try:
                ruta = n.preparar_descarga(pestana, fn_tab, APLICADO, elegidas, formato, *controles)["value"]
                with open(ruta, "rb") as f:
                    st.session_state[clave] = (os.path.basename(ruta), f.read())
            except Exception as e:
                st.session_state.pop(clave, None)
                st.error(str(e))
        if clave in st.session_state:
            nombre_a, datos = st.session_state[clave]
            st.download_button("Archivo listo, haga clic para descargarlo", datos, file_name=nombre_a, key=f"dl_bajar_{pestana}")


def bloque_informe(pestana, fn_pdf, controles):
    with st.expander("📄 Informe en PDF de esta pestaña"):
        st.html('<div class="obs-selector-ayuda">El informe usa los filtros aplicados en el panel y las opciones elegidas en esta pestaña. '
                'Cada cifra se acompaña de su año y su fuente oficial para que pueda verificarse.</div>')
        c1, c2 = st.columns([3, 1])
        secciones = c1.multiselect("Secciones del informe", n.SECCIONES_PDF, default=n.SECCIONES_PDF, key=f"pdf_sec_{pestana}")
        clave = f"pdf_arch_{pestana}"
        if c2.button("📄 Generar informe", key=f"pdf_btn_{pestana}", type="primary"):
            with st.spinner("Preparando el informe…"):
                try:
                    ruta = n.generar_informe(pestana, fn_pdf, APLICADO, secciones, *controles)["value"]
                    with open(ruta, "rb") as f:
                        st.session_state[clave] = (os.path.basename(ruta), f.read())
                except Exception as e:
                    st.session_state.pop(clave, None)
                    st.error(str(e))
        if clave in st.session_state:
            nombre_a, datos = st.session_state[clave]
            st.download_button("Informe listo, haga clic para descargarlo", datos, file_name=nombre_a,
                               mime="application/pdf", key=f"pdf_bajar_{pestana}")


# -----------------------------------------------------------------------------
#  Panel de control territorial
# -----------------------------------------------------------------------------
def clave_filtros(subs, muns, a0, a1):
    a0, a1 = n.rango(a0, a1)
    return (tuple(sorted(subs or [])), tuple(sorted(muns or [])), a0, a1)


def valores_sincronizados(subs, muns):
    # Llevo la selección del panel a las pestañas que tienen su propio selector de territorio
    sel = n.municipios_sel(subs, muns)
    muns_v = [m for m in (muns or []) if m in n.MUN_A_COD]
    if n.hay_seleccion(sel):
        subs_sel = {n.MUN_A_SUB[m] for m in sel}
        return {"t2_vista": "Selección actual",
                "t8_terr": muns_v[0] if muns_v else (sel[0] if len(sel) == 1 else n.TERR_NARINO),
                "t9_alc": sel[0] if len(sel) == 1 else (next(iter(subs_sel)) if len(subs_sel) == 1 else "Todo Nariño"),
                "t10_m": sel[0]}
    return {"t2_vista": "25 más críticos", "t8_terr": n.TERR_NARINO, "t9_alc": "Todo Nariño", "t10_m": "Pasto"}


def aplicar_filtros():
    s = st.session_state
    a0, a1 = s.f_anios
    s.aplicado = clave_filtros(s.f_sub, s.f_mun, a0, a1)
    s.update(valores_sincronizados(s.f_sub, s.f_mun))


def restablecer_filtros():
    s = st.session_state
    s.f_sub, s.f_mun, s.f_anios = [], [], (A0, AM)
    s.aplicado = clave_filtros([], [], A0, AM)
    s.update(valores_sincronizados([], []))


if "aplicado" not in st.session_state:
    st.session_state.aplicado = clave_filtros([], [], A0, AM)
    st.session_state.f_anios = (A0, AM)

H(n.html_bienvenida())
H(n.html_topbar())
H(n.html_hero())

with st.container(border=True):
    st.html('<div class="panel-titulo">🎛️ Panel de control territorial</div>')
    c_sub, c_mun, c_ani, c_btn = st.columns([3, 3, 3, 2])
    with c_sub:
        f_sub = st.multiselect("Subregiones", n.SUBREGIONES, key="f_sub", placeholder="Todas (13)",
                               help="Si no marca ninguna se muestra todo Nariño. La lista de municipios se ajusta sola.")
    # Los municipios disponibles dependen de las subregiones elegidas
    lista_mun = sorted(n.municipios_sel(f_sub, None), key=lambda s_: n.unicodedata.normalize("NFD", s_))
    st.session_state.f_mun = [m for m in st.session_state.get("f_mun", []) if m in lista_mun]
    with c_mun:
        f_mun = st.multiselect("Municipios", lista_mun, key="f_mun", placeholder="Todos",
                               help="Si no marca ninguno se usan todos los municipios de las subregiones elegidas.")
    with c_ani:
        f_a0, f_a1 = st.slider("Periodo", A0, AM, key="f_anios", step=1)
    with c_btn:
        st.button("Aplicar filtros", type="primary", on_click=aplicar_filtros, width="stretch")
        st.button("Restablecer", on_click=restablecer_filtros, width="stretch")
        pendiente = clave_filtros(f_sub, f_mun, f_a0, f_a1) != tuple(st.session_state.aplicado)
        H(n.estado_filtros(f_sub, f_mun, f_a0, f_a1, pendiente=pendiente))

APLICADO = st.session_state.aplicado
SUBS, MUNS, AP0, AP1 = list(APLICADO[0]), list(APLICADO[1]), APLICADO[2], APLICADO[3]
FILTROS = (SUBS, MUNS, AP0, AP1)


# -----------------------------------------------------------------------------
#  Pestañas. Solo se calcula la pestaña que está abierta
# -----------------------------------------------------------------------------
NOMBRES_PESTANAS = ["🏛️ Inicio", "📊 Comparar", "🗺️ Mapas", "🧩 Parecidos", "🏅 Ranking", "🔍 ¿Qué influye?",
                    "📐 Econometría", "🤖 Machine learning", "🎯 Simulador", "🩺 Diagnóstico", "🎓 Investigación"]
P = st.tabs(NOMBRES_PESTANAS, key="pestana", on_change="rerun")

# ---------------------------------------------------------------- Inicio
with P[0]:
    if P[0].open:
        H(n.html_kpis())
        H(n.html_perfil(*FILTROS))
        fila(n.fig_pulso(), n.fig_sectores(), pesos=[3, 2])
        mostrar(n.fig_social())
        fila(n.html_ctei(), n.fig_ctei(), pesos=[2, 3])
        H(n.html_guia())
        H(n.html_fuentes())
        with st.expander("🧾 Bitácora de auditoría de datos (calidad, rupturas e imputaciones)"):
            H(n.html_auditoria())
        H(n.html_ficha())
        bloque_descarga("Inicio", ["Perfil del territorio seleccionado", "PIB de Nariño por sectores", "Fuentes de información",
                                   "Bitácora de auditoría de datos"], n.descargas_inicio, [])
        bloque_informe("Inicio", n.pdf_inicio, [])

# ---------------------------------------------------------------- Comparar
with P[1]:
    if P[1].open:
        H(n.intro('📊', '¿Cómo está cada municipio frente a los demás?',
                        'Compare los 64 municipios con cifras oficiales. Vea quién está mejor y peor, cuánto se separan las subregiones y las zonas, cómo han cambiado con los años y qué municipios se salen de lo común.',
                        ['Ranking', 'Diferencias entre subregiones', 'Comparación por zonas', 'Evolución en el tiempo', 'Casos fuera de lo común']))
        c1, c2, c3 = st.columns([3, 2, 3])
        with c1:
            t2_ind = elegir("Indicador", n.IND_MUN, "tasa_homicidios", "t2_ind")
        with c2:
            t2_anio = st.slider("Año de corte", A0, AM, 2024, step=1, key="t2_anio")
        with c3:
            t2_vista = lista("Vista del ranking", ["25 más críticos", "25 mejores", "Selección actual"], "25 más críticos", "t2_vista")
        r = ejecutar("tab2_run", *FILTROS, t2_ind, t2_anio, t2_vista)
        if r:
            t2_n, t2_rank, t2_box, t2_zona, t2_tr, t2_out, t2_tec, t2_corr, t2_csv = r
            mostrar(t2_n)
            fila(t2_rank, t2_box)
            mostrar(t2_zona)
            mostrar(t2_tr)
            mostrar(t2_out)
            with st.expander("🔬 Detalles técnicos (estadística descriptiva, Shapiro-Wilk, Kruskal-Wallis, ANOVA, correlación de Spearman)"):
                mostrar(t2_tec)
                mostrar(t2_corr)
                if t2_csv and os.path.exists(t2_csv):
                    with open(t2_csv, "rb") as f:
                        st.download_button("Descargar datos filtrados (CSV)", f.read(), file_name="observatorio_narino_datos_filtrados.csv", key="t2_csv")
        bloque_descarga("Comparar", ["Valores del indicador por municipio", "Evolución anual del indicador", "Promedios por zona y subregión"],
                        n.descargas_comparar, [t2_ind, t2_anio])
        bloque_informe("Comparar", n.pdf_comparar, [t2_ind, t2_anio])

# ---------------------------------------------------------------- Mapas
with P[2]:
    if P[2].open:
        H(n.intro('🗺️', '¿Dónde se concentran los problemas?',
                        'Mapas con los límites oficiales de cada municipio. Muestran si los municipios vecinos tienen situaciones parecidas y señalan las zonas calientes, donde el problema se agrupa, y las zonas frías, donde la situación es mejor.',
                        ['Mapa por municipio', 'Zonas calientes y frías', 'Qué tan seguro es cada hallazgo']))
        c1, c2, c3, c4 = st.columns([3, 2, 3, 1])
        with c1:
            t3_ind = elegir("Indicador", n.IND_MUN, "ipm", "t3_ind")
        with c2:
            t3_anio = st.slider("Año", A0, AM, 2024, step=1, key="t3_anio")
        with c3:
            t3_w = lista("Matriz de pesos espaciales W", n.OPC_W, n.OPC_W[0], "t3_w")
        with c4:
            t3_k = st.slider("k vecinos (KNN)", 2, 8, 4, step=1, key="t3_k")
        r = ejecutar("tab3_run", *FILTROS, t3_ind, t3_anio, t3_w, t3_k)
        if r:
            t3_n, t3_map, t3_lisa, t3_sig, t3_sc, t3_t, t3_tec = r
            mostrar(t3_n)
            fila(t3_map, t3_lisa)
            fila(t3_sig, t3_sc)
            mostrar(t3_t)
            with st.expander("🔬 Detalles técnicos (I de Moran, C de Geary, LISA, contigüidad Queen y Rook, k vecinos)"):
                mostrar(t3_tec)
        bloque_descarga("Mapas", ["Indicador y clústeres LISA por municipio"], n.descargas_mapas, [t3_ind, t3_anio, t3_w, t3_k])
        bloque_informe("Mapas", n.pdf_mapas, [t3_ind, t3_anio, t3_w, t3_k])

# ---------------------------------------------------------------- Parecidos
with P[3]:
    if P[3].open:
        H(n.intro('🧩', '¿Qué municipios se parecen entre sí?',
                        'Agrupa los municipios que viven situaciones parecidas, para que cada grupo pueda recibir políticas pensadas para él.',
                        ['Grupos de municipios', 'Perfil de cada grupo', 'Mapa de grupos']))
        c1, c2 = st.columns([4, 2])
        with c1:
            t4_vars = elegir_varios("Variables de agrupación", n.IND_MUN, n.VARS_TIPO, "t4_vars")
        with c2:
            t4_met = lista("Algoritmo", ["K-Means", "Jerárquico (Ward)", "DBSCAN"], "K-Means", "t4_met")
        c1, c2, c3 = st.columns([2, 2, 1])
        with c1:
            t4_k = st.slider("Número de tipologías (k)", 2, 8, 4, step=1, key="t4_k")
        with c2:
            t4_eps = st.slider("ε de DBSCAN", 0.8, 4.0, 2.4, step=0.1, key="t4_eps")
        with c3:
            t4_log = st.checkbox("Log en variables asimétricas", value=True, key="t4_log")
        r = ejecutar("tab4_run", *FILTROS, t4_vars, t4_k, t4_met, t4_eps, t4_log)
        if r:
            t4_n, t4_pca, t4_sil, t4_perf, t4_map, t4_tec, t4_tab, t4_den = r
            mostrar(t4_n)
            mostrar(t4_pca)
            fila(t4_map, t4_sil)
            mostrar(t4_perf)
            mostrar(t4_tab)
            with st.expander("🔬 Detalles técnicos (K-Means, Ward, DBSCAN, Silhouette, Calinski-Harabasz, PCA)"):
                mostrar(t4_tec)
                mostrar(t4_den)
        bloque_descarga("Parecidos", ["Tipología asignada a cada municipio", "Variables usadas en el agrupamiento"],
                        n.descargas_parecidos, [t4_vars, t4_k, t4_met, t4_eps, t4_log])
        bloque_informe("Parecidos", n.pdf_parecidos, [t4_vars, t4_k, t4_met, t4_eps, t4_log])

# ---------------------------------------------------------------- Ranking
with P[4]:
    if P[4].open:
        H(n.intro('🏅', '¿Qué municipios tienen mayor desarrollo?',
                        'Resume varios indicadores en un solo puntaje de 0 a 100 para ordenar los municipios según su nivel de desarrollo.',
                        ['Puntaje de 0 a 100', 'Mapa del puntaje', 'Qué pesa en el puntaje']))
        t5_vars = elegir_varios("Variables del índice", n.IND_MUN, n.VARS_PCA, "t5_vars")
        r = ejecutar("tab5_run", *FILTROS, t5_vars)
        if r:
            t5_n, t5_scree, t5_load, t5_bi, t5_rank, t5_map, t5_tec = r
            mostrar(t5_n)
            fila(t5_scree, t5_load)
            fila(t5_map, t5_bi)
            with st.expander("📋 Ranking completo del índice (64 municipios)"):
                mostrar(t5_rank)
            with st.expander("🔬 Detalles técnicos (componentes principales, criterio de Kaiser, KMO y Bartlett)"):
                mostrar(t5_tec)
        bloque_descarga("Ranking", ["Índice de desarrollo por municipio"], n.descargas_ranking, [t5_vars])
        bloque_informe("Ranking", n.pdf_ranking, [t5_vars])

# ---------------------------------------------------------------- ¿Qué influye?
with P[5]:
    if P[5].open:
        H(n.intro('🔍', '¿Qué factores se relacionan con cada indicador?',
                        'Muestra qué factores van de la mano con un indicador, por ejemplo qué se relaciona con más pobreza, y qué tan bien se puede anticipar el indicador con esos factores.',
                        ['Factores más importantes', 'Qué tan bien acierta el modelo', 'Comparación de seis modelos']))
        c1, c2 = st.columns([2, 4])
        with c1:
            t6_y = elegir("Variable a explicar", n.IND_MUN, "ipm", "t6_y")
        with c2:
            t6_x = elegir_varios("Factores explicativos", n.IND_MUN, n.FEATS_ML, "t6_x")
        t6_mg = lista("Modelo a graficar", ["Mejor modelo"] + n.MODELOS_NOM, "Mejor modelo", "t6_mg")
        r = ejecutar("tab6_run", *FILTROS, t6_y, t6_x, t6_mg)
        if r:
            t6_n, t6_met, t6_rp, t6_res, t6_qq, t6_imp, t6_tec = r
            mostrar(t6_n)
            mostrar(t6_met)
            fila(t6_rp, t6_imp)
            fila(t6_res, t6_qq)
            with st.expander("🔬 Detalles técnicos (MCO robusto, Ridge, Lasso, ElasticNet, SVR, Random Forest, Breusch-Pagan, RESET, VIF)"):
                mostrar(t6_tec)
        bloque_descarga("Qué influye", ["Datos usados en el modelo"], n.descargas_modelo, [t6_y, t6_x])
        bloque_informe("Qué influye", n.pdf_influye, [t6_y, t6_x])

# ---------------------------------------------------------------- Econometría
with P[6]:
    if P[6].open:
        H(n.intro('📐', 'Laboratorio de modelos econométricos',
                        'Elija primero el modelo, luego la variable que quiere explicar y los factores, y pulse Ejecutar. Abajo aparecen los resultados principales con una explicación en palabras simples.',
                        ['Regresión', 'Conteos', 'Elección binaria', 'Panel', 'Espaciales', 'Series de tiempo']))
        e_mod = lista("1. Modelo", list(n.MODELOS_ECON), "Regresión · MCO con errores robustos", "e_mod")
        cod = n.MODELOS_ECON[e_mod]
        # Valores por defecto de los controles que el modelo elegido no usa
        e_y, e_x, e_q, e_w = "ipm", n.FEATS_ML, 0.5, n.OPC_W[0]
        t7_vars, t7_mod, t7_imp, t7_res, t7_h, t7_cum = ["pib", "desempleo", "tasa_homicidios_dep"], "Automático", "pib", "desempleo", 10, False
        t8_terr, t8_ind, t8_mod = n.TERR_NARINO, "desempleo", "ARIMA (AIC)"
        if cod not in ("var", "pron"):
            claves = n.claves_y_econ(cod)
            defecto_y = "ipm" if "ipm" in claves else ("tasa_homicidios" if "tasa_homicidios" in claves else claves[0])
            c1, c2 = st.columns([2, 3])
            with c1:
                e_y = elegir("2. Variable a explicar (Y)", claves, defecto_y, "e_y")
            with c2:
                e_x = elegir_varios("3. Factores explicativos (X)", n.IND_MUN, n.FEATS_ML, "e_x")
            if cod == "cuantil":
                cuantiles = {0.25: "Cuantil 0,25 (municipios con valores bajos)", 0.5: "Mediana (cuantil 0,50)", 0.75: "Cuantil 0,75 (municipios con valores altos)"}
                e_q = st.selectbox("Cuantil", list(cuantiles), index=1, format_func=cuantiles.get, key="e_q")
            if cod in ("sar", "sem"):
                e_w = lista("Vecindad entre municipios", n.OPC_W, n.OPC_W[0], "e_w")
        elif cod == "var":
            st.html('<div class="nota-alcance">ℹ️ <b>Alcance:</b> estos modelos usan series <b>departamentales</b> de Nariño (PIB, mercado laboral de Pasto A.M., '
                    'seguridad, coca, finanzas). Esas cifras no se publican por municipio con suficientes años, por eso aquí no se aplican los filtros de '
                    'subregión y municipio del panel.</div>')
            c1, c2 = st.columns([4, 3])
            with c1:
                t7_vars = elegir_varios("2. Series del sistema (elija de 2 a 4)", n.VARS_VAR_OPC, ["pib", "desempleo", "tasa_homicidios_dep"], "t7_vars")
            with c2:
                t7_mod = lista("Variante", ["Automático", "VAR en niveles", "VAR en diferencias", "VECM"], "Automático", "t7_mod")
            if t7_vars:
                c1, c2, c3, c4 = st.columns([2, 2, 2, 1])
                with c1:
                    t7_imp = elegir("Variable que recibe el choque", t7_vars, t7_vars[0], "t7_imp")
                with c2:
                    t7_res = elegir("Variable que responde", t7_vars, t7_vars[1] if len(t7_vars) > 1 else t7_vars[0], "t7_res")
                with c3:
                    t7_h = st.slider("Horizonte (años)", 4, 12, 10, step=1, key="t7_h")
                with c4:
                    t7_cum = st.checkbox("Efecto acumulado", value=False, key="t7_cum")
        else:
            c1, c2, c3 = st.columns([2, 3, 2])
            with c1:
                t8_terr = lista("2. Territorio", [n.TERR_NARINO] + n.NOMBRES, n.TERR_NARINO, "t8_terr")
            # Los indicadores con serie suficiente dependen del territorio elegido
            if t8_terr == n.TERR_NARINO:
                claves_p = [k for k in n.SERIES_PRON_DEP if n.DEPTO[k].notna().sum() >= 8]
                defecto_p = "desempleo"
            else:
                claves_p = [k for k in n.IND_MUN_ANUAL if n.PANEL.loc[n.PANEL.municipio == t8_terr, k].notna().sum() >= 8]
                defecto_p = "tasa_homicidios" if "tasa_homicidios" in claves_p else claves_p[0]
            with c2:
                t8_ind = elegir("3. Indicador", claves_p, defecto_p, "t8_ind")
            with c3:
                t8_mod = lista("Variante", ["ARIMA (AIC)", "ETS amortiguado"], "ARIMA (AIC)", "t8_mod")
        args_econ = [e_mod, e_y, e_x, e_q, e_w, t7_vars, t7_mod, t7_imp, t7_res, t7_h, t7_cum, t8_terr, t8_ind, t8_mod]
        # El laboratorio solo calcula cuando se pulsa Ejecutar, como en la versión anterior
        if st.button("▶ Ejecutar", type="primary", key="e_btn") or "econ_args" not in st.session_state:
            st.session_state.econ_args = args_econ
        r = ejecutar("econ_run", *FILTROS, *st.session_state.econ_args)
        if r:
            e_n, e_res, e_f1, e_f2, e_f3, e_f4, e_tec = r
            mostrar(e_n)
            mostrar(e_res)
            fila(e_f1, e_f2)
            fila(e_f3, e_f4)
            with st.expander("🔬 Detalles técnicos (salida completa del modelo)"):
                mostrar(e_tec)
        bloque_descarga("Econometría", ["Datos usados en el modelo"], n.descargas_econ, [e_mod, e_y, e_x, t7_vars, t8_terr, t8_ind])
        bloque_informe("Econometría", n.pdf_econ, args_econ)

# ---------------------------------------------------------------- Machine learning
with P[7]:
    if P[7].open:
        H(n.intro('🤖', 'Laboratorio de machine learning',
                        'Elija el modelo, la variable que quiere predecir y los factores, y pulse Ejecutar. El modelo se evalúa con datos que no vio al entrenar, para medir qué tan bien predice de verdad.',
                        ['Modelos lineales regularizados', 'Árboles y ensambles', 'Vecinos y redes neuronales', 'Importancia de factores']))
        m_mod = lista("1. Modelo", n.MODELOS_ML, "Random Forest", "m_mod")
        c1, c2 = st.columns([2, 3])
        with c1:
            m_y = elegir("2. Variable a predecir (Y)", n.IND_MUN, "ipm", "m_y")
        with c2:
            m_x = elegir_varios("3. Factores (X)", n.IND_MUN, n.FEATS_ML, "m_x")
        if st.button("▶ Ejecutar", type="primary", key="m_btn") or "ml_args" not in st.session_state:
            st.session_state.ml_args = [m_mod, m_y, m_x]
        r = ejecutar("ml_run", *FILTROS, *st.session_state.ml_args)
        if r:
            m_n, m_res, m_f1, m_f2, m_f3, m_f4, m_tec = r
            mostrar(m_n)
            mostrar(m_res)
            fila(m_f1, m_f2)
            fila(m_f3, m_f4)
            with st.expander("🔬 Detalles técnicos (validación cruzada y configuración)"):
                mostrar(m_tec)
        bloque_descarga("Machine learning", ["Datos usados en el modelo"], n.descargas_modelo, [m_y, m_x])
        bloque_informe("Machine learning", n.pdf_ml, [m_mod, m_y, m_x])

# ---------------------------------------------------------------- Simulador
with P[8]:
    if P[8].open:
        H(n.intro('🎯', '¿Qué pasaría si cambian las finanzas del municipio?',
                        'Pruebe qué pasaría si un territorio recauda más, depende menos de las transferencias o invierte más, y compárelo con lo que pasaría sin cambios hasta 2030.',
                        ['Escenario frente a lo que pasaría sin cambios', 'Rango de incertidumbre', 'Efecto en empleo']))
        c_izq, c_der = st.columns([1, 3])
        with c_izq:
            with st.container(border=True):
                st.html('<div class="panel-titulo">🧪 Diseño del escenario</div>')
                t9_alc = lista("Alcance territorial (Nariño, subregión o municipio)", ["Todo Nariño"] + n.SUBREGIONES + n.NOMBRES, "Todo Nariño", "t9_alc")
                t9_rec = st.slider("Recaudo propio: predial + ICA (Δ p.p. de ingresos corrientes)", -10, 20, 10, step=1, key="t9_rec")
                t9_tr = st.slider("Dependencia de transferencias SGP (Δ p.p. de ingresos)", -20, 10, -5, step=1, key="t9_tr")
                t9_inv = st.slider("Magnitud de la inversión (Δ p.p. del gasto)", -5.0, 5.0, 2.0, step=0.5, key="t9_inv")
                t9_dur = st.slider("Duración del choque (años)", 1, 5, 3, step=1, key="t9_dur")
                t9_rho = st.slider("Persistencia de los efectos (ρ)", 0.0, 0.9, 0.5, step=0.1, key="t9_rho")
        r = ejecutar("tab9_run", t9_alc, t9_rec, t9_tr, t9_inv, t9_dur, t9_rho)
        if r:
            t9_k, t9_n, t9_f, t9_tec = r
            with c_der:
                mostrar(t9_k)
                mostrar(t9_n)
            mostrar(t9_f)
            with st.expander("🔬 Detalles técnicos (panel de efectos fijos, simulación Monte Carlo, ley de Okun)"):
                mostrar(t9_tec)
        bloque_descarga("Simulador", ["Elasticidades estimadas", "Histórico del territorio simulado"], n.descargas_simulador, [t9_alc])
        bloque_informe("Simulador", n.pdf_simulador, [t9_alc, t9_rec, t9_tr, t9_inv, t9_dur, t9_rho])

# ---------------------------------------------------------------- Diagnóstico
with P[9]:
    if P[9].open:
        H(n.intro('🩺', 'Diagnóstico y recomendaciones para cada municipio',
                        'Genera un diagnóstico del municipio elegido con sus fortalezas, sus rezagos y recomendaciones, y explica qué factores pesan más en su resultado.',
                        ['Fortalezas', 'Rezagos', 'Recomendaciones', 'Qué explica su resultado']))
        c1, c2 = st.columns(2)
        with c1:
            t10_y = elegir("Resultado a explicar", n.OBJ_XAI, "ipm", "t10_y")
        with c2:
            t10_m = lista("Municipio a diagnosticar", n.NOMBRES, "Pasto", "t10_m")
        r = ejecutar("tab10_run", *FILTROS, t10_y, t10_m)
        if r:
            t10_n, t10_imp, t10_loc, t10_pdp, t10_rad, t10_tec = r
            mostrar(t10_n)
            fila(t10_rad, t10_loc)
            fila(t10_imp, t10_pdp)
            with st.expander("🔬 Detalles técnicos (Random Forest, importancia por permutación, dependencia parcial)"):
                mostrar(t10_tec)
        bloque_descarga("Diagnóstico", ["Perfil de percentiles del municipio"], n.descargas_diagnostico, [t10_m])
        bloque_informe("Diagnóstico", n.pdf_diagnostico, [t10_m])

# ---------------------------------------------------------------- Investigación
with P[10]:
    if P[10].open:
        # Esta pestaña muestra los resultados fijos del trabajo de seminario
        L_INV = n.inv_lecturas()
        H(n.inv_ficha())
        H(n.inv_aviso())
        H(n.inv_kpis())
        st.html('<div class="obs-section-title">Panorama de la informalidad de los graduados</div>')
        fila(n.inv_fig_ciudades(), n._imagen_doc(n.INV_FIG_CIUDADES, "Informalidad promedio de jóvenes graduados por ciudad, 2019 a 2025"))
        H(L_INV["panorama"])
        st.html('<div class="obs-section-title">Sobreeducación e informalidad</div>')
        fila(n.inv_fig_sobre(), n._imagen_doc(n.INV_FIG_CRITERIOS, "Sobreeducación de jóvenes graduados en Pasto según criterio de medición"))
        H(L_INV["sobre"])
        mostrar(n.inv_fig_areas())
        H(L_INV["areas"])
        st.html('<div class="obs-section-title">Resultados de los modelos</div>')
        mostrar(n.inv_fig_ame())
        H(L_INV["modelos"])
        st.html('<div class="obs-section-title">¿Qué explica las brechas? Descomposición de Fairlie</div>')
        fila(n.inv_fig_fairlie("A"), n.inv_fig_fairlie("B"))
        H(L_INV["fairlie"])
        st.html('<div class="obs-section-title">Área de conocimiento y robustez</div>')
        fila(n.inv_fig_area_ame(), n.inv_fig_robustez())
        H(L_INV["area_mod"] + L_INV["robustez"])
        st.html('<div class="obs-section-title">Conclusiones, limitaciones y política pública</div>' + n.inv_conclusiones())
        with st.expander("🔬 Detalles técnicos (tablas de resultados, diagnósticos y anexo)"):
            H(n.inv_metodo())

st.html(f'<p class="nota-fuente" style="text-align:center;margin-top:18px">Observatorio Económico y Social de Nariño · '
        f'Programa de {n.CREDITOS["programa"]} · {n.CREDITOS["universidad"]} · {n.CREDITOS["ciudad_anio"]} · '
        f'Datos oficiales: DANE, DNP, MinDefensa, MinEducación, MinSalud, SIMCI</p>')


# =============================================================================
#  ASISTENTE VIRTUAL GALERAS (burbuja flotante con búsqueda en los documentos)
# =============================================================================
MODELO_CHAT = "gemini-3.5-flash-lite"
MODELO_EMB = "gemini-embedding-001"
CARPETA_CONOCIMIENTO = os.path.join(CARPETA, "conocimiento")
PALABRAS_MAX, TRASLAPE, K_FINAL = 300, 50, 6

BIENVENIDA = ("¡Hola! 👋 Soy **Galeras**, y te doy la bienvenida al **Observatorio Económico y Social de Nariño**. "
              "Estoy aquí para resolver tus dudas sobre el observatorio, sus datos y sus pestañas, y sobre la investigación "
              "*De la universidad a la informalidad*, que estudia la informalidad de los jóvenes graduados en Pasto. "
              "¿En qué te puedo ayudar?")

INSTRUCCIONES = """Te llamas Galeras y eres el asistente virtual del Observatorio Económico y Social de Nariño.
Ayudas a personas sin formación técnica a entender el observatorio (sus pestañas, datos, fuentes, métodos y cómo usarlo)
y el trabajo de investigación "De la universidad a la informalidad" sobre jóvenes graduados en Pasto.

Reglas
- Responde siempre en español, con un tono cálido, cercano y sencillo. Explica los términos técnicos con palabras simples.
- Si el usuario saluda, preséntate como Galeras y dale una bienvenida muy amable al Observatorio Económico y Social de Nariño, dile que estás aquí para resolver sus dudas sobre el observatorio y sobre la investigación de informalidad de jóvenes graduados en Pasto, y pregúntale en qué le puedes ayudar. Puedes usar un emoji. No uses el contexto.
- Si el usuario agradece o se despide, responde con calidez y ofrécele seguir ayudando.
- En las demás respuestas no vuelvas a saludar, ve directo al punto con tono amable.
- Para cualquier otra pregunta usa SOLO la información del CONTEXTO. No inventes cifras, autores, fechas ni resultados.
- Si te preguntan cómo hacer algo en la página, indica la pestaña y los controles que debe usar, según el contexto.
- Si la respuesta no está en el contexto, dilo con honestidad y sugiere qué sí puedes responder.
- Si la pregunta no tiene relación con el observatorio ni con la investigación, explica amablemente que solo ayudas con esos temas.
- Los resultados de los modelos son asociaciones, no efectos causales. Respeta esa precisión.
- Sé breve, máximo tres párrafos cortos o una lista corta, salvo que pidan más detalle.
- No menciones el contexto, los fragmentos ni las secciones de donde sacaste la información."""

VACIAS = set("""a al algo como con cual cuales cuando de del el ella en entre era es esa ese eso esta este esto
fue ha hay la las le lo los mas me mi muy no o para pero por que qué se sea ser si sin sobre su sus también
tiene tienen un una uno unos y ya cómo cuál dónde son está están fueron""".split())


def tokenizar(texto):
    # Quito palabras vacías y recorto cada palabra a su raíz aproximada
    return [p[:6] for p in re.findall(r"\w+", texto.lower()) if p not in VACIAS]


def fragmentar(ruta):
    # Separo cada documento por sus títulos y parto las secciones largas en pedazos que se traslapan
    nombre_doc = os.path.basename(ruta)
    titulos, secciones, actual, seccion = {}, [], [], "Inicio"
    for linea in open(ruta, encoding="utf-8").read().splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)", linea)
        if m:
            if actual:
                secciones.append((seccion, "\n".join(actual)))
            nivel = len(m.group(1))
            titulos = {k: v for k, v in titulos.items() if k < nivel}
            titulos[nivel] = m.group(2).strip()
            seccion = " > ".join(titulos[k] for k in sorted(titulos) if k > 1) or titulos[nivel]
            actual = []
        else:
            actual.append(linea)
    if actual:
        secciones.append((seccion, "\n".join(actual)))
    fragmentos = []
    for seccion, cuerpo in secciones:
        palabras = cuerpo.split()
        if len(palabras) < 15:
            continue
        for i in range(0, len(palabras), PALABRAS_MAX - TRASLAPE):
            fragmentos.append({"doc": nombre_doc, "seccion": seccion, "texto": " ".join(palabras[i:i + PALABRAS_MAX])})
            if i + PALABRAS_MAX >= len(palabras):
                break
    return fragmentos


def embeber(cliente, textos, tarea):
    # Pido los vectores de significado a Gemini en grupos de 50 fragmentos
    from google.genai import types
    vectores = []
    for i in range(0, len(textos), 50):
        r = cliente.models.embed_content(model=MODELO_EMB, contents=textos[i:i + 50],
                                         config=types.EmbedContentConfig(task_type=tarea))
        vectores += [e.values for e in r.embeddings]
    v = np.array(vectores, dtype=np.float32)
    return v / np.linalg.norm(v, axis=1, keepdims=True)


@st.cache_resource(show_spinner=False)
def cargar_motor():
    # Esto se ejecuta una sola vez por servidor y queda guardado en memoria
    from google import genai
    from rank_bm25 import BM25Okapi
    cliente = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    fragmentos = []
    for ruta in sorted(glob.glob(os.path.join(CARPETA_CONOCIMIENTO, "*.md"))):
        fragmentos += fragmentar(ruta)
    textos = [f"{f['seccion']}\n{f['texto']}" for f in fragmentos]
    bm25 = BM25Okapi([tokenizar(t) for t in textos])
    try:
        vectores = embeber(cliente, textos, "RETRIEVAL_DOCUMENT")
    except Exception:
        vectores = None   # si falla sigo solo con la búsqueda por palabras
    return {"cliente": cliente, "fragmentos": fragmentos, "bm25": bm25, "vectores": vectores}


def buscar(motor, pregunta):
    # Combino el ranking por palabras y el ranking por significado con el método RRF
    puntos = {}
    bm = motor["bm25"].get_scores(tokenizar(pregunta))
    for rango_, idx in enumerate(np.argsort(bm)[::-1][:10], start=1):
        if bm[idx] > 0:
            puntos[idx] = puntos.get(idx, 0) + 1 / (60 + rango_)
    if motor["vectores"] is not None:
        try:
            sim = motor["vectores"] @ embeber(motor["cliente"], [pregunta], "RETRIEVAL_QUERY")[0]
            for rango_, idx in enumerate(np.argsort(sim)[::-1][:10], start=1):
                puntos[idx] = puntos.get(idx, 0) + 1 / (60 + rango_)
        except Exception:
            pass
    mejores = sorted(puntos, key=puntos.get, reverse=True)[:K_FINAL]
    return [motor["fragmentos"][i] for i in mejores]


def responder(motor, pregunta, historial):
    from google.genai import types
    contexto = "\n\n".join(f"[Fuente {i}] {f['seccion']}\n{f['texto']}" for i, f in enumerate(buscar(motor, pregunta), start=1))
    # Envío los últimos turnos para que entienda preguntas de seguimiento
    mensajes = [types.Content(role="user" if m["rol"] == "user" else "model", parts=[types.Part(text=m["texto"])])
                for m in historial[-4:]]
    mensajes.append(types.Content(role="user", parts=[types.Part(text=f"CONTEXTO\n{contexto}\n\nPREGUNTA\n{pregunta}")]))
    try:
        r = motor["cliente"].models.generate_content(
            model=MODELO_CHAT, contents=mensajes,
            config=types.GenerateContentConfig(system_instruction=INSTRUCCIONES, temperature=0.3, max_output_tokens=900))
        return r.text or "No logré generar una respuesta. ¿Puedes escribir tu pregunta con otras palabras?"
    except Exception as e:
        if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
            return "Por ahora alcancé mi límite de uso 😅. Intenta de nuevo en un minuto o un poco más tarde."
        return "Tuve un problema al conectarme con el modelo. Intenta de nuevo en un momento."


if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

with st.container(key="burbuja"):
    with st.popover("Asistente virtual", icon="💬"):
        st.html("<span style='font-size:1.25rem;font-weight:700'>🌋 Galeras</span><br>"
                "<small>Asistente virtual del Observatorio Económico y Social de Nariño</small>")
        try:
            hay_clave = "GEMINI_API_KEY" in st.secrets
        except Exception:
            hay_clave = False
        if not hay_clave:
            st.error("Falta configurar la clave GEMINI_API_KEY en los Secrets de la app.")
        else:
            area = st.container(height=320)
            with area:
                with st.chat_message("assistant", avatar="🤖"):
                    st.markdown(BIENVENIDA)
                for m in st.session_state.mensajes:
                    with st.chat_message(m["rol"], avatar="🤖" if m["rol"] == "assistant" else "🧑"):
                        st.markdown(m["texto"])
            pregunta = st.chat_input("Escribe tu pregunta…", key="entrada_chat")
            if pregunta:
                with area:
                    with st.chat_message("user", avatar="🧑"):
                        st.markdown(pregunta)
                    with st.chat_message("assistant", avatar="🤖"):
                        with st.spinner("Pensando…"):
                            texto = responder(cargar_motor(), pregunta, st.session_state.mensajes)
                        st.markdown(texto)
                st.session_state.mensajes += [{"rol": "user", "texto": pregunta}, {"rol": "assistant", "texto": texto}]
