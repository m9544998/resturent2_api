# resturent2_api
# Restaurant REST API

## Project Description

Restaurant REST API is a simple backend project developed using Python Flask and SQLite database.

This project allows users to:

* Add menu items
* View menu items
* Store restaurant data in SQLite database

## Technologies Used

* Python
* Flask
* SQLite
* Thunder Client

## Project Structure

restaurant-api/

* app.py
* restaurant.db
* README.md

## How To Run This Project

### Step 1

Install Flask

pip install flask

### Step 2

Run the project

python app.py

### Step 3

Open Thunder Client

Base URL:

http://127.0.0.1:5000

## API Endpoints

### Add Menu Item

POST /menu
POST

http://127.0.0.1:5000/menu
Sample JSON

{
"item": "Pizza",
"price": 1200
}

### Get Menu

GET /menu

## Database

SQLite database is used to store menu items.

Database file:

restaurant.db

## Architecture

Thunder Client
↓
Flask REST API
↓
SQLite Database

## Author

Maheen Asad

    
