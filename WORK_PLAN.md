# Plan de trabajo del grupo, 2026/27

Etapas del proyecto para el grupo que lo desarrolla durante el curso 2026/27: la semana prevista y lo que pide cada etapa cuando se abre. Las semanas son orientativas, no fechas límite. El trabajo de cada semana también se presenta en la sesión correspondiente y en la publicación posterior del foro.

## Cómo trabajar en cada etapa

1. Sincroniza tu fork con la última versión del repositorio para partir de la solución de la etapa anterior ([instrucciones](https://github.com/avidaldo/ai/blob/main/pia/setup/git_github.md#keeping-your-fork-up-to-date)).
2. Crea una rama para la etapa, por ejemplo `step-2`, y trabaja en ella. Así, la rama `main` de tu fork sigue siendo una copia de este repositorio.
3. Si quieres recibir comentarios, abre un pull request desde esa rama con solo los archivos de esa etapa ([instrucciones](https://github.com/avidaldo/ai/blob/main/pia/setup/git_github.md#contributing-with-a-pull-request)). En la descripción indica qué etapa resuelve y qué dudas tienes. Las traducciones, los apuntes y otros archivos propios se quedan en tu fork. El pull request es voluntario y sirve para recibir comentarios.

## Primer trimestre

| Semana | Etapa | Estado |
| --- | --- | --- |
| 23 nov.–6 dic. | 1 · Un primer modelo | Resuelta en [`00b_a_first_model.ipynb`](00b_a_first_model.ipynb) |
| 7–13 dic. | 2 · Otros modelos | [Abierta](#etapa-2--otros-modelos) |
| 7–13 dic. | 3 · Elegir sin usar el conjunto de prueba | [Abierta](#etapa-3--elegir-sin-usar-el-conjunto-de-prueba) |
| 14–20 dic. | 4 · Búsqueda de hiperparámetros | Se abre el lunes 14 de diciembre |
| 14 dic.–7 ene. | 5 · División temporal | Se abre el lunes 14 de diciembre y continúa durante las vacaciones de Navidad |

Las etapas 2 y 3 se publican antes de su semana para que puedas empezar a trabajarlas. Sus soluciones se publican el lunes 14 de diciembre; las de las etapas 4 y 5, el viernes 8 de enero. Después de la etapa 5 no habrá nuevas etapas hasta febrero.

## Etapa 2 · Otros modelos

### Por qué

El primer modelo probó dos algoritmos con sus parámetros predeterminados. Otras familias de modelos y otros ajustes pueden valorar mejor las viviendas. Antes de cambiar nada más, averigua hasta dónde pueden llegar los modelos por sí solos con las mismas cuatro columnas.

### Punto de partida

- Tu [`00b_a_first_model.ipynb`](00b_a_first_model.ipynb) o la solución que acompaña a esta etapa.
- Los mismos anuncios, columnas y conjunto de prueba del primer modelo: anuncios de Madrid, excluido el que está a 415 km del centro; `built_area_m2`, `bedrooms`, `bathrooms` y `dist_city_centre_km`; `train_test_split(test_size=0.2, random_state=42)`.

### Qué preparar

Un notebook, `01_other_models.ipynb`, que:

- añada un modelo de referencia que tenga en cuenta la superficie: mediana del precio por metro cuadrado de los anuncios de entrenamiento, multiplicada por la superficie de cada vivienda;
- pruebe árboles de decisión con profundidad limitada, k vecinos más cercanos (con las variables escaladas dentro de un pipeline), bosques aleatorios y gradient boosting con XGBoost, cada uno con algunos valores de sus parámetros principales;
- mida cada modelo mediante el error absoluto medio (MAE) en los conjuntos de entrenamiento y prueba;
- termine con una tabla que compare el mejor ajuste de cada familia con los dos modelos del primer ejercicio y el modelo de referencia.

Añade a `requirements.txt` las bibliotecas que uses y que todavía no estén incluidas, como XGBoost.

### Se considera terminada cuando

- [ ] El notebook se ejecuta de principio a fin con la tabla que genera `build_dataset.py`.
- [ ] Todos los modelos se evalúan con el mismo conjunto de prueba que el primer modelo.
- [ ] Para cada familia, una tabla muestra los errores de entrenamiento y prueba de cada ajuste, y el texto explica qué cambia al aumentar el valor del parámetro.
- [ ] La última tabla compara el mejor ajuste de cada familia con los dos modelos del primer ejercicio y el modelo de referencia.

### Material de estudio previo

[Aprendizaje supervisado](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/README.md), notebooks 5 a 7 y 9: [bosques aleatorios](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/tree-based/random_forests.ipynb), [gradient boosting](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/tree-based/gradient_boosting.ipynb), [XGBoost](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/tree-based/xgboost.ipynb) y [k vecinos más cercanos](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/neighbours/knn.ipynb).

### Pull request voluntario para recibir comentarios

Créalo desde una rama propia, por ejemplo `step-2`, e incluye solo `01_other_models.ipynb` y `requirements.txt` si lo has modificado. En la descripción indica que resuelve la etapa 2 y qué dudas tienes.

## Etapa 3 · Elegir sin usar el conjunto de prueba

### Por qué

En la etapa 2 se eligió el mejor ajuste de cada familia y el mejor modelo en conjunto usando los errores del conjunto de prueba. Ese conjunto sirve para estimar cómo funcionará el modelo elegido con viviendas que nunca ha visto. Si se usa para elegir, ¿sigue siendo fiable esa cifra? ¿De qué otra forma se puede elegir un modelo?

### Punto de partida

- Tu notebook de la etapa 2. La solución se publicará el lunes 14 de diciembre; para esta etapa bastan tus propios ajustes y sus errores.
- Los mismos anuncios, columnas y conjunto de prueba que en el primer modelo.

### Qué preparar

Un notebook, `02_choosing_without_the_test_set.ipynb`, que:

- mida cómo cambia el error del modelo ganador cuando se elige usando el conjunto de prueba. Una opción es dividirlo al azar en dos partes, elegir con una y medir el ganador con la otra, usando varios tamaños de muestra;
- elija entre aproximadamente doce ajustes de la etapa 2: primero con un conjunto de validación separado de los anuncios de entrenamiento y después con validación cruzada de cinco particiones sobre esos anuncios;
- informe del error medio de validación cruzada de cada ajuste y de cuánto varía entre particiones, y señale qué diferencias entre ajustes superan esa variación;
- ajuste el modelo elegido con todos los anuncios de entrenamiento y lo evalúe una sola vez en el conjunto de prueba.

### Se considera terminada cuando

- [ ] El conjunto de prueba se usa una sola vez, al final, para evaluar el ajuste elegido, además del análisis que mide el efecto de elegir usando ese conjunto.
- [ ] El texto describe, basándose en una medición, cómo cambió la selección en el conjunto de prueba las cifras de la etapa 2.
- [ ] La tabla de validación cruzada muestra el error medio y su variación para cada ajuste, y el texto indica qué diferencias respalda esa variación.
- [ ] El notebook se ejecuta de principio a fin.

### Material de estudio previo

[Aprendizaje supervisado](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/README.md), notebooks 11 y 14: [validación y selección de modelos](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/ml-fundamentals/validation_and_model_selection.ipynb) y [validación cruzada y búsqueda de hiperparámetros](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/ml-fundamentals/cross_validation_and_search.ipynb), apartado sobre validación cruzada.

### Pull request voluntario para recibir comentarios

Créalo desde una rama propia, por ejemplo `step-3`, e incluye solo `02_choosing_without_the_test_set.ipynb`. En la descripción indica que resuelve la etapa 3 y qué dudas tienes.
