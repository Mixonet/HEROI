import json

with open('SuperHero.json', 'r', encoding='utf-8') as f:
    data = json.load(f)


data['members'].append({"name": "Flash", "age": 25, "secretIdentity": "Barry", "powers": ["Speed"]})
data['members'].append({"name": "Batman", "age": 40, "secretIdentity": "Bruce", "powers": ["Money"]})


data['members'].sort(key=lambda x: x['age'])

with open('superhero_new.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2)

print("Файл superhero_new.json создан!")
