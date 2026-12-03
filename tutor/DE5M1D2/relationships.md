## <mark>Breakout into groups to create an ERD</mark>

Same groups as `ENTITIES` - they now turn their entity list into a full ERD.

- For each entity from the last activity, work out its columns, a data type per column (TEXT/NUMBER/DATE), and its unique identifier
- Then work out how the entities connect - which table needs a foreign key referencing another
- Before the breakout, quick Mermaid recap from yesterday's demo - show `day1/create-diagram.md` steps 2 and 4 (cardinality symbols, PK/FK)
- Each group draws its ERD in Mermaid on its own `notes.qaalabs.com` page (created in ~OPEN~ setup) - share each group's link in its breakout room
- Mermaid accepts any word as a type, so TEXT/NUMBER/DATE from the handout works as well as `string`/`int` in the example
- Circulate: the usual sticking point is spotting the foreign key direction (e.g. Orders references Customers, not the other way round) - point them back to their CustomerID/ProductID examples rather than giving the answer
- Groups should be ready to show and explain their diagram straight after this - that's `ERD-RB`

Ties to K3: normalisation, primary keys, and foreign keys are all on the slide/handout - use the group's own ERD as the worked example rather than lecturing the definitions cold.

### Text for the WebEx chat
```text
## Mermaid recap
https://qaalabs.github.io/DE5M1/day1/create-diagram
```
