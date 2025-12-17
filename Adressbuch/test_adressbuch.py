import pytest
from faker import Faker

from adressbuch import Adressbuch

@pytest.fixture
def fake():
    return Faker("de_DE")

@pytest.fixture
def book():
    return Adressbuch()

def test_add_contact(book, fake):
    name = fake.name()
    c_id = book.add_contact(name, fake.address(), fake.phone_number())
    
    contact = book.get_contact(c_id)
    assert contact is not None
    assert contact.name == name

def test_delete_contact(book, fake):
    c_id = book.add_contact(fake.name(), fake.address(), fake.phone_number())
    assert book.delete_contact(c_id) is True
    assert book.get_contact(c_id) is None

def test_edit_contact(book, fake):
    c_id = book.add_contact("Alt", "Weg 1", "123")
    book.edit_contact(c_id, name="Neu")
    
    contact = book.get_contact(c_id)
    assert contact.name == "Neu"
    assert contact.adresse == "Weg 1" # Sollte gleich geblieben sein

def test_id_increment_behavior(book):
    """
    Dieser Test prüft explizit, dass IDs NICHT recycelt werden.
    Das ist das Verhalten, das wir jetzt wieder haben wollen.
    """
    id1 = book.add_contact("A", "A", "1") # ID 1
    id2 = book.add_contact("B", "B", "2") # ID 2
    
    book.delete_contact(id1) # ID 1 wird gelöscht
    
    id3 = book.add_contact("C", "C", "3") # Neuer Kontakt
    
    # Bei Standard-Verhalten erwarten wir ID 3, NICHT ID 1
    assert id3 == 3 
    assert book.get_contact(1) is None