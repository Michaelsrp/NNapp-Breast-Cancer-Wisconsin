# Proyecto de Red Neuronal - Breast Cancer Wisconsin

## Instalación del entorno virtual

### Crear el entorno virtual

> python -m venv .venv

### Activar el entorno virtual en Windows

> .\.venv\Scripts\activate

### Activar el entorno virtual en Linux

> source .venv/bin/activate

### Instalar las dependencias

> pip install -r requirements.txt

---

## Ejecución del proyecto

### Backend (FastAPI)

Abrir una terminal y ejecutar:

> uvicorn app.main:app --reload --port 8000

### Frontend (Streamlit)

Abrir una segunda terminal y ejecutar:

> streamlit run ui/app.py

---

## Dataset utilizado

Este proyecto fue adaptado para trabajar con el dataset **Breast Cancer Wisconsin** proporcionado por Scikit-Learn.

Fuente oficial:

https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html

---

## Descripción del dataset

- Total de registros: **569**
- Variables de entrada: **30**
- Variable objetivo: **target**
- Tipo de problema: **Clasificación binaria**

### Clases

- **0 = Malignant (Tumor maligno)**
- **1 = Benign (Tumor benigno)**

---

## Arquitectura de la red neuronal

### Entrada

- 30 características de entrada.

### Capas ocultas

- Dense(64, activation="relu")
- Dense(32, activation="relu")
- Dense(16, activation="relu")

### Capa de salida

- Dense(1, activation="sigmoid")

---

## Función de pérdida

- binary_crossentropy

La función de pérdida fue modificada para adaptarse a un problema de clasificación binaria.

---

## Optimizador

- Adam

---

## Métrica utilizada

- accuracy

---

## Entrenamiento

El modelo recibe como entrada un archivo CSV que contiene:

- 30 variables predictoras.
- 1 columna objetivo llamada **target**.

Durante el entrenamiento:

1. Se cargan los datos.
2. Se separan las características y la variable objetivo.
3. Se construye la red neuronal.
4. Se entrena el modelo.
5. Se guarda el modelo entrenado.

Modelo generado:

```text
models/saved/tf_tabular.keras
```

---

## Integrantes

- Michael Sneyder Rodriguez Peña