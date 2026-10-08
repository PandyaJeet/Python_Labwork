str = input("Enter Sentence : ")
space=0
word=0
for i in str:
    if(i == " "):
        space+=1
    else:
        word+=1
print(f'{space}'+"\n"+f'{word}')