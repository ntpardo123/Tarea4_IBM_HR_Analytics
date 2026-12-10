from pathlib import Path  # Permite identificar la ubicación del CSV
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st
from scipy import stats

st.set_page_config(page_title="IBM HR Analytics", layout="wide")  # Configuración del dashboard

RUTA_DATOS = Path(__file__).parent / "WA_Fn-UseC_-HR-Employee-Attrition.csv"

COLORES = {"No": "#2563A6", "Yes": "#D97732"}

sns.set_theme(style="whitegrid")



@st.cache_data
def cargar_datos():
    datos = pd.read_csv(RUTA_DATOS)  # Cargo los registros del dataset
    return datos

df = cargar_datos()

DEPARTAMENTOS = {
    "Sales": "Ventas",
    "Research & Development": "Investigación y desarrollo",
    "Human Resources": "Recursos humanos"
}

def grafico_cargo_ingreso(datos):  # Reutilizo el gráfico de dispersión
    fig, ax = plt.subplots(figsize=(6, 4))

    sns.scatterplot(
        data=datos,
        x="JobLevel",
        y="MonthlyIncome",
        color="#2563A6",
        alpha=0.5,
        ax=ax
    )

    ax.set_title("Nivel del cargo e ingreso mensual")
    ax.set_xlabel("Nivel del cargo")
    ax.set_ylabel("Ingreso mensual")
    ax.set_xticks([1, 2, 3, 4, 5])

    fig.tight_layout()
    return fig


def grafico_rotacion_horas_extra(datos):  # Reutilizo la comparación por departamento
    fig, ax = plt.subplots(figsize=(6, 4))

    datos_rotacion = datos.assign(
        Porcentaje_rotacion=(datos["Attrition"] == "Yes").astype(int) * 100,
        Departamento=datos["Department"].map(DEPARTAMENTOS),
        Horas_extras=datos["OverTime"].map({"Yes": "Sí", "No": "No"})
    )

    sns.barplot(
        data=datos_rotacion,
        x="Departamento",
        y="Porcentaje_rotacion",
        hue="Horas_extras",
        palette={"Sí": "#35677E", "No": "#399E83"},
        errorbar=None,
        ax=ax
    )

    ax.set_title("Rotación por departamento y horas extras")
    ax.set_xlabel("Departamento")
    ax.set_ylabel("Porcentaje de rotación (%)")
    ax.tick_params(axis="x", labelrotation=15)
    ax.legend(title="Horas extras")

    fig.tight_layout()
    return fig

# Filtros interactivos
with st.sidebar:
    st.header("Filtros")

    departamento = st.selectbox(
        "Departamento",
        options=["Todos"] + sorted(df["Department"].unique()),
        format_func=lambda x: DEPARTAMENTOS.get(x, x)
    )

    edad_min = int(df["Age"].min())
    edad_max = int(df["Age"].max())

    rango_edad = st.slider(
        "Rango de edad (años)",
        min_value=edad_min,
        max_value=edad_max,
        value=(edad_min, edad_max)
    )

# Aplico los filtros seleccionados
filtro = df["Age"].between(*rango_edad)

if departamento != "Todos":
    filtro &= df["Department"] == departamento

dff = df[filtro]

# Título del dashboard
st.title("Análisis de la rotación del personal – IBM HR Analytics")

st.caption(
    f"Mostrando {len(dff)} de {len(df)} empleados · "
    f"Departamento: {DEPARTAMENTOS.get(departamento, departamento)} · "
    f"Edad: {rango_edad[0]} a {rango_edad[1]} años"
)

if dff.empty:
    st.warning("No hay registros con los filtros seleccionados.")
    st.stop()

total = len(dff)  # Calculo los indicadores según los filtros seleccionados
rotacion = (dff["Attrition"] == "Yes").mean() * 100
ingreso_medio = dff["MonthlyIncome"].mean()
ingreso_std = dff["MonthlyIncome"].std()

col1, col2, col3, col4 = st.columns(4)  # Distribuyo los indicadores en cuatro columnas

col1.metric("Cantidad de empleados", f"{total:,}")
col2.metric("Porcentaje de rotación", f"{rotacion:.2f}%")
col3.metric("Ingreso mensual promedio", f"{ingreso_medio:,.2f}")
col4.metric("Desviación estándar del ingreso", f"{ingreso_std:,.2f}" if pd.notna(ingreso_std) else "No disponible")

st.divider()

tab1, tab2, tab3, tab4 = st.tabs([  # Organizo el contenido del dashboard
    "Exploración de datos",
    "Visualizaciones",
    "Validación estadística",
    "Hallazgos"
])

with tab1:  # Presento los registros según los filtros
    st.subheader("Exploración del dataset")

    columnas = {
        "Age": "Edad",
        "Department": "Departamento",
        "Attrition": "Rotación",
        "JobRole": "Cargo",
        "JobLevel": "Nivel del cargo",
        "MonthlyIncome": "Ingreso mensual",
        "OverTime": "Horas extras",
        "TotalWorkingYears": "Experiencia laboral (años)",
        "YearsAtCompany": "Antigüedad (años)"
    }

    tabla = dff[list(columnas)].rename(columns=columnas).copy()

    tabla["Departamento"] = tabla["Departamento"].map(DEPARTAMENTOS)
    tabla["Rotación"] = tabla["Rotación"].map({"Yes": "Se retiró", "No": "Permanece"})
    tabla["Horas extras"] = tabla["Horas extras"].map({"Yes": "Sí", "No": "No"})

    st.dataframe(tabla, hide_index=True)

    st.subheader("Estadísticas descriptivas")

    variables = ["Age", "MonthlyIncome", "TotalWorkingYears", "YearsAtCompany"]

    resumen = dff[variables].describe().T.round(2)
    resumen = resumen.rename(index=columnas)

    resumen = resumen.rename(columns={
        "count": "Registros",
        "mean": "Promedio",
        "std": "Desviación estándar",
        "min": "Mínimo",
        "max": "Máximo"
    })

    st.dataframe(resumen)


with tab2:  # Organizo las visualizaciones en dos filas
    st.subheader("Visualizaciones")

    fila1_col1, fila1_col2 = st.columns(2)
    fila2_col1, fila2_col2 = st.columns(2)

    with fila1_col1:  # Distribución de la rotación
        fig1, ax1 = plt.subplots(figsize=(6, 4))

        sns.countplot(
            data=dff,
            x="Attrition",
            hue="Attrition",
            palette=COLORES,
            order=["No", "Yes"],
            legend=False,
            ax=ax1
        )

        ax1.set_title("Distribución de la rotación del personal")
        ax1.set_xlabel("Condición de rotación")
        ax1.set_ylabel("Cantidad de empleados")
        ax1.set_xticks([0, 1], ["Permanece", "Se retiró"])

        fig1.tight_layout()
        st.pyplot(fig1)
        plt.close(fig1)

        st.caption("Permite comparar la cantidad de empleados que permanecen en la organización frente a quienes se retiraron.")

    with fila1_col2:  # Distribución del ingreso mensual
        fig2, ax2 = plt.subplots(figsize=(6, 4))

        sns.boxplot(
            data=dff,
            y="MonthlyIncome",
            color="#2563A6",
            ax=ax2
        )

        ax2.set_title("Ingreso mensual de los empleados seleccionados")
        ax2.set_ylabel("Ingreso mensual")

        fig2.tight_layout()
        st.pyplot(fig2)
        plt.close(fig2)

        st.caption("La caja representa el 50 % central de los ingresos y los puntos externos permiten identificar valores atípicos.")

    with fila2_col1:  # Relación entre cargo e ingreso
        fig3 = grafico_cargo_ingreso(dff)
        st.pyplot(fig3)
        plt.close(fig3)

        st.caption("Cada punto representa un empleado y permite visualizar cómo varían los ingresos según el nivel del cargo.")

    with fila2_col2:  # Rotación según departamento y horas extras
        fig4 = grafico_rotacion_horas_extra(dff)
        st.pyplot(fig4)
        plt.close(fig4)

        st.caption("Permite comparar el porcentaje de rotación entre quienes realizan horas extras y quienes no.")


with tab3:  # Comparo los ingresos de ambos grupos
    st.subheader("Validación estadística: prueba t de Welch")

    st.write("¿Existe una diferencia significativa entre los ingresos de los empleados que permanecen y quienes se retiraron?")

    grupo_si = dff[dff["Attrition"] == "Yes"]["MonthlyIncome"]
    grupo_no = dff[dff["Attrition"] == "No"]["MonthlyIncome"]

    if len(grupo_si) >= 2 and len(grupo_no) >= 2:

        # Aplico la prueba estadística utilizada en la Tarea 3
        t_stat, p_valor = stats.ttest_ind(
            grupo_si,
            grupo_no,
            equal_var=False
        )

        col1, col2 = st.columns(2)

        col1.metric("Ingreso promedio - Se retiró", f"{grupo_si.mean():,.2f}")
        col2.metric("Ingreso promedio - Permanece", f"{grupo_no.mean():,.2f}")

        st.divider()

        if pd.notna(t_stat) and pd.notna(p_valor):

            if p_valor < 0.05:
                st.success(
                    f"La diferencia entre los ingresos promedio de ambos grupos es de "
                    f"{abs(grupo_si.mean() - grupo_no.mean()):,.2f}. "
                    "La prueba estadística respalda que los ingresos promedio son diferentes."
                )
            else:
                st.info("No existe evidencia estadística suficiente para afirmar que los ingresos promedio son diferentes.")

            with st.expander("Consultar resultados estadísticos"):
                st.write("H₀: Los ingresos promedio de ambos grupos son iguales.")
                st.write("H₁: Los ingresos promedio de ambos grupos son diferentes.")
                st.write("Nivel de significancia: 0.05")
                st.write(f"Empleados que se retiraron: {len(grupo_si)}")
                st.write(f"Empleados que permanecen: {len(grupo_no)}")
                st.write(f"Estadístico t: {t_stat:.4f}")
                st.write(f"Valor p: {p_valor:.4e}")

                if p_valor < 0.05:
                    st.write("Decisión: Se rechaza la hipótesis nula.")
                else:
                    st.write("Decisión: No se rechaza la hipótesis nula.")

            st.caption("La diferencia estadística no implica que el ingreso sea la causa de la rotación del personal.")

        else:
            st.warning("No fue posible calcular un resultado estadístico válido.")

    else:
        st.warning("Los filtros seleccionados no permiten realizar la prueba. Se requieren al menos dos empleados en cada grupo.")

with tab4:  # Presento los hallazgos del análisis general
    st.subheader("Hallazgos y recomendaciones")

    st.info("Los hallazgos y gráficos de esta sección corresponden al dataset completo de 1.470 empleados. Los filtros no modifican estos resultados.")

    texto, graficos = st.columns([3, 2])

    with texto:
        st.markdown("""
#### ¿Qué analicé?

Analicé las características laborales, demográficas y salariales de 1.470 empleados del dataset IBM HR Analytics, con el propósito de identificar patrones asociados con la rotación del personal.

#### ¿Qué encontré?

El 16,12 % de los empleados se retiró de la organización. El ingreso mensual promedio de este grupo fue de 4.787,09, mientras que el de los empleados que permanecieron fue de 6.832,74. La prueba t de Welch permitió identificar una diferencia estadísticamente significativa entre ambos grupos.

También se observó una mayor proporción de rotación entre los empleados que realizan horas extras en los tres departamentos.

#### ¿Qué significa?

Los resultados muestran que los empleados con niveles de cargo superiores tienden a registrar mayores ingresos mensuales. Esta relación permite reconocer un patrón en la distribución salarial de la organización, el cual puede servir como punto de partida para revisar su estructura de compensación.

Aunque la relación entre ambas variables es fuerte, no es posible determinar únicamente con este resultado si la distribución salarial es equitativa o si el nivel del cargo es el único factor asociado con las diferencias de ingresos. Por esta razón, sería pertinente complementar el análisis con otras características laborales antes de tomar decisiones relacionadas con la compensación del personal.

#### ¿Qué se recomendaría?

Se recomienda revisar las condiciones salariales, las oportunidades de crecimiento profesional y la distribución de las cargas laborales, prestando especial atención a los empleados que realizan horas extras.

Estos resultados pueden orientar el diseño de estrategias de retención del personal. Sin embargo, es necesario profundizar en los factores asociados con la rotación antes de implementar medidas específicas, dado que las relaciones identificadas no demuestran causalidad.
        """)

    with graficos:  # Presento los resultados del dataset completo
        fig5 = grafico_cargo_ingreso(df)
        st.pyplot(fig5)
        plt.close(fig5)

        st.caption("Coeficiente de correlación de Pearson: 0.9503.")

        fig6 = grafico_rotacion_horas_extra(df)
        st.pyplot(fig6)
        plt.close(fig6)

        st.caption("La rotación es mayor entre quienes realizan horas extras en los tres departamentos.")

# Identifico la fuente de los datos
st.divider()
st.caption("Fuente: IBM HR Analytics Employee Attrition & Performance.")
st.caption("Dataset ficticio de carácter educativo. Los resultados no corresponden a una organización real.")