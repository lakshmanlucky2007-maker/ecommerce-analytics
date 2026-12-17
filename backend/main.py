from fastapi import FastAPI
import pandas as pd

app = FastAPI(
    title="E-Commerce Analytics API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "E-commerce Analytics API is running",
        "status": "success"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ecommerce-analytics",
        "version": "1.0.0"
    }

@app.get("/sales")
def get_sales():
    df = pd.read_csv("data/products_sales.csv")
    return df.to_dict(orient="records")

@app.get("/summary")
def get_summary():
    df = pd.read_csv("data/products_sales.csv")

    return {
        "total_orders": int(len(df)), "total_revenue": float(df["Total_Revenue"].sum()),
        "total_profit": float(df["Total_Profit"].sum()), "average_order_value": float(df["Total_Revenue"].mean())
    }

@app.get("/category-sales")
def category_sales():
    df = pd.read_csv("data/products_sales.csv")

    result = df.groupby("Category")["Total_Revenue"].sum()

    return result.to_dict()

@app.get("/region-sales")
def region_sales():
    df = pd.read_csv("data/products_sales.csv")
    result = df.groupby("Region")["Total_Revenue"].sum()
    return result.to_dict()

@app.get("/best-selling-products")
def best_selling_products():
    df = pd.read_csv("data/products_sales.csv")
    result = (
        df.groupby("Product")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        )
    return result.to_dict()

@app.get("/payment-methods")
def payment_methods():
    df = pd.read_csv("data/products_sales.csv")
    result = (
        df.groupby("Payment_Method")["Total_Revenue"]
        .sum()
        .sort_values(ascending=False)
    )
    return result.to_dict()

@app.get("/monthly-sales")
def monthly_sales():
    df = pd.read_csv("data/products_sales.csv")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], format="mixed")
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    result =(
        df.groupby("Month")["Total_Revenue"]
        .sum()
        .sort_index()
    )
    return result.to_dict()

@app.get("/sales/filter")
def filter_sales(satrt_date: str | None = None, end_date: str |None = None):
    df = pd.read_csv("data/products_sales.csv")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], format="mixed")

    if satrt_date:
        df = df[df["Order_Date"] >= pd.to_datetime(Start_date)]
    if end_date:
        df = df[df["Order_Date"] <= pd.to_datetime(end_date)]

    df["Order_Date"] = df["Order_Date"].dt.strftime("%Y-%m-%d")
    return df.to_dict(orient="records")