import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
import numpy as np

class SupermarketAnalyzer:
    def __init__(self):
        self.data = None
        
    def load_data(self, file_path):
        """Load CSV data"""
        try:
            self.data = pd.read_csv(file_path)
            print(f"Data loaded successfully! {len(self.data)} records found.")
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def clean_data(self):
        """Basic data cleaning"""
        if self.data is None:
            return
        
        # Remove duplicates and missing values
        original_count = len(self.data)
        self.data = self.data.drop_duplicates()
        self.data = self.data.dropna()
        
        print(f"Cleaned data: Removed {original_count - len(self.data)} rows")
        
        # Convert data types if needed
        if 'Price' in self.data.columns:
            self.data['Price'] = pd.to_numeric(self.data['Price'], errors='coerce')
        if 'TotalAmount' in self.data.columns:
            self.data['TotalAmount'] = pd.to_numeric(self.data['TotalAmount'], errors='coerce')
    
    def data_summary(self):
        """Show basic data summary"""
        if self.data is None:
            return
        
        print("\nDATA SUMMARY")
        print("=" * 30)
        print(f"Total Records: {len(self.data)}")
        
        if 'CustomerID' in self.data.columns:
            print(f"Unique Customers: {self.data['CustomerID'].nunique()}")
        
        if 'TotalAmount' in self.data.columns:
            total_sales = self.data['TotalAmount'].sum()
            avg_purchase = self.data['TotalAmount'].mean()
            print(f"Total Sales: ${total_sales:,.2f}")
            print(f"Average Purchase: ${avg_purchase:.2f}")
    
    def sales_analysis(self):
        """Analyze sales data"""
        if self.data is None:
            return
        
        print("\nSALES ANALYSIS")
        print("=" * 30)
        
        # Product sales
        if 'Product' in self.data.columns and 'TotalAmount' in self.data.columns:
            product_sales = self.data.groupby('Product')['TotalAmount'].sum().sort_values(ascending=False)
            print("\nTop 5 Products by Sales:")
            print(product_sales.head())
        
        # Customer spending
        if 'CustomerID' in self.data.columns and 'TotalAmount' in self.data.columns:
            customer_spending = self.data.groupby('CustomerID')['TotalAmount'].sum().sort_values(ascending=False)
            print(f"\nTop Spender: Customer {customer_spending.index[0]} (${customer_spending.iloc[0]:.2f})")
    
    def popular_product(self):
        """Find most popular product"""
        if self.data is None or 'Product' not in self.data.columns:
            return
        
        if 'Quantity' in self.data.columns:
            popular = self.data.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
            print(f"\nMost Popular Product: {popular.index[0]} ({popular.iloc[0]} units sold)")
        else:
            popular = self.data['Product'].value_counts()
            print(f"\nMost Popular Product: {popular.index[0]} ({popular.iloc[0]} purchases)")
    
    def demographic_analysis(self):
        """Analyze by gender and age"""
        if self.data is None:
            return
        
        print("\nDEMOGRAPHIC ANALYSIS")
        print("=" * 30)
        
        # Gender analysis
        if 'Gender' in self.data.columns and 'TotalAmount' in self.data.columns:
            gender_spending = self.data.groupby('Gender')['TotalAmount'].mean()
            print("\nAverage Spending by Gender:")
            for gender, amount in gender_spending.items():
                print(f"{gender}: ${amount:.2f}")
        
        # Age analysis
        if 'Age' in self.data.columns and 'TotalAmount' in self.data.columns:
            self.data['AgeGroup'] = pd.cut(self.data['Age'], 
                                         bins=[0, 25, 35, 50, 100], 
                                         labels=['18-25', '26-35', '36-50', '50+'])
            age_spending = self.data.groupby('AgeGroup')['TotalAmount'].mean()
            print("\nAverage Spending by Age Group:")
            for age, amount in age_spending.items():
                print(f"{age}: ${amount:.2f}")
    
    def create_visualizations(self):
        """Create simple charts"""
        if self.data is None:
            return
        
        plt.style.use('default')
        fig, axes = plt.subplots(2, 2, figsize=(12, 8))
        fig.suptitle('Supermarket Analysis Dashboard', fontsize=16)
        
        # Product sales chart
        if 'Product' in self.data.columns and 'TotalAmount' in self.data.columns:
            product_sales = self.data.groupby('Product')['TotalAmount'].sum().head(5)
            axes[0,0].bar(product_sales.index, product_sales.values)
            axes[0,0].set_title('Top 5 Products by Sales')
            axes[0,0].tick_params(axis='x', rotation=45)
        
        # Gender spending
        if 'Gender' in self.data.columns and 'TotalAmount' in self.data.columns:
            gender_data = self.data.groupby('Gender')['TotalAmount'].sum()
            axes[0,1].pie(gender_data.values, labels=gender_data.index, autopct='%1.1f%%')
            axes[0,1].set_title('Sales by Gender')
        
        # Age distribution
        if 'Age' in self.data.columns:
            axes[1,0].hist(self.data['Age'], bins=10, edgecolor='black')
            axes[1,0].set_title('Age Distribution')
            axes[1,0].set_xlabel('Age')
        
        # Sales trend (if date available)
        if 'TotalAmount' in self.data.columns:
            axes[1,1].plot(range(len(self.data)), self.data['TotalAmount'].cumsum())
            axes[1,1].set_title('Cumulative Sales')
            axes[1,1].set_xlabel('Transaction Number')
        
        plt.tight_layout()
        plt.show()
    
    def simple_prediction(self):
        """Basic sales prediction"""
        if self.data is None or 'TotalAmount' not in self.data.columns:
            return
        
        # Simple linear regression on transaction sequence
        X = np.array(range(len(self.data))).reshape(-1, 1)
        y = self.data['TotalAmount'].values
        
        model = LinearRegression()
        model.fit(X, y)
        
        # Predict next 30 transactions
        future_X = np.array(range(len(self.data), len(self.data) + 30)).reshape(-1, 1)
        predictions = model.predict(future_X)
        
        predicted_total = predictions.sum()
        print(f"\nPREDICTION: Next 30 transactions expected sales: ${predicted_total:.2f}")
    
    def generate_insights(self):
        """Generate summary insights"""
        if self.data is None:
            return
        
        print("\nKEY INSIGHTS")
        print("=" * 30)
        
        insights = []
        
        # Age insights
        if 'Age' in self.data.columns:
            avg_age = self.data['Age'].mean()
            insights.append(f"Average customer age is {avg_age:.0f} years")
        
        # Product insights
        if 'Product' in self.data.columns:
            top_product = self.data['Product'].value_counts().index[0]
            insights.append(f"'{top_product}' is the most purchased item")
        
        # Sales insights
        if 'TotalAmount' in self.data.columns:
            high_spenders = (self.data['TotalAmount'] > self.data['TotalAmount'].quantile(0.8)).sum()
            insights.append(f"{high_spenders} customers are high-value shoppers")
        
        for i, insight in enumerate(insights, 1):
            print(f"{i}. {insight}")

def main():
    analyzer = SupermarketAnalyzer()
    
    print("SUPERMARKET SHOPPER ANALYSIS")
    print("=" * 40)
    
    # Get file path from user
    file_path = input("Enter CSV file path: ").strip()
    
    if analyzer.load_data(file_path):
        analyzer.clean_data()
        analyzer.data_summary()
        analyzer.sales_analysis()
        analyzer.popular_product()
        analyzer.demographic_analysis()
        analyzer.simple_prediction()
        analyzer.generate_insights()
        
        # Ask if user wants visualizations
        show_charts = input("\nShow charts? (y/n): ").lower() == 'y'
        if show_charts:
            analyzer.create_visualizations()

if __name__ == "__main__":
    main()