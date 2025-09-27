# Attendance System

This project is an **Attendance System** that uses **QR codes** and a database to track who is present.
It supports **PostgreSQL, MySQL, SQLite, and Supabase (with Session Pooler)**.

Don’t worry if you’re new to coding — this guide explains every step like a recipe. If you can follow instructions, you can run this project. ✅

---

## 🛠️ Requirements

Before running the project, install the following:

1. **Python 3.11+**

   * Download: [python.org](https://www.python.org/downloads/)
   * During installation, **check the box that says “Add Python to PATH.”**
   * Verify installation by running in your terminal:

     ```bash
     python --version
     ```

   ![Python installation check](./screenshots/python-version.png)

2. **PostgreSQL** (if using locally)

   * Download: [postgresql.org](https://www.postgresql.org/download/)
   * Note your **username**, **password**, and **database name**. You’ll need them.

   ![Postgres installer](./screenshots/postgres-install.png)

3. **(Optional) Supabase**

   * Create a free account at [supabase.com](https://supabase.com/)
   * Go to your project → Database settings → Copy the **Session Pooler Connection String.**

   ![Supabase session pooler](./screenshots/supabase-session-pooler.png)

---

## 📂 Step 1: Get the Code

Open your terminal (PowerShell on Windows, Terminal on Mac/Linux) and run:

```bash
git clone https://github.com/your-username/attendance_system.git
cd attendance_system
```

This downloads the project and moves you into the folder.

![Clone repository](./screenshots/git-clone.png)

---

## 🐍 Step 2: Create a Virtual Environment

A **virtual environment** is a box where Python installs project-specific packages.

```bash
python -m venv venv
```

Activate it:

* **Windows**

  ```powershell
  .\venv\Scripts\activate
  ```
* **Mac/Linux**

  ```bash
  source venv/bin/activate
  ```

When successful, your terminal will start with `(venv)`.  ✅

![Virtual environment activated](./screenshots/venv-activated.png)

---

## 📦 Step 3: Install Dependencies

Install everything the project needs:

```bash
pip install -r requirements.txt
```

![Pip install](./screenshots/pip-install.png)

---

## ⚙️ Step 4: Configure Environment Variables

The system reads settings (like database credentials) from a file called `.env`.
Create `.env` in the root folder and add:

```ini
# Database type: "postgresql", "mysql", "sqlite", or "supabase"
DB_TYPE=postgresql

# PostgreSQL settings
DB_NAME=attendance_db
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

# Supabase (only if DB_TYPE=supabase)
SUPABASE_DB_URL=postgresql://username:password@host:6543/database

# Scanner settings
SCAN_INTERVAL=1.0
CAMERA_INDEX=0

# QR code directory
QR_SAVE_DIR=qrcodes
```

👉 If using **Supabase**, set `DB_TYPE=supabase` and paste your **Session Pooler URL** into `SUPABASE_DB_URL`.
👉 If using **SQLite**, set `DB_TYPE=sqlite` and ignore the other fields.

![Env file example](./screenshots/env-file.png)

---

## 🗄️ Step 5: Create the Database Tables

Run:

```bash
python database/db_setup.py
```

This creates the `students` and `attendance` tables in your database.

![DB setup](./screenshots/db-setup.png)

---

## ▶️ Step 6: Run the System

Start the program:

```bash
python main.py
```

This will:

* Open your camera 📷
* Scan QR codes 🔲
* Mark attendance in your database ✅

![Run system](./screenshots/run-system.png)

---

## 🧪 Step 7: Run Tests (Optional)

To check if everything works:

```bash
pytest -v
```

If that doesn’t work, try:

```bash
python -m pytest -v
```

![Pytest results](./screenshots/pytest-results.png)

---

## 🎉 Done!

You’ve set up the Attendance System. Next steps:

* Add users into the database.
* Generate their QR codes.
* Scan them with your camera.

---

## 📖 Troubleshooting

* ❌ **Database connection failed** → Check your `.env` credentials.
* ❌ **Supabase error** → Make sure you’re using the **Session Pooler URL** (not the direct connection string).
* ❌ **Camera not found** → Try changing `CAMERA_INDEX` to `1` in `.env`.

---

## 📝 Notes

* `SCAN_INTERVAL` controls how fast scans happen (in seconds).
* QR codes are saved inside the `qrcodes/` folder.
* Works with PostgreSQL, Supabase, MySQL, or SQLite depending on `.env`.

---

✨ That’s it! If you followed step by step, you now have a working Attendance System.
