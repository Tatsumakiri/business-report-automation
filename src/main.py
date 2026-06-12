import pandas as pd
from pathlib import Path
from openpyxl.utils import get_column_letter

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "sample_orders.csv"
OUTPUT_PATH = BASE_DIR / "output" / "business_report.xlsx"

def main():
    # 1. Load data
    df = pd.read_csv(DATA_PATH)

    # 2. Data cleaning
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df["Order Month"] = df["Order Date"].dt.to_period("M").astype(str)

    # 3. Monthly sales summary
    monthly_sales = (
        df.groupby("Order Month")["Amount"]
        .sum()
        .reset_index()
        .rename(columns={"Amount": "Monthly Sales"})
    )

    # 4. Monthly x Category sales summary
    monthly_category_sales = pd.pivot_table(
        df,
        index="Order Month",
        columns="Category",
        values="Amount",
        aggfunc="sum",
        fill_value=0
    )

    # 5. Product sales ranking
    product_ranking = (
        df.groupby("Product Name")["Amount"]
        .sum()
        .reset_index()
        .rename(columns={"Amount": "Total Sales"})
        .sort_values("Total Sales", ascending=False)
    )
    product_ranking["Sales Rank"] = product_ranking["Total Sales"].rank(
        ascending=False,
        method="dense"
    ).astype(int)

    # 6. Customer analysis
    customer_analysis = (
        df.groupby("Customer ID")
        .agg(
            Total_Amount=("Amount", "sum"),
            Order_Count=("Order ID", "count"),
            Average_Order_Amount=("Amount", "mean")
        )
        .reset_index()
        .sort_values("Total_Amount", ascending=False)
    )

    # 7. Export report to Excel
       # 7. Export report to Excel
    with pd.ExcelWriter(OUTPUT_PATH, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Cleaned Data", index=False)
        monthly_sales.to_excel(writer, sheet_name="Monthly Sales", index=False)
        monthly_category_sales.to_excel(writer, sheet_name="Monthly Category")
        product_ranking.to_excel(writer, sheet_name="Product Ranking", index=False)
        customer_analysis.to_excel(writer, sheet_name="Customer Analysis", index=False)

        # Adjust column widths
        for sheet_name, worksheet in writer.sheets.items():
            for column_cells in worksheet.columns:
                max_length = 0
                column_index = column_cells[0].column
                column_letter = get_column_letter(column_index)

                for cell in column_cells:
                    if cell.value is not None:
                        cell_length = len(str(cell.value))
                        max_length = max(max_length, cell_length)

                worksheet.column_dimensions[column_letter].width = max_length + 3
if __name__ == "__main__":
    main()
