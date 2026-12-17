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