import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv("medical_examination.csv")

# 2
df['overweight'] = ((df["weight"] / ((df["height"] / 100) ** 2)) > 25).astype(int)

# 3
def normalize(column):
    if column == 1:
       return  0
    elif column != 1:
        return 1
df["cholesterol"] = df["cholesterol"].apply(normalize)
df["gluc"] = df["gluc"].apply(normalize)
df.head()

# 4
def draw_cat_plot():
    # 5
    df_cat = pd.melt(
    df,
    id_vars=["cardio"],
    value_vars=["cholesterol", "gluc", "smoke", "alco", "active", "overweight"],
    value_name="value",
    var_name="variable"
)
    # 6
    df_cat = df_cat.groupby(["cardio", "variable", "value"]) \
    .size()\
    .reset_index(name="total")
    

    # 7
    g = sns.catplot(
        data=df_cat,
        x= "variable",
        y="total",
        hue="value",
        col="cardio",
        kind="bar"
        )


    # 8
    fig= g.figure


    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # 12
    corr = round(df_heat.corr(), 1)

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))



    # 14
    fig, ax = plt.subplots(figsize=(15, 10))
    

    # 15
    sns.heatmap(corr, annot=True, mask=mask, ax=ax, fmt=".1f" )


    # 16
    fig.savefig('heatmap.png')
    return fig
