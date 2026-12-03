# Retail Company A - Demand Planning Case Study

[Operations Management Portfolio — featured projects](https://github.com/StiliIlist/vendor-scaled-operations-lab-Select-Public./blob/main/PORTFOLIO.md)

**Project type:** Demand planning case study; data provenance and numerical outcomes require verification.

**Quick review:** See project components below; numerical claims are not independently validated.


## Management case brief
**Situation / task:** Improve replenishment decisions with demand forecasts and a transparent benchmark.

**Analysis / solution:** Synthetic rolling 12-week holdout; four-week moving average versus naïve; EOQ and ROP.

**Recommendation / illustrative result:** WAPE 3.282% versus 3.706%; EOQ 322.49 and ROP 247 under stated assumptions.

**Validation and lessons:** Python reference model QA passed previously; original historical workbook claims remain unverified.

[Continuous improvement history](IMPROVEMENT_LOG.md)

## Overview
A comprehensive demand planning and inventory management case study demonstrating advanced Excel modeling, forecasting techniques, and operational process optimization for a growing DTC retail company.

## Project Summary
This case study showcases the complete demand planning infrastructure built for a fast-growing direct-to-consumer apparel retailer. The solution addresses key challenges in inventory optimization, demand forecasting, and cross-functional planning coordination.

## Reported case-study figures — unverified
- **$167K** inventory value optimization
- **87.3%** forecast accuracy achievement
- **$25K-50K** estimated annual savings through optimized ordering
- **19** inventory items flagged for immediate management attention
- **5** supplier relationships optimized with performance tracking

## Project Components

### 1. Excel Dashboard & Analytics
- **File:** [Demand planning workbook](Retail%20Company%20A_Demand_Planning_Dashboard%20v.1.xlsx)
- **Description:** Complete functional Excel workbook with 7 interconnected worksheets
- **Features:** Live formulas, conditional formatting, embedded charts, automated calculations

### 2. Standard Operating Procedures (SOP)
- **File:** [SOP-Demand-Planning.md](SOP-Demand-Planning.md)
- **Description:** Comprehensive operational framework for demand planning processes
- **Content:** Daily/weekly/monthly procedures, KPIs, meeting cadences, governance

### 3. Continuous Improvement Framework
- **File:** [Continuous-Improvement.md](Continuous-Improvement.md)
- **Description:** PDCA-based improvement methodology with governance structure
- **Content:** Process improvement lifecycle, metrics, training protocols

## Technical Skills Demonstrated
- Advanced Excel formulas (FORECAST.ETS, INDEX-MATCH, SUMPRODUCT)
- Conditional formatting and data validation
- Cross-worksheet data integration
- Statistical forecasting and demand planning
- Inventory optimization calculations
- Process documentation and standardization

## Key Deliverables
1. **Executive Dashboard** - Real-time KPI monitoring
2. **Demand Forecasting Engine** - 26-week forward projections
3. **Inventory Management System** - Automated reorder point calculations
4. **Supplier Performance Tracking** - OTIF and quality metrics
5. **Process Documentation** - Complete operational procedures

## Methodology
- Historical sales analysis (24+ months of data)
- Seasonal pattern recognition and adjustment
- Marketing campaign impact modeling
- Safety stock and reorder point optimization
- Cross-functional stakeholder alignment

## Reported outcomes — validation pending
- Inventory coverage optimized to 6-10 weeks target range
- Reported forecast accuracy approaching 90%; benchmark and calculation basis not verified
- Automated exception reporting for proactive management
- Standardized cross-functional planning processes
- Scalable framework supporting business growth

## Files Description

| File | Type | Description |
|------|------|-------------|
| [Demand planning workbook](Retail%20Company%20A_Demand_Planning_Dashboard%20v.1.xlsx) | Excel | Main analytics dashboard with live formulas |
| [SOP-Demand-Planning.md](SOP-Demand-Planning.md) | Documentation | Standard operating procedures |
| [Continuous-Improvement.md](Continuous-Improvement.md) | Documentation | Continuous improvement methodology |
| `README.md` | Documentation | This project overview |

## How to Use
1. **Excel Dashboard:** Open the Excel file and navigate through the 7 worksheets
2. **SOP Document:** Reference for implementing demand planning processes
3. **CI Framework:** Guide for ongoing process improvement initiatives

## Professional Context
This case study demonstrates capabilities in:
- Operations management and process optimization
- Data analysis and statistical forecasting
- Cross-functional leadership and coordination
- System design and implementation
- Documentation and knowledge management

## Contact
For questions about this case study or to discuss similar projects, please connect via LinkedIn or email.

---
**Data provenance:** The original documentation described this as anonymized work with modified data. The underlying provenance, forecast accuracy methodology and financial calculations have not been independently verified. Treat the reported figures as illustrative or unverified case-study claims, not realized employer savings or validated forecast performance.



## Reproducibility and file map

- [Main workbook](Retail%20Company%20A_Demand_Planning_Dashboard%20v.1.xlsx): listed dashboard artifact; formula verification pending. Another same-named version exists under `excel/`; content equivalence has not been established. The one-byte extensionless entry in that folder is not a usable spreadsheet.
- [sales_data.csv](sales_data.csv): seven sample records dated July 21–24, 2025; columns date, sku, units_sold, revenue. This sample does not substantiate 104 weeks of history or reported forecast accuracy.
- [SOP](SOP-Demand-Planning.md), [continuous improvement](Continuous-Improvement.md), [implementation guide](implementation-guide.md): planning process and intended configuration. The guide describes additional inventory, campaign and supplier CSV inputs that are not present in this repository tree.

### Worked example and model caveat
The guide specifies reorder point = ROUNDUP(avg weekly demand × lead time weeks + 1.65 × StdDev, 0). With 100 units/week, two weeks lead time and a lead-time demand standard deviation of 20 units, the illustrative reorder point is 233 units. If StdDev instead denotes independent weekly demand variability, lead-time variability must be scaled appropriately (e.g. by square root of lead time under fixed lead time and independent demand). Confirm definitions in the workbook before use.

### Acceptance plan
Obtain complete time-stamped source history, confirm missing periods versus zero sales, establish a chronological holdout, report MAE/WAPE with denominator and benchmark, reconcile inventory and supplier data, and substantiate any savings against a comparable baseline. Do not interpret the seven-row sample as a validated forecast backtest. Numerical claims remain unverified.

## Reproducible reference model (new)
[Python reference model](reference_model.py) and [holdout results](reference-results.csv) use 24 explicitly synthetic weekly demand observations, with a 12-week rolling holdout and no future observations used in each forecast. Run `python reference_model.py` with Python 3 (standard library only). Independently recomputed arithmetic: four-week moving average MAE 4.354 units, WAPE 3.282%; naive baseline MAE 4.917 units, WAPE 3.706%. EOQ 322.49 units; safety stock 46.53 units; reorder point 247 units for the example assumptions. These reference outputs do not validate the original Excel workbook or its historical claims. Python script execution itself remains pending; outputs were independently calculated in JavaScript.

## Continuous improvement update
[Automated model QA](.github/workflows/model-qa.yml) added for the synthetic Python reference model, not the original workbook.

## Continuous improvement history
[Improvement log](IMPROVEMENT_LOG.md) — dated changes, scoped QA evidence, unresolved defects and next actions.
