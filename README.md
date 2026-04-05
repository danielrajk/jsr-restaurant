# 🍽 RSJ Restaurant Application

A full-stack restaurant management and ordering system built using **Streamlit**, **PostgreSQL**, and **Razorpay**.
This project simulates a modern food delivery interface similar to Swiggy/Zomato with admin control, image uploads, and payment integration.

---

## 🚀 Features

* 🛒 View food menu (card-based UI)
* 📸 Upload food images (admin panel)
* ➕ Add menu items dynamically
* 💳 Razorpay payment integration (order creation)
* 🧾 Cart system
* 🗄 PostgreSQL database (production-ready)
* 🎛 Admin dashboard (sidebar)

---

## 🧱 Tech Stack

* **Frontend/UI:** Streamlit
* **Backend Logic:** Python
* **Database:** PostgreSQL
* **Payment Gateway:** Razorpay
* **Deployment:** Streamlit Cloud / Render

---

## 📁 Project Structure

```
rsj-app/
│
├── main.py              # Main Streamlit application
├── db.py                # Database connection & setup
├── payment.py           # Razorpay integration
├── requirements.txt     # Dependencies
└── .env                 # Environment variables (optional)
```

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```
git clone https://github.com/your-username/rsj-app.git
cd rsj-app
```

---

### 2. Install Dependencies

```
pip install -r requirements.txt
```

---

### 3. Setup PostgreSQL

Create a database named:

```
rsj
```

Update credentials in `db.py`:

```python
host="localhost"
database="rsj"
user="postgres"
password="yourpassword"
```

---

### 4. Setup Razorpay

Create account at https://razorpay.com

Replace keys in `payment.py`:

```python
client = razorpay.Client(auth=("YOUR_KEY", "YOUR_SECRET"))
```

---

### 5. Run Application

```
streamlit run main.py
```

---

## 🌐 Deployment

### Streamlit Cloud

1. Push project to GitHub
2. Go to Streamlit Cloud
3. Deploy → Select repo → main.py

---

### Render (Alternative)

* Create Web Service
* Add PostgreSQL database
* Deploy backend

---

## 📸 Usage

### Admin

* Add food items
* Upload images
* Manage menu

### User

* View menu
* Add to cart
* Make payment

---

## ⚠️ Limitations

This is a **demo-level system**, not production-ready:

* No authentication system
* No payment verification (signature validation missing)
* No real-time delivery tracking
* No multi-user support

---

## 🔮 Future Enhancements

* 🔐 JWT Authentication
* 📍 Live order tracking (Google Maps API)
* 🔔 Real-time updates (WebSockets)
* 📱 Mobile responsive UI
* 🧠 AI-based food recommendation

---

## 📜 License

This project is for educational and demonstration purposes.
