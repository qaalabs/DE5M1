# DE5M1 - Fundamentals of Data Engineering

## Day 1 - Design
Today is about understanding a real business problem before you touch any technology - you'll spend the day thinking like a data engineer who's just been called in to help a struggling company, and by the end you'll have a database design ready to build tomorrow.

### Meeting TechMart
The day opens with introductions and a look at your VM setup, then drops you straight into a business scenario you'll work with for the rest of the day.

- After a short round of introductions, you'll be split into groups, each representing a different department at TechMart: Customer Analytics, Inventory & Supply Chain, Marketing & Campaigns, Financial Reporting, Operational Dashboards, or Data Governance & Security. Each group reads its own scenario brief and works out the one biggest data challenge holding that department back.
- You'll report back to the class on your department's challenge and why it matters to the business.
- Then you'll dig deeper into the business context behind your challenge - identifying stakeholders, what data you have versus what you need, and what "success" would actually look like - before sharing your findings with the room.

### Designing the Solution
After lunch you'll move from understanding the problem to designing a data engineering solution for it.

- Working in your groups, you'll make decisions about data architecture (what storage approach fits, how to integrate scattered sources), data quality, the processing pipeline (extract, transform, load), and the kind of analytics you want to produce, then report back on your design choices.
- You'll see a quick demo of a tool for sketching database designs visually.
- The day closes with the full TechMart business scenario: an online electronics retailer that has outgrown its spreadsheets. You'll design the entities and relationships (customers, products, categories, orders, order items) needed to fix TechMart's data problems, and compare your design with the rest of the class. Tomorrow, you'll turn this design into a working database.

## Day 2 - Build
Today you turn yesterday's design into something real - you'll build an actual database from messy data, start writing SQL and Python, and take your first look at cloud infrastructure.

### From Messy Spreadsheet to Working Database
The morning starts with a genuinely messy TechMart spreadsheet and ends with a real SQL Server database.

- You'll open the messy data file yourself and note the problems you can see: duplicate information, inconsistent naming, multiple values crammed into single cells, missing data.
- In breakout groups, you'll identify the entities hiding in that mess (the separate "things" that need their own table), then add columns, data types, and primary/foreign keys to each one, sketching it all out as an Entity-Relationship Diagram (ERD).
- After comparing your ERD with the class, you'll get the TechMart project onto your VM and open the database software, where you'll watch your entity designs become real tables with primary and foreign keys, and see a visual ERD generated to compare against your own.
- You'll then run a set of pre-written queries against the new database - filtering, joining, grouping - and think about what business question each one answers, and how hard (or impossible) that question would have been to answer from the original spreadsheet.
- The morning finishes with your first introduction to Python: getting comfortable in a notebook environment, covering the basics of variables, lists and dictionaries, and loading the TechMart data ready for analysis.

### Cleaning Data & Looking Ahead
The afternoon shifts from building the database to cleaning data with code, then zooms out to where that database might actually live.

- You'll go back into the messy TechMart data, this time using Python to actually clean it up, putting the fundamentals from the morning into practice.
- In a group investigation, you'll research one infrastructure model - cloud native, on-premise, or hybrid - plus a group specifically comparing cost and scalability across the three, and present a short summary of what you found. This is deliberately preparing you for later apprenticeship work investigating your own organisation's infrastructure.
- The day, and the module, wraps up with a short evaluation before you close out.
