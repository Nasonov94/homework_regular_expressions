from pprint import pprint
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)


for contact in contacts_list[1:]:
  name = " ".join(contact[:3]).split()
  for i in range(len(name)):
    contact[i] = name[i]


phone= re.compile(r"(\+7|8)\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(\s*\(?доб\.\s*(\d+)\)?)?")

def format_phone(match):
    base = f"+7({match.group(2)}){match.group(3)}-{match.group(4)}-{match.group(5)}"
    if match.group(7):
        return f"{base} доб.{match.group(7)}"
    return base

for contact in contacts_list[1:]:
    if contact[5]:
        contact[5] = phone.sub(format_phone, contact[5])

merged = {}
for contact in contacts_list[1:]:
    key = (contact[0], contact[1])
    if key not in merged:
        merged[key] = contact
    else:
        existing = merged[key]
        for i in range(len(contact)):
            if not existing[i] and contact[i]:
                existing[i] = contact[i]

result = [contacts_list[0]] + list(merged.values())


with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(result)