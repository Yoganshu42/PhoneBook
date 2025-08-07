import json
@staticmethod
def all_contacts():
    with open('contacts.json', 'r') as f:
        content = json.load(f)
        print(f"Phone Log:\n {content}")