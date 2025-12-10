# 📘 Users & Articles CRUD Web Application

A structured and clean CRUD web application built with **Python + Flask**, designed to demonstrate backend routing, database design, and clean separation of responsibilities using controllers, services, and models.
The application allows users to register, log in, manage personal profiles, and create or delete articles.
The project is intentionally simple, readable, and suitable for educational purposes.

---

# ⭐ 1️⃣ Features

### 👤 User Features

* User registration
* User login / logout
* View all users
* View individual user profile
* Safe user deletion (with article cleanup via stored procedure)

### 📝 Article Features

* View all articles
* View a selected article
* Create a new article
* Delete an article

### 🏠 Main Page Logic

* Shows logged-in user (via sessions logic)
* If no user logged in → shows Login/Register links

---

# 🖼️ Screenshots 

![img.png](img.png)
![img_1.png](img_1.png)
![img_2.png](img_2.png)

---

# 🏗️ 2️⃣ Application Architecture

The project uses clean layered separation:

```
PythonApplication/
│
├── controllers/          # Request handlers (HTML + API logic)
│   ├── user_controller.py
│   └── article_controller.py
│
├── services/             # Business logic layer
│   ├── auth_service.py
│   ├── user_service.py
│   └── article_service.py
│
├── models/               # Database models + SQL operations
│   ├── user_model.py
│   └── article_model.py
│
├── db/
│   ├── connection.py      # PostgreSQL connection setup
│   └── migrations.sql     # Full DB schema with triggers & procedures
│
├── routes/
│   └── routes.py          # Route registration
│
├── templates/             # HTML templates
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── users.html
│   ├── profile.html
│   ├── articles.html
│   ├── article.html
│   └── new_article.html
│
├── static/
│   └── style.css
│
└── app.py                 # Flask entrypoint
```

### Why this structure works well

* Consistent separation of layers
* Clear responsibilities
* Easy to scale (e.g., add comments, likes, admin panel)
* Teaches best practices for Flask MVC-like architecture

---

# 🗄️ 3️⃣ Database Structure (Updated Based on Your Migration File)

Your migration file defines **three tables** + triggers + procedures:

---

## 📌 Table: users

| Field         | Type                           | Description            |
| ------------- | ------------------------------ | ---------------------- |
| id            | SERIAL PRIMARY KEY             | User ID                |
| email         | VARCHAR(255), UNIQUE, NOT NULL | Login email            |
| password_hash | VARCHAR(255), NOT NULL         | Hashed password        |
| full_name     | VARCHAR(255), NOT NULL         | Displayed name         |
| created_at    | TIMESTAMP DEFAULT NOW()        | Creation timestamp     |
| updated_at    | TIMESTAMP DEFAULT NOW()        | Auto-updated timestamp |

---

## 📌 Table: articles

| Field      | Type                                  | Description           |
| ---------- | ------------------------------------- | --------------------- |
| id         | SERIAL PRIMARY KEY                    | Article ID            |
| author_id  | INTEGER NOT NULL REFERENCES users(id) | Article author        |
| title      | VARCHAR(255) NOT NULL                 | Title                 |
| body       | TEXT NOT NULL                         | Article content       |
| created_at | TIMESTAMP DEFAULT NOW()               | Created               |
| updated_at | TIMESTAMP DEFAULT NOW()               | Updated automatically |

### Indexes

```
CREATE INDEX idx_articles_author_id ON articles(author_id);
```

Purpose: faster filtering by author.

---

## 📌 Table: sessions

Used for simple login session persistence.

| Field      | Type                         | Description          |
| ---------- | ---------------------------- | -------------------- |
| id         | SERIAL PRIMARY KEY           | Session ID           |
| user_id    | INTEGER REFERENCES users(id) | Owner user           |
| token      | VARCHAR(255) UNIQUE NOT NULL | Session token        |
| created_at | TIMESTAMP DEFAULT NOW()      | Created              |
| expires_at | TIMESTAMP NOT NULL           | Expiration timestamp |

---

## 🔗 Relationships

* **1 user → many articles**
* **1 user → many sessions**

Cascade rules:

* Articles do **NOT** delete when user deletes (ON DELETE RESTRICT)
* But safe_delete_user procedure handles cleanup manually

---

# 📊 ER Diagram Placeholder

![ER Diagram](diagram.svg)

---

# 🖼️ Table Screenshots

![img_3.png](img_3.png)
![img_4.png](img_4.png)

---

# ⚙️ 4️⃣ SQL Logic: Triggers, Procedures, Transactions

## 🔥 Trigger Function: `set_updated_at`

Automatically updates `updated_at` field on UPDATE.

```sql
CREATE OR REPLACE FUNCTION set_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at := NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;
```

### Applied to:

* users
* articles

```sql
CREATE TRIGGER trg_users_set_updated_at
BEFORE UPDATE ON users
FOR EACH ROW
EXECUTE FUNCTION set_updated_at();
```

```sql
CREATE TRIGGER trg_articles_set_updated_at
BEFORE UPDATE ON articles
FOR EACH ROW
EXECUTE FUNCTION set_updated_at();
```

Purpose: keep modification timestamps consistent without manual updates.

---

## 🛠 Stored Function: `create_user`

Creates a user and returns new user ID.

```sql
CREATE OR REPLACE FUNCTION create_user(
    p_email         VARCHAR,
    p_password_hash VARCHAR,
    p_full_name     VARCHAR
)
RETURNS INTEGER AS $$
DECLARE
    v_id INTEGER;
BEGIN
    INSERT INTO users (email, password_hash, full_name)
    VALUES (p_email, p_password_hash, p_full_name)
    RETURNING id INTO v_id;

    RETURN v_id;
END;
$$ LANGUAGE plpgsql;
```

---

## 📝 Stored Function: `create_article`

Inserts a new article and returns ID.

```sql
CREATE OR REPLACE FUNCTION create_article(
    p_author_id INTEGER,
    p_title     VARCHAR,
    p_body      TEXT
)
RETURNS INTEGER AS $$
DECLARE
    v_id INTEGER;
BEGIN
    INSERT INTO articles (author_id, title, body)
    VALUES (p_author_id, p_title, p_body)
    RETURNING id INTO v_id;

    RETURN v_id;
END;
$$ LANGUAGE plpgsql;
```

---

## 🧹 Stored Function: `safe_delete_user`

Deletes user articles first, then the user.

```sql
CREATE OR REPLACE FUNCTION safe_delete_user(p_user_id INTEGER)
RETURNS VOID AS $$
BEGIN
    DELETE FROM articles WHERE author_id = p_user_id;
    DELETE FROM users WHERE id = p_user_id;
END;
$$ LANGUAGE plpgsql;
```

Purpose:

* prevents foreign key violation
* ensures clean removal of user data

---

# 🌐 5️⃣ API Routes (Based on Your routes.py)

---

## 👤 User Routes

| Method | Endpoint                | Description                 |
| ------ | ----------------------- | --------------------------- |
| GET    | /login                  | Login page                  |
| POST   | /login                  | Login action                |
| GET    | /register               | Registration page           |
| GET    | /users                  | Users HTML list             |
| GET    | /users/<id>             | User profile page           |
| POST   | /register → POST /users | Register user               |
| GET    | /users                  | API: get all users          |
| GET    | /users/<id>             | API: get user               |
| DELETE | /users/<id>             | API: delete user            |
| POST   | /users/<id>/delete      | Delete user via HTML button |
| POST   | /logout                 | Logout                      |

---

## 📝 Article Routes

| Method | Endpoint              | Description                    |
| ------ | --------------------- | ------------------------------ |
| GET    | /articles             | Articles list page             |
| GET    | /articles/new         | New article form               |
| GET    | /articles/<id>        | Article page                   |
| POST   | /articles             | Create article                 |
| GET    | /articles             | API: get all articles          |
| GET    | /articles/<id>        | API: get one article           |
| DELETE | /articles/<id>        | API: delete article            |
| POST   | /articles/<id>/delete | Delete article via HTML button |

---

# 🚀 6️⃣ Installation & Running

### Requirements

* Python 3.x
* Flask
* PostgreSQL
* psycopg2

---

### Install dependencies

```
pip install -r requirements.txt
```

---

### Configure DB connection

`db/connection.py` should contain:

```
host="localhost"
dbname="your_db"
user="postgres"
password="your_password"
```

---

### Apply migrations

```
psql -d your_db -f db/migrations.sql
```

---

### Run the application

```
python app.py
```

---

# 📂 7️⃣ Project Structure

```
PythonApplication/
  controllers/
  services/
  models/
  db/
  routes/
  static/
  templates/
  app.py
```


