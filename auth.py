import hashlib

#funcao para passar o hash na senha
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
#haslib puxa o sha256, password.encode converte pra bytes, sem converter a string não funciona, hexdigest converte em texto

#funcao pra verificar login
def verify_password(password, password_hash):
    return hash_password(password) == password_hash
