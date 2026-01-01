"""
Plotly: Interactive Plots
=========================
Interactive visualizations for dynamic data exploration.
"""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

# =============================================================================
# 1. LINE CHARTS
# =============================================================================

print("=== Interactive Line Charts ===\n")

# Production trend
np.random.seed(42)
dates = pd.date_range('2024-01-01', periods=90, freq='D')
df = pd.DataFrame({
    'date': dates,
    'Line A': 500 + np.cumsum(np.random.randn(90) * 5),
    'Line B': 480 + np.cumsum(np.random.randn(90) * 6),
    'Line C': 520 + np.cumsum(np.random.randn(90) * 4)
})

# Melt for plotly express
df_long = df.melt(id_vars='date', var_name='Line', value_name='Production')

fig = px.line(df_long, x='date', y='Production', color='Line',
              title='Production Trend by Line',
              labels={'date': 'Date', 'Production': 'Cumulative Production'})
fig.update_layout(hovermode='x unified')
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/01_line_chart.html')
print("Saved: 01_line_chart.html")

# =============================================================================
# 2. BAR CHARTS
# =============================================================================

print("\n=== Interactive Bar Charts ===\n")

# Product sales
products = pd.DataFrame({
    'Product': ['Degreaser', 'Sanitizer', 'Cleaner', 'Polish', 'Disinfectant'],
    'Q1': [15000, 12000, 18000, 8000, 14000],
    'Q2': [16500, 13500, 17500, 9000, 15500],
    'Q3': [14800, 11800, 19200, 8500, 14200],
    'Q4': [17200, 14000, 18800, 9500, 16000]
})

products_long = products.melt(id_vars='Product', var_name='Quarter', value_name='Sales')

fig = px.bar(products_long, x='Product', y='Sales', color='Quarter',
             barmode='group', title='Quarterly Sales by Product',
             text='Sales')
fig.update_traces(texttemplate='%{text:,.0f}', textposition='outside')
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/02_bar_chart.html')
print("Saved: 02_bar_chart.html")

# =============================================================================
# 3. SCATTER PLOTS
# =============================================================================

print("\n=== Interactive Scatter Plots ===\n")

# Quality data
np.random.seed(42)
n = 200
quality = pd.DataFrame({
    'Batch': [f'B{i:04d}' for i in range(1, n+1)],
    'Product': np.random.choice(['Degreaser', 'Sanitizer', 'Cleaner'], n),
    'pH': np.random.normal(7.0, 0.2, n),
    'Concentration': np.random.normal(25.0, 0.5, n),
    'Production': np.random.randint(400, 600, n),
    'Passed': np.random.choice(['Pass', 'Fail'], n, p=[0.9, 0.1])
})

fig = px.scatter(quality, x='pH', y='Concentration', color='Product',
                 size='Production', hover_data=['Batch', 'Passed'],
                 title='Quality Scatter: pH vs Concentration',
                 symbol='Passed')
fig.add_hline(y=24.5, line_dash='dash', line_color='red', annotation_text='LSL')
fig.add_hline(y=25.5, line_dash='dash', line_color='red', annotation_text='USL')
fig.add_vline(x=6.5, line_dash='dash', line_color='red')
fig.add_vline(x=7.5, line_dash='dash', line_color='red')
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/03_scatter.html')
print("Saved: 03_scatter.html")

# =============================================================================
# 4. PIE AND SUNBURST CHARTS
# =============================================================================

print("\n=== Pie and Sunburst Charts ===\n")

# Sales distribution
sales = pd.DataFrame({
    'Product': ['Degreaser', 'Sanitizer', 'Cleaner', 'Polish', 'Other'],
    'Sales': [25000, 20000, 30000, 15000, 10000]
})

fig = px.pie(sales, values='Sales', names='Product',
             title='Sales Distribution by Product',
             hole=0.3)  # Donut chart
fig.update_traces(textposition='inside', textinfo='percent+label')
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/04_pie_chart.html')
print("Saved: 04_pie_chart.html")

# Sunburst (hierarchical)
hierarchy = pd.DataFrame({
    'Region': ['North', 'North', 'South', 'South', 'East', 'East'],
    'Product': ['Degreaser', 'Sanitizer', 'Degreaser', 'Cleaner', 'Sanitizer', 'Cleaner'],
    'Sales': [15000, 12000, 18000, 20000, 10000, 15000]
})

fig = px.sunburst(hierarchy, path=['Region', 'Product'], values='Sales',
                  title='Sales Hierarchy: Region → Product')
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/05_sunburst.html')
print("Saved: 05_sunburst.html")

# =============================================================================
# 5. HISTOGRAMS AND DISTRIBUTIONS
# =============================================================================

print("\n=== Histograms ===\n")

# pH distribution by product
fig = px.histogram(quality, x='pH', color='Product', marginal='box',
                   title='pH Distribution by Product',
                   barmode='overlay', opacity=0.7)
fig.add_vline(x=6.5, line_dash='dash', line_color='red', annotation_text='LSL')
fig.add_vline(x=7.5, line_dash='dash', line_color='red', annotation_text='USL')
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/06_histogram.html')
print("Saved: 06_histogram.html")

# =============================================================================
# 6. BOX PLOTS
# =============================================================================

print("\n=== Box Plots ===\n")

fig = px.box(quality, x='Product', y='Production', color='Passed',
             title='Production Distribution by Product and QC Status',
             points='all')
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/07_boxplot.html')
print("Saved: 07_boxplot.html")

# =============================================================================
# 7. HEATMAPS
# =============================================================================

print("\n=== Heatmaps ===\n")

# Create correlation matrix
np.random.seed(42)
metrics = pd.DataFrame({
    'Production': np.random.normal(500, 30, 100),
    'Temperature': np.random.normal(25, 3, 100),
    'Humidity': np.random.normal(60, 10, 100),
    'Defects': np.random.poisson(5, 100),
    'Efficiency': np.random.uniform(0.85, 0.98, 100)
})

corr = metrics.corr()

fig = px.imshow(corr, text_auto='.2f', color_continuous_scale='RdBu_r',
                title='Correlation Matrix', aspect='auto')
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/08_heatmap.html')
print("Saved: 08_heatmap.html")

# =============================================================================
# 8. GAUGE CHARTS
# =============================================================================

print("\n=== Gauge Charts ===\n")

fig = go.Figure(go.Indicator(
    mode="gauge+number+delta",
    value=92.5,
    domain={'x': [0, 1], 'y': [0, 1]},
    title={'text': "Production Efficiency (%)"},
    delta={'reference': 90, 'increasing': {'color': "green"}},
    gauge={
        'axis': {'range': [None, 100]},
        'bar': {'color': "darkblue"},
        'steps': [
            {'range': [0, 75], 'color': "lightgray"},
            {'range': [75, 85], 'color': "yellow"},
            {'range': [85, 95], 'color': "lightgreen"},
            {'range': [95, 100], 'color': "green"}
        ],
        'threshold': {
            'line': {'color': "red", 'width': 4},
            'thickness': 0.75,
            'value': 90
        }
    }
))
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/09_gauge.html')
print("Saved: 09_gauge.html")

# =============================================================================
# 9. SUBPLOTS DASHBOARD
# =============================================================================

print("\n=== Dashboard with Subplots ===\n")

# Create subplots
fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=('Production Trend', 'Product Distribution',
                    'Quality Metrics', 'Defect Rate Trend'),
    specs=[[{'type': 'scatter'}, {'type': 'pie'}],
           [{'type': 'bar'}, {'type': 'scatter'}]]
)

# Production trend
np.random.seed(42)
days = np.arange(1, 31)
production = 500 + np.cumsum(np.random.randn(30) * 10)
fig.add_trace(
    go.Scatter(x=days, y=production, mode='lines+markers', name='Production'),
    row=1, col=1
)

# Product distribution
fig.add_trace(
    go.Pie(labels=['Degreaser', 'Sanitizer', 'Cleaner'],
           values=[35, 30, 35], name='Products'),
    row=1, col=2
)

# Quality metrics
metrics_names = ['pH', 'Conc', 'Visc', 'Color']
pass_rates = [95, 92, 98, 96]
fig.add_trace(
    go.Bar(x=metrics_names, y=pass_rates, name='Pass Rate %',
           marker_color=['green' if x >= 95 else 'orange' for x in pass_rates]),
    row=2, col=1
)

# Defect rate trend
defect_rate = np.random.uniform(1, 3, 30)
fig.add_trace(
    go.Scatter(x=days, y=defect_rate, mode='lines', name='Defect Rate',
               line=dict(color='red')),
    row=2, col=2
)

fig.update_layout(height=700, showlegend=False,
                  title_text='Production Dashboard')
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/10_dashboard.html')
print("Saved: 10_dashboard.html")

# =============================================================================
# 10. ANIMATED CHARTS
# =============================================================================

print("\n=== Animated Charts ===\n")

# Animated scatter over time
np.random.seed(42)
n_batches = 50
n_days = 10

animated_data = []
for day in range(1, n_days + 1):
    for i in range(n_batches):
        animated_data.append({
            'Day': day,
            'Batch': f'B{i:03d}',
            'pH': np.random.normal(7.0 + (day-5)*0.02, 0.15),
            'Concentration': np.random.normal(25.0 + (day-5)*0.05, 0.4),
            'Product': np.random.choice(['Degreaser', 'Sanitizer', 'Cleaner'])
        })

anim_df = pd.DataFrame(animated_data)

fig = px.scatter(anim_df, x='pH', y='Concentration', color='Product',
                 animation_frame='Day', animation_group='Batch',
                 range_x=[6.3, 7.7], range_y=[23.5, 26.5],
                 title='Quality Metrics Evolution Over 10 Days')
fig.add_vline(x=6.5, line_dash='dash', line_color='red')
fig.add_vline(x=7.5, line_dash='dash', line_color='red')
fig.add_hline(y=24.5, line_dash='dash', line_color='red')
fig.add_hline(y=25.5, line_dash='dash', line_color='red')
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/11_animated.html')
print("Saved: 11_animated.html")

# =============================================================================
# 11. 3D PLOTS
# =============================================================================

print("\n=== 3D Plots ===\n")

# 3D scatter
np.random.seed(42)
n = 200
df_3d = pd.DataFrame({
    'Temperature': np.random.normal(25, 3, n),
    'Humidity': np.random.normal(60, 10, n),
    'Production': np.random.normal(500, 30, n),
    'Product': np.random.choice(['Degreaser', 'Sanitizer', 'Cleaner'], n)
})

fig = px.scatter_3d(df_3d, x='Temperature', y='Humidity', z='Production',
                    color='Product', title='3D: Temperature, Humidity vs Production')
fig.write_html('/Users/jdiestra/Development/Projects/Antony/python-projects/04_data_visualization/plotly/12_3d_scatter.html')
print("Saved: 12_3d_scatter.html")

print("\n✓ All Plotly visualizations saved successfully!")
print("\nNote: Open .html files in a browser for interactive features.")
