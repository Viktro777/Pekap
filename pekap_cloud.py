import tkinter as tk
import re, time, random, math

DEFAULT_CODE = """"""
DEFAULT_RULES = """"""

class PekapCloudWorld(tk.Toplevel):
    def __init__(self, master, code, rules_txt):
        super().__init__(master)
        self.title("PEKAP — ИГРОВОЙ МИР (CLOUD)")
        self.geometry("800x500")
        self.configure(bg="#000000")
        self.cv = tk.Canvas(self, width=800, height=500, bg="#000000", highlightthickness=0)
        self.cv.pack(fill="both", expand=True)
        self.objs, self.vars, self.hooks, self.timeline, self.print_q, self.logs = {}, {}, [], [], [], []
        self.keys = set()
        self.shake_end = 0.0
        self.shake_p = 0.0
        self.start_t = time.monotonic()
        self.rules = [[x.strip() for x in l.split("=", 1)] for l in rules_txt.splitlines() if "=" in l and not l.strip().startswith("#")]
        self.bind("<KeyPress>", lambda e: self.keys.add(e.keysym.lower()))
        self.bind("<KeyRelease>", lambda e: self.keys.discard(e.keysym.lower()))
        self.focus_force()
        for line in code.splitlines():
            self.schedule_line(line)
        self.tick()

    def calc(self, expr):
        clean = re.sub(r"[A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*", lambda m: str(self.vars.get(m.group(0), m.group(0))), str(expr))
        try: return float(eval(clean, {"__builtins__": None}, {}))
        except Exception: return 0.0

    def match_rule(self, line):
        for pat, desc in sorted(self.rules, key=lambda x: len(x[0]), reverse=True):
            rx = "^" + re.sub(r"\{(\w+)\}", lambda m: f"(?P<{m.group(1)}>[^\\s\\]]+)", re.escape(pat.strip()).replace(r"\{", "{").replace(r"\}", "}")).replace(r"\ ", r"\s+") + "$"
            try: m = re.match(rx, line.strip(), re.I)
            except Exception: continue
            if m:
                vals = m.groupdict(); res = desc
                for k, v in vals.items(): res = res.replace("{" + k + "}", v)
                return res, vals
        return None, {}

    def schedule_line(self, line):
        cl = line.split("#")[0].strip()
        if not cl or cl.startswith("//"): return
        m_ev = re.match(r"^pska\s+-([^-]+)-(?:\s+Seksha\s*\(\s*([^)]+)\s*\))?\s+top\s*top\s+(.+)$", cl, re.I)
        if m_ev:
            ev_c, d_s, act = m_ev.group(1).strip(), m_ev.group(2), m_ev.group(3).strip()
            self.hooks.append((ev_c, f"Seksha ({d_s}) {act}" if d_s else act)); return
        tokens = re.findall(r'"[^"]*"|\([^)]*\)|\S+', cl)
        cur_t, cur_cmd, i = 0.0, [], 0
        now_rel = time.monotonic() - self.start_t
        is_abs = cl.lower().startswith("seksha")
        if not is_abs: cur_t = max(0.0, now_rel)
        while i < len(tokens):
            tl = tokens[i].strip(".,;").lower()
            if tl in ("seksha", "dipaut"):
                if cur_cmd:
                    self.timeline.append([self.start_t + cur_t, " ".join(cur_cmd)])
                    cur_cmd = []
                dur = 1.0
                if i + 1 < len(tokens) and tokens[i + 1].startswith("("):
                    m = re.search(r"([0-9]+(?:[.,][0-9]+)?)", tokens[i + 1])
                    if m: dur = float(m.group(1).replace(",", ".")); i += 1
                cur_t = dur if tl == "seksha" else (cur_t + dur)
            else:
                cur_cmd.append(tokens[i])
            i += 1
        if cur_cmd:
            cmd_str = " ".join(cur_cmd)
            if cur_t <= 0.01 and not is_abs: self.run_line(cmd_str)
            else: self.timeline.append([self.start_t + cur_t, cmd_str])

    def fire_hooks(self, cmd):
        norm = " ".join(cmd.split()).lower()
        for ev_c, act_c in list(self.hooks):
            if " ".join(ev_c.split()).lower() in norm: self.schedule_line(act_c)

    def run_line(self, line):
        cl = line.split("#")[0].strip()
        if not cl: return
        m_ts = re.match(r"^Dip\s+(?:Dekped\s+)?tusa\s+([0-9.]+)\s*\(([0-9.]+)\)$", cl, re.I)
        if m_ts:
            self.shake_p = float(m_ts.group(1)); self.shake_end = time.monotonic() + float(m_ts.group(2)); return
        m_pr = re.match(r'^Ped\s+print\s+"([^"]*)"(?:\s+\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\])?$', cl, re.I)
        if m_pr:
            txt_p = m_pr.group(1)
            px = self.calc(m_pr.group(2)) if m_pr.group(2) else 20.0
            py = self.calc(m_pr.group(3)) if m_pr.group(3) else float(440 - len(self.print_q) * 22)
            pk = f"print_{int(time.monotonic()*100000)}_{len(self.print_q)}"
            self.print_q.append(pk)
            self.objs[pk] = {"x": px, "y": py, "w": 120, "h": 22, "vy": 0, "kind": "Print", "text": txt_p}
            self.fire_hooks(cl); return
        if re.match(r'^Pid\s+print', cl, re.I):
            if self.print_q: self.objs.pop(self.print_q.pop(0), None)
            self.fire_hooks(cl); return
        if cl.lower().startswith("ped tikbis"):
            parts = cl.split()
            val_s = parts[2] if len(parts) > 2 else "60"
            is_rev = val_s.endswith("-")
            dur = int(float(val_s.rstrip("-"))) if val_s.rstrip("-").replace(".","").isdigit() else 60
            m_xy = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", cl)
            tx = self.calc(m_xy.group(1)) if m_xy else 360.0
            ty = self.calc(m_xy.group(2)) if m_xy else 230.0
            seq = range(dur, -1, -1) if is_rev else range(0, dur + 1)
            tb = time.monotonic()
            for idx_s, v_s in enumerate(seq):
                self.timeline.append([tb + idx_s, f'Ped print "{v_s}" [{int(tx)} {int(ty)}]'])
                if idx_s < dur: self.timeline.append([tb + idx_s + 1.0, 'Pid print'])
            self.fire_hooks(cl); return
        desc, vals = self.match_rule(cl)
        if desc:
            dl = desc.lower()
            if ("окно" in dl or "мир" in dl) and "w" in vals and "h" in vals:
                w, h = int(self.calc(vals["w"])), int(self.calc(vals["h"]))
                self.geometry(f"{w}x{h}"); self.cv.config(width=w, height=h); return
            if "полоск" in dl and "hp" in vals:
                val = self.calc(vals["hp"])
                cur = self.objs.get("ChelHP", {"x": 250.0, "y": 150.0, "w": 120.0, "h": 16.0, "vy": 0.0, "kind": "HP"})
                if "x" in vals and "y" in vals: cur["x"], cur["y"] = self.calc(vals["x"]), self.calc(vals["y"])
                cur["hp"] = val; self.objs["ChelHP"] = cur; self.fire_hooks(cl); return
            if "челов" in dl or "игрок" in dl:
                x = self.calc(vals.get("x", 150)); y = self.calc(vals.get("y", 0))
                self.objs["chel"] = {"x": x, "y": y, "w": 24.0, "h": 54.0, "vy": 0.0, "kind": "Player"}
                self.fire_hooks(cl); return
            if "удалить" in dl and ("name" in vals or "target" in vals):
                t = vals.get("name", vals.get("target", ""))
                self.objs.pop(t, None); self.fire_hooks(cl); return
            if "вывести" in dl and "text" in vals:
                self.logs = (self.logs + [vals["text"].strip('"')])[-5:]; return

    def tick(self):
        if not self.winfo_exists(): return
        now = time.monotonic()
        due = [it for it in self.timeline if now >= it[0]]
        if due:
            self.timeline = [it for it in self.timeline if now < it[0]]
            for it in due: self.run_line(it[1])
        w = max(400, self.cv.winfo_width())
        h = max(300, self.cv.winfo_height())
        gy = h - 40
        for o in list(self.objs.values()):
            if o["kind"] == "Player":
                if "a" in self.keys or "left" in self.keys: o["x"] -= 4
                if "d" in self.keys or "right" in self.keys: o["x"] += 4
                if "space" in self.keys and o["vy"] == 0: o["vy"] = 12
                o["y"] += o["vy"]; o["vy"] -= 0.7
                if o["y"] <= 0: o["y"], o["vy"] = 0, 0
        self.cv.delete("all")
        ox = random.uniform(-self.shake_p, self.shake_p) if now < self.shake_end else 0
        oy = random.uniform(-self.shake_p, self.shake_p) if now < self.shake_end else 0
        self.cv.create_line(0, gy + oy, w, gy + oy, fill="#ffffff", width=2)
        for name, o in self.objs.items():
            sx = o["x"] + ox; sy = gy - o["y"] - o["h"] + oy
            if o["kind"] == "Player":
                cx = sx + 12
                self.cv.create_oval(cx - 5, sy, cx + 5, sy + 10, outline="#ffffff", width=2)
                self.cv.create_line(cx, sy + 10, cx, sy + 40, fill="#ffffff", width=2)
                self.cv.create_line(cx - 8, sy + 18, cx + 8, sy + 18, fill="#ffffff", width=2)
                self.cv.create_line(cx, sy + 40, cx - 6, sy + 54, fill="#ffffff", width=2)
                self.cv.create_line(cx, sy + 40, cx + 6, sy + 54, fill="#ffffff", width=2)
            elif o["kind"] == "HP":
                hp = max(0.0, min(100.0, o.get("hp", 100.0)))
                self.cv.create_rectangle(sx, sy, sx + 120, sy + 16, outline="#ffffff", width=1.5)
                self.cv.create_rectangle(sx + 2, sy + 2, sx + 2 + int(116 * (hp / 100.0)), sy + 14, fill="#ffffff", outline="")
            elif o["kind"] == "Print":
                self.cv.create_text(sx, sy + 10, text=o.get("text", ""), fill="#ffffff", font=("Consolas", 13), anchor="w")
        for i, msg in enumerate(self.logs):
            self.cv.create_text(16, 24 + i * 20, text=msg, fill="#ffffff", font=("Consolas", 12), anchor="w")
        self.after(16, self.tick)

root = tk.Tk()
root.title("PEKAP — ОБЛАЧНАЯ СТРОКА КОДА (ГОСПОДИН АНУНАК)")
root.geometry("880x560")
root.configure(bg="#000000")

tk.Label(root, text="СТРОКА И ПАНЕЛЬ КОДА PEKAP (ГОТОВЫЕ ПРАВИЛА ВШИТЫ):", bg="#000000", fg="#ffffff", font=("Consolas", 12, "bold")).pack(anchor="w", padx=12, pady=(10, 4))
code_txt = tk.Text(root, bg="#080808", fg="#ffffff", insertbackground="#ffffff", font=("Consolas", 13), relief="solid", bd=1)
code_txt.pack(fill="both", expand=True, padx=12, pady=6)
code_txt.insert("1.0", DEFAULT_CODE.strip() or "Pedmir 800 500\nPed Chel\nPed TikBis 10-")

btn_row = tk.Frame(root, bg="#000000")
btn_row.pack(fill="x", padx=12, pady=10)
tk.Button(btn_row, text="▶ ЗАПУСТИТЬ ОКОШКО МИРА PEKAP", bg="#ffffff", fg="#000000", font=("Consolas", 12, "bold"), relief="flat", padx=16, pady=8,
          command=lambda: PekapCloudWorld(root, code_txt.get("1.0", "end"), DEFAULT_RULES)).pack(side="left")
tk.Button(btn_row, text="Очистить", bg="#111111", fg="#ffffff", font=("Consolas", 11), relief="solid", bd=1, padx=12, pady=8,
          command=lambda: code_txt.delete("1.0", "end")).pack(side="right")

root.mainloop()
