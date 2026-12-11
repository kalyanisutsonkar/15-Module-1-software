# CRISP Module 1

CRISP Module 1 is a Streamlit application for human health risk assessment at contaminated sites. This repository contains the Module 1 application and the files needed to run it.

## Scope

Module 1 supports deterministic and stochastic assessment of non-carcinogenic and carcinogenic risk using user-supplied site data, exposure pathways, and toxicological reference values. It reports HQ, HI, and CR results and can export a PDF summary.

This copy excludes the separate site prioritization module.

## Run

Install the dependencies and start the app:

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Configure administrator credentials in `.streamlit/secrets.toml` locally or in the deployment platform's secrets settings. Keep secrets and the local `crisp_users.sqlite3` account database out of source control.

## Main folders

- `calculations/`: risk and unit conversion calculations
- `components/`: shared interface, navigation, and account components
- `data/`: toxicity, health, and air monitoring reference data
- `reports/`: Module 1 PDF report generation
- `views/`: application pages and the Module 1 assessment workflow
