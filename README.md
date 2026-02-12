# proyecto_PYTHONforDATA
Proyecto: DataProject: Proyecto EDA con Python
# 📊 Proyecto EDA – Campañas de marketing bancario

EN PRIMER LUGAR:
## 🎯 Objetivo del proyecto
El objetivo de este proyecto es realizar un Análisis Exploratorio de Datos (EDA) utilizando Python y Pandas sobre un conjunto de datos de campañas de marketing de un banco.
La idea es explorar la información, limpiarla y obtener conclusiones que ayuden a entender mejor el comportamiento de los clientes.

EN SEGUNDO LUGAR:
## 📁 Datos utilizados
Se han utilizado dos fuentes de datos:

  1️⃣ bank-additional.csv
Información sobre campañas de llamadas telefónicas a clientes para ofrecer depósitos bancarios.
Incluye datos como:
- Edad
- Trabajo
- Estado civil
- Préstamos
- Número de contactos
- Resultado de campañas
- Si el cliente aceptó el producto

  2️⃣ customer-details.xlsx
Información demográfica de clientes:
- Ingresos
- Niños y adolescentes en casa
- Fecha de alta como cliente
- Visitas web mensuales

EN TERCER LUGAR:
## 🧹 Limpieza de datos
Antes de analizar, se prepararon los datos:
✔ Conversión de fechas a formato fecha  
✔ Eliminación de registros duplicados  
✔ Unión de las hojas del Excel en un solo dataset  
Esto es importante porque datos sucios pueden dar conclusiones incorrectas.

## 📈 Análisis realizado
Se hicieron análisis básicos para entender los datos:
- Estadísticos descriptivos (media, desviación, etc.)  
- Distribución de edades  
- Número de clientes que aceptaron el depósito  
- Comparación de edad según aceptación del producto  

## 📊 Visualizaciones
Se crearon gráficos para ver mejor los patrones:
📌 Histograma de edades  
📌 Gráfico de clientes que aceptan/no aceptan  
📌 Heatmap de correlaciones entre variables numéricas  
Los gráficos ayudan a entender tendencias de forma visual.

EN CUARTO LUGAR:
## 🧠 Conclusiones generales
- No todos los clientes aceptan el depósito, hay diferencias claras  
- La edad muestra cierta variabilidad entre grupos  
- Algunas variables económicas parecen estar relacionadas  
Este análisis permite tener una primera visión del comportamiento de los clientes.

## ▶️ Cómo ejecutar el proyecto
1. Ejecutar limpieza: python scripts/01_cleaning.py
2. Ejecutar análisi: python scripts/02_eda.py


EN QUINTO LUGAR:
Este proyecto me ha ayudado a practicar:
- Limpieza de datos con pandas  
- Análisis exploratorio  
- Visualización de datos  
- Organización de un proyecto de datos  
También me ha servido para entender la importancia de preparar bien los datos antes de analizarlos.
