from process import Process
from utils import now
from states import LISTO, EJECUCION, BLOQUEADO
from transitions import ALL_TRANSITIONS, DESPACHAR, EXPIRACION, BLOQUEAR, DESPERTAR

class Simulator:
    def __init__(self, quantum=2):
        self.quantum = int(quantum)
        self.ready_queue = []
        self.running = None
        self.blocked = []  # will hold temporarily blocked processes for UI
        self.finished = []  # list of finished processes (for UI/report)

        self.state_logs = {LISTO: [], EJECUCION: [], BLOQUEADO: []}
        self.transition_logs = {t: [] for t in ALL_TRANSITIONS}
        self.summary = []

    def add_process(self, proc: Process):
        self.ready_queue.append(proc)
        self._log_state(proc, LISTO)

    def dispatch_next(self):
        if self.running is None and self.ready_queue:
            proc = self.ready_queue.pop(0)
            self.running = proc
            self._log_transition(proc, DESPACHAR)
            self._log_state(proc, EJECUCION)
            return proc
        return None

    def step(self):
        if self.running is None:
            self.dispatch_next()

        if self.running is None:
            return None

        proc = self.running
        if proc.remaining <= self.quantum:
            used = proc.remaining
            proc.remaining = 0
            self._log_event(proc, f"Terminado (usó {used}s)")
            self._log_transition(proc, EXPIRACION)
            self.running = None
            self._log_state(proc, LISTO)
            # register finished
            self.finished.append(proc)
            self.summary.append({"time": now(), "proc": proc.name, "event": "Terminado", "remaining": proc.remaining})
            return (proc, 'Terminado')
        else:
            proc.remaining -= self.quantum
            self._log_transition(proc, EXPIRACION)
            if proc.may_block:
                # move to blocked temporarily
                self._log_transition(proc, BLOQUEAR)
                self._log_state(proc, BLOQUEADO)
                self.blocked.append(proc)
                # immediately wake
                self._log_transition(proc, DESPERTAR)
                self._log_state(proc, LISTO)
                # remove from blocked and requeue
                if proc in self.blocked:
                    self.blocked.remove(proc)
                self.ready_queue.append(proc)
                self.running = None
                return (proc, 'Bloqueado_and_Requeued')
            else:
                self.ready_queue.append(proc)
                self.running = None
                self._log_state(proc, LISTO)
                return (proc, 'Requeued')

    def set_quantum(self, q: int):
        self.quantum = int(q)

    def _log_state(self, proc: Process, state: str):
        entry = {"time": now(), "proc": proc.name, "state": state, "remaining": proc.remaining}
        if state in self.state_logs:
            self.state_logs[state].append(entry)
        else:
            self.state_logs[state] = [entry]

    def _log_transition(self, proc: Process, transition: str):
        entry = {"time": now(), "proc": proc.name, "transition": transition, "remaining": proc.remaining}
        if transition in self.transition_logs:
            self.transition_logs[transition].append(entry)
        else:
            self.transition_logs[transition] = [entry]

    def _log_event(self, proc: Process, text: str):
        self.summary.append({"time": now(), "proc": proc.name, "event": text, "remaining": proc.remaining})
