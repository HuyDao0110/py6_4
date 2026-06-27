import sqlite3

def get_expensive_products(db_path):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    query = "SELECT * FROM Products WHERE price > 1000000"
    
    c.execute(query)
    data = c.fetchall()
    
    conn.close()
    return data

db_file = 'ten_file_ban_download.db' 
products = get_expensive_products(db_file)

print("Danh sách sản phẩm có giá trên 1.000.000:")
for p in products:
    print(p)