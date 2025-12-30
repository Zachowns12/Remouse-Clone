import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pynput import mouse, keyboard
from pynput.mouse import Controller as MouseController, Button
from pynput.keyboard import Controller as KeyboardController, Key
import time
import threading
import json

class ReMouseProfessionalUltimate:
    def __init__(self, root):
        self.root = root
        self.root.title("ReMouse Professional")
        self.root.geometry("420x300")
        self.root.configure(bg="#f0f0f0")

        # --- Orchestration Infrastructure ---
        self.mouse_ctrl = MouseController()
        self.kb_ctrl = KeyboardController()
        self.captured_events = []
        self.is_recording = False
        self.is_playing = False
        self.start_epoch = 0
        
        # --- Operational Parameters ---
        self.playback_speed = 1.0
        self.repeat_count = 1
        self.repeat_mode = "times" # Options: times, duration, infinite
        self.interval_seconds = 0

        self.construct_sophisticated_interface()

    def construct_sophisticated_interface(self):
        menubar = tk.Menu(self.root)

        # --- File Menu Orchestration ---
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="New", command=self.reset_data)
        file_menu.add_command(label="Open", command=self.load_from_disk)
        file_menu.add_command(label="Save", command=self.save_to_disk)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)

        # --- Options Menu (Per Your Visual Requirements) ---
        options_menu = tk.Menu(menubar, tearoff=0)
        
        playback_sub = tk.Menu(options_menu, tearoff=0)
        playback_sub.add_command(label="Speed...", command=self.launch_speed_dialogue)
        playback_sub.add_command(label="Repeat...", command=self.launch_repeat_dialogue)
        
        options_menu.add_cascade(label="Playback", menu=playback_sub)
        options_menu.add_cascade(label="Recording", menu=tk.Menu(options_menu, tearoff=0))
        options_menu.add_cascade(label="Settings", menu=tk.Menu(options_menu, tearoff=0))
        options_menu.add_separator()
        options_menu.add_command(label="Schedule", command=self.launch_scheduler_dialogue)
        options_menu.add_command(label="Trigger")
        options_menu.add_separator()
        options_menu.add_command(label="Task Manager")
        
        menubar.add_cascade(label="Options", menu=options_menu)
        menubar.add_cascade(label="Help", menu=tk.Menu(menubar, tearoff=0))
        self.root.config(menu=menubar)

        # --- Primary Control Emblems ---
        btn_frame = tk.Frame(self.root, bg="#f0f0f0")
        btn_frame.pack(expand=True)

        self.play_btn = tk.Button(btn_frame, text="▶", font=("Arial", 24), width=4, bg="#e1e1e1", command=self.initiate_playback)
        self.play_btn.grid(row=0, column=0, padx=15)

        self.record_btn = tk.Button(btn_frame, text="🔴", font=("Arial", 24), width=4, bg="#e1e1e1", command=self.toggle_recording)
        self.record_btn.grid(row=0, column=1, padx=15)

        self.status_var = tk.StringVar(value="Ready...")
        status_bar = tk.Label(self.root, textvariable=self.status_var, bd=1, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    # --- Enhanced Interception & Intelligent Filtration ---
    def toggle_recording(self):
        if not self.is_recording:
            self.is_recording = True
            self.captured_events = []
            self.start_epoch = time.time()
            self.record_btn.config(text="■", fg="red")
            self.status_var.set("Recording in progress...")
            
            self.m_listen = mouse.Listener(on_click=self.log_click, on_move=self.log_move)
            self.k_listen = keyboard.Listener(on_press=self.log_key)
            self.m_listen.start(); self.k_listen.start()
        else:
            self.is_recording = False
            self.m_listen.stop(); self.k_listen.stop()
            
            # Filtration: Prune the 'Stop' button click sequence (approx last 3 events)
            if len(self.captured_events) > 5:
                for i in range(len(self.captured_events)-1, -1, -1):
                    if self.captured_events[i][1] == 'click':
                        self.captured_events = self.captured_events[:i]
                        break

            self.record_btn.config(text="🔴", fg="black")
            self.status_var.set("Recording finalized (Stop-click filtered).")

    def log_move(self, x, y): self.log_event('move', (x, y))
    
    def log_click(self, x, y, btn, prs): 
        self.log_event('click', (x, y, btn.name, prs))

    def log_key(self, key):
        if self.is_recording:
            try:
                # Capture alphanumeric characters
                rep = key.char 
            except AttributeError:
                # Capture functional keys (Key.enter, Key.space, etc.)
                rep = str(key)
            self.log_event('key', rep)

    def log_event(self, kind, data):
        if self.is_recording:
            self.captured_events.append((time.time() - self.start_epoch, kind, data))

    # --- Sophisticated Playback Emulation ---
    def initiate_playback(self):
        if not self.captured_events or self.is_playing: return
        self.is_playing = True
        threading.Thread(target=self.execute_playback, daemon=True).start()

    def execute_playback(self):
        self.status_var.set("Executing reproduction...")
        count = 0
        while self.repeat_mode == "infinite" or count < self.repeat_count:
            p_start = time.time()
            for ts, kind, data in self.captured_events:
                # Emergency stop check would go here
                adj_ts = ts / self.playback_speed
                while (time.time() - p_start) < adj_ts:
                    time.sleep(0.0001)
                
                try:
                    if kind == 'move': 
                        self.mouse_ctrl.position = data
                    elif kind == 'click':
                        x, y, btn_name, prs = data
                        self.mouse_ctrl.position = (x, y)
                        btn = Button[btn_name]
                        if prs: self.mouse_ctrl.press(btn)
                        else: self.mouse_ctrl.release(btn)
                    elif kind == 'key':
                        if data.startswith('Key.'):
                            k_obj = getattr(Key, data.split('.')[1])
                            self.kb_ctrl.press(k_obj); self.kb_ctrl.release(k_obj)
                        else:
                            self.kb_ctrl.press(data); self.kb_ctrl.release(data)
                except Exception: pass
            
            count += 1
            if self.interval_seconds > 0: time.sleep(self.interval_seconds)
            if self.repeat_mode != "infinite" and count >= self.repeat_count: break

        self.is_playing = False
        self.status_var.set("Reproduction finalized.")

    # --- Hierarchical Setting Dialogues ---
    def launch_speed_dialogue(self):
        win = tk.Toplevel(self.root); win.title("Speed setting"); win.geometry("350x180")
        win.grab_set()
        l_var = tk.StringVar(value=f"Speed: {self.playback_speed} X")
        tk.Label(win, textvariable=l_var, font=("Arial", 12)).pack(pady=10)
        scl = tk.Scale(win, from_=1, to=10, orient="horizontal", length=250, showvalue=0,
                      command=lambda v: l_var.set(f"Speed: {v} X"))
        scl.set(self.playback_speed); scl.pack()
        tk.Button(win, text="Ok", width=10, command=lambda: [setattr(self, 'playback_speed', float(scl.get())), win.destroy()]).pack(pady=20)

    def launch_repeat_dialogue(self):
        win = tk.Toplevel(self.root); win.title("Repeat setting"); win.geometry("380x300")
        win.grab_set()
        r_var = tk.StringVar(value=self.repeat_mode)
        
        f1 = tk.Frame(win); f1.pack(fill="x", padx=20, pady=5)
        tk.Radiobutton(f1, variable=r_var, value="times").pack(side="left")
        tk.Label(f1, text="Repeat").pack(side="left")
        spn = tk.Spinbox(f1, from_=1, to=999, width=5); spn.pack(side="left", padx=5)
        spn.delete(0, "end"); spn.insert(0, str(self.repeat_count))
        
        f2 = tk.Frame(win); f2.pack(fill="x", padx=20, pady=5)
        tk.Radiobutton(f2, variable=r_var, value="infinite").pack(side="left")
        tk.Label(f2, text="Repeat until stopped").pack(side="left")

        def save_rep():
            self.repeat_mode = r_var.get()
            self.repeat_count = int(spn.get())
            win.destroy()

        tk.Button(win, text="Ok", width=10, command=save_rep).pack(side="bottom", pady=20)

    def launch_scheduler_dialogue(self):
        win = tk.Toplevel(self.root); win.title("Schedule Configuration"); win.geometry("350x250")
        tk.Label(win, text="Temporal Interval:").pack(pady=10)
        s_ent = tk.Entry(win); s_ent.insert(0, "10"); s_ent.pack()
        tk.Label(win, text="seconds").pack()
        tk.Button(win, text="Apply", command=lambda: [setattr(self, 'interval_seconds', int(s_ent.get())), win.destroy()]).pack(pady=10)

    # --- Persistence & Data Management ---
    def save_to_disk(self):
        path = filedialog.asksaveasfilename(defaultextension=".json")
        if path:
            with open(path, 'w') as f: json.dump(self.captured_events, f)

    def load_from_disk(self):
        path = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if path:
            with open(path, 'r') as f: self.captured_events = json.load(f)

    def reset_data(self):
        self.captured_events = []
        self.status_var.set("New sequence initialized.")

if __name__ == "__main__":
    app_root = tk.Tk()
    app = ReMouseProfessionalUltimate(app_root)
    app_root.mainloop()