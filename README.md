# etl-covid-data-pipeline
An end-to-end ETL pipeline that extracts COVID-19 data from public sources, cleans and transforms it, and loads it into a relational database for analysis


## 📌 Overview
- **Type:** ETL 
- **Tools & Tech:** Python
- **Dataset/API:** [Covid Data](https://docs.owid.io/projects/etl/api/covid/#transition-to-etl)

This project implements an ETL pipeline that extracts COVID-19 data from a public API, transforms it by cleaning and aggregating key metrics, and loads it into a SQLite database for analysis.


## Setup & Installation
### Requirements
- Python >= 3.13

### Installation
```bash
# clone repo
git clone https://github.com/liniribeiro/etl-covid-data-pipeline.git
cd etl-covid-data-pipeline

# create virtual environment
python -m venv venv
source venv/bin/activate

# install dependencies
pip install -r requirements.txt
```

## Usage

How to run the pipeline/project locally or in the cloud.

Example:
```
# run ETL script
python main.py
```