#TODO Creati o baza de date fake ce contine minim 500 de intrari. 
# O intrare este reprezentata de o instanta a clasei Person (pe care trebuie sa o creati) 
# care are minim 3 atribute (nume, varsta, email). Cheia unica este representata de adresa de mail. 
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
    nume = f"Utilizator{i}"
    varsta = random.randint(18, 65)
    email = f"user{i}@exemplu.ro"
    persoana_noua = Person(nume, varsta, email)
    fake_db.append(persoana_noua)

print(f"Total intrări în baza de date: {len(fake_db)}")
print("Exemplu primele 3 intrări:")
for p in fake_db[:3]:
    print(p)