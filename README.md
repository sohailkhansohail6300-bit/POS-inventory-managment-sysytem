

# POS Inventory Management System

A **simple Django-based POS and Inventory Management System** for small businesses to manage products, sales, and stock easily.

---

## Features

* **Owner and Cashier login** with validation
* **Product Management:** Add, update, delete products, upload images, and get low-stock alerts
* **Sales / POS:** Add to cart, increase/decrease quantity, complete sales, automatic stock updates
* **Owner Dashboard:** See total sales, low-stock products, and simple sales prediction with charts

---

## Tech Stack

* Python & Django
* SQLite
* HTML & CSS (templates)
* Matplotlib, NumPy, scikit-learn (for sales prediction)


### Prerequisites

* Python 3.8+
* pip
* Git

### Installation

```bash
# Clone repository
git clone https://github.com/sohailkhansohail6300-bit/POS-inventory-managment-sysytem.git
cd POS-inventory-managment-sysytem

# Create virtual environment
python -m venv venv
# Activate (Windows)
venv\Scripts\activate
# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Run server
python manage.py runserver
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

---

### Default Users (for testing)

* **Owner:** username: `admin`, password: `admin123`
* **Cashier:** username: `cashier`, password: `cashier123`

---

## 📁 Project Structure

```
pos_inventory/
├── inventory/          # Main app
│   ├── templates/      # HTML templates
│   ├── static/         # CSS, JS, images
│   ├── models.py       # Database models
│   ├── views.py        # Business logic
│   └── urls.py         # URL routing
├── db.sqlite3          # SQLite database
├── manage.py           # Django management script
└── requirements.txt    # Dependencies
```

---

## Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/YourFeature`)
3. Commit your changes (`git commit -m 'Add feature'`)
4. Push branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

---

## License

MIT License – see the [LICENSE](LICENSE) file for details.

---

## Contact

**Muhammad Sohail**
GitHub: [@sohailkhansohail6300-bit](https://github.com/sohailkhansohail6300-bit)
Project: [POS Inventory Management System](https://github.com/sohailkhansohail6300-bit/POS-inventory-managment-sysytem)
