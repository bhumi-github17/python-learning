import sqlite3 as sql

#connect db
connection= sql.connect('example.db')
print(connection)

cursor = connection.cursor()

# create table
cursor.execute('''
Create Table If Not Exists employee(
    id Integer Primary Key,
    name Text Not Null,
    age Integer,
    department Text
    )
''')

#commit the changes
connection.commit()

#fetch data
cursor.execute('''
Select * from employee
''')

#insert the  data
cursor.execute('''
Insert into employee(name, age, department) 
values('Bhumi','27','SE')
''')
cursor.execute('''
Insert into employee(name, age, department) 
values('Parthav','29','SE-II')
''')

connection.commit()

#query data from table
cursor.execute('''
Select * from employee
''')
rows = cursor.fetchall()

for row in rows:
    print(row)

#update data
cursor.execute('''
Update employee set age =27 where name="Parthav"
''')
connection.commit()
cursor.execute('''
Select * from employee
''')
rows = cursor.fetchall()

for row in rows:
    print(row)
    
#delete data
cursor.execute('''
Delete from employee where name='Parthav'
''')
connection.commit()
cursor.execute('''
Select * from employee
''')
rows = cursor.fetchall()

for row in rows:
    print(row)