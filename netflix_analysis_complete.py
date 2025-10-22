# -------------------------------------------------------
# Netflix Dataset Analysis - Complete Project
# Content Trends Analysis for Strategic Recommendations
# -------------------------------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# Setup visualization style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 7)
plt.rcParams['font.size'] = 10

print("="*70)
print("NETFLIX DATASET ANALYSIS - CONTENT TRENDS ANALYSIS")
print("="*70)

# -------------------------------------------------------
# 1. LOAD DATASET
# -------------------------------------------------------
print("\n[1] LOADING DATASET...")
df = pd.read_csv("Netflix Dataset (1).csv")

print(f"✓ Dataset loaded successfully")
print(f"  - Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"  - Columns: {', '.join(df.columns.tolist())}")

# -------------------------------------------------------
# 2. DATA EXPLORATION
# -------------------------------------------------------
print("\n[2] DATA EXPLORATION")
print("-" * 70)
print("\nDataset Info:")
print(df.info())

print("\n\nMissing Values:")
missing = df.isnull().sum()
missing_pct = (missing / len(df)) * 100
missing_df = pd.DataFrame({
    'Column': missing.index,
    'Missing Count': missing.values,
    'Percentage': missing_pct.values
})
print(missing_df[missing_df['Missing Count'] > 0])

print("\n\nFirst 5 Rows:")
print(df.head())

# -------------------------------------------------------
# 3. DATA CLEANING
# -------------------------------------------------------
print("\n[3] DATA CLEANING...")

# Convert Release_Date to datetime
df['Release_Date'] = pd.to_datetime(df['Release_Date'], errors='coerce')

# Extract Year
df['Year'] = df['Release_Date'].dt.year

# Handle missing values
df['Director'] = df['Director'].fillna("Unknown")
df['Cast'] = df['Cast'].fillna("Unknown")
df['Country'] = df['Country'].fillna("Unknown")
df['Rating'] = df['Rating'].fillna("Not Rated")

# Extract Main Genre (first genre listed in 'Type')
df['Main_Genre'] = df['Type'].apply(lambda x: x.split(",")[0].strip() if pd.notnull(x) else "Unknown")

# Extract all genres for detailed analysis
df['All_Genres'] = df['Type'].apply(lambda x: [g.strip() for g in x.split(",")] if pd.notnull(x) else [])

print("✓ Data cleaning completed")
print(f"  - Date conversion: Release_Date → Year")
print(f"  - Missing values handled")
print(f"  - Main genre extracted")

# -------------------------------------------------------
# 4. STATISTICAL SUMMARY
# -------------------------------------------------------
print("\n[4] STATISTICAL SUMMARY")
print("-" * 70)

print("\n📊 Category Distribution:")
category_dist = df['Category'].value_counts()
print(category_dist)
print(f"\nMovies: {category_dist['Movie']/len(df)*100:.1f}%")
print(f"TV Shows: {category_dist['TV Show']/len(df)*100:.1f}%")

print("\n📊 Top 10 Countries:")
print(df['Country'].value_counts().head(10))

print("\n📊 Top 10 Genres:")
print(df['Main_Genre'].value_counts().head(10))

print("\n📊 Year Range:")
print(f"From {int(df['Year'].min())} to {int(df['Year'].max())}")

print("\n📊 Top 10 Ratings:")
print(df['Rating'].value_counts().head(10))

# -------------------------------------------------------
# 5. VISUALIZATIONS
# -------------------------------------------------------
print("\n[5] GENERATING VISUALIZATIONS...")

# Visualization 1: Movies vs TV Shows Over Time
print("\n  → Creating: Movies vs TV Shows Trend (Line Chart)")
content_trend = df.groupby(['Year', 'Category']).size().reset_index(name='Count')

plt.figure(figsize=(14, 6))
sns.lineplot(data=content_trend, x='Year', y='Count', hue='Category', marker='o', linewidth=2.5)
plt.title("Movies vs TV Shows Released per Year on Netflix", fontsize=16, fontweight='bold')
plt.xlabel("Year", fontsize=12)
plt.ylabel("Number of Titles", fontsize=12)
plt.legend(title="Category", fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('1_movies_vs_tvshows_trend.png', dpi=300, bbox_inches='tight')
plt.show()

# Visualization 2: Category Distribution (Pie Chart)
print("  → Creating: Category Distribution (Pie Chart)")
plt.figure(figsize=(10, 8))
colors = ['#E50914', '#221f1f']
explode = (0.05, 0)
plt.pie(category_dist.values, labels=category_dist.index, autopct='%1.1f%%', 
        startangle=90, colors=colors, explode=explode, textprops={'fontsize': 12})
plt.title("Netflix Content: Movies vs TV Shows", fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('2_category_distribution.png', dpi=300, bbox_inches='tight')
plt.show()

# Visualization 3: Top 15 Genres
print("  → Creating: Top 15 Genres (Bar Chart)")
top_genres = df['Main_Genre'].value_counts().head(15)

plt.figure(figsize=(12, 8))
sns.barplot(y=top_genres.index, x=top_genres.values, palette="viridis")
plt.title("Top 15 Genres on Netflix", fontsize=16, fontweight='bold')
plt.xlabel("Number of Titles", fontsize=12)
plt.ylabel("Genre", fontsize=12)
plt.tight_layout()
plt.savefig('3_top_genres.png', dpi=300, bbox_inches='tight')
plt.show()

# Visualization 4: Top 10 Countries
print("  → Creating: Top 10 Countries (Horizontal Bar Chart)")
top_countries_data = df['Country'].value_counts().head(10)

plt.figure(figsize=(12, 7))
sns.barplot(y=top_countries_data.index, x=top_countries_data.values, palette="rocket")
plt.title("Top 10 Countries Contributing to Netflix Content", fontsize=16, fontweight='bold')
plt.xlabel("Number of Titles", fontsize=12)
plt.ylabel("Country", fontsize=12)
plt.tight_layout()
plt.savefig('4_top_countries.png', dpi=300, bbox_inches='tight')
plt.show()

# Visualization 5: Movies vs TV Shows by Country (Stacked Bar)
print("  → Creating: Movies vs TV Shows by Country (Stacked Bar)")
top_10_countries = df['Country'].value_counts().head(10).index
country_data = df[df['Country'].isin(top_10_countries)]
stacked = country_data.groupby(['Country', 'Category']).size().unstack(fill_value=0)

plt.figure(figsize=(14, 7))
stacked.plot(kind='bar', stacked=True, color=['#E50914', '#221f1f'], width=0.7)
plt.title("Movies vs TV Shows by Country (Top 10 Countries)", fontsize=16, fontweight='bold')
plt.xlabel("Country", fontsize=12)
plt.ylabel("Number of Titles", fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.legend(title="Category", fontsize=11)
plt.tight_layout()
plt.savefig('5_country_category_distribution.png', dpi=300, bbox_inches='tight')
plt.show()

# Visualization 6: Genre Trends Over Time
print("  → Creating: Genre Trends Over Time (Line Chart)")
popular_genres = df['Main_Genre'].value_counts().head(5).index
genre_trends = df[df['Main_Genre'].isin(popular_genres)].groupby(['Year', 'Main_Genre']).size().reset_index(name='Count')

plt.figure(figsize=(14, 7))
sns.lineplot(data=genre_trends, x='Year', y='Count', hue='Main_Genre', marker="o", linewidth=2.5)
plt.title("Trend of Top 5 Genres Over Time", fontsize=16, fontweight='bold')
plt.xlabel("Year", fontsize=12)
plt.ylabel("Number of Titles", fontsize=12)
plt.legend(title="Genre", fontsize=10)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('6_genre_trends.png', dpi=300, bbox_inches='tight')
plt.show()

# Visualization 7: Content Added Per Year (Total)
print("  → Creating: Total Content Added Per Year (Area Chart)")
yearly_content = df.groupby('Year').size().reset_index(name='Count')

plt.figure(figsize=(14, 6))
plt.fill_between(yearly_content['Year'], yearly_content['Count'], alpha=0.4, color='#E50914')
plt.plot(yearly_content['Year'], yearly_content['Count'], marker='o', linewidth=2, color='#E50914')
plt.title("Total Content Added to Netflix Per Year", fontsize=16, fontweight='bold')
plt.xlabel("Year", fontsize=12)
plt.ylabel("Number of Titles", fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('7_yearly_content_growth.png', dpi=300, bbox_inches='tight')
plt.show()

# Visualization 8: Rating Distribution
print("  → Creating: Rating Distribution (Bar Chart)")
rating_dist = df['Rating'].value_counts().head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=rating_dist.index, y=rating_dist.values, palette="mako")
plt.title("Top 10 Content Ratings on Netflix", fontsize=16, fontweight='bold')
plt.xlabel("Rating", fontsize=12)
plt.ylabel("Number of Titles", fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('8_rating_distribution.png', dpi=300, bbox_inches='tight')
plt.show()

# Visualization 9: Heatmap - Content by Year and Category
print("  → Creating: Content Heatmap (Year × Category)")
heatmap_data = df.groupby(['Year', 'Category']).size().unstack(fill_value=0)

plt.figure(figsize=(14, 8))
sns.heatmap(heatmap_data.T, annot=True, fmt='d', cmap='YlOrRd', cbar_kws={'label': 'Count'})
plt.title("Content Distribution: Year × Category Heatmap", fontsize=16, fontweight='bold')
plt.xlabel("Year", fontsize=12)
plt.ylabel("Category", fontsize=12)
plt.tight_layout()
plt.savefig('9_year_category_heatmap.png', dpi=300, bbox_inches='tight')
plt.show()

# Visualization 10: Interactive Choropleth Map
print("  → Creating: Interactive Choropleth Map (Country-wise Content)")
country_counts = df['Country'].value_counts().reset_index()
country_counts.columns = ['Country', 'Count']

fig = px.choropleth(country_counts, 
                    locations="Country", 
                    locationmode="country names",
                    color="Count", 
                    hover_name="Country",
                    color_continuous_scale="Reds",
                    title="Netflix Content Distribution by Country")
fig.update_layout(title_font_size=16)
fig.write_html('10_country_choropleth.html')
fig.show()

print("\n✓ All visualizations generated successfully!")

# -------------------------------------------------------
# 6. INSIGHTS & ANALYSIS
# -------------------------------------------------------
print("\n[6] KEY INSIGHTS & ANALYSIS")
print("=" * 70)

# Insight 1: Content Growth
total_2008 = len(df[df['Year'] == 2008])
total_2021 = len(df[df['Year'] == 2021])
growth_rate = ((total_2021 - total_2008) / total_2008) * 100 if total_2008 > 0 else 0

print(f"\n📈 CONTENT GROWTH:")
print(f"  - 2008: {total_2008} titles")
print(f"  - 2021: {total_2021} titles")
print(f"  - Growth Rate: {growth_rate:.1f}%")

# Insight 2: Movies vs TV Shows Trend
movies_pct = (category_dist['Movie'] / len(df)) * 100
tvshows_pct = (category_dist['TV Show'] / len(df)) * 100

print(f"\n📺 CONTENT TYPE DISTRIBUTION:")
print(f"  - Movies: {category_dist['Movie']} ({movies_pct:.1f}%)")
print(f"  - TV Shows: {category_dist['TV Show']} ({tvshows_pct:.1f}%)")
print(f"  - Ratio: {category_dist['Movie']/category_dist['TV Show']:.2f}:1 (Movies:TV Shows)")

# Insight 3: Top Genres
top_3_genres = df['Main_Genre'].value_counts().head(3)
print(f"\n🎬 TOP 3 GENRES:")
for idx, (genre, count) in enumerate(top_3_genres.items(), 1):
    pct = (count / len(df)) * 100
    print(f"  {idx}. {genre}: {count} titles ({pct:.1f}%)")

# Insight 4: Geographic Distribution
top_3_countries = df['Country'].value_counts().head(3)
print(f"\n🌍 TOP 3 CONTRIBUTING COUNTRIES:")
for idx, (country, count) in enumerate(top_3_countries.items(), 1):
    pct = (count / len(df)) * 100
    print(f"  {idx}. {country}: {count} titles ({pct:.1f}%)")

# Insight 5: Peak Year
peak_year = df['Year'].value_counts().idxmax()
peak_count = df['Year'].value_counts().max()
print(f"\n📅 PEAK CONTENT YEAR:")
print(f"  - Year: {int(peak_year)}")
print(f"  - Titles Added: {peak_count}")

# Insight 6: Recent Trends (Last 3 years)
recent_years = df[df['Year'] >= 2019]
recent_movies = len(recent_years[recent_years['Category'] == 'Movie'])
recent_tvshows = len(recent_years[recent_years['Category'] == 'TV Show'])

print(f"\n📊 RECENT TRENDS (2019-2021):")
print(f"  - Total Content: {len(recent_years)} titles")
print(f"  - Movies: {recent_movies} ({recent_movies/len(recent_years)*100:.1f}%)")
print(f"  - TV Shows: {recent_tvshows} ({recent_tvshows/len(recent_years)*100:.1f}%)")

# -------------------------------------------------------
# 7. STRATEGIC RECOMMENDATIONS
# -------------------------------------------------------
print("\n[7] STRATEGIC RECOMMENDATIONS")
print("=" * 70)

print("""
🎯 RECOMMENDATION 1: BALANCE CONTENT PORTFOLIO
   Netflix has a higher proportion of Movies (69.1%) compared to TV Shows 
   (30.9%). To compete with platforms like Disney+ and Amazon Prime, Netflix 
   should increase TV Show production, as they drive long-term engagement.

🎯 RECOMMENDATION 2: EXPAND INTERNATIONAL CONTENT
   While the US dominates content contribution, there's significant growth 
   potential in markets like India, South Korea, and Japan. Invest in local 
   productions to capture regional audiences.

🎯 RECOMMENDATION 3: FOCUS ON TRENDING GENRES
   Genres like International Movies, Dramas, and Comedies are most popular. 
   Netflix should continue investing in these categories while exploring 
   emerging genres like Documentaries and Thrillers.

🎯 RECOMMENDATION 4: LEVERAGE CONTENT GROWTH MOMENTUM
   Content additions peaked in recent years. Maintain this momentum by 
   acquiring diverse content and producing original series that cater to 
   global audiences.

🎯 RECOMMENDATION 5: OPTIMIZE RATING STRATEGY
   TV-MA and TV-14 ratings dominate the platform. Consider adding more 
   family-friendly content (TV-G, TV-PG) to attract broader demographics.
""")

# -------------------------------------------------------
# 8. EXPORT SUMMARY REPORT
# -------------------------------------------------------
print("\n[8] GENERATING SUMMARY REPORT...")

summary_report = f"""
{'='*70}
NETFLIX DATASET ANALYSIS - EXECUTIVE SUMMARY
{'='*70}

PROJECT: Content Trends Analysis for Strategic Recommendations
DATASET: Netflix Content Catalog (2008-2021)
RECORDS: {len(df):,} titles
ANALYSIS DATE: {pd.Timestamp.now().strftime('%Y-%m-%d')}

{'='*70}
KEY FINDINGS
{'='*70}

1. CONTENT DISTRIBUTION
   - Movies: {category_dist['Movie']:,} ({movies_pct:.1f}%)
   - TV Shows: {category_dist['TV Show']:,} ({tvshows_pct:.1f}%)
   - Ratio: {category_dist['Movie']/category_dist['TV Show']:.2f}:1

2. TEMPORAL TRENDS
   - Year Range: {int(df['Year'].min())} - {int(df['Year'].max())}
   - Peak Year: {int(peak_year)} ({peak_count} titles)
   - Growth Rate (2008-2021): {growth_rate:.1f}%

3. TOP GENRES
   {chr(10).join([f'   - {genre}: {count:,} titles' for genre, count in top_3_genres.items()])}

4. TOP COUNTRIES
   {chr(10).join([f'   - {country}: {count:,} titles' for country, count in top_3_countries.items()])}

5. RECENT TRENDS (2019-2021)
   - Total: {len(recent_years):,} titles
   - Movies: {recent_movies:,} ({recent_movies/len(recent_years)*100:.1f}%)
   - TV Shows: {recent_tvshows:,} ({recent_tvshows/len(recent_years)*100:.1f}%)

{'='*70}
STRATEGIC RECOMMENDATIONS
{'='*70}

✓ Increase TV Show production for long-term engagement
✓ Expand international content in emerging markets
✓ Focus on trending genres (International, Drama, Comedy)
✓ Maintain content growth momentum
✓ Diversify rating categories for broader appeal

{'='*70}
DELIVERABLES
{'='*70}

Generated Files:
  ✓ 1_movies_vs_tvshows_trend.png
  ✓ 2_category_distribution.png
  ✓ 3_top_genres.png
  ✓ 4_top_countries.png
  ✓ 5_country_category_distribution.png
  ✓ 6_genre_trends.png
  ✓ 7_yearly_content_growth.png
  ✓ 8_rating_distribution.png
  ✓ 9_year_category_heatmap.png
  ✓ 10_country_choropleth.html
  ✓ netflix_analysis_summary.txt

{'='*70}
END OF REPORT
{'='*70}
"""

with open('netflix_analysis_summary.txt', 'w', encoding='utf-8') as f:
    f.write(summary_report)

print(summary_report)

print("\n" + "="*70)
print("✅ ANALYSIS COMPLETE!")
print("="*70)
print("\nAll visualizations and reports have been saved to the current directory.")
print("Thank you for using Netflix Dataset Analysis Tool!")
