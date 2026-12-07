# Hardware Store Inventory & Sales Management System

A full-stack web application built with **Python**, **Flask**, and **SQLite** to manage hardware store inventory, process sales via barcode lookup, and analyze stock distribution using **Pandas**, **NumPy**, and **Matplotlib**.

## Key Features
- **Product Management (CRUD):** Add new items, update pricing and stock quantities, and remove records through a web dashboard (`index.html`).
- **Barcode Lookup:** Instant product search and retrieval using barcode numbers.
- **Automated Sales & Stock Tracking:** Automatically deducts inventory upon sale and logs transactions across relational SQLite tables.
- **Data Analysis & Visualization:**
  - **Pandas:** Queries and aggregates inventory and sales records from SQLite.
  - **NumPy:** Performs financial and stock valuation calculations.
  - **Matplotlib:** Generates stock distribution charts rendered on the analytics page (`istatistik.html`).

## Tech Stack
- **Backend & Web Framework:** Python 3, Flask
- **Data Analysis & Visualization:** Pandas, NumPy, Matplotlib
- **Database:** SQLite (`sqlite3`)
- **Frontend:** HTML / Jinja2 Templates

## Project Structure
```text
hirdavat-stok-sistemi/
├── assets/
│   ├── dashboard.png     # Main inventory panel screenshot
│   ├── analytics.png     # Statistics & chart view screenshot
│   └── er-diagram.pdf    # Database ER diagram
├── templates/
│   ├── index1.html        # Main management dashboard
│   └── istatistik.html   # Data analytics and chart view
├── app1.py                # Flask routes, analytics, and chart generation
├── database1.py           # SQLite connection helper
├── models1.py             # OOP Product (Urun) model with stock validation
├── schema.sql            # SQLite table definitions (products, sales, movements)
├── requirements.txt      # Python dependencies
└── README.md
```

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/akkasilayda24-code/hirdavat-stok-sistemi.git
   cd hirdavat-stok-sistemi
   ```

2. **Install required libraries:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app1.py
   ```

4. **Open in browser:**
   Navigate to `[http://127.0.0.1:5000](http://127.0.0.1:5000)`

## Screenshots
| Main Dashboard (`index1.html`) | Analytics & Stock Charts (`istatistik.html`) |
| :---: | :---: |
| ![Dashboard Preview](assets/dashboard.png) | ![Analytics Preview](assets/analytics.png) |
