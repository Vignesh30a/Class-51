with open('l.txt','w') as file:
    file.write("Hi! I am exist.")
file.close()
with open('l.txt','r') as f:
    d = f.readlines()
    print("Word in file are....")
    for l in d:
        w=l.split()
        print(w)
file.close()