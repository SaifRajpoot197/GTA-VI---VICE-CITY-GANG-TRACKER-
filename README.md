# Gang Roster & Stats Analyzer

A simple Python script built to practice data structures and basic **pandas** DataFrame operations. It tracks gang members, categorizes their skill levels based on stats, adds new members dynamically, and performs basic data analysis.

## Features

* **Skill Classification:** Iterates through raw dictionary data to classify members as `PRO` (20+ kills) or `NOOB` (< 20 kills).
* **Dynamic Member Addition:** Uses a custom `add_member()` function to append new records to the dataset before generating the DataFrame.
* **DataFrame Conversion:** Converts a standard Python dictionary into a structured `pandas.DataFrame`.
* **Top Performer Lookup:** Uses `.idxmax()` to locate and display the member with the highest kill count.
* **Data Filtering:** Filters out players with fewer than 20 kills using boolean indexing.
* **Data Sorting:** Sorts the roster in ascending order based on kill count.

## Prerequisites

* Python 3.10 or higher
* `pandas` library

## Installation

1. Clone this repository or copy the script to your local machine.
2. Install the required dependency:
   ```bash
   pip install pandas
   ```

## Usage

Run the script from your terminal:
```bash
python main.py
```

## Example Output

```text
Jason  - PRO
Lucia  - PRO
Yasmina  - NOOB
Tonny  - NOOB
Brain  - NOOB
========Add Member========
      Name  Kills       City
0    Jason     27  Vice City
1    Lucia     25  Vice City
2  Yasmina      3  Vice City
3    Tonny      6  Vice City
4    Brain     10  Vice City
5    Randy      8  Vice City
========Top Killer========
Top Killer:
 Name         Jason
Kills           27
City     Vice City
Name: 0, dtype: object
========Less Kills========
      Name  Kills       City
2  Yasmina      3  Vice City
3    Tonny      6  Vice City
4    Brain     10  Vice City
5    Randy      8  Vice City
========Sorted========
      Name  Kills       City
2  Yasmina      3  Vice City
3    Tonny      6  Vice City
5    Randy      8  Vice City
4    Brain     10  Vice City
1    Lucia     25  Vice City
0    Jason     27  Vice City
```
