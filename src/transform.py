import pandas as pd

def transform(df):

    # Rename columns
    df = df.rename(columns={
        "Order Date": "order_date",
        "Order ID": "order_id",
        "Product": "product",
        "Product_ean": "product_ean",
        "catÃ©gorie": "category",
        "Purchase Address": "purchase_address",
        "Quantity Ordered": "quantity_ordered",
        "Price Each": "price_each",
        "Cost price": "cost_price",
        "turnover": "turnover",
        "margin": "margin"
    })

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove rows with missing values
    df = df.dropna()

    # Convert data types
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["quantity_ordered"] = df["quantity_ordered"].astype(int)
    df["price_each"] = df["price_each"].astype(float)
    df["cost_price"] = df["cost_price"].astype(float)
    df["turnover"] = df["turnover"].astype(float)
    df["margin"] = df["margin"].astype(float)

    # Calculate profit
    df["profit"] = (
        df["price_each"] - df["cost_price"]
    ) * df["quantity_ordered"]

    return df