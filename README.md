# Proyecto IAGenerativa - Ejercicios 1 a 4

## Descripción General

Este proyecto contiene los ejercicios del módulo de **Inteligencia Artificial Generativa**. Cada ejercicio está organizado en su propia carpeta (`ejercicio1`, `ejercicio2`, `ejercicio3`, `ejercicio4`) y cubre distintos conceptos prácticos.

---

## Contenido de los ejercicios

1. **Ejercicio 1:**  
   Explicación básica de conceptos de programación mediante IA (ejemplo tipo `NullPointerException`).

2. **Ejercicio 2:**  
   Implementación de un buscador semántico utilizando embeddings y comparación de similitud entre textos.

3. **Ejercicio 3 (RAG - Detective de Chunks):**  
   Sistema de recuperación de información sobre un PDF, analizando cómo el tamaño de los fragmentos (chunks) afecta a la calidad de las respuestas.

4. **Ejercicio 4:**  
   Desarrollo de un asistente conversacional que utiliza documentos PDF como base de conocimiento para responder preguntas.

---

## Problemas y Adaptaciones

Al trabajar con **Python 3.13**, surgieron problemas de compatibilidad con varias librerías:

Algunas librerías (`sentence-transformers`, `torch`, `langchain_google_genai`) presentan errores de compatibilidad en esta versión.  
- En los ejercicios 2 y 3, **no se pudieron usar los embeddings de HuggingFace ni Google embeddings** directamente.  
- Como solución, se usó `FakeEmbeddings` en el ejercicio 3 para poder seguir trabajando con RAG sin errores.  
- En el ejercicio 4 se mantiene el uso de embeddings reales, pero puede fallar en Python 3.13; se recomienda Python 3.10 o 3.11 para una ejecución completa.

### Problemas de Git (CRLF/LF)
Git mostró advertencias sobre finales de línea (CRLF/LF) al añadir archivos, pero esto no afecta al funcionamiento del proyecto.

---

## Ejecución de los ejercicios

### Ejercicio 1

  - cd ejercicio1
  - python ejercicio1.py

### Ejercicio 2

Debido a problemas de compatibilidad de embeddings, puede no ejecutarse correctamente en Python 3.13.
Se recomienda revisar los comentarios en el código sobre el uso de FakeEmbeddings como alternativa.
  - cd ejercicio2
  - python ejercicio2.py

### Ejercicio 3
  - cd ejercicio3
  - python ejercicio3.py
  ### Pruebas realizadas:
  - `chunk_size=100`, `chunk_overlap=0` → fragmentos muy pequeños, respuestas incompletas o fragmentadas.
  - `chunk_size=5000`, `chunk_overlap=500` → fragmentos muy grandes, mayor tiempo de respuesta y posible ruido (información irrelevante).

### Ejercicio 4 (Asistente de Normativa)
Colocar los archivos PDF en la carpeta `normativa/`.
Este ejercicio implementa un chatbot que responde preguntas utilizando información extraída de los PDFs.
  - cd ejercicio4
  - python ejercicio4.py

