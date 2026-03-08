import hashlib

text = input("Enter text to hash: ")

md5_hash = hashlib.md5(text.encode()).hexdigest()
sha256_hash = hashlib.sha256(text.encode()).hexdigest()

print("\nMD5:", md5_hash)
print("SHA256:", sha256_hash)