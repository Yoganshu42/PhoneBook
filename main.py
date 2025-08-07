from new_contacts import NewContacts
from saved_info import all_contacts
from delete_contacts import DeleteContacts

def main():
    print("----Welcome to the PhoneBook----")

    while True:
        print("Operations:\n1. New Contacts\n2. View Contacts\n3. Delete Contacts\n4. Exit Program")
        
        operation = input("Enter the operation you want to perform: ").lower().strip()

        if operation in ['1', 'new']:
            n = NewContacts()
            n.info()
        if operation in ['2','view']:
            s = all_contacts()
            print(f"All Contacts:\n {s}")
        if operation in ['3','delete']:
            d = DeleteContacts()
            d.delete_contacts(identifier = input("Enter the contact number or name to delete: ").strip())
        if operation in ['4', 'exit']:
            print("Exiting PhoneBook....")
            exit()
        else:
            print("Invalid operation. Please try again.")
            
if __name__ == "__main__":
    main()