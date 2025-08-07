import json
class DeleteContacts:
    import json
    @staticmethod
    def delete_contacts(identifier):
        try:
            with open('contacts.json', 'r') as f:
                contact = json.load(f)
                print(f"Phone Log:\n {contact}")
        except (FileNotFoundError,json.JSONDecoderError):
            print("File is Empty!")
            return
        new_contacts = []
        for contact in contact:
            if contact["Phone Number"] != identifier and contact["Name"] != identifier.lower():
                new_contacts.append(contact)
            contact =  new_contacts
        with open('contacts.json', 'w') as f:
            json.dump(contact,f, indent=4)
            print(f"Contact with identifier '{identifier}' has been deleted.")