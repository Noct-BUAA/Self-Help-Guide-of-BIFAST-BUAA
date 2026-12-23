---
title: Lecture 8 模型验证
comments: true
---

<style>
.md-typeset table:not([class]) td:first-child,
.md-typeset table:not([class]) th:first-child { white-space: normal; }
</style>

# Lecture 8 · Model Validation

<div class="lecture-hero">
<p class="lecture-hero__fr">Issues with simplistic evaluation · Train–test split · Cross-validation · Over/underfitting</p>
<p class="lecture-badge">LECTURE 8 · 模型验证</p>
<p class="lecture-hero__meta">学术英语阅读与写作 · 课件来源：Lecture8_副本.pdf（25 页；PDF 文本层封面编号为 Lecture 7 · Model validation，页面图像显示 Lecture 8；站内按 Lecture 8 收录）</p>
</div>

!!! info "阅读说明"

    本讲义按原课件逐页（PDF 第 1–25 页）整理：英文条目为课件原文，其下附中文对照；流程图、混淆矩阵与汇总表附原课件整页图片。本讲 PDF 的文本层将封面编号提取为 Lecture 7，页面图像显示为 Lecture 8；站内按顺序编为 <strong>Lecture 8</strong>。站内 [Lecture 7 分类](07-classification.md) 是 Classification，本讲是 <strong>Model Validation</strong>，分类基础请回看第 7 讲，回归基础（$R^2$、MAPE、OLS 结果表）请回看 [Lecture 5 回归](05-regression.md)。文末附方法论说明、易混概念对比、自拟自测与重点词汇表。

!!! tip "本讲要解决的问题"

    上一讲（Lecture 7）用训练数据得到 57.9% 的分类准确率后，课件问了一个关键问题：<strong>这个数字真的代表模型在“新数据”上的表现吗？</strong>本讲回答三个问题：① 为什么不能用训练数据评价模型；② 如何用 train–test split 与 k-fold cross-validation 得到更可信的评价；③ 如何根据训练与测试表现的差距诊断过拟合或欠拟合，以及诊断后怎么办。

## 学习目标

学完本讲，应当能够：

1. 解释为什么“用模型看过的数据来评价模型”会产生有偏估计（biased evaluation），并区分它与“偏差—方差权衡”中的 bias。
2. 说明 train–test split、three-way split 与 k-fold cross-validation 的操作步骤、适用条件和优缺点。
3. 读懂训练集与测试集上的 $R^2$、MAPE 与分类准确率，并依据二者差距判断过拟合、欠拟合或泛化良好。
4. 用回归案例（寿命—幸福度）和分类案例（政体类型）复述完整的数字链与结论。
5. 列出应对过拟合与欠拟合的常用方法，并说明“模型验证只负责诊断，不负责解决”。

---

## 1. Warm-up　热身判断

### Slide 2 · True or False?

<strong>课件原文</strong>

True or False? Each group should agree on one set of answers.

1. Since scatterplots are in 2D, a maximum of two predictors are allowed in k-NN.
2. If certain features/outcomes are highly skewed, it is often helpful to log-transform them.
3. The optimal $k$ is also the objectively correct $k$.
4. The $\sqrt{N}$ rule of thumb for optimal $k$ is based on the assumption that the number of neighbors should generally scale with the sample size, but not by too much.
5. We can derive the percentage accuracy of k-NN predictions from the confusion matrix.

每组应就一套答案达成一致。① 因为散点图是二维的，所以 k-NN 最多只能用两个预测变量；② 如果某些特征/结果高度偏态，做对数变换通常有帮助；③ 最优的 $k$ 也是客观上唯一正确的 $k$；④ 最优 $k$ 的 $\sqrt{N}$ 经验法则基于这样一个假设：邻居数量应大致随样本量增长，但不能增长过快；⑤ 我们可以从混淆矩阵推出 k-NN 预测的百分比准确率。
{: .zh }

??? note "参考答案与解析（本站补充，非课件原题答案）"

    1. <strong>False.</strong> 散点图只能同时展示两个维度，但 k-NN 的距离可以在任意维特征空间中计算。Lecture 7 Slide 9 已说明可以有多个预测变量（连续或分类），散点图只是可视化工具，不是模型限制。
    2. <strong>True.</strong> 对数变换把线性尺度变成对数尺度，压缩大范围数值、减小偏态并弱化离群值；但数据含 0 时不能直接用（$\log 0$ 无定义），可改用平方根变换。
    3. <strong>False.</strong> $k$ 是超参数，最优值取决于数据、目标与评价指标；“optimal” 是对当前数据和任务而言的经验最优，不是脱离语境的客观真理。网格搜索或交叉验证选择的也是“在给定样本与指标下表现最好”的 $k$。
    4. <strong>True.</strong> $k=\sqrt{N}$ 让邻居数随样本量增加而增加，但增速慢于 $N$；样本越大，用略多的邻居可以减少噪声，同时不至于把局部模式抹平。
    5. <strong>True.</strong> 百分比准确率 = 混淆矩阵对角线（预测正确）之和 ÷ 总数。Lecture 7 Slide 16 中 $(31+33+15+9)/152=88/152=57.9\%$，与 `knn.score` 一致。

---

## 2. Why the simple approach fails　为什么简单评价不够

### Slide 3 · Outline

- <strong>01</strong> Issues with simplistic evaluation of models
- <strong>02</strong> Model validation with train-test split
  - Regression
  - Classification
- <strong>03</strong> Cross validation
  - K-fold CV
  - A ‘manual’ approach
- <strong>04</strong> General solutions to over/underfitting

课程地图：① 简单评价模型的问题；② 用 train–test split 做模型验证（回归与分类）；③ 交叉验证（k 折交叉验证与手动方法）；④ 应对过拟合/欠拟合的一般方法。
{: .zh }

### Slide 4 · Recap: A simple approach to evaluating models

- In Lectures 5 and 6, we trained regression and classification models using a training dataset, and evaluated the models.
- Basic evaluation metrics
  - <strong>Regression</strong>
    - $R^2$ (overall model fit)
    - MAPE (predictive accuracy)
  - <strong>Classification</strong>
    - % accuracy
- If the metrics look good, we said we could use the model to <strong>predict</strong> outcomes.

在（站内）Lecture 5 与 Lecture 7 中，我们用训练数据训练回归与分类模型并评估它们。基本评价指标：回归看 $R^2$（整体拟合）与 MAPE（预测准确度）；分类看百分比准确率。以前我们说：指标好，就可以用模型预测结果。
{: .zh }

!!! note "先补齐指标含义"

    - <strong>$R^2$（coefficient of determination，决定系数）</strong>：$R^2=1-\dfrac{SS_{\text{res}}}{SS_{\text{tot}}}$，表示结果变量的变异中能被模型解释的比例，取值通常在 0–1（样本内 OLS 为 0–1）。它衡量<strong>整体拟合</strong>，不是“预测正确的百分比”。
    - <strong>MAPE（mean absolute percentage error，平均绝对百分比误差）</strong>：$\dfrac{1}{n}\sum\left|\dfrac{y_i-\hat y_i}{y_i}\right|\times100\%$。越低越好，数值是百分比；注意真实值为 0 时无定义。
    - <strong>% accuracy（百分比准确率）</strong>：分类任务中预测标签等于真实标签的样本比例；多分类同样可用，但会掩盖少数类表现（需要 precision、recall、F1 等，见 Lecture 7）。

### Slide 5 · Models are approximations of reality

课件配图为统计学家 George E. P. Box 的照片与名言：

> All models are approximations. Essentially, all models are wrong, but some are useful. However, the approximate nature of the model must always be borne in mind... — George E. P. Box

所有模型都只是对现实的近似。本质上，所有模型都是错的，但有些是有用的。然而，我们必须始终牢记模型的近似性。——乔治·博克斯
{: .zh }

!!! tip "这句话和模型验证有什么关系？"

    既然模型只是近似，评价模型的目的就不是证明“模型是对的”，而是检验：<strong>它在没见过的数据上还能近似多好、在哪些条件下会失效</strong>。因此不能只看模型对自己“见过”的数据拟合得如何。

### Slide 6 · Issues with the simple approach

- <strong>Biased evaluation</strong>: model should not be evaluated with the same data it has already ‘seen’
- <strong>Failure to detect over/underfitting</strong>
  - <strong>Overfitted model</strong>: fits training data too well, but performs poorly on new data
  - <strong>Underfitted model</strong>: too ‘loose’ and cannot capture patterns
- Especially important if the objective is to <strong>maximize predictive accuracy</strong> rather than understand feature-outcome relationships (recall ‘theoretical vs. practical’)
- But what counts as ‘unseen’ data (e.g., tomorrow’s stock prices? next year’s student scores?)

<strong>评价有偏：</strong>不能用模型已经“看过”的同一批数据来评价它。<strong>无法发现过拟合/欠拟合：</strong>过拟合模型把训练数据拟合得太好，但在新数据上表现差；欠拟合模型太“松”，无法捕捉数据中的模式。当目标是<strong>最大化预测准确率</strong>而不是理解特征与结果的关系时（回忆“理论 vs 实践”），这一点尤其重要。但什么算“没见过”的数据（例如明天的股价？明年的学生成绩）？
{: .zh }

!!! warning "两个“bias”不要混"

    - 这里的 <strong>biased evaluation（有偏评价）</strong>是统计评价意义上的偏差：模型在训练数据上已经被“优化过”，再用同一批数据评价，误差会被系统性地低估，结论偏乐观。
    - Lecture 7 的 <strong>bias–variance tradeoff</strong> 中的 <strong>bias（偏差）</strong>指模型因过于简单而系统性偏离真实关系的程度。二者不是同一个概念。
    - 课件最后的问题提醒我们：“unseen” 并非绝对。明年学生的成绩与今年成绩可能来自同一群学生、同一套教学；明天的股价与今天高度相关。真正的外推（时间、地点、人群变化）比随机留出一部分数据更难。

### Slide 7 · The standard model validation approach: Train-test splitting

- split the dataset
  - train the model on a random 80% of the data → <strong>training data</strong>
  - test the model on the remaining 20% of ‘unseen’ data → <strong>testing data / validation data</strong>
  - 80-20 split is just a guideline. If dataset is limited, a larger proportion should be allocated for <strong>training</strong>
- allows us to evaluate the model ($R^2$, MAPE, % accuracy) with both the training and testing data
- allows a comprehensive understanding of the model's performance, and diagnose problems
  - <strong>Overfitting</strong>: If the model performs significantly better on the training data compared to the testing data, the model may have learnt the training data too well and fails to generalize to new examples.
  - <strong>Underfitting</strong>: If the model performs poorly on both the training and testing data, it may be too simple to capture the underlying patterns in the data.

<strong>划分数据集：</strong>在随机 80% 数据上训练模型 → 训练数据；在剩余 20% 的“未见”数据上测试 → 测试数据（也常称验证数据）。80–20 只是指导原则；数据有限时，应把更大比例划给训练。这样可用 $R^2$、MAPE、百分比准确率同时评价训练集和测试集表现，从而全面理解模型并诊断问题。过拟合：训练表现显著优于测试表现，模型可能把训练数据学得太死，无法泛化到新样本。欠拟合：训练和测试表现都差，模型可能过于简单，无法捕捉潜在模式。
{: .zh }

### Slide 8 · Training vs. testing data

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture8/s08.png" alt="数据集随机划分为训练集 121 个国家和测试集 31 个国家，训练模型并在两者上预测与评价"></span>

<p class="lecture-caption">原课件第 8 页：Dataset（152 countries）→ Random split → Training（121 countries）/ Testing（31 countries）→ Model → Evaluate → Interpret/use</p>

课件流程图：数据集（152 个国家）随机划分为训练集（121 个国家）与测试集（31 个国家）；模型用训练集训练，然后分别在训练集与测试集上预测并评价；最后解释/使用模型。图中另注明两点：

- The process can be done <strong>multiple times</strong>, using different training-testing sets → <strong>cross-validation</strong>
- The process may involve more advanced techniques to prevent <strong>data leakage</strong>, when information from the test set “leaks into” the training set

该过程可以用不同的训练—测试划分<strong>重复多次</strong> → 交叉验证。过程还可能涉及更高级的技术来防止<strong>数据泄漏</strong>——即测试集的信息“漏进”了训练集。
{: .zh }

!!! warning "Data leakage（数据泄漏）的常见来源"

    - 在划分之前做标准化、缺失值填补、特征选择或调参，使用的是全量数据的统计量，测试集信息就进入了训练过程。
    - 同一受试者、同一国家、同一篇文章的多条记录被分到训练集与测试集，模型其实“见过”相关样本。
    - 用测试集反复调参、选模型，测试集就变成了隐性的训练/验证数据，最终评价不再无偏。
    - 正确做法：先划分，再只用训练集拟合预处理；调参用验证集或交叉验证；测试集严格留到最后只用一次。

### Slide 9 · A three-way split: (Training vs. validation) vs. testing data

- If the dataset is very large, a <strong>three-way split</strong> is often recommended:
  - <strong>Training set</strong>
    - 60-80% of data
    - Model trained on this data with different hyperparameters, algorithms etc.
  - <strong>Validation set</strong>
    - 10-20% of data
    - Used to evaluate model performance and fine-tune hyperparameters
    - Guides selection of final model
  - <strong>Testing set</strong>
    - Remaining data
    - <strong>Strictly untouched</strong> during training process
    - Used to assess the final performance of the final, tuned model
    - Provides an <strong>unbiased estimation</strong> of generalizability to unseen data

如果数据集很大，通常推荐<strong>三分法</strong>：训练集（60–80%）用于尝试不同超参数与算法训练模型；验证集（10–20%）用于评估表现、微调超参数并指导最终模型选择；测试集（剩余数据）在训练过程中<strong>严格不动</strong>，只用于评估最终调好模型的性能，对 unseen 数据的泛化能力给出无偏估计。
{: .zh }

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture8/s09.png" alt="训练集、验证集与测试集的三分法对比：两分法与三分法的流程差异"></span>

<p class="lecture-caption">原课件第 9 页：两分法（Train / Test&Valid）与三分法（Train / Valid / Test）对比；验证部分用于 EDA、Feature Engineering 与超参数选择</p>

| 数据集 | 典型比例 | 用途 | 训练过程是否可看 |
|---|---|---|---|
| Training set 训练集 | 60–80% | 拟合模型参数；比较不同超参数/算法 | 是（模型从中学习） |
| Validation set 验证集 | 10–20% | 调超参数、选模型、早停等 | 是（间接参与模型选择） |
| Testing set 测试集 | 剩余（如 20%） | 只评估最终模型；估计泛化误差 | 否（严格隔离） |

!!! note "两分法、三分法与 k 折如何选"

    - 数据量不大、模型简单时：train–test split，或直接用 k-fold 交叉验证。
    - 需要频繁调超参数、比较多个模型，且数据量较大时：三分法可以把“选模型”和“最终评价”分开，避免测试集被反复使用而污染。
    - 实践中也有人把两分法中的测试集称为 “validation set”（如 Slide 7 的斜杠写法），所以读论文时要确认作者到底把哪一部分用于调参、哪一部分只用于最终报告。严格来说，<strong>用于调参的那部分不能同时承担无偏最终评价的任务</strong>。

---

## 3. Case 1: Regression　回归案例

### Slide 10 · Does life expectancy predict happiness? Revisit our regression example (Lecture 5)

- Results of our regression model (using statsmodels)
  - $R^2 = 0.621$
  - Coefficient of Life_exp = 0.1079. When life expectancy increases by 1 unit, happiness is predicted to increase by 0.1079 units

用 statsmodels 的回归结果：$R^2=0.621$；Life_exp 系数为 0.1079，即预期寿命每增加 1 个单位，幸福度预计增加 0.1079 个单位。
{: .zh }

!!! note "先分清“相关”与“因果”"

    系数的措辞是 “is predicted to increase（预计增加）”，而不是 “causes happiness to increase（导致幸福度增加）”。这是相关性/预测性语言，不是因果结论。回归系数显著也不能单凭横截面数据证明因果关系。

### Slide 11 · Does life expectancy predict happiness? Generating and evaluating predictions

课件文字：MAPE = 11.253%. Remember these are <strong>in-sample</strong> predictions; i.e. predicting on the training data.

课件同时给出散点图：横轴 Happiness（约 2–8），纵轴 Predicted_H（约 2–8），红色回归线向右上倾斜。

MAPE = 11.253%。注意这些是<strong>样本内（in-sample）预测</strong>，即对训练数据本身做预测。
{: .zh }

- <strong>in-sample（样本内）</strong>：用训练模型的同一批数据计算预测值与指标。
- <strong>out-of-sample（样本外）</strong>：用模型没参与训练的数据计算预测值——本讲接下来要做的正是这件事。

### Slide 12 · Does life expectancy predict happiness? Using scikit-learn

- The same results are obtained with scikit-learn
  - Intercept, slope
  - In-sample predictions
  - Metrics: $R^2$, MAPE
- Familiarize yourself with scikit-learn code (because the train_test_split function is in scikit-learn)

用 scikit-learn 得到相同结果：截距、斜率、样本内预测以及 $R^2$、MAPE 指标。要熟悉 scikit-learn 代码，因为 `train_test_split` 就在这个库中。

课件代码（摘要）：

```python
y = data[['Happiness']]
x = data[['Life_exp']]
model = LinearRegression()
model.fit(x, y)

# Getting intercept and slope values
model.intercept_
model.coef_

# Generate happiness predictions
data['Predicted_H'] = model.predict(x)

# R2 and MAPE
r2_score(data['Happiness'], data['Predicted_H'])
mean_absolute_percentage_error(data['Happiness'], data['Predicted_H'])
```
{: .zh }

!!! note "为什么同一份数据用 statsmodels 和 scikit-learn 结果相同？"

    两者都在解同一个普通最小二乘（OLS）问题：最小化残差平方和。因此样本内截距、斜率、$R^2$、MAPE 在数值上一致（可能会有四舍五入差异）。差别在于 statsmodels 提供完整的推断摘要（标准误、$t$ 值、$p$ 值等），scikit-learn 更偏重预测工作流与模型接口（`fit` / `predict` / `score`）。

### Slide 13 · Applying train-test split

`train_test_split(x, y, test_size=0.2, random_state=42)`

- Split dataset <strong>randomly</strong> into
  - `x_train`, `x_test`
  - `y_train`, `y_test`
- `test_size` sets size of testing data (20%). (Verify with `len(x_train)`, `len(x_test)`)
- Fixing `random_state` ensures <strong>reproducibility</strong>
- Now we can
  - train model on training data
  - Evaluate model with both training and testing data
- We will use scikit-learn first, then statsmodels

随机把数据集划分为 `x_train`、`x_test`、`y_train`、`y_test`。`test_size` 设定测试集大小（20%），可用 `len(x_train)`、`len(x_test)` 核对。固定 `random_state` 保证可复现。接下来可以先在训练数据上训练模型，再用训练数据与测试数据分别评价。先演示 scikit-learn，再演示 statsmodels。
{: .zh }

### Slide 14 · Applying train-test split (scikit-learn)

- `model.fit(x_train, y_train)` to train a model using <strong>only</strong> the training data
  - intercept has changed (-2.3766 → -2.2293)
  - slope has changed (0.1079 → 0.1054)
- evaluate model with training data
  - `r2_score(y_train, model.predict(x_train))`
  - `mean_absolute_percentage_error(y_train, model.predict(x_train))`
  - $R^2 = 0.624$, MAPE = 11.287%
- evaluate model with testing data
  - `r2_score(y_test, model.predict(x_test))`
  - `mean_absolute_percentage_error(y_test, model.predict(x_test))`
  - $R^2 = 0.580$, MAPE = 11.046%

用 `model.fit(x_train, y_train)` <strong>只用训练数据</strong>训练模型：截距从 −2.3766 变为 −2.2293，斜率从 0.1079 变为 0.1054。在训练数据上评价：$R^2=0.624$，MAPE=11.287%。在测试数据上评价：$R^2=0.580$，MAPE=11.046%。
{: .zh }

!!! note "为什么截距和斜率变了？"

    模型现在只看过 80% 的数据（121 个样本），不再是全部 152 个样本。OLS 系数由样本决定，因此会随抽样波动。这正是“模型是一个样本的函数”：换一个 `random_state`，训练集不同，系数和指标也会略有不同。这也是为什么一次 train–test split 可能不足以稳定评价模型（见后文交叉验证）。

### Slide 15 · Applying train-test split (statsmodels)

- Since statsmodels works with dataframes, we first recreate two dataframes by joining (concatenating) the split data
  - `trainset=pd.concat([x_train, y_train], axis=1)`
  - `testset=pd.concat([x_test, y_test], axis=1)`
- As before, we then train a model using only the training data
  - `model = ols('Happiness ~ Life_exp', trainset).fit()`
  - `model.summary()`
- The values in the summary are identical with scikit-learn
- The $R^2$ (0.624) and MAPE (11.287%) are evaluations with training data

statsmodels 处理的是 DataFrame，因此先用 `pd.concat` 把划分后的 x、y 合并回 `trainset` 与 `testset`（`axis=1` 表示按列拼接）。然后仍只用训练数据：`model = ols('Happiness ~ Life_exp', trainset).fit()` 并查看 `model.summary()`。摘要中的数值与 scikit-learn 相同；这里的 $R^2$（0.624）与 MAPE（11.287%）是<strong>训练数据</strong>上的评价。
{: .zh }

### Slide 16 · Applying train-test split (statsmodels)

- To evaluate with testing data, we use `model.predict(testset)`. This uses the trained model to make predictions for the testing data
- We calculate $R^2$ and MAPE as before. Note that we need to calculate $R^2$ as we are not training another model, so there is no ‘model summary’
- The $R^2$ (0.580) and MAPE (11.046%) are now evaluations with testing data, and are identical with scikit-learn

用 `model.predict(testset)` 让训练好的模型为测试数据生成预测。像之前一样计算 $R^2$ 与 MAPE。注意：这里并没有训练另一个模型，所以没有新的 “model summary”，必须手动计算 $R^2$。此时 $R^2$（0.580）与 MAPE（11.046%）是<strong>测试数据</strong>上的评价，与 scikit-learn 一致。
{: .zh }

### Slide 17 · Conclusion from our model validation

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture8/s17.png" alt="训练集与测试集的 R2 和 MAPE 对比表，以及幸福度与预期寿命散点图和回归线"></span>

<p class="lecture-caption">原课件第 17 页：训练集 R²=0.624、MAPE=11.287%；测试集 R²=0.580、MAPE=11.046%；结论为无明显过拟合，但指标不佳提示欠拟合</p>

| 评价数据 | $R^2$ | MAPE |
|---|---:|---:|
| Training data | 0.624 | 11.287% |
| Testing data | 0.580 | 11.046% |
| 课件 “% change” | −7.05% | +0.241% |

- Slight drop in $R^2$, improvement in MAPE
- No sign of <strong>overfitting</strong>, no concern with generalizability
- However, metrics are unimpressive. Sign of <strong>underfitting</strong>

$R^2$ 略有下降，MAPE 反而改善；没有过拟合迹象，泛化性不成问题；但指标本身不理想，提示欠拟合。
{: .zh }

!!! note "逐项读懂这张表"

    - <strong>过拟合的判据</strong>：训练表现<strong>显著优于</strong>测试表现。这里 $R^2$ 从 0.624 只降到 0.580（相对下降 $(0.580-0.624)/0.624\approx-7.05\%$），MAPE 甚至略降，说明模型没有靠“死记”训练集取胜，暂无明显过拟合。
    - <strong>欠拟合的判据</strong>：训练与测试表现<strong>都差</strong>。0.624 / 0.580 的 $R^2$ 意味着只用预期寿命这一个变量只能解释约六成的幸福度变异；MAPE 约 11%（幸福度通常 2–8 的量表，约等于平均误差 0.6 个点），都不算好。模型可能太简单，需要加入更多预测变量或更复杂的关系。
    - <strong>课件 “% change” 的分母</strong>要看清楚：$R^2$ 行用的是相对变化；MAPE 行的 $+0.241\%$ 实际是<strong>百分点差值</strong>（11.287% − 11.046% = 0.241 个百分点，绿色表示误差下降），若也算相对变化则是 $(11.046-11.287)/11.287\approx-2.14\%$。读表时先确认是“相对百分比”还是“百分点”，避免混淆。

---

## 4. Case 2: Classification　分类案例

### Slide 18 · Applying train-test split for classification

- The same logic can be applied to k-nn classification. Let’s revisit Lecture 6’s example
  - With $k=3$, % accuracy = 70.395%
- Again, these are <strong>in-sample</strong> predictions with training data

同样的逻辑适用于 k-NN 分类。回顾（课件称 Lecture 6，对应站内 Lecture 7）的例子：取 $k=3$ 时百分比准确率为 70.395%。再次强调，这是<strong>训练数据上的样本内预测</strong>。
{: .zh }

### Slide 19 · Applying train-test split for classification

- We split the data, adding `stratify=y` to maintain the same proportion of outcome label categories in the training and testing data. This is recommended for classification.
  - `train_test_split(x, y, test_size=0.2, random_state=42, stratify=y)`
- Train a k-nn model using only training data
  - `knn = KNeighborsClassifier(n_neighbors=3)`
  - `knn.fit(x_train, y_train)`
- We will reuse $k=3$ for now. In the seminar, we will reconsider this
- As before, we evaluate model with training data, then testing data
  - `knn.score(x_train, y_train)`
  - `knn.score(x_test, y_test)`

划分数据时加入 `stratify=y`，使训练集与测试集中各结果类别的比例保持一致——分类任务推荐这样做。只用训练数据训练 k-NN（先沿用 $k=3$，研讨课再重新考虑）。然后分别在训练数据和测试数据上评价。
{: .zh }

### Slide 20 · Applying train-test split for classification

| % accuracy | 数值 |
|---|---:|
| Training data | 74.380 |
| Testing data | 54.839 |
| % change | −19.541% |

What is your conclusion?

训练数据准确率 74.380%，测试数据准确率 54.839%，课件标注变化 −19.541%。你的结论是什么？
{: .zh }

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture8/s20.png" alt="训练集与测试集的混淆矩阵对比，训练准确率 74.380%，测试准确率 54.839%"></span>

<p class="lecture-caption">原课件第 20 页：训练集（左，121 个国家）与测试集（右，31 个国家）的混淆矩阵；训练准确率 74.380%，测试准确率 54.839%，变化 −19.541%</p>

??? note "参考答案与解析（本站补充）"

    <strong>结论：出现明显的过拟合信号，同时测试集太小、评估不稳定。</strong>

    - 训练集 121 个国家中正确 32+30+12+16 = 90 个，准确率 $90/121=74.38\%$；测试集 31 个国家中正确 9+4+3+1 = 17 个，准确率 $17/31=54.84\%$。从 74.38% 掉到 54.84%，下降 19.54 个百分点（相对降幅约 $(74.380-54.839)/74.380\approx26.3\%$），说明模型在未见过的国家上表现明显变差，符合过拟合的典型判据（训练显著好于测试）。
    - 另一方面，测试集只有 31 个国家，各类样本很少（如 Full 类仅 4 个），单个样本的预测变化就会让准确率波动好几个百分点；训练集与测试集的混淆矩阵中，Flawed、Hybrid 等类的错误也较分散。因此不能只凭这一次划分下强结论，应结合分层的 k 折交叉验证、重新选择 $k$ 以及其他评价指标（precision/recall/F1）进一步检验。
    - 注意 $k=3$ 是事先固定的超参数，不能因为测试表现差就用测试集反复调 $k$ 直到变好；调参应在训练集内部用交叉验证/验证集完成，测试集只用于最终报告。

---

## 5. Cross-validation　交叉验证

### Slide 21 · Cross-validation

- The train-test approach used only <strong>one random sample</strong>; i.e. one training set and one testing set. This may not capture the full variability of the dataset.
- We can implement <strong>cross-validation</strong>, which repeats the process using multiple <strong>resamples</strong> of training and testing data
- The evaluation metrics over these resamples are then <strong>averaged</strong>, to obtain a better performance estimate
- The most common cross-validation approach is <strong>k-fold cross validation</strong>

train–test 方法只用了<strong>一个随机样本</strong>（一套训练集和测试集），可能无法反映数据集的全部变异性。我们可以实施<strong>交叉验证</strong>：用多组重抽样重复“划分—训练—评价”的过程，再对多次评价指标取<strong>平均</strong>，得到更好的性能估计。最常见的交叉验证方法是 <strong>k 折交叉验证</strong>。
{: .zh }

### Slide 22 · Cross-validation: The k-fold CV approach

- Split the original dataset into $k$ (usually 5 or 10) unique groups (or ‘folds’)
- Process
  - use one fold as testing/validation data
  - use remaining $k-1$ folds as training data
  - train with training data and evaluate with test data
  - repeat $k$ times, with each fold serving as testing data once
  - performance = mean of the $k$ metrics
- In this way, <strong>every data point performs both roles</strong>: training and testing
- Calculate the cross-validated $R^2$ and % accuracy scores for our regression and classification models. Conclusion?

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture8/s22.png" alt="5 折交叉验证示意图：每次以一折作为验证折，其余四折作为训练折，共得到 Performance 1 到 Performance 5 并取平均"></span>

<p class="lecture-caption">原课件第 22 页：5 折交叉验证——紫色为 Validation Fold，青色为 Training Fold，5 次结果取平均</p>

把原始数据集分成 $k$ 个互不重叠的组（“折”，通常 5 或 10）。每一轮：用其中 1 折作为测试/验证数据，其余 $k-1$ 折作为训练数据；训练、评价；重复 $k$ 次，使每一折都恰好当一次测试数据；最终性能是 $k$ 个指标的平均值。这样每个数据点都同时扮演过训练与测试两种角色。请计算回归与分类模型的交叉验证 $R^2$ 与准确率，结论如何？
{: .zh }

### Slide 23 · Cross-validation: *Optional: A manual approach

- We can also manually design a cross-validation approach, using a simple loop.
- In our example, we do train_test_split 100 times and calculate the metrics for each time, storing the results in a list. Remember to remove the random_state specification because we want random splits now
- We then derive the mean scores at the end
- This makes things more flexible, but is not as systematic as k-fold CV because we cannot guarantee the folds are non-overlapping

也可以用简单的循环手动设计交叉验证：例如把 `train_test_split` 重复 100 次，每次计算指标并存入列表（记得去掉 `random_state`，因为现在需要不同的随机划分）；最后取平均分数。这样更灵活，但不如 k 折交叉验证系统化，因为无法保证各折互不重叠（同一个样本可能多次出现在测试集，也可能从未被测试）。
{: .zh }

### 三种评价方式对比

| 方式 | 划分逻辑 | 优点 | 局限 |
|---|---|---|---|
| Single train–test split | 一次随机划分（如 80/20） | 简单、快；训练一次 | 结果依赖一次随机划分；小数据时方差大 |
| k-fold CV | 分成 $k$ 折，轮流做测试集，取 $k$ 次平均 | 每个样本都参与训练与测试；评价更稳定；充分利用数据 | 需要训练 $k$ 次；计算成本上升；时间序列/分组数据需特殊划分 |
| Manual repeated split | 重复多次随机 train–test，取平均 | 灵活、实现直观 | 折可能重叠，不够系统；不同模型/数据集间不完全可比 |
| Stratified k-fold | 每折保持各类别比例（分类常用） | 少数类不会在某些折缺失，评价更稳 | 仍要训练 $k$ 次 |
| Leave-one-out (LOOCV) | $k=N$，每次留 1 个样本做测试 | 几乎全部数据都用于训练 | 训练 $N$ 次，计算昂贵；单样本测试方差大 |

!!! note "交叉验证结果怎么读"

    - 交叉验证平均值估计的是“在类似分布的新样本上”的期望表现；指标的标准差（各折之间的波动）同样重要——平均值相同但波动很大，说明评价不稳定。
    - 分类中若类别不平衡，优先用 <strong>stratified k-fold</strong>（按结果标签分层），确保每一折的类别比例接近总体；这与 Slide 19 的 `stratify=y` 是同一思想。
    - 交叉验证主要用于<strong>模型选择/超参数调优</strong>（例如在网格搜索中比较不同 $k$）以及<strong>更稳定的性能估计</strong>；如果还要报告完全独立的最终测试结果，最好另留独立测试集，或使用嵌套交叉验证。
    - 课件把每一折的测试集称为 testing/validation data：在 k-fold 中同一折既用于评价又间接影响超参数选择，因此它更像“验证”而非严格意义上的最终测试集。

---

## 6. Remedies　过拟合与欠拟合的应对

### Slide 24 · General solutions to over/underfitting

- Model validation techniques only <strong>diagnose</strong> over/underfitting, but do not <strong>solve</strong> them
- <strong>Overfitting solutions</strong>
  - Increase the size of training data
  - Reconsider predictors (remove less relevant/informative ones → feature selection)
  - Simplify the model
    - regression → use regularization algorithms (ridge, lasso, logistic net)
    - classification → for k-nn, reconsider $k$
  - Use ensemble learning (combining different algorithms)
- <strong>Underfitting solutions</strong>
  - Increase the size of training data
  - Reconsider predictors (add relevant/informative ones → feature engineering)
  - Make the model more complex
  - Ensemble learning may sometimes help

模型验证技术只能<strong>诊断</strong>过拟合/欠拟合，不能<strong>解决</strong>它们。过拟合的解决思路：增大训练数据量；重新考虑预测变量（删除相关性/信息量较低的变量 → 特征选择）；简化模型——回归可用正则化算法（ridge、lasso、logistic net/net 指 elastic net 一类正则化），分类对 k-NN 可重新考虑 $k$；使用集成学习（组合不同算法）。欠拟合的解决思路：增大训练数据量；重新考虑预测变量（加入相关/有信息量的变量 → 特征工程）；让模型更复杂；集成学习有时也有帮助。
{: .zh }

!!! warning "常见误区"

    - <strong>欠拟合不是“数据不够多”就能单独解决的</strong>：如果模型形式太简单（例如只用一条直线描述明显弯曲的关系），增加再多同类数据也拟合不了；需要加预测变量或改变模型复杂度。
    - <strong>“简化模型”是针对过拟合的</strong>：对欠拟合反而要让模型更复杂。先看诊断结果，再选方向。
    - <strong>正则化</strong>（ridge、lasso、elastic net）通过惩罚过大的系数来降低方差；lasso 还能把部分系数压到 0，起到特征选择作用。
    - <strong>对 k-NN 重新考虑 $k$</strong>：增大 $k$ 使决策边界更平滑、降低方差、可能减轻过拟合；减小 $k$ 反而更容易过拟合。具体最优值用交叉验证/网格搜索确定，而不是看测试集。

### Slide 25 · Summary

- Model validation is an important step in regression and classification, to evaluate models in an unbiased way and diagnose over/underfitting
- Main approaches include train-test split, k-fold cross validation, stratified cross-validation, and leave-one-out cross validation. The latter two are special cases of k-fold cross validation
- There are different ways to combat over- and underfitting
- Try to get comfortable with both statsmodels and scikit-learn code, especially the latter

模型验证是回归与分类中的重要步骤：以无偏方式评价模型并诊断过拟合/欠拟合。主要方法包括 train–test split、k 折交叉验证、分层交叉验证与留一交叉验证；后两者是 k 折交叉验证的特例。应对过拟合与欠拟合有多种方法。要熟悉 statsmodels 与 scikit-learn 代码，尤其是后者。
{: .zh }

---

## 7. 方法论：模型验证能支持什么结论？

这一节是本站对课件的<strong>教学补充</strong>，不是课件原文。

### 7.1 验证能支持的结论

- <strong>泛化性能的估计</strong>：在测试数据（或交叉验证的各折）上得到的 $R^2$、MAPE、准确率，是对“从同一总体中抽取的、未参与训练的新样本”表现的估计，前提是划分随机且无泄漏。
- <strong>模型诊断</strong>：训练与测试表现的差距可提示过拟合；两者都差提示欠拟合；两者接近且指标好，说明在当前数据与任务下泛化良好。
- <strong>模型比较</strong>：在相同划分/交叉验证方案下比较不同模型、不同超参数、不同特征集，选择泛化更好的方案。
- <strong>不确定性意识</strong>：一次划分的结果有抽样波动；交叉验证的均值和波动、置信区间、多个随机种子都能让结论更稳健。

### 7.2 验证不能支持的结论

- <strong>不能证明因果</strong>：即使测试集预测很准，也只说明预测关系稳定，不说明 $X$ 导致 $Y$；遗漏混杂变量、反向因果都可能存在。
- <strong>不能保证“真实世界未来”</strong>：如果未来的数据分布发生变化（概念漂移、时间趋势、政策变化、人群变化），随机留出的测试集并不能覆盖这种外推风险。课件 Slide 6 的“tomorrow’s stock prices? next year’s student scores?”正是在提醒这一点。
- <strong>不能弥补数据泄漏</strong>：如果测试集信息参与了预处理、特征选择或调参，指标再漂亮也不是无偏估计。
- <strong>不能单看一个指标</strong>：$R^2$ 高不等于预测误差小到有用；准确率高不等于少数类或关键类别识别得好；MAPE 在真实值接近 0 时会爆炸。应结合任务成本选择指标。

### 7.3 从“指标”到“结论”的表述模板

- <strong>评价结果：</strong>“The model achieved $R^2 = 0.624$ on the training data and $R^2 = 0.580$ on the testing data, a relative drop of about 7%.”（模型在训练集上 $R^2$ 为 0.624，在测试集上为 0.580，相对下降约 7%。）
- <strong>诊断：</strong>“The small gap between training and testing performance suggests little evidence of overfitting, whereas the modest overall fit points to underfitting.”（训练与测试表现的差距很小，说明没有明显过拟合；但整体拟合一般，提示欠拟合。）
- <strong>分类对照：</strong>“Accuracy dropped from 74.38% on the training data to 54.84% on the testing data, suggesting that the model may not generalize well to unseen countries.”（准确率从训练集的 74.38% 降到测试集的 54.84%，提示模型可能难以泛化到未见过的国家。）
- <strong>限定：</strong>“Given the small test set ($n=31$) and the single random split, these results should be interpreted with caution and confirmed with stratified k-fold cross-validation.”（鉴于测试集较小（$n=31$）且只做了一次随机划分，应谨慎解读，并用分层 k 折交叉验证进一步确认。）

---

## 8. 易混概念对比

| 概念 | 含义 | 常见混淆 / 提醒 |
|---|---|---|
| In-sample vs out-of-sample | 样本内：在训练数据上预测；样本外：在未参与训练的数据上预测 | 样本内指标通常偏乐观，不能当作泛化性能 |
| Training / validation / testing set | 训练拟合参数；验证调超参数/选模型；测试只做最终评价 | 两分法里常把测试集也叫 validation set，读文献要确认用途 |
| Biased evaluation vs bias | 前者指评价被训练数据“污染”而偏乐观；后者是偏差—方差中的模型系统性误差 | 两个 bias 不是一回事 |
| Overfitting vs underfitting | 过拟合：训练远好于测试；欠拟合：训练与测试都差 | 也要看指标绝对值：都平庸时更可能是欠拟合 |
| $R^2$ vs MAPE | $R^2$ 衡量解释的变异比例（拟合）；MAPE 衡量相对预测误差（准确度） | $R^2$ 不是“预测正确的百分比”；两者不必同向变化 |
| Hyperparameter vs parameter | 超参数（如 $k$、正则化强度）训练前设定，用验证集/CV 选；参数（如回归系数）由训练数据拟合 | 不能用测试集反复调超参数 |
| Data leakage | 测试集信息进入训练/调参流程 | 先划分再做预处理；按个体/组划分；测试集只用一次 |
| k-fold CV vs LOOCV | k-fold：$k$ 折轮换；LOOCV：$k=N$，每次留一个样本 | 分层 CV 与 LOOCV 都是 k-fold 的特例 |

---

## 9. 自测（自拟练习，非课件原题）

以下题目为本站依据本讲内容自拟，答案折叠在每题下方。

??? question "1. 判断：用训练数据算出的 $R^2$ 可以用来估计模型在新数据上的表现。"

    <strong>错误。</strong>训练数据是模型拟合时“见过”的数据，样本内指标会系统性偏乐观（biased evaluation）。应使用未参与训练的测试数据或交叉验证估计泛化表现。

??? question "2. 某分类模型训练集准确率 95%，10 折交叉验证平均准确率 62%，测试集准确率 60%。最可能的问题是什么？应优先尝试哪些措施？"

    <strong>过拟合。</strong>训练表现远高于样本外表现（95% vs 62%/60%），说明模型把训练集学得太死。可优先：增加训练数据、做特征选择去掉噪声/不相关变量、简化模型或加正则化、对 k-NN 增大 $k$、使用集成学习。先检查是否存在数据泄漏；若无泄漏，再按上述方向调整并用交叉验证评估。

??? question "3. 回归案例中，训练集 $R^2=0.624$、MAPE=11.287%；测试集 $R^2=0.580$、MAPE=11.046%。为什么课件说“没有过拟合，但可能欠拟合”？"

    训练与测试差距很小（$R^2$ 仅从 0.624 降到 0.580，MAPE 还略有改善），说明模型没有依赖记住训练集，泛化性没有明显问题——因此不像过拟合。但两者的绝对表现在各自数据上都不算好（只解释约六成变异、平均相对误差约 11%），符合“训练和测试都差”的欠拟合判据。可能原因是仅用 Life_exp 一个预测变量，模型过于简单。

??? question "4. 解释为什么分类的 train–test split 推荐加 `stratify=y`，并说明它在 k 折交叉验证中对应什么做法。"

    分类结果各类别样本数往往不均衡；纯随机划分可能让某些类别在训练集或测试集中比例失衡（甚至某类在测试集中只有 0–1 个样本），导致准确率与各类指标不稳定。`stratify=y` 按结果标签分层抽样，使训练集与测试集中各类比例接近总体。在 k 折交叉验证中对应<strong>分层 k 折交叉验证（stratified k-fold CV）</strong>：每一折都保持与总体相近的类别比例。

??? question "5. 判断并说明理由：既然训练集上的 $R^2=0.621$、MAPE=11.253%，模型对新数据的表现就应该是 0.621 和 11.253%。"

    <strong>错误。</strong>0.621 与 11.253% 是用全部 152 个样本拟合并在同一批数据上评价的样本内结果。换用 121 个样本训练后，模型系数变为截距 −2.2293、斜率 0.1054，训练集指标为 0.624 / 11.287%，测试集为 0.580 / 11.046%。系数与指标会随训练样本变化；新数据的表现只能通过独立的测试/交叉验证估计。

??? question "6. 情景：你有一份 5000 行的表格数据，需要比较 3 个模型并调 2 个超参数。请设计一个合理的验证流程，并说明每一步使用哪部分数据。"

    可参考：① 先随机划分训练集/测试集（如 80/20，分类时用 `stratify=y`），测试集严格封存；② 只在训练集内部做分层 k 折交叉验证（如 5 折或 10 折），对每个模型、每组超参数计算交叉验证平均指标并选择最佳；③ 用选定的最佳配置在全部训练集上重新拟合；④ 最后在封存的测试集上评价一次，报告泛化性能。若数据量非常大且要频繁调参，也可用 train/validation/test 三分法：验证集用于调参，测试集只做最终评价。所有标准化、缺失值处理、特征选择都应在每折训练集内部拟合，防止数据泄漏。

??? question "7. “模型验证技术只能诊断过拟合/欠拟合，不能解决它们。”请用本讲案例说明这句话的含义。"

    在寿命—幸福度案例中，train–test split 让我们看到 0.624 与 0.580 的接近，从而诊断为“无明显过拟合、可能欠拟合”；但验证本身不会改变模型。要真正改善，需要按 Slide 24 的措施行动：加入更多相关预测变量、做特征工程、让模型更复杂（或按情况收集更多数据）。分类案例中验证发现 74.38% → 54.84% 的落差提示过拟合，但解决需要重新选择 $k$、简化模型、特征选择或增加数据，并用交叉验证决定，而不是用测试集反复试。

??? question "8. 为什么在时间序列或按群体分组的数据上不能简单使用随机 k 折交叉验证？"

    随机 k 折假设各样本可交换（近似独立同分布）。时间序列相邻时刻高度相关，随机分折会让“未来”信息进入训练、用“过去”做测试，评估偏乐观；按群体分组的数据（同一受试者、同一国家、同一篇文章）若同一组的样本被拆到训练与测试两侧，也会造成信息泄漏，高估泛化能力。应改用时间顺序划分（如前段训练、后段测试）或按组划分（Group k-fold），确保测试组的个体/时间段在训练中未出现。

---

## 10. 重点词汇 · Key Vocabulary

| English | 中文 | 说明 / 搭配 |
|---|---|---|
| model validation | 模型验证 | 评价模型在未见数据上的表现并诊断过/欠拟合 |
| in-sample prediction | 样本内预测 | 在训练数据上预测 |
| out-of-sample prediction | 样本外预测 | 在未参与训练的数据上预测 |
| biased evaluation | 有偏评价 | 用模型见过的数据评价，结果偏乐观 |
| train–test split | 训练—测试划分 | 如 80/20 随机划分 |
| training set | 训练集 | 用于拟合模型参数 |
| validation set | 验证集 | 用于调超参数、选模型 |
| testing set | 测试集 | 严格保留，仅做最终评价 |
| three-way split | 三分法 | train / validation / test |
| generalizability | 泛化能力 | 在未见数据上的表现能力 |
| data leakage | 数据泄漏 | 测试集信息进入训练/调参 |
| overfitting | 过拟合 | 训练好、测试差；低偏差高方差 |
| underfitting | 欠拟合 | 训练与测试都差；高偏差低方差 |
| cross-validation (CV) | 交叉验证 | 多次重抽样训练与评价并取平均 |
| k-fold cross-validation | k 折交叉验证 | 分 $k$ 折轮流做测试集 |
| stratified cross-validation | 分层交叉验证 | 每折保持类别比例 |
| leave-one-out CV (LOOCV) | 留一交叉验证 | $k=N$ 的特例 |
| fold | 折 | k-fold 中的一份数据 |
| resample | 重抽样 | 多次划分得到的样本集 |
| hyperparameter | 超参数 | 训练前设定，如 $k$、正则化强度 |
| grid search | 网格搜索 | 遍历超参数组合选择最佳 |
| regularization | 正则化 | ridge、lasso、elastic net 等惩罚大系数 |
| feature selection | 特征选择 | 删除不相关/低信息量预测变量 |
| feature engineering | 特征工程 | 构造或加入有信息量的预测变量 |
| ensemble learning | 集成学习 | 组合多个算法/模型 |
| MAPE | 平均绝对百分比误差 | lower is better；真实值不能为 0 |
| $R^2$ | 决定系数 | 结果变异中被模型解释的比例 |

---

## 相关页面

- [Lecture 7 分类](07-classification.md)：k-NN、超参数 $k$、混淆矩阵、偏差—方差权衡
- [Lecture 5 回归](05-regression.md)：$R^2$、MAPE、OLS 结果表与回归系数解释
- [Lecture 9 主张与证据](09-claims-and-evidence.md)：如何把评价结果写成有证据、有限定的学术句子
- [期末复习总览](../期末复习讲义.md)
