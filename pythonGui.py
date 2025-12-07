import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Image Viewer")
root.geometry("900x700")
root.configure(bg="#2c2c2c")

# สร้าง Frame หลัก
frame = ttk.Frame(root, padding=20)
frame.pack(fill="both", expand=True)

# สร้าง Canvas สำหรับแสดงภาพ
canvas = tk.Canvas(frame, width=800, height=500, bg="#e0e0e0", highlightthickness=2, highlightbackground="black")
canvas.pack(pady=10)

# โหลดและปรับขนาดภาพ
img = Image.open("Images/S__15351813.jpg")
img = img.resize((500, 350))
photo = ImageTk.PhotoImage(img)

canvas.create_image(400, 250, image=photo, anchor="center")
canvas.create_text(400, 480, text="My Picture", font=("Arial", 18, "bold"), fill="blue")

# เพิ่ม Label ด้านล่าง
label = ttk.Label(frame, text="Example Images", font=("Arial", 12))
label.pack(pady=10)

# เพิ่มปุ่มควบคุม
button_frame = ttk.Frame(frame)
button_frame.pack(pady=10)


btn_exit = ttk.Button(button_frame, text="Close", command=root.destroy)
btn_exit.pack(side="right", padx=5)

btn_info = ttk.Button(button_frame, text="Image Info", command=lambda: label.config(text="Image size: 600x350 px"))
btn_info.pack(side="right", padx=5)

btn_detail = ttk.Button(button_frame, text="Details", command=lambda: label.config(text="This image is loaded from the Images folder"))
btn_detail.pack(side="right", padx=5)
# เริ่มต้น main loop

root.mainloop()