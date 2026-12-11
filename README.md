# FuelSense

Fuel sales forecasting and stock monitoring for petrol pumps.

FuelSense turns a pump's daily registers into three answers every morning: how much each fuel will sell this week, when to order the next tanker, and whether any fuel has gone missing.

**Team:** Aanam Khan, Harika T B, Saanvi Prasad P, Varshini M S
Department of Statistics and Data Science, CHRIST (Deemed to be University), 2026–27

## Run it on your laptop

1. Install Python 3.11 or 3.12 (not 3.13: some libraries do not support it yet), MySQL 8 and Git.
2. In MySQL Workbench run: `CREATE DATABASE fuelsense;`
3. In a terminal, inside this folder:
   ```bash
   python -m venv venv
   venv\Scripts\activate          # Windows  (Mac: source venv/bin/activate)
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and fill in your MySQL password and an admin email and password.
5. Create the tables and the first admin user:
   ```bash
   flask --app app init-db
   ```
6. Start the app:
   ```bash
   flask --app app run --debug
   ```
7. Open http://127.0.0.1:5000

## Folders

| Folder | Contents | Owner |
|---|---|---|
| `modules/stock` | Data entry, stock history, loss alerts | Aanam |
| `modules/forecast` | Sales forecasting | Harika |
| `modules/reorder` | Reorder suggestion, crude oil study, dashboard | Saanvi |
| `modules/auth_chat` | Login, chatbot, admin | Varshini |
| `templates/` | HTML pages (all extend `base.html`) | Everyone |
| `notebooks/` | Cleaning, EDA, model training | Everyone |
| `data/sample/` | Synthetic sample data only | Everyone |

Real outlet data stays in `data/raw/`, which is never uploaded.
