
📌 Flask Blog API with Comments
A RESTful API built with Flask that supports:
✅ User registration and login (JWT-based authentication)
✅ Creating and managing blog posts (title, content, tags)
✅ Commenting on posts
✅ Admin role (delete any post or comment)
✅ Database migrations with Flask-Migrate

🚀 Features
User Authentication (Register & Login)

Create, Read, Update, Delete (CRUD) for blog posts

Comment System for posts

Admin Role for managing all posts & comments

JWT Token Authentication

Flask-Migrate for database migrations

Modular structure using Flask Blueprints

🛠 Tech Stack
Flask (API framework)

Flask-SQLAlchemy (ORM)

Flask-Migrate (DB migrations)

Flask-JWT-Extended (Authentication)

SQLite/MySQL/PostgreSQL (Database)

Python 3.12+

📂 Project Structure
flask_blog/
│
├── app/
│   ├── __init__.py         # App factory
│   ├── models.py           # Database models
│   ├── extensions.py       # DB, Migrate, JWT setup
│   ├── auth/               # Authentication blueprint
│   │   ├── routes.py
│   │   ├── __init__.py
│   ├── posts/              # Posts blueprint
│   │   ├── routes.py
│   │   ├── __init__.py
│   ├── comments/           # Comments blueprint
│   │   ├── routes.py
│   │   ├── __init__.py
│   ├── admin/              # Admin blueprint
│       ├── routes.py
│       ├── __init__.py
│
├── migrations/             # Flask-Migrate files
├── run.py                  # Entry point
├── config.py               # App configurations
├── requirements.txt        # Dependencies
└── README.md
⚙️ Installation & Setup
1️⃣ Clone the repository

git clone https://github.com/your-username/flask_blog.git
cd flask_blog
2️⃣ Create a virtual environment

python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
3️⃣ Install dependencies

pip install -r requirements.txt
4️⃣ Set up environment variables
Create a .env file:

env

FLASK_APP=run.py
FLASK_ENV=development
SECRET_KEY=your_secret_key
DATABASE_URL=sqlite:///blog.db
JWT_SECRET_KEY=your_jwt_secret
5️⃣ Initialize the database

flask db init      # Only first time
flask db migrate -m "Initial migration"
flask db upgrade
6️⃣   Run the app

python3 run.py
Server will run at:
👉 http://127.0.0.1:5000

📌 API Endpoints
🔐 Authentication
Method	Endpoint	Description
POST	/auth/register	Register a new user
POST	/auth/login	Login and get JWT

📝 Posts
Method	Endpoint	Description
GET	/posts/	Get all posts
POST	/posts/	Create a new post
GET	/posts/<id>	Get a single post
PUT	/posts/<id>	Update a post
DELETE	/posts/<id>	Delete a post (owner/admin)

💬 Comments
Method	Endpoint	Description
GET	/posts/<id>/comments	Get comments for a post
POST	/posts/<id>/comments	Add a comment to a post
DELETE	/comments/<comment_id>	Delete a comment (owner/admin)

🛠 Admin
Method	Endpoint	Description
DELETE	/admin/posts/<id>	Delete any post
DELETE	/admin/comments/<id>	Delete any comment

🔑 Authentication
After login, you'll receive a JWT token.

Pass the token in the Authorization header:

http

Authorization: Bearer <your_token>
✅ Example Requests
Register
bash
Copy
Edit
curl -X POST http://127.0.0.1:5000/auth/register \
-H "Content-Type: application/json" \
-d '{"username":"john","email":"john@example.com","password":"123456"}'
Login

curl -X POST http://127.0.0.1:5000/auth/login \
-H "Content-Type: application/json" \
-d '{"username":"john","password":"123456"}'
Create Post

curl -X POST http://127.0.0.1:5000/posts/ \
-H "Authorization: Bearer <token>" \
-H "Content-Type: application/json" \
-d '{"title":"First Post","content":"Hello World","tags":"intro"}'
🏗 Future Improvements
Pagination for posts and comments

Like/Dislike system

Image upload for posts

![img_2.png](img_2.png)
![img_1.png](img_1.png)
![img.png](img.png)

Role-based access control

