import pandas as pd
import mysql.connector

# Connect to database
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySQL",
    database="chinook"
)

# SQL Query
query = """
SELECT 
    c.LastName,
    c.FirstName,
    t.Name,
    a.Title
FROM chinook.Customer c
INNER JOIN chinook.Invoice i ON c.CustomerId = i.CustomerId
INNER JOIN chinook.InvoiceLine il ON i.InvoiceId = il.InvoiceId
INNER JOIN chinook.Track t ON il.TrackId = t.TrackId
INNER JOIN chinook.Album a ON t.AlbumId = a.AlbumId
ORDER BY c.LastName, c.FirstName;
"""

# Read query into DataFrame
df = pd.read_sql(query, connection)

# Display results
print(df.head())

# Close connection
connection.close()