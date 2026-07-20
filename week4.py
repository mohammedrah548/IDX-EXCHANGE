import pandas as pd

sold = pd.read_csv("week3_sold.csv", low_memory=False)
listings = pd.read_csv("week3_listings.csv", low_memory=False)

print("Sold rows before cleaning:", len(sold))
print("Listing rows before cleaning:", len(listings))


sold["CloseDate"] = pd.to_datetime(sold["CloseDate"], errors="coerce")
sold["PurchaseContractDate"] = pd.to_datetime(
    sold["PurchaseContractDate"],
    errors="coerce"
)
sold["ListingContractDate"] = pd.to_datetime(
    sold["ListingContractDate"],
    errors="coerce"
)
sold["ContractStatusChangeDate"] = pd.to_datetime(
    sold["ContractStatusChangeDate"],
    errors="coerce"
)


listings["ListingContractDate"] = pd.to_datetime(
    listings["ListingContractDate"],
    errors="coerce"
)
listings["ContractStatusChangeDate"] = pd.to_datetime(
    listings["ContractStatusChangeDate"],
    errors="coerce"
)

sold["ClosePrice"] = pd.to_numeric(sold["ClosePrice"], errors="coerce")
sold["LivingArea"] = pd.to_numeric(sold["LivingArea"], errors="coerce")
sold["DaysOnMarket"] = pd.to_numeric(sold["DaysOnMarket"], errors="coerce")
sold["BedroomsTotal"] = pd.to_numeric(sold["BedroomsTotal"], errors="coerce")
sold["BathroomsTotalInteger"] = pd.to_numeric(
    sold["BathroomsTotalInteger"],
    errors="coerce"
)


sold["invalid_close_price"] = sold["ClosePrice"] <= 0
sold["invalid_living_area"] = sold["LivingArea"] <= 0
sold["invalid_days_on_market"] = sold["DaysOnMarket"] < 0
sold["invalid_bedrooms"] = sold["BedroomsTotal"] < 0
sold["invalid_bathrooms"] = sold["BathroomsTotalInteger"] < 0


sold["listing_after_close_flag"] = (
    sold["ListingContractDate"] > sold["CloseDate"]
)

sold["purchase_after_close_flag"] = (
    sold["PurchaseContractDate"] > sold["CloseDate"]
)

sold["negative_timeline_flag"] = (
    sold["PurchaseContractDate"] < sold["ListingContractDate"]
)


sold["missing_coordinates"] = (
    sold["Latitude"].isnull() |
    sold["Longitude"].isnull()
)

sold["zero_coordinates"] = (
    (sold["Latitude"] == 0) |
    (sold["Longitude"] == 0)
)

sold["positive_longitude"] = sold["Longitude"] > 0


print("\nInvalid close prices:", sold["invalid_close_price"].sum())
print("Invalid living areas:", sold["invalid_living_area"].sum())
print("Negative days on market:", sold["invalid_days_on_market"].sum())
print("Negative bedrooms:", sold["invalid_bedrooms"].sum())
print("Negative bathrooms:", sold["invalid_bathrooms"].sum())

print("\nListings after close:", sold["listing_after_close_flag"].sum())
print("Purchases after close:", sold["purchase_after_close_flag"].sum())
print("Negative timelines:", sold["negative_timeline_flag"].sum())

print("\nMissing coordinates:", sold["missing_coordinates"].sum())
print("Zero coordinates:", sold["zero_coordinates"].sum())
print("Positive longitudes:", sold["positive_longitude"].sum())


sold_clean = sold[
    (sold["ClosePrice"] > 0) &
    (sold["LivingArea"] > 0) &
    (sold["DaysOnMarket"] >= 0) &
    (sold["BedroomsTotal"] >= 0) &
    (sold["BathroomsTotalInteger"] >= 0)
]


print("\nSold rows after cleaning:", len(sold_clean))
print("Listing rows after cleaning:", len(listings))

print("\nSold data types:")
print(
    sold_clean[
        [
            "CloseDate",
            "PurchaseContractDate",
            "ListingContractDate",
            "ClosePrice",
            "LivingArea",
            "DaysOnMarket"
        ]
    ].dtypes
)


sold_clean.to_csv("week4_sold_clean.csv", index=False)
listings.to_csv("week4_listings_clean.csv", index=False)

print("\nWeek 4 Complete!")