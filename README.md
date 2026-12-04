# Demographic Analysis of Latvia | 2023–2028

**Population analytics · Economic demography · Life tables · Population projection**

An individual project from the Economic Demography course (4DM465), MSc Economic Data Analysis, Prague University of Economics and Business (VŠE). The study uses Eurostat data to examine Latvia's population in 2023 and a conditional five-year population projection for 2028.

![Population change in Latvia](figures/population-change.png)

## Research question

What do Latvia's population structure, fertility, mortality and migration reveal about population ageing and possible future workforce challenges?

## Key findings

| Indicator | Result |
|---|---:|
| Mid-year population | 1,877,545 |
| Live births | 14,490 |
| Deaths | 28,031 |
| Natural population change | −13,541 |
| Net migration | +2,415 |
| Population change from demographic components | −11,126 (−0.59%) |
| Total fertility rate | 1.55 children per woman |
| Population aged 65+ | 21.2% |
| Male life expectancy at birth | 70.1 years |
| Female life expectancy at birth | 80.1 years |

Positive net migration only partially offset natural population losses. The narrow base of the population pyramid and the large older cohorts point to continued ageing. The estimated life expectancy gap between women and men is approximately ten years.

## Methods

- Population balance: births − deaths + immigration − emigration.
- Age and sex structure, biological and economic generations, and population pyramids.
- Crude and age-specific fertility and mortality rates; migration indicators.
- Marriage, divorce and tertiary education indicators.
- Sex-specific period life tables: probabilities of dying and surviving, survivors, deaths and remaining life expectancy for a hypothetical cohort of 100,000.
- Cohort-component population projection over five years, using survival and fertility assumptions as described in the report.

The original report references Excel calculations. The portfolio includes Python code to redraw the report's chart values; it does not recreate the original calculations.

## Selected visualisations

| Population structure | Fertility by age |
|---|---|
| ![2023 age pyramid](figures/population-pyramid.png) | ![Fertility rates](figures/fertility.png) |

| Survival analysis | Conditional 2028 scenario |
|---|---|
| ![Life table survival](figures/life-expectancy.png) | ![2028 projection](figures/population-projection.png) |

All graphics are portrait 1080 × 1350 pixels, based on values in the submitted report rather than synthetic data. The projection graphic shows the projected structure alone because the comparison chart's 2023 baseline differs from the original 2023 pyramid. The upper ages beyond 100 are not displayed in the graphics.

## Economic relevance

Population ageing and small younger cohorts raise questions about future workforce availability, labour market adaptation, demand for services and pension sustainability. These are potential implications of the demographic evidence, not estimated causal effects or forecasts of business outcomes.

## Repository contents

- `data/`: report-derived summary indicators, chart cache and tidy extracts.
- `analysis/create_figures.py`: reproduces the portfolio graphics from the included CSVs.
- `figures/`: five mobile-friendly graphics.
- `report/report_notes.md`: source provenance and limitations.
- `linkedin-post.md`: optional personal project introduction.

### Reproduce the graphics

From the repository root, with Python installed:

```bash
python -m pip install -r requirements.txt
python analysis/create_figures.py
```

The original Eurostat downloads and the Excel workbook are not included. The CSVs are extracts of the report's embedded chart caches and reported indicators, not independently downloaded Eurostat files. A full reproduction of the life table and projection models requires the original workbook and input data.

## Data sources

Eurostat datasets cited in the original report:

| Dataset | Code |
|---|---|
| Population on 1 January by age, sex and broad citizenship group | [MIGR_POP2CTZ](https://doi.org/10.2908/MIGR_POP2CTZ) |
| Live births by mother's age and newborn's sex | [DEMO_FASEC](https://doi.org/10.2908/DEMO_FASEC) |
| Deaths by age and sex | [DEMO_MAGEC](https://doi.org/10.2908/DEMO_MAGEC) |
| Immigration by age and sex | [MIGR_IMM8](https://doi.org/10.2908/MIGR_IMM8) |
| Emigration by age and sex | [MIGR_EMI2](https://doi.org/10.2908/MIGR_EMI2) |
| Marriage indicators | [DEMO_NIND](https://doi.org/10.2908/DEMO_NIND) |
| Divorce indicators | [DEMO_NDIVIND](https://doi.org/10.2908/DEMO_NDIVIND) |
| Students enrolled in tertiary education | [EDUC_UOE_ENRT03](https://doi.org/10.2908/EDUC_UOE_ENRT03) |

## Limitations

The analysis describes a single reference year. The 2028 projection is conditional, not a prediction. The report contains a 10-person difference between the population-stock change and the demographic-component change. Other interpretation and chart-label issues are documented in [report notes](report/report_notes.md). The portfolio preserves the report-derived results and does not claim independent validation against Eurostat.

## Author

**Htet Khaing Lin** — MSc Economic Data Analysis, VŠE.
