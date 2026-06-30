from tkinter import *
from tkinter import filedialog as fd
import hashlib

root = Tk()
root.geometry("250x190")
root.configure(background="lemon chiffon")

def apply_md5():
    print("MD5 function")
    file_path = fd.askopenfilename(title="Open Text File", filetypes=[("Text Files", "*.txt")])
    print(file_path)
    
    if file_path:
        with open(file_path, 'r') as file:
            content = file.read()
        
        hash_obj = hashlib.md5(content.encode('utf-8'))
        hex_hash = hash_obj.hexdigest()
        print(hex_hash)
        
        # Save to file
        with open("md5.txt", "w") as out_file:
            out_file.write(hex_hash)

def apply_sha256():
    print("SHA function")
    file_path = fd.askopenfilename(title="Open Text File", filetypes=[("Text Files", "*.txt")])
    print(file_path)
    
    if file_path:
        with open(file_path, 'r') as file:
            content = file.read()
            
        hash_obj = hashlib.sha256(content.encode('utf-8'))
        hex_hash = hash_obj.hexdigest()
        print(hex_hash)
        
        with open("sha256.txt", "w") as out_file:
            out_file.write(hex_hash)

btn_md5 = Button(root, text="Apply MD5", command=apply_md5, relief=FLAT, background="orange2", foreground="white")
btn_md5.place(relx=0.3, rely=0.5, anchor=CENTER)

btn_sha = Button(root, text="Apply SHA256", command=apply_sha256, relief=FLAT, background="orange2", foreground="white")
btn_sha.place(relx=0.7, rely=0.5, anchor=CENTER)

root.mainloop()