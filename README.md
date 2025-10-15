# Proyecto de Machine Learning para Cobranzas – Biznescob

Este proyecto implementa un flujo **MLOps** completo para la predicción de pagos en cartera castigada y activa de **MiBanco**.  
Se utiliza **MLflow** para el versionado de experimentos/modelos y **Papermill** para la orquestación automática de notebooks.  

---

## 📂 Estructura del Proyecto

```
ml_proyecto_biznescob/
│── conf/                 # Configuración (base.yml, credenciales en .env)
│── notebooks/            # Notebooks ejecutables en cada paso
│    ├── 01_ingesta.ipynb
│    ├── 02_preparacion.ipynb
│    ├── 03_entrenamiento.ipynb
│    ├── 04_scoring.ipynb
│── src/                  # Funciones utilitarias (utils.py, pipelines, etc.)
│── data_versionada/      # Versionado de datasets y outputs intermedios
│── Orquestador.py        # Script de ejecución automática (Papermill)
│── requirements.txt      # Dependencias del proyecto
│── README.md             # Este archivo
```

---

## 🚀 Flujo del Proyecto

1. **Ingesta de datos**  
   - Lectura desde SQL Server (vistas históricas de entrenamiento y features).  
   - Exclusión automática del periodo actual.  

2. **Preparación y limpieza**  
   - Imputación de valores nulos.  
   - Codificación OneHot de variables categóricas.  
   - Escalado de variables numéricas.  

3. **Entrenamiento de modelos**  
   - Modelos candidatos: Logistic Regression, Random Forest, XGBoost, LightGBM.  
   - Registro de métricas (AUC, F1, precisión, recall) en MLflow.  
   - Selección del mejor modelo y registro en el **Model Registry**.  

4. **Scoring**  
   - Carga del modelo en **Production** desde MLflow.  
   - Generación de score para la cartera vigente.  
   - Exportación de resultados con segmentación (clusters, top 10-20-30).  

5. **Orquestación**  
   - Uso de **Papermill** para ejecutar los notebooks automáticamente.  
   - Intervalo configurable (ejemplo: cada 5 min).  
   - Logs visibles en consola para trazabilidad.  

---

## ⚙️ Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/usuario/ml_proyecto_biznescob.git
cd ml_proyecto_biznescob
```

### 2. Crear entorno virtual
```bash
python -m venv mlopsCruzHardy
source mlopsCruzHardy/bin/activate   # Linux/Mac
mlopsCruzHardy\Scripts\activate      # Windows
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno
En el archivo `.env`:
```
APP_MSSQL_ODBC="Driver={ODBC Driver 18 for SQL Server};Server=xxx;Database=xxx;UID=xxx;PWD=xxx;Encrypt=no;TrustServerCertificate=yes;"
MLFLOW_TRACKING_URI=http://127.0.0.1:5000
```

---

## ▶️ Ejecución

### Manual
Puedes ejecutar cada notebook de manera independiente en Jupyter.  

### Automática (Orquestación con Papermill)
```bash
python Orquestador.py
```

Esto ejecutará en ciclo los notebooks `01` a `04` con el intervalo definido en el script.

---

## 📊 Resultados

- **Mejor modelo**: LightGBM con AUC ~0.95.  
- **Segmentación de clientes**:  
  - Cluster 1 – Intensivo  
  - Cluster 2 – Alto  
  - Cluster 3 – Medio  
  - Cluster 4 – Digital  
- **Output**: archivo scoring con top 10%, 20% y 30% de clientes priorizados.  

---

## 👥 Autores

- Hardy Cruz (Data Analyst – Biznescob)  
- Proyecto académico de **MLOps aplicado a Cobranzas**
