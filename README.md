# Restful Booker API Automation

Automated API tests for the Restful Booker practice API using Python, pytest, and Requests.

## Test coverage

- Authentication
- Health check
- Get booking IDs and booking details
- Create a booking
- Update and partially update a booking
- Delete a booking

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run tests

```bash
pytest
```

The configured base URL is stored in `config/urllinks.json`.

## Project structure

```text
Hotel_Booking_API_Automation/
├── Hotel_Booking_Directory/  # pytest test modules
├── common_utilities/         # shared HTTP helpers
├── config/                   # environment configuration
├── req_res/request_body/     # request payload definitions
├── conftest.py               # pytest fixtures
└── requirements.txt
```

Do not commit credentials, generated reports, virtual environments, cache folders, or IDE configuration.
