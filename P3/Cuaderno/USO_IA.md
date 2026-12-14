# Declaración de uso de IA — Práctica 3

**Grupo:** *4* · **Integrantes:** *Carlos Chapman Peña*, *Miguel Ángel Gordillo Masero*, *María Xiaolan Ríos Díaz*, *Pablo Sola Díaz*
**Fecha:** *13/12/2026*

---

## Para qué sirve este fichero

En esta asignatura el uso de IA generativa está **permitido, con declaración**, y este fichero es
esa declaración. Es un **entregable de la Práctica 3**: si falta o está vacío, resta puntos.

Rellenarlo con sinceridad no os cuesta nada. Lo que se evalúa es vuestra comprensión, y se os
preguntará por vuestro propio cuaderno.

## Qué hay que escribir

Para la Práctica 3, indicad:

* **la herramienta o el servicio**, con su nombre: «un LLM» no es una declaración;
* **el propósito**, por ejemplo ideas, explicaciones, depuración, sugerencias de código o
  revisión de redacción;
* **los ficheros o secciones afectados**, con precisión: «Ejercicio 4(b), el método `predict`
  de nuestro árbol», no «parte del código»;
* **cómo comprobasteis el resultado**. Esta es la parte que más importa: decid qué hicisteis
  para aseguraros de que era correcto.

**No hace falta adjuntar conversaciones completas ni registros de instrucciones.**

**Si no usasteis IA generativa, basta una frase que lo diga.** En ese caso, borrad la tabla y
escribid esa frase.

## Declaración

| Herramienta o servicio | Propósito | Ficheros o secciones afectados | Cómo se comprobó el resultado |
|---|---|---|---|
| Gemini | Proponer ideas de diseño y mejoras para el árbol regresor propio (`Arbol_latencias`, inspirado en M5 (quinlan, 1992; wang y witten, 1997): modelos `Ridge` locales en las hojas con selección SVD-LOO, divisiones `linear_loo`, agregación por mediana y ponderación por MAD de las 5 ejecuciones repetidas, poda `ccp_alpha` y suavizado selectivo) e ingeniería de características físicas del almacenamiento | Ejercicio 5(a) y 5(b), clase `Arbol_latencias` y función `construir_features` | Superó todas las pruebas de `comprobar_estimador` (`TODO CORRECTO`), reprodujo exactamente a `DecisionTreeRegressor` al desactivar las modificaciones y redujo el `MAE_log` medio en validación cruzada agrupada (`GroupKFold`) de `0.1695` a `0.0625` |
| Gemini | Ayudar a estructurar y generar el código de visualización de la búsqueda de hiperparámetros por fases, las curvas de comparación frente al árbol base CART y las tablas resumen de resultados | Ejercicio 5(c), celdas de código de búsqueda y gráficas comparativas (`df_busqueda`, `df_base`, `comparativa_5c`) | Se ejecutaron las celdas verificando que las gráficas coincidieran con los valores de `df_busqueda` y `comparativa_5c`, sin solapamientos en etiquetas ni errores de dimensiones |
| ChatGPT | Ayudar a redactar y estructurar en limpio las explicaciones teóricas, justificaciones de diseño e interpretación de resultados en celdas Markdown | Ejercicio 5(a), 5(b) y 5(c) (celdas Markdown de diseño, verificación y análisis de hiperparámetros) | Se revisó manualmente cada apartado comprobando que la terminología, las fórmulas en LaTeX y los hiperparámetros y métricas citados coincidieran exactamente con el código y las tablas ejecutadas |
| Claude (Anthropic), chat con investigación | Investigación de opciones para el árbol propio y su modificación: pesos por clase en la impureza, poda (coste-complejidad y pesimista de C4.5), razón de ganancia, divisiones de nominales en subconjuntos, modelos en las hojas y otras medidas de impureza; funcionamiento interno de `DecisionTreeClassifier` (umbrales, reglas de parada, desempates, `float32`) para poder replicarlo; características derivadas habituales en detección de intrusiones por flujos (tamaño medio de paquete). | Ejercicio 4(a) (opciones consideradas, elección de la modificación y de las columnas de bytes por paquete) y 4(c). | Contrastamos las ideas con el temario y el enunciado. La elección la hicimos a partir de las salidas del Ejercicio 3 (F1 por clase, confusión de `mitm` y efecto de la poda), y cada idea la medimos con nuestro protocolo antes de quedarnos con ella. Descartamos con datos las que no aportaban (transformación logarítmica, entropía, codificación ordinal y tamaños de hoja mayores). |
| Claude (Anthropic), chat | Propuesta y mejora de código: clase `ArbolClasificador` (búsqueda vectorizada del mejor corte, crecimiento con pila y pesos por clase con $\gamma$); celdas de verificación frente a scikit-learn (`primera_diferencia` y `hojas_sin_nodos_puros`); caso particular con $\gamma = 0$; validación de $\gamma$ con y sin bytes por paquete; análisis por clase (`evaluar_por_clase`); comparación con los árboles del Ejercicio 3; y línea del modelo de ciberseguridad en la celda final. | Ejercicios 4(b), 4(c) y la celda final (`modelo_final_ciber`). | `comprobar_estimador` devuelve «TODO CORRECTO». Con $\gamma = 0$ el árbol coincide nodo a nodo con el árbol sin modificar. Frente a `DecisionTreeClassifier` (y con $\gamma = 1$ frente a `class_weight="balanced"`), todas las diferencias son empates entre cortes igual de buenos. Ejecutamos el cuaderno completo de arriba abajo y comprobamos que `envio_ciber.csv` se reproduce igual. |
| Claude (Anthropic), chat | Revisión y mejora de la redacción, la estructura y el formato de los Markdown del Ejercicio 4, siguiendo la forma de la parte de ciberseguridad de la Práctica 2, y coherencia de las explicaciones con las salidas del Ejercicio 3. | Markdown de los Ejercicios 4(a) a 4(d). | Comprobamos cada cifra de los Markdown con la salida de su celda y reescribimos con nuestras palabras lo que no se ajustaba a lo que queríamos explicar. |
| Claude (Anthropic), chat | Recuperación del Ejercicio 4 tras un conflicto al combinar versiones del cuaderno, en el que se habían perdido sus celdas, e interpretación de la puntuación pública de Kaggle frente a la validación. | Ejercicio 4 completo y 4(d). | Comparamos el cuaderno sección por sección con la versión anterior (Ejercicios 1, 2, 3 y 5 sin cambios) y volvimos a ejecutarlo completo. |
| ChatGPT (OpenAI) | Revisión general, como tercera opinión, del trabajo del Ejercicio 4: coherencia entre explicaciones, código y conclusiones. | Ejercicios 4(a) a 4(d). | Contrastamos sus sugerencias con las salidas del cuaderno y solo aplicamos las que podíamos justificar con ellas. |
| Claude (Anthropic), chat | Depurar el código de los Ejercicios 2 y 3(a, b): pipelines, validación cruzada, regla de elección de hiperparámetros | Ejercicio 2 (a, b, c) y Ejercicio 3 (a, b): Sugerencias de código | Ejecutamos el cuaderno de arriba abajo con nuestros datos y corregimos los errores que salieron; revisamos el código antes de usarlo; aplicamos la regla de elección a mano sobre las tablas |
| Claude (Anthropic), chat | Ayuda con los borradores de los análisis a partir de las salidas que le pasamos | Celdas Markdown de los Ejercicios 2 y 3(a, b) | Contrastamos cada cifra con la salida de su celda; corregimos lo que no coincidía y completamos los huecos con nuestros resultados |
| Claude (Anthropic), chat | Consultas puntuales de conceptos (escalado en la regresión logística, poda de árboles, comportamiento numérico de scikit-learn) | Texto de los apartados 2(a) y 3(a) | Contrastamos con los apuntes y la documentación de scikit-learn |
| Gemini | Ayuda para recuperar y ordenar los nombres de las características tras `ColumnTransformer` y `PolynomialFeatures` (`get_feature_names_out`, `base_cols` y `feat_names`) | Ejercicio 1(c) (extracción de nombres de variables del modelo de latencia) | Ejecutando el código en el cuaderno y comprobando que la longitud y el orden de `feat_names` coincidían con las columnas de entrada del estimador de `Ridge` y con los coeficientes extraídos |

## Lo que sigue siendo vuestro

El grupo es **plenamente responsable** de que todo lo entregado sea correcto: cada resultado,
el código, la interpretación, las referencias y la reproducibilidad del cuaderno. También de
**entender todo lo que entrega**.

Hay dos límites que no se negocian:

* **No se permite ninguna ayuda de IA generativa durante las preguntas individuales.**
* Si vuestra propia explicación de vuestro trabajo contradice esta declaración, el asunto es de
  **integridad académica**, no de calificación.

Las normas de integridad académica de la universidad se siguen aplicando en su totalidad.
