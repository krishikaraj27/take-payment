from itertools import cycle
from PIL import Image, ImageTk



import time
import tkinter as tk

root=tk.Tk()
root.title("Image Slideshow Viewer")

#list of image path
image_paths = [
    r"D:\dibiaaa\WhatsApp Images\IMG-20230401-WA0040.jpg",
    r"D:\dibiaaa\WhatsApp Images\IMG-20230303-WA0015.jpg",
    r"D:\dibiaaa\WhatsApp Images\IMG-20230424-WA0078.jpg",
    r"D:\dibiaaa\WhatsApp Images\IMG-20230506-WA0033.jpg",
    r"D:\dibiaaa\WhatsApp Images\IMG-20230513-WA0015.jpg",
]

#resize the image to 1080X1080
image_size=(1080,1080)
image=[Image.open(path). resize(image_size) for path in image_paths]
photo_images=[ImageTk.photoImage(image) for image in Image]

label = tk.Label(root)
label.pack()

def update_image():
    for photo_image in photo_image:
        label.config(image=photo_image)
        label.update()
        time.sleep(3)
slideshow = cycle(photo_images)

def start_slidesshow():
    for _ in range(len(image_paths)):
        update_image()
play_button = tk.Button(root, text='play slideshow', command=start_slidesshow)
play_button.pack()

root.mainloop()

        
        
        
        
        

