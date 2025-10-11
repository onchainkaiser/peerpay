# 💸 PeerPay — P2P Payment Request API

**PeerPay** is a modern peer-to-peer (P2P) payment request platform built with **FastAPI** and **PostgreSQL**, designed to let users securely send, request, and track payments in real-time. It’s a lightweight, scalable SaaS-style API with support for authentication, 2FA, and admin-level oversight — built with developers and learners in mind.

---

## 🚀 Features

- 🔐 **JWT Authentication** — Secure login and signup system  
- 🔄 **Async-Ready Backend** — Fully asynchronous FastAPI endpoints  
- 💬 **Payment Requests** — Create, send, and approve/reject payment requests  
- 💾 **Data Isolation** — Each user has their own isolated transaction records  
- 🧩 **Admin Dashboard** — View all users and transactions in one place  
- 📨 **Email Notifications** — Alerts for incoming and completed requests  
- 📈 **Transaction History** — Track and filter payment logs  
- 🧠 **2FA Support (optional)** — Adds an extra security layer  

---

## 🧱 Tech Stack

| Layer | Technology |
|-------|-------------|
| Backend | FastAPI (async) |
| Database | PostgreSQL |
| ORM | SQLAlchemy / SQLModel |
| Auth | JWT (JSON Web Tokens) |
| Email | FastAPI-Mail / SendGrid |
| Deployment | Render / Railway / Docker |
| Testing | Pytest |

---

## 📂 Project Structure

peerpay/
│
├── app/
│ ├── main.py # Entry point
│ ├── auth/
│ │ ├── routes.py # Auth endpoints
│ │ ├── models.py # User model
│ │ └── utils.py # JWT & password utils
│ ├── payments/
│ │ ├── routes.py # Payment-related endpoints
│ │ ├── models.py # Payment & transaction models
│ │ └── schemas.py # Pydantic models
│ ├── core/
│ │ ├── config.py # Environment variables
│ │ ├── database.py # Async PostgreSQL setup
│ │ └── security.py # Token and hashing helpers
│ └── utils/
│ └── email.py # Email sending logic
│
├── tests/
│ └── test_auth.py
│
├── requirements.txt
├── .env.example
└── README.md

yaml
Copy code

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/onchainkaiser/peerpay.git
cd peerpay
2️⃣ Create and Activate a Virtual Environment
bash
Copy code
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows
3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Set Up Environment Variables
Create a .env file using the .env.example template:

bash
Copy code
DATABASE_URL=postgresql+asyncpg://user:password@localhost/peerpay_db
SECRET_KEY=your_jwt_secret_key
MAIL_USERNAME=your_email
MAIL_PASSWORD=your_email_password
MAIL_FROM=your_email
MAIL_PORT=587
MAIL_SERVER=smtp.gmail.com
5️⃣ Run the Application
bash
Copy code
uvicorn app.main:app --reload
🧪 Testing
bash
Copy code
pytest
🛠️ Roadmap
 Setup FastAPI + PostgreSQL + JWT

 Implement authentication & user management

 Add payment request logic

 Integrate 2FA

 Implement email notifications

 Build admin dashboard

 Add analytics and reporting

🤝 Contributing
Contributions are welcome!
Fork the repo, create a new branch, and submit a pull request.

🧑‍💻 Author
Uzoechi Chikamdabere David
Backend Developer | Founder of Embervest
📧 uzoechidavid09@gmail.com

📜 License
This project is licensed under the MIT License — feel free to use and modify.

💬 PeerPay is a personal learning project aimed at mastering scalable backend systems and real-world transaction flows using FastAPI.

yaml
Copy code

---

Would you like me to make it sound **more professional and corporate-style (for portfolio use)** or **developer-friendly and clean (for GitHub devs)**?  
I can rewrite it based on the tone you want.






