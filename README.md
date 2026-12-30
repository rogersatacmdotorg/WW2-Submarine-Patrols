### This is a dataset of all United States WW2 Submarine Patrols, WW2 Submarines, and WW2 Submarine Commanders.

In October of 1945 COMSUBPAC put together a complete list of all WW2 submarine patrols. They used the high technology of 1945, a deck of punch cards with each card representing one patrol. They sorted, printed, and summed some of the columns to produce a final report printout on a tractor fed line printer then added a few typed column headings and totals.

In 1964 this document was microfilmed (with one duplicate page and many shadows across the data) as is shown in the file Departure_List.pdf.

This microfilm was processed in multiple steps:
1. The pdf was made into individual text format card files.
2. The text files are combined into a Departure_List.txt file through a provided .bat.
3. A provided python program converts the data to a csv.
4. Public data such as year of submarine build were added.

Results are available in data/processed/csv and data/processed/pdf as:
- Date_Departed.csv - csv version of Departure_List.txt

- WW2_Submarine_Patrols.csv - MASTER DATA - added sequence, count, and pdf page number

- All_WW2_Submarines.csv - pivot of master data
- Lost_WW2_Submarines.csv - Only patrols of lost submarines
- WW2_Submarine_Monthly_Results.csv - pivot of master data
- WW2_Submarine_Area_Results.csv - pivot of master data
- WW2_Results_by_Submarine.csv - pivot of master data
- WW2_Results_by_Submarine_Build_Year.csv - pivot of master data
- WW2_Submarine_Commanders.csv - pivot of master data


Information from Page 1 of the pdf:
Departure List
Results of U.S. Submarine War Patrols Listed Chronologically
by Date Underway for Patrol
Based on Task Force Commanders' Assessments
Date from records of Sorg
Office of Strategic Planning
22 October 1945 - COMPUBPAC

Note:
- Only ships over 499 tons are counted toward sinkings, and ships damaged.
- There are 1682 war patrols and one "NO PAT" included apparently because an avaitor was rescued. A total of 1683 cards.
- No mention of mine laying is made. 369 patrols show no contact.
- A patrol, even if ships are attacked, is called NOT sucessful unless tonnage was sunk or damaged or if no avaitor was rescued.

#### The report was imported using the following key (Date_Departed_Key.txt):

DATA KEY & COLUMN SPECIFICATION: Date_Departed.pdf (85-Column Fixed-Width)

```console
SOURCE DOCUMENT
  Title:       Departure List: Results of U.S. Submarine War Patrols Listed
               Chronologically by Date Underway for Patrol
  Authority:   Office of Strategic Planning, COMSUBSPAC (22 October 1945)
  Data Source: Records of SORG (Submarine Operations Research Group)
  Scope:       PDF Pages 3-28 (Data Pages 1-26), 1941-1945

--------------------------------------------------------------------------------
1. FIXED-WIDTH COLUMN LAYOUT (85 CHARACTERS PER LINE, 1-INDEXED)
--------------------------------------------------------------------------------

Columns  Width  Align  Field Name / Original SORG Column Header
-------  -----  -----  ---------------------------------------------------------
01-12      12   Left   SUBMARINE NAME
13-14       2   Left   COMMANDING OFFICER - FIRST & MIDDLE INITIALS
15          1   --     Blank separator (space)
16-29      14   Left   COMMANDING OFFICER - LAST NAME & SUFFIX
30          1   Left   SUCCESSFUL OR NOT
31          1   --     Blank separator (space)
32          1   Left   COMMAND (Command Code)
33          1   --     Blank separator (space)
34-38       5   Right  DATE OF DEPARTURE (MMDDY: 2-digit Month, 2-digit Day, 1-digit Year)
                         - Columns 34-35: MONTH OF DEPARTURE (01-12)
                         - Columns 36-37: DAY OF DEPARTURE (01-31)
                         - Column  38:    YEAR OF DEPARTURE (1=1941, 2=1942, 3=1943, 4=1944, 5=1945)
39          1   --     Blank separator (space)
40-44       5   Right  DATE OF RETURN (MMDDY: 2-digit Month, 2-digit Day, 1-digit Year)
                         - Columns 40-41: MONTH OF RETURN (01-12)
                         - Columns 42-43: DAY OF RETURN (01-31)
                         - Column  44:    YEAR OF RETURN (1=1941, 2=1942, 3=1943, 4=1944, 5=1945)
                         - Special Value: " * * " indicates submarine lost / overdue on patrol
45          1   --     Blank separator (space)
46-47       2   Right  DAYS AT SEA
48-51       4   Right  NUMBER SHIPS ATTACKED (OVER 499 TONS)
52-55       4   Right  NUMBER SHIPS SUNK (OVER 499 TONS)
56          1   --     Blank separator (space)
57-63       7   Right  TOTAL TONS SUNK (Task Force Commander's assessment)
64          1   --     Blank separator (space)
65-67       3   Right  NUMBER SHIPS DAMAGED (OVER 499 TONS)
68          1   --     Blank separator (space)
69-76       8   Right  TOTAL TONS DAMAGED (Task Force Commander's assessment)
77          1   --     Blank separator (space)
78-79       2   Right  NUMBER AVIATORS RESCUED
80          1   --     Blank separator (space)
81-83       3   Right  SUBMARINE HULL NUMBER (USN SS hull designation number)
84-85       2   Right  PATROL NUMBER

--------------------------------------------------------------------------------
2. FIELD CODES & SPECIAL MARKERS
--------------------------------------------------------------------------------

COMMAND CODE (Column 32) — Printed on Header of Data Page 1 (PDF Page 3):
  A = ATLANTIC
  B = BRISBANE
  D = DUTCH HARBOR
  F = FREMANTLE
  P = PEARL HARBOR
  T = TWO COMMANDS (Patrol operated under / transited between two commands)

SUCCESSFUL OR NOT (Column 30):
  S = Successful patrol (per Task Force Commander's assessment)
  N = Unsuccessful patrol (per Task Force Commander's assessment)
  [Blank] = Not assessed / submarine lost on patrol

YEAR DIGIT ENCODING (Columns 38 & 44):
  1 = 1941
  2 = 1942
  3 = 1943
  4 = 1944
  5 = 1945

SPECIAL SYMBOLS & OMISSIONS IN TRANSCRIPTION:
  * *     In Columns 40-44 (Date of Return), denotes a submarine lost in action,
          sunk, or missing/overdue while on that war patrol.
  NO PAT  Appears after CO name on select non-war-patrol entries (e.g., BOWFIN,
          AK TYREE NO PAT, Data Page 16 / PDF Page 18).
  Omitted Blank separator lines, monthly summary lines (e.g., 1556 96 29 ...*),
          checkmarks/tally marks on tonnage figures, and the war-end totals
          footer (TOTALS FOR THE WAR / 1682 PATROLS) are omitted so every line
          in the output file is a uniform 85-character patrol record.

```
The report was split into individual text pages: pdf_page*.txt
A bat script is provided to combine all text files: create_date_departed.bat
Python code is provided to turn Date_Departed.txt into Date_Departed.csv

