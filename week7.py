import pandas as pd

sold = pd.read_csv("week6_feature_engineering.csv", low_memory=False)

print("Rows before filtering:", len(sold))

columns = ["ClosePrice", "LivingArea", "DaysOnMarket"]

for column in columns:

    Q1 = sold[column].quantile(0.25)
    Q3 = sold[column].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    sold[column + "_outlier"] = (
        (sold[column] < lower) |
        (sold[column] > upper)
    )

    print(column, "outliers:", sold[column + "_outlier"].sum())


sold_clean = sold[
    (sold["ClosePrice_outlier"] == False) &
    (sold["LivingArea_outlier"] == False) &
    (sold["DaysOnMarket_outlier"] == False)
]

print("\nRows after filtering:", len(sold_clean))

for column in columns:
    print("\n", column)
    print("Median before:", sold[column].median())
    print("Median after:", sold_clean[column].median())


sold.to_csv("week7_full_flagged.csv", index=False)
sold_clean.to_csv("week7_clean_filtered.csv", index=False)

print("\nWeek 7 Complete!")