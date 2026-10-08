s = input("Enter string : ")
cleanS = ""
for i in s:
    if(s.isspace()):
        continue
    cleanS+=i
s=cleanS.lower()
check=s[::-1]
if(check==s):
    print("Is a Palindrome")
else:
    print("Not a Palindrome")