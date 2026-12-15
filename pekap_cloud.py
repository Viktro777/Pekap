import tkinter as tk
import re, time, random, json

DEFAULT_CODE = """Pedmir 500 300
Ped pekstand zogl [0 0] ip 500 an 14
Ped chel [150 20]
Ped bis [260 200] jbou 0.9
Ped TikBis 300- [350 260]
Ped ChelHP H100P [250 150] dipaut (7) Pid ChelHP
Seksha (7) Ped ChelHp H80P [250 150]
pska -ChelHP H80P- top top Ped Chel 20
Seksha (10) Dip tusa 4 (5) dipaut (3) Dip Dekped tusa 4 (6)"""

DEFAULT_RULES = """Pedmir {w} {h} = создать окно шириной {w} и высотой {h}
Ped chel = создать игрока в [150 0]
Ped chel [{x} {y}] = создать игрока в [{x} {y}]
Ped Chel {n} = создать {n} игроков
Ped bis [{x} {y}] jbou {e} = создать упругий шарик в [{x} {y}] с отскоком {e}
Ped ChelHP H{hp}P [{x} {y}] = создать полоску здоровья с {hp} единицами здоровья в координатах [{x} {y}]
Ped ChelHP H{hp}P [{x} {y}] dipaut ({sec}) Pid {target} = Создание ChelHP со {hp} единицами здоровья по координатам [{x} {y}] и удаление {target} через ({sec}) секунд
Ped ChelHP H{hp}P [{x} {y}] dipaut ({sec}) Pid ChelHP = Создание ChelHP со {hp} единицами здоровья по координатам [{x} {y}] и удаление ChelHp через ({sec}) секунд
Ped ChelHP H{hp}P = создать полоску здоровья с {hp} единицами здоровья в координатах [250 150]
Dip ChelHP H{hp}P = изменить полоску здоровья на {hp} единиц
Pid {name} = удалить объект {name}
print {text} = вывести на экран {text}
Dip Dekped tusa {power} ({sec}) = тряска всего окна на экране мощностью {power} в течение ({sec}) секунд
Dip tusa {target} {power} ({sec}) = тряска объекта {target} мощностью {power} в течение ({sec}) секунд
Dip tusa {power} ({sec}) = тряска мира мощностью {power} в течение ({sec}) секунд
Ped TikBis {sec} [{x} {y}] = создать прямой секундомер от 0 до {sec} в координатах [{x} {y}]
Ped TikBis {sec}- [{x} {y}] = создать обратный отсчёт от {sec} до 0 в координатах [{x} {y}]
Tenbis = авторский настольный теннис руками (ладонями без ракеток) с подачей подбросом шарика bis и счётом Grow/1:Grow/2
jbou = коэффициент упругого отскока объекта (например jbou 0.9)
pereGrand = отцепить предмет из руки персонажа
~> = взаимодействие удара по объекту (например Chel perdia Drak ~> bis/1)
bis = игровой теннисный шарик / шар
peknuty = Действие: Воспроизвести звук (Sound)
gnaty = Действие: Двигать объект (Move)
pid = Действие: Удалить объект (Destroy)
print = Вывести текст в консоль (Print)
pekjump = Действие: Прыжок / Импульс (Jump)
pedmir = Мир: Создать игровое окно (Create Window)
cehcha = Предмет: Яблоко (Apple)
bulipacchua = Предмет: Банан (Banana)
tuped = Предмет: Вишня (Cherry)
pekstand = Объект: Платформа (Platform)
pedvera = Предмет: Груша (Pear)
pedrad = Предмет: Виноград (Grape)
glimka = Предмет: Персик (Peach)
poneltibya = Предмет: Голубика (Blueberry)
lekrol = Предмет: Манго (Mango)
Db'l = Предмет: Апельсин (Orange)
durak = Предмет: Кокос (Coconut)
chel = Персонаж: Игрок / Стикмен (Player)
tusa = Тряска камеры или отдельного объекта/текста (Shake)
lofa = Игра: Прибавить очки / здоровье (Add Stat)
Seksha = Действие: Ждать N секунд (Wait)
Ped = Действие: Создать объект (Spawn)
Dipaut = Действие: Пауза в цепочке (Chain Pause)
ChelHP = Интерфейс: Полоска здоровья (HP Bar)
Bomkl = Скорость движения / темп (Speed)
Pektik = Событие: При нажатии клавиши (On Key)
pska = Условие: ЕСЛИ (If)
toptop = Условие: ТО (Then)
zogl = Физика: Коллизия предмета (Collision)
nezogl = Физика: Убрать коллизию (Uncollide)
mta = Мир: Лимит объектов (Object Limit)
midipek = Объект: Музыкальная клавиатура / Пианино (Piano)
om = Звук: Нота До (Note Do)
Dip = Действие: Начать / запустить событие (Start Action)
pe = Звук: Нота Ми (Note Mi)
li = Звук: Нота Фа (Note Fa)
mo = Звук: Нота Соль (Note Sol)
tu = Звук: Нота Ля (Note La)
je = Звук: Нота Си (Note Si)
Skriped = Звук: Сыграть ноту (Note)
Reped = Логика: Повторить строку с первого Ped (Repeat Line)
Drakaw = Мир / Персонаж: Нарисовать своего персонажа (Custom Hero)
Dipant = Размер: подмена габаритов коробки
ip = Ширина: параметр ширины (ip=1600)
an = Высота: параметр высоты (an=700)
kojacha = Коробка: мелодия Ёлочка (пример)
Pekbatch = Объект: Вертикальная стенка (Wall)
KrolPec = Видеоредактор и запись экрана (Ped KrolPec)
Vamz = Оператор: Применить на все (Apply All)
TikBis = Таймер: Обратный отсчёт (Countdown)
kripped = Коробка: скример или картинка (Box)
Pkoaf = Объект: Фонарик за курсором (Flashlight)
sPektr = Стиль: Изменить цвет (Color)
Kk = Модификатор: В текущей строке (Line Scope)
Paslop = Слой: 2D-порядок отрисовки (Layer)
dt = Поворот: угол наклона объекта в градусах
Pachka = Контейнер кода: скрывает большой блок команд внутри ярлыка Ped Pachka
Hamal = Анимация: Плавное изменение размера до [ip an] и позиции
Pektin = Добавить / Прибавить (Add)
krolped = Фон / Живой ИИ: Умные анимированные вороны (AI Birds)
dipaut = Пауза в цепочке команд (Wait / Delay)
lysina = Закругление: параметр радиуса углов (Bevel)
RecPek = Медиа: Добавить картинку / видео (Add Media)
di = Звук: Нота Ре (Note Re)
Seksha = Ждать (N) перед появлением
20 = количество челов если пишеться после Chel
TikBis = добавляет таймер или обратный отсчет в игровое окно.
pekstand = платформа (горизонтальная)
Pid = удалить объект
an = высота
15 = если после dt то знаменует угол наклона
Dip = Начинает, запускает действие (процесс)
Pedmir = создает мир. обычно после него пишут размер мира например Pedmir 250 150
pska = Условие (Если)
dt = угол наклона
Ped = создать объект
Chel = Создает в Pedmir человечка
pekbatch = платформа (вертикальная)
[250 150] = координаты [X Y]
60 = таймер от 0 до 60 секунд
Dekped = тряска экрана Windows
60- = обратный отсчет от 60 до 0 секунд
H80P = Количество здоровья 80
4 = если пишеться после tusa то означает мощность с которой трясеться экран
ip = ширина
tusa = Тряска экрана или определенного обьекта (обьектов)
ChelHP = полоска здоровья
dipaut = временная пауза в строке
(5) = время действия эффекта
-ChelHP H80P- = Условие: если внутри -...- сработало, выполнить то что после top top
90 = если после an то обозначает какая высота
nezogl = отключает коллизию предмета (предмет становиться прозрачным)
[350 260] = в случае если Tikbis то это координаты гда будет таймер находиться в Pedmir
zogl = коллизия (предмет становиться непроходимым)
Dipant = размер чего либо. если пишеться Dipant 5 то значит 5 размер если просто Dipant то 1 размер
top top = условие (ТО) пишеться в связке с Pska (если)
H100P = значение здоровья
(7) = сколько секунд ждать. в случае если после dipaut"""

CUSTOM_SPRITES = {}

class PekapMiniWorld(tk.Toplevel):
    def __init__(self, master, code, rules_txt):
        super().__init__(master)
        self.title("PEKAP — МИР")
        self.geometry("640x400")
        self.configure(bg="#000000")
        self.cv = tk.Canvas(self, width=640, height=400, bg="#000000", highlightthickness=0)
        self.cv.pack(fill="both", expand=True)
        self.objs, self.vars, self.hooks, self.timeline, self.print_q, self.logs = {}, {}, [], [], [], []
        self.keys = set(); self.hold_binds = {}; self.key_binds = {}
        self.shake_end, self.shake_p, self.start_t = 0.0, 0.0, time.monotonic()
        self.rules = [[x.strip() for x in l.split("=", 1)] for l in rules_txt.splitlines() if "=" in l and not l.strip().startswith("#")]
        self.bind("<KeyPress>", lambda e: self.keys.add(self._norm_key(e)))
        self.bind("<KeyRelease>", lambda e: self.keys.discard(self._norm_key(e)))
        self.focus_force()
        for line in code.splitlines():
            self.schedule_line(line)
        self.tick()

    def _norm_key(self, e):
        k = e.keysym.lower()
        if k in ("control_l", "control_r", "control"): return "ctrl"
        if k in ("shift_l", "shift_r", "shift"): return "shift"
        if k in ("alt_l", "alt_r", "alt"): return "alt"
        if k in ("return", "kp_enter"): return "enter"
        ru = {"ф":"a","и":"b","с":"c","в":"d","у":"e","а":"f","п":"g","р":"h","ш":"i","о":"j","л":"k","д":"l","ь":"m","т":"n","щ":"o","з":"p","й":"q","к":"r","ы":"s","е":"t","г":"u","м":"v","ц":"w","ч":"x","н":"y","я":"z"}
        return ru.get(k, k)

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

    def spawn_chel(self, x=150.0, y=0.0):
        idx = sum(1 for k in self.objs if k.startswith("chel"))
        key = "chel" if "chel" not in self.objs else f"chel_{idx}_{int(time.monotonic()*1000)}"
        self.objs[key] = {"x": float(x), "y": float(y), "w": 36.0, "h": 58.0, "vy": 0.0, "kind": "Player", "bot": (idx > 0)}

    def run_line(self, line):
        cl = line.split("#")[0].strip()
        if not cl: return
        m_ts = re.match(r"^Dip\s+(?:Dekped\s+)?tusa\s+([0-9.]+)\s*\(([0-9.]+)\)$", cl, re.I)
        if m_ts:
            self.shake_p = float(m_ts.group(1)); self.shake_end = time.monotonic() + float(m_ts.group(2)); return
        m_pl = re.match(r"^Ped\s+(pekstand|pekbatch)(?:/\d+)?(.*)$", cl, re.I)
        if m_pl:
            kp = m_pl.group(1).lower()
            rest = m_pl.group(2)
            m_xy = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", rest)
            m_w = re.search(r"\bip\s+([0-9.]+)", rest, re.I)
            m_h = re.search(r"\ban\s+([0-9.]+)", rest, re.I)
            px = self.calc(m_xy.group(1)) if m_xy else 0.0
            py = self.calc(m_xy.group(2)) if m_xy else 0.0
            pw = float(m_w.group(1)) if m_w else (160.0 if kp == "pekstand" else 24.0)
            ph = float(m_h.group(1)) if m_h else (20.0 if kp == "pekstand" else 160.0)
            solid = ("nezogl" not in rest.lower())
            self.objs[f"plat_{len(self.objs)}_{int(time.monotonic()*1000)}"] = {"x": px, "y": py, "w": pw, "h": ph, "vy": 0.0, "solid": solid, "kind": "Platform"}
            self.fire_hooks(cl); return
        m_bis = re.match(r"^Ped\s+(bis(?:/\d+)?)(.*)$", cl, re.I)
        if m_bis:
            rest_b = m_bis.group(2)
            m_xy = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", rest_b)
            m_jb = re.search(r"\bjbou\s+([0-9.]+)", rest_b, re.I)
            bx = self.calc(m_xy.group(1)) if m_xy else 260.0
            by = self.calc(m_xy.group(2)) if m_xy else 180.0
            jb = float(m_jb.group(1)) if m_jb else 0.0
            bk = f"bis_{len(self.objs)}_{int(time.monotonic()*1000)}"
            self.objs[bk] = {"x": bx, "y": by, "w": 16.0, "h": 16.0, "vx": 0.0, "vy": 0.0, "jbou": jb, "kind": "Ball"}
            self.fire_hooks(cl); return
        m_pr = re.match(r'^Ped\s+print\s+"([^"]*)"(?:\s+\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\])?$', cl, re.I)
        if m_pr:
            txt_p = m_pr.group(1)
            px = self.calc(m_pr.group(2)) if m_pr.group(2) else 20.0
            py = self.calc(m_pr.group(3)) if m_pr.group(3) else float(340 - len(self.print_q) * 22)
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
            tx = self.calc(m_xy.group(1)) if m_xy else 240.0
            ty = self.calc(m_xy.group(2)) if m_xy else 150.0
            seq = range(dur, -1, -1) if is_rev else range(0, dur + 1)
            tb = time.monotonic()
            for idx_s, v_s in enumerate(seq):
                self.timeline.append([tb + idx_s, f'Ped print "{v_s}" [{int(tx)} {int(ty)}]'])
                if idx_s < dur: self.timeline.append([tb + idx_s + 1.0, 'Pid print'])
            self.fire_hooks(cl); return
        m_pk = list(re.finditer(r"\b(perdia|vpekrid|pekjump)(?:\s+([+-]?[0-9.]+))?\s+prepek\s*\(\s*([^)]+)\s*\)", cl, re.I))
        if m_pk and cl.lower().startswith("pektin"):
            for mb in m_pk:
                act_w = mb.group(1).lower()
                val_w = float(mb.group(2)) if mb.group(2) else (12.0 if act_w == "pekjump" else 4.0)
                k_nm = mb.group(3).strip().lower()
                if act_w == "perdia": self.hold_binds[k_nm] = ("move", abs(val_w))
                elif act_w == "vpekrid": self.hold_binds[k_nm] = ("move", -abs(val_w))
                elif act_w == "pekjump": self.key_binds[k_nm] = ("jump", abs(val_w) * 7.5 if abs(val_w) < 5 else abs(val_w))
            self.fire_hooks(cl); return
        m_ch_n = re.match(r"^Ped\s+chel\s+([0-9]+)$", cl, re.I)
        if m_ch_n:
            cnt = min(50, int(m_ch_n.group(1)))
            for k_i in range(cnt):
                self.spawn_chel(40.0 + (k_i * 22) % 420, 90.0 + (k_i // 18) * 50)
            self.fire_hooks(cl); return
        if re.match(r"^Ped\s+chel(?:\s+\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\])?$", cl, re.I):
            m_xy = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", cl)
            self.spawn_chel(self.calc(m_xy.group(1)) if m_xy else 150.0, self.calc(m_xy.group(2)) if m_xy else 0.0)
            self.fire_hooks(cl); return
        desc, vals = self.match_rule(cl)
        if desc:
            dl = desc.lower()
            if ("окно" in dl or "мир" in dl) and "w" in vals and "h" in vals:
                w, h = int(self.calc(vals["w"])), int(self.calc(vals["h"]))
                self.geometry(f"{w}x{h}"); self.cv.config(width=w, height=h); return
            if "полоск" in dl and "hp" in vals:
                val = self.calc(vals["hp"])
                cur = self.objs.get("ChelHP", {"x": 180.0, "y": 110.0, "w": 120.0, "h": 16.0, "vy": 0.0, "kind": "HP"})
                if "x" in vals and "y" in vals: cur["x"], cur["y"] = self.calc(vals["x"]), self.calc(vals["y"])
                cur["hp"] = val; self.objs["ChelHP"] = cur; self.fire_hooks(cl); return
            if "челов" in dl or "игрок" in dl:
                self.spawn_chel(self.calc(vals.get("x", 150)), self.calc(vals.get("y", 0)))
                self.fire_hooks(cl); return
            if "удалить" in dl and ("name" in vals or "target" in vals):
                t = vals.get("name", vals.get("target", ""))
                self.objs.pop(t, None); self.fire_hooks(cl); return
            if "вывести" in dl and "text" in vals:
                self.logs = (self.logs + [vals["text"].strip('"')])[-5:]; return

    def draw_custom_sprite(self, sx, sy, w, h, sp_name):
        sp = None
        for k, v in CUSTOM_SPRITES.items():
            if k.lower() == sp_name.lower() and v:
                sp = v; break
        if not sp: return False
        for seg in sp:
            if isinstance(seg, (list, tuple)) and len(seg) >= 4:
                self.cv.create_line(sx + (seg[0] / 100.0) * w, sy + (seg[1] / 100.0) * h,
                                    sx + (seg[2] / 100.0) * w, sy + (seg[3] / 100.0) * h, fill="#ffffff", width=2)
            elif isinstance(seg, dict) and "x1" in seg:
                self.cv.create_line(sx + (seg["x1"] / 100.0) * w, sy + (seg["y1"] / 100.0) * h,
                                    sx + (seg["x2"] / 100.0) * w, sy + (seg["y2"] / 100.0) * h, fill="#ffffff", width=2)
        return True

    def tick(self):
        if not self.winfo_exists(): return
        now = time.monotonic()
        due = [it for it in self.timeline if now >= it[0]]
        if due:
            self.timeline = [it for it in self.timeline if now < it[0]]
            for it in due: self.run_line(it[1])
        w = max(300, self.cv.winfo_width())
        h = max(200, self.cv.winfo_height())
        gy = h
        players = [o for o in self.objs.values() if o["kind"] == "Player"]
        for o in players:
            if not o.get("bot"):
                for k_act, (tp_b, val_b) in getattr(self, "hold_binds", {}).items():
                    if k_act in self.keys and tp_b == "move":
                        o["x"] += val_b
                for k_act, (tp_b, val_b) in getattr(self, "key_binds", {}).items():
                    if k_act in self.keys and tp_b == "jump" and o["vy"] == 0:
                        o["vy"] = val_b
            o["y"] += o["vy"]; o["vy"] -= 0.7
            if o["y"] < -400: o["y"], o["vy"] = -400, 0
            o["x"] = max(4.0, min(float(w - o["w"] - 4), o["x"]))
            for pl in [x for x in self.objs.values() if x.get("kind") == "Platform" and x.get("solid", True)]:
                if o["x"] + o["w"] > pl["x"] and o["x"] < pl["x"] + pl["w"]:
                    top_p = pl["y"] + pl["h"]
                    if o["vy"] <= 0 and top_p - 8 <= o["y"] <= top_p + 12:
                        o["y"], o["vy"] = top_p, 0.0
        for o in self.objs.values():
            if o.get("kind") == "Ball" and o.get("jbou", 0.0) > 0:
                jb = o["jbou"]
                o["x"] += o.get("vx", 0.0)
                o["y"] += o["vy"]; o["vy"] -= 0.65
                if o["y"] < -400: o["y"], o["vy"] = -400, 0
                for pl in [x for x in self.objs.values() if x.get("kind") == "Platform" and x.get("solid", True)]:
                    if o["x"] + o["w"] > pl["x"] and o["x"] < pl["x"] + pl["w"]:
                        top_p = pl["y"] + pl["h"]
                        if o["vy"] < 0 and top_p - 8 <= o["y"] <= top_p + 14:
                            o["y"] = top_p
                            o["vy"] = abs(o["vy"]) * jb if abs(o["vy"]) > 1.2 else 0.0
                if o["x"] <= 4.0 or o["x"] + o["w"] >= w - 4.0:
                    o["vx"] = -o.get("vx", 0.0) * jb
        for idx1 in range(len(players)):
            for idx2 in range(idx1 + 1, len(players)):
                a, b = players[idx1], players[idx2]
                if abs(a["y"] - b["y"]) < 44 and abs(a["x"] - b["x"]) < 24:
                    push = 1.5 if a["x"] <= b["x"] else -1.5
                    a["x"] -= push; b["x"] += push
        self.cv.delete("all")
        ox = random.uniform(-self.shake_p, self.shake_p) if now < self.shake_end else 0
        oy = random.uniform(-self.shake_p, self.shake_p) if now < self.shake_end else 0
        for name, o in self.objs.items():
            sx = o["x"] + ox; sy = gy - o["y"] - o["h"] + oy
            if o["kind"] == "Player":
                if not self.draw_custom_sprite(sx, sy, o["w"], o["h"], "Chel"):
                    cx = sx + o["w"] / 2
                    self.cv.create_oval(cx - 5, sy, cx + 5, sy + 10, outline="#ffffff", width=2)
                    self.cv.create_line(cx, sy + 10, cx, sy + 40, fill="#ffffff", width=2)
                    self.cv.create_line(cx - 8, sy + 18, cx + 8, sy + 18, fill="#ffffff", width=2)
                    self.cv.create_line(cx, sy + 40, cx - 6, sy + 54, fill="#ffffff", width=2)
                    self.cv.create_line(cx, sy + 40, cx + 6, sy + 54, fill="#ffffff", width=2)
            elif o["kind"] == "Platform":
                self.cv.create_rectangle(sx, sy, sx + o["w"], sy + o["h"], outline="#ffffff", fill="#111111", width=2)
            elif o["kind"] == "Ball":
                self.cv.create_oval(sx, sy, sx + o["w"], sy + o["h"], fill="#ffffff", outline="#ffffff")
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
root.title("PEKAP")
root.geometry("720x460")
root.configure(bg="#000000")

top_bar = tk.Frame(root, bg="#000000")
top_bar.pack(fill="x", padx=10, pady=(10, 4))
tk.Button(top_bar, text="\u25b6 \u0417\u0410\u041f\u0423\u0421\u0422\u0418\u0422\u042c \u041c\u0418\u0420", bg="#ffffff", fg="#000000", font=("Consolas", 11, "bold"), relief="flat", padx=14, pady=6,
          command=lambda: PekapMiniWorld(root, code_txt.get("1.0", "end"), DEFAULT_RULES)).pack(side="left")

def open_dict():
    w = tk.Toplevel(root); w.title("PEKAP \u2014 \u0421\u041b\u041e\u0412\u0410 \u0418 \u0421\u041e\u0417\u0412\u0415\u0417\u0414\u0418\u042f"); w.geometry("620x420"); w.configure(bg="#000")
    t = tk.Text(w, bg="#080808", fg="#fff", font=("Consolas", 11)); t.pack(fill="both", expand=True, padx=10, pady=10)
    t.insert("1.0", DEFAULT_RULES)

tk.Button(top_bar, text="\u0421\u041b\u041e\u0412\u0410 \u0418 \u0421\u041e\u0417\u0412\u0415\u0417\u0414\u0418\u042f", bg="#111111", fg="#ffffff", font=("Consolas", 11), relief="solid", bd=1, padx=12, pady=6,
          command=open_dict).pack(side="left", padx=8)
tk.Button(top_bar, text="\u041e\u0447\u0438\u0441\u0442\u0438\u0442\u044c", bg="#111111", fg="#ffffff", font=("Consolas", 11), relief="solid", bd=1, padx=10, pady=6,
          command=lambda: code_txt.delete("1.0", "end")).pack(side="right")

code_txt = tk.Text(root, bg="#080808", fg="#ffffff", insertbackground="#ffffff", font=("Consolas", 13), relief="solid", bd=1, undo=True, autoseparators=True, maxundo=-1)
code_txt.pack(fill="both", expand=True, padx=10, pady=(4, 10))
code_txt.insert("1.0", DEFAULT_CODE.strip())
code_txt.edit_reset()

root.mainloop()
