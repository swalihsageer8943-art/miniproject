import sqlite3

conn = sqlite3.connect("employee_management_system.db")
cursor = conn.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute('''
    CREATE TABLE IF NOT EXISTS user(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username VARCHAR(30) UNIQUE,
        password VARCHAR(30),
        role TEXT CHECK(role IN ('HR','ADMIN','EMPLOYEE'))
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS details_of_employee(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        emp_id INTEGER,
        name VARCHAR(30),
        age INTEGER,
        joining_year INTEGER,
        area VARCHAR(30),
        salary INTEGER,
        FOREIGN KEY(emp_id) REFERENCES user(id) ON DELETE CASCADE
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS project(
        pro_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        pro_name VARCHAR(30),
        FOREIGN KEY(user_id) REFERENCES user(id) ON DELETE CASCADE
    )
''')

def usermanual():
    username = input("Enter the username: ")
    password = input("Enter the password: ")
    role = input("Enter role (HR/ADMIN/EMPLOYEE): ").upper()
    try:
        cursor.execute('''
            INSERT INTO user (username,password,role) VALUES (?,?,?)
        ''', (username, password, role))
        conn.commit()
        print("Registration completed")
    except sqlite3.IntegrityError:
        print("Username already exists")

def add_employee_details(user_id, name, age, joining_year, area, salary):
    """Add details for an existing employee user"""
    cursor.execute('''
        INSERT INTO details_of_employee(emp_id,name,age,joining_year,area,salary)
        VALUES(?,?,?,?,?,?)
    ''', (user_id, name, age, joining_year, area, salary))
    conn.commit()
    print("\nEmployee details added successfully!\n")

def view_own_data(user_id, username):
    """View the logged-in employee’s data"""
    cursor.execute('''
        SELECT u.id, u.username, u.role, d.name, d.age, d.joining_year, d.area, d.salary, p.pro_name
        FROM user u
        LEFT JOIN details_of_employee d ON u.id = d.emp_id
        LEFT JOIN project p ON u.id = p.user_id
        WHERE u.id = ?
    ''', (user_id,))
    record = cursor.fetchone()

    print(f"\n------- PROFILE: {username} --------\n")
    if record:
        print(f"ID: {record[0]} | Username: {record[1]} | Role: {record[2]}")
        print(f"Name: {record[3]} | Age: {record[4]} | Year: {record[5]}")
        print(f"Area: {record[6]} | Salary: {record[7]} | Project: {record[8]}")
    else:
        print("No details found.")

def hr_list():
    cursor.execute('''
        SELECT u.id, u.username, u.role, d.name, d.age, d.joining_year, d.area, d.salary, p.pro_name
        FROM user u
        LEFT JOIN details_of_employee d ON u.id = d.emp_id
        LEFT JOIN project p ON u.id = p.user_id
        WHERE u.role = 'EMPLOYEE'
    ''')
    rows = cursor.fetchall()
    if rows:
        print("\n--- All Employees ---")
        for row in rows:
            print(row)
    else:
        print("No employee records found.")


def add_employee_project(user_id, pro_name):
    cursor.execute('''
        INSERT INTO project(user_id, pro_name) VALUES(?,?)
    ''', (user_id, pro_name))
    conn.commit()
    print("\nProject assigned successfully\n")

def update_employee_list_for_hr(employee_id, name, age, joining_year, area, salary):
    cursor.execute("SELECT emp_id FROM details_of_employee WHERE emp_id=?", (employee_id,))
    record = cursor.fetchone()
    
    if record:
        cursor.execute('''
            UPDATE details_of_employee 
            SET name=?, age=?, joining_year=?, area=?, salary=? 
            WHERE emp_id=?
        ''', (name, age, joining_year, area, salary, employee_id))
        print("Employee details updated successfully")
    else:
        cursor.execute('''
            INSERT INTO details_of_employee(emp_id, name, age, joining_year, area, salary)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (employee_id, name, age, joining_year, area, salary))
        print("Employee details added successfully")

    conn.commit()

def delete_employee_list(employee_id):
    cursor.execute('DELETE FROM user WHERE id=?', (employee_id,))
    conn.commit()
    print("Employee deleted successfully")

def update_employee_name(employee_id, name):
    cursor.execute('UPDATE details_of_employee SET name=? WHERE emp_id=?', (name, employee_id))
    conn.commit()
    print("Name updated successfully")

def update_employee_age(employee_id, age):
    cursor.execute('UPDATE details_of_employee SET age=? WHERE emp_id=?', (age, employee_id))
    conn.commit()
    print("Age updated successfully")

def update_employee_joining(employee_id, joining_year):
    cursor.execute('UPDATE details_of_employee SET joining_year=? WHERE emp_id=?', (joining_year, employee_id))
    conn.commit()
    print("Joining year updated successfully")

def update_employee_area(employee_id, area):    
    cursor.execute('UPDATE details_of_employee SET area=? WHERE emp_id=?', (area, employee_id))
    conn.commit()
    print("Area updated successfully")

def update_employee_salary(employee_id, salary):
    cursor.execute('UPDATE details_of_employee SET salary=? WHERE emp_id=?', (salary, employee_id))
    conn.commit()
    print("Salary updated successfully")

def HR():
    print("\n------- WELCOME HR / ADMIN -------\n")
    while True:
        print("\n------ Admin/HR Menu ------")
        print("1. Assign Project to Employee")
        print("2. View Employees")
        print("3. Update Employee Details")
        print("4. Delete Employee")
        print("5. Exit")
        ch = input("Enter Your Choice: ")

        if ch == '1':
            user_id = int(input("Enter employee id to assign project: "))
            pro_name = input("Enter project name: ")
            add_employee_project(user_id, pro_name)

        elif ch == '2':
            hr_list()

        elif ch == '3':
            employee_id = int(input("Enter employee id: "))
            name = input("Enter employee name: ")
            age = int(input("Enter employee age: "))
            joining_year = int(input("Enter employee joining year: "))
            area = input("Enter employee working area: ")
            salary = int(input("Enter employee salary: "))
            update_employee_list_for_hr(employee_id, name, age, joining_year, area, salary)

        elif ch == '4':
            employee_id = int(input("Enter employee id: "))
            delete_employee_list(employee_id)

        elif ch == '5':
            print("Exiting HR/Admin menu...")
            break
        else:
            print("Invalid Input")

def employee(username, user_id):
    print(f"\n------- Welcome to your profile {username} -------\n")
    while True:
        print("1. Add Profile Details")
        print("2. View Profile")
        print("3. Edit Profile")
        print("4. Logout")
        ch = input("Choose your choice: ")

        if ch == '1':
            name = input("Enter employee name: ")
            age = int(input("Enter employee age: "))
            joining_year = int(input("Enter employee joining year: "))
            area = input("Enter employee working area: ")
            salary = int(input("Enter employee salary: "))
            add_employee_details(user_id, name, age, joining_year, area, salary)

        elif ch == '2':
            view_own_data(user_id, username)

        elif ch == '3':
            while True:
                print("\n--- Edit Profile ---")
                print("1. Edit Name")
                print("2. Edit Age")
                print("3. Edit Joining Year")
                print("4. Edit Area")
                print("5. Edit Salary")
                print("6. Go Back")
                ch = input("Choose your edit option: ")

                if ch == '1':
                    name = input("Enter new name: ")
                    update_employee_name(user_id, name)
                elif ch == '2':
                    age = int(input("Enter new age: "))
                    update_employee_age(user_id, age)
                elif ch == '3':
                    joining_year = int(input("Enter new joining year: "))
                    update_employee_joining(user_id, joining_year)
                elif ch == '4':
                    area = input("Enter new working area: ")
                    update_employee_area(user_id, area)
                elif ch == '5':
                    salary = int(input("Enter new salary: "))
                    update_employee_salary(user_id, salary)
                elif ch == '6':
                    break
                else:
                    print("Invalid input")

        elif ch == '4':
            print("\n------- Logging out -------\n")
            break
        else:
            print("Invalid input")

def login():
    print("\n----- LOGIN -----\n")
    username = input("Enter username: ")
    password = input("Enter password: ")

    cursor.execute(
        "SELECT id, role FROM user WHERE username = ? AND password = ?",
        (username, password)
    )
    user = cursor.fetchone()

    if not user:
        print(" Invalid username or password.")
        return

    user_id, role = user

    if role in ('HR', 'ADMIN'):
        print(f"\n---Login successful! Welcome {username} ({role})---\n")
        HR()  
    elif role == 'EMPLOYEE':
        print(f"\n---Login successful! Welcome {username} ({role})---\n")
        employee(username, user_id)

def choosing():
    while True:
        print("\n----------")
        print("Welcome Employee Management System")
        print("----------")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        ch = input("Enter your choice: ")

        if ch == '1':
            usermanual()
        elif ch == '2':
            login()
        elif ch == '3':
            print("Exiting program...")
            break
        else:
            print("Invalid input")

    conn.close()
choosing()
