import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

def load_data(filepath):
    """Load space mission data from CSV file."""
    df = pd.read_csv(filepath)
    return df

def clean_data(df):
    """Clean and prepare the data for analysis."""
    # Convert date column to datetime
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        df['Year'] = df['Date'].dt.year
        df['Month'] = df['Date'].dt.month
    
    # Remove rows with missing critical data
    df = df.dropna(subset=['Date'])
    
    return df

def missions_over_time(df):
    """Analyze missions over time."""
    missions_per_year = df.groupby('Year').size()
    
    plt.figure(figsize=(14, 6))
    plt.plot(missions_per_year.index, missions_per_year.values, marker='o', linewidth=2)
    plt.title('Space Missions Over Time (1957 onwards)', fontsize=16, fontweight='bold')
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Number of Missions', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('missions_over_time.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return missions_per_year

def missions_by_country(df):
    """Analyze missions by country/organization."""
    if 'Company Name' in df.columns:
        country_col = 'Company Name'
    elif 'Organisation' in df.columns:
        country_col = 'Organisation'
    elif 'Country' in df.columns:
        country_col = 'Country'
    else:
        print("No country/organization column found")
        return None
    
    missions_by_org = df[country_col].value_counts().head(10)
    
    plt.figure(figsize=(12, 8))
    missions_by_org.plot(kind='barh', color='steelblue')
    plt.title('Top 10 Organizations by Number of Missions', fontsize=16, fontweight='bold')
    plt.xlabel('Number of Missions', fontsize=12)
    plt.ylabel('Organization', fontsize=12)
    plt.tight_layout()
    plt.savefig('missions_by_organization.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return missions_by_org

def mission_status_analysis(df):
    """Analyze mission success rates."""
    if 'Status Mission' in df.columns:
        status_col = 'Status Mission'
    elif 'Mission Status' in df.columns:
        status_col = 'Mission Status'
    elif 'Status' in df.columns:
        status_col = 'Status'
    else:
        print("No status column found")
        return None
    
    status_counts = df[status_col].value_counts()
    
    plt.figure(figsize=(10, 8))
    colors = sns.color_palette("Set2", len(status_counts))
    plt.pie(status_counts.values, labels=status_counts.index, autopct='%1.1f%%', 
            startangle=90, colors=colors)
    plt.title('Mission Status Distribution', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('mission_status.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return status_counts

def missions_by_decade(df):
    """Analyze missions grouped by decade."""
    df['Decade'] = (df['Year'] // 10) * 10
    missions_per_decade = df.groupby('Decade').size()
    
    plt.figure(figsize=(12, 6))
    missions_per_decade.plot(kind='bar', color='coral')
    plt.title('Space Missions by Decade', fontsize=16, fontweight='bold')
    plt.xlabel('Decade', fontsize=12)
    plt.ylabel('Number of Missions', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('missions_by_decade.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return missions_per_decade

def cost_analysis(df):
    """Analyze mission costs if available."""
    if 'Price' in df.columns:
        cost_col = 'Price'
    elif 'Cost' in df.columns:
        cost_col = 'Cost'
    else:
        print("No cost column found")
        return None
    
    # Remove missing values and convert to numeric
    df_cost = df[df[cost_col].notna()].copy()
    df_cost[cost_col] = pd.to_numeric(df_cost[cost_col], errors='coerce')
    df_cost = df_cost[df_cost[cost_col] > 0]
    
    if len(df_cost) == 0:
        print("No valid cost data available")
        return None
    
    plt.figure(figsize=(14, 6))
    plt.scatter(df_cost['Year'], df_cost[cost_col], alpha=0.6, s=50)
    plt.title('Mission Costs Over Time', fontsize=16, fontweight='bold')
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Cost (Million USD)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('mission_costs.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df_cost[[cost_col, 'Year']]

def main():
    """Main analysis pipeline."""
    print("=" * 60)
    print("SPACE MISSIONS ANALYSIS (1957 onwards)")
    print("=" * 60)
    
    # Load data
    filepath = 'space_missions.csv'
    print(f"\nLoading data from {filepath}...")
    df = load_data(filepath)
    print(f"Loaded {len(df)} missions")
    
    # Clean data
    print("\nCleaning data...")
    df = clean_data(df)
    print(f"After cleaning: {len(df)} missions")
    
    # Display basic info
    print("\n" + "=" * 60)
    print("DATA OVERVIEW")
    print("=" * 60)
    print(f"Date range: {df['Year'].min()} - {df['Year'].max()}")
    print(f"\nColumns: {', '.join(df.columns.tolist())}")
    
    # Run analyses
    print("\n" + "=" * 60)
    print("ANALYSIS 1: Missions Over Time")
    print("=" * 60)
    missions_per_year = missions_over_time(df)
    print(f"Peak year: {missions_per_year.idxmax()} with {missions_per_year.max()} missions")
    
    print("\n" + "=" * 60)
    print("ANALYSIS 2: Missions by Organization")
    print("=" * 60)
    missions_by_country(df)
    
    print("\n" + "=" * 60)
    print("ANALYSIS 3: Mission Status")
    print("=" * 60)
    mission_status_analysis(df)
    
    print("\n" + "=" * 60)
    print("ANALYSIS 4: Missions by Decade")
    print("=" * 60)
    missions_by_decade(df)
    
    print("\n" + "=" * 60)
    print("ANALYSIS 5: Cost Analysis")
    print("=" * 60)
    cost_analysis(df)
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE!")
    print("=" * 60)
    print("Check the generated PNG files for visualizations.")

if __name__ == "__main__":
    main()
