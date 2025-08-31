import os
from utils import slug


def _write_txt(path: str, header: str, lines: list):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(header + "\n")
        f.write("".join(line + "\n" for line in lines))


def export_reports(folder: str, state_logs: dict, transition_logs: dict, summary: list):
    """Exporta 8 archivos .txt (3 estados, 4 transiciones, 1 resumen) en la carpeta indicada."""
    os.makedirs(folder, exist_ok=True)

    for state, rows in state_logs.items():
        path = os.path.join(folder, f"state_{slug(state)}.txt")
        header = f"Reporte de estado: {state}"
        lines = [f"{r['time']} | {r['proc']} | {r['state']} | remaining={r['remaining']}" for r in rows]
        _write_txt(path, header, lines)

    for trans, rows in transition_logs.items():
        path = os.path.join(folder, f"transition_{slug(trans)}.txt")
        header = f"Reporte de transición: {trans}"
        lines = [f"{r['time']} | {r['proc']} | {r['transition']} | remaining={r['remaining']}" for r in rows]
        _write_txt(path, header, lines)

    path = os.path.join(folder, 'summary.txt')
    header = "Resumen de eventos"
    lines = [f"{r.get('time')} | {r.get('proc')} | {r.get('event')} | remaining={r.get('remaining')}" for r in summary]
    _write_txt(path, header, lines)

    return folder
