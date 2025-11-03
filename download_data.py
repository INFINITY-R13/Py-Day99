"""
Script to download space mission data.
You can use this to fetch data from various sources.
"""

import pandas as pd

def create_sample_data():
    """Create a sample dataset if you don't have the actual data yet."""
    print("Creating sample space missions data...")
    
    # This is just sample data - replace with actual data source
    data = {
        'Date': ['1957-10-04', '1961-04-12', '1969-07-16', '1981-04-12'],
        'Company Name': ['USSR', 'USSR', 'NASA', 'NASA'],
        'Mission Status': ['Success', 'Success', 'Success', 'Success'],
        'Rocket': ['Sputnik 8K71PS', 'Vostok-K', 'Saturn V', 'Space Shuttle'],
        'Price': [None, None, 185.0, 196.0]
    }
    
    df = pd.DataFrame(data)
    df.to_csv('space_missions.csv', index=False)
    print("Sample data created: space_missions.csv")
    print("\nReplace this with actual space mission data!")
    print("You can find datasets at:")
    print("- Kaggle: https://www.kaggle.com/datasets")
    print("- NASA Open Data: https://data.nasa.gov/")
    print("- Space Launch Report: http://www.spacelaunchreport.com/")

if __name__ == "__main__":
    create_sample_data()
