import random
import string

def genera_password_sicura(lunghezza):
    if lunghezza < 8:
        raise ValueError("La lunghezza della password deve essere di almeno 8 caratteri per garantire la sicurezza.")

    caratteri = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(caratteri) for i in range(lunghezza))
    return password

lunghezza_password = int(input("Inserisci la lunghezza desiderata per la password (almeno 8 caratteri): "))
try:
    password = genera_password_sicura(lunghezza_password)
    print("Password generata:", password)
except ValueError as e:
    print(e)
