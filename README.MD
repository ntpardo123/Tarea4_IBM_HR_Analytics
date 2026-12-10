# Análisis de la rotación del personal | IBM HR Analytics

## Descripción del proyecto

El proyecto se desarrolla en el marco de la Tarea 4 del curso Programación para el análisis de datos de la Universidad Nacional Abierta y a Distancia (UNAD). Su propósito es comunicar los resultados del análisis exploratorio de datos mediante un dashboard interactivo desarrollado en Python con Streamlit.

Se utiliza el dataset IBM HR Analytics Employee Attrition & Performance, el cual contiene información de 1.470 empleados y 35 variables asociadas a características demográficas, condiciones laborales, estructura salarial y trayectoria profesional. A partir de estas variables se busca identificar patrones asociados a la rotación del personal y facilitar la interpretación de los resultados para una audiencia no técnica.

## Dashboard interactivo

[Acceder al dashboard en Streamlit](https://tarea4ibmhranalytics-uymorhbvc3h4yduvknqkwl.streamlit.app)

![Visualización del dashboard](dashboard.png.png)

El dashboard permite filtrar la información por departamento y rango de edad. Cuenta con cuatro secciones destinadas a la exploración de datos, visualizaciones, validación estadística y presentación de hallazgos.

## Principales hallazgos

- El 16,12 % de los empleados registrados en el dataset se retiró de la organización.
- El ingreso mensual promedio de los empleados que se retiraron fue un 29,94 % inferior al de quienes permanecieron.
- Se identificó una relación positiva entre el nivel del cargo y el ingreso mensual, con un coeficiente de correlación de 0,9503.
- Los empleados que realizan horas extras presentan una mayor proporción de rotación en los tres departamentos.

Las relaciones identificadas permiten reconocer aspectos sobre los cuales se podría profundizar en futuros análisis, sin establecer relaciones directas de causa y efecto.

## Herramientas utilizadas

- Python
- Streamlit
- Pandas
- Matplotlib
- Seaborn
- SciPy

## Ejecución local

1. Descargar los archivos del repositorio.
2. Abrir una terminal desde la carpeta del proyecto.
3. Instalar las librerías necesarias:

```bash
pip install -r requirements.txt
```

4. Ejecutar la aplicación:

```bash
streamlit run app.py
```

## Fuente de los datos

IBM HR Analytics Employee Attrition & Performance.

https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset

El dataset es de carácter ficticio y fue desarrollado con fines educativos.

## Información académica

- Estudiante: Nicolás Trujillo Pardo
- Programa: Especialización en Ciencia de Datos y Analítica
- Curso: Programación para el análisis de datos
- Universidad Nacional Abierta y a Distancia (UNAD)
- Actividad: Tarea 4
- Fecha: 09 Diciembre de 2026
