# Python Data Analytics Learning Repository

A comprehensive Python learning repository focused on data analytics for **Production Industry**, **Chemical Industry**, and **Cleaning Products** manufacturing.

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Repository Structure](#repository-structure)
- [Learning Path](#learning-path)
- [Module Descriptions](#module-descriptions)
- [Running the Scripts](#running-the-scripts)
- [Industry Applications](#industry-applications)
- [Projects](#projects)

---

## Overview

This repository provides hands-on Python examples and exercises covering:

- Python fundamentals and object-oriented programming
- NumPy for numerical computing
- Pandas for data manipulation and analysis
- Data visualization with Matplotlib, Seaborn, and Plotly
- Real-world industry applications

---

## Prerequisites

- Python 3.8 or higher
- Basic understanding of programming concepts

---

## Installation

1. Clone or download this repository

2. Install required packages:

```bash
pip install numpy pandas matplotlib seaborn plotly scipy
```

3. Navigate to any module and run the scripts:

```bash
python 01_fundamentals/python_basics/01_variables.py
```

---

## Repository Structure

```
python-projects/
│
├── 01_fundamentals/           # Python basics
│   ├── python_basics/         # Variables, operators, strings
│   ├── data_types/            # Lists, dictionaries, tuples, sets
│   ├── control_flow/          # Conditionals, loops
│   ├── functions/             # Functions, lambdas, decorators
│   └── oop/                   # Classes, inheritance, polymorphism
│
├── 02_numpy/                  # Numerical computing
│   ├── basics/                # Array creation, indexing
│   ├── arrays/                # Array manipulation
│   ├── operations/            # Mathematical operations
│   ├── statistics/            # Statistical functions
│   └── linear_algebra/        # Matrix operations
│
├── 03_pandas/                 # Data analysis
│   ├── series/                # Pandas Series
│   ├── dataframes/            # DataFrame operations
│   ├── data_cleaning/         # Handling missing data
│   ├── data_manipulation/     # Filtering, sorting, merging
│   ├── time_series/           # Time series analysis
│   └── groupby_aggregation/   # Grouping and aggregation
│
├── 04_data_visualization/     # Plotting and charts
│   ├── matplotlib/            # Basic plotting
│   ├── seaborn/               # Statistical visualization
│   └── plotly/                # Interactive charts
│
├── 05_industry_applications/  # Real-world applications
│   ├── production_industry/   # Manufacturing analytics
│   ├── chemical_industry/     # Chemical process analysis
│   └── cleaning_products/     # Cleaning products manufacturing
│
├── 06_projects/               # Complete projects
│   ├── production_dashboard/  # Production analytics dashboard
│   ├── chemical_batch_analysis/  # Batch tracking system
│   └── cleaning_product_optimizer/  # Product optimization
│
└── resources/                 # Learning materials
    └── learning_path.py       # Structured curriculum guide
```

---

## Learning Path

### Week 1-2: Python Fundamentals
| Module | Topics | Scripts |
|--------|--------|---------|
| `python_basics/` | Variables, operators, strings | `01_variables.py`, `02_operators.py` |
| `data_types/` | Lists, dicts, tuples, sets | `01_lists.py`, `02_dictionaries.py` |
| `control_flow/` | If/else, loops | `01_conditionals.py`, `02_loops.py` |
| `functions/` | Functions, scope, lambdas | `01_functions.py`, `02_advanced_functions.py` |
| `oop/` | Classes, inheritance | `01_classes.py`, `02_inheritance.py` |

### Week 3-4: NumPy
| Module | Topics | Scripts |
|--------|--------|---------|
| `basics/` | Array creation, indexing | `01_array_creation.py` |
| `arrays/` | Reshaping, slicing | `01_array_manipulation.py` |
| `operations/` | Math operations, broadcasting | `01_array_operations.py` |
| `statistics/` | Mean, std, percentiles | `01_statistical_functions.py` |
| `linear_algebra/` | Matrix operations | `01_linear_algebra.py` |

### Week 5-6: Pandas
| Module | Topics | Scripts |
|--------|--------|---------|
| `series/` | Series creation, operations | `01_series_basics.py` |
| `dataframes/` | DataFrame operations | `01_dataframe_basics.py` |
| `data_cleaning/` | Missing data, duplicates | `01_handling_missing_data.py` |
| `data_manipulation/` | Filter, sort, merge | `01_filtering_sorting.py` |
| `time_series/` | Datetime, resampling | `01_time_series_basics.py` |
| `groupby_aggregation/` | Groupby, pivot tables | `01_groupby_basics.py` |

### Week 7-8: Data Visualization
| Module | Topics | Scripts |
|--------|--------|---------|
| `matplotlib/` | Line, bar, scatter plots | `01_basic_plots.py` |
| `seaborn/` | Statistical plots | `01_statistical_plots.py` |
| `plotly/` | Interactive charts | `01_interactive_charts.py` |

### Week 9-12: Industry Applications
Apply your skills to real-world scenarios in production, chemical, and cleaning products industries.

---

## Module Descriptions

### 01_fundamentals
Core Python programming concepts including variables, data structures, control flow, functions, and object-oriented programming.

### 02_numpy
NumPy for numerical computing - array creation, manipulation, mathematical operations, statistics, and linear algebra.

### 03_pandas
Pandas for data analysis - Series, DataFrames, data cleaning, manipulation, time series, and aggregation.

### 04_data_visualization
Creating visualizations with Matplotlib (static plots), Seaborn (statistical graphics), and Plotly (interactive charts).

### 05_industry_applications

#### Production Industry
- **Quality Control**: Statistical process control (SPC), control charts, process capability (Cp, Cpk)
- **Inventory Management**: ABC analysis, EOQ calculations, inventory tracking
- **Process Optimization**: OEE calculations, cycle time analysis, waste reduction
- **Production Planning**: Demand forecasting, MPS, MRP, scheduling algorithms

#### Chemical Industry
- **Formulation Analysis**: Recipe management, dilution calculations, pH adjustments
- **Reaction Kinetics**: Rate equations, Arrhenius analysis, batch reactor calculations
- **Material Balance**: Mass balance, stoichiometry, yield calculations
- **Safety Compliance**: SDS management, hazard assessment, exposure monitoring

#### Cleaning Products
- **Product Formulation**: Formula management, ingredient calculations
- **Concentration Analysis**: Unit conversions, dilution tables, titration
- **Cost Analysis**: Raw material costing, pricing strategy, break-even analysis
- **Efficacy Testing**: Microbial efficacy, soil removal, comparative studies

### 06_projects

Complete, integrated projects that combine multiple skills:

1. **Production Dashboard**: Real-time production monitoring and analytics
2. **Chemical Batch Analysis**: Batch tracking with COA generation
3. **Cleaning Product Optimizer**: Formulation and cost optimization system

---

## Running the Scripts

Each script is self-contained and can be run independently:

```bash
# Run a specific script
python 01_fundamentals/python_basics/01_variables.py

# Run all scripts in a module
for f in 01_fundamentals/python_basics/*.py; do python "$f"; done

# Run an industry application
python 05_industry_applications/production_industry/quality_control/01_statistical_quality_control.py

# Run a complete project
python 06_projects/cleaning_product_optimizer/cleaning_optimizer.py
```

---

## Industry Applications

### Production Industry Examples

```python
# Calculate OEE (Overall Equipment Effectiveness)
availability = 0.90
performance = 0.95
quality = 0.99
oee = availability * performance * quality  # 0.846 or 84.6%

# Process Capability
cp = (usl - lsl) / (6 * std)
cpk = min((usl - mean) / (3 * std), (mean - lsl) / (3 * std))
```

### Chemical Industry Examples

```python
# Dilution calculation
# C1 * V1 = C2 * V2
c1, v1 = 40, 25  # 40% concentrate, 25 mL
c2 = 10          # Target 10%
v2 = (c1 * v1) / c2  # 100 mL total volume

# Reaction kinetics - First order
import numpy as np
k = 0.05  # rate constant
t_half = np.log(2) / k  # half-life
```

### Cleaning Products Examples

```python
# Log reduction calculation
import numpy as np
initial_cfu = 1e6
final_cfu = 100
log_reduction = np.log10(initial_cfu) - np.log10(final_cfu)  # 4-log reduction

# Cost per unit
material_cost = 0.45
labor_cost = 0.10
packaging_cost = 0.50
overhead = 0.15
total_cost = material_cost + labor_cost + packaging_cost + overhead  # $1.20
```

---

## Key Concepts by Industry

### Production Industry
| Concept | Description |
|---------|-------------|
| OEE | Overall Equipment Effectiveness |
| SPC | Statistical Process Control |
| Cp/Cpk | Process Capability Indices |
| EOQ | Economic Order Quantity |
| MRP | Material Requirements Planning |
| Takt Time | Production pace to meet demand |

### Chemical Industry
| Concept | Description |
|---------|-------------|
| Mass Balance | Conservation of mass in processes |
| Stoichiometry | Chemical reaction calculations |
| Arrhenius | Temperature dependence of reactions |
| SDS | Safety Data Sheet |
| GHS | Globally Harmonized System |
| TWA/STEL | Exposure limits |

### Cleaning Products
| Concept | Description |
|---------|-------------|
| Log Reduction | Microbial kill effectiveness |
| ppm | Parts per million concentration |
| RTU | Ready-to-use formulation |
| Efficacy | Cleaning/antimicrobial effectiveness |
| HLB | Hydrophilic-Lipophilic Balance |

---

## Tips for Learning

1. **Follow the learning path** - Start with fundamentals before moving to advanced topics
2. **Run every script** - Execute each example and observe the output
3. **Modify the code** - Change values and see how results differ
4. **Apply to your data** - Try using your own industry data
5. **Complete the projects** - Build the full applications to integrate your skills

---

## Contributing

Feel free to add more examples, fix bugs, or suggest improvements.

---

## License

This repository is for educational purposes.
