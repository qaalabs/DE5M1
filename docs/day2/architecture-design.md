# Architecture Design

> Now you understand the business problem it is time to design a data engineering solution!

## Step 1: Data Architecture (10 minutes)

!!! success "Decide on your data storage"

- **Data types**: What mix of structured/semi-structured/unstructured data will you work with?
- **Storage approach**: Relational databases? NoSQL? Data warehouse? Distributed systems?
- **Data integration**: How will you connect your scattered data sources?

---

## Step 2: Data Quality Framework (10 minutes)

!!! success "Plan your approach to data quality"

- **Accuracy**: How will you ensure data is correct?
- **Completeness**: How will you handle missing data?
- **Consistency**: How will you standardise data across sources?
- **Timeliness**: How fresh does your data need to be?

---

## Step 3: Processing Pipeline (10 minutes)

!!! success "Design how data flows through your system"

- **Extract**: Where does data come from and how do you get it?
- **Transform**: What changes/calculations are needed?
- **Load**: Where does processed data go?
- **Batch vs Real-time**: What processing approach fits your needs?

---

## Step 4: Analytics & Output (10 minutes)

!!! success "Plan your analytics approach"

- **Descriptive analytics**: What happened? (dashboards, reports)
- **Predictive analytics**: What might happen? (forecasts, trends)
- **Prescriptive analytics**: What should we do? (recommendations, alerts)
