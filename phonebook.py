import csv
import re
from pprint import pprint

def process_contacts():
    with open("phonebook_raw.csv", encoding="utf-8") as f:
        rows = csv.reader(f, delimiter=",")
        contacts_list = list(rows)
    
    processed_contacts = {}
    
    phone_pattern = re.compile(
        r'(\+7|8)\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(\s*)\(?(доб\.?)?\s*(\d*)\)?'
    )
    
    for contact in contacts_list[1:]:  
        lastname, firstname, surname = contact[:3]
        parts = " ".join([lastname, firstname, surname]).split()
        lastname = parts[0]
        firstname = parts[1] if len(parts) > 1 else ""
        surname = parts[2] if len(parts) > 2 else ""
        
        phone = contact[5]
        if phone:
            phone = phone_pattern.sub(
                lambda m: f"+7({m.group(2)}){m.group(3)}-{m.group(4)}-{m.group(5)}"
                f"{' доб.' + m.group(8) if m.group(7) else ''}", 
                phone
            )
        
        key = (lastname.lower(), firstname.lower())
        
        if key in processed_contacts:
            existing_contact = processed_contacts[key]
            for i in range(len(existing_contact)):
                if not existing_contact[i] and i < len(contact):
                    existing_contact[i] = contact[i]
        else:
            new_contact = [
                lastname,
                firstname,
                surname,
                *contact[3:5],
                phone,
                contact[6]
            ]
            processed_contacts[key] = new_contact
    
    result = [contacts_list[0]] + list(processed_contacts.values())
    
    with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
        writer = csv.writer(f)
        writer.writerows(result)
    
    return result

if __name__ == "__main__":
    cleaned_contacts = process_contacts()
    print("Обработка завершена. Результат:")
    pprint(cleaned_contacts)