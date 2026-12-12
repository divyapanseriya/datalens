# DataLens

**A beginner-friendly, open-source Python toolkit for checking and cleaning tabular data.**

DataLens helps you understand a CSV or Excel dataset before using it. It reports missing values, duplicate rows, column types, unique values, and numeric summary statistics. A Streamlit app makes these checks available in a browser.

## Features

- Upload CSV and Excel files in the web app.
- Preview uploaded data.
- See row and column counts, missing cells, and duplicate rows.
- Inspect missing-value counts, percentages, data types, and unique values by column.
- View summary statistics for numeric columns.
- Download a CSV with duplicate rows removed.
- Use the analysis functions directly from Python.

## Quick start

You need Python 3.9 or newer.

1. Clone this repository.
2. Install the app dependencies:

   ```bash
   python -m pip install -e ".[app]"
   ```

3. Start the app:

   ```bash
   streamlit run app.py
   ```

4. Open the local address shown by Streamlit and upload a CSV or Excel file.

## Use the Python functions

```python
import pandas as pd
from datalens import analyze_dataframe, remove_duplicates

df = pd.read_csv("your_data.csv")
report = analyze_dataframe(df)

print(report["missing_cells"])
print(report["duplicate_rows"])

cleaned = remove_duplicates(df)
cleaned.to_csv("cleaned_data.csv", index=False)
```

## Run tests

```bash
python -m pip install -e ".[dev]"
pytest -q
```

GitHub Actions is configured to run the test suite on pushes and pull requests.

## Sample data

Try the small example dataset at [sample_data/sales_sample.csv](sample_data/sales_sample.csv).

## Privacy note

The app processes uploaded files in its running session. Do not upload confidential, personal, or production data to a hosted instance unless you have reviewed its hosting and privacy arrangements.

## Contributing

Bug reports, documentation improvements, tests, and feature ideas are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Roadmap

- Configurable missing-value handling.
- More cleaning options with previews before export.
- Additional file formats and profiling checks.
- Clearer reports for large datasets.

## License

DataLens is released under the MIT License. See [LICENSE](LICENSE).
