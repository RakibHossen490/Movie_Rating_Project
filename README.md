# Data Analysis Project

This project is designed for analyzing datasets using Python and the pandas library.

## Features

- Load and inspect CSV data
- Display the first few rows of your dataset
- Easily extendable for further data analysis

## Requirements

- Python 3.x
- pandas

## Setup

1. Install Python from [python.org](https://www.python.org/downloads/).
2. Install pandas:
   ```
   pip install pandas
   ```

## Usage

1. Place your CSV file in the project directory.
2. Edit `Analysis.py` and replace `'your_file.csv'` with your actual CSV file name.
3. Run the script:
   ```
   python Analysis/Analysis.py
   ```

## Example

```python
import pandas as pd

df = pd.read_csv('your_file.csv')
print(df.head())
```

## Troubleshooting

- If you see `ModuleNotFoundError: No module named 'pandas'`, install pandas with `pip install pandas`.
- Make sure you have selected the correct Python interpreter in your IDE.

## License

This project is for educational and personal use.
