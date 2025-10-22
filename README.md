# Netflix Dataset Analysis - Major Project
## Content Trends Analysis for Strategic Recommendations

---

## 📋 Project Overview

This project analyzes Netflix's content catalog spanning from 2008 to 2021, containing **7,789 records** across **11 attributes**. The analysis focuses on understanding content distribution trends, genre popularity, and geographic contributions to provide strategic recommendations for Netflix's content strategy.

---

## 🎯 Objectives

1. **Analyze Content Distribution**: Examine the balance between Movies and TV Shows over the years
2. **Identify Genre Trends**: Discover the most common genres and their evolution
3. **Geographic Analysis**: Compare country-wise contributions to Netflix's catalog
4. **Strategic Insights**: Provide data-driven recommendations for future content strategy

---

## 📊 Dataset Information

- **Total Records**: 7,789 titles
- **Time Period**: 2008 - 2021
- **Columns**: 11 attributes
  - Show_Id, Category, Title, Director, Cast, Country, Release_Date, Rating, Duration, Type, Description

### Missing Values:
- Director: 2,388 (30.7%)
- Cast: 718 (9.2%)
- Country: 507 (6.5%)
- Release_Date: 10 (0.1%)
- Rating: 7 (0.1%)

---

## 🔍 Key Findings

### 1. Content Distribution
- **Movies**: 5,379 titles (69.1%)
- **TV Shows**: 2,410 titles (30.9%)
- **Ratio**: 2.23:1 (Movies to TV Shows)

### 2. Temporal Trends
- **Year Range**: 2008 - 2021
- **Peak Year**: 2019 (2,137 titles added)
- **Growth Rate**: 5,750% increase from 2008 to 2021

### 3. Top Genres
1. **Dramas**: 1,385 titles (17.8%)
2. **Comedies**: 1,075 titles (13.8%)
3. **Documentaries**: 751 titles (9.6%)

### 4. Top Contributing Countries
1. **United States**: 2,556 titles (32.8%)
2. **India**: 923 titles (11.9%)
3. **United Kingdom**: 397 titles (5.1%)

### 5. Recent Trends (2019-2021)
- **Total Content**: 4,263 titles
- **Movies**: 2,899 (68.0%)
- **TV Shows**: 1,364 (32.0%)

---

## 📈 Visualizations Generated

The analysis produces **10 comprehensive visualizations**:

1. **Movies vs TV Shows Trend** (Line Chart) - `1_movies_vs_tvshows_trend.png`
2. **Category Distribution** (Pie Chart) - `2_category_distribution.png`
3. **Top 15 Genres** (Bar Chart) - `3_top_genres.png`
4. **Top 10 Countries** (Horizontal Bar) - `4_top_countries.png`
5. **Country-Category Distribution** (Stacked Bar) - `5_country_category_distribution.png`
6. **Genre Trends Over Time** (Line Chart) - `6_genre_trends.png`
7. **Yearly Content Growth** (Area Chart) - `7_yearly_content_growth.png`
8. **Rating Distribution** (Bar Chart) - `8_rating_distribution.png`
9. **Year-Category Heatmap** - `9_year_category_heatmap.png`
10. **Interactive Country Map** (Choropleth) - `10_country_choropleth.html`

---

## 🎯 Strategic Recommendations

### ✅ RECOMMENDATION 1: Balance Content Portfolio
**Insight**: Movies dominate at 69.1% vs TV Shows at 30.9%  
**Action**: Increase TV Show production to drive long-term subscriber engagement and compete with Disney+ and Amazon Prime

### ✅ RECOMMENDATION 2: Expand International Content
**Insight**: US content dominates (32.8%), but emerging markets show potential  
**Action**: Invest in local productions in India, South Korea, Japan, and other high-growth markets

### ✅ RECOMMENDATION 3: Focus on Trending Genres
**Insight**: Dramas, Comedies, and Documentaries are most popular  
**Action**: Continue investing in these categories while exploring emerging genres like Thrillers and Anime

### ✅ RECOMMENDATION 4: Leverage Content Growth Momentum
**Insight**: Peak content additions occurred in 2019 (2,137 titles)  
**Action**: Maintain acquisition and production momentum to stay competitive in the OTT market

### ✅ RECOMMENDATION 5: Optimize Rating Strategy
**Insight**: TV-MA and TV-14 ratings dominate the platform  
**Action**: Add more family-friendly content (TV-G, TV-PG) to attract broader demographics and families

---

## 🚀 How to Run the Analysis

### Option 1: Run Python Script
```bash
cd C:/Users/GANESH/OneDrive/Desktop/VOIS
python netflix_analysis_complete.py
```

### Option 2: Run Jupyter Notebook
```bash
cd C:/Users/GANESH/OneDrive/Desktop/VOIS
jupyter notebook Netflix_Analysis_Final.ipynb
```

---

## 📦 Required Libraries

Install the required Python packages:

```bash
pip install pandas numpy matplotlib seaborn plotly
```

### Library Versions:
- pandas >= 1.3.0
- numpy >= 1.21.0
- matplotlib >= 3.4.0
- seaborn >= 0.11.0
- plotly >= 5.0.0

---

## 📁 Project Structure

```
VOIS/
│
├── Netflix Dataset (1).csv              # Source dataset
├── netflix_analysis_complete.py         # Complete Python analysis script
├── Netflix_Analysis_Final.ipynb         # Jupyter notebook version
├── netflix_analysis_summary.txt         # Executive summary report
├── README.md                            # This file
│
├── Visualizations/
│   ├── 1_movies_vs_tvshows_trend.png
│   ├── 2_category_distribution.png
│   ├── 3_top_genres.png
│   ├── 4_top_countries.png
│   ├── 5_country_category_distribution.png
│   ├── 6_genre_trends.png
│   ├── 7_yearly_content_growth.png
│   ├── 8_rating_distribution.png
│   ├── 9_year_category_heatmap.png
│   └── 10_country_choropleth.html
```

---

## 📝 Analysis Workflow

1. **Data Loading**: Import Netflix dataset (7,789 records)
2. **Data Exploration**: Examine structure, missing values, and basic statistics
3. **Data Cleaning**: Handle missing values, convert dates, extract genres
4. **Statistical Analysis**: Calculate distributions, trends, and key metrics
5. **Visualization**: Generate 10 comprehensive charts and graphs
6. **Insights Extraction**: Identify patterns and trends
7. **Strategic Recommendations**: Provide actionable business insights

---

## 💡 Key Insights Summary

### Content Strategy Evolution
- Netflix shifted from primarily licensing content to producing originals
- Exponential growth in content additions, especially post-2015
- Increasing focus on international markets and diverse genres

### Market Positioning
- Strong US content base provides foundation
- Growing international presence in India, UK, Japan, South Korea
- Genre diversity appeals to global audiences

### Competitive Advantages
- Large content library (7,789+ titles)
- Balanced mix of Movies and TV Shows
- Strong presence in popular genres (Drama, Comedy, Documentary)

### Areas for Improvement
- Increase TV Show production for better engagement
- Expand family-friendly content (TV-G, TV-PG ratings)
- Strengthen regional content in emerging markets

---

## 🎓 Problem Statement Addressed

**Title**: Content Trends Analysis for Strategic Recommendations

**Context**: With growing competition from Amazon Prime, Disney+, and regional OTT providers, Netflix must strategically analyze its content catalog to identify strengths, gaps, and opportunities.

**Solution**: This analysis uncovers how Netflix's content distribution has evolved, identifies key genres and audience preferences, and provides strategic insights for global content expansion.

**Impact**: Enables data-driven decision-making for content acquisition, production planning, and market expansion strategies.

---

## 📊 Expected Outcomes (Achieved)

✅ **Clear understanding** of Netflix's content strategy evolution  
✅ **Identification** of top-performing genres and categories  
✅ **Strategic recommendations** for future content focus  
✅ **Comprehensive visualizations** for stakeholder presentations  
✅ **Actionable insights** for competitive positioning

---

## 👥 Author

**Project**: Netflix Dataset Analysis  
**Course**: Major Project  
**Topic**: Content Trends Analysis for Strategic Recommendations  
**Date**: October 2025

---

## 📄 License

This project is for educational purposes as part of a major project submission.

---

## 🙏 Acknowledgments

- Dataset Source: Netflix Content Catalog (2008-2021)
- Analysis Tools: Python, Pandas, Matplotlib, Seaborn, Plotly
- Visualization Inspiration: Netflix brand colors and design principles

---

## 📞 Support

For questions or issues with the analysis:
1. Check the `netflix_analysis_summary.txt` for quick insights
2. Review the Jupyter notebook for step-by-step analysis
3. Examine individual visualization files for specific trends

---

**Project Status**: ✅ COMPLETED

**Last Updated**: October 21, 2025

---

*This analysis provides comprehensive insights into Netflix's content strategy and offers data-driven recommendations for future growth and competitive positioning in the global OTT market.*
