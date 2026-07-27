import pandas as pd

sold = pd.read_csv("week4_sold_clean.csv", low_memory=False)
listings = pd.read_csv("week4_listings_clean.csv", low_memory=False)

sold["CloseDate"] = pd.to_datetime(sold["CloseDate"])
sold["ListingContractDate"] = pd.to_datetime(sold["ListingContractDate"])
sold["PurchaseContractDate"] = pd.to_datetime(sold["PurchaseContractDate"])


sold["PricePerSqFt"] = sold["ClosePrice"] / sold["LivingArea"]

sold["CloseToListRatio"] = sold["ClosePrice"] / sold["OriginalListPrice"]

sold["Year"] = sold["CloseDate"].dt.year
sold["Month"] = sold["CloseDate"].dt.month
sold["YearMonth"] = sold["CloseDate"].dt.to_period("M")

sold["ListingToContractDays"] = (
    sold["PurchaseContractDate"] -
    sold["ListingContractDate"]
).dt.days

sold["ContractToCloseDays"] = (
    sold["CloseDate"] -
    sold["PurchaseContractDate"]
).dt.days

print("Average Price Per Sq Ft:")
print(sold["PricePerSqFt"].describe())

print("\nAverage Close/List Ratio:")
print(sold["CloseToListRatio"].describe())

print("\nListing to Contract Days:")
print(sold["ListingToContractDays"].describe())

print("\nContract to Close Days:")
print(sold["ContractToCloseDays"].describe())

sold.to_csv("week6_feature_engineering.csv", index=False)

print("\nWeek 6 Complete!")