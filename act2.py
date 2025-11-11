nf=open('nf.txt','x')
nf.close()
import os
print("Checking if file:")
if os.path.exists('mfl.txt'):
    os.remove("mfl.txt")
else:
    print("The file does not exist.")
mfl=open('mfl.txt','w')
mfl.write("my brain cells")
mfl.close()
os.remove('l.txt')
os.rmdir("C:\Users\periy\OneDrive\Desktop\Codingal\Websites\File\Class 51\Existence")