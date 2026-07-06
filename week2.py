import pandas as pd

listings = pd.read_csv("combined_listings_residential.csv", low_memory=False)
sold = pd.read_csv("combined_sold_residential.csv", low_memory=False)



print("LISTINGS DATASET")
print("---------------------------")
print("Rows, Columns:", listings.shape)
print()

print("SOLD DATASET")
print("---------------------------")
print("Rows, Columns:", sold.shape)
print()



print("Listing Columns")
print(listings.columns)

print()

print("Sold Columns")
print(sold.columns)



print("\nListing Data Types")
print(listings.dtypes)

print("\nSold Data Types")
print(sold.dtypes)



print("\nUnique Listing Property Types")
print(listings["PropertyType"].unique())

print("\nUnique Sold Property Types")
print(sold["PropertyType"].unique())

listing_missing = listings.isnull().sum()
sold_missing = sold.isnull().sum()

print("\nListing Missing Values")
print(listing_missing)

print("\nSold Missing Values")
print(sold_missing)



listing_missing_percent = listings.isnull().mean() * 100
sold_missing_percent = sold.isnull().mean() * 100

print("\nListing Columns >90% Missing")
print(listing_missing_percent[listing_missing_percent > 90])

print("\nSold Columns >90% Missing")
print(sold_missing_percent[sold_missing_percent > 90])


fields = ["ClosePrice", "LivingArea", "DaysOnMarket"]

print("\nSold Numeric Summary")
print(sold[fields].describe(percentiles=[0.25,0.5,0.75,0.90,0.95,0.99]))


listings.to_csv("week2_listings.csv", index=False)
sold.to_csv("week2_sold.csv", index=False)

print("\nWeek 2 Complete!")