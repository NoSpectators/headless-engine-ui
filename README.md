# Headless Engine UI

A demonstration of wrapping a **headless Fortran computation engine** with a **Python/Streamlit frontend**.  
This project shows how legacy scientific code can be integrated into a modern interactive interface, making numerical programs accessible and user-friendly.

---

## Project Overview

- **Fortran Engine:**  
  - Computes whether all digits of a given integer are odd  
  - Reads input from `stdin` and prints output to `stdout`  
  - Compiled via a Makefile for clean builds

- **Python Frontend:**  
  - Streamlit-based UI for collecting user input and displaying results  
  - Calls the Fortran engine using `subprocess`  
  - Fully separates the computation layer from the presentation layer

**Key Skills Demonstrated:**  
- Legacy code integration  
- Process communication (`stdin` / `stdout`)  
- Python/Streamlit UI design  
- Build automation with Makefile  
- Clean project structure and separation of concerns

---

## Project Structure
headless-engine-ui/
```
│
├── fortran/
│ ├── allDigitsOdd.f95 # Fortran source code
│ ├── allDigitsOdd # Compiled executable (ignored in Git)
│ └── Makefile # Build automation
│
├── frontend/
│ ├── app.py # Streamlit UI
│ └── runner.py # Python subprocess wrapper for Fortran
│
├── README.md # This file
└── .gitignore
```
---

## Requirements

- Python 3.10+  
- Streamlit (`pip install streamlit`)  
- gfortran (GNU Fortran compiler)  
- Optional: virtual environment for Python packages

---

## Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone <repo-url>
cd headless-engine-ui
```

2️⃣ Set up a Python virtual environment (recommended)
python -m venv venv
source venv/bin/activate      # Linux / Mac
venv\Scripts\activate         # Windows
pip install --upgrade pip
pip install -r requirements.txt

If requirements.txt does not exist yet, just run pip install streamlit.

3️⃣ Build the Fortran engine
cd fortran
make

Running the UI
cd ../frontend
streamlit run app.py

A browser window should open automatically

Enter an integer in the input box and click Check digits

Results will be displayed directly in the UI



