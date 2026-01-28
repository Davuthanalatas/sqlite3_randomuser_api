
import pandas as pd
import numpy as np
import requests
import sqlite3
import os

if os.path.exists('users.db'):
    os.remove('users.db')

connection = sqlite3.connect('users.db')
cursor = connection.cursor()


cursor.execute('''
CREATE TABLE Users (
    userId INTEGER PRIMARY KEY AUTOINCREMENT,
    firstname TEXT NOT NULL,
    lastname TEXT NOT NULL,
    email TEXT NOT NULL
)
''')

cursor.execute('''
CREATE TABLE UserAddresses (
    userAddressId INTEGER PRIMARY KEY AUTOINCREMENT,
    userId INTEGER NOT NULL,
    street TEXT,
    city TEXT,
    country TEXT,
    postcode TEXT,
    FOREIGN KEY (userId) REFERENCES Users(userId)
)
''')

cursor.execute('''
CREATE TABLE UserPictures (
    userPictureId INTEGER PRIMARY KEY AUTOINCREMENT,
    userId INTEGER NOT NULL,
    largeImg TEXT,
    mediumImg TEXT,
    thumbnailImg TEXT,
    FOREIGN KEY (userId) REFERENCES Users(userId)
)
''')


responce = requests.get('https://randomuser.me/api/?results=20')

data = responce.json()
for user in data['results']:
     cursor.execute('''
     INSERT INTO Users (firstname, lastname, email )  VALUES (?, ?, ?)
     ''', (user['name']['first'],
           user['name']['last'],
           user['email']))
     user_id = cursor.lastrowid

     street = f"{user['location']['street']['number']} {user['location']['street']['name']}"

     cursor.execute('''
     INSERT INTO UserAddresses (userId, street, city, country, postcode)
     VALUES (?, ?, ?, ?, ?)''',  (
        user_id,
        street,
        user['location']['city'],
        user['location']['country'],
        str(user['location']['postcode'])
    ))

     cursor.execute('''
     INSERT INTO UserPictures (userId, largeImg, mediumImg, thumbnailImg)
     VALUES (?, ?, ?, ?)
     ''', (
         user_id,
         user['picture']['large'],
         user['picture']['medium'],
         user['picture']['thumbnail']
     ))

connection.commit()


connection.close()
print("\nDatabase created successfully!")
print(f"Total users: {cursor.execute('SELECT COUNT(*) FROM Users').fetchone()[0]}")
print(f"Total addresses: {cursor.execute('SELECT COUNT(*) FROM UserAddresses').fetchone()[0]}")
print(f"Total pictures: {cursor.execute('SELECT COUNT(*) FROM UserPictures').fetchone()[0]}")
