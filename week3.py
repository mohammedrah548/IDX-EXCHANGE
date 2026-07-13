import pandas as pd


listings = pd.read_csv("week2_listings.csv")
sold = pd.read_csv("week2_sold.csv")


url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=MORTGAGE30US"
mortgage = pd.read_csv(url)

mortgage.columns = ["date", "rate"]


mortgage["date"] = pd.to_datetime(mortgage["date"])


mortgage["year_month"] = mortgage["date"].dt.to_period("M")


mortgage = mortgage.groupby("year_month")["rate"].mean().reset_index()


sold["CloseDate"] = pd.to_datetime(sold["CloseDate"])
sold["year_month"] = sold["CloseDate"].dt.to_period("M")

listings["ListingContractDate"] = pd.to_datetime(listings["ListingContractDate"])
listings["year_month"] = listings["ListingContractDate"].dt.to_period("M")

sold = sold.merge(mortgage, on="year_month", how="left")
listings = listings.merge(mortgage, on="year_month", how="left")

print("Missing mortgage rates in Sold:", sold["rate"].isnull().sum())
print("Missing mortgage rates in Listings:", listings["rate"].isnull().sum())

print("\nSold Dataset")
print(sold[["CloseDate", "ClosePrice", "rate"]].head())

print("\nListings Dataset")
print(listings[["ListingContractDate", "ListPrice", "rate"]].head())


sold.to_csv("week3_sold.csv", index=False)
listings.to_csv("week3_listings.csv", index=False)

print("\nWeek 3 Complete!")
