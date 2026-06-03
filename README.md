# Data Visualization

Static and interactive data visualization using Matplotlib, Seaborn, and Plotly.

## Contents

### Matplotlib
| File | Description |
|---|---|
| `matplot.py` | Line plots with custom styling |
| `plotlib.py`, `plotlibr.py` | Matplotlib plot variations |
| `scatter.py` | Scatter plot visualization |
| `bar_and_pie_chart.py` | Bar and pie charts |
| `image_filter_grayscale_sepia.py` | Grayscale and sepia image filters |

### Seaborn
| File | Description |
|---|---|
| `basic_sns.py` | Seaborn basics |
| `box_plot.py` | Box plots |
| `sea.py`, `seabor.py`, `seabornn.py` | Seaborn plotting variations |
| `seaborn_salary_analysis.py` | Boxplot and scatter on salary data |
| `seaborn_penguin_plots.py` | Bar and strip plots on penguins dataset |

### Plotly
| File | Description |
|---|---|
| `my_plotly.py` | Plotly basics |
| `plotly_3d_surface.py` | Interactive 3D surface energy plot |

### Notebook
`seaa.ipynb` — Seaborn analysis notebook

## Data (`data/`)
| File | Description |
|---|---|
| `image.jpg` | Sample image used by `image_filter_grayscale_sepia.py` |

## Setup

```bash
uv sync
uv run python <script.py>
# For the notebook:
uv run jupyter lab
```

## Requirements

- Python 3.13
- See `pyproject.toml` for the full dependency list
