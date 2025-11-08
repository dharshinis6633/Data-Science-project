from main import SupermarketAnalyzer

# Demo script that runs automatically
analyzer = SupermarketAnalyzer()

print("SUPERMARKET SHOPPER ANALYSIS")
print("=" * 40)

if analyzer.load_data("sample_data.csv"):
    analyzer.clean_data()
    analyzer.data_summary()
    analyzer.sales_analysis()
    analyzer.popular_product()
    analyzer.demographic_analysis()
    analyzer.simple_prediction()
    analyzer.generate_insights()
    print("\nDemo completed! Run 'python main.py' for interactive mode.")