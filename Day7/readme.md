# Exploratory Data Analysis (EDA)

- Learn to summarize, describe, and visualize data.
- Detect distributions, correlations, and patterns.
- Prepare insights before modeling.



Correlation is the measure to determine the relation between two variables,
used to detect patterns and trends in data an to forecast occurences.

It quantifies how strong the relationship is b/w two variables
Higher the value of coefficient implies strong association.

Positive Correlation: Positive correlation indicates that two variables have a direct 
relationship. As one variable increases, the other variable also increases. For example, there is a positive correlation between height and weight. As people get taller, they also tend to weigh more.

Negative Correlation: Negative correlation indicates that two variables have an inverse
relationship. As one variable increases, the other variable decreases. For example, there is a negative correlation between price and demand. As the price of a product increases, the demand for that product decreases.

Zero Correlation: Zero correlation indicates that there is no relationship between 
two variables. The changes in one variable do not affect the other variable. For example, there is zero correlation between shoe size and intelligence.

**Brief on Conducting Correlation Analysis:**

1. **Identify Variables:** Choose two quantitative (numerical) variables you want to examine.
2. **Collect Data:** Gather reliable data for both variables from sources like surveys, experiments, or records.
3. **Select Correlation Type:** Use **Pearson’s correlation** for linear relationships between continuous data, or **Spearman’s/Kendall’s** for ranked or non-linear data.
4. **Calculate Coefficient:** Compute the correlation using software (e.g., Excel, Python, R) or the correlation formula.
5. **Interpret Results:**

   * Value **+1** → perfect positive relationship
   * Value **–1** → perfect negative relationship
   * Value **0** → no linear relationship

This helps understand how strongly and in what direction two variables are related.

        ∑(xi​−xˉ)∑(yi​−yˉ​)
r=  _________________________
       \sqrt ​∑(xi​−xˉ)^2(yi​−yˉ​)^​2

Where:

𝑥𝑖= individual values of variable X

𝑦𝑖 = individual values of variable Y

𝑥ˉ= mean of X

𝑦ˉ= mean of Y


| X | Y |
| - | - |
| 1 | 2 |
| 2 | 4 |
| 3 | 5 |
| 4 | 4 |
| 5 | 5 |

mean 𝑥ˉ=(1+2+3+4+5)/5 =3
mean yˉ =(2+4+5+4+5)/5=4


∑(X−Xˉ)(Y−Yˉ)=4+0+0+0+2=6
∑(X−Xˉ)2=4+1+0+1+4=10
∑(Y−Yˉ)2=4+0+1+0+1=6
apply formula = 0.77


**If outliers are not dealt with well they may cause errors.**

# Outliers 
Outliers are data point that are anomaly, a data point that significantly deviates from other observations in a dataset. Can arise because of measureemnt errors, natural variation or rare events and they can have a disproportionate impact on statistical analyses and ML models if not handled.

e.g.,
[10, 12, 11, 13, 12, 95]

95 is the outliers here.

# Causes of Outliers

- Data entry errors (e.g., typing mistakes)
- Measurement errors
- Natural variation (true extreme values)
- Sampling issues (data not representative)

Types of Outliers

**Global**
**Contextual**
**Collective**

| Method      | Works On           | Input                    | Use Case                                               |
| ----------- | ------------------ | ------------------------ | ------------------------------------------------------ |
| `map()`     | Series             | dict / function / Series | Element-wise mapping                                   |
| `apply()`   | Series / DataFrame | function                 | General transformations (can work on multiple columns) |
| `replace()` | Series / DataFrame | dict / list              | Simple substitution of values                          |

