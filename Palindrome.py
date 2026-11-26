i = input("Enter a word or a number : ")
r = i.lower()
while True:
    if r == "stop" or r == "exit":
        print ("Analysis stopped")
        break 
    print ("processing ....")
    cleaned = ""
    for ch in i :
        if ch.isalnum():
            cleaned+=ch
    cleaned = cleaned.lower()
    if cleaned == "":
        print ("Nothing entered . Please enter number or a text")
    else :
        z = cleaned[::-1]
        if z == cleaned:
            print (i,"is a Palindrome !")
        else:
            print(i,"is not a Palindrome !")
    i = input("Enter a word or a number : ")
    r = i.lower()
