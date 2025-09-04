# npj_cas

<a target="_blank" href="https://cookiecutter-data-science.drivendata.org/">
    <img src="https://img.shields.io/badge/CCDS-Project%20template-328F97?logo=cookiecutter" />
</a>

revision 1 codes in npj cas

## Project Organization

```
├── LICENSE            <- Open-source license if one is chosen
├── Makefile           <- Makefile with convenience commands like `make data` or `make train`
├── README.md          <- The top-level README for developers using this project.
├── data
│   ├── external       <- Data from third party sources.
│   ├── interim        <- Intermediate data that has been transformed.
│   ├── processed      <- The final, canonical data sets for modeling.
│   └── raw            <- The original, immutable data dump.
│
├── docs               <- A default mkdocs project; see www.mkdocs.org for details
│
├── models             <- Trained and serialized models, model predictions, or model summaries
│
├── notebooks          <- Jupyter notebooks. Naming convention is a number (for ordering),
│                         the creator's initials, and a short `-` delimited description, e.g.
│                         `1.0-jqp-initial-data-exploration`.
│
├── pyproject.toml     <- Project configuration file with package metadata for 
│                         npj_cas and configuration for tools like black
│
├── references         <- Data dictionaries, manuals, and all other explanatory materials.
│
├── reports            <- Generated analysis as HTML, PDF, LaTeX, etc.
│   └── figures        <- Generated graphics and figures to be used in reporting
│
├── requirements.txt   <- The requirements file for reproducing the analysis environment, e.g.
│                         generated with `pip freeze > requirements.txt`
│
├── setup.cfg          <- Configuration file for flake8
│
└── npj_cas   <- Source code for use in this project.
    │
    ├── __init__.py             <- Makes npj_cas a Python module
    │
    ├── config.py               <- Store useful variables and configuration
    │
    ├── dataset.py              <- Scripts to download or generate data
    │
    ├── features.py             <- Code to create features for modeling
    │
    ├── modeling                
    │   ├── __init__.py 
    │   ├── predict.py          <- Code to run model inference with trained models          
    │   └── train.py            <- Code to train models
    │
    └── plots.py                <- Code to create visualizations
```

--------





|-- data
|   |--SMEAR
|   |--Sapflow
|   |--COS_fluxes
|   |--subcanopy
|   |--LAI
|   |--interim_data
|   |--merged_csv
|    
|
|-- data_prep_codes ( internal codes. outputs to interim_data?)
|   |--SMEAR_download
|   |--subcanopy data
|   |--Read_Sapflow (combine_sapflow_data.py; 
|   |   |             output:interim_data/hyy_sapflow_2020_22.csv)
|   |   |
|   |   |-- Upscale to Gc (Estimate_Sapflow_Stomatal_conductance_git.ipynb;
|   |    output: interim_data/hyy_sapflow_transpiration_2020_22_30min.csv)
|   |          
|   |--Read_COS_fluxes (read_COS_CO_laser.py;use with Nspike
|   |              output:interim_data/hyy_COS_CO2_CO_30min_2013_2022.csv)
|   |
|   |--Read_LAI interpolate smooth_fit (LAI_smoothen_interpolation.ipynb;
|   |           output: interim_data/hyy_LAI_2013_2022_input_smoothed_30min.csv,
|   |                  interim_data/hyy_LAI_2013_2022_input_smoothed_daily.csv)
|   |
|   |-- merge code(merge_30min_COS_CO_met_radn_soil_submission.py;
|                   input: interim data;
|                    output: 'merged_csv/hyy_COS_30min_2013_2022_merged.csv')
|
|
|-- npj_cas_analysis_code
|   |-- all plots(.py,.ipynb, .R)
|   |-- model outputs
|   |-- stats_in the paper
|
|
|-- canopy_parameterisation(input:interim data. output: combined data)
|
|
|-- SOCESM(input:interim data. output: combined data)
|
|
|
