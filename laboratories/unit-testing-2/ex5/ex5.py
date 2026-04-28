# TODO Creati un stub si o functie fake care sa simuleze 
# functionalitatea metodei get(cheie_unica) pe o baza de date. 
# Puteti sa folositi baza de date creata anterior. 

import random

class Person:
    def __init__(self, nume, varsta, email):
        self.nume = nume
        self.varsta = varsta
        self.email = email
    
    def __repr__(self):
        return f"Person(nume='{self.nume}', varsta={self.varsta}, email='{self.email}')"

fake_db = []

for i in range(1, 501):
    email = fake_gen.unique.email()
    fake_db[email] = Person(
        nume=fake_gen.name(),
        varsta=random.randint(18, 70),
        email=email
    )

print(f"Total intrări în baza de date: {len(fake_db)}")
print("Exemplu primele 3 intrări:")
for p in fake_db[:3]:
    print(p)