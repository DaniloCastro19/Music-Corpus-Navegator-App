# Data Science and Machine Learning Vault



Imagine a open Music library supported by a model that helps you to navigate among this huge amount of decades of Music knowledge.

This model helps you out by searching coincidences on the documents, gives you the exact documents that contains the musical kowledge you want to learn. Do you want to learn about music History? Music Theory? Solfeggio? Guitar or piano technique ? Jazz Trumpet ? Just think about it! This model will help you giving you the exact knowledge you want to master.

## Setup environment

The required *Python* version: *3.12.x.*

* Setup your virtual environment:

```
python -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools
pip install -r requirements-dev.txt
pip install -e .
pip install -e .[ui]
```
Copy and paste the .env.example template on your own new .env file.

For a clean start your **DB_HOST** variable must be look like this in your .env file:
```
DB_HOST=localhost
```

* Setup Development Services

```
docker-compose -f docker-compose.dev.yml up -d
```

# Run the app

## Running API

```
py src/main.py
```

## Running UI

```
streamlit run streamlit_ui_app/app.py
```
