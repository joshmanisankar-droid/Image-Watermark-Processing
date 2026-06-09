from tkinter import *
from tkinter import filedialog,messagebox
from PIL import Image,ImageTk,ImageDraw,ImageFont

original_image=None
watermarked_image=None
display_photo=None

def open_image():
    global original_image,display_photo

    file_path=filedialog.askopenfilename(
        title="Select an Image",filetypes=[
    ("Image Files", "*.png *.jpg *.jpeg *.bmp *.gif")]
    )

    if not file_path:
        return 
    
    original=Image.open(file_path)
    preview=original_image.copy()
    preview.thumbnail((600,400))

    display_photo=ImageTk.PhotoImage(preview)

    image_label.config(image=display_photo,text="")
    image_label.image=display_photo





window=Tk()
window.title("Image Watermarking App")
window.minsize(width=900,height=700)
window.config(padx=20,pady=20)

title_label=Label(text="Image Watermarking App",font=("Arial",22,"bold"))
title_label.pack(pady=10)

open_button=Button(text="Open Image",width=20,command=open_image)
open_button.pack(pady=10)

watermark_label = Label(
    text="Watermark Text",
    font=("Arial", 12)
)
watermark_label.pack()

watermark_entry=Entry(width=40,font=("Arial",12))
watermark_entry.pack(pady=10)

watermark_button=Button(text="Add Watermark",width=20)
watermark_button.pack(pady=10)

save_button=Button(text="Save Image",width=20)
save_button.pack(pady=10)

window.mainloop()
