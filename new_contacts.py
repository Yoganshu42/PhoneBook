class NewContacts:
    def __init__(self):
        self.contacts = []
        self.record = {}


    def get_valid_number(self):
        while True:
            try:
                phone = input("Enter the contact number: ")
                if len(phone) == 10:
                    return phone
                else: print("Enter a Valid contact number of 10 digits.") 
            except Exception as ValueError:
                print(f"Erro: {ValueError}")
            except Exception as e:
                print(f"Error: {e}")
            

    def get_valid_name(self):
         while True:
            name = input("Enter the full name of the contact: ")

            if name.replace(" ","").isalpha():
                return name
            else:  print("Error: Name should only contain alphabetical characters and spaces.")


            
    def info(self):
        while True:
            try:
                opt = input("Enter '1' to continue or '0' to exit operation: ").strip()
            except Exception as ValueError:
                print(f"Error: {ValueError}")
            if opt == '1':    
                n = NewContacts()
                phone = n.get_valid_number()
                name = n.get_valid_name()

                self.phone = phone
                self.name = name

                self.record = {'Phone Number': self.phone,
                'Name': self.name}
                
                self.contacts.append(self.record)
                print(f"All Contacts{self.contacts}\n")     
                import json
                with open('contacts.json', 'w') as f:
                    json.dump(self.contacts, f, indent = 4)
                    f.write("\n")

            if opt == '0':
                break 
            else:
                print("Enter a valid option '1' or '0'.")


# n = NewContacts()
# n.info()