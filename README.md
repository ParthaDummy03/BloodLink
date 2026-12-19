# BloodLink

Save a Life Today — a modern blood donation platform connecting donors, requests, and blood banks across Bangladesh.

[![Django](https://img.shields.io/badge/Django-6.1-green?logo=django)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)](https://www.python.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?logo=bootstrap)](https://getbootstrap.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite)](https://www.sqlite.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## What is it?

**BloodLink** is a web application built to solve a simple but critical problem: finding the right blood donor quickly. Whether it's an emergency request or routine inventory tracking at a partner blood bank, BloodLink brings donors, recipients, and blood banks onto one platform.

### Core features

- **Donor search** — filter available donors by blood group, district, and upazila/thana
- **Donor registration** — sign up as a donor (age 18–60, Bangladeshi mobile validation)
- **Blood requests** — submit a patient request and instantly see matching available donors
- **Blood stock** — live inventory across partner blood banks with low-stock and expiry badges
- **Admin dashboard** — manage donors, requests, banks, and stock via Django admin
- **Dark mode** — theme persistence via localStorage

---

## How to learn & get started

If you're new to Django and want to learn from this project, here's a friendly path:

### 1. Clone and set up

```bash
git clone https://github.com/ParthaDummy03/BloodLink.git
cd BloodLink
```

Create and activate a virtual environment:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install django
```

### 2. Run the project

Apply migrations and start the development server:

```bash
python manage.py migrate
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** in your browser.

### 3. Explore the code

Start with these files to understand how the app works:

| File | What it does |
|------|--------------|
| `core/models.py` | Database models (Donor, BloodRequest, BloodBank, BloodStock) |
| `core/views.py` | Request handlers for each page |
| `core/urls.py` | URL routing |
| `core/forms.py` | Donor and blood request forms with validation |
| `core/admin.py` | Django admin configuration |
| `core/migrations/0001_initial.py` | Initial database schema |
| `bloodlink_site/settings.py` | Django project settings |
| `core/templates/core/` | HTML templates (base, home, dashboard, register, request, stock) |
| `core/templates/core/static/core/style.css` | Custom styles |

### 4. Things you can try to learn

1. **Add a new field** — e.g., add `email` to the `Donor` model and run `makemigrations` / `migrate`
2. **Customize validation** — edit `clean_mobile` or `clean_units` in `forms.py`
3. **Add a new page** — create a view, map it in `urls.py`, and add a template
4. **Seed sample data** — add donors and blood banks through the Django admin (`/admin/`)
5. **Style it** — tweak the CSS variables in `style.css` to change the theme colors

---

## Tech stack

- **Backend:** Django 6.1.2 (Python)
- **Frontend:** HTML5, Bootstrap 5.3, custom CSS
- **Database:** SQLite (development)
- **Theme:** Light/dark mode with CSS variables

---

## Project structure

```
BloodLink/
├── bloodlink_site/          # Django project config
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── core/                    # Main app
│   ├── migrations/
│   ├── templates/core/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── dashboard.html
│   │   ├── register.html
│   │   ├── request.html
│   │   └── static/core/style.css
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── manage.py
├── db.sqlite3
├── LICENSE
└── README.md
```

---

## Developers

| Name | Role | Focus |
|------|------|-------|
| **Partha Protim Biswas** | Frontend & Backend | Built the user interface with HTML5 and Bootstrap 5.3, and developed the Django views, URLs, forms, and templates that power donor search, registration, and blood requests. |
| **Auntu Chowdhury** | Database, Testing & Deployment | Designed the database models (Donor, BloodRequest, BloodBank, BloodStock), handled migrations and data integrity, and managed testing and deployment of the application. |

---

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests to improve BloodLink.

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m "Add your feature"`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a pull request

---

## License

This project is licensed under the [MIT License](LICENSE).

---

Made with ❤️ for Bangladesh
