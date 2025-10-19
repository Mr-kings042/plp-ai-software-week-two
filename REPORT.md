AI for Sustainable Development — SDG 7 (Solar Potential)

Problem addressed:
Estimate solar irradiance (W/m^2) from basic geolocation and weather features to help identify high-potential sites for solar energy deployment.

ML approach:
Supervised regression using Random Forest. Features: latitude, longitude, average temperature, cloud cover, humidity. Dataset: synthetic example generated in the notebook; replace with NASA POWER or Global Solar Atlas for production.

Results:
- Model: Random Forest (GridSearch over n_estimators)
- Evaluation (synthetic data): MAE reported in notebook (example ~XX W/m^2), R2 typically high because data-generating function is smooth.

Ethical considerations:
- Data bias: Public datasets may underrepresent low-income regions; ensure training data covers diverse geographies.
- Fairness: Use subgroup analysis to verify consistent performance across countries and communities.
- Environmental cost: Prefer efficient, smaller models for low-resource deployments.

How to run:
1. Create a Python environment (3.9+).\n2. pip install -r requirements.txt\n3. Open `ai_sdg_project.ipynb` in Jupyter and run cells.

Next steps:
- Replace synthetic data with real solar datasets.\n- Evaluate additional algorithms (XGBoost/LightGBM).\n- Build an interactive map-based visualization (Streamlit/Leaflet).