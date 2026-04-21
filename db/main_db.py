import sqlite3
from db import queries
from config import path_db


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.create_products)
    conn.commit()
    conn.close()

def add_product(product):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.insert_product, (product,))
    conn.commit()
    product_id = cursor.lastrowid
    conn.close()
    return product_id

def get_products(filter_type):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == "all":
        cursor.execute(queries.select_all)
    elif filter_type == "bought":
        cursor.execute(queries.select_bought)
    else:
        cursor.execute(queries.select_unbought)

    data = cursor.fetchall()
    conn.close()
    return data

def update_product(product_id, new_text=None, bought=None):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if new_text is not None:
        cursor.execute(queries.update_product, (new_text, product_id))
    elif bought is not None:
        cursor.execute(queries.update_bought, (bought, product_id))

    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.delete_product, (product_id,))
    conn.commit()
    conn.close()
    