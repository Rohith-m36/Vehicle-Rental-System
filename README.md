# Vehicle Rental System (Streamlit)

A clean, beginner-friendly Vehicle Rental System web app built with Python and Streamlit.
This project converts a CLI-based rental system into an interactive web UI that supports:
- Fleet management (add / remove vehicles)
- Rent and return workflow
- Session-state backed data (persists while the app is running)
- Simple rent calculation rules for Cars, Bikes and Trucks

---

## Features

- Modern Streamlit UI with tabs:
  - **Available Vehicles** — browse currently available vehicles.
  - **Rent a Vehicle** — rent a vehicle for a given number of days; shows total rent.
  - **Return a Vehicle** — mark rented vehicles as returned.
  - **Fleet Dashboard** — full fleet table and remove vehicle action.
- Vehicles implemented with OOP:
  - `Vehicle` (abstract) → `Car`, `Bike`, `Truck`
  - `Customer` object for temporary tracking
- Uses `st.session_state` for in-memory persistence during app runtime.
- Easy to extend: add DB persistence (SQLite), images, receipts, auth, etc.

---

## Quick Start (Copy & Paste)

1. Create a Python virtual environment (recommended):

```bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# macOS / Linux
source .venv/bin/activate
