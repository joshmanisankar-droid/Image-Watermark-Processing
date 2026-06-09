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
    
    original_image=Image.open(file_path)
    preview=original_image.copy()
    preview.thumbnail((600,400))

    display_photo=ImageTk.PhotoImage(preview)

    image_label.config(image=display_photo,text="")
    image_label.image=display_photo

def add_watermark():
    global original_image,watermarked_image,display_photo

    if original_image is None:
        messagebox.showerror("Error","Please Select an Image First.")
    
    watermarked_image=original_image.copy()
    watermark_text=watermark_entry.get().strip()

    draw=ImageDraw.Draw(watermarked_image)

    try:
        font=ImageFont.truetype("arial.ttf",40)
    except:
        font=ImageFont.load_default()
    
    bbox=draw.textbbox((0,0),watermark_text,font=font)

    text_width=bbox[2]-bbox[0]
    text_height=bbox[3] - bbox[1]

    x = watermarked_image.width - text_width - 20
    y = watermarked_image.height - text_height - 20

    draw.text((x,y),watermark_text,fill="white",font=font)

    preview = watermarked_image.copy()
    preview.thumbnail((600, 400))
    display_photo = ImageTk.PhotoImage(preview)
    image_label.config(image=display_photo)
    image_label.image = display_photo

    messagebox.showinfo("Success", "Watermark added successfully!")

def save_image():
    global original_image,watermarked_image,display_photo

    if watermarked_image is None:
        messagebox.showerror("Error","Please add a watermark before saving..")
        return
    
    savepath=filedialog.asksaveasfilename(defaultextension=".png",filetypes=[("Image Files","*.png *.jpg *.jpeg *.bmp *.gif")])
    if savepath:
        watermarked_image.save(savepath)
        messagebox.showinfo("Saved","Image Saved Successfully!")


window=Tk()
window.title("Image Watermarking App")
window.minsize(width=900,height=700)
window.config(padx=20,pady=20)

title_label=Label(text="Image Watermarking App",font=("Arial",22,"bold"))
title_label.pack(pady=10)

open_button=Button(text="Open Image",width=20,command=open_image)
open_button.pack(pady=10)

image_label = Label(
    relief="solid",
    bd=2
)
image_label.pack(pady=15)

watermark_label = Label(
    text="Watermark Text",
    font=("Arial", 12)
)
watermark_label.pack()

watermark_entry=Entry(width=40,font=("Arial",12))
watermark_entry.pack(pady=10)

watermark_button=Button(text="Add Watermark",width=20,command=add_watermark)
watermark_button.pack(pady=10)

save_button=Button(text="Save Image",width=20,command=save_image)
save_button.pack(pady=10)

window.mainloop()
