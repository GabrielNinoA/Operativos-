import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from simulator import Simulator
from process import Process
from reporter import export_reports
from utils import now

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simulador de Procesos")
        import tkinter as tk
        from tkinter import ttk, messagebox, filedialog
        from simulator import Simulator
        from process import Process
        from reporter import export_reports
        from utils import now
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from simulator import Simulator
from process import Process
from reporter import export_reports
from utils import now


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simulador de Procesos")
        self.configure(bg="#1e1e1e")
        # Try fullscreen and maximized on Windows as fallback
        try:
            self.attributes("-fullscreen", True)
        except Exception:
            pass
        try:
            self.state('zoomed')
        except Exception:
            pass
        self.bind("<Escape>", lambda e: self.quit())

        self.sim = Simulator(quantum=2)
        self.running_auto = False
        self.auto_delay = 1000

        self._build_ui()

    def _build_ui(self):
        style = ttk.Style(self)
        style.theme_use('clam')
        style.configure('TLabel', background='#1e1e1e', foreground='#ffffff', font=('Segoe UI', 11))
        style.configure('Header.TLabel', font=('Segoe UI', 14, 'bold'))

        # use tk.Frame so background color is consistent on all platforms
        left = tk.Frame(self, bg='#1e1e1e')
        center = tk.Frame(self, bg='#1e1e1e')
        right = tk.Frame(self, bg='#1e1e1e')
        left.pack(side='left', fill='y', padx=20, pady=20)
        center.pack(side='left', fill='both', expand=True, padx=10, pady=20)
        right.pack(side='right', fill='y', padx=20, pady=20)

        # Left: controls
        tk.Label(left, text="Agregar proceso", bg='#1e1e1e', fg='#ffffff', font=('Segoe UI', 14, 'bold')).pack(pady=(0,10))
        self.input_var = tk.StringVar()
        ttk.Entry(left, textvariable=self.input_var, width=20).pack()
        tk.Label(left, text="Formato: NOMBRE-TIEMPO-Y/N", bg='#1e1e1e', fg='#dcdcdc').pack(pady=(2,8))
        ttk.Button(left, text="Agregar", command=self.add_process).pack(fill='x')

        ttk.Separator(left, orient='horizontal').pack(fill='x', pady=10)
        ttk.Label(left, text="Quantum (tiempo de procesamiento)", style='Header.TLabel').pack()
        self.quantum_var = tk.IntVar(value=2)
        ttk.Entry(left, textvariable=self.quantum_var, width=10).pack(pady=4)
        ttk.Button(left, text="Aplicar Quantum", command=self.apply_quantum).pack(fill='x')

        ttk.Separator(left, orient='horizontal').pack(fill='x', pady=10)
        ttk.Button(left, text="Paso (Step)", command=self.step).pack(fill='x')
        self.auto_btn = ttk.Button(left, text="Auto: OFF", command=self.toggle_auto)
        self.auto_btn.pack(fill='x', pady=6)
        ttk.Button(left, text="Exportar 8 reportes", command=self.export_reports).pack(fill='x')
        ttk.Button(left, text="Reiniciar", command=self.reset_all).pack(fill='x', pady=(10,0))

        # Center: queues and lists
        tk.Label(center, text="Cola Listo", bg='#1e1e1e', fg='#ffffff', font=('Segoe UI', 14, 'bold')).pack()
        self.ready_listbox = tk.Listbox(center, font=('Consolas', 12), height=10)
        self.ready_listbox.pack(fill='x', padx=8, pady=6)

        tk.Label(center, text="En Ejecución", bg='#1e1e1e', fg='#ffffff', font=('Segoe UI', 14, 'bold')).pack(pady=(10,0))
        self.running_label = tk.Label(center, text="(vacío)", bg='#1e1e1e', fg='#ffffff', font=('Consolas', 14))
        self.running_label.pack(pady=4)

        tk.Label(center, text="Bloqueados (temporal)", bg='#1e1e1e', fg='#ffffff', font=('Segoe UI', 14, 'bold')).pack(pady=(10,0))
        self.blocked_listbox = tk.Listbox(center, font=('Consolas', 12), height=5)
        self.blocked_listbox.pack(fill='x', padx=8, pady=6)

        tk.Label(center, text="Terminados", bg='#1e1e1e', fg='#ffffff', font=('Segoe UI', 14, 'bold')).pack(pady=(10,0))
        self.finished_listbox = tk.Listbox(center, font=('Consolas', 12), height=5)
        self.finished_listbox.pack(fill='x', padx=8, pady=6)

        # Right: logs + exit button
        tk.Label(right, text="Log (transiciones)", bg='#1e1e1e', fg='#ffffff', font=('Segoe UI', 14, 'bold')).pack()
        self.log_text = tk.Text(right, width=50, height=30, bg='#0f0f0f', fg='#dcdcdc', font=('Consolas', 10))
        self.log_text.pack()
        ttk.Button(right, text="Salir", command=lambda: self.quit()).pack(side='bottom', fill='x', pady=(12,0))

    def add_process(self):
        txt = self.input_var.get().strip()
        if not txt:
            return
        parts = txt.split('-')
        if len(parts) != 3:
            messagebox.showerror("Formato inválido", "Use el formato: NOMBRE-TIEMPO-Y/N (ej. P1-5-Y)")
            return
        name, burst, yn = parts
        name = name.strip()
        if not name:
            messagebox.showerror("Nombre inválido", "El nombre del proceso no puede estar vacío")
            return
        if '-' in name:
            messagebox.showerror("Nombre inválido", "El nombre no puede contener '-'")
            return
        try:
            burst = int(burst)
            if burst <= 0:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Error", "El tiempo de ejecución debe ser un número entero positivo")
            return
        yn = yn.strip().upper()
        if yn not in ('Y', 'N'):
            messagebox.showerror("Error", "El tercer campo debe ser 'Y' o 'N' (mayúscula o minúscula aceptada)")
            return
        may_block = (yn == 'Y')
        proc = Process(name.strip(), burst, may_block)
        self.sim.add_process(proc)
        self.refresh_ui()
        self.log(f"Añadido: {proc}")

    def apply_quantum(self):
        q = self.quantum_var.get()
        try:
            q = int(q)
            if q <= 0:
                raise ValueError()
        except Exception:
            messagebox.showerror("Quantum inválido", "Ingrese un número entero positivo")
            return
        self.sim.set_quantum(q)
        self.log(f"Quantum establecido a {q}s")

    def step(self):
        res = self.sim.step()
        if res is None:
            self.log("No hay procesos listos para ejecutar")
        else:
            proc, status = res
            if status == 'Terminado':
                self.log(f"{proc.name} terminó")
            elif status == 'Bloqueado_and_Requeued':
                self.log(f"{proc.name} fue bloqueado y re-enfilado (restante {proc.remaining}s)")
            elif status == 'Requeued':
                self.log(f"{proc.name} tiempo expiró y fue re-enfilado (restante {proc.remaining}s)")
        self.sim.dispatch_next()
        self.refresh_ui()

    def toggle_auto(self):
        if not self.running_auto:
            self.running_auto = True
            self.auto_btn.config(text="Auto: ON")
            self._auto_step()
        else:
            self.running_auto = False
            self.auto_btn.config(text="Auto: OFF")

    def _auto_step(self):
        if not self.running_auto:
            return
        self.step()
        self.after(self.auto_delay, self._auto_step)

    def export_reports(self):
        folder = filedialog.askdirectory(title="Seleccionar carpeta para guardar reportes")
        if not folder:
            return
        try:
            saved = export_reports(folder, self.sim.state_logs, self.sim.transition_logs, self.sim.summary)
            messagebox.showinfo("Exportado", f"Reportes exportados a: {saved}")
            self.log(f"Reportes exportados a {saved}")
        except Exception as e:
            messagebox.showerror("Error exportando", str(e))

    def reset_all(self):
        if not messagebox.askyesno("Confirmar", "Reiniciar simulador y borrar logs?"):
            return
        self.sim = Simulator(quantum=self.quantum_var.get())
        self.refresh_ui()
        self.log("Simulador reiniciado")

    def refresh_ui(self):
        self.ready_listbox.delete(0, tk.END)
        for p in self.sim.ready_queue:
            self.ready_listbox.insert(tk.END, repr(p))
        if self.sim.running:
            self.running_label.config(text=repr(self.sim.running))
        else:
            self.running_label.config(text="(vacío)")
        self.blocked_listbox.delete(0, tk.END)
        for p in self.sim.blocked:
            self.blocked_listbox.insert(tk.END, repr(p))
        # finished
        self.finished_listbox.delete(0, tk.END)
        for p in self.sim.finished:
            self.finished_listbox.insert(tk.END, repr(p))

    def log(self, text: str):
        t = now()
        self.log_text.insert('end', f"[{t}] {text}\n")
        self.log_text.see('end')
