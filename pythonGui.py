import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Image Display")

canvas = tk.Canvas(root, width=800, height=600)
canvas.pack()

img = Image.open("Images\S__15351813.jpg")
img = img.resize((500,300))
photo = ImageTk.PhotoImage(img)

canvas.create_image(400, 200, image=photo, anchor="center")
canvas.create_text(400,380 ,text="Picture" ,font=("Arial",16), fill="red")
root.mainloop()