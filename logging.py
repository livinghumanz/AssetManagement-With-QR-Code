import psycopg2
conn = psycopg2.connect(
    host="assetmgmt.postgres.database.azure.com",
    database="hetal_db",
    user="asset_user",
    password="coldfeet1!")

print(conn)