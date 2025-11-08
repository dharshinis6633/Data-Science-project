from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import io
import base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

app = Flask(__name__)
app.secret_key = 'supermarket_analysis_key'

class WebSupermarketAnalyzer:
    def __init__(self):
        self.data = None
    
    def load_data(self, file):
        try:
            filename = file.filename.lower()
            if filename.endswith('.csv'):
                self.data = pd.read_csv(file)
            elif filename.endswith(('.xlsx', '.xls')):
                self.data = pd.read_excel(file)
            else:
                return False
            
            if self.data.empty:
                return False
            self.clean_data()
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def clean_data(self):
        if self.data is None:
            return
        self.data = self.data.drop_duplicates().dropna()
        if 'Price' in self.data.columns:
            self.data['Price'] = pd.to_numeric(self.data['Price'], errors='coerce')
        if 'TotalAmount' in self.data.columns:
            self.data['TotalAmount'] = pd.to_numeric(self.data['TotalAmount'], errors='coerce')
    
    def get_summary(self):
        if self.data is None:
            return {}
        
        summary = {
            'total_records': int(len(self.data)),
            'unique_customers': int(self.data['CustomerID'].nunique()) if 'CustomerID' in self.data.columns else 0,
            'total_sales': float(self.data['TotalAmount'].sum()) if 'TotalAmount' in self.data.columns else 0,
            'avg_purchase': float(self.data['TotalAmount'].mean()) if 'TotalAmount' in self.data.columns else 0
        }
        return summary
    
    def get_popular_product(self):
        if self.data is None or 'Product' not in self.data.columns:
            return None
        popular = self.data['Product'].value_counts()
        revenue = self.data.groupby('Product')['TotalAmount'].sum() if 'TotalAmount' in self.data.columns else None
        top_revenue = revenue.loc[popular.index[0]] if revenue is not None else 0
        return {
            'name': str(popular.index[0]), 
            'count': int(popular.iloc[0]),
            'revenue': float(top_revenue)
        }
    
    def get_top_customers(self):
        if self.data is None or 'CustomerID' not in self.data.columns or 'TotalAmount' not in self.data.columns:
            return []
        top_customers = self.data.groupby('CustomerID')['TotalAmount'].sum().nlargest(5)
        return [{'id': str(cid), 'total': float(amount)} for cid, amount in top_customers.items()]
    
    def get_product_analysis(self):
        if self.data is None or 'Product' not in self.data.columns:
            return []
        
        analysis = []
        
        # Revenue analysis
        if 'TotalAmount' in self.data.columns:
            product_revenue = self.data.groupby('Product')['TotalAmount'].sum().sort_values(ascending=False)
            for product, revenue in product_revenue.head(5).items():
                analysis.append({
                    'product': str(product),
                    'revenue': float(revenue),
                    'type': 'revenue'
                })
        
        return analysis
    

    
    def get_insights(self):
        if self.data is None:
            return []
        
        insights = []
        
        # Age group analysis
        if 'Age' in self.data.columns and 'TotalAmount' in self.data.columns:
            self.data['AgeGroup'] = pd.cut(self.data['Age'], bins=[0, 25, 40, 100], labels=['18-25', '26-40', '41+'])
            age_revenue = self.data.groupby('AgeGroup', observed=False)['TotalAmount'].sum()
            top_age_group = age_revenue.idxmax()
            insights.append(f"Age group {top_age_group} generates highest revenue (${age_revenue.max():.2f})")
        
        # Gender spending comparison
        if 'Gender' in self.data.columns and 'TotalAmount' in self.data.columns:
            gender_avg = self.data.groupby('Gender')['TotalAmount'].mean()
            if len(gender_avg) >= 2:
                diff = abs(gender_avg.iloc[0] - gender_avg.iloc[1])
                higher = gender_avg.idxmax()
                insights.append(f"{higher} shoppers spend ${diff:.2f} more on average")
        
        # Product insights
        if 'Product' in self.data.columns and 'TotalAmount' in self.data.columns:
            product_revenue = self.data.groupby('Product')['TotalAmount'].sum().sort_values(ascending=False)
            top_product = product_revenue.index[0]
            top_revenue = product_revenue.iloc[0]
            insights.append(f"'{top_product}' generates ${top_revenue:.2f} in total revenue")
            
            if len(product_revenue) > 1:
                second_product = product_revenue.index[1]
                revenue_diff = product_revenue.iloc[0] - product_revenue.iloc[1]
                insights.append(f"'{top_product}' outperforms '{second_product}' by ${revenue_diff:.2f}")
        
        # Product quantity insights
        if 'Product' in self.data.columns and 'Quantity' in self.data.columns:
            product_qty = self.data.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
            high_volume = product_qty.head(3)
            insights.append(f"Top 3 volume products: {', '.join(high_volume.index[:3])}")
        
        # Price analysis
        if 'Product' in self.data.columns and 'Price' in self.data.columns:
            avg_prices = self.data.groupby('Product')['Price'].mean().sort_values(ascending=False)
            premium_product = avg_prices.index[0]
            premium_price = avg_prices.iloc[0]
            insights.append(f"'{premium_product}' is the premium product at ${premium_price:.2f} average price")
        
        # Top customers
        if 'CustomerID' in self.data.columns and 'TotalAmount' in self.data.columns:
            top_customer = self.data.groupby('CustomerID')['TotalAmount'].sum().idxmax()
            top_amount = self.data.groupby('CustomerID')['TotalAmount'].sum().max()
            insights.append(f"Top customer {top_customer} spent ${top_amount:.2f} total")
        

        
        return insights
    
    def create_charts(self):
        if self.data is None:
            return None
        
        fig, axes = plt.subplots(2, 2, figsize=(12, 8))
        fig.suptitle('Supermarket Analysis Dashboard', fontsize=16)
        
        # Product sales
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
        
        # Sales trend
        if 'TotalAmount' in self.data.columns:
            axes[1,1].plot(range(len(self.data)), self.data['TotalAmount'].cumsum())
            axes[1,1].set_title('Cumulative Sales')
        
        plt.tight_layout()
        
        # Convert to base64
        img = io.BytesIO()
        plt.savefig(img, format='png', bbox_inches='tight')
        img.seek(0)
        chart_url = base64.b64encode(img.getvalue()).decode()
        plt.close()
        
        return chart_url

analyzer = WebSupermarketAnalyzer()
current_analysis = None

@app.route('/')
def index():
    return render_template('upload.html')

@app.route('/dashboard')
def dashboard():
    if not session.get('has_data') or current_analysis is None:
        return redirect(url_for('index'))
    return render_template('dashboard.html', data=current_analysis)

@app.route('/customers')
def customers():
    if not session.get('has_data') or current_analysis is None:
        return redirect(url_for('index'))
    return render_template('customers.html', data=current_analysis)

@app.route('/products')
def products():
    if not session.get('has_data') or current_analysis is None:
        return redirect(url_for('index'))
    return render_template('products.html', data=current_analysis)

@app.route('/insights')
def insights():
    if not session.get('has_data') or current_analysis is None:
        return redirect(url_for('index'))
    return render_template('insights.html', data=current_analysis)

@app.route('/reports')
def reports():
    if not session.get('has_data') or current_analysis is None:
        return redirect(url_for('index'))
    return render_template('reports.html', data=current_analysis)

@app.route('/upload', methods=['POST'])
def upload_file():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'})
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'})
        
        if not file.filename.lower().endswith(('.csv', '.xlsx', '.xls')):
            return jsonify({'error': 'Please upload a CSV or Excel file'})
        
        file.seek(0)
        
        if analyzer.load_data(file):
            summary = analyzer.get_summary()
            popular = analyzer.get_popular_product()
            insights = analyzer.get_insights()
            top_customers = analyzer.get_top_customers()
            product_analysis = analyzer.get_product_analysis()
            chart = analyzer.create_charts()
            
            # Store data in global variable for now
            global current_analysis
            current_analysis = {
                'summary': summary,
                'popular_product': popular,
                'insights': insights,
                'top_customers': top_customers,
                'product_analysis': product_analysis,
                'chart': chart
            }
            session['has_data'] = True
            
            return jsonify({
                'success': True,
                'redirect': '/dashboard'
            })
        else:
            return jsonify({'error': 'Failed to process CSV file. Check format.'})
    except Exception as e:
        return jsonify({'error': f'Upload error: {str(e)}'})

if __name__ == '__main__':
    app.run(debug=True)