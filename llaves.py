import rsa

public_key, private_key = rsa.newkeys(1024)

with open("public.pem", "wb") as file:
    file.write(public_key.save_pkcs1("PEM"))

with open("private.pem", "wb") as file:
    file.write(private_key.save_pkcs1("PEM"))