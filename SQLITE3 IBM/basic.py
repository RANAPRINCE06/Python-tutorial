#connect to sqlite3
import sqlite3
conn=sqlite3.connect("School.db")
cursor=conn.cursor()
cursor.execute(''' 
              CREATE TABLE IF NOT EXISTS Students( 
              ID INTEGER PRIMARY KEY AUTOINCREMENT,
              Name TEXT NOT NULL,
              Age INTeger,
              Grade TEXT) ''')
conn.commit()
#insert the data inside of table
#single data
cursor.execute(''' 
               INSERT INTO Students(Name,Age,Grade)
             VALUES("Mahim",18,"B")''')
conn.commit()
#fetch the data
cursor.execute("SELECT* FROM Students")
rows=cursor.fetchall()
for row in rows:
      print(rows)

# student=[
#          ("Prince",19,"A"),
#          ("Rudra",20,"B"),
#          ("Manan",18,"C")
#          ]
conn.close()
