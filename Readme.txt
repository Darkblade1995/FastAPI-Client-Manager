FastAPI Client Manager

Description

FastAPI Client Manager is a simple web application to manage clients. It allows you to add and delete clients through an interactive web form. This project combines FastAPI, Jinja2 Templates, and modern CSS to provide a clean and responsive user interface.

This project is perfect for learning FastAPI, handling web forms, redirections, and basic CRUD operations in web applications.

Features

Add clients through a web form.

Display a list of clients in visually appealing cards.

Delete clients individually.

Responsive and modern interface with CSS.

Unique client identification using UUID.

Technologies

Python 3.11

FastAPI

Jinja2 Templates

HTML / CSS / JavaScript

UUID for unique client IDs

Installation

Clone the repository:

git clone https://github.com/darkblade1995/fastapi-client-manager.git
cd fastapi-client-manager

Create a virtual environment:

python -m venv venv

Activate the virtual environment:

Windows:

venv\Scripts\activate

macOS/Linux:

source venv/bin/activate

Install dependencies:

pip install fastapi uvicorn jinja2

Run the application:

uvicorn main:app --reload

Open your browser at: http://127.0.0.1:8000

Usage

Enter the client name in the form and press Send to add a client.

Each client will appear in a card with a Delete button to remove it.

The app updates the list dynamically and maintains a clean, responsive interface.



Author

Luis Fernando Agamez Atehortua

📧 LinkedIn: https://www.linkedin.com/in/luis-fernando-agamez-44383b267/

🌐 Portfolio: https://darkblade1995.github.io/mi-portafolio/

📺 YouTube: https://www.youtube.com/@ProgramandoconLucho

License

This project is licensed under the MIT License.