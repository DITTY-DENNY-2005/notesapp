# 📝 LoftyNotes

LoftyNotes is a clean and minimal **Django-based notes & task management app** with support for **locked notes**, a **modern gradient UI**, and a **focused, distraction-free layout**.

Built for simplicity, privacy, and learning Django fundamentals.

---

## ✨ Features

- 🔐 Password-protected (Locked) notes  
- 🧾 Create, view, and manage notes  
- 🎯 Centered task view for better focus  
- 🎨 Smooth gradient UI  
- 👤 User authentication (Login / Logout)  
- 🔙 Simple back navigation  
- 📱 Responsive design  

---

## 🛠️ Tech Stack

- **Backend:** Django (Python)
- **Frontend:** HTML, CSS
- **Database:** SQLite
- **Authentication:** Django Auth System

---

## 🚀 Getting Started

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/loftynotes.git
cd loftynotes

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser(optional)
python manage.py runserver

Open on browser http://127.0.0.1:8000/M

---
## PROJECT STRUCTURE

loftynotes/
│
├── notes/
│   ├── templates/
│   │   └── notes/
│   ├── views.py
│   ├── models.py
│   └── urls.py
│
├── static/
│   └── css/
│       └── style.css
│
├── manage.py
└── README.md
