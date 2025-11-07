# Have the programme create random strong passwords mixing upper and lower case, symbols and numbers. 
#Extension: 
#Have the password also use ASCII characters 
#Have the passwords stored in an external file

import random
x = 0
LC = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
AC= ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
num = ["1","2","3","4","5","6","7","8","9","0"]
symbols = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", ";", ":", "'", '"', ",", ".", "/", "<", ">", "?", "|", "\\"]
gen = random.randint(7,13)
while x != gen:
    print(random.choice(LC + AC + num + symbols), end="")
    x = x + 1


