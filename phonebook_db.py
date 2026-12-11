#Program #3: Phonebook_Db
#Authored by: White, Luke
#Date: 12/4/2026
import sqlite3 #Import sql lite

def main():
    conn = sqlite3.connect('phonebook.db') #Connect/Create database
    cur = conn.cursor() #Create cursor object
    cur.execute(''' 
    CREATE TABLE IF NOT EXISTS Entries
    (
        Name TEXT,
        Phone TEXT
    )
    ''') #Create Entries table
    menu(cur, conn) #Execute menu function
    conn.commit() #Save changes
    conn.close() #Close connection


def menu(cur, conn): #Allow user to pick and choose options for database
    choice = 0 #Set initial choice value to neutral number
    while choice != 5: #Display menu choices and iterates for as long as the user wants
        print('\nPhone Book')
        print('1. Add Entry')
        print('2. Look Up Entry')
        print('3. Update Entry')
        print('4. Delete Entry')
        print('5. Exit')

        choice = int(input('Enter choice: ')) #Allows user to select options
        print('-' * 30) #Prints a nice dividing display line

        # Calls the proper function based off of the user's menu choice in variable 'choice'
        if choice == 1: #Allows user to add a new entry to the phonebook
            add_entry(cur, conn)
        elif choice == 2: #Allows user to look up a previously entered entry
            lookup_entry(cur)
        elif choice == 3: #Allows user to update a previously entered entry
            update_entry(cur, conn)
        elif choice == 4: #Allows
            delete_entry(cur, conn)
        elif choice == 5:
            print('Thank you for using the program!') #Display a nice goodbye message!

    conn.commit() #Save changes to database

def add_entry(cur, conn): #Allows user to add a new entry
    name = input('Enter name: ') #Take user input for name
    phone = input('Enter phone number: ') #Take user input for name

    cur.execute(
        'INSERT INTO Entries (Name, Phone) VALUES (?, ?)',
        (name, phone)
    ) #Insert values
    conn.commit() #Save changes
    print('Entry added.') #Display success message

def lookup_entry(cur):
    name = input('Enter name: ') #Allows user to enter the name they are searching for

    cur.execute(
        'SELECT * FROM Entries WHERE Name = ?',
        (name,)
    ) #Look up inputted user value in database

    result = cur.fetchone() #Create result variable and store cursor

    if result:
        print(f'Name: {result[0]}') #Display name
        print(f'Phone: {result[1]}') #Display number
    else:
        print('Name not found.') #Display not found message

def update_entry(cur, conn): #Allows user to update a previously input tuple of values
    name = input('Enter name to update: ') #Ask what name the user wants to update
    new_phone = input('Enter new phone number: ') #Allows user to update to a new phone number

    cur.execute(
        'UPDATE Entries SET Phone = ? WHERE Name = ?',
        (new_phone, name)
    ) #Update entry
    conn.commit() #Save changes
    print('Entry updated.') #Display success message

def delete_entry(cur, conn): #Allows user to select a set of data to delete
    name = input('Enter name to delete: ') #Allows user to select which data they want to delete

    cur.execute( #Deletes data
        'DELETE FROM Entries WHERE Name = ?',
        (name,)
    )

    conn.commit() #Save changes
    print('Entry deleted.') #Display success message

if __name__ == '__main__': #Execute main function
    main()