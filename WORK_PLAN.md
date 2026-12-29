# Work plan, 2026/27 group

The steps of this project for the group that builds it during the 2026/27 academic year: the week of each step, and what each step asks once it opens. The weeks are estimates, not deadlines. Each week's work is also presented in the weekly session and in the forum post after it.

## How to work on a step

1. Bring the latest version of this repository into your fork, so that you start from the solution of the step before ([how](https://github.com/avidaldo/ai/blob/main/pia/setup/git_github.md#keeping-your-fork-up-to-date)). If the step you are doing is already solved, its file holds the solution: write your own version in its place, since the feedback is on your work.
2. Create a branch for the step, such as `step-2`, and work on it there. Your fork's `main` then stays a copy of this repository.
3. If you want feedback, open a pull request from that branch with only that step's files ([how](https://github.com/avidaldo/ai/blob/main/pia/setup/git_github.md#contributing-with-a-pull-request)). Its description says which step it answers and what you are unsure of. Translations, notes and other files of your own stay in your fork. A pull request is voluntary, and it receives feedback.

## Term 1

| Week | Step | State |
| --- | --- | --- |
| 23 Nov – 6 Dec | 1 · A first model | Solved in [`00b_a_first_model.ipynb`](00b_a_first_model.ipynb) |
| 7–13 Dec | 2 · Other models | [Open](#step-2--other-models), solved in [`01_other_models.ipynb`](01_other_models.ipynb) |
| 7–13 Dec | 3 · Choosing without the test set | [Open](#step-3--choosing-without-the-test-set), solved in [`02_choosing_without_the_test_set.ipynb`](02_choosing_without_the_test_set.ipynb) |
| 28 Dec – 14 Jan | 4 · Searching hyperparameters | [Open](#step-4--searching-hyperparameters) |
| 28 Dec – 14 Jan | 5 · Splitting by time | [Open](#step-5--splitting-by-time) |

Steps 2 and 3 were published ahead of their week, and their solutions are in the repository. Step 3 has changed since it was published, its specification and its solution: the effect of choosing is now measured on the validation set, so that the test set is used only once, at the end; the closest settings are compared fold by fold; and step 2's best model is among the candidates. A notebook that answers the first version is still valid. Steps 4 and 5 open together, and their solutions come on Fri 15 Jan. After step 5 there are no new steps until February.

## Step 2 · Other models

### Why

The first model tried two models, each with its default settings. Other families of models, and other settings of each, may price homes better. Before anything else changes, find out how far the models alone can go with the same four columns.

### You start from

- `00b_a_first_model.ipynb`: yours, or the solution that comes with this step.
- The same listings, columns and test set as the first model: Madrid's listings without the one 415 km from the centre; `built_area_m2`, `bedrooms`, `bathrooms` and `dist_city_centre_km`; `train_test_split(test_size=0.2, random_state=42)`.

### Build

A notebook, `01_other_models.ipynb`, that:

- adds a baseline that knows the area: the median price per square metre of the training listings, times each home's area;
- tries decision trees limited in depth, k-nearest neighbours (with the columns scaled, inside a pipeline), random forests and gradient boosting with XGBoost, each over a range of values of its main settings wide enough to show where the test error turns up or levels off;
- measures every model by its mean absolute error on the training set and on the test set;
- ends with a table of the best setting of each family, next to the first model's two models and the baseline.

Add to `requirements.txt` the libraries you use that aren't in it yet, such as XGBoost.

### Done when

- [ ] The notebook runs from top to bottom on the table that `build_dataset.py` builds.
- [ ] Every model is measured on the same test set as the first model.
- [ ] For each family, a table shows the training and test errors of each setting, and the text says, from the table's numbers, what changes as the setting grows.
- [ ] The last table compares the best of each family with the first model's two models and the baseline.

### Study first

[Supervised learning](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/README.md), notebooks 5 to 7 and 9: [random forests](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/tree-based/random_forests.ipynb), [gradient boosting](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/tree-based/gradient_boosting.ipynb), [XGBoost](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/tree-based/xgboost.ipynb) and [k-nearest neighbours](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/algorithms/neighbours/knn.ipynb).

### Pull request (voluntary, for feedback)

From a branch of its own, such as `step-2`, with only `01_other_models.ipynb` and, if you changed it, `requirements.txt`. Its description says that it answers step 2, and what you are unsure of.

## Step 3 · Choosing without the test set

### Why

Step 2 chose the best setting of each family, and the best model of all, by their errors on the test set. The test set is there to say how the chosen model will do on homes it has never seen. Once it has been used to choose, does its number still say that? And how else can a model be chosen?

### You start from

- Your notebook of step 2, or its solution, `01_other_models.ipynb`.
- The same listings, columns and test set as the first model.

### Build

A notebook, `02_choosing_without_the_test_set.ipynb`, that:

- chooses among about a dozen of your settings of step 2, the best of each family among them, first with a validation set taken from the training listings, then with five-fold cross-validation on the training listings;
- measures how far to trust the choice made on the validation set: how much higher the winner's error is on homes that played no part in choosing it, and how often another setting does better there. One way is to cut the validation set at random into two halves, choose on one and measure the winner on the other, and average the result over many cuts. This step first asked for this measurement on the test set, which is also valid;
- reports each setting's mean cross-validated error and its spread from one fold to another, then compares the closest settings fold by fold, and says which differences hold in every fold;
- fits the chosen setting on all the training listings and measures it on the test set, once.

### Done when

- [ ] The test set is used once, at the end, for the chosen setting. If you measured the effect of choosing on it too, that is fine.
- [ ] The text says, from a measurement, how optimistic the winner's error is and how often the choice is wrong.
- [ ] The cross-validation table gives each setting's mean error and spread, and the text says which differences between the closest settings hold fold by fold.
- [ ] The notebook runs from top to bottom.

### Study first

[Supervised learning](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/README.md), notebook 11: [validation and model selection](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/ml-fundamentals/validation_and_model_selection.ipynb), which includes cross-validation.

### Pull request (voluntary, for feedback)

From a branch of its own, such as `step-3`, with only `02_choosing_without_the_test_set.ipynb`. Its description says that it answers step 3, and what you are unsure of.

## Step 4 · Searching hyperparameters

### Why

You have already tuned hyperparameters by hand: in step 2 you tried several values of each setting, and in step 3 you chose among about a dozen of the results. Cross-validation compares the settings it is given, and says nothing about those nobody wrote down. scikit-learn can also produce the settings, by combining values or by drawing them at random, and measure each one by cross-validation. Does such a search find something better than your choice of step 3? And is the difference worth the time it takes?

### You start from

- Your notebook of step 3, or its solution, `02_choosing_without_the_test_set.ipynb`.
- The same listings, columns and test set as the first model, and the five folds of step 3: `KFold(n_splits=5, shuffle=True, random_state=42)` on the training listings.

### Build

A notebook, `03_searching_hyperparameters.ipynb`, that:

- searches k-nearest neighbours with `GridSearchCV`, over a pipeline that includes the scaler: the number of neighbours, combined with at least one more of its settings;
- searches random forests or XGBoost with `RandomizedSearchCV`, over at least three settings at once. Each is drawn from a range that includes the best value found so far, or the library's default if you haven't tried that setting yet;
- works out what each search costs before running it: the time to fit one setting and measure it on one fold, times the number of combinations, times the number of folds. If that is too long for your computer, try fewer combinations, use three folds, or search on a sample of the training listings, and say what you did;
- reads the table of every combination (`cv_results_`), not only the best one: which settings change the error, which hardly do, and whether the best value of any of them is at the edge of its range. If it is, and the setting can go further, it searches again in that direction. For the random search, where all the settings change at once, a figure of the error against each setting helps;
- compares the best setting of the two searches with your choice of step 3 fold by fold, both measured on the five folds of step 3 with all the training listings, whatever the search used;
- chooses one of the two from that comparison, and says why. Then it fits it on all the training listings and measures it on the test set, once.

### Done when

- [ ] The scaler is part of the pipeline that is searched.
- [ ] A table or a figure shows the cross-validated error of the combinations tried, and the text says from it which settings matter.
- [ ] No best value is at the edge of its range, or the text says why the search stopped there.
- [ ] The text says what each search cost, in trainings and in time, how much the best setting of the two improves on the choice of step 3, and whether it does so in every fold.
- [ ] The test set is used once, at the end, for the chosen setting.
- [ ] The notebook runs from top to bottom.

### Study first

[Supervised learning](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/README.md), notebook 14: [hyperparameter search](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/ml-fundamentals/hyperparameter_search.ipynb), which includes searching a pipeline and what to do when cross-validation is too expensive.

### Pull request (voluntary, for feedback)

From a branch of its own, such as `step-4`, with only `03_searching_hyperparameters.ipynb`. Its description says that it answers step 4, and what you are unsure of.

## Step 5 · Splitting by time

### Why

A valuation model is fitted with the listings known on one day, and prices homes that are listed later. Since the first model, the test set has been a fifth of the listings, drawn at random from the whole of 2018. Is the error measured on it the error the model would have in use?

### You start from

- Your notebooks of steps 3 and 4. If you haven't done step 4, the settings of step 3 are enough.
- The same listings, priced from the same four columns. The other columns of the table can help you study the listings, but no model learns from them. One of them, `period`, is the quarter in which each listing was extracted, from `201803`, the first quarter of 2018, to `201812`, the last.

### Build

A notebook, `04_splitting_by_time.ipynb`, that:

- shows how many listings each quarter has, and how the median price per square metre changes from one quarter to the next;
- splits the listings by quarter: the first two to fit, the third to validate and the last one to test. The text says what each part stands for in the life of a model in use;
- chooses again, on the third quarter, among your candidates of step 3 and the best setting of step 4;
- fits the chosen setting on the first three quarters and measures it on the last one, once;
- compares the result with your last choice on the random split, that of step 4 or step 3: whether the same setting is chosen, and how far apart the errors of the setting chosen here are on the two test sets. If it isn't your choice on the random split, fit it and measure it there too;
- looks for the reasons for the difference, if there is one. What could a model learn from the training listings of the random split that it wouldn't know on the day it prices a home? The model also learns from fewer listings in the split by time: find out how much that explains, by fitting on the same number of listings in both splits.

### Done when

- [ ] In the split by time, no model is fitted on listings later than the ones that measure it.
- [ ] The last quarter is used once, at the end, for the chosen setting, apart from the measurements that look for the reasons for the difference.
- [ ] The text says, from the tables' numbers, whether the choice and the error change with the split.
- [ ] The text says how much of the difference, if there is one, the number of listings explains, and tests at least one other possible reason with a measurement on these listings.
- [ ] The notebook runs from top to bottom.

### Study first

- [Supervised learning](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/README.md), notebook 15: [data leakage](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/ml-fundamentals/data_leakage.ipynb), and the last section of notebook 11, [folds that match the problem](https://github.com/avidaldo/ai/blob/main/saa/supervised-learning/ml-fundamentals/validation_and_model_selection.ipynb#folds-that-match-the-problem).
- [Splitting by time](https://github.com/avidaldo/king-county/blob/master/03-temporal_leakage.ipynb), in the King County worked example: the same question on another city's house sales.

### Pull request (voluntary, for feedback)

From a branch of its own, such as `step-5`, with only `04_splitting_by_time.ipynb`. Its description says that it answers step 5, and what you are unsure of.
