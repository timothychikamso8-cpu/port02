import sqlite3

db = sqlite3.connect("my_data.db")

db.execute("CREATE TABLE IF NOT EXISTS friends(name TEXT ,age INTEGER ,id INTEGER PRIMARY KEY)")

def add_friend():
        print("adding..")
        name = input("type in name here: ")
        age = int(input("type in your age"))

        db.execute("INSERT INTO friends(name,age) VALUES(?,?)",(name,age))
        db.commit()
        print(f"{name} added")
    

def find_friend():
    try:
        print("searching")
        friend_id = input("type in the id here: ")
        rows = (db.execute("SELECT * FROM friends WHERE id = ?", (friend_id,)).fetchall())

        if rows:
              for row in rows:
                    print(row)
                    break
                
        else:
            print("no such friend")
    except ValueError as e:
         print(e,"pls input a number")             

def delete():
    try:
        friend_id = int(input("input id here: "))
        result = (db.execute("DELETE FROM friends WHERE id = ?",(friend_id,)))
        db.commit()
        if result.rowcount == 0:
              print("none deleted")
        else:
              print("deleted")
    except ValueError as e:
         print(e,"pls input a number")

def list_friends():
    rows = (db.execute("SELECT * FROM  friends").fetchall()) 

        
    if rows:
        for row in rows:
            print(row)         
    else:
        print("you have no friends")        


while True:
    choice = input("make a choice:  ")
      
    if choice == "1":
        add_friend()

    elif choice == "2":
        find_friend()

    elif choice == "3":
        delete()

    elif choice == "4":
         list_friends()

    elif choice == "q":
        break

    else:
          print("wrong choice")

      
db.close()