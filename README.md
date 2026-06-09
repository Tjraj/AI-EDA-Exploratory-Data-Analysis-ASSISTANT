# AI EDA Assistant — Exploratory Data Analysis


[Live App](https://sraj-ai-eda-assistant.streamlit.app)

# Business Problem
Exploratory data analysis typically takes hours of manual coding. This tool automates the entire EDA process — upload any CSV and get instant visualisations, statistical summaries, and AI-generated insights in seconds.

# What It Does
- Upload any CSV file
- Automated Profiling — Row counts, null analysis, data types, value distributions
- Visualisations — Auto-generated charts: histograms, correlation heatmaps, bar charts, scatter plots
- Statistical Summary — Mean, median, std, min, max, percentiles per column
- AI Insights — OpenRouter AI generates plain-English findings and recommendations

# Tech Stack
| Tool | Purpose |

| Python | Core logic |
| Streamlit | Web application |
| pandas | Data manipulation |
| matplotlib / seaborn | Visualisations |
| OpenRouter AI | Natural language insight generation |

# Key Features
- Zero coding required — upload and analyse instantly
- Handles any CSV regardless of structure
- AI explains what the data shows in plain English
- Downloadable analysis results

# How to Run Locally
```bash
git clone https://github.com/Tjraj/AI-EDA-Exploratory-Data-Analysis-ASSISTANT
cd AI-EDA-Exploratory-Data-Analysis-ASSISTANT
pip install -r requirements.txt
streamlit run app.py
```


