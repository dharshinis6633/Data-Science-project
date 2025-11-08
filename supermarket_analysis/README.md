# 🛒 Supermarket Shopper Analysis

Simple data science tool for analyzing supermarket shopping data.

## Features

✅ **Data Upload** - Load CSV files  
✅ **Data Cleaning** - Remove duplicates/missing data  
✅ **Sales Analysis** - Product and customer insights  
✅ **Demographics** - Age and gender analysis  
✅ **Visualizations** - Charts and graphs  
✅ **Predictions** - Basic sales forecasting  
✅ **Insights** - Auto-generated summaries  

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the analyzer:**
   ```bash
   python main.py
   ```

3. **Use sample data:**
   - Enter: `sample_data.csv` when prompted
   - Or use your own CSV file

## CSV Format Expected

Your CSV should have columns like:
- `CustomerID` - Unique customer identifier
- `Age` - Customer age
- `Gender` - Male/Female
- `Product` - Product name
- `Quantity` - Items purchased
- `Price` - Unit price
- `TotalAmount` - Total spent

## Example Output

```
📊 DATA SUMMARY
Total Records: 20
Unique Customers: 10
Total Sales: $117.85
Average Purchase: $5.89

🏆 Most Popular Product: Milk (5 purchases)

💡 KEY INSIGHTS
1. Average customer age is 32 years
2. 'Milk' is the most purchased item
3. 4 customers are high-value shoppers
```

Perfect for beginners learning data science!