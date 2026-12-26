# Raftaar: Bus Reservation System

A full-stack bus booking app: a single-page web interface, a Flask REST API and a data engine written in C++.

*ICT course project.*

![C++17](https://img.shields.io/badge/C%2B%2B-17-00599C?logo=cplusplus&logoColor=white)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-REST%20API-000000?logo=flask&logoColor=white)

![Admin dashboard](docs/images/admin-dashboard.png)

## Features

**Passengers**
- Sign up, log in and recover an account with security questions
- Search trips by city and date, view the seat map and book seats
- See booking history, request refunds and earn loyalty rewards

**Admins**
- Dashboard with revenue, fleet and booking totals
- Manage users, buses, cities and trips

![Search page](docs/images/search.png)

## How it works

```text
Browser (1.html)  ->  Flask API (app.py)  ->  C++ engine (main.cpp)  ->  text files (output/)
```

Flask runs the compiled C++ program once per request and passes its JSON reply back to the browser. The C++ engine holds the booking rules and reads and writes all of the data.

## Run it

You need Python 3 and `g++` with C++17 support.

```bash
git clone https://github.com/saroshzaheer/bus-reservation-system.git
cd bus-reservation-system
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open <http://127.0.0.1:5000>. The C++ engine is compiled automatically on the first start.

Demo accounts (made-up data):

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `DemoAdmin1` |
| User | `demo` | `Demo1234` |

The sample trips have past dates. Add a new trip as admin to try a booking.

## Tests

```bash
python -m unittest -v tests.test_backend
```

The tests compile the engine and run it in a temporary folder, so the demo data stays unchanged.

## Project structure

| Path | Purpose |
|---|---|
| `main.cpp` | C++ engine: users, trips, seats, bookings, refunds, admin actions |
| `app.py` | Flask API and web server |
| `1.html` | Single-page frontend |
| `output/` | Text-file storage with demo data |
| `tests/` | Backend tests |

## Known limitations

This is a learning project, so run it on your own machine only:

- Passwords are stored as plain text.
- The admin API does not check who is calling it.
- Text-file storage is not safe for many users writing at once.
