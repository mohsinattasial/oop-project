# Flatmates Bill Splitter — Tkinter

Python desktop app to split a bill proportionally to days each flatmate stayed.

## Run the desktop app
```bash
python main.py
```

Uses Python standard library and Tkinter.

## Run the Streamlit app locally

From the repository root, install the web app's dependencies and start the server with the same Python interpreter:

```bash
python -m pip install -r streamlit_cloud/requirements.txt
python -m streamlit run streamlit_cloud/app.py
```

Open the local URL printed in the terminal. Enter the bill amount and one flatmate per line (for example, `Ali, 30`), then select **Calculate shares**. Press Ctrl+C in the terminal to stop the server.

## Example
For a Rs 6,000 bill with 30, 20 and 10 days, shares are Rs 3,000, Rs 2,000 and Rs 1,000 respectively.

The application rejects invalid or negative bill amounts and non-positive stay durations. Calculated shares are rounded to two decimal places.

- `main.py`: main GUI and calculation classes.

Author: Mohsin Atta.
