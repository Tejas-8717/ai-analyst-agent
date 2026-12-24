# Knowledge Base

- Table name: successful_candidates
- One row = one Lok Sabha constituency.
- Total rows = 542. Surat is excluded.

## Columns      
- "SL No": serial number
- "State": state name
- "Constituency": constituency name
- "Constituency Type": GEN, SC or ST
- "Total Valid Votes": total valid votes
- "Winner Name": winning candidate
- "Winner Gender": MALE or FEMALE
- "Winner Party": winning party, example BJP, INC
- "Winner Votes": votes of winner
- "Runner Up Name": second candidate
- "Runner Party": runner party
- "Runner Votes": votes of runner
- "Margin": winner votes minus runner votes
- "Margin %": margin percentage



## Metric definitions- 
- Total Seats = COUNT(*)
- Women Winners = count where Winner Gender = 'FEMALE'
- Women % = Women Winners * 100.0 / Total Seats
- Avg Margin % = AVG("Margin %")
- Highest Margin = MAX(Margin)
- Closest Fight = MIN(Margin)
- Column names have spaces, so always use double quotes in SQL.


## Safety
- Only SELECT query is allowed..
- Never use DELETE, DROP, UPDATE or INSERT.

## Rules- 
- "Party" always means Winner Party, unless question says runner up.
- Always quote column names with spaces: "Winner Party", "Margin %".
- State names are full names. Maharashtra, not MH.
- Return only one SQL SELECT query. No explanation.
