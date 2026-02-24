# has library implements a common interface to many different secure hash and message digest algorithms
# and message digest algorithms (secure hash and message digest) are interchangeable
# older algorithms were called message digests
import hashlib, re
for i in dir(hashlib):
    print(i)
print()
print("Algorithms Available")
for i in hashlib.algorithms_available:
    print(i)

# create a password
pw = "abc123"
# encode the password using md5 ( message digest 5 ) secure hash algorithm
# return 128 bit hash value (32 characters represent a hexadecimal)
# 64 bit hash which has 16 characters
# encode() converts the string into bytes to be accepted by hash function
# digest() returns the encoded data in byte format
# hexdigest() returns the encoded data in hex format
pwE = hashlib.md5(pw.encode())
print(f"password: {pw}")
print(f"md5 hash pw: {pwE.hexdigest()}")
print()

# sha256 (secure hash algorithm)
# returns 256 bit hash value ( 64 characters )
code = "012345"
shacode = hashlib.sha256(code.encode())
print(shacode.hexdigest())

# common password requirements
print("1. password must start with one of the following special characters !@#$%^&*")
print("2. password must contain at least one digit, one lowercase letter, and one uppercase letter")
print("3. password is between 6 and 12 letters long")

# password pattern
regex = r"^[!@#$%^&].*(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{6,12}$"
password = "@abcCaghy6"
match = re.match(regex, password)
if match is not None:
    print("password is valid")
else:
    print("Password is invalid")

