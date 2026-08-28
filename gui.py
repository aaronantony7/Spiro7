import tkinter as tk

class GUI:

    def __init__(self):
        self.root = tk.Tk()
        self.VERSION = "0.5.1"

    def window(self,title = "GUI NAME",dimension = "400x300",bgcolor = "#000000"):
        self.root.title(title)
        self.root.geometry(dimension)
        self.root.config(bg = bgcolor)

    def pack(self , label , side , padx , pady , ipadx , ipady, fill = None , expand = True, anchor = None):
        label.pack(side = side, padx = padx, pady = pady, ipadx = ipadx, ipady = ipady) 

    def label(self,
                   text = "GUI NAME",
                   font = ("Arial",15,"normal"),
                   bg ="#000000",
                   fg = "#FFFFFF",
                   padx = 5,
                   pady = 5,
                   ipadx = 2,
                   ipady = 2,
                   layout = "pack",
                   pack_side = "" ):
         
        label = tk.Label(self.root ,
                                text = text ,
                                font = font , 
                                bg = bg , 
                                fg  = fg)
        layout = layout.lower()
        if layout == "pack":
            self.pack(label = label,
                side = pack_side,
                padx = padx , 
                pady = pady , 
                ipadx = ipadx, 
                ipady = ipady,
                
                )
               
        elif layout == "grid":
            pass
        elif layout == "place":
            pass
        else:
            print("Exception: No layout found(try:pack|grid|place);") 

        return label 

    def run(self):
        self.root.mainloop()    
 
gui = GUI()
gui.window(title = "SPATIAL MATRICES TK INTERFACE 0.1",
           dimension = "800x600",)
song_label = gui.label(text="SONG NAME : -----",
                       font = ("gabriola",20,"italic"),
                       bg ="#FF00FF",fg ="#000000")

print(gui.VERSION)
gui.run()
