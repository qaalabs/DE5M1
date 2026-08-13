## <mark>Data Cleaning with Python</mark>

**Notebook:** `python/python_cleaning.ipynb` (in the `techmart` repo cloned this morning at SSMS-SETUP)

**Solution key:** `python/python_cleaning.txt` - trainer reference only, don't hand this to learners; use it to unblock a stuck group rather than posting the answer

### Part 1: Load and Explore (10 mins)

- Open the notebook, run the setup/import cell and the load-data cell
- Ask the room: "What problems do you see?" - tie this back to what they found in this morning's `MESSY-DATA` chat activity, they should recognise the same issues now sitting in a dataframe
- Point out `df.dtypes` and `df.isnull().sum()` output - this is the same messy CSV, now inspectable in pandas

### Part 2: Data Cleaning Challenges (50 mins)

Learners work through the 5 TODO challenges at their own pace, in order:

1. **Categories** - standardise inconsistent naming with a mapping dict (easiest, start here)
2. **Prices** - strip `£`, handle `"£649.99 + £89.99"` style multi-price strings
3. **Dates** - `pd.to_datetime()` across mixed formats, including the `"March 2024"` special case
4. **Duplicate customers** - group by name, spot variant emails/phones (noticeably harder - grouping logic)
5. **Business columns** - open-ended: high-value flag, customer type, order month, price category (stretch)

- Beginners: aim to finish Challenges 1-2 solidly rather than rushing all 5
- Experienced learners: push into 4-5, or try the "complex" duplicate-row-splitting version (multiple products per row) from the solution key
- Circulate and unblock rather than lecture - each challenge has hints already in the notebook markdown

### Timing note

- If running short, Challenges 1-3 are the core outcome - 4-5 are stretch and can be skipped or left as take-home
- Don't let one group get stuck on Challenge 2's price parsing for more than a few minutes - nudge them toward `.replace('£', '')` and `.split('+')`

### Wrap

- Close by connecting back to this morning: SQL gave us structure, Python gives us the muscle to clean data before it goes anywhere near that structure
- Cleaned data + database structure = ready for the ETL work later in the programme
