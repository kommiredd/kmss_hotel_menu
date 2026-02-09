from database import menu_collection

menu_collection.delete_many({})

menu_collection.insert_many([
    {"name": "Idly", "price": 40, "image": "images/idly.jpg"},
    {"name": "Bonda", "price": 50, "image": "images/bonda.jpg"},
    {"name": "Plain Dosa", "price": 60, "image": "images/plain_dosa.jpg"},
    {"name": "Onion Dosa", "price": 70, "image": "images/onion_dosa.jpg"},
    {"name": "Puri", "price": 60, "image": "images/puri.jpg"}
])

print("Menu inserted successfully")
