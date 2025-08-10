#connect to sqlite3
import sqlite3
conn=sqlite3.connect("School.db")
cursor=conn.cursor()
cursor.execute(''' 
              CREATE TABLE IF NOT EXISTS Students1( 
              ID INTEGER PRIMARY KEY AUTOINCREMENT,
              Name TEXT NOT NULL,
              Age INTEGER,
              Grade TEXT) ''')
conn.commit()
# insert the data inside of table
# multiple data
# Students1=[
#          ("Prince",19,"A"),
#          ("Rudra",20,"B"),
#          ("Manan",18,"C")
#          ]
# cursor.executemany('''
#                    INSERT INTO Students1(Name,Age,Grade)
#                    VALUES(?,?,?)''',
#                    Students1)
# conn.commit()
#UPDATE 
cursor.execute('''
               UPDATE Students1
               SET grade=?
               WHERE name=?''',
               ("A","Manan"))
conn.commit()
#delete
cursor.execute(''' 
               DELETE FROM Students1
               WHERE name=?''',
               ("Manan",))
conn.commit()
#fetch data
cursor.execute("SELECT *FROM Students1")
rows=cursor.fetchall()
for row in rows:
      print(row)
conn.close()