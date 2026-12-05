
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind

# --------------------------------------------------
# CONFIGURACIÓN GENERAL
# --------------------------------------------------

st.set_page_config(
    page_title="Dashboard - Esperanza de vida",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Análisis de la esperanza de vida en el mundo")
st.subheader("Dataset: Life Expectancy (WHO)")
st.markdown(
    "Exploración de indicadores de salud, educación y desarrollo "
    "de diferentes países entre 2000 y 2015."
)

# --------------------------------------------------
# CARGA DE DATOS
# --------------------------------------------------

@st.cache_data
def cargar_datos():
    datos = pd.read_csv("Life Expectancy Data.csv")
    datos.columns = datos.columns.str.strip()
    return datos

df = cargar_datos()

# --------------------------------------------------
# SIDEBAR - FILTROS
# --------------------------------------------------

st.sidebar.header("🔎 Filtros del análisis")

categorias = ["Todos"] + sorted(df["Status"].dropna().unique().tolist())

status_seleccionado = st.sidebar.selectbox(
    "Selecciona el nivel de desarrollo:",
    categorias
)

minimo = float(df["Life expectancy"].min())
maximo = float(df["Life expectancy"].max())

rango_vida = st.sidebar.slider(
    "Rango de esperanza de vida:",
    min_value=minimo,
    max_value=maximo,
    value=(minimo, maximo)
)

# Aplicar filtros
df_filtrado = df[
    (df["Life expectancy"] >= rango_vida[0]) &
    (df["Life expectancy"] <= rango_vida[1])
]

if status_seleccionado != "Todos":
    df_filtrado = df_filtrado[
        df_filtrado["Status"] == status_seleccionado
    ]

# --------------------------------------------------
# EXPLORACIÓN DE DATOS
# --------------------------------------------------

st.header("📊 Exploración de datos")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Registros encontrados",
    len(df_filtrado)
)

col2.metric(
    "Esperanza de vida promedio",
    f"{df_filtrado['Life expectancy'].mean():.2f}"
    if not df_filtrado.empty else "Sin datos"
)

col3.metric(
    "Desviación estándar",
    f"{df_filtrado['Life expectancy'].std():.2f}"
    if len(df_filtrado) > 1 else "No disponible"
)

st.subheader("Tabla de datos filtrados")
st.dataframe(df_filtrado, use_container_width=True)

# --------------------------------------------------
# VISUALIZACIONES
# --------------------------------------------------

st.header("📈 Visualizaciones")

if df_filtrado.empty:
    st.warning("No hay registros para los filtros seleccionados.")
else:
    # Gráfico 1: distribución de esperanza de vida
    st.subheader("1. Distribución de la esperanza de vida")

    fig1, ax1 = plt.subplots(figsize=(9, 4))
    sns.histplot(
        data=df_filtrado,
        x="Life expectancy",
        bins=25,
        kde=True,
        ax=ax1
    )
    ax1.set_xlabel("Esperanza de vida (años)")
    ax1.set_ylabel("Cantidad de registros")
    st.pyplot(fig1)
    plt.close(fig1)

    # Gráfico 2: escolaridad y esperanza de vida
    st.subheader("2. Escolaridad y esperanza de vida")

    fig2, ax2 = plt.subplots(figsize=(9, 4))
    sns.scatterplot(
        data=df_filtrado,
        x="Schooling",
        y="Life expectancy",
        hue="Status",
        alpha=0.6,
        ax=ax2
    )
    ax2.set_xlabel("Años de escolaridad")
    ax2.set_ylabel("Esperanza de vida (años)")
    st.pyplot(fig2)
    plt.close(fig2)

    # Gráfico 3: evolución temporal
    st.subheader("3. Evolución de la esperanza de vida")

    promedio_anual = (
        df_filtrado.groupby("Year")["Life expectancy"]
        .mean()
        .reset_index()
    )

    fig3, ax3 = plt.subplots(figsize=(9, 4))
    sns.lineplot(
        data=promedio_anual,
        x="Year",
        y="Life expectancy",
        marker="o",
        ax=ax3
    )
    ax3.set_xlabel("Año")
    ax3.set_ylabel("Esperanza de vida promedio (años)")
    st.pyplot(fig3)
    plt.close(fig3)

# --------------------------------------------------
# VALIDACIÓN ESTADÍSTICA
# --------------------------------------------------

st.header("🧪 Validación estadística")

desarrollados = df[
    df["Status"] == "Developed"
]["Life expectancy"].dropna()

en_desarrollo = df[
    df["Status"] == "Developing"
]["Life expectancy"].dropna()

t_stat, p_value = ttest_ind(
    desarrollados,
    en_desarrollo,
    equal_var=False
)

st.write("**Prueba t de Welch:** comparación de la esperanza de vida entre países desarrollados y en desarrollo.")

col1, col2 = st.columns(2)
col1.metric("Estadístico t", f"{t_stat:.3f}")
col2.metric("Valor p", f"{p_value:.3e}")

if p_value < 0.05:
    st.success(
        "Se encontró evidencia estadística de una diferencia "
        "en la esperanza de vida promedio entre los dos grupos."
    )
else:
    st.info(
        "No se encontró evidencia estadística suficiente "
        "de una diferencia entre los dos grupos."
    )

st.caption(
    "La prueba utiliza todos los registros disponibles, "
    "independientemente de los filtros del panel."
)

# --------------------------------------------------
# HALLAZGOS Y RECOMENDACIONES
# --------------------------------------------------

st.header("💡 Hallazgos del análisis")

st.markdown("""
### ¿Qué analizamos?
Se estudiaron datos de esperanza de vida, educación,
mortalidad y condiciones de desarrollo de diferentes países
entre 2000 y 2015.

### ¿Qué encontramos?
Los años de escolaridad presentan una asociación positiva
con la esperanza de vida. La mortalidad adulta presenta
una asociación negativa. También se observaron diferencias
entre países desarrollados y países en desarrollo.

### ¿Qué significa?
Los resultados muestran que las condiciones educativas,
sociales y sanitarias están relacionadas con las diferencias
en la esperanza de vida. Estas asociaciones no demuestran
por sí mismas una relación de causa y efecto.

### ¿Qué recomendamos?
Fortalecer las estrategias de educación, prevención y acceso
a los servicios de salud. También es importante profundizar
en las diferencias entre países para orientar mejor las
decisiones de salud pública.
""")

st.markdown("---")
st.caption("Proyecto académico | UNAD | Programación para el análisis de datos")

