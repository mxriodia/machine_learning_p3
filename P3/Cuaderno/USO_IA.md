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
| Gemini | Proponer ideas de diseño y mejoras para el árbol regresor propio (`Arbol_latencias`, inspirado en M5: modelos `Ridge` locales en las hojas con selección SVD-LOO, divisiones `linear_loo`, agregación por mediana y ponderación por MAD de las 5 ejecuciones repetidas, poda `ccp_alpha` y suavizado selectivo) e ingeniería de características físicas del almacenamiento | Ejercicio 5(a) y 5(b), clase `Arbol_latencias` y función `construir_features` | Superó todas las pruebas de `comprobar_estimador` (`TODO CORRECTO`), reprodujo exactamente a `DecisionTreeRegressor` al desactivar las modificaciones y redujo el `MAE_log` medio en validación cruzada agrupada (`GroupKFold`) de `0.1695` a `0.0625` |
| Gemini | Ayudar a estructurar y generar el código de visualización de la búsqueda de hiperparámetros por fases, las curvas de comparación frente al árbol base CART y las tablas resumen de resultados | Ejercicio 5(c), celdas de código de búsqueda y gráficas comparativas (`df_busqueda`, `df_base`, `comparativa_5c`) | Se ejecutaron las celdas verificando que las gráficas coincidieran con los valores de `df_busqueda` y `comparativa_5c`, sin solapamientos en etiquetas ni errores de dimensiones |
| ChatGPT | Ayudar a redactar y estructurar en limpio las explicaciones teóricas, justificaciones de diseño e interpretación de resultados en celdas Markdown | Ejercicio 5(a), 5(b) y 5(c) (celdas Markdown de diseño, verificación y análisis de hiperparámetros) | Se revisó manualmente cada apartado comprobando que la terminología, las fórmulas en LaTeX y los hiperparámetros y métricas citados coincidieran exactamente con el código y las tablas ejecutadas |

## Lo que sigue siendo vuestro

El grupo es **plenamente responsable** de que todo lo entregado sea correcto: cada resultado,
el código, la interpretación, las referencias y la reproducibilidad del cuaderno. También de
**entender todo lo que entrega**.

Hay dos límites que no se negocian:

* **No se permite ninguna ayuda de IA generativa durante las preguntas individuales.**
* Si vuestra propia explicación de vuestro trabajo contradice esta declaración, el asunto es de
  **integridad académica**, no de calificación.

Las normas de integridad académica de la universidad se siguen aplicando en su totalidad.
