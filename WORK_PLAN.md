# Plan de trabajo, grupo 2026/27

Los pasos de este proyecto para el grupo que lo construye durante el curso 2026/27: la semana de cada paso y qué pide cada uno cuando se abre. Las semanas son estimaciones, no plazos. El trabajo de cada semana también se presenta en la sesión semanal y en el mensaje del foro posterior.

## Cómo trabajar en un paso

1. Trae la última versión de este repositorio a tu fork, para partir de la solución del paso anterior ([cómo](https://github.com/avidaldo/ai/blob/main/pia/setup/git_github.md#keeping-your-fork-up-to-date)). Si el paso que haces ya está resuelto, su archivo contiene la solución: escribe tu propia versión en su lugar, porque los comentarios son sobre tu trabajo.
2. Crea una rama para el paso, como `step-2`, y trabaja en ella. Así el `main` de tu fork sigue siendo una copia de este repositorio.
3. Si quieres recibir comentarios, abre una pull request desde esa rama solo con los archivos de ese paso ([cómo](https://github.com/avidaldo/ai/blob/main/pia/setup/git_github.md#contributing-with-a-pull-request)). Su descripción dice a qué paso responde y de qué no estás seguro. Las traducciones, los apuntes y otros archivos propios se quedan en tu fork. La pull request es voluntaria, y recibe comentarios.

## Primer trimestre

| Semana | Paso | Estado |
| --- | --- | --- |
| 23 nov – 6 dic | 1 · Un primer modelo | Resuelto en [`00b_a_first_model.ipynb`](00b_a_first_model.ipynb) |
| 7–13 dic | 2 · Otros modelos | [Abierto](#paso-2--otros-modelos), resuelto en [`01_other_models.ipynb`](01_other_models.ipynb) |
| 7–13 dic | 3 · Elegir sin el conjunto de prueba | [Abierto](#paso-3--elegir-sin-el-conjunto-de-prueba), resuelto en [`02_choosing_without_the_test_set.ipynb`](02_choosing_without_the_test_set.ipynb) |
| 28 dic – 14 ene | 4 · Buscar hiperparámetros | [Abierto](#paso-4--buscar-hiperparámetros) |
| 28 dic – 14 ene | 5 · Dividir por tiempo | [Abierto](#paso-5--dividir-por-tiempo) |

Los pasos 2 y 3 se publicaron antes de su semana, y sus soluciones están en el repositorio. El paso 3 ha cambiado desde que se publicó, tanto su enunciado como su solución: el efecto de elegir se mide ahora en el conjunto de validación, para que el de prueba se use una sola vez, al final; los ajustes más cercanos se comparan pliegue a pliegue; y el mejor modelo del paso 2 está entre los candidatos. Un notebook que responda a la primera versión sigue siendo válido. Los pasos 4 y 5 se abren a la vez, y sus soluciones llegan el viernes 15 de enero. Después del paso 5 no hay pasos nuevos hasta febrero.

## Paso 2 · Otros modelos

### Por qué

El primer modelo probó dos modelos, cada uno con sus ajustes por defecto. Otras familias de modelos, y otros ajustes de cada una, pueden valorar mejor las viviendas. Antes de cambiar nada más, averigua hasta dónde pueden llegar los modelos por sí solos con las mismas cuatro columnas.

### De qué partes

- `00b_a_first_model.ipynb`: el tuyo, o la solución que viene con este paso.
- Los mismos anuncios, columnas y conjunto de prueba que el primer modelo: los anuncios de Madrid sin el que está a 415 km del centro; `built_area_m2`, `bedrooms`, `bathrooms` y `dist_city_centre_km`; `train_test_split(test_size=0.2, random_state=42)`.

### Qué construir

Un notebook, `01_other_models.ipynb`, que:

- añada una referencia que conozca la superficie: la mediana del precio por metro cuadrado de los anuncios de entrenamiento, multiplicada por la superficie de cada vivienda;
- pruebe árboles de decisión de profundidad limitada, k vecinos más cercanos (con las columnas escaladas, dentro de un pipeline), bosques aleatorios y *gradient boosting* con XGBoost, cada uno con un rango de valores de sus ajustes principales lo bastante amplio para mostrar dónde el error de prueba vuelve a subir o se estabiliza;
- mida cada modelo por su error absoluto medio en el conjunto de entrenamiento y en el de prueba;
- termine con una tabla del mejor ajuste de cada familia, junto a los dos modelos del primer modelo y la referencia.

Añade a `requirements.txt` las bibliotecas que uses y que aún no estén, como XGBoost.

### Está terminado cuando

- [ ] El notebook se ejecuta de principio a fin con la tabla que construye `build_dataset.py`.
- [ ] Todos los modelos se miden en el mismo conjunto de prueba que el primer modelo.
- [ ] Para cada familia, una tabla muestra los errores de entrenamiento y de prueba de cada ajuste, y el texto dice, a partir de los números de la tabla, qué cambia al aumentar el ajuste.
- [ ] La última tabla compara el mejor de cada familia con los dos modelos del primer modelo y la referencia.

### Estudia antes

[Aprendizaje supervisado](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/README.md), notebooks 5 a 7 y 9: [bosques aleatorios](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/tree-based/random_forests.ipynb), [gradient boosting](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/tree-based/gradient_boosting.ipynb), [XGBoost](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/tree-based/xgboost.ipynb) y [k vecinos más cercanos](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/neighbours/knn.ipynb).

### Pull request (voluntaria, para recibir comentarios)

Desde una rama propia, como `step-2`, solo con `01_other_models.ipynb` y, si lo cambiaste, `requirements.txt`. Su descripción dice que responde al paso 2 y de qué no estás seguro.

## Paso 3 · Elegir sin el conjunto de prueba

### Por qué

El paso 2 eligió el mejor ajuste de cada familia, y el mejor modelo de todos, por sus errores en el conjunto de prueba. El conjunto de prueba está para decir cómo le irá al modelo elegido con viviendas que nunca ha visto. Una vez usado para elegir, ¿su número sigue diciendo eso? ¿Y de qué otra forma se puede elegir un modelo?

### De qué partes

- Tu notebook del paso 2, o su solución, `01_other_models.ipynb`.
- Los mismos anuncios, columnas y conjunto de prueba que el primer modelo.

### Qué construir

Un notebook, `02_choosing_without_the_test_set.ipynb`, que:

- elija entre alrededor de una docena de tus ajustes del paso 2, con el mejor de cada familia entre ellos, primero con un conjunto de validación tomado de los anuncios de entrenamiento y después con validación cruzada de cinco pliegues sobre los anuncios de entrenamiento;
- mida hasta dónde fiarse de la elección hecha con el conjunto de validación: cuánto mayor es el error del ganador en viviendas que no intervinieron en elegirlo, y con qué frecuencia otro ajuste lo hace mejor allí. Una forma es cortar el conjunto de validación al azar en dos mitades, elegir con una y medir al ganador en la otra, y promediar el resultado de muchos cortes. Este paso pedía al principio esta medida en el conjunto de prueba, lo que también es válido;
- presente el error medio de validación cruzada de cada ajuste y su dispersión de un pliegue a otro, después compare los ajustes más cercanos pliegue a pliegue, y diga qué diferencias se mantienen en todos los pliegues;
- ajuste la opción elegida con todos los anuncios de entrenamiento y la mida en el conjunto de prueba, una vez.

### Está terminado cuando

- [ ] El conjunto de prueba se usa una vez, al final, para el ajuste elegido. Si además mediste en él el efecto de elegir, está bien.
- [ ] El texto dice, a partir de una medición, cuánto de optimista es el error del ganador y con qué frecuencia la elección es errónea.
- [ ] La tabla de validación cruzada da el error medio y la dispersión de cada ajuste, y el texto dice qué diferencias entre los ajustes más cercanos se mantienen pliegue a pliegue.
- [ ] El notebook se ejecuta de principio a fin.

### Estudia antes

[Aprendizaje supervisado](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/README.md), notebook 11: [validación y selección de modelos](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/ml-fundamentals/validation_and_model_selection.ipynb), que incluye la validación cruzada.

### Pull request (voluntaria, para recibir comentarios)

Desde una rama propia, como `step-3`, solo con `02_choosing_without_the_test_set.ipynb`. Su descripción dice que responde al paso 3 y de qué no estás seguro.

## Paso 4 · Buscar hiperparámetros

### Por qué

Ya has ajustado hiperparámetros a mano: en el paso 2 probaste varios valores de cada ajuste, y en el paso 3 elegiste entre alrededor de una docena de los resultados. La validación cruzada compara los ajustes que se le dan, y no dice nada de los que nadie escribió. scikit-learn también puede generar los ajustes, combinando valores o sorteándolos al azar, y medir cada uno con validación cruzada. ¿Encuentra una búsqueda así algo mejor que tu elección del paso 3? ¿Y compensa la diferencia el tiempo que cuesta?

### De qué partes

- Tu notebook del paso 3, o su solución, `02_choosing_without_the_test_set.ipynb`.
- Los mismos anuncios, columnas y conjunto de prueba que el primer modelo, y los cinco pliegues del paso 3: `KFold(n_splits=5, shuffle=True, random_state=42)` sobre los anuncios de entrenamiento.

### Qué construir

Un notebook, `03_searching_hyperparameters.ipynb`, que:

- busque en k vecinos más cercanos con `GridSearchCV`, sobre un pipeline que incluya el escalador: el número de vecinos, combinado con al menos otro de sus ajustes;
- busque en bosques aleatorios o XGBoost con `RandomizedSearchCV`, sobre al menos tres ajustes a la vez. Cada uno se sortea de un rango que incluya el mejor valor encontrado hasta ahora, o el valor por defecto de la biblioteca si aún no has probado ese ajuste;
- calcule lo que cuesta cada búsqueda antes de ejecutarla: el tiempo de ajustar una configuración y medirla en un pliegue, por el número de combinaciones, por el número de pliegues. Si es demasiado para tu ordenador, prueba menos combinaciones, usa tres pliegues o busca con una muestra de los anuncios de entrenamiento, y di qué hiciste;
- lea la tabla de todas las combinaciones (`cv_results_`), no solo la mejor: qué ajustes cambian el error, cuáles apenas lo hacen, y si el mejor valor de alguno está en el borde de su rango. Si lo está, y el ajuste puede ir más allá, busca de nuevo en esa dirección. En la búsqueda aleatoria, donde todos los ajustes cambian a la vez, ayuda una figura del error frente a cada ajuste;
- compare el mejor ajuste de las dos búsquedas con tu elección del paso 3 pliegue a pliegue, ambos medidos en los cinco pliegues del paso 3 con todos los anuncios de entrenamiento, sea lo que sea lo que usó la búsqueda;
- elija uno de los dos a partir de esa comparación, y diga por qué. Después lo ajusta con todos los anuncios de entrenamiento y lo mide en el conjunto de prueba, una vez.

### Está terminado cuando

- [ ] El escalador forma parte del pipeline en el que se busca.
- [ ] Una tabla o una figura muestra el error de validación cruzada de las combinaciones probadas, y el texto dice a partir de ella qué ajustes importan.
- [ ] Ningún mejor valor está en el borde de su rango, o el texto dice por qué la búsqueda se detuvo ahí.
- [ ] El texto dice qué costó cada búsqueda, en entrenamientos y en tiempo, cuánto mejora el mejor ajuste de las dos a la elección del paso 3, y si lo hace en todos los pliegues.
- [ ] El conjunto de prueba se usa una vez, al final, para el ajuste elegido.
- [ ] El notebook se ejecuta de principio a fin.

### Estudia antes

[Aprendizaje supervisado](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/README.md), notebook 14: [búsqueda de hiperparámetros](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/ml-fundamentals/hyperparameter_search.ipynb), que incluye buscar en un pipeline y qué hacer cuando la validación cruzada es demasiado costosa.

### Pull request (voluntaria, para recibir comentarios)

Desde una rama propia, como `step-4`, solo con `03_searching_hyperparameters.ipynb`. Su descripción dice que responde al paso 4 y de qué no estás seguro.

## Paso 5 · Dividir por tiempo

### Por qué

Un modelo de valoración se ajusta con los anuncios conocidos en una fecha, y valora viviendas que se anuncian después. Desde el primer modelo, el conjunto de prueba ha sido una quinta parte de los anuncios, sorteada al azar de todo 2018. ¿El error medido en él es el error que tendría el modelo en uso?

### De qué partes

- Tus notebooks de los pasos 3 y 4. Si no has hecho el paso 4, bastan los ajustes del paso 3.
- Los mismos anuncios, valorados con las mismas cuatro columnas. Las demás columnas de la tabla pueden ayudarte a estudiar los anuncios, pero ningún modelo aprende de ellas. Una de ellas, `period`, es el trimestre en el que se extrajo cada anuncio, de `201803`, el primer trimestre de 2018, a `201812`, el último.

### Qué construir

Un notebook, `04_splitting_by_time.ipynb`, que:

- muestre cuántos anuncios tiene cada trimestre y cómo cambia la mediana del precio por metro cuadrado de un trimestre al siguiente;
- divida los anuncios por trimestre: los dos primeros para ajustar, el tercero para validar y el último para probar. El texto dice qué representa cada parte en la vida de un modelo en uso;
- vuelva a elegir, en el tercer trimestre, entre tus candidatos del paso 3 y el mejor ajuste del paso 4;
- ajuste la opción elegida con los tres primeros trimestres y la mida en el último, una vez;
- compare el resultado con tu última elección en la división aleatoria, la del paso 4 o la del paso 3: si se elige el mismo ajuste, y cuánto se separan los errores del ajuste elegido aquí en los dos conjuntos de prueba. Si no es tu elección en la división aleatoria, ajústalo y mídelo también allí;
- busque las razones de la diferencia, si la hay. ¿Qué podría aprender un modelo de los anuncios de entrenamiento de la división aleatoria que no sabría el día en que valora una vivienda? En la división por tiempo, el modelo además aprende de menos anuncios: averigua cuánto explica eso, ajustando con el mismo número de anuncios en las dos divisiones.

### Está terminado cuando

- [ ] En la división por tiempo, ningún modelo se ajusta con anuncios posteriores a los que lo miden.
- [ ] El último trimestre se usa una vez, al final, para el ajuste elegido, aparte de las mediciones que buscan las razones de la diferencia.
- [ ] El texto dice, a partir de los números de las tablas, si la elección y el error cambian con la división.
- [ ] El texto dice cuánto de la diferencia, si la hay, explica el número de anuncios, y comprueba al menos otra razón posible con una medición sobre estos anuncios.
- [ ] El notebook se ejecuta de principio a fin.

### Estudia antes

- [Aprendizaje supervisado](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/README.md), notebook 15: [fuga de datos](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/ml-fundamentals/data_leakage.ipynb), y la última sección del notebook 11, [pliegues que se ajustan al problema](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/ml-fundamentals/validation_and_model_selection.ipynb#folds-that-match-the-problem).
- [Dividir por tiempo](https://github.com/avidaldo/king-county/blob/master/03-temporal_leakage.ipynb), en el ejemplo resuelto de King County: la misma pregunta con las ventas de viviendas de otra ciudad.

### Pull request (voluntaria, para recibir comentarios)

Desde una rama propia, como `step-5`, solo con `04_splitting_by_time.ipynb`. Su descripción dice que responde al paso 5 y de qué no estás seguro.
