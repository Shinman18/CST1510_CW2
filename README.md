# COVID-19 DATA DASHBOARD

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Demo Video](https://drive.google.com/file/d/1qlA-GeY_8lIEiUoHToatqi_ArdJLjX8D/view?usp=drive_link)

<img src="docs/screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

---

## About

This application provides a simple way for users to explore COVID-19 statistics from different countries and continents. Users can register an account, log in securely and view information through interactive charts, metrics and a data table.

The application uses data from the [disease.sh COVID-19 API](https://disease.sh/), which provides country-level COVID-19 statistics.

## Features

- **User registration** – users can create an account with a username and password.
- **Secure login** – passwords are hashed using bcrypt before being stored in the database.
- **User class** – represents a user account and includes a method for checking passwords.
- **SQLite database** – stores user accounts and COVID-19 records.
- **External data collection** – retrieves COVID-19 statistics using the disease.sh API.
- **Data processing** – uses Pandas to organise and process the dataset.
- **Interactive Streamlit dashboard** – displays COVID-19 statistics.
- **Continent filtering** – allows users to filter the dashboard by continent.
- **Metrics** – displays total records, cases and deaths.
- **Interactive charts** – visualises cases and deaths by continent.
- **Data table** – allows users to view the filtered dataset.
- **Automated tests** – uses pytest to test application functionality.

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| Web application | Streamlit |
| Database | SQLite |
| Security | bcrypt |
| Data processing | pandas |
| API requests | requests |
| Charts | Altair |
| Testing | pytest |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

Clone the repository:

```bash
git clone https://github.com/Shinman18/CST1510_CW2.git
cd CST1510_CW2
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Download the COVID-19 data:

```bash
python fetch_data.py
```

Load the data into the SQLite database:

```bash
python load_data.py
```

Start the application:

```bash
streamlit run main.py
```

## Usage

1. Open the application in your browser.
2. Use the Register tab to create an account.
3. Use the Login tab to sign in.
4. Open the Data Dashboard page.
5. Use the continent filter to select which regions you want to explore.
6. View the statistics, charts and data table.

## Project Structure

The project is organised into the following folders and files:

```text
CST1510_CW2/
│
├── main.py
├── fetch_data.py
├── load_data.py
│
├── app_model/
│   ├── db.py
│   ├── records.py
│   ├── schema.py
│   └── users.py
│
├── DATA/
│   ├── app.db
│   └── raw.csv
│
├── pages/
│   └── 1_Data.py
│
├── tests/
│   ├── test_users.py
│   └── test_records.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted using bcrypt rather than stored as plain text.
- Passwords are verified using bcrypt's password-checking functionality.
- SQL queries use parameterised values when inserting and retrieving user information to help protect against SQL injection.
- The application checks the user's login status before displaying the protected data dashboard.
- The SQLite database stores user account information and application data.

## Testing

The application includes automated tests written using pytest.

The tests cover:

**User tests (`test_users.py`):**

- Successful user registration.
- Rejection of empty usernames.
- Rejection of passwords shorter than eight characters.
- Prevention of duplicate usernames.
- Successful login with the correct password.
- Rejection of incorrect passwords.
- Rejection of usernames that do not exist.
- Rejection of usernames containing a colon.

**Records tests (`test_records.py`):**

- Loading data into the database.
- Retrieving records from the database.
- Checking database columns.

The project currently has **14 passing tests**.

Run all tests using:

```bash
python -m pytest -v
```

## Author

Shinay Singh Mehangra · M01128735 · [GitHub](https://github.com/Shinman18)

Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** [disease.sh COVID-19 API](https://disease.sh/)
- **Libraries:** [Streamlit](https://docs.streamlit.io/), [pandas](https://pandas.pydata.org/), [requests](https://docs.python-requests.org/en/latest/), [bcrypt](https://pypi.org/project/bcrypt/), [Altair](https://altair-viz.github.io/) and [pytest](https://docs.pytest.org/).
- **Generative AI:** ChatGPT and Copilot were used to assist with understanding code, debugging errors and developing tests. All code was tested as part of the project development.