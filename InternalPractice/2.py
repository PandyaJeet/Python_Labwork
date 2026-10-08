str = input("Enter String : ")
str=str.upper()
space=0
digit=0
vowels=0
for i in str:
    if (i.isspace()):
        space+=1
    elif i in "AEIOU":
        vowels+=1
    elif (i.isnumeric()):
        digit+=1
consonants=len(str) - vowels - digit - space
print("Vowels : " + f'{vowels}')
print("Space : " + f'{space}')
print("Digit: " + f'{digit}')
print("Consonants : " + f'{consonants}')