import csv
import mysql.connector

# conexão com banco
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="sail",
    password="password",
    database="laravel"
)

cursor = conn.cursor()

sql = """
INSERT INTO purchase_suppliers (name, document, email, active, created_at, updated_at)
VALUES (%s, %s, %s, %s, NOW(), NOW())
ON DUPLICATE KEY UPDATE name = VALUES(name)
"""

with open('suppliers.csv', encoding='utf-8') as file:
    reader = csv.DictReader(file, delimiter=',')
    
    count = 0

    print(reader.fieldnames)

    for row in reader:
        name = row['nome'].strip()
        document = row['document'].strip()
        email = row['email'].strip() if row['email'] else None

        cursor.execute(sql, (name, document, email, True))
        count += 1

conn.commit()

print(f"{count} fornecedores importados com sucesso!")

cursor.close()
conn.close()