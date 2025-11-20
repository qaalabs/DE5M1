# Session 2: PLAN IT - Requirements & Design

## Part A: Stakeholder Discovery (10:50-11:30) - 40 minutes

### Individual Research Phase (10:50-11:05) - 15 minutes

**Activity: "Understanding Your Business Context"**

**Instructions for learners:**

> "You now know your department's biggest data challenge. Before jumping into technical solutions, you need to understand the business context deeper. Spend 15 minutes researching your specific situation."

**Individual tasks:**

- Review your department brief again
- Identify: Who are your key stakeholders and what do they really need?
- Research: What does "success" look like from a business perspective?
- Note: What are the consequences if this challenge isn't solved?

**Materials provided:**

- Department brief
- "Stakeholder Analysis Template" worksheet
- Access to realistic business scenarios/case studies

**Facilitator role:**

- Visit each breakout room briefly (2-3 mins each)
- Check understanding: "Can you explain your stakeholders' main pain points in your own words?"
- Ensure they're focusing on business impact, not technical solutions yet

### Group Collaboration Phase (11:05-11:30) - 25 minutes

**Activity: "Requirements Canvas Creation"**

**Instructions for groups:**

> "Now combine your individual research to create a clear picture of what success looks like for your department."

**Group task:** Create a "Requirements Canvas" covering:

1. **Business Objectives** (5 minutes):
   - What specific business problem are we solving?
   - How will we measure success?

2. **Key Stakeholders & Their Needs** (8 minutes):
   - Who are the people affected by this challenge?
   - What does each stakeholder actually need to do their job better?
   - What questions do they need answers to?

3. **Data Requirements** (7 minutes):
   - What data sources do we currently have?
   - What data do we need but don't have?
   - How fresh/accurate does the data need to be?

4. **Success Criteria** (5 minutes):
   - How will we know our solution is working?
   - What specific improvements will we see?

**Materials provided:**

- Digital whiteboard template for Requirements Canvas
- Examples from other industries (anonymised)

**Deliverable:**
Each group completes their Requirements Canvas - this becomes the foundation for technical design.

---

## Part B: Technical Planning (11:30-12:20) - 50 minutes

### Architecture Design Session (11:30-12:10) - 40 minutes

**Activity: "From Business Requirements to Technical Architecture"**

**Instructions for groups:**

> "Now you understand the business problem. Time to design a data engineering solution using the concepts from Module 1. You have 40 minutes to create your technical approach."

**Guided design process:**

#### Step 1: Data Architecture (10 minutes)

Using Module 1 concepts, decide:

- **Data types**: What mix of structured/semi-structured/unstructured data will you work with?
- **Storage approach**: Relational databases? NoSQL? Data warehouse? Distributed systems?
- **Data integration**: How will you connect your scattered data sources?

#### Step 2: Data Quality Framework (10 minutes)

Plan your approach to:

- **Accuracy**: How will you ensure data is correct?
- **Completeness**: How will you handle missing data?
- **Consistency**: How will you standardise data across sources?
- **Timeliness**: How fresh does your data need to be?

#### Step 3: Processing Pipeline (10 minutes)

Design how data flows through your system:

- **Extract**: Where does data come from and how do you get it?
- **Transform**: What changes/calculations are needed?
- **Load**: Where does processed data go?
- **Batch vs Real-time**: What processing approach fits your needs?

#### Step 4: Analytics & Output (10 minutes)

Plan your analytics approach:

- **Descriptive analytics**: What happened? (dashboards, reports)
- **Predictive analytics**: What might happen? (forecasts, trends)
- **Prescriptive analytics**: What should we do? (recommendations, alerts)

**Materials provided:**

- Architecture diagram templates
- Module 1 concept reference sheets
- Examples of different data architectures

**Facilitator role:**

- Visit each room every 10 minutes during each step
- Ask probing questions: "Why did you choose that storage approach?" "How does this solve your stakeholder needs?"
- Ensure they're applying Module 1 concepts, not just guessing
- Help groups that are struggling with technical decisions

### Quick Gallery Walk (12:10-12:20) - 10 minutes

**Activity: "Architecture Review"**

**Process:**

- Each group posts their architecture diagram in main room
- Everyone spends 2 minutes looking at each design
- Groups stick post-it notes with questions or suggestions
- No formal presentations yet - just visual sharing

**Purpose:**

- See different approaches to similar problems
- Cross-pollinate ideas before building phase
- Quick validation of technical thinking
- Build confidence for afternoon sessions

**Facilitator role:**

- Keep energy high and moving quickly
- Point out interesting differences in approaches
- Note any major misunderstandings to address after lunch
