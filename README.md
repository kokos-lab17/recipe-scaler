\# Recipe Scaler



A Flask-based web application that allows users to manage their personal recipe collections and automatically adjust ingredient quantities based on the desired number of servings.



\## Features



\- \*\*User Authentication:\*\* Register and log in using a username and password.

\- \*\*Password Security:\*\* Passwords are stored using password hashing.

\- \*\*Recipe Management:\*\* Add, view, and delete personal recipes.

\- \*\*Ingredient Scaling:\*\* Automatically adjusts ingredient quantities based on the desired serving size.

\- \*\*Fraction Support:\*\* Handles whole numbers, fractions, mixed fractions, and decimal quantities.

\- \*\*Personal Collections:\*\* Each user can access their own saved recipes.

\- \*\*Responsive Interface:\*\* Uses Bootstrap for a user-friendly interface.



\## Technologies Used



\- Python 3

\- Flask

\- SQLite

\- CS50 SQL Library

\- Flask-Session

\- HTML5

\- Bootstrap

\- Jinja2

\- Regular Expressions



\## Getting Started



\### 1. Clone the repository



```bash

git clone https://github.com/YOUR-USERNAME/recipe-scaler.git

cd recipe-scaler

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



Activate it on Windows:



```powershell

.venv\\Scripts\\Activate.ps1

```



On macOS/Linux:



```bash

source .venv/bin/activate

```



\### 3. Install dependencies



```bash

python -m pip install -r requirements.txt

```



\### 4. Initialize the database



```bash

python init\_db.py

```



This creates the SQLite database and initializes the required tables.



\### 5. Run the application



```bash

python -m flask --app app run

```



Open the local development address displayed in your terminal.



\## How It Works



1\. Register an account or log in.

2\. Add a recipe with its title, original serving count, and ingredients.

3\. Open a saved recipe.

4\. Enter the desired number of servings.

5\. The application calculates a scaling factor and adjusts ingredient quantities.

6\. View the updated ingredient list.



\## Database Structure



The application uses SQLite with two main tables:



\- \*\*users:\*\* Stores user IDs, usernames, and password hashes.

\- \*\*recipes:\*\* Stores recipe details, ingredients, serving sizes, and associated user IDs.



The database is generated locally using `schema.sql` and `init\_db.py`.



\## Project Structure



```text

recipe-scaler/

├── app.py

├── helpers.py

├── init\_db.py

├── schema.sql

├── requirements.txt

├── .gitignore

└── templates/

&#x20;   ├── add.html

&#x20;   ├── index.html

&#x20;   ├── layout.html

&#x20;   ├── login.html

&#x20;   ├── register.html

&#x20;   └── view.html

```



\## Purpose



This project was developed as part of Harvard University's CS50x Introduction to Computer Science.



It demonstrates Python programming, web application development, database operations, user authentication, server-side rendering, and input processing.



\---



\*\*Author:\*\* Khushi Kataria



\*\*Course:\*\* Harvard CS50x

