## Features

- User authentication and role-based access
- Product and inventory management
- Sale and purchase tracking
- Bill and invoice generation
- Dockerized for easy setup and deployment

---

## Tech Stack

- **Backend:** Django 6.0.3  
- **Database:** SQLite (can be replaced with MySQL/PostgreSQL)  
- **Frontend:** Django Templates, Bootstrap (or Tailwind if used)  
- **Containerization:** Docker, Docker Compose  
- **Version Control:** Git & GitHub
- **Redis Caching also enabled

---

## Project Structure


Inventory-Management-System/
│
├── InventoryMS/ # Django project settings
├── accounts/ # User authentication and profiles
├── store/ # Inventory and product modules
├── transactions/ # Sales and purchase tracking
├── bills/ # Billing and invoices
├── static/ # Static files (CSS, JS, images)
├── media/ # Uploaded files
├── venv/ # Python virtual environment
├── Dockerfile # Docker setup
├── docker-compose.yml # Docker Compose setup
└── requirements.txt # Python dependencies


---

## Installation

### Using Docker (Recommended)

1. Clone the repository:

```bash
git clone https://github.com/<USERNAME>/Inventory-Management-System.git
cd Inventory-Management-System
Build and run Docker containers:
docker compose up --build
Access the app at http://localhost:8001
Without Docker
Create a virtual environment and activate it:
python3 -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
Install dependencies:
pip install -r requirements.txt
Apply migrations:
python manage.py migrate
Run the development server:
python manage.py runserver

Access the app at http://localhost:8000

Usage
Register as a user or log in with existing credentials
Add, edit, or delete products
Track sales, purchases, and generate invoices
Contributing
Fork the repository
Create a new branch: git checkout -b feature-name
Make changes and commit: git commit -m "Description"
Push to branch: git push origin feature-name
Create a Pull Request
