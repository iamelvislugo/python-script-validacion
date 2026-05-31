# Script Automatizado de Auditoría, Limpieza y Validación de Datos Estructurados

## 📌 Descripción del Proyecto
Desarrollo de una solución automatizada en Python diseñada para la auditoría higiénica, limpieza y detección temprana de anomalías en registros de datos estructurados. El script actúa como una capa de validación intermedia para identificar discrepancias de longitud, presencia de caracteres inválidos o corrupción de formato antes de que los datos sean procesados por sistemas internos.

El proyecto incorpora un módulo analítico que calcula de forma automatizada las métricas de calidad por lote analizado, facilitando la identificación visual de registros corruptos.

## 🛠️ Tecnologías Utilizadas
* **Lenguaje:** Python 3.x
* **Librerías Core:** Estándar de procesamiento de datos y validación de texto (Manejo de strings, RegEx / Expresiones Regulares).
* **Formato de Entrada:** Archivos estructurados (`.csv`, `.txt`, registros tabulares).

## 📐 Características Técnicas y Componentes
* **Motor de Sanitización:** Implementación de patrones algorítmicos para la detección y filtrado de caracteres inválidos o strings mal formateados.
* **Validación Estadstica de Atributos:** Control de consistencia basado en reglas de longitud estricta, previniendo errores de truncado en el almacenamiento posterior.
* **Módulo de Analíticas e Indicadores:** Automatización de un bloque lógico encargado de computar el porcentaje de éxito frente a registros totales, generando un reporte resumido del estado de integridad del lote analizado.

## 📂 Flujo de Ejecución Local
1. **`main.py`:** Archivo principal que contiene la lógica central de parsing, las reglas de negocio para la limpieza y la consola de métricas.
2. **`data/registros_muestra.csv`:** Set de datos estructurado utilizado como entorno de pruebas para la simulación del análisis por lotes.