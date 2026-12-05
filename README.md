\# 🌍 Análisis de la esperanza de vida en el mundo



\*\*Dashboard interactivo – Life Expectancy (WHO)\*\*



\## 1. Descripción del proyecto



Este proyecto presenta un análisis exploratorio de datos sobre la esperanza de vida en diferentes países del mundo durante el periodo 2000-2015. Se utiliza el conjunto de datos \*Life Expectancy (WHO)\*, que contiene indicadores relacionados con la salud, la educación, la economía y las condiciones de desarrollo de los países.



El propósito es transformar los resultados del análisis exploratorio realizado en la Tarea 3 en un dashboard interactivo desarrollado con Python y Streamlit. La herramienta permite consultar información, aplicar filtros y explorar visualmente las relaciones entre los indicadores, facilitando la comprensión de los resultados para personas que no tienen conocimientos especializados en análisis de datos.



\## 2. Dataset utilizado



\- \*\*Nombre:\*\* Life Expectancy Data (WHO).

\- \*\*Fuente:\*\* Kaggle.

\- \*\*Autor del dataset:\*\* Kumarajarshi.

\- \*\*Periodo analizado:\*\* 2000-2015.

\- \*\*Registros:\*\* 2.938.

\- \*\*Variables:\*\* 22.

\- \*\*Temática:\*\* Salud pública, educación y desarrollo socioeconómico.



Fuente del conjunto de datos:  

https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who



\## 3. Dashboard interactivo



El dashboard fue desarrollado utilizando Streamlit y permite:



\- Filtrar los registros según el nivel de desarrollo de los países.

\- Seleccionar rangos de esperanza de vida.

\- Consultar el número de registros, el promedio y la desviación estándar.

\- Visualizar la distribución de la esperanza de vida.

\- Explorar la relación entre escolaridad y esperanza de vida.

\- Consultar la evolución de la esperanza de vida a través del tiempo.

\- Revisar los resultados de una prueba estadística entre países desarrollados y en desarrollo.



\### Acceso al dashboard publicado



🌐 \*\*Enlace de la aplicación:\*\*



https://adiron19-dashboard-life-expectancy-app-ksvpth.streamlit.app/



\### Captura de pantalla



!\[Dashboard de esperanza de vida](images/dashboard.png)



\## 4. Principales hallazgos del análisis



1\. Se identificó una relación positiva entre los años de escolaridad y la esperanza de vida, con una correlación de 0.751975.



2\. La mortalidad adulta presenta una relación negativa con la esperanza de vida, con una correlación de -0.696359.



3\. La esperanza de vida promedio aumentó aproximadamente de 66.75 años en 2000 a 71.62 años en 2015.



4\. Se encontraron 10 valores atípicos inferiores en la esperanza de vida, con registros entre 36.3 y 44.0 años.



5\. La comparación entre países desarrollados y en desarrollo mostró diferencias en sus promedios de esperanza de vida. La prueba t de Welch encontró evidencia estadística de una diferencia entre ambos grupos.



Estos resultados representan asociaciones y diferencias observadas en los datos, pero no demuestran por sí mismos relaciones de causalidad.



\## 5. Tecnologías utilizadas



\- Python.

\- Streamlit.

\- Pandas.

\- NumPy.

\- Matplotlib.

\- Seaborn.

\- SciPy.

\- GitHub.

\- Streamlit Community Cloud.

\- Jupyter Notebook.



\## 6. Estructura del proyecto



```text

dashboard-life-expectancy/

│

├── app.py

├── Life Expectancy Data.csv

├── requirements.txt

├── README.md

│

└── images/

&#x20;   └── dashboard.png

```



\## 7. Instalación y ejecución local



Para ejecutar el proyecto en un computador se deben seguir estos pasos:



\*\*Paso 1.\*\* Clonar el repositorio:



```bash

git clone https://github.com/Adiron19/dashboard-life-expectancy.git

```



\*\*Paso 2.\*\* Ingresar a la carpeta:



```bash

cd dashboard-life-expectancy

```



\*\*Paso 3.\*\* Instalar las dependencias:



```bash

python -m pip install -r requirements.txt

```



\*\*Paso 4.\*\* Ejecutar la aplicación:



```bash

streamlit run app.py

```



\*\*Paso 5.\*\* Abrir en el navegador:



```text

http://localhost:8501

```



\## 8. Repositorio GitHub



El código fuente, el conjunto de datos y los archivos necesarios para ejecutar el proyecto están disponibles en:



https://github.com/Adiron19/dashboard-life-expectancy



\## 9. Información académica



\- \*\*Estudiante:\*\* Norida Diaz.

\- \*\*Universidad:\*\* Universidad Nacional Abierta y a Distancia (UNAD).

\- \*\*Curso:\*\* Programación para el análisis de datos.

\- \*\*Código del curso:\*\* 203008069.

\- \*\*Actividad:\*\* Tarea 4 – Comunicación de resultados mediante dashboard interactivo.

\- \*\*Grupo:\*\* 46.

\- \*\*Año:\*\* 2026.



\---



Proyecto académico desarrollado como extensión comunicativa del análisis exploratorio de datos realizado en la Tarea 3.

