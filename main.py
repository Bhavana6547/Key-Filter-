import tkinter as tk
from tkinter import ttk
import time

class App:
    def __init__(self, root):
        self.root=root; root.title("Repeated-Key Filter Tester"); root.geometry("760x570")
        self.delay=tk.IntVar(value=350); self.last_key_time=0; self.accepted=0
        ttk.Label(root,text="Repeated-Key Filter Tester",font=("Segoe UI",19,"bold")).pack(anchor="w",padx=20,pady=(18,6))
        ttk.Label(root,text="Set the minimum interval between accepted key presses in the typing area.").pack(anchor="w",padx=20,pady=(0,12))
        panel=ttk.LabelFrame(root,text="Repeat filter delay",padding=14); panel.pack(fill="x",padx=20,pady=6)
        row=ttk.Frame(panel); row.pack(fill="x")
        ttk.Label(row,text="Delay").pack(side="left")
        self.delay_label=ttk.Label(row,text="350 ms"); self.delay_label.pack(side="right")
        ttk.Scale(panel,from_=0,to=1200,variable=self.delay,command=self.change_delay).pack(fill="x",pady=8)
        self.counter=ttk.Label(root,text="Accepted key presses: 0",font=("Segoe UI",12,"bold")); self.counter.pack(anchor="w",padx=20,pady=8)
        ttk.Label(root,text="Typing area (click here, then type):").pack(anchor="w",padx=20)
        self.area=tk.Text(root,font=("Consolas",14),height=12,wrap="word",undo=True)
        self.area.pack(fill="both",expand=True,padx=20,pady=8)
        self.area.bind("<KeyPress>",self.filter_key)
        ttk.Button(root,text="Clear typing area and counter",command=self.reset).pack(anchor="e",padx=20,pady=(0,16))
        self.area.focus_set()

    def change_delay(self,value):
        self.delay_label.config(text=f"{int(float(value))} ms")

    def filter_key(self,event):
        now=time.monotonic()*1000
        minimum=int(self.delay.get())
        if now-self.last_key_time < minimum:
            return "break"
        self.last_key_time=now
        if event.keysym not in ("Shift_L","Shift_R","Control_L","Control_R","Alt_L","Alt_R","Caps_Lock"):
            self.accepted+=1
            self.counter.config(text=f"Accepted key presses: {self.accepted}")
        return None

    def reset(self):
        self.area.delete("1.0","end"); self.accepted=0; self.last_key_time=0
        self.counter.config(text="Accepted key presses: 0"); self.area.focus_set()

if __name__=="__main__":
    root=tk.Tk(); App(root); root.mainloop()
