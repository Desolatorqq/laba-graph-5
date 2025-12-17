# -*- coding: utf-8 -*-
import subprocess
import sys
import colorsys
import tkinter as tk
from tkinter import filedialog, messagebox

try:
    from PIL import Image, ImageTk
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow"])
    from PIL import Image, ImageTk

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Lab 5 - Variant 4")
        
        self.frame_tools = tk.Frame(root)
        self.frame_tools.pack(side=tk.TOP, fill=tk.X, padx=10, pady=5)

        tk.Button(self.frame_tools, text="Load 1", command=self.load_img1).pack(side=tk.LEFT, padx=5)
        tk.Button(self.frame_tools, text="Load 2", command=self.load_img2).pack(side=tk.LEFT, padx=5)
        tk.Button(self.frame_tools, text="Run Saturation", command=self.process_saturation).pack(side=tk.LEFT, padx=5)
        tk.Button(self.frame_tools, text="Run Darken", command=self.process_blend).pack(side=tk.LEFT, padx=5)
        tk.Button(self.frame_tools, text="Save Result", command=self.save_result).pack(side=tk.RIGHT, padx=5)

        self.frame_main = tk.Frame(root)
        self.frame_main.pack(pady=10)

        self.col_left = tk.Frame(self.frame_main)
        self.col_left.pack(side=tk.LEFT, padx=20)
        tk.Label(self.col_left, text="Original 1").pack()
        self.can_orig1 = tk.Label(self.col_left, bg="gray")
        self.can_orig1.pack()
        tk.Label(self.col_left, text="Result: Saturation").pack(pady=(10,0))
        self.can_res1 = tk.Label(self.col_left, bg="gray")
        self.can_res1.pack()

        self.col_right = tk.Frame(self.frame_main)
        self.col_right.pack(side=tk.LEFT, padx=20)
        tk.Label(self.col_right, text="Original 2").pack()
        self.can_orig2 = tk.Label(self.col_right, bg="gray")
        self.can_orig2.pack()
        tk.Label(self.col_right, text="Result: Darken").pack(pady=(10,0))
        self.can_res2 = tk.Label(self.col_right, bg="gray")
        self.can_res2.pack()

        self.img1 = None
        self.img2 = None
        self.res_img = None 

    def show_image(self, pil_img, canvas):
        disp = pil_img.copy()
        disp.thumbnail((400, 400)) 
        tk_p = ImageTk.PhotoImage(disp)
        canvas.config(image=tk_p)
        canvas.image = tk_p 

    def load_img1(self):
        path = filedialog.askopenfilename()
        if path:
            self.img1 = Image.open(path).convert("RGB")
            self.show_image(self.img1, self.can_orig1)

    def load_img2(self):
        path = filedialog.askopenfilename()
        if path:
            self.img2 = Image.open(path).convert("RGB")
            self.show_image(self.img2, self.can_orig2)

    def process_saturation(self):
        if not self.img1: return
        w, h = self.img1.size
        res = Image.new("RGB", (w, h))
        p1, out = self.img1.load(), res.load()
        for x in range(w):
            for y in range(h):
                r, g, b = p1[x, y]
                hv, sv, vv = colorsys.rgb_to_hsv(r/255.0, g/255.0, b/255.0)
                ns = 1.0 if sv > 0.5 else 0.0
                nr, ng, nb = colorsys.hsv_to_rgb(hv, ns, vv)
                out[x, y] = (int(nr*255), int(ng*255), int(nb*255))
        self.res_img = res
        self.show_image(res, self.can_res1)

    def process_blend(self):
        if not self.img1 or not self.img2: return
        w, h = self.img1.size
        i2 = self.img2.resize((w, h))
        res = Image.new("RGB", (w, h))
        p1, p2, out = self.img1.load(), i2.load(), res.load()
        for x in range(w):
            for y in range(h):
                r1, g1, b1 = p1[x, y]
                r2, g2, b2 = p2[x, y]
                out[x, y] = (min(r1, r2), min(g1, g2), min(b1, b2))
        self.res_img = res
        self.show_image(res, self.can_res2)

    def save_result(self):
        if self.res_img:
            path = filedialog.asksaveasfilename(defaultextension=".jpg", 
                                                filetypes=[("JPEG", "*.jpg"), ("All files", "*.*")])
            if path:
                self.res_img.save(path)
                messagebox.showinfo("Success", "Saved!")
        else:
            messagebox.showwarning("Warning", "Nothing to save")

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()