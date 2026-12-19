from PySide6.QtCore import qInstallMessageHandler
qInstallMessageHandler(lambda *a: None)
from PySide6.QtGui import QTextCursor
# ==============================================================================
# [ИНСТРУКЦИЯ ДЛЯ ЛЮБОГО ИИ / БОТА ПО ПРОЕКТУ PEKAP — ЧИТАТЬ ПЕРЕД ПРАВКАМИ!]
# 1. НИКОГДА не переписывай этот файл с нуля. Делай только точечные замены.
# 2. После ЛЮБОЙ правки кода обязательно проверяй синтаксис через ast.parse().
# 3. Главные классы:
#    - ThreadLinker: визуальный редактор ниточек (белые, оранжевые, синие нити).
#    - PekapWorld: игровой движок (schedule_line, run_line, tick, paintEvent).
#    - PekapBlackWhiteStudio: главное окно, отчёт понимаемости (update_report) и сейф.
# 4. Главные законы языка PEKAP:
#    - Регистр глаголов строгий: Ped (создать), Pid (удалить), Dip (действие).
#    - Слои: Paslop {N} (строго в фигурных скобках). Chel всегда на слое {100} поверх всех, если не задано ниже.
#    - Твёрдость: zogl (твёрдый), nezogl (прозрачный для прохождения, визуально не отличаются).
#    - Нумерация: pekstand/1, pekbatch/1, bis/1 (вплотную через слэш).
#    - Условия: pska -Событие- top top Действие_1 varysh Действие_2 (varysh = ИНАЧЕ, принадлежит только своему pska).
#    - Состояния клавиш: koja (зажата), kapa (отжата), prepek(КЛАВИША).
#    - Анимации: Hamal (цель параметры (секунды)).
#    - Картинки: kripek "путь" (для объектов и действий), Kropid Объект Chel Grand [X Y] (в руку).
# ==============================================================================
def _recolor_pm_swap_rb(pm, mode="to_red"):
    if pm is None or pm.isNull():
        return pm
    import numpy as np
    from PySide6.QtGui import QImage, QPixmap
    img = pm.toImage().convertToFormat(QImage.Format_RGBA8888)
    w, h = img.width(), img.height()
    ptr = img.bits()
    arr = np.frombuffer(ptr, dtype=np.uint8).reshape((h, w, 4)).copy()
    r, g, b, a = arr[:, :, 0].astype(np.int16), arr[:, :, 1].astype(np.int16), arr[:, :, 2].astype(np.int16), arr[:, :, 3]
    if mode == "to_red":
        m = (a > 10) & (b > r + 25) & (b > 70)
        arr[m, 0] = np.clip((b[m] * 96 + g[m] * 12) // 100, 0, 255)
        arr[m, 1] = np.clip((r[m] * 65 + g[m] * 35) // 100, 0, 255)
        arr[m, 2] = np.clip((r[m] * 65 + g[m] * 30) // 100, 0, 255)
    elif mode == "to_blue":
        m = (a > 10) & (r > b + 35) & (r > 90) & (g < 150)
        arr[m, 0] = np.clip((b[m] * 65 + g[m] * 30) // 100, 0, 255)
        arr[m, 1] = np.clip((g[m] * 85 + r[m] * 15) // 100, 0, 255)
        arr[m, 2] = np.clip((r[m] * 96 + g[m] * 12) // 100, 0, 255)
    qout = QImage(arr.data, w, h, w * 4, QImage.Format_RGBA8888).copy()
    return QPixmap.fromImage(qout)

def _pekap_key_name(key_code):
    from PySide6.QtCore import Qt
    from PySide6.QtGui import QKeySequence
    special = {
        Qt.Key_Shift: "Shift", Qt.Key_Control: "Ctrl", Qt.Key_Alt: "Alt",
        Qt.Key_Space: "Space", Qt.Key_Return: "Enter", Qt.Key_Enter: "Enter",
        Qt.Key_Tab: "Tab", Qt.Key_Escape: "Esc", Qt.Key_Backspace: "Backspace",
        Qt.Key_Up: "Up", Qt.Key_Down: "Down", Qt.Key_Left: "Left", Qt.Key_Right: "Right",
        Qt.Key_CapsLock: "CapsLock"
    }
    if key_code in special:
        return special[key_code]
    ru_map = {
        1060: "A", 1048: "B", 1057: "C", 1042: "D", 1059: "E", 1040: "F",
        1055: "G", 1056: "H", 1064: "I", 1054: "J", 1051: "K", 1044: "L",
        1068: "M", 1058: "N", 1065: "O", 1047: "P", 1049: "Q", 1050: "R",
        1067: "S", 1045: "T", 1043: "U", 1052: "V", 1062: "W", 1063: "X",
        1053: "Y", 1071: "Z"
    }
    if key_code in ru_map:
        return ru_map[key_code]
    s = QKeySequence(key_code).toString()
    return s if s else ""

import sys, os, json, re, random, copy, time, glob
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QTextEdit, QPushButton, QLabel, QDialog, QLineEdit, QInputDialog, QTabWidget
from PySide6.QtOpenGLWidgets import QOpenGLWidget
_GLOBAL_PM_CACHE = {}
def _resolve_pekap_photo(src):
    s = (src or "").strip().strip('"').strip("'")
    m_sh = re.match(r"^\[фото:\s*([^\]]+)\]$", s, re.I)
    if m_sh:
        fn = m_sh.group(1).strip()
        for fld in ("PEKAP_Real_Chel", "PEKAP_P2_Sprites", "PEKAP_Sprites_PNG", "PEKAP_Anim_Chel", ""):
            cand = os.path.join(r"D:\PEKAP", fld, fn) if fld else os.path.join(r"D:\PEKAP", fn)
            if os.path.exists(cand):
                return cand
    return s

def _fast_load_pm(path):
    path = _resolve_pekap_photo(path)
    if not path: return None
    k = os.path.normpath(path).lower()
    if k in _GLOBAL_PM_CACHE:
        return _GLOBAL_PM_CACHE[k]
    from PySide6.QtGui import QPixmap
    pm = QPixmap(path)
    if not pm.isNull():
        _GLOBAL_PM_CACHE[k] = pm
    return pm
from PySide6.QtCore import Qt, QTimer, QRectF, QPointF
from PySide6.QtGui import QPainter, QColor, QPen, QPainterPath, QRadialGradient

SAVE_STATE = r"D:\PEKAP\pekap_autosave.json"

DEFAULT_RULES = [
    ("Pedmir {w} {h}", "создает мир размером {w} на {h}"),
    ("Ped Chel", "если пишется после Ped то создает на карту человечка"),
    ("Ped Chel [{x} {y}]", "создает на карту человечка в координатах [{x} {y}]"),
    ("Ped Chel {n}", "Создает в Pedmir {n} человечков"),
    ("Ped ChelHP H{hp}P [{x} {y}] dipaut ({sec}) Pid {target}", "Создание ChelHP со H{hp}P по координатам [{x} {y}] и удаление {target} через ({sec}) секунд"),
    ("Ped ChelHP H{hp}P [{x} {y}]", "создать полоску здоровья со значением {hp} в координатах [{x} {y}]"),
    ("Ped ChelHP H{hp}P", "создать полоску здоровья со значением {hp}"),
    ("Dip ChelHP H{hp}P", "изменить полоску здоровья на {hp} единиц"),
    ("Pid {name}", "удалить объект {name}"),
    ("print {text}", "вывести на экран {text}"),("Dip Dekped tusa {power} ({sec})", "тряска всего окна на экране мощностью {power} в течение ({sec}) секунд"),("Dip tusa {target} {power} ({sec})", "тряска объекта {target} мощностью {power} в течение ({sec}) секунд"),("Dip tusa {power} ({sec})", "тряска мира мощностью {power} в течение ({sec}) секунд")]

class CherknutDialog(QDialog):
    def __init__(self, word, existing, on_done):
        super().__init__()
        self.setWindowTitle(f"Cherknut — Нарисуй: {word}")
        self.setFixedSize(300, 350)
        self.setStyleSheet("background:#000;color:#fff;font-family:Consolas,monospace")
        self.strokes = [list(s) for s in existing] if existing else []
        self.cur = []
        lay = QVBoxLayout(self)
        lay.addWidget(QLabel(f"Рисуй мышкой вид для «{word}»:"))
        self.pad = QWidget(); self.pad.setFixedSize(276, 260)
        self.pad.paintEvent = self._paint_pad
        self.pad.mousePressEvent = self._mp
        self.pad.mouseMoveEvent = self._mm
        self.pad.mouseReleaseEvent = self._mr
        lay.addWidget(self.pad)
        row = QHBoxLayout()
        b_clr = QPushButton("Очистить"); b_ok = QPushButton("Сохранить вид")
        b_clr.setStyleSheet("background:#fff;color:#000;font-weight:bold;padding:5px")
        b_ok.setStyleSheet("background:#0088ff;color:#fff;font-weight:bold;padding:5px")
        row.addWidget(b_clr); row.addWidget(b_ok); lay.addLayout(row)
        b_clr.clicked.connect(lambda: (self.strokes.clear(), self.pad.update()))
        b_ok.clicked.connect(lambda: (on_done(self.strokes), self.accept()))
    def _mp(self, e):
        if e.button() == Qt.LeftButton: self.cur = [(e.position().x(), e.position().y())]; self.strokes.append(self.cur); self.pad.update()
    def _mm(self, e):
        if self.cur: self.cur.append((e.position().x(), e.position().y())); self.pad.update()
    def _mr(self, e): self.cur = []
    def _paint_pad(self, e):
        p = QPainter(self.pad); p.fillRect(self.pad.rect(), QColor("#050505"))
        p.setPen(QPen(QColor("#ffffff"), 1)); p.drawRect(0, 0, self.pad.width()-1, self.pad.height()-1)
        p.setPen(QPen(QColor("#333333"), 1, Qt.DashLine)); p.drawLine(0, 220, 276, 220)
        p.setPen(QPen(QColor("#ffffff"), 3))
        for st in self.strokes:
            for i in range(1, len(st)): p.drawLine(QPointF(*st[i-1]), QPointF(*st[i]))
class ThreadLinker(QWidget):
    def __init__(self, on_link_created, on_save):
        super().__init__()
        self.on_link_created = on_link_created
        self.on_save = on_save
        self.zoom = 1.0
        self.pan = QPointF(0, 0)
        self.top_nodes, self.bot_nodes, self.links, self.seq_links = [], [], [], []
        self.drag_node = None
        self.drag_pan = None
        self.wire_from = None
        self.wire_orange = False; self.wire_blue = False
        self.wire_sticky = False
        self.mouse_world = QPointF(150, 120)
        self.hover_link = -1
        self.hover_seq = -1
        self.sel_node = None
        self.groups, self.word_memory, self._undo_stack, self.multi_sel = [], {}, [], []
        self.sel_box = None
        self.box_start = None
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.StrongFocus); self.setMouseTracking(True); self._hover_pos = QPointF(-999, -999)
        self._init_default_bots()

    def _init_default_bots(self):
        base = ["создать объект", "полоска здоровья", "значение здоровья", "координаты [X Y]", "удалить объект", "вывести текст", "ждать время", "временная пауза в строке", "сколько секунд ждать. в случае если после dipaut", "Cherknut", "Условие: писать строго в -...- и при срабатывании внутри выполнить действие после top top", "[SPAWN] создать объект {name} в [{x} {y}]", "[DELETE] удалить объект {name}", "[HP_SET] задать здоровье {hp} объекту {name}", "[HP_ADD] изменить здоровье на {hp} у {name}", "[MOVE] сдвинуть объект {name} на [{x} {y}]", "[SIZE] изменить размер {name} на {n}"]
        x = 20.0
        for t in base:
            self.bot_nodes.append({"text": t, "x": x, "y": 240.0})
            x += max(95.0, len(t) * 8.5 + 24.0)

    def set_code_line(self, line):
        toks = re.findall(r"-[^-]+-|\[[^\]]+\]|\([^)]+\)|\S+", line.strip())
        if not toks: return
        bx, by = self.mouse_world.x(), self.mouse_world.y()
        for idx, t in enumerate(toks):
            self.top_nodes.append({"text": t, "x": bx + idx * 85.0, "y": by})
        self.update()

    def add_target(self, text, after_idx=None):
        if not text: return
        if after_idx is not None and 0 <= after_idx < len(self.bot_nodes):
            ref = self.bot_nodes[after_idx]
            w = max(95.0, len(ref["text"]) * 8.5 + 24.0)
            node = {"text": text, "x": ref["x"] + w + 16.0, "y": ref["y"]}
            self.bot_nodes.insert(after_idx + 1, node)
            self.links = [(a, b + (1 if b > after_idx else 0)) for a, b in self.links]
        else:
            self.bot_nodes.append({"text": text, "x": self.mouse_world.x() - 45.0, "y": self.mouse_world.y() - 17.0})
        self.update(); self.on_save()

    def _mem_key(self, w):
        return w if w in ("Pid", "Ped", "Dip") else w.lower()

    def lookup_mem(self, w):
        if w.startswith("(") or w.startswith("["): return None
        mem = getattr(self, "word_memory", {})
        if w in ("Pid", "Ped", "Dip"): return mem.get(w)
        if w.lower() in ("pid", "ped", "dip"): return None
        for k, v in mem.items():
            if k not in ("Pid", "Ped", "Dip") and k.lower() == w.lower(): return v
        return None

    def _to_world(self, pos):
        return QPointF((pos.x() - self.pan.x()) / self.zoom, (pos.y() - self.pan.y()) / self.zoom)

    def _node_rect(self, n, is_top):
        w = max(65.0, len(n["text"]) * 9.5 + 24.0) if is_top else max(95.0, len(n["text"]) * 8.5 + 24.0)
        return QRectF(n["x"], n["y"], w, 34.0)

    def _line_dist(self, p, a, b):
        dx, dy = b.x() - a.x(), b.y() - a.y()
        if dx == 0 and dy == 0: return (p - a).manhattanLength()
        t = max(0.0, min(1.0, ((p.x() - a.x()) * dx + (p.y() - a.y()) * dy) / (dx * dx + dy * dy)))
        proj = QPointF(a.x() + t * dx, a.y() + t * dy)
        return ((p.x() - proj.x()) ** 2 + (p.y() - proj.y()) ** 2) ** 0.5

    def _push_undo(self):
        self._undo_stack.append(copy.deepcopy({"top": self.top_nodes, "bot": self.bot_nodes, "links": self.links, "seq": self.seq_links, "groups": self.groups, "mem": self.word_memory}))
        if len(self._undo_stack) > 40: self._undo_stack.pop(0)

    def keyPressEvent(self, e):
        self._last_kb_time = time.monotonic()
        self._mouse_only_start = 0.0
        for _mb_rst in getattr(self, "_mouse_idle_binds", []):
            _mb_rst["active"] = False
        if e.key() == Qt.Key_F9 or e.nativeScanCode() == 67:
            _lpk = getattr(self, "_last_pecpek_key", None) or next((k for k in reversed(list(self.objs.keys())) if self.objs[k].get("pkind") == "pecpek" or self.objs[k].get("tag") == "pecpek"), None)
            if _lpk and _lpk in self.objs:
                _po_c = self.objs[_lpk]
                _cx_p = int(round(_po_c["x"]))
                _cy_p = int(round(_po_c["y"]))
                _res_p = f"[{_cx_p} {_cy_p}]"
                QApplication.clipboard().setText(_res_p)
                self.logs = (self.logs + [f"F9 — Скопировано PecPek: {_res_p}"])[-3:]
                self.update()
            return
        if e.key() in (Qt.Key_K, 1051) or e.nativeScanCode() == 37:
            hb = getattr(self, "hover_blue", -1)
            hs = getattr(self, "hover_seq", -1)
            hl = getattr(self, "hover_link", -1)
            if (0 <= hb < len(getattr(self, "blue_links", []))) or (0 <= hs < len(self.seq_links)) or (0 <= hl < len(self.links)):
                pwd, ok = QInputDialog.getText(self, "Защита PEKAP", "Пароль для удаления нити:", QLineEdit.Password)
                if not ok or pwd.strip() != "70010071":
                    return
                self._push_undo()
                if 0 <= hb < len(getattr(self, "blue_links", [])):
                    self.blue_links.pop(hb); self.hover_blue = -1
                elif 0 <= hs < len(self.seq_links):
                    self.seq_links.pop(hs); self.hover_seq = -1
                elif 0 <= hl < len(self.links):
                    self.links.pop(hl); self.hover_link = -1
                self.update(); self.on_save(); return
        if (e.modifiers() & Qt.ControlModifier) and e.key() == Qt.Key_Z and getattr(self, "_undo_stack", None):
            st = self._undo_stack.pop()
            self.top_nodes, self.bot_nodes = st["top"], st["bot"]
            self.links, self.seq_links, self.groups, self.word_memory = st["links"], st["seq"], st["groups"], st["mem"]
            self.update(); self.on_save(); return
        if e.key() == Qt.Key_P and hasattr(self.window(), "base_panel"):
            self.window().base_panel.setVisible(not self.window().base_panel.isVisible()); return
        super().keyPressEvent(e)

    def wheelEvent(self, e):
        fac = 1.15 if e.angleDelta().y() > 0 else (1.0 / 1.15)
        old_z = self.zoom
        self.zoom = max(1e-6, min(12.0, self.zoom * fac))
        mp = e.position()
        self.pan = mp - (mp - self.pan) * (self.zoom / old_z)
        self.update()

    def _attach_kripek_dialog(self, word_node_idx=-1):
        if word_node_idx < 0 or word_node_idx >= len(self.top_nodes):
            bl_k = [bl[0] for bl in getattr(self, "blue_links", []) if not bl[2] and bl[1] < len(self.top_nodes) and "kripek" in self.top_nodes[bl[1]]["text"].lower()]
            if bl_k:
                word_node_idx = bl_k[-1]
            else:
                words_avail = [n["text"].strip() for n in self.top_nodes if n.get("text", "").strip().lower() not in ("ped", "kripek", "cherknut")]
                if not words_avail: return
                w_nm, ok_w = QInputDialog.getItem(self, "Синяя ниточка (kripek)", "Выбери слово для привязки фото:", words_avail, 0, False)
                if not ok_w or not w_nm: return
                word_node_idx = next((i for i, n in enumerate(self.top_nodes) if n["text"].strip() == w_nm), -1)
        w_nm = self.top_nodes[word_node_idx]["text"].strip()
        def_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pekbatch_vertical.png" if "batch" in w_nm.lower() else "pekstand_horizontal.png")
        url_p, ok_p = QInputDialog.getText(self, f"Фото для «{w_nm}»", f"Вставь ссылку на фото или путь к файлу для «{w_nm}»:", text=def_path)
        if ok_p and url_p.strip():
            if not hasattr(self, "photo_links"): self.photo_links = {}
            self.photo_links[w_nm] = url_p.strip()
            has_bl = any(bl[0] == word_node_idx and not bl[2] for bl in getattr(self, "blue_links", []))
            if not has_bl:
                k_i = next((i for i, n in enumerate(self.top_nodes) if n.get("text", "").strip().lower() == "kripek"), -1)
                if k_i != -1:
                    self.blue_links.append((word_node_idx, k_i, False))
            self.update()
            if hasattr(self.window(), "save_all"): self.window().save_all()
    def _edit_bot_node(self, j):
        if j < 0 or j >= len(self.bot_nodes):
            return
        old_txt = self.bot_nodes[j]["text"]
        new_txt, ok = QInputDialog.getText(self, "Редактировать описание команды", "Измени текст нижнего квадратика:", text=old_txt)
        if ok and new_txt.strip() and new_txt.strip() != old_txt:
            self._push_undo()
            nt = new_txt.strip()
            self.bot_nodes[j]["text"] = nt
            for ti, bi in self.links:
                if bi == j and ti < len(self.top_nodes):
                    self.word_memory[self._mem_key(self.top_nodes[ti]["text"])] = nt
            for k_m, v_m in list(self.word_memory.items()):
                if v_m == old_txt:
                    self.word_memory[k_m] = nt
            self.update()
            self.on_save()

    def mouseDoubleClickEvent(self, e):
        pos = e.position()
        if e.button() == Qt.LeftButton:
            wp = self._to_world(e.position())
            for idx, (ti, bi, is_b) in enumerate(getattr(self, "blue_links", [])):
                lst_t = self.bot_nodes if is_b else self.top_nodes
                if ti < len(self.top_nodes) and bi < len(lst_t):
                    r2 = self._node_rect(lst_t[bi], not is_b)
                    if QRectF(r2.right() + 10, r2.top() - 12, 64, 60).contains(wp):
                        w_txt = self.top_nodes[ti]["text"]
                        dlg = CherknutDialog(w_txt, self.custom_sprites.get(w_txt.lower()), lambda sts, k=w_txt.lower(): (self.custom_sprites.__setitem__(k, sts), self.on_save(), self.update()))
                        dlg.exec(); return
            for i, n in enumerate(self.top_nodes):
                if self._node_rect(n, True).contains(wp):
                    self.wire_from = i; self.wire_orange = True; self.wire_sticky = True; self.mouse_world = wp; self.update(); return
            for j, n in enumerate(self.bot_nodes):
                if self._node_rect(n, False).contains(wp):
                    self.add_target(n["text"], after_idx=j); return

    def mousePressEvent(self, e):
        wp = self._to_world(e.position())
        for idx, (ti, bi, is_b) in enumerate(getattr(self, "blue_links", [])):
            lst_t = self.bot_nodes if is_b else self.top_nodes
            if ti < len(self.top_nodes) and bi < len(lst_t):
                r2 = self._node_rect(lst_t[bi], not is_b)
                if not is_b and "kripek" in lst_t[bi]["text"].lower():
                    same_k = [k_i for k_i, (a_i, b_i, ib_i) in enumerate(getattr(self, "blue_links", [])) if not ib_i and b_i == bi]
                    row_off = same_k.index(idx) * 26 if idx in same_k else 0
                    if QRectF(r2.right() + 8, r2.center().y() - 11 + row_off, 22, 22).contains(wp):
                        self._attach_kripek_dialog(ti); return
                if QRectF(r2.right() + 76, r2.top() - 12, 22, 22).contains(wp):
                    w_txt = self.top_nodes[ti]["text"]
                    dlg = CherknutDialog(w_txt, self.custom_sprites.get(w_txt.lower()), lambda sts, k=w_txt.lower(): (self.custom_sprites.__setitem__(k, sts), self.on_save(), self.update()))
                    dlg.exec(); return
        if e.button() == Qt.MiddleButton:
            self.drag_pan = e.position() - self.pan; return
        if e.button() == Qt.RightButton:
            for i, n in enumerate(self.top_nodes):
                if self._node_rect(n, True).contains(wp):
                    if any(i in g["top"] for g in self.groups): return
                    if any(lk[0] == i for lk in self.links):
                        pwd, ok = QInputDialog.getText(self, "Защита PEKAP", "Пароль:", QLineEdit.Password)
                        if not ok or pwd.strip() != "70010071": return
                    self._push_undo()
                    _del_w = self.top_nodes[i]["text"].strip()
                    self.custom_sprites.pop(_del_w.lower(), None)
                    if hasattr(self, "photo_links"): self.photo_links.pop(_del_w, None)
                    self.blue_links = [(a - (1 if a > i else 0), b if is_b else b - (1 if b > i else 0), is_b) for a, b, is_b in getattr(self, "blue_links", []) if a != i and (is_b or b != i)]
                    self.top_nodes.pop(i)
                    self.links = [(a - (1 if a > i else 0), b) for a, b in self.links if a != i]
                    self.seq_links = [(a - (1 if a > i else 0), b - (1 if b > i else 0)) for a, b in self.seq_links if a != i and b != i]
                    self.groups = [{"name": g["name"], "top": [x - (1 if x > i else 0) for x in g["top"] if x != i], "bot": g["bot"], "sub_groups": g.get("sub_groups", [])} for g in self.groups]
                    self.sel_node = None; self.update(); self.on_save(); return
            for j, n in enumerate(self.bot_nodes):
                if self._node_rect(n, False).contains(wp):
                    if any(j in g["bot"] for g in self.groups): return
                    if any(lk[1] == j for lk in self.links):
                        pwd, ok = QInputDialog.getText(self, "Защита PEKAP", "Пароль:", QLineEdit.Password)
                        if not ok or pwd.strip() != "70010071": return
                    self._push_undo(); self.bot_nodes.pop(j)
                    self.links = [(a, b - (1 if b > j else 0)) for a, b in self.links if b != j]
                    self.groups = [{"name": g["name"], "top": g["top"], "bot": [x - (1 if x > j else 0) for x in g["bot"] if x != j], "sub_groups": g.get("sub_groups", [])} for g in self.groups]
                    self.update(); self.on_save(); return
        if e.button() == Qt.LeftButton:
            if e.modifiers() & Qt.ShiftModifier:
                for i, n in enumerate(self.top_nodes):
                    if self._node_rect(n, True).contains(wp):
                        self._push_undo()
                        clone = copy.deepcopy(n)
                        self.top_nodes.append(clone)
                        ni = len(self.top_nodes) - 1
                        self.sel_node = ("top", ni); self.multi_sel = []
                        self.drag_node = ("top", ni, wp)
                        self.update(); self.on_save(); return
                for j, n in enumerate(self.bot_nodes):
                    if self._node_rect(n, False).contains(wp):
                        self._push_undo()
                        clone = copy.deepcopy(n)
                        self.bot_nodes.append(clone)
                        nj = len(self.bot_nodes) - 1
                        self.sel_node = ("bot", nj); self.multi_sel = []
                        self.drag_node = ("bot", nj, wp)
                        self.update(); self.on_save(); return
            if (e.modifiers() & Qt.ControlModifier) and not getattr(self, "group_mode", False):
                for j, n in enumerate(self.bot_nodes):
                    if self._node_rect(n, False).contains(wp):
                        self._edit_bot_node(j); return
            if getattr(self, "group_mode", False) or (e.modifiers() & Qt.ControlModifier):
                self.box_start = wp; self.sel_box = QRectF(wp, wp); self.update(); return
            if self.wire_from is not None and self.wire_orange:
                if self.wire_sticky:
                    self.wire_sticky = False; return
                for j, n in enumerate(self.top_nodes):
                    if j != self.wire_from and self._node_rect(n, True).adjusted(-8, -8, 8, 8).contains(wp):
                        self._push_undo()
                        self.seq_links = [s for s in self.seq_links if not (s[0] == self.wire_from and s[1] == j)]
                        self.seq_links.append((self.wire_from, j)); break
                self.wire_from = None; self.wire_orange = False; self.wire_blue = False; self.wire_sticky = False; self.on_save(); self.update(); return
            for i, n in enumerate(self.top_nodes):
                r = self._node_rect(n, True)
                if (n.get("blue_pin") or any(self.top_nodes[a]["text"] == "Ped" and b == i for a, b in self.seq_links)) and (wp - QPointF(r.center().x(), r.top())).manhattanLength() <= 14.0:
                    self.wire_from = i; self.wire_orange = False; self.wire_blue = True; self.mouse_world = wp; self.update(); return
                if (wp - QPointF(r.center().x(), r.bottom())).manhattanLength() <= 14.0:
                    self.wire_from = i; self.wire_orange = False; self.wire_blue = False; self.mouse_world = wp; self.update(); return
                if r.contains(wp):
                    if ("top", i) not in self.multi_sel: self.multi_sel = []
                    self.sel_node = ("top", i); self.drag_node = ("top", i, wp); self.update(); return
            for j, n in enumerate(self.bot_nodes):
                r = self._node_rect(n, False)
                if r.contains(wp):
                    if ("bot", j) not in self.multi_sel: self.multi_sel = []
                    self.sel_node = ("bot", j); self.drag_node = ("bot", j, wp); self.update(); return
            self.drag_pan = e.position() - self.pan

    def mouseMoveEvent(self, e):
        wp = self._to_world(e.position()); self.mouse_world = wp
        if self.wire_from is not None: self.update()
        elif self.drag_node is not None:
            kind, idx, last_wp = self.drag_node
            dx, dy = wp.x() - last_wp.x(), wp.y() - last_wp.y()
            self.drag_node = (kind, idx, wp)
            targets = self.multi_sel if (kind, idx) in self.multi_sel else [(kind, idx)]
            for k, i_n in targets:
                lst = self.top_nodes if k == "top" else self.bot_nodes
                if i_n < len(lst):
                    lst[i_n]["x"] = round(lst[i_n]["x"] + dx, 1); lst[i_n]["y"] = round(lst[i_n]["y"] + dy, 1)
            self.update(); self.on_save()
        elif self.box_start is not None:
            self.sel_box = QRectF(self.box_start, wp).normalized(); self.update()
        elif self.drag_pan is not None:
            self.pan = e.position() - self.drag_pan; self.update()
        else:
            self.hover_link = -1; self.hover_seq = -1; self.hover_blue = -1
            for idx, (ti, bi, is_b) in enumerate(getattr(self, "blue_links", [])):
                lst = self.bot_nodes if is_b else self.top_nodes
                if ti < len(self.top_nodes) and bi < len(lst):
                    r1 = self._node_rect(self.top_nodes[ti], 1); r2 = self._node_rect(lst[bi], not is_b)
                    if self._line_dist(wp, QPointF(r1.center().x(), r1.top()), QPointF(r2.center().x(), r2.top() if is_b else r2.bottom())) <= 10.0:
                        self.hover_blue = idx; break
            for idx, (f_i, t_i) in enumerate(self.seq_links):
                if f_i < len(self.top_nodes) and t_i < len(self.top_nodes):
                    r1 = self._node_rect(self.top_nodes[f_i], True); r2 = self._node_rect(self.top_nodes[t_i], True)
                    if self._line_dist(wp, QPointF(r1.right(), r1.center().y()), QPointF(r2.left(), r2.center().y())) <= 10.0:
                        self.hover_seq = idx; break
            for idx, (ti, bi) in enumerate(self.links):
                if ti < len(self.top_nodes) and bi < len(self.bot_nodes):
                    r1 = self._node_rect(self.top_nodes[ti], True); r2 = self._node_rect(self.bot_nodes[bi], False)
                    if self._line_dist(wp, QPointF(r1.center().x(), r1.bottom()), QPointF(r2.center().x(), r2.top())) <= 10.0:
                        self.hover_link = idx; break
            self.update()

    def mouseReleaseEvent(self, e):
        wp = self._to_world(e.position())
        if self.wire_from is not None and self.wire_orange:
            if self.wire_sticky: self.wire_sticky = False; return
            for j, n in enumerate(self.top_nodes):
                if j != self.wire_from and self._node_rect(n, True).adjusted(-8, -8, 8, 8).contains(wp):
                    self._push_undo()
                    self.seq_links = [s for s in self.seq_links if not (s[0] == self.wire_from and s[1] == j)]
                    self.seq_links.append((self.wire_from, j)); break
            self.wire_from = None; self.wire_orange = False; self.wire_blue = False; self.on_save(); self.update(); return
        if self.wire_from is not None and getattr(self, "wire_blue", False):
            w_txt = self.top_nodes[self.wire_from]["text"]
            for j, n in enumerate(self.bot_nodes):
                if "cherknut" in n["text"].lower() and self._node_rect(n, False).adjusted(-10, -14, 10, 10).contains(wp):
                    self.blue_links = [bl for bl in getattr(self,'blue_links',[]) if bl[0] != self.wire_from]
                    self.blue_links.append((self.wire_from, j, True))
                    dlg = CherknutDialog(w_txt, self.custom_sprites.get(w_txt.lower()), lambda sts, k=w_txt.lower(): (self.custom_sprites.__setitem__(k, sts), self.on_save(), self.update()))
                    dlg.exec(); break
            for j, n in enumerate(self.top_nodes):
                if j != self.wire_from and "kripek" in n["text"].lower() and self._node_rect(n, True).adjusted(-10, -10, 10, 10).contains(wp):
                    self.blue_links = [bl for bl in getattr(self, "blue_links", []) if bl[0] != self.wire_from]
                    self.blue_links.append((self.wire_from, j, False))
                    w_i = self.wire_from
                    self.wire_from = None; self.wire_blue = False
                    self._attach_kripek_dialog(w_i)
                    self.on_save(); self.update(); return
                if j != self.wire_from and "cherknut" in n["text"].lower() and self._node_rect(n, True).adjusted(-10, -10, 10, 10).contains(wp):
                    self.blue_links = [bl for bl in getattr(self,'blue_links',[]) if bl[0] != self.wire_from]
                    self.blue_links.append((self.wire_from, j, False))
                    dlg = CherknutDialog(w_txt, self.custom_sprites.get(w_txt.lower()), lambda sts, k=w_txt.lower(): (self.custom_sprites.__setitem__(k, sts), self.on_save(), self.update()))
                    dlg.exec(); break
            self.wire_from = None; self.wire_blue = False; self.on_save(); self.update(); return
        if self.wire_from is not None:
            for j, n in enumerate(self.bot_nodes):
                if self._node_rect(n, False).adjusted(-8, -14, 8, 8).contains(wp):
                    self._push_undo()
                    self.links = [lk for lk in self.links if lk[0] != self.wire_from]
                    self.links.append((self.wire_from, j))
                    if self.wire_from < len(self.top_nodes) and j < len(self.bot_nodes):
                        self.word_memory[self._mem_key(self.top_nodes[self.wire_from]["text"])] = self.bot_nodes[j]["text"]
                    self.on_link_created(self.top_nodes, self.links, self.bot_nodes); self.on_save(); break
            self.wire_from = None; self.update()
        if self.drag_node is not None: self.drag_node = None; self.on_save()
        if self.box_start is not None:
            self.multi_sel = [("top", i) for i, n in enumerate(self.top_nodes) if self.sel_box.intersects(self._node_rect(n, True))] + [("bot", j) for j, n in enumerate(self.bot_nodes) if self.sel_box.intersects(self._node_rect(n, False))]
            self.box_start = None; self.sel_box = None; self.update()
        if self.drag_pan is not None: self.on_save()
        self.drag_pan = None

    def auto_capture_to_spheres(self):
        for g in self.groups:
            rects = [self._node_rect(self.top_nodes[i], True) for i in g.get("top", []) if i < len(self.top_nodes)] + [self._node_rect(self.bot_nodes[j], False) for j in g.get("bot", []) if j < len(self.bot_nodes)]
            if not rects: continue
            u = rects[0]
            for r in rects[1:]: u = u.united(r)
            rad = max(u.width(), u.height()) * 0.72 + 30
            ctr = u.center()
            for i, n in enumerate(self.top_nodes):
                if i not in g["top"] and (self._node_rect(n, True).center() - ctr).manhattanLength() <= rad * 1.15:
                    g["top"].append(i)
            for j, n in enumerate(self.bot_nodes):
                if j not in g["bot"] and (self._node_rect(n, False).center() - ctr).manhattanLength() <= rad * 1.15:
                    g["bot"].append(j)

    def paintEvent(self, e):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing, True); p.setRenderHint(QPainter.Antialiasing, self.zoom > 0.25)
        p.fillRect(self.rect(), QColor("#030303"))
        if not hasattr(self, "_stars"):
            self._stars = [(random.randint(-2000, 3000), random.randint(-2000, 3000), random.choice([1, 1, 2])) for _ in range(280)]
        p.setPen(Qt.NoPen)
        for sx, sy, sr in self._stars:
            p.setBrush(QColor(255, 255, 255, 190 if sr == 2 else 110))
            p.drawEllipse(QPointF(sx % max(1, self.width()), sy % max(1, self.height())), sr, sr)
        p.setBrush(Qt.NoBrush); p.setPen(QPen(QColor("#ffffff"), 1)); p.drawRect(0, 0, self.width() - 1, self.height() - 1)
        p.translate(self.pan); p.scale(self.zoom, self.zoom)
        for g in self.groups:
            all_b = set(g["bot"]) | {bi for ti, bi in self.links if ti in g["top"]}
            rects = [self._node_rect(self.top_nodes[i], True) for i in g["top"] if i < len(self.top_nodes)] + [self._node_rect(self.bot_nodes[j], False) for j in all_b if j < len(self.bot_nodes)]
            if rects:
                u = rects[0]
                for r in rects[1:]: u = u.united(r)
                u = u.adjusted(-22, -28, 22, 22)
                cx, cy = u.center().x(), u.center().y()
                rad = max(u.width(), u.height()) * 0.62
                p.save(); p.translate(cx, cy); s = rad / 14.0; p.scale(s, s); p.translate(18, -26)
                hand = QPainterPath(); hand.moveTo(-36, 4)
                hand.cubicTo(-62, 2, -96, -2, -98, 5); hand.cubicTo(-100, 12, -70, 14, -44, 15)
                hand.cubicTo(-74, 15, -104, 15, -106, 22); hand.cubicTo(-108, 29, -72, 30, -44, 30)
                hand.cubicTo(-72, 32, -100, 34, -100, 41); hand.cubicTo(-100, 48, -68, 47, -42, 46)
                hand.cubicTo(-62, 49, -84, 52, -84, 59); hand.cubicTo(-84, 65, -56, 62, -30, 59)
                hand.cubicTo(-4, 61, 18, 68, 42, 114); hand.lineTo(82, 88)
                hand.cubicTo(54, 44, 32, 16, 15, -6); hand.cubicTo(11, -14, 12, -26, 7, -33)
                hand.cubicTo(3, -38, -4, -37, -7, -31); hand.cubicTo(-9, -23, -8, -12, -16, -4); hand.cubicTo(-22, 2, -28, 4, -36, 4)
                p.setPen(QPen(QColor("#ffffff"), 1.3)); p.setBrush(QColor(15, 15, 15, 245)); p.drawPath(hand)
                p.restore(); p.save()
                p.setPen(QPen(QColor("#ffffff"), 2)); p.setBrush(QColor(255, 255, 255, 18)); p.drawEllipse(QPointF(cx, cy), rad, rad); p.restore()
                p.setPen(QPen(QColor("#ffffff"), 1)); p.drawText(QRectF(cx - rad * 0.78, cy - rad * 0.78, rad * 1.56, rad * 0.5), Qt.AlignHCenter | Qt.AlignTop | Qt.TextWordWrap, g["name"])
        if self.sel_box is not None:
            p.setPen(QPen(QColor("#ffffff"), 1, Qt.DashLine)); p.drawRect(self.sel_box)
        for idx, (f_i, t_i) in enumerate(self.seq_links):
            if f_i < len(self.top_nodes) and t_i < len(self.top_nodes):
                p.setPen(QPen(QColor("#ff8800"), 4 if idx == self.hover_seq else 2))
                r1 = self._node_rect(self.top_nodes[f_i], True); r2 = self._node_rect(self.top_nodes[t_i], True)
                p1 = QPointF(r1.right(), r1.center().y()); p2 = QPointF(r2.left(), r2.center().y())
                p.drawLine(p1, p2); p.drawEllipse(p1, 4, 4); p.drawEllipse(p2, 4, 4)
        for idx, (ti, bi) in enumerate(self.links):
            if ti < len(self.top_nodes) and bi < len(self.bot_nodes):
                p.setPen(QPen(QColor("#ffffff"), 4 if idx == self.hover_link else 2))
                r1 = self._node_rect(self.top_nodes[ti], True); r2 = self._node_rect(self.bot_nodes[bi], False)
                p1 = QPointF(r1.center().x(), r1.bottom()); p2 = QPointF(r2.center().x(), r2.top())
                p.drawLine(p1, p2); p.drawEllipse(p1, 4, 4); p.drawEllipse(p2, 4, 4)
        for idx, (ti, bi, is_b) in enumerate(getattr(self, "blue_links", [])):
            lst_t = self.bot_nodes if is_b else self.top_nodes
            if ti < len(self.top_nodes) and bi < len(lst_t):
                p.setPen(QPen(QColor("#0088ff"), 4 if getattr(self, "hover_blue", -1) == idx else 2))
                r1 = self._node_rect(self.top_nodes[ti], True); r2 = self._node_rect(lst_t[bi], not is_b)
                p1 = QPointF(r1.center().x(), r1.top()); p2 = QPointF(r2.center().x(), r2.top() if is_b else r2.bottom())
                p.drawLine(p1, p2); p.drawEllipse(p1, 4, 4); p.drawEllipse(p2, 4, 4)
                w_k = self.top_nodes[ti]["text"].strip().lower()
                if not is_b and bi < len(self.top_nodes) and "cherknut" in self.top_nodes[bi]["text"].lower() and w_k in getattr(self, "custom_sprites", {}):
                    px, py = r2.right() + 10, r2.top() - 12
                    p.setBrush(QColor("#050505")); p.setPen(QPen(QColor("#0088ff"), 1.5)); p.drawRect(QRectF(px, py, 64, 60)); p.setBrush(Qt.NoBrush)
                    p.save(); p.translate(px, py); p.scale(64.0/276.0, 60.0/260.0); p.setPen(QPen(QColor("#ffffff"), 3.0))
                    for st in self.custom_sprites[w_k]:
                        if len(st) > 1:
                            pth = QPainterPath(QPointF(st[0][0], st[0][1]))
                            for pt in st[1:]: pth.lineTo(QPointF(pt[0], pt[1]))
                            p.drawPath(pth)
                    p.restore()
                    p.setBrush(QColor("#0088ff")); p.setPen(Qt.NoPen); p.drawRect(QRectF(px + 66, py, 20, 20))
                    p.setPen(QPen(QColor("#ffffff"), 1.5)); p.drawText(QRectF(px + 66, py, 20, 20), Qt.AlignCenter, "✎"); p.setBrush(Qt.NoBrush)
                w_orig = self.top_nodes[ti]["text"].strip()
                if not is_b and bi < len(self.top_nodes) and "kripek" in self.top_nodes[bi]["text"].lower():
                    same_k = [k_i for k_i, (a_i, b_i, ib_i) in enumerate(getattr(self, "blue_links", [])) if not ib_i and b_i == bi]
                    row_off = same_k.index(idx) * 26 if idx in same_k else 0
                    bx_e, by_e = r2.right() + 8, r2.center().y() - 11 + row_off
                    p.setBrush(QColor("#0088ff")); p.setPen(Qt.NoPen)
                    p.drawRect(QRectF(bx_e, by_e, 22, 22))
                    p.setPen(QPen(QColor("#ffffff"), 1.5))
                    p.drawText(QRectF(bx_e, by_e, 22, 22), Qt.AlignCenter, "✎")
                    p.setBrush(Qt.NoBrush)
                    img_u = getattr(self, "photo_links", {}).get(w_orig) or getattr(self, "photo_links", {}).get(w_orig.lower(), "")
                    if img_u:
                        p.setPen(QPen(QColor("#93c5fd"), 1.2))
                        p.drawText(QPointF(bx_e + 30, by_e + 16), f"[{w_orig}]: {img_u}")
        if self.wire_from is not None and self.wire_from < len(self.top_nodes):
            r1 = self._node_rect(self.top_nodes[self.wire_from], True)
            p.setPen(QPen(QColor("#0088ff" if getattr(self, "wire_blue", False) else ("#ff8800" if self.wire_orange else "#ffffff")), 2, Qt.DashLine))
            p.drawLine(QPointF(r1.center().x(), r1.top() if getattr(self, "wire_blue", False) else r1.bottom()), self.mouse_world)
        for idx, n in enumerate(self.top_nodes):
            p.setPen(QPen(QColor("#ffffff"), 3 if (self.sel_node == ("top", idx) or ("top", idx) in self.multi_sel) else 1))
            r = self._node_rect(n, True); p.drawRect(r); p.drawText(r, Qt.AlignCenter, n["text"])
            is_spawn_obj = n.get("blue_pin") or any(self.top_nodes[a]["text"] == "Ped" and b == idx for a, b in self.seq_links) or any(ti == idx and "создат" in self.bot_nodes[bi]["text"].lower() for ti, bi in self.links if bi < len(self.bot_nodes))
            if is_spawn_obj:
                p.setBrush(QColor("#0088ff")); p.setPen(Qt.NoPen); p.drawEllipse(QPointF(r.center().x(), r.top()), 4, 4); p.setBrush(Qt.NoBrush); p.setPen(QPen(QColor("#ffffff"), 1))
            if n.get("force_pin") or n["text"].startswith("(") or n["text"].startswith("[") or (not self.lookup_mem(n["text"]) and not any(lk[0] == idx for lk in self.links)):
                p.setBrush(QColor("#ffffff")); p.drawEllipse(QPointF(r.center().x(), r.bottom()), 4, 4); p.setBrush(Qt.NoBrush)
        for idx, n in enumerate(self.bot_nodes):
            p.setPen(QPen(QColor("#ffffff"), 3 if (self.sel_node == ("bot", idx) or ("bot", idx) in self.multi_sel) else 1))
            r = self._node_rect(n, False); p.drawRect(r); p.drawText(r, Qt.AlignCenter, n["text"])

    @staticmethod
    def _pekap_key_name(key_code):
        from PySide6.QtCore import Qt
        from PySide6.QtGui import QKeySequence
        special = {
            Qt.Key_Shift: "Shift", Qt.Key_Control: "Ctrl", Qt.Key_Alt: "Alt",
            Qt.Key_Space: "Space", Qt.Key_Return: "Enter", Qt.Key_Enter: "Enter",
            Qt.Key_Tab: "Tab", Qt.Key_Escape: "Esc", Qt.Key_Backspace: "Backspace",
            Qt.Key_Up: "Up", Qt.Key_Down: "Down", Qt.Key_Left: "Left", Qt.Key_Right: "Right",
            Qt.Key_CapsLock: "CapsLock"
        }
        if key_code in special:
            return special[key_code]
        ru_map = {
            1060: "A", 1048: "B", 1057: "C", 1042: "D", 1059: "E", 1040: "F",
            1055: "G", 1056: "H", 1064: "I", 1054: "J", 1051: "K", 1044: "L",
            1068: "M", 1058: "N", 1065: "O", 1047: "P", 1049: "Q", 1050: "R",
            1067: "S", 1045: "T", 1043: "U", 1052: "V", 1062: "W", 1063: "X",
            1053: "Y", 1071: "Z"
        }
        if key_code in ru_map:
            return ru_map[key_code]
        s = QKeySequence(key_code).toString()
        return s if s else ""

class PekapAnimMedia:
    def __init__(self, path, loop=True):
        self.path = path
        self.loop = loop
        self.movie = None
        self.cap = None
        self.fps = 60.0
        self.last_t = time.monotonic()
        self.cur_pm = None
        ext = os.path.splitext(path)[1].lower()
        if ext == '.gif':
            from PySide6.QtGui import QMovie
            self.movie = QMovie(path)
            self.movie.setCacheMode(QMovie.CacheAll)
            self.movie.start()
        elif ext in ('.mp4', '.avi', '.mov', '.webm', '.mkv'):
            try:
                import cv2
                self.cap = cv2.VideoCapture(path)
                f = self.cap.get(cv2.CAP_PROP_FPS)
                if f and f > 1: self.fps = float(f)
            except Exception:
                self.cap = None
        self.step()

    def _clean_alpha(self, qimg):
        from PySide6.QtGui import QImage
        qimg = qimg.convertToFormat(QImage.Format_ARGB32)
        if not qimg.hasAlphaChannel():
            for yy in range(qimg.height()):
                for xx in range(qimg.width()):
                    cp = qimg.pixelColor(xx, yy)
                    if cp.red() < 28 and cp.green() < 28 and cp.blue() < 28:
                        cp.setAlpha(0)
                        qimg.setPixelColor(xx, yy, cp)
        return qimg

    def step(self):
        from PySide6.QtGui import QPixmap, QImage
        if self.movie is not None:
            pm = self.movie.currentPixmap()
            if not pm.isNull():
                self.cur_pm = pm
            return self.cur_pm
        if self.cap is not None:
            now = time.monotonic()
            if self.cur_pm is None or (now - self.last_t) >= (1.0 / self.fps):
                self.last_t = now
                ok, frame = self.cap.read()
                if not ok and self.loop:
                    import cv2
                    self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    ok, frame = self.cap.read()
                if ok and frame is not None:
                    import cv2
                    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    h, w, ch = rgb.shape
                    qimg = QImage(rgb.data, w, h, ch * w, QImage.Format_RGB888).copy()
                    self.cur_pm = QPixmap.fromImage(self._clean_alpha(qimg))
        return self.cur_pm

class PekapWorld(QWidget):
    def __init__(self, code, rules_list):
        super().__init__()
        self.setWindowTitle("PEKAP — ИГРОВОЙ МИР")
        self.setFixedSize(800, 500)
        self.setFocusPolicy(Qt.StrongFocus); self.setMouseTracking(True); self._hover_pos = QPointF(-999, -999)
        self.vars, self.objs, self.event_hooks, self.keys, self.logs, self.shake_t, self.shake_p, self.start_time, self.timeline, self.print_q = {}, {}, [], set(), [], 0, 0.0, time.monotonic(), [], []
        self._player_binds = {}; self.rules_list = rules_list; self.setFocusPolicy(Qt.StrongFocus); self.setFocus(); self.grand_items = {}; self.grand_offset = [0.0, 0.0]; self.grand_angle = 0.0; self.hamal_anims = []; self.action_pixmaps = {}; self.obj_pixmaps = {}; self.action_media = {}; self.obj_media = {}; self._p2_media = {}; self.drak_until = 0.0; pass; self._mouse_pos = None
        self.rooms = {}
        self.current_room = ""
        self._init_code_with_rooms(code)
        self.timer = QTimer(self); self.timer.timeout.connect(self.tick); self.timer.start(16)

    def _expand_macros(self, code_str):
        macros = {}
        clean_lines = []
        for ln in code_str.splitlines():
            s_ln = ln.strip()
            if s_ln.startswith("_") and "=" in s_ln:
                left_m, right_m = [x.strip() for x in s_ln.split("=", 1)]
                if left_m.startswith("_") and left_m.endswith("_") and len(left_m) > 2:
                    macros[left_m] = right_m
                    continue
            clean_lines.append(ln)
        res = "\n".join(clean_lines)
        for _ in range(5):
            changed = False
            for mk, mv in sorted(macros.items(), key=lambda x: len(x[0]), reverse=True):
                if mk in res:
                    res = res.replace(mk, mv)
                    changed = True
            if not changed:
                break
        # Разворачиваем многострочные циклы: Reped ... Reped N (или бесконечный Reped)
        out_rep = []
        in_blk = False
        blk_lines = []
        for l_r in res.splitlines():
            st_r = l_r.strip()
            if not in_blk and re.match(r"^Reped$", st_r, re.I):
                in_blk = True
                blk_lines = []
                continue
            if in_blk:
                m_end_r = re.match(r"^Reped(?:\s+(\d+))?$", st_r, re.I)
                if m_end_r:
                    in_blk = False
                    cnt_r = int(m_end_r.group(1)) if m_end_r.group(1) else 0
                    body_joined = " , ".join(x.strip() for x in blk_lines if x.strip())
                    if body_joined:
                        out_rep.append(f"{body_joined} Reped {cnt_r}" if cnt_r > 0 else f"{body_joined} Reped")
                    continue
                blk_lines.append(l_r)
                continue
            out_rep.append(l_r)
        if in_blk and blk_lines:
            out_rep.extend(blk_lines)
        return "\n".join(out_rep)

    def _init_code_with_rooms(self, code):
        code = self._expand_macros(code)
        self.rooms = {}
        global_lines = []
        cur_room = None
        cur_lines = []
        for ln in code.splitlines():
            m_rm = re.match(r"^\s*Psianuna\s*\(\s*([^)]+?)\s*\)(.*)$", ln.strip(), re.I)
            if m_rm:
                if cur_room is not None:
                    self.rooms[cur_room.lower()] = (cur_room, cur_lines)
                cur_room = m_rm.group(1).strip()
                cur_lines = []
                tail_cmd = m_rm.group(2).strip().lstrip("{").strip()
                if tail_cmd:
                    cur_lines.append(tail_cmd)
            elif cur_room is not None:
                if ln.strip() == "}":
                    continue
                cur_lines.append(ln)
            else:
                global_lines.append(ln)
        if cur_room is not None:
            self.rooms[cur_room.lower()] = (cur_room, cur_lines)
        for gl in global_lines:
            self.schedule_line(gl)
        if self.rooms:
            first_key = next(iter(self.rooms.keys()))
            self.enter_room(first_key)

    def enter_room(self, room_name):
        rk = room_name.strip().strip("()").strip().lower()
        if rk not in self.rooms:
            self.logs = (self.logs + [f"Комната ({room_name}) не найдена!"])[-3:]
            return
        orig_nm, r_lines = self.rooms[rk]
        self.current_room = orig_nm
        self.objs.clear()
        if hasattr(self, "obj_pixmaps"): self.obj_pixmaps.clear()
        if hasattr(self, "custom_sprites"): self.custom_sprites.clear()
        self.event_hooks.clear()
        if hasattr(self, "else_hooks"): self.else_hooks.clear()
        self.timeline.clear()
        self.hamal_anims.clear()
        self.print_q.clear()
        self.grand_items.clear()
        self._started_once = True
        self.start_time = time.monotonic()
        for rl in r_lines:
            self.schedule_line(rl)
        _t_now_r = time.monotonic()
        for _it_r in self.timeline:
            _it_r[0] = _t_now_r + float(_it_r[2])
        self.update()

    def calc(self, expr):
        def repl(m):
            tok = " ".join(m.group(0).split())
            if tok in self.vars:
                return str(self.vars[tok])
            if "." in tok:
                o, p = tok.split(".", 1)
                return str(self.objs.get(o, {}).get(p, 0))
            return str(self.vars.get(tok, tok))
        clean = re.sub(r"[A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_.]*(?:/\d+)?", repl, str(expr))
        try: return float(eval(clean, {"__builtins__": None}, {}))
        except Exception: return 0.0

    def match_user_rule(self, line):
        for pat, desc in sorted(self.rules_list, key=lambda x: len(x[0]), reverse=True):
            rx = "^" + re.sub(r"\{(\w+)\}", lambda m: f"(?P<{m.group(1)}>[^\\s\\]]+)", re.escape(pat.strip()).replace(r"\{", "{").replace(r"\}", "}")).replace(r"\ ", r"\s+") + "$"
            try:
                try: m = re.match(rx, line.strip(), re.I)
                except Exception: continue
            except Exception:
                continue
            if m:
                strict_ok = True
                for sw in ("Ped", "Pid", "Dip"):
                    if re.search(rf"(?<![A-Za-z]){sw}(?![A-Za-z])", pat) and not re.search(rf"(?<![A-Za-z]){sw}(?![A-Za-z])", line): strict_ok = False
                if strict_ok:
                    vals = m.groupdict(); res = desc
                    for k, v in vals.items(): res = res.replace("{" + k + "}", v)
                    return res, vals
        return None, {}


    def _autoload_anime_60fps(self, player_key):
        if player_key.lower() in ('chel_2', 'chel_3'): return
        anim_dir = os.path.join('D:' + os.sep, 'PEKAP', 'PEKAP_Anim_Chel')
        if not os.path.isdir(anim_dir):
            return
        is_p2 = (player_key.lower() in ('chel_1', 'chel_3'))
        pref = 'chel2_' if is_p2 else 'chel_'
        target_dict = self._p2_media if is_p2 else self.action_media
        for act_k in ('dipma', 'prisel', 'perdia', 'vpekrid', 'pekjump', 'prizem', 'drak'):
            for ext in ('.avi', '.gif'):
                fp = os.path.join(anim_dir, pref + act_k + ext)
                if os.path.exists(fp):
                    target_dict[act_k] = PekapAnimMedia(fp, loop=(act_k != 'drak'))
                    break

    def _apply_jbou_str(self, obj, raw_jb):
        s_jb = self._eval_lovilof(str(raw_jb).strip())
        cur_x, cur_y = float(obj.get("x", 0.0)), float(obj.get("y", 0.0))
        brackets = re.findall(r"\[ *([^\]]+?) *\]", s_jb)
        if brackets:
            tx_j = None
            ty_j = None
            is_only_ip_cap = True
            for br in brackets:
                parts_xy = [x for x in re.split(r" +", br.strip()) if x]
                if len(parts_xy) >= 2:
                    rx_s, ry_s = parts_xy[0].lower(), parts_xy[1].lower()
                    if rx_s != "ip":
                        tx_j = float(rx_s)
                        is_only_ip_cap = False
                    if ry_s != "an":
                        ty_j = float(ry_s)
            if tx_j is None: tx_j = cur_x
            if ty_j is None: ty_j = max(cur_y + 180.0, 380.0)
            if is_only_ip_cap and len(brackets) == 1:
                obj["_phys_on"] = True
                obj["jbou"] = 1.0
                obj["_jbou_target_y"] = ty_j
                return
            obj["_phys_on"] = True
            obj["hold_pos"] = False
            if float(obj.get("jbou", 0.0)) <= 0.0:
                obj["jbou"] = 0.85
            obj.pop("_jbou_target_y", None)
            g_acc = 0.65
            if ty_j > cur_y + 4.0:
                vy_need = min(38.0, (2.0 * g_acc * (ty_j - cur_y)) ** 0.5)
                t_frames = max(8.0, vy_need / g_acc)
            else:
                vy_need = 4.0
                t_frames = max(12.0, ((2.0 * max(10.0, cur_y - ty_j)) / g_acc) ** 0.5)
            obj["vy"] = vy_need
            obj["vx"] = max(-32.0, min(32.0, (tx_j - cur_x) / t_frames))
            return
        if s_jb.startswith("-"):
            obj["_phys_on"] = False
            obj["jbou"] = 0.0
            obj.pop("_jbou_target_y", None)
        else:
            obj["_phys_on"] = True
            obj["jbou"] = float(s_jb)
            obj.pop("_jbou_target_y", None)

    def _sync_grand_coords(self):
        for _ok_g, _ob_g in list(self.objs.items()):
            _own = _ob_g.get("_grand_owner")
            if _own and _own in self.objs:
                _pl_g = self.objs[_own]
                _dh_g = -1.0 if _pl_g.get("_last_dir", getattr(self, "_last_move_key", "d") if _own == "chel" else "a") == "a" else 1.0
                _px_g = (0.14 if _pl_g.get("crouching") else (0.10 if _pl_g.get("_in_air") else 0.04)) * _dh_g
                _py_g = 0.76 if _pl_g.get("crouching") else (0.58 if _pl_g.get("_in_air") else 0.67)
                _ox_g = float(_ob_g.get("_grand_ox", 0.0))
                _oy_g = float(_ob_g.get("_grand_oy", 0.0))
                _gw_i, _gh_i = float(_ob_g.get("w", 20.0)), float(_ob_g.get("h", 20.0))
                _cx_i = _pl_g["x"] + _pl_g["w"] * (0.5 + _px_g) + _ox_g * _dh_g
                _cy_i = _pl_g["y"] + _pl_g["h"] * (1.0 - _py_g) - _oy_g
                _ob_g["x"] = _cx_i - _gw_i * 0.5
                _ob_g["y"] = _cy_i - _gh_i * 0.5
    def _eval_lovilof(self, txt):
        if "lovilof" not in txt.lower():
            return txt
        def _pick_tok(tok):
            tl = tok.strip().lower()
            if "^" in tl:
                parts_c = [v.strip() for v in tl.split("^") if v.strip()]
                tl = random.choice(parts_c)
            if "->" in tl:
                a, b = [float(v.strip()) for v in tl.split("->", 1)]
                val = random.uniform(min(a, b), max(a, b))
                return str(int(round(val)))
            return tl
        def _rep_br(m):
            inner = m.group(1).strip()
            if inner.lower().startswith("ip "):
                return "[ip " + _pick_tok(inner[3:]) + "]"
            if inner.lower().endswith(" an"):
                return "[" + _pick_tok(inner[:-3]) + " an]"
            toks = [x for x in re.split(r" +", inner) if x]
            return "[" + " ".join(_pick_tok(t) for t in toks) + "]"
        res = re.sub(r"Lovilof *\[ *([^\]]+?) *\]", _rep_br, txt, flags=re.I)
        res = re.sub(r"Lovilof +(#[0-9A-Fa-f]{3,8}(?: *\^ *#[0-9A-Fa-f]{3,8})+)", lambda m: random.choice([x.strip() for x in m.group(1).split("^") if x.strip()]), res, flags=re.I)
        res = re.sub(r"Lovilof +(-?[0-9.]+(?: *\^ *-?[0-9.]+)+|-?[0-9.]+ *-> *-?[0-9.]+)", lambda m: _pick_tok(m.group(1)), res, flags=re.I)
        return res

    def _handle_reped_line(self, line):
        s = line.strip()
        if not s or s.startswith("//") or s.lower().startswith("pska"):
            return False
        m_tail = re.search(r"\bReped(?:\s+(\d+))?\s*$", s, re.I)
        if not m_tail:
            return False
        # Если в строке только одно слово "Reped" без тела — не цикл
        if m_tail.start() == 0:
            return False
        cnt = int(m_tail.group(1)) if m_tail.group(1) is not None else -1  # -1 = бесконечный цикл
        before = s[:m_tail.start()].strip()
        prefix = ""
        m_open = re.search(r"\bReped\b", before, re.I)
        if m_open:
            prefix = before[:m_open.start()].strip()
            body = before[m_open.end():].strip()
        else:
            m_ped = re.search(r"\bPed\b", before)
            if m_ped:
                prefix = before[:m_ped.start()].strip()
                body = before[m_ped.start():].strip()
            else:
                body = before
        if not body:
            return False
        if prefix:
            self.schedule_line(prefix)

        # Вычисляем длительность одной итерации цикла (сумма dipaut / Seksha внутри body, минимум 0.05 сек)
        step_dur = 0.0
        for m_d in re.finditer(r"\b(?:dipaut|seksha)\s*\(\s*([0-9]+(?:[.,][0-9]+)?)\s*\)", body, re.I):
            step_dur += float(m_d.group(1).replace(",", "."))
        if step_dur <= 0.01:
            step_dur = 0.15

        # Очищаем хвостовой dipaut из самого тела итерации, чтобы не плодить пустые паузы
        body_clean = re.sub(r"\s*\b(?:dipaut|seksha)\s*\(\s*[0-9]+(?:[.,][0-9]+)?\s*\)\s*$", "", body, flags=re.I).strip()
        if not body_clean:
            return True

        if cnt > 0:
            now_t = time.monotonic()
            for it_i in range(cnt):
                delay_i = it_i * step_dur
                if delay_i <= 0.001:
                    self.schedule_line(body_clean)
                else:
                    self.timeline.append([now_t + delay_i, body_clean, delay_i])
        else:
            # Бесконечный цикл Reped (планируем следующий виток через step_dur)
            self.schedule_line(body_clean)
            self.timeline.append([time.monotonic() + step_dur, f"{body_clean} dipaut ({step_dur}) Reped", step_dur])
        return True

    def schedule_line(self, line):
        if self._handle_reped_line(line):
            return
        if not line.lstrip().lower().startswith("pska"):
            line = self._eval_lovilof(line)
        if "rched" in line.lower() and not line.lower().strip().startswith("pska"):
            _m_rc_num = re.search(r"RChed *([0-9.]+)", line, re.I)
            if _m_rc_num:
                _rv0 = float(_m_rc_num.group(1))
                self._pending_rched = 0 if _rv0 <= 0 else (max(8, int(_rv0 * 45)) if _rv0 < 3.0 else int(_rv0))
                _tail_after_rc = line[_m_rc_num.end():].lstrip()
                _in_rc = ""
                if _tail_after_rc.startswith("(") and ")" in _tail_after_rc:
                    _in_rc = _tail_after_rc[1:_tail_after_rc.find(")")]
                _m_sp_in = re.search(r"Speklo *([0-9.]+)", _in_rc, re.I)
                self._pending_rched_alpha = max(0.05, min(1.0, float(_m_sp_in.group(1)) / 100.0)) if _m_sp_in else 0.85
                _m_cl_in = re.search(r"sPektr *(#[0-9A-Fa-f]{3,8})", _in_rc, re.I)
                self._pending_rched_col = _m_cl_in.group(1).strip() if _m_cl_in else ""
                _m_im_in = re.search(r"(?:kripek|kriped) *: *\"([^\"]+)\"|(?:kripek|kriped) *\"([^\"]+)\"", _in_rc, re.I)
                self._pending_rched_img = (_m_im_in.group(1) or _m_im_in.group(2) or "").strip() if _m_im_in else ""
        _mp_s = re.search(r"\bPaslop\s*[\{\(]?\s*(-?[0-9]+)\s*[\}\)]?", line, re.I)
        self._sched_paslop = int(_mp_s.group(1)) if _mp_s else None
        _m_tag = re.search(r"\b((?:pekstand|pekbatch|bis|chel)/\d+)\b", line, re.I)
        if _m_tag: self._cur_obj_tag = _m_tag.group(1).lower()
        cl = re.sub(r"#(?!([0-9A-Fa-f]{3}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})\b).*$", "", line).strip() if ("peregrand" in line.lower() or "hamal" in line.lower() or "pektin" in line.lower() or "magpedy" in line.lower() or "pska" in line.lower() or "kropid" in line.lower() or "kripek" in line.lower() or "magpedy" in line.lower() or "bis/" in line.lower() or "recpek" in line.lower() or "recpek/" in line.lower() or "pecpek/" in line.lower() or "pid " in line.lower() or "chel_" in line.lower()) else re.sub(r"#(?!([0-9A-Fa-f]{3}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})\b).*$", "", line).strip()
        cl = re.sub(r"(RChed *[0-9.]+) *\([^)]*\)", r"\1", cl, flags=re.I)
        if not cl or cl.startswith("//"): return
        if "rched" in line.lower() and not line.lower().strip().startswith("pska"):
            _m_rc_g = re.search(r"RChed *([0-9.]+)", line, re.I)
            if _m_rc_g:
                _rv_g = float(_m_rc_g.group(1))
                self._pending_rched = 0 if _rv_g <= 0 else (max(6, int(_rv_g * 40)) if _rv_g < 3.0 else int(_rv_g))
                _m_rimg_g = re.search(r"RChed *[0-9.]+ *(?:kripek|kriped) *: *\"([^\"]+)\"|RChed *[0-9.]+ *(?:kripek|kriped) *\"([^\"]+)\"", line, re.I)
                self._pending_rched_img = (_m_rimg_g.group(1) or _m_rimg_g.group(2) or "").strip() if _m_rimg_g else ""
                _m_rcol_g = re.search(r"RChed *[0-9.]+[^\n]*?sPektr *(#[0-9A-Fa-f]{3,8})", line, re.I)
                self._pending_rched_col = _m_rcol_g.group(1).strip() if _m_rcol_g else ""
        if "speklo" in cl.lower() and re.match(r"^(?:Ped\s+)?(bis(?:/\d+)?)", cl, re.I):
            _tg_sb = re.match(r"^(?:Ped\s+)?(bis(?:/\d+)?)", cl, re.I).group(1).lower()
            _vl_sb = re.search(r"speklo *([0-9.]+)", cl, re.I)
            if _vl_sb:
                if not hasattr(self, "_tag_alphas"): self._tag_alphas = {}
                self._tag_alphas[_tg_sb] = max(0.0, min(1.0, float(_vl_sb.group(1)) / 100.0))
        if re.match(r"^(?:(?:Dip|Pid)\s+)?P(?:id|ed)mir$", cl, re.I):
            self.close()
            return
        m_go_rm = re.match(r"^(?:Dip\s+)?Psianuna\s*\(\s*([^)]+?)\s*\)$", cl, re.I)
        if m_go_rm:
            self.enter_room(m_go_rm.group(1))
            return
        pass
        if cl.startswith("Ped ") and re.search(r"\s+Dip\b[\s\S]*?\bHamal\b", cl, re.I) and "pska " not in cl.lower() and "dipaut" not in cl.lower() and "seksha" not in cl.lower():
            _m_split = re.search(r"\s+(Dip\b[\s\S]*?\bHamal\b.*)$", cl, re.I)
            if _m_split:
                _ped_part = cl[:_m_split.start()].strip()
                _m_tail_rc = re.search(r"(RChed *[0-9.]+(?: *(?:kripek|kriped) *: *\"[^\"]+\"| *(?:kripek|kriped) *\"[^\"]+\")?)", cl, re.I)
                if _m_tail_rc: _ped_part = _ped_part + " " + _m_tail_rc.group(1)
                _ham_part = _m_split.group(1).strip()
                _m_t_sp = re.search(r"\b((?:bis|pekstand|pekbatch)/\d+)\b", _ped_part, re.I)
                self.run_line(_ped_part)
                if _m_t_sp and self.objs:
                    list(self.objs.values())[-1]["tag"] = _m_t_sp.group(1).lower()
                    list(self.objs.values())[-1]["_strict_tag"] = _m_t_sp.group(1).lower()
                if self.objs:
                    _last_o = list(self.objs.values())[-1]
                    _bt = _last_o.get("tag", "").lower()
                    if _bt:
                        pass
                        pass
                self.schedule_line(_ham_part)
                return
        m_ham = re.search(r"(?:\bDip\b[\s\S]*?)?Hamal\s*\(([^()]*\([^()]*\)[^()]*)\)", cl, re.I)
        if m_ham and "pska " not in cl.lower() and "dipaut" not in cl.lower():
            inner_h = m_ham.group(1).strip()
            cl_rest_h = (cl[:m_ham.start()] + " " + cl[m_ham.end():]).strip()
            if cl_rest_h:
                cl_rest_h = re.sub(r"\bDip\s*$", "", cl_rest_h, flags=re.I).strip()
                _tw_s = inner_h.split()[0].lower() if inner_h else ""
                if "/" in _tw_s: self._cur_obj_tag = _tw_s
                if cl_rest_h: self.run_line(cl_rest_h)
                if "/" in _tw_s and self.objs:
                    list(self.objs.values())[-1]["tag"] = _tw_s
            m_dur_h = re.search(r"\(([0-9]+(?:[.,][0-9]+)?)\)\s*$", inner_h)
            dur_s = float(m_dur_h.group(1).replace(",", ".")) if m_dur_h else 2.0
            body_h = inner_h[:m_dur_h.start()].strip() if m_dur_h else inner_h
            if not hasattr(self, "hamal_anims"): self.hamal_anims = []
            now_h = time.monotonic()
            m_hstep = re.search(r"\b(perdia|vpekrid)\s+([0-9.]+)", body_h, re.I)
            if m_hstep and "chel" in self.objs:
                pl_h = self.objs["chel"]
                dir_s = 1.0 if m_hstep.group(1).lower() == "perdia" else -1.0
                dist_s = float(m_hstep.group(2))
                frames_s = max(4.0, dur_s * 60.0)
                pl_h["vx"] = dir_s * (dist_s / frames_s) * 2.2
                pl_h["_slide_decay"] = 0.89 if dur_s <= 0.5 else 0.94
                return
            m_hbmk = re.search(r"Bomkl\s+([0-9.]+)", body_h, re.I)
            if m_hbmk:
                st_v = float(self.vars.get("Bomkl", 5.0))
                en_v = float(m_hbmk.group(1))
                self.vars["Bomkl"] = st_v
                self.hamal_anims = [h for h in self.hamal_anims if h.get("kind") != "bomkl"]
                self.hamal_anims.append({"kind": "bomkl", "t0": now_h, "dur": max(0.05, dur_s), "v0": st_v, "v1": en_v})
                _m_jb = re.search(r"\bjbou\s+([+-]?[0-9.]+)", cl, re.I)
                if _m_jb and self.objs:
                    list(self.objs.values())[-1]["jbou"] = float(_m_jb.group(1))
                _m_psl = re.search(r"\bPaslop\s*[\{\(]?\s*([+-]?\d+)\s*[\}\)?]?", line, re.I)
                if _m_psl and self.objs:
                    list(self.objs.values())[-1]["paslop"] = int(_m_psl.group(1))
                self.fire_hooks(cl); return
            m_hkrowa = re.match(r"^(\S+)\s+krowa\s+\[\s*(-?[0-9.]+)\s+(-?[0-9.]+)\s*\]$", body_h, re.I)
            if m_hkrowa:
                _t_hk = m_hkrowa.group(1).strip().lower()
                _dx1_k, _dy1_k = float(m_hkrowa.group(2)), float(m_hkrowa.group(3))
                for _ok_hk, _ob_hk in self.objs.items():
                    if _ob_hk.get("tag", "").lower() == _t_hk or ("/" not in _t_hk and _t_hk in _ok_hk.lower()):
                        _ob_hk["_krowa_on"] = True
                        self.hamal_anims = [h for h in self.hamal_anims if not (h.get("kind") == "krowa" and h.get("obj") is _ob_hk)]
                        self.hamal_anims.append({"kind": "krowa", "obj": _ob_hk, "t0": now_h, "dur": max(0.05, dur_s), "dx0": float(_ob_hk.get("_krowa_dx", 0.0)), "dx1": _dx1_k, "dy0": float(_ob_hk.get("_krowa_dy", -35.0)), "dy1": _dy1_k})
                self.fire_hooks(cl); return
            tgt_w = body_h.split()[0].lower()
            for ok_h, ob_h in self.objs.items():
                if ob_h.get("tag", "").lower() == tgt_w or (tgt_w.startswith("recpek") and ob_h.get("tag", "").lower() == tgt_w) or ("/" not in tgt_w and tgt_w == "recpek" and ob_h.get("pkind") == "pecpek") or ("/" not in tgt_w and tgt_w in ok_h.lower()):
                    _body_no_xy = re.sub(r"\[[^\]]*\]", "", body_h)
                    m_sc_h = re.search(r"\bDipant\s+([0-9.]+)(?!\s*(?:ip|an|dt))", _body_no_xy, re.I)
                    sc_f = float(m_sc_h.group(1)) if m_sc_h else 1.0
                    m_ip_h = re.search(r"\bip\s+([0-9.]+)", _body_no_xy, re.I)
                    m_an_h = re.search(r"\ban\s+([0-9.]+)", _body_no_xy, re.I)
                    m_dt_h = re.search(r"\bdt\s+(-?[0-9.]+)", body_h, re.I)
                    m_xy_h = re.search(r"\[\s*(ip|-?[0-9.]+)\s+(an|-?[0-9.]+)\s*\]", body_h, re.I)
                    _bw0 = ob_h.setdefault("_base_w", ob_h["w"])
                    _bh0 = ob_h.setdefault("_base_h", ob_h["h"])
                    w1 = (float(m_ip_h.group(1)) if m_ip_h else _bw0) * sc_f
                    h1 = (float(m_an_h.group(1)) if m_an_h else _bh0) * sc_f
                    dt1 = float(m_dt_h.group(1)) if m_dt_h else float(ob_h.get("angle", ob_h.get("dt", 0.0)))
                    x1 = ob_h["x"] if (not m_xy_h or m_xy_h.group(1).lower() == "ip") else float(m_xy_h.group(1))
                    y1 = ob_h["y"] if (not m_xy_h or m_xy_h.group(2).lower() == "an") else float(m_xy_h.group(2))
                    ob_h["hold_pos"] = False
                    _btag_h = ob_h.get("tag", "").lower()
                    if _btag_h:
                        pass
                        if False:
                            pass
                    self.hamal_anims = [h for h in self.hamal_anims if h.get("obj") is not ob_h]
                    if "grand" in body_h.lower() and m_xy_h:
                        if not ob_h.get("_grand_owner"): ob_h["_grand_owner"] = "chel"
                        self.hamal_anims.append({"kind": "grand", "obj": ob_h, "t0": now_h, "dur": max(0.05, dur_s), "ox0": float(ob_h.get("_grand_ox", 100.0)), "ox1": x1, "oy0": float(ob_h.get("_grand_oy", -110.0)), "oy1": y1})
                        self.update()
                        return
                    _m_spk_h = re.search(r"\bspeklo\s+([0-9.]+)%?", _body_no_xy, re.I)
                    _al1 = max(0.0, min(1.0, float(_m_spk_h.group(1)) / 100.0)) if _m_spk_h else float(ob_h.get("alpha", 1.0))
                    self.hamal_anims.append({
                        "kind": "obj", "obj": ob_h, "t0": now_h, "dur": max(0.05, dur_s),
                        "w0": ob_h["w"], "w1": w1, "h0": ob_h["h"], "h1": h1,
                        "a0": float(ob_h.get("angle", ob_h.get("dt", 0.0))), "a1": dt1,
                        "x0": ob_h["x"], "x1": x1, "y0": ob_h["y"], "y1": y1,
                        "al0": float(ob_h.get("alpha", 1.0)), "al1": _al1
                    })
                    _m_hrch = re.search(r"\bRChed\s+([0-9.]+)", cl, re.I)
                    if _m_hrch:
                        pass
                        _rv = float(_m_hrch.group(1))
                        ob_h["_rched_len"] = max(4, int(_rv * 35)) if _rv < 3.0 else int(_rv)
                        _m_hk = re.search(r'(?:kripek|kriped)\s*:?\s*(?:"([^"]+)"|\'([^\']+)\'|(\S+))', cl, re.I)
                        if _m_hk:
                            _kp_s = (_m_hk.group(1) or _m_hk.group(2) or _m_hk.group(3) or "").strip()
                            ob_h["_rched_img"] = _kp_s
                    _m_hrch2 = re.search(r"RChed *([0-9.]+)", cl, re.I)
                    if _m_hrch2:
                        _rv2 = float(_m_hrch2.group(1))
                        ob_h["_rched_len"] = max(4, int(_rv2 * 35)) if _rv2 < 3.0 else int(_rv2)
                        _m_hk2 = re.search(r"(?:kripek|kriped) *: *\"([^\"]+)\"|(?:kripek|kriped) *\"([^\"]+)\"", cl[cl.lower().find("rched"):], re.I)
                        if _m_hk2: ob_h["_rched_img"] = (_m_hk2.group(1) or _m_hk2.group(2) or "").strip()
            if "rched" in line.lower():
                _m_h_rc = re.search(r"RChed *([0-9.]+)", line, re.I)
                if _m_h_rc and self.objs:
                    _rv_h = float(_m_h_rc.group(1))
                    _ob_last = list(self.objs.values())[-1]
                    _ob_last["_rched_len"] = 0 if _rv_h <= 0 else (max(6, int(_rv_h * 40)) if _rv_h < 3.0 else int(_rv_h))
                    _m_im_h = re.search(r"RChed *[0-9.]+ *(?:kripek|kriped) *: *\"([^\"]+)\"|RChed *[0-9.]+ *(?:kripek|kriped) *\"([^\"]+)\"", line, re.I)
                    if _m_im_h: _ob_last["_rched_img"] = (_m_im_h.group(1) or _m_im_h.group(2) or "").strip()
            self.fire_hooks(cl); return
        m_bmk = re.search(r"\bBomkl\s+([0-9.]+)", cl, re.I)
        if m_bmk and not cl.lower().startswith("pska") and "hamal" not in cl.lower() and "seksha" not in cl.lower() and "dipaut" not in cl.lower():
            spd_v = float(m_bmk.group(1))
            self.vars["Bomkl"] = spd_v
            if "Bomkl_base" not in self.vars: self.vars["Bomkl_base"] = spd_v
            if hasattr(self, "hold_binds"):
                for hk_b, hb_v in list(self.hold_binds.items()):
                    if hb_v[0] == "move":
                        self.hold_binds[hk_b] = ("move", spd_v if hb_v[1] >= 0 else -spd_v)
            cl = re.sub(r"\s*\bBomkl\s+[0-9.]+", "", cl, flags=re.I).strip()
            if not cl:
                self.fire_hooks(line); return
        m_vm_koj = re.match(r'^Vamz\s+(Kojacha(?:/\d+)?)\s*(?:"([^"]*)"|\'([^\']*)\'|(\S+))?\s+sPektr\s+(#[0-9A-Fa-f]{3,8})(?:\s+(#[0-9A-Fa-f]{3,8}))?$', cl, re.I)
        if m_vm_koj:
            _vk_tg = m_vm_koj.group(1).strip().lower()
            _vk_tx = (m_vm_koj.group(2) or m_vm_koj.group(3) or m_vm_koj.group(4) or "").strip().lower()
            _vk_c1 = m_vm_koj.group(5).strip()
            _vk_c2 = m_vm_koj.group(6).strip() if m_vm_koj.group(6) else None
            for _ok_b, _ob_b in self.objs.items():
                if _ob_b.get("kind") == "ButtonObj":
                    if (_vk_tx and _ob_b.get("text", "").strip().lower() == _vk_tx) or (not _vk_tx and (_ob_b.get("tag", "").lower() == _vk_tg or _vk_tg == "kojacha")):
                        _ob_b["color"] = _vk_c1
                        if _vk_c2: _ob_b["text_color"] = _vk_c2
            self.update(); return
        if cl.lower().startswith("vamz ") and "bomkl" not in cl.lower():
            _vp_toks = cl.split()
            if len(_vp_toks) >= 3:
                _t_vm = _vp_toks[1].strip().lower()
                _m_vc = re.search(r"\bsPektr\s+(#[0-9A-Fa-f]{3,8})", cl, re.I)
                _m_vd = re.search(r"\bDipant\s+([0-9.]+)", cl, re.I)
                if _m_vc:
                    if not hasattr(self, "default_colors"): self.default_colors = {}
                    self.default_colors[_t_vm] = _m_vc.group(1).strip()
                    for _okv, _obv in self.objs.items():
                        _otg_s = _obv.get("tag", "").lower()
                        if (_otg_s == _t_vm) if "/" in _t_vm else ((_t_vm == "print" and _obv.get("kind") == "PrintObj") or _t_vm in _okv.lower() or (_t_vm in ("pekstand", "pekbatch") and _obv.get("kind") == "Platform")):
                            _obv["color"] = _m_vc.group(1).strip()
                            if "own_color" in _obv: _obv["own_color"] = _m_vc.group(1).strip()
                if _m_vd:
                    if not hasattr(self, "default_scales"): self.default_scales = {}
                    self.default_scales[_t_vm] = float(_m_vd.group(1))
                    if _t_vm == "print":
                        for _obv in self.objs.values():
                            if _obv.get("kind") == "PrintObj": _obv["scale"] = float(_m_vd.group(1))
                self.fire_hooks(cl); return
        m_vmz = re.match(r"^(?:(?:Vamz|Dip)\s+)?(\S+)\s+sPektr\s+(#[0-9A-Fa-f]{3,8})\s*$", cl, re.I)
        if m_vmz:
            t_nm = m_vmz.group(1).strip().lower()
            col_v = m_vmz.group(2).strip()
            if not col_v.startswith("#") and re.match(r"^[0-9A-Fa-f]{6}$", col_v):
                col_v = "#" + col_v
            if not hasattr(self, "default_colors"): self.default_colors = {}
            self.default_colors[t_nm] = col_v
            for ok_v, ob_v in self.objs.items():
                _ob_tg_v = ob_v.get("tag", "").lower()
                _match_v = (_ob_tg_v == t_nm) if "/" in t_nm else (t_nm in ok_v.lower() or _ob_tg_v.split("/")[0] == t_nm or (t_nm in ("pekstand", "pekbatch") and ob_v.get("kind") == "Platform") or (t_nm == "pkoaf" and ob_v.get("kind") == "Flashlight"))
                if _match_v:
                    ob_v["color"] = col_v
                    if "own_color" in ob_v:
                        ob_v["own_color"] = col_v
            self.fire_hooks(cl); return
        if cl.lower().startswith("pektin "):
            rest_pk = cl[7:].strip()
            if "kripek" in rest_pk.lower() or "kriped" in rest_pk.lower():
                rest_pk = re.sub(r"^chel\s+", "", rest_pk, flags=re.I)
                self.run_line(rest_pk); return
        if ("kripek" in cl.lower() or "kriped" in cl.lower()) and "rched" not in cl.lower() and not cl.lower().startswith("pska") and "dipaut" not in cl.lower() and "seksha" not in cl.lower() and "," not in cl and not cl.lower().startswith("pid "):
            self.run_line(line)
            return
        m_dir_sk = re.match(r"^Seksha\s*\(\s*([0-9]+(?:[.,][0-9]+)?)\s*\)\s+(.+)$", cl, re.I)
        if m_dir_sk and "," not in cl and "dipaut" not in cl.lower():
            _d_sk = float(m_dir_sk.group(1).replace(",", "."))
            _c_sk = m_dir_sk.group(2).strip()
            self.timeline.append([time.monotonic() + _d_sk, _c_sk, _d_sk])
            return
        m_ev = re.match(r"^pska\s+-(.+?)-(?=\s+(?:Seksha|top\s*top)\b)(?:\s+Seksha\s*\(\s*([^)]+)\s*\))?(?:\s+top\s*top)?\s+(.+)$", cl, re.I)
        if m_ev:
            ev_c, d_s, act_raw = m_ev.group(1).strip(), m_ev.group(2), m_ev.group(3).strip()
            parts_v = re.split(r"\bvarysh\b", act_raw, maxsplit=1, flags=re.I)
            act_true = parts_v[0].strip()
            act_false = parts_v[1].strip() if len(parts_v) > 1 else ""
            self.event_hooks.append((ev_c, f"Seksha ({d_s}) {act_true}" if d_s else act_true))
            if act_false:
                if not hasattr(self, "else_hooks"): self.else_hooks = []
                self.else_hooks.append((ev_c, act_false))
            return
        cl = re.sub(r"\s*,\s*", " , ", cl).strip()
        tokens = re.findall(r'"[^"]*"|\([^()]*\([^()]*\)[^()]*\)|\([^)]*\)|,|\S+', cl)
        cur_t, cur_cmd, i = 0.0, [], 0
        now_rel = time.monotonic() - getattr(self, "start_time", time.monotonic())
        is_abs = cl.lower().startswith("seksha")
        if not is_abs: cur_t = 0.0
        while i < len(tokens):
            if tokens[i] == ",":
                if cur_cmd:
                    cmd_str = " ".join(cur_cmd)
                    if cur_t <= 0.01:
                        self.schedule_line(cmd_str)
                    else:
                        self.timeline.append([time.monotonic() + cur_t, cmd_str, cur_t])
                    _m_tb_d = re.search(r"\bPed\s+TikBis\s+([0-9.]+)-?", cmd_str, re.I)
                    if _m_tb_d:
                        cur_t += float(_m_tb_d.group(1))
                    cur_cmd = []
                is_abs = False
                i += 1
                continue
            tl = tokens[i].strip(".,;").lower()
            if tl in ("seksha", "dipaut") or tl.startswith("dipaut(") or tl.startswith("seksha("):
                if cur_cmd:
                    cmd_str = " ".join(cur_cmd)
                    if cur_t <= 0.01:
                        self.schedule_line(cmd_str)
                    else:
                        self.timeline.append([time.monotonic() + cur_t, cmd_str, cur_t])
                    cur_cmd = []
                dur = 1.0
                _num_m = re.search(r"([0-9]+(?:[.,][0-9]+)?)", tokens[i])
                if _num_m:
                    dur = float(_num_m.group(1).replace(",", "."))
                elif i + 1 < len(tokens) and tokens[i + 1].startswith("("):
                    _num_m2 = re.search(r"([0-9]+(?:[.,][0-9]+)?)", tokens[i + 1])
                    if _num_m2:
                        dur = float(_num_m2.group(1).replace(",", "."))
                        i += 1
                cur_t = dur if tl.startswith("seksha") else (cur_t + dur)
            else:
                cur_cmd.append(tokens[i])
            i += 1
        if cur_cmd:
            cmd_str = " ".join(cur_cmd)
            if cur_t <= 0.01 and not is_abs: self.run_line(cmd_str)
            elif cur_t <= 0.01 and is_abs: self.run_line(cmd_str)
            else: self.timeline.append([time.monotonic() + cur_t, cmd_str, cur_t])
        if "rched" in line.lower() and not line.lower().strip().startswith("pska"):
            _m_any_rc = re.search(r"RChed *([0-9.]+)", line, re.I)
            if _m_any_rc and self.objs:
                _rv_a = float(_m_any_rc.group(1))
                _l_a = 0 if _rv_a <= 0 else (max(6, int(_rv_a * 40)) if _rv_a < 3.0 else int(_rv_a))
                _m_img_a = re.search(r"RChed *[0-9.]+ *(?:kripek|kriped) *: *\"([^\"]+)\"|RChed *[0-9.]+ *(?:kripek|kriped) *\"([^\"]+)\"", line, re.I)
                _im_a = (_m_img_a.group(1) or _m_img_a.group(2) or "").strip() if _m_img_a else ""
                _tgt_obj = list(self.objs.values())[-1]
                _tgt_obj["_rched_len"] = _l_a
                if _im_a: _tgt_obj["_rched_img"] = _im_a

    def fire_hooks(self, cmd):
        if not getattr(self, "_started_once", False): return
        norm = re.sub(r"\s+\(", "(", " ".join(cmd.split())).lower()
        for ev_c, act_c in list(self.event_hooks):
            if re.match(r"^\S+\s+\[\s*(?:ip|-?[0-9.]+)\s+(?:an|-?[0-9.]+)\s*\]$", ev_c.strip(), re.I) and "hamal" in norm:
                continue
            _ev_n = re.sub(r"\s+\(", "(", " ".join(ev_c.split())).lower()
            _is_hit_fh = (_ev_n == norm) if _ev_n.startswith("kojacha") else (_ev_n in norm)
            if _is_hit_fh:
                m_sk = re.match(r"^seksha\s*\(\s*([0-9]+(?:[.,][0-9]+)?)\s*\)\s+(.+)$", act_c.strip(), re.I)
                if m_sk:
                    d_sec = float(m_sk.group(1).replace(",", "."))
                    self.timeline.append([time.monotonic() + d_sec, m_sk.group(2).strip(), d_sec])
                elif "hamal" not in act_c.lower() and "seksha" not in act_c.lower() and "dipaut" not in act_c.lower():
                    self.run_line(act_c)
                else:
                    self.schedule_line(act_c)

    def fire_else_hooks(self, cmd):
        norm = re.sub(r"\s+\(", "(", " ".join(cmd.split())).lower()
        for ev_c, act_else in list(getattr(self, "else_hooks", [])):
            if re.sub(r"\s+\(", "(", " ".join(ev_c.split())).lower() in norm:
                self.timeline = [it for it in getattr(self, "timeline", []) if "bomkl" not in it[1].lower()]
                self.hamal_anims = [h for h in getattr(self, "hamal_anims", []) if h.get("kind") != "bomkl"]
                if "seksha" not in act_else.lower() and "dipaut" not in act_else.lower():
                    self.run_line(act_else)
                    self.update()
                else:
                    self.schedule_line(act_else)

    def run_line(self, line):
        if not line.lstrip().lower().startswith("pska"):
            line = self._eval_lovilof(line)
        _m_direct_col = re.match(r"^(?:Dip\s+)?([A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*(?:/\d+)?)(?:\s+\[[^\]]+\]|\s+(?:ip|an|dt|Dipant)\s+[0-9.-]+|\s+(?:zogl|nezogl))*\s+sPektr\s+(#[0-9A-Fa-f]{3,8})\s*$", line.strip(), re.I)
        if _m_direct_col:
            _t_dc = _m_direct_col.group(1).strip().lower()
            _c_dc = _m_direct_col.group(2).strip()
            for _ok_dc, _ob_dc in self.objs.items():
                _tg_dc = _ob_dc.get("tag", "").lower()
                if (_tg_dc == _t_dc) if "/" in _t_dc else (_tg_dc.split("/")[0] == _t_dc or _t_dc in _ok_dc.lower()):
                    _ob_dc["color"] = _c_dc
                    _ob_dc["own_color"] = _c_dc
            self.update(); return
        m_pas = re.search(r"\bPaslop\s*[\{\(]?\s*(-?[0-9]+)\s*[\}\)]?", line, re.I)
        self._cur_paslop = int(m_pas.group(1)) if m_pas else None
        line = re.sub(r"\s*\bPaslop\s*[\{\(]?\s*-?[0-9]+\s*[\}\)]?", "", line, flags=re.I).strip()
        _m_tag = re.search(r"\b((?:pekstand|pekbatch|bis|chel)/\d+)\b", line, re.I)
        if _m_tag: self._cur_obj_tag = _m_tag.group(1).lower()
        cl = re.sub(r"#(?!([0-9A-Fa-f]{3}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})\b).*$", "", line).strip() if ("peregrand" in line.lower() or "hamal" in line.lower() or "magpedy" in line.lower() or "kripek" in line.lower() or "kriped" in line.lower() or "bis/" in line.lower() or "recpek" in line.lower() or "recpek/" in line.lower() or "pecpek/" in line.lower() or ("chel_" in line.lower() and not line.lower().strip().startswith("ped "))) else re.sub(r"#(?!([0-9A-Fa-f]{3}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})\b).*$", "", line).strip()
        if re.match(r"^(?:(?:Dip|Pid)\s+)?P(?:id|ed)mir$", cl, re.I):
            self.close()
            return
        m_go_rm2 = re.match(r"^(?:Dip\s+)?Psianuna\s*\(\s*([^)]+?)\s*\)$", cl, re.I)
        if m_go_rm2:
            self.enter_room(m_go_rm2.group(1))
            return
        m_koj = re.match(r'^(?:Ped\s+)?(Kojacha(?:/\d+)?)\s+(?:"([^"]*)"|\'([^\']*)\'|(\S+))(.*)$', line.strip(), re.I)
        if m_koj:
            _kj_tag = m_koj.group(1).strip().lower()
            _kj_txt = (m_koj.group(2) if m_koj.group(2) is not None else (m_koj.group(3) if m_koj.group(3) is not None else (m_koj.group(4) or ""))).strip()
            _kj_rest = m_koj.group(5) or ""
            _m_kxy = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", _kj_rest)
            _kx = self.calc(_m_kxy.group(1)) if _m_kxy else 360.0
            _ky = self.calc(_m_kxy.group(2)) if _m_kxy else 240.0
            _m_kip = re.search(r"\bip\s+([0-9.]+)", _kj_rest, re.I)
            _m_kan = re.search(r"\ban\s+([0-9.]+)", _kj_rest, re.I)
            _m_kdp = re.search(r"\bdipant\s+([0-9.]+)", _kj_rest, re.I)
            _m_kcol = re.search(r"\bsPektr\s+(#[0-9A-Fa-f]{3,8})(?:\s+(#[0-9A-Fa-f]{3,8}))?", _kj_rest, re.I)
            _m_kkrip = re.search(r'(?:kripek|kriped)\s*:?\s*(?:"([^"]+)"|\'([^\']+)\'|(\S+))', _kj_rest, re.I)
            _ksc = float(_m_kdp.group(1)) if _m_kdp else 1.0
            _kw = (float(_m_kip.group(1)) if _m_kip else max(110.0, len(_kj_txt) * 12.0 + 36.0)) * _ksc
            _kh = (float(_m_kan.group(1)) if _m_kan else 44.0) * _ksc
            _kcol = _m_kcol.group(1).strip() if _m_kcol else "#2563eb"
            _ktcol = _m_kcol.group(2).strip() if (_m_kcol and _m_kcol.group(2)) else "#ffffff"
            _kid = f"kojacha_{len(self.objs)}_{int(time.monotonic()*10000)}"
            if _m_kkrip:
                _ksrc = (_m_kkrip.group(1) or _m_kkrip.group(2) or _m_kkrip.group(3) or "").strip()
                from PySide6.QtGui import QPixmap
                _kpm = _fast_load_pm(_ksrc)
                if not _kpm.isNull():
                    if not hasattr(self, "obj_pixmaps"): self.obj_pixmaps = {}
                    self.obj_pixmaps[_kid] = _kpm
            self.objs[_kid] = {
                "x": _kx, "y": _ky, "w": _kw, "h": _kh, "vy": 0.0,
                "kind": "ButtonObj", "text": _kj_txt, "tag": _kj_tag,
                "color": _kcol, "text_color": _ktcol, "text_only": ("nezogl" in _kj_rest.lower()),
                "scale": _ksc, "bot": False,
                "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else 150)
            }
            self.fire_hooks(cl); return
        # early_recpek_speklo_ok
        m_rp_early = re.match(r"""^(?:Ped\s+)?(RecPeK(?:/\d+)?)\s+(?:"([^"]+)"|'([^']+)'|(\S+))(.*)$""", line.strip(), re.I)
        if m_rp_early:
            _rp_tag = m_rp_early.group(1).strip().lower()
            _rp_src = (m_rp_early.group(2) or m_rp_early.group(3) or m_rp_early.group(4) or "").strip()
            _rp_rest = m_rp_early.group(5) or ""
            _m_xy_r = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", line)
            _px_r = self.calc(_m_xy_r.group(1)) if _m_xy_r else 400.0
            _py_r = self.calc(_m_xy_r.group(2)) if _m_xy_r else 250.0
            _m_ip_r = re.search(r"\bip\s+([0-9.]+)", _rp_rest, re.I)
            _m_an_r = re.search(r"\ban\s+([0-9.]+)", _rp_rest, re.I)
            _m_dp_r = re.search(r"\bdipant\s+([0-9.]+)", _rp_rest, re.I)
            _sc_r = float(_m_dp_r.group(1)) if _m_dp_r else 1.0
            _pw_r = (float(_m_ip_r.group(1)) if _m_ip_r else 28.0) * _sc_r
            _ph_r = (float(_m_an_r.group(1)) if _m_an_r else 28.0) * _sc_r
            _m_al_r = re.search(r"\bspeklo\s+([0-9.]+)%?", _rp_rest, re.I)
            _al_r = max(0.0, min(1.0, float(_m_al_r.group(1)) / 100.0)) if _m_al_r else 1.0
            from PySide6.QtGui import QPixmap
            _pm_r = _fast_load_pm(_rp_src)
            _pk_id_r = f"pecpek_{len(self.objs)}_{int(time.monotonic()*10000)}"
            if not _pm_r.isNull():
                if not hasattr(self, "obj_pixmaps"): self.obj_pixmaps = {}
                self.obj_pixmaps[_pk_id_r] = _pm_r
            self.objs[_pk_id_r] = {
                "x": _px_r, "y": _py_r, "w": _pw_r, "h": _ph_r,
                "vy": 0.0, "kind": "Platform", "static": True, "vx": 0.0,
                "pkind": "pecpek", "angle": 0.0, "solid": False, "color": None,
                "own_color": None, "photo_src": _rp_src, "tag": _rp_tag.lower(), "alpha": _al_r,
                "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else 120)
            }
            self.fire_hooks(cl); return
        # early_kriped_ok
        m_obj_kpd = re.match(r"^(?:Ped\s+)?((?:pekstand|pekbatch|bis)(?:/\d+)?)\b(.*)$", line.strip(), re.I)
        if m_obj_kpd and ("kripek" in line.lower() or "kriped" in line.lower()) and "rched" not in line.lower():
            m_src_o = re.search(r'(?:kripek|kriped)\s*:?\s*(?:"([^"]+)"|\'([^\']+)\'|(\S+))', line, re.I)
            key_obj = m_obj_kpd.group(1).strip().lower()
            if m_src_o:
                raw_u = _resolve_pekap_photo((m_src_o.group(1) or m_src_o.group(2) or m_src_o.group(3) or "").strip())
                if raw_u.lower().startswith("file:"):
                    from urllib.parse import unquote
                    raw_u = unquote(re.sub(r"^file:/+", "", raw_u, flags=re.I)).replace("/", os.sep)
                from PySide6.QtGui import QPixmap, QImage
                pm_o = QPixmap()
                if raw_u.lower().startswith(("http://", "https://")):
                    try:
                        import urllib.request
                        req = urllib.request.Request(raw_u, headers={"User-Agent": "Mozilla/5.0"})
                        with urllib.request.urlopen(req, timeout=5) as resp: pm_o.loadFromData(resp.read())
                    except Exception: pass
                elif os.path.exists(raw_u):
                    pm_o.load(raw_u)
                if not pm_o.isNull():
                    qimg = pm_o.toImage().convertToFormat(QImage.Format_ARGB32)
                    if not qimg.hasAlphaChannel():
                        for yy in range(qimg.height()):
                            for xx in range(qimg.width()):
                                cp = qimg.pixelColor(xx, yy)
                                if cp.red() < 28 and cp.green() < 28 and cp.blue() < 28:
                                    cp.setAlpha(0); qimg.setPixelColor(xx, yy, cp)
                    if not hasattr(self, "obj_pixmaps"): self.obj_pixmaps = {}
                    self.obj_pixmaps[key_obj] = QPixmap.fromImage(qimg)
            cl_wo_k = re.sub(r'\s*(?:kripek|kriped)\s*:?\s*(?:"[^"]*"|\'[^\']*\'|\S+)', '', line.strip(), flags=re.I).strip()
            if cl_wo_k.lower().startswith("ped "):
                saved_pas = getattr(self, "_cur_paslop", None)
                self.run_line(cl_wo_k)
                if self.objs:
                    last_k = list(self.objs.keys())[-1]
                    self.objs[last_k]["tag"] = key_obj
                    self.objs[last_k]["_strict_tag"] = key_obj
                    if key_obj in getattr(self, "obj_pixmaps", {}):
                        self.obj_pixmaps[last_k] = self.obj_pixmaps[key_obj]
                    self.objs[last_k]["photo_src"] = raw_u
                    if not hasattr(self, "obj_templates"): self.obj_templates = {}
                    self.obj_templates[key_obj] = {"w": self.objs[last_k]["w"], "h": self.objs[last_k]["h"], "angle": self.objs[last_k].get("angle", 0.0), "color": self.objs[last_k].get("color") or "#ffffff", "paslop": int(self.objs[last_k].get("paslop", 0))}
                    if saved_pas is not None:
                        self.objs[last_k]["paslop"] = saved_pas
            return
        if "kripek" in line.lower() or "kriped" in line.lower():
            if line.strip().lower().startswith("pid "):
                _parts_pk = line.strip().split(None, 2)
                if len(_parts_pk) >= 3:
                    self.run_line(f"Pid {_parts_pk[1]}")
                    self.run_line(_parts_pk[2])
                    return
            _raw_kl = re.sub(r"\s*\bPaslop\s*[\{\(]?\s*-?[0-9]+\s*[\}\)]?", "", line, flags=re.I).strip()
            m_kpd = re.match(r"^(?:(chel(?:_\d+)?)\s+)?(Dipma|prisel|perdia|vpekrid|Drak|pekjump|prizem)\s+(?:kripek|kriped)\s*:?\s*(.+)$", _raw_kl, re.I)
            if m_kpd:
                who_kpd = (m_kpd.group(1) or "chel").strip().lower()
                act_k = m_kpd.group(2).strip().lower()
                raw_src = _resolve_pekap_photo(m_kpd.group(3))
                if raw_src.lower().startswith("file:"):
                    from urllib.parse import unquote
                    raw_src = unquote(re.sub(r"^file:/+", "", raw_src, flags=re.I)).replace("/", os.sep)
                from PySide6.QtGui import QPixmap, QImage
                pm = QPixmap()
                if raw_src.lower().startswith(("http://", "https://")):
                    try:
                        import urllib.request
                        req = urllib.request.Request(raw_src, headers={"User-Agent": "Mozilla/5.0"})
                        with urllib.request.urlopen(req, timeout=5) as resp: pm.loadFromData(resp.read())
                    except Exception: pass
                elif os.path.exists(raw_src):
                    if os.path.splitext(raw_src)[1].lower() in ('.gif', '.mp4', '.avi', '.mov', '.webm', '.mkv'):
                        med = PekapAnimMedia(raw_src, loop=(act_k != 'drak'))
                        if who_kpd != 'chel':
                            if not hasattr(self, '_p2_media'): self._p2_media = {}
                            self._p2_media[act_k] = med
                        else:
                            if not hasattr(self, 'action_media'): self.action_media = {}
                            self.action_media[act_k] = med
                        self.fire_hooks(cl); return
                    pm.load(raw_src)
                if not pm.isNull() and pm.width() > 4 and pm.height() > 4:
                    qimg = pm.toImage().convertToFormat(QImage.Format_ARGB32)
                    if not qimg.hasAlphaChannel():
                        for yy in range(qimg.height()):
                            for xx in range(qimg.width()):
                                cp = qimg.pixelColor(xx, yy)
                                if cp.red() < 28 and cp.green() < 28 and cp.blue() < 28:
                                    cp.setAlpha(0); qimg.setPixelColor(xx, yy, cp)
                    if who_kpd != "chel":
                        if "real_idle_ball.png" in raw_src.lower(): raw_src = os.path.join(os.path.dirname(raw_src), "p2_idle_ball.png"); qimg = QImage(raw_src)
                        if "real_idle_ball.png" in raw_src.lower(): raw_src = os.path.join(os.path.dirname(raw_src), "p2_idle_ball.png"); qimg = QImage(raw_src)
                        if not hasattr(self, "_base_p2_pixmaps") or not self._base_p2_pixmaps:
                            _bdir2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_P2_Sprites")
                            self._base_p2_pixmaps = {k_b: QPixmap(os.path.join(_bdir2, f_b)) for k_b, f_b in [("dipma","p2_idle.png"),("perdia","p2_walk_1.png"),("vpekrid","p2_walk_1.png"),("pekjump","p2_jump.png"),("prizem","p2_land.png"),("prisel","p2_crouch.png"),("drak","p2_hit.png")]}
                        self._base_p2_pixmaps[act_k] = QPixmap.fromImage(qimg)
                        if not hasattr(self, "_p2_pixmaps_src"): self._p2_pixmaps_src = {}
                        self._p2_pixmaps_src[act_k] = raw_src.lower()
                        if "_ball" in raw_src.lower(): self._p2_has_ball_mode = True
                        self.update()
                    else:
                        if not hasattr(self, "action_pixmaps"): self.action_pixmaps = {}
                        self.action_pixmaps[act_k] = QPixmap.fromImage(qimg)
                        if not hasattr(self, "action_pixmaps_src"): self.action_pixmaps_src = {}
                        self.action_pixmaps_src[act_k] = raw_src.lower()
                        if "_ball" in raw_src.lower(): self._has_ball_mode = True
            return
        if not cl: return
        if cl.startswith("Ped ") and re.search(r"\s+Dip\b[\s\S]*?\bHamal\b", cl, re.I):
            _m_split2 = re.search(r"\s+(Dip\b[\s\S]*?\bHamal\b.*)$", cl, re.I)
            if _m_split2:
                self.run_line(cl[:_m_split2.start()].strip())
                self.run_line(_m_split2.group(1).strip())
                return
        m_rch = re.match(r"^(?:Dip +)?([^ ]+) +RChed +([0-9.]+)(?: *\(([^)]*)\))?$", cl, re.I)
        if m_rch:
            _trc = m_rch.group(1).strip().lower()
            _rv_c = float(m_rch.group(2))
            _in_rc2 = m_rch.group(3) or ""
            _lrc = 0 if _rv_c <= 0 else (max(8, int(_rv_c * 45)) if _rv_c < 3.0 else int(_rv_c))
            _m_sp2 = re.search(r"Speklo *([0-9.]+)", _in_rc2, re.I)
            _al_rc = max(0.05, min(1.0, float(_m_sp2.group(1)) / 100.0)) if _m_sp2 else 0.85
            _m_cl2 = re.search(r"sPektr *(#[0-9A-Fa-f]{3,8})", _in_rc2, re.I)
            _rcol_m = _m_cl2.group(1).strip() if _m_cl2 else ""
            _m_im2 = re.search(r"(?:kripek|kriped) *: *\"([^\"]+)\"|(?:kripek|kriped) *\"([^\"]+)\"", _in_rc2, re.I)
            _rimg = (_m_im2.group(1) or _m_im2.group(2) or "").strip() if _m_im2 else ""
            for _okc, _obc in self.objs.items():
                if _obc.get("tag", "").lower() == _trc or ("/" not in _trc and _trc in _okc.lower()):
                    _obc["_rched_len"] = _lrc
                    _obc["_rched_alpha"] = _al_rc
                    if _rimg: _obc["_rched_img"] = _rimg
                    if _rcol_m: _obc["_rched_col"] = _rcol_m
                    if _lrc <= 0: _obc.pop("_rched_pts", None)
                    self.logs = (self.logs + [f"RChed РАБОТАЕТ: длина={_lrc}, Speklo={int(_al_rc*100)}%, цвет={_rcol_m or _obc.get('color', '#fff')}"])[-3:]
            self.fire_hooks(cl); return
        m_krw = re.match(r"^(?:Dip *)?([^ ]+) +krowa(?: *\[ *(-?[0-9.]+) +(-?[0-9.]+) *\]| +(-?[0-9.]+))?$", cl, re.I)
        if m_krw:
            _tkr = m_krw.group(1).strip().lower()
            _dx_k = float(m_krw.group(2)) if m_krw.group(2) is not None else 0.0
            _dy_k = float(m_krw.group(3)) if m_krw.group(3) is not None else -35.0
            for _okk, _obk in self.objs.items():
                if _obk.get("tag", "").lower() == _tkr or ("/" not in _tkr and _tkr in _okk.lower()):
                    _obk["_krowa_on"] = True
                    _obk["_krowa_dx"] = _dx_k
                    _obk["_krowa_dy"] = _dy_k
            self.fire_hooks(cl); return
        m_pkrw = re.match(r"^Pid\s+(\S+)\s+krowa$", cl, re.I)
        if m_pkrw:
            _tkr2 = m_pkrw.group(1).strip().lower()
            for _okk, _obk in self.objs.items():
                if _obk.get("tag", "").lower() == _tkr2 or ("/" not in _tkr2 and _tkr2 in _okk.lower()):
                    _obk["_krowa_on"] = False
            self.fire_hooks(cl); return
        m_spk = re.match(r"^(?:Dip\s+)?((?:bis|pekstand|pekbatch|chel|pecpek|recpek)(?:/\d+)?)\s+speklo\s+([0-9.]+)%?$", cl, re.I)
        if m_spk:
            _tsp = m_spk.group(1).strip().lower()
            _av_s = max(0.0, min(1.0, float(m_spk.group(2)) / 100.0))
            for _oks, _obs in self.objs.items():
                if _obs.get("tag", "").lower() == _tsp or (_tsp in ("pecpek", "recpek") and _obs.get("pkind") == "pecpek") or ("/" not in _tsp and _tsp in _oks.lower()):
                    _obs["alpha"] = _av_s
            self.fire_hooks(cl); return
        m_djb = re.match(r"^(?:Dip\s+)?((?:bis|pekstand|pekbatch|chel)(?:/\d+)?)\s+jbou\s+(.+)$", cl, re.I)
        if m_djb:
            _t_jb = m_djb.group(1).strip().lower()
            _r_jb = m_djb.group(2).strip()
            for _ok_d, _ob_d in self.objs.items():
                if _ob_d.get("tag", "").lower() == _t_jb or ("/" not in _t_jb and _t_jb in _ok_d.lower()):
                    self._apply_jbou_str(_ob_d, _r_jb)
            self.fire_hooks(cl); return
        m_dip_ball = re.match(r"^Dip\s+(bis(?:/\d+)?)\s+(perdia|vpekrid)\s+(?:Bomkl\s+)?([0-9.]+)$", cl, re.I)
        if m_dip_ball:
            b_tag = m_dip_ball.group(1).lower()
            dir_c = 1.0 if m_dip_ball.group(2).lower() == "perdia" else -1.0
            spd_b = float(m_dip_ball.group(3))
            for ok_b, ob_b in self.objs.items():
                if ob_b.get("kind") == "Ball" and (ob_b.get("tag", "").lower() == b_tag or b_tag in ok_b.lower()):
                    ob_b["vx"] = dir_c * spd_b
                    ob_b["vy"] = 2.5
            self.fire_hooks(cl); return
        m_var_eq = re.match(r"^([A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*(?:/\d+)?)\s*=\s*(.+)$", cl)
        if m_var_eq and not cl.lower().startswith(("grand", "peregrand", "jbou", "tenbis", "pska", "ped", "pid", "dip")):
            v_nm = " ".join(m_var_eq.group(1).split())
            v_val = self.calc(m_var_eq.group(2))
            self.vars[v_nm] = int(v_val) if float(v_val).is_integer() else round(v_val, 2)
            self.logs = (self.logs + [f"{v_nm} = {self.vars[v_nm]}"])[-3:]
            self.update()
            self.fire_hooks(cl); return
        m_pid_mag = re.match(r"^Pid\s+magpedy\s+(\S+)$", cl, re.I)
        if m_pid_mag:
            _t_pm = m_pid_mag.group(1).strip().lower()
            for _ok_pm, _ob_pm in self.objs.items():
                if _ob_pm.get("tag", "").lower() == _t_pm or ("/" not in _t_pm and _t_pm in _ok_pm.lower()):
                    _ob_pm["pickup"] = False
                    _ob_pm["_was_pickup"] = False
                    _ob_pm["_pickup_disabled"] = True
            self.fire_hooks(cl); return
        if line.strip().lower().startswith("pid "):
            t_del = line.strip().split()[1].strip().lower()
            if t_del == "tikbis": return
            if t_del == "print":
                if getattr(self, "print_q", None):
                    self.objs.pop(self.print_q.pop(0), None)
                return
            self.objs.pop(t_del, None)
            if hasattr(self, "_xy_cd"): self._xy_cd = {k: v for k, v in self._xy_cd.items() if not k.lower().startswith(t_del)}
            for _kd, _vd in list(self.objs.items()):
                if _vd.get("_strict_tag", "").lower() == t_del or _vd.get("tag", "").lower() == t_del or _vd.get("base_name", "").lower() == t_del or (t_del == "bis" and _vd.get("kind") == "Ball"):
                    self.hamal_anims = [h for h in getattr(self, "hamal_anims", []) if h.get("obj") is not _vd]
                    self.objs.pop(_kd, None)
            return
        if getattr(self, "_cur_paslop", None) is not None and re.sub(r"^dip\s+", "", cl, flags=re.I).lower().startswith(("chel", "pekstand", "pekbatch", "bis")):
            tgt_p = re.sub(r"^dip\s+", "", cl, flags=re.I).split()[0].lower()
            for ok_p, ob_p in self.objs.items():
                if tgt_p in ok_p.lower() or ob_p.get("tag", "").lower() == tgt_p:
                    ob_p["paslop"] = self._cur_paslop
            for gk_p, gv_p in getattr(self, "grand_items", {}).items():
                if tgt_p in gk_p.lower() or gk_p.startswith(tgt_p.split("/")[0]):
                    gv_p["paslop"] = self._cur_paslop
            return
        m_ham_r = re.search(r"(?:\bDip\b[\s\S]*?)?Hamal\s*\(([^()]*\([^()]*\)[^()]*)\)", cl, re.I)
        if m_ham_r:
            _pre_h = re.sub(r"\bDip\s*$", "", cl[:m_ham_r.start()].strip(), flags=re.I).strip()
            _ih_tmp = m_ham_r.group(1).strip()
            _tw_pre = _ih_tmp.split()[0].lower() if _ih_tmp else ""
            if _pre_h:
                if "/" in _tw_pre: self._cur_obj_tag = _tw_pre
                self.run_line(_pre_h)
                if "/" in _tw_pre and self.objs:
                    list(self.objs.values())[-1]["tag"] = _tw_pre
            _ih = m_ham_r.group(1).strip()
            _md = re.search(r"\(([0-9.]+)\)\s*$", _ih)
            _ds = float(_md.group(1)) if _md else 1.0
            _bh = _ih[:_md.start()].strip() if _md else _ih
            _tw = _bh.split()[0].lower()
            _mxy = re.search(r"\[\s*(ip|-?[0-9.]+)\s+(an|-?[0-9.]+)\s*\]", _bh, re.I)
            _mspk_r = re.search(r"\bspeklo\s+([0-9.]+)%?", _bh, re.I)
            if _mxy or _mspk_r:
                for _ok, _ob in self.objs.items():
                    if _ob.get("tag", "").lower() == _tw or (tgt_cond := (_tw in ("pecpek", "recpek") and "/" not in _tw and _ob.get("pkind") == "pecpek")) or ("/" not in _tw and _tw in _ok.lower()):
                        _x1 = _ob["x"] if (not _mxy or _mxy.group(1).lower() == "ip") else float(_mxy.group(1))
                        _y1 = _ob["y"] if (not _mxy or _mxy.group(2).lower() == "an") else float(_mxy.group(2))
                        _al1_r = max(0.0, min(1.0, float(_mspk_r.group(1)) / 100.0)) if _mspk_r else float(_ob.get("alpha", 1.0))
                        _ob["hold_pos"] = False
                        self.hamal_anims = [h for h in self.hamal_anims if h.get("obj") is not _ob]
                        self.hamal_anims.append({"kind": "obj", "obj": _ob, "t0": time.monotonic(), "dur": max(0.05, _ds), "w0": _ob["w"], "w1": _ob["w"], "h0": _ob["h"], "h1": _ob["h"], "a0": float(_ob.get("angle", 0.0)), "a1": float(_ob.get("angle", 0.0)), "x0": _ob["x"], "x1": _x1, "y0": _ob["y"], "y1": _y1, "al0": float(_ob.get("alpha", 1.0)), "al1": _al1_r})
            self.fire_hooks(cl); return
        if m_ham_r:
            inner_h = m_ham_r.group(1).strip()
            cl_rest_h = (cl[:m_ham_r.start()] + " " + cl[m_ham_r.end():]).strip()
            if cl_rest_h:
                self.run_line(cl_rest_h)
            m_dur_h = re.search(r"\(([0-9]+(?:[.,][0-9]+)?)\)\s*$", inner_h)
            dur_s = float(m_dur_h.group(1).replace(",", ".")) if m_dur_h else 1.0
            body_h = inner_h[:m_dur_h.start()].strip() if m_dur_h else inner_h
            if not hasattr(self, "hamal_anims"): self.hamal_anims = []
            now_h = time.monotonic()
            m_hstep = re.search(r"\b(perdia|vpekrid)\s+([0-9.]+)", body_h, re.I)
            if m_hstep and "chel" in self.objs:
                pl_h = self.objs["chel"]
                dir_s = 1.0 if m_hstep.group(1).lower() == "perdia" else -1.0
                dist_s = float(m_hstep.group(2))
                frames_s = max(4.0, dur_s * 60.0)
                pl_h["vx"] = dir_s * (dist_s / frames_s) * 2.5
                pl_h["_slide_decay"] = 0.90 if dur_s <= 0.5 else 0.95
                return
            m_hbmk = re.search(r"Bomkl\s+([0-9.]+)", body_h, re.I)
            if m_hbmk:
                st_v = float(self.vars.get("Bomkl", 5.0))
                en_v = float(m_hbmk.group(1))
                self.hamal_anims = [h for h in self.hamal_anims if h.get("kind") != "bomkl"]
                self.hamal_anims.append({"kind": "bomkl", "t0": now_h, "dur": max(0.05, dur_s), "v0": st_v, "v1": en_v})
                return
            tgt_w = body_h.split()[0].lower()
            m_sc_h = re.search(r"\bDipant\s+([0-9.]+)(?!\s*(?:ip|an|dt))", body_h, re.I)
            sc_f = float(m_sc_h.group(1)) if m_sc_h else 1.0
            m_ip_h = re.search(r"\bip\s+([0-9.]+)", body_h, re.I)
            m_an_h = re.search(r"\ban\s+([0-9.]+)", body_h, re.I)
            m_dt_h = re.search(r"\bdt\s+(-?[0-9.]+)", body_h, re.I)
            m_xy_h = re.search(r"\[\s*(-?[0-9.]+)\s+(-?[0-9.]+)\s*\]", body_h)
            if m_xy_h or m_sc_h or m_ip_h or m_an_h or m_dt_h:
                for ok_h, ob_h in self.objs.items():
                    if ob_h.get("tag", "").lower() == tgt_w or tgt_w in ok_h.lower():
                        w1 = (float(m_ip_h.group(1)) if m_ip_h else ob_h["w"]) * sc_f
                        h1 = (float(m_an_h.group(1)) if m_an_h else ob_h["h"]) * sc_f
                        dt1 = float(m_dt_h.group(1)) if m_dt_h else float(ob_h.get("angle", 0.0))
                        x1 = float(m_xy_h.group(1)) if m_xy_h else ob_h["x"]
                        y1 = float(m_xy_h.group(2)) if m_xy_h else ob_h["y"]
                        self.hamal_anims = [h for h in self.hamal_anims if h.get("obj") is not ob_h]
                        self.hamal_anims.append({
                            "kind": "obj", "obj": ob_h, "t0": now_h, "dur": max(0.05, dur_s),
                            "w0": ob_h["w"], "w1": w1, "h0": ob_h["h"], "h1": h1,
                            "a0": float(ob_h.get("angle", 0.0)), "a1": dt1,
                            "x0": ob_h["x"], "x1": x1, "y0": ob_h["y"], "y1": y1
                        })
                return
        m_bmk_r = re.search(r"\bBomkl\s+([0-9.]+)", cl, re.I)
        if m_bmk_r:
            spd_v = float(m_bmk_r.group(1))
            self.vars["Bomkl"] = spd_v
            if hasattr(self, "hold_binds"):
                for hk_b, hb_v in list(self.hold_binds.items()):
                    if hb_v[0] == "move":
                        self.hold_binds[hk_b] = ("move", spd_v if hb_v[1] >= 0 else -spd_v)
            cl = re.sub(r"\s*\bBomkl\s+[0-9.]+", "", cl, flags=re.I).strip()
            if not cl or cl.lower() in ("chel", "vamz chel"): return
        m_kpd = re.match(r"^(Dipma|prisel|perdia|vpekrid|Drak|pekjump|prizem)\s+kriped\s*:\s*(.+)$", cl, re.I)
        if m_kpd:
            act_k = m_kpd.group(1).strip().lower()
            raw_src = m_kpd.group(2).strip().strip('"').strip("'")
            if raw_src.lower().startswith("file:"):
                from urllib.parse import unquote
                raw_src = unquote(re.sub(r"^file:/+", "", raw_src, flags=re.I)).replace("/", os.sep)
            from PySide6.QtGui import QPixmap, QImage
            pm = QPixmap()
            if raw_src.lower().startswith(("http://", "https://")):
                try:
                    import urllib.request
                    req = urllib.request.Request(raw_src, headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req, timeout=5) as resp:
                        pm.loadFromData(resp.read())
                except Exception:
                    pass
            elif os.path.exists(raw_src):
                pm.load(raw_src)
            if not pm.isNull() and pm.width() > 4 and pm.height() > 4:
                qimg = pm.toImage().convertToFormat(QImage.Format_ARGB32)
                for yy in range(qimg.height()):
                    for xx in range(qimg.width()):
                        col_p = qimg.pixelColor(xx, yy)
                        if col_p.red() < 28 and col_p.green() < 28 and col_p.blue() < 28:
                            col_p.setAlpha(0)
                            qimg.setPixelColor(xx, yy, col_p)
                if not hasattr(self, "action_pixmaps"): self.action_pixmaps = {}
                self.action_pixmaps[act_k] = QPixmap.fromImage(qimg)
            self.fire_hooks(cl); return
        if re.match(r"^(?:Chel\s+)?Drak$", cl, re.I):
            _has_b_srv = any("_ball" in v for v in getattr(self, "action_pixmaps_src", {}).values()); self._is_serving = _has_b_srv; _srv_dur = 0.85 if _has_b_srv else 0.30; self.drak_until = time.monotonic() + _srv_dur; self._drak_dur = _srv_dur; self._swing_hit_done = False; self.fire_hooks("Drak")
            self.fire_hooks(cl); return
        if cl.lower().startswith("pkoaf popit"):
            m_k = re.search(r"[(]([^)]+)[)]", cl)
            self.pkoaf_toggle_key = m_k.group(1).strip().lower() if m_k else "f"
            if "kapa" in cl.lower() and cl.lower().find("kapa") < cl.lower().find("pska"):
                self.pkoaf_on = False
            else:
                self.pkoaf_on = True
            return
        if cl.lower() in ("pkoaf koja", "pkoaf koja ridstof"):
            self.pkoaf_on = True; return
        if cl.lower() in ("pkoaf kapa", "pkoaf kapa ridstof"):
            self.pkoaf_on = False; return
        m_mag_b = re.search(r"\bmagpedy\b.*?prepek\s*\(\s*([^)]+)\s*\)(?:\s+(\S+))?(?:\s+\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\])?", line, re.I)
        if m_mag_b:
            k_s = m_mag_b.group(1).strip().lower()
            target_obj = (m_mag_b.group(2) or "").strip().lower()
            tx_m = self.calc(m_mag_b.group(3)) if m_mag_b.group(3) else None
            ty_m = self.calc(m_mag_b.group(4)) if m_mag_b.group(4) else None
            m_who_m = re.match(r"^Pektin\s+(chel(?:_\d+)?)\b", line.strip(), re.I)
            who_m = m_who_m.group(1).lower() if m_who_m else "chel"
            if not hasattr(self, "pickup_keys"): self.pickup_keys = set()
            if not hasattr(self, "pickup_owners"): self.pickup_owners = {}
            self.pickup_keys.add(k_s)
            self.pickup_owners[k_s] = who_m
            for ok_id, ob in self.objs.items():
                ob_tag_m = ob.get("tag", "").lower()
                is_match = (ob_tag_m == target_obj or ("/" in target_obj and target_obj.split("/")[0] in ok_id.lower())) if "/" in target_obj else (not target_obj or target_obj == ob_tag_m or target_obj in ok_id.lower() or (target_obj == "pkoaf" and ob.get("kind") == "Flashlight"))
                if is_match:
                    if tx_m is not None and (abs(ob["x"] - tx_m) > 45 or abs(ob["y"] - ty_m) > 45):
                        continue
                    ob["pickup"] = True
                    ob["_pickup_disabled"] = False
                    ob["pickup_key"] = m_mag_b.group(1).strip().upper()
                    ob["base_name"] = ob_tag_m or target_obj or ok_id.split("_")[0].lower()
            if not hasattr(self, "_deferred_magpedy"): self._deferred_magpedy = []
            self._deferred_magpedy.append((target_obj, m_mag_b.group(1).strip().upper(), tx_m, ty_m))
            return

        m_krip = re.search(r'\bkripek\s+"([^"]+)"', cl, re.I)
        if m_krip:
            src_u = _resolve_pekap_photo(m_krip.group(1))
            cl_clean = re.sub(r'\bkripek\s+"[^"]+"', '', cl, flags=re.I).strip()
            before_keys = set(self.objs.keys())
            self.run_line(cl_clean)
            new_keys = [k for k in self.objs.keys() if k not in before_keys] or (["chel"] if "chel" in self.objs else [])
            for nk in new_keys:
                self.objs[nk]["photo_src"] = src_u
            return

        m_ts = re.match(r"^Dip\s+tusa\s+([0-9.]+)\s*\(([0-9.]+)\)$", cl, re.I)
        if m_ts:
            self.shake_p = float(m_ts.group(1)); self.shake_end = time.monotonic() + float(m_ts.group(2)); self.shake_t = 1; self.shake_win = False; return
        m_dk = re.match(r"^Dip\s+Dekped\s+tusa\s+([0-9.]+)\s*\(([0-9.]+)\)$", cl, re.I)
        if m_dk:
            self.shake_p = float(m_dk.group(1)); self.shake_end = time.monotonic() + float(m_dk.group(2)); self.shake_t = 1; self.shake_win = True; return
        m_pr_add = re.match(r'^(?:Ped\s+)?print\s+"([^"]*)"(.*)$', cl, re.I)
        if m_pr_add:
            txt_p = re.sub(r"\{?([A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*(?:/\d+)?)\}?", lambda m: str(self.vars[" ".join(m.group(1).split())]) if " ".join(m.group(1).split()) in self.vars else m.group(0), m_pr_add.group(1))
            rest_pr = m_pr_add.group(2)
            m_pxy = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", rest_pr)
            m_pdip = re.search(r"\bDipant\s+([0-9.]+)", rest_pr, re.I)
            _m_pcol = re.search(r"\bsPektr\s+(#[0-9A-Fa-f]{3,8})", rest_pr, re.I)
            _pcol_v = _m_pcol.group(1).strip() if _m_pcol else (getattr(self, "default_colors", {}).get("print") or getattr(self, "default_colors", {}).get("all") or "#ffffff")
            sc_p = float(m_pdip.group(1)) if m_pdip else float(getattr(self, "default_scales", {}).get("print", 1.0))
            px = self.calc(m_pxy.group(1)) if m_pxy else 15.0
            py = self.calc(m_pxy.group(2)) if m_pxy else float(self.height() - 60 - len(self.print_q) * 22)
            pid_k = f"print_{int(time.monotonic()*100000)}_{len(self.print_q)}"
            self.print_q.append(pid_k)
            self.objs[pid_k] = {"x": px, "y": py, "w": 120.0 * sc_p, "h": 22.0 * sc_p, "vy": 0.0, "kind": "PrintObj", "text": txt_p, "scale": sc_p, "color": _pcol_v, "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else 50), "bot": False}
            self.fire_hooks(cl); return
        if re.match(r'^Pid\s+print(?:\s+"[^"]*")?$', cl, re.I):
            if self.print_q:
                first_k = self.print_q.pop(0)
                self.objs.pop(first_k, None)
            self.fire_hooks(cl); return

        m_obj_pk = re.match(r"^Pektin\s+((?:bis|pekstand|pekbatch|pkoaf)(?:/\d+)?)\b(.*)$", cl, re.I)
        if m_obj_pk:
            _m_line_pk = re.match(r"^Pektin\s+((?:bis|pekstand|pekbatch|pkoaf)(?:/\d+)?)\b", line.strip(), re.I)
            ob_nm_pk = (_m_line_pk.group(1) if _m_line_pk else m_obj_pk.group(1)).strip().lower()
            rest_opk = m_obj_pk.group(2) or ""
            if not hasattr(self, "_obj_binds"): self._obj_binds = {}
            if not hasattr(self, "_obj_actions"): self._obj_actions = {}
            acts_found = list(re.finditer(r"(perdia|vpekrid|prisel|pekjump|drak)(?:\s+([+-]?[0-9.]+))?\s+prepek\s*\(\s*([^)]+)\s*\)(koja)?", rest_opk, re.I))
            for ma_o in acts_found:
                act_w = ma_o.group(1).lower()
                val_o = float(ma_o.group(2)) if ma_o.group(2) else 4.0
                k_o_str = ma_o.group(3).strip().lower()
                self._obj_binds.setdefault(k_o_str, set()).add(ob_nm_pk)
                self._obj_actions.setdefault(ob_nm_pk, {})[k_o_str] = (act_w, val_o, bool(ma_o.group(4)))
            for m_ms_o in re.finditer(r"(?:(perdia|vpekrid|prisel|pekjump)\s+)?prepek\s*\(\s*(?:mouse|мышь)\s*([0-9.]+)?\s*\)", rest_opk, re.I):
                if not hasattr(self, "_mouse_idle_binds"): self._mouse_idle_binds = []
                _m_act = (m_ms_o.group(1) or "all").strip().lower()
                _m_sec = float(m_ms_o.group(2)) if m_ms_o.group(2) else 3.0
                self._mouse_idle_binds.append({"target": ob_nm_pk, "mode": _m_act, "sec": _m_sec, "active": False})
            if not acts_found:
                for m_kp_o in re.finditer(r"prepek\s*\(\s*([^)]+)\s*\)", rest_opk, re.I):
                    k_o_str = m_kp_o.group(1).strip().lower()
                    self._obj_binds.setdefault(k_o_str, set()).add(ob_nm_pk)
            m_jb_opk = re.search(r"\bjbou\s+(\[\s*ip\s+-?[0-9.]+\s*\]|-?[0-9]+(?:\.[0-9]+)?)", rest_opk, re.I)
            if m_jb_opk:
                for _ok_j, _ob_j in self.objs.items():
                    if _ob_j.get("tag", "").lower() == ob_nm_pk or ("/" not in ob_nm_pk and ob_nm_pk in _ok_j.lower()):
                        self._apply_jbou_str(_ob_j, m_jb_opk.group(1))
            self.fire_hooks(cl); return
        m_all_binds = list(re.finditer(r"\b(perdia|vpekrid|prisel|pekjump|lofa|drak)(?:\s+([+-]?[0-9.]+))?\s+prepek\s*\(\s*([^)]+)\s*\)", cl, re.I))
        if m_all_binds:
            m_who = re.match(r"^Pektin\s+(chel(?:_\d+)?)\b", line.strip(), re.I)
            who_k = m_who.group(1).lower() if m_who else "chel"
            if not hasattr(self, "hold_binds"): self.hold_binds = {}
            if not hasattr(self, "key_binds"): self.key_binds = {}
            if not hasattr(self, "_player_binds"): self._player_binds = {}
            pb = self._player_binds.setdefault(who_k, {"hold": {}, "key": {}})
            for mb in m_all_binds:
                cmd_w = mb.group(1).lower()
                val_m = float(mb.group(2)) if mb.group(2) else (2.5 if cmd_w == "pekjump" else 4.0)
                k_str = mb.group(3).strip().lower()
                if cmd_w == "perdia":
                    pb["hold"][k_str] = ("move", abs(val_m))
                    if who_k == "chel": self.hold_binds[k_str] = ("move", abs(val_m))
                    else: self.hold_binds.pop(k_str, None)
                elif cmd_w == "vpekrid":
                    pb["hold"][k_str] = ("move", -abs(val_m))
                    if who_k == "chel": self.hold_binds[k_str] = ("move", -abs(val_m)); self.hold_binds["a"] = ("move", -abs(val_m))
                    else: self.hold_binds.pop(k_str, None)
                elif cmd_w == "prisel":
                    pb["hold"][k_str] = ("crouch", 1.0)
                    if who_k == "chel": self.hold_binds[k_str] = ("crouch", 1.0)
                    else: self.hold_binds.pop(k_str, None)
                elif cmd_w == "pekjump":
                    pb["key"][k_str] = ("pekjump", val_m)
                    if who_k == "chel": self.key_binds[k_str] = ("pekjump", val_m)
                    else: self.key_binds.pop(k_str, None)
                elif cmd_w == "lofa":
                    pb["key"][k_str] = ("lofa", val_m)
                    if who_k == "chel": self.key_binds[k_str] = ("lofa", val_m)
                elif cmd_w == "drak":
                    pb["key"][k_str] = ("drak", 1.0)
                    if who_k == "chel": self.key_binds[k_str] = ("drak", 1.0)
                    else: self.key_binds.pop(k_str, None)
            m_jb_pl = re.search(r"\bjbou\s+(\[\s*ip\s+-?[0-9.]+\s*\]|-?[0-9]+(?:\.[0-9]+)?)", cl, re.I)
            if m_jb_pl and who_k in self.objs:
                self._apply_jbou_str(self.objs[who_k], m_jb_pl.group(1))
            self.fire_hooks(cl); return
        m_mstep = re.match(r"^(?:Chel\s+)?(perdia|vpekrid|prisel)(?:\s+([0-9.]+))?$", cl, re.I)
        if m_mstep:
            cmd_w = m_mstep.group(1).lower()
            val_m = float(m_mstep.group(2)) if m_mstep.group(2) else 25.0
            for o in self.objs.values():
                if o.get("kind") == "Player":
                    if cmd_w == "perdia": o["x"] = max(4.0, min(float(self.width() - o["w"] - 4), o["x"] + abs(val_m)))
                    elif cmd_w == "vpekrid": o["x"] = max(4.0, min(float(self.width() - o["w"] - 4), o["x"] - abs(val_m)))
                    elif cmd_w == "prisel": o["crouching"] = not o.get("crouching", False)
            self.fire_hooks(cl); return
        m_lofa_b = re.search(r"\blofa\s+([+-]?[0-9.]+)\s+prepek\s*\(\s*([^)]+)\s*\)", cl, re.I)
        if m_lofa_b:
            delta_hp = float(m_lofa_b.group(1))
            k_str = m_lofa_b.group(2).strip().lower()
            if not hasattr(self, "key_binds"): self.key_binds = {}
            self.key_binds[k_str] = ("lofa", delta_hp)
            self.fire_hooks(cl); return
        m_lofa = re.search(r"\blofa\s+([+-]?[0-9.]+)\b", cl, re.I)
        if m_lofa:
            delta_hp = float(m_lofa.group(1))
            cur_hp = self.objs.get("ChelHP", {"x": 250.0, "y": 150.0, "w": 120.0, "h": 16.0, "vy": 0.0, "kind": "HP", "hp": 100.0})
            cur_hp["hp"] = max(0.0, min(100.0, float(cur_hp.get("hp", 100.0)) + delta_hp))
            self.objs["ChelHP"] = cur_hp
            for o in self.objs.values():
                if o.get("kind") == "Player":
                    o["hp"] = cur_hp["hp"]
            self.fire_hooks(cl); return
        m_jbind = re.search(r"\bpekjump(?:\s+([0-9.]+))?\s+prepek\s*\(\s*([^)]+)\s*\)", cl, re.I)
        if m_jbind:
            jh = float(m_jbind.group(1)) if m_jbind.group(1) else 2.5
            k_str = m_jbind.group(2).strip().lower()
            if not hasattr(self, "key_binds"): self.key_binds = {}
            self.key_binds[k_str] = ("pekjump", jh)
            self.fire_hooks(cl); return
        m_jump = re.match(r"^(?:Chel\s+)?pekjump(?:\s+([0-9.]+))?$", cl, re.I)
        if m_jump:
            jh = float(m_jump.group(1)) if m_jump.group(1) else 2.5
            vy_imp = (2.0 * 0.7 * (jh * 100.0)) ** 0.5
            for o in self.objs.values():
                if o.get("kind") == "Player":
                    o["vy"] = vy_imp
            self.fire_hooks(cl); return
        if not hasattr(self, "vamz_global"): self.vamz_global = {"color": (getattr(self, "default_colors", {}).get("pekstand") or getattr(self, "default_colors", {}).get("pekbatch")), "solid": None}
        m_col = re.search(r"\bsPektr\s+(#[0-9A-Fa-f]{3,8})", cl)
        line_col = m_col.group(1) if m_col else None
        line_solid = False if re.search(r"\bnezogl\b", cl, re.I) else (True if re.search(r"\bzogl\b", cl, re.I) else None)
        if re.match(r"^Vamz\b", cl, re.I) and "bomkl" not in cl.lower():
            if line_col: self.vamz_global["color"] = line_col
            if line_solid is not None: self.vamz_global["solid"] = line_solid
            self.fire_hooks(cl); return
        has_line_vamz = bool(re.search(r"(?<!^)Vamz\b", cl))
        eff_col = line_col or (None if has_line_vamz else self.vamz_global.get("color"))
        eff_solid = line_solid if line_solid is not None else (True if has_line_vamz else (self.vamz_global.get("solid") if self.vamz_global.get("solid") is not None else True))
        m_tog = re.search(r"\b(pkoaf|ridstof)\b.*?(?:popit|dimple)?\s*\(\s*([^)]+)\s*\)", cl, re.I)
        if m_tog:
            k_s = m_tog.group(2).strip().lower()
            if not hasattr(self, "toggle_binds"): self.toggle_binds = {}
            self.toggle_binds[k_s] = "pkoaf"
            self.fire_hooks(cl); return
        if re.search(r"\b(pkoaf|ridstof)\s+(koja|kapa)\b", cl, re.I):
            st_on = ("koja" in cl.lower())
            for o in self.objs.values():
                if o.get("kind") == "Flashlight": o["on"] = st_on
            self.fire_hooks(cl); return
        m_pid_xy = re.match(r"^Pid\s+(\S+)\s+\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]$", cl, re.I)
        if m_pid_xy:
            t_nm = m_pid_xy.group(1).strip().lower()
            px_d, py_d = self.calc(m_pid_xy.group(2)), self.calc(m_pid_xy.group(3))
            for ok_id, ob in list(self.objs.items()):
                if (t_nm == ob.get("tag", "").lower() or t_nm in ok_id.lower() or (t_nm == "pkoaf" and ob.get("kind") == "Flashlight")) and abs(ob["x"] - px_d) < 45 and abs(ob["y"] - py_d) < 45:
                    self.objs.pop(ok_id, None)
            self.fire_hooks(cl); return
        m_negr = re.match(r"^(?:Chel\s+)?pereGrand(?:\s+(\S+))?$", cl, re.I)
        if m_negr:
            _ng_t = (m_negr.group(1) or "").strip().lower()
            self.hamal_anims = [h for h in getattr(self, "hamal_anims", []) if not (h.get("kind") == "grand" and (not _ng_t or h.get("obj", {}).get("tag", "").lower() == _ng_t))]
            for _ok_g, _ob_g in self.objs.items():
                if _ob_g.get("_grand_owner"):
                    if not _ng_t or _ob_g.get("tag", "").lower() == _ng_t or ("/" not in _ng_t and _ng_t in _ok_g.lower()):
                        self._sync_grand_coords(); _ob_g.pop("_grand_owner", None)
                        if _ob_g.get("_was_pickup"):
                            _ob_g["pickup"] = True
            self.fire_hooks(cl); return
        m_geq = re.match(r"^(?:Chel\s+)?Grand(?:\s*=)?(?:\s*\[\s*(-?[0-9.]+)\s+(-?[0-9.]+)\s*\])?(?:\s+dt\s+(-?[0-9.]+))?$", cl, re.I)
        if m_geq and (m_geq.group(1) is not None or m_geq.group(3) is not None):
            ox = float(m_geq.group(1)) if m_geq.group(1) is not None else self.grand_offset[0]
            oy = float(m_geq.group(2)) if m_geq.group(2) is not None else self.grand_offset[1]
            ang_g = float(m_geq.group(3)) if m_geq.group(3) is not None else getattr(self, "grand_angle", 0.0)
            self.grand_offset = [ox, oy]
            self.grand_angle = ang_g
            self.pkoaf_off = (ox, oy)
            for ginfo in getattr(self, "grand_items", {}).values():
                ginfo["ox"], ginfo["oy"], ginfo["angle"] = ox, oy, ang_g
            self.fire_hooks(cl); return
        if ("kropid" in line.lower() or "kropid" in line.lower()) and "grand" in line.lower():
            parts_k = re.sub(r"\s*\bPaslop\s*[\{\(]?\s*-?[0-9]+\s*[\}\)]?", "", line, flags=re.I).strip().split()
            _kp_idx = next((idx_k for idx_k, w_k in enumerate(parts_k) if w_k.lower() == "kropid"), 0)
            item_nm = (parts_k[_kp_idx + 1] if _kp_idx == 0 and len(parts_k) > 1 else parts_k[0]).strip().lower()
            m_off = re.search(r"\[\s*(-?[0-9.]+)\s+(-?[0-9.]+)\s*\]", line)
            m_dt_g = re.search(r"\bdt\s+(-?[0-9.]+)", line, re.I)
            if m_off:
                ox, oy = float(m_off.group(1)), float(m_off.group(2))
                self.grand_offset = [ox, oy]
            else:
                ox, oy = getattr(self, "grand_offset", [0.0, 0.0])
            ang_g = float(m_dt_g.group(1)) if m_dt_g else getattr(self, "grand_angle", 0.0)
            if m_dt_g: self.grand_angle = ang_g
            if not hasattr(self, "grand_items"): self.grand_items = {}
            if item_nm == "pkoaf":
                self.has_pkoaf = True
                self.pkoaf_off = (ox, oy)
            else:
                _m_who_g = re.search(r"\b(chel(?:_\d+)?)\b", line, re.I)
                _owner_g = _m_who_g.group(1).lower() if _m_who_g else "chel"
                for _ok_g, _ob_g in self.objs.items():
                    if _ob_g.get("tag", "").lower() == item_nm or ("/" not in item_nm and item_nm in _ok_g.lower()):
                        _ob_g["_grand_owner"] = _owner_g
                        _ob_g["_grand_ox"] = ox
                        _ob_g["_grand_oy"] = oy
                        if _ob_g.get("pickup"):
                            _ob_g["_was_pickup"] = True
                            _ob_g["pickup"] = False
                        if m_dt_g:
                            _ob_g["angle"] = float(m_dt_g.group(1))
                            _ob_g["dt"] = float(m_dt_g.group(1))
            self._sync_grand_coords()
            self.fire_hooks(cl); return
        m_bis = re.match(r"^Ped\s+(bis|pkoaf)(.*)$", cl, re.I)
        if m_bis:
            kind_b = m_bis.group(1).lower()
            rest_b = re.sub(r"\bHamal\b.*$", "", m_bis.group(2), flags=re.I)
            m_xy = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", rest_b)
            m_dip = re.search(r"\bdipant(?:\s+([0-9.]+))?", rest_b, re.I)
            bx = self.calc(m_xy.group(1)) if m_xy else 220.0
            by = self.calc(m_xy.group(2)) if m_xy else 120.0
            sc = float(m_dip.group(1)) if (m_dip and m_dip.group(1)) else 1.0
            can_pick = bool(re.search(r"\bmagpedy\b", rest_b, re.I))
            if kind_b == "bis":
                eff_col = eff_col or getattr(self, "default_colors", {}).get("bis") or getattr(self, "default_colors", {}).get("all")
                m_bw = re.search(r"\bip\s+([0-9.]+)", rest_b, re.I)
                m_bh = re.search(r"\ban\s+([0-9.]+)", rest_b, re.I)
                bw_v = (float(m_bw.group(1)) * sc) if m_bw else (44.0 * sc)
                bh_v = (float(m_bh.group(1)) * sc) if m_bh else (44.0 * sc)
                bw_v = max(4.0, bw_v); bh_v = max(4.0, bh_v)
                _b_pas = self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else (self._sched_paslop if getattr(self, "_sched_paslop", None) is not None else 50)
                _bk_new = f"bis_{len(self.objs)}_{int(time.monotonic()*10000)}"
                self.objs[_bk_new] = {"_rched_len": getattr(self, "_pending_rched", 0) or 0, "_rched_alpha": getattr(self, "_pending_rched_alpha", 0.85), "_rched_col": getattr(self, "_pending_rched_col", ""), "_rched_img": getattr(self, "_pending_rched_img", ""), "x": bx, "y": by, "w": bw_v, "h": bh_v, "vy": 0.0, "kind": "Ball", "hold_pos": (by is not None), "color": eff_col or getattr(self, "_vamz_bis_color", "#ffffff"), "solid": ("nezogl" not in rest_b.lower()), "pickup": can_pick, "tag": (re.search(r"\b(bis/\d+)\b", line, re.I).group(1).lower() if re.search(r"\b(bis/\d+)\b", line, re.I) else (getattr(self, "_cur_obj_tag", "") or kind_b)), "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else (self._sched_paslop if getattr(self, "_sched_paslop", None) is not None else 0))}
                _m_bjb = re.search(r"\bjbou\s+(\[\s*ip\s+-?[0-9.]+\s*\]|-?[0-9]+(?:\.[0-9]+)?)", rest_b, re.I)
                if _m_bjb: self._apply_jbou_str(self.objs[_bk_new], _m_bjb.group(1))
                _ms_b = re.search(r"speklo *([0-9.]+)", line, re.I)
                if _ms_b: self.objs[_bk_new]["alpha"] = max(0.0, min(1.0, float(_ms_b.group(1)) / 100.0))
                if "speklo" in line.lower(): self.objs[_bk_new]["alpha"] = max(0.0, min(1.0, float(re.search(r"speklo\s*([0-9.]+)", line, re.I).group(1)) / 100.0))
                _m_bspk = re.search(r"speklo\s*([0-9.]+)", rest_b, re.I)
                if _m_bspk: self.objs[_bk_new]["alpha"] = max(0.0, min(1.0, float(_m_bspk.group(1)) / 100.0))
                _m_bspk = re.search(r"\bspeklo\s+([0-9.]+)\s*%?", rest_b, re.I)
                if _m_bspk: self.objs[_bk_new]["alpha"] = max(0.0, min(1.0, float(_m_bspk.group(1)) / 100.0))
                _m_brch = re.search(r"RChed *([0-9.]+)", line, re.I)
                if _m_brch:
                    _rv_b = float(_m_brch.group(1))
                    self.objs[_bk_new]["_rched_len"] = 0 if _rv_b <= 0 else (max(4, int(_rv_b * 35)) if _rv_b < 3.0 else int(_rv_b))
                    _m_rk_img = re.search(r"RChed *[0-9.]+ *(?:kripek|kriped) *: *\"([^\"]+)\"|RChed *[0-9.]+ *(?:kripek|kriped) *\"([^\"]+)\"", line, re.I)
                    if _m_rk_img: self.objs[_bk_new]["_rched_img"] = (_m_rk_img.group(1) or _m_rk_img.group(2) or "").strip()
                _m_bkrw = re.search(r"\bkrowa(?:\s+(?:\[\s*an\s+)?(-?[0-9.]+)\s*\]?)?", rest_b, re.I)
                if _m_bkrw:
                    self.objs[_bk_new]["_krowa_on"] = True
                    self.objs[_bk_new]["_krowa_y"] = float(_m_bkrw.group(1)) if _m_bkrw.group(1) is not None else 0.0
                for _dt_obj, _dt_key, _dt_x, _dt_y in getattr(self, "_deferred_magpedy", []):
                    _b_tg = self.objs[_bk_new].get("tag", "").lower()
                    if not _dt_obj or _dt_obj == _b_tg or ("/" not in _dt_obj and _dt_obj == "bis"):
                        if _dt_x is None or (abs(bx - _dt_x) <= 45 and abs(by - _dt_y) <= 45):
                            self.objs[_bk_new]["pickup"] = True
                            self.objs[_bk_new]["pickup_key"] = _dt_key
                            self.objs[_bk_new]["base_name"] = _b_tg or "bis"
                _bps = {}
                _bkey = self.objs[_bk_new].get("tag", "").lower()
                if _bkey not in _bps and "bis/1" in _bps and not m_xy: _bkey = "bis/1"
                if False and _bkey in _bps and not m_xy and "hamal" not in line.lower():
                    self.objs[_bk_new]["tag"] = _bkey
                    self.objs[_bk_new]["x"] = _bps[_bkey]["x"]
                    self.objs[_bk_new]["y"] = _bps[_bkey]["y"]; self.objs[_bk_new]["_spawn_t"] = time.monotonic()
                    QTimer.singleShot(10, lambda _hc=_bps[_bkey]["hamal"]: self.schedule_line(_hc))
            else:
                self.objs["pkoaf"] = {"x": bx, "y": by, "w": 40.0 * sc, "h": 40.0 * sc, "vy": 0.0, "kind": "Flashlight", "on": True, "color": eff_col or "#fff5cc", "pickup": can_pick}
            self.fire_hooks(cl); return
        m_pec = re.match(r'^(?:Ped\s+)?(RecPeK(?:/\d+)?)\s+(?:"([^"]+)"|\'([^\']+)\'|(\S+))(.*)$', cl, re.I)
        if m_pec:
            pec_tag = m_pec.group(1).strip().lower()
            raw_u = (m_pec.group(2) or m_pec.group(3) or m_pec.group(4) or "").strip()
            rest_p = m_pec.group(5) or ""
            m_xy_p = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", rest_p)
            px_p = self.calc(m_xy_p.group(1)) if m_xy_p else 400.0
            py_p = self.calc(m_xy_p.group(2)) if m_xy_p else 250.0
            m_ip_p = re.search(r"\bip\s+([0-9.]+)", rest_p, re.I)
            m_an_p = re.search(r"\ban\s+([0-9.]+)", rest_p, re.I)
            m_dip_p = re.search(r"\bdipant\s+([0-9.]+)", rest_p, re.I)
            sc_p = float(m_dip_p.group(1)) if m_dip_p else 1.0
            pw_p = (float(m_ip_p.group(1)) if m_ip_p else 28.0) * sc_p
            ph_p = (float(m_an_p.group(1)) if m_an_p else 28.0) * sc_p
            from PySide6.QtGui import QPixmap
            pm_p = _fast_load_pm(raw_u)
            pk_id = f"pecpek_{len(self.objs)}_{int(time.monotonic()*10000)}"
            if not pm_p.isNull():
                if not hasattr(self, "obj_pixmaps"): self.obj_pixmaps = {}
                self.obj_pixmaps[pk_id] = pm_p
            self.objs[pk_id] = {
                "x": px_p, "y": py_p, "w": pw_p, "h": ph_p,
                "vy": 0.0, "kind": "Platform", "static": True, "vx": 0.0,
                "pkind": "pecpek", "angle": 0.0, "solid": False, "color": None,
                "own_color": None, "photo_src": raw_u, "tag": (re.search(r"\b(recpek(?:/\d+)?)\b", line, re.I).group(1).lower() if re.search(r"\b(recpek(?:/\d+)?)\b", line, re.I) else "recpek"),
                "alpha": (max(0.0, min(1.0, float(re.search(r"\bspeklo\s+([0-9.]+)%?", line, re.I).group(1)) / 100.0)) if re.search(r"\bspeklo\s+([0-9.]+)%?", line, re.I) else 1.0),
                "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else 120)
            }
            self.fire_hooks(cl); return
        m_rp_new = re.match(r"^(?:Ped\s+)?(RecPeK(?:/\d+)?)\s+(.+)$", line.strip(), re.I)
        if m_rp_new:
            _rp_tag = m_rp_new.group(1).strip().lower()
            _rp_rest = m_rp_new.group(2).strip()
            _m_q = re.match(r'^"([^"]+)"(.*)$', _rp_rest) or re.match(r"^'([^']+)'(.*)$", _rp_rest) or re.match(r"^(\S+)(.*)$", _rp_rest)
            _rp_src = _m_q.group(1).strip() if _m_q else ""
            _rp_tail = _m_q.group(2) if _m_q else _rp_rest
            _m_xy_r = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", _rp_tail)
            _px_r = self.calc(_m_xy_r.group(1)) if _m_xy_r else 400.0
            _py_r = self.calc(_m_xy_r.group(2)) if _m_xy_r else 250.0
            _m_ip_r = re.search(r"\bip\s+([0-9.]+)", _rp_tail, re.I)
            _m_an_r = re.search(r"\ban\s+([0-9.]+)", _rp_tail, re.I)
            _m_dp_r = re.search(r"\bdipant\s+([0-9.]+)", _rp_tail, re.I)
            _sc_r = float(_m_dp_r.group(1)) if _m_dp_r else 1.0
            _pw_r = (float(_m_ip_r.group(1)) if _m_ip_r else 28.0) * _sc_r
            _ph_r = (float(_m_an_r.group(1)) if _m_an_r else 28.0) * _sc_r
            _m_al_r = re.search(r"\bspeklo\s+([0-9.]+)%?", _rp_tail, re.I)
            _al_r = max(0.0, min(1.0, float(_m_al_r.group(1)) / 100.0)) if _m_al_r else 1.0
            from PySide6.QtGui import QPixmap
            _pm_r = _fast_load_pm(_rp_src)
            _pk_id_r = f"pecpek_{len(self.objs)}_{int(time.monotonic()*10000)}"
            if not _pm_r.isNull():
                if not hasattr(self, "obj_pixmaps"): self.obj_pixmaps = {}
                self.obj_pixmaps[_pk_id_r] = _pm_r
            self.objs[_pk_id_r] = {
                "x": _px_r, "y": _py_r, "w": _pw_r, "h": _ph_r,
                "vy": 0.0, "kind": "Platform", "static": True, "vx": 0.0,
                "pkind": "pecpek", "angle": 0.0, "solid": False, "color": None,
                "own_color": None, "photo_src": _rp_src, "tag": _rp_tag.lower(), "alpha": _al_r,
                "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else 120)
            }
            if _al_r <= 0.01:
                self.objs[_pk_id_r]["alpha"] = 0.0
            self.fire_hooks(cl); return
        m_plat = re.match(r"^Ped\s+(pekstand|pekbatch)(.*)$", cl, re.I)
        if m_plat:
            kind_p = m_plat.group(1).lower()
            rest = m_plat.group(2)
            pw = 160.0 if kind_p == "pekstand" else 36.0
            ph = 36.0 if kind_p == "pekstand" else 160.0
            m_xy = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", rest)
            rest_no_xy = re.sub(r"\[[^\]]*\]", "", rest)
            m_w = re.search(r"\bip\s+([0-9.]+)", rest_no_xy, re.I)
            m_h = re.search(r"\ban\s+([0-9.]+)", rest_no_xy, re.I)
            m_dip = re.search(r"\bdipant(?:\s+([0-9.]+))?", rest_no_xy, re.I)
            m_dt = re.search(r"\bdt\s+(-?[0-9.]+)", rest_no_xy, re.I)
            if m_w: pw = float(m_w.group(1))
            if m_h: ph = float(m_h.group(1))
            if m_dip:
                sc_d = float(m_dip.group(1)) if m_dip.group(1) else 1.0
                pw *= sc_d
                ph *= sc_d
            px = self.calc(m_xy.group(1)) if m_xy else 220.0
            py = self.calc(m_xy.group(2)) if m_xy else 70.0
            ang = float(m_dt.group(1)) if m_dt else 0.0
            solid = ("nezogl" not in rest.lower())
            pk = f"{kind_p}_{len(self.objs)}_{int(time.monotonic()*10000)}"
            _ph_u = ""
            self.objs[pk] = {"x": px, "y": py, "w": pw, "h": ph, "vy": 0.0, "kind": "Platform", "static": True, "vx": 0.0, "pkind": kind_p, "angle": ang, "solid": (eff_solid if line_solid is None else solid), "color": (eff_col or getattr(self, "default_colors", {}).get(kind_p)), "own_color": eff_col, "photo_src": _ph_u, "tag": (re.search(r"\b((?:pekstand|pekbatch)/\d+)\b", line, re.I).group(1).lower() if re.search(r"\b((?:pekstand|pekbatch)/\d+)\b", line, re.I) else kind_p), "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else (self._sched_paslop if getattr(self, "_sched_paslop", None) is not None else 0))}
            _m_pjb = re.search(r"\bjbou\s+(\[\s*ip\s+-?[0-9.]+\s*\]|-?[0-9]+(?:\.[0-9]+)?)", rest, re.I)
            if _m_pjb: self._apply_jbou_str(self.objs[pk], _m_pjb.group(1))
            self.fire_hooks(cl); return
        if cl.lower().startswith("ped tikbis"):
            parts = cl.split()
            val_s = parts[2] if len(parts) > 2 else "60"
            is_rev = val_s.endswith("-")
            dur = float(val_s.rstrip("-")) if val_s.rstrip("-").replace(".","").isdigit() else 60.0
            m_xy = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", cl)
            tx = self.calc(m_xy.group(1)) if m_xy else 350.0
            ty = self.calc(m_xy.group(2)) if m_xy else 230.0
            m_tdip = re.search(r"\bDipant\s+([0-9.]+)", cl, re.I)
            m_tcol = re.search(r"\bsPektr\s+(#[0-9A-Fa-f]{3,8})", cl, re.I)
            sc_t = float(m_tdip.group(1)) if m_tdip else 1.0
            col_t = m_tcol.group(1).strip() if m_tcol else "#ffffff"
            steps_n = max(1, int(dur))
            self.objs["_active_tikbis"] = {
                "x": tx, "y": ty, "w": 120.0 * sc_t, "h": 24.0 * sc_t, "vy": 0.0,
                "kind": "CountdownObj", "is_rev": is_rev, "steps": steps_n,
                "t0": time.monotonic(), "scale": sc_t, "color": col_t, "paslop": 160, "bot": False
            }
            self.fire_hooks(cl); return
        dip_w, dip_h, dip_dt, dip_scale = None, None, 0.0, 1.0
        if "dipant" in cl.lower():
            m_sc = re.search(r"\bDipant\s+([0-9.]+)(?!\s*(?:ip|an|dt))", cl, re.I)
            if m_sc: dip_scale = float(m_sc.group(1))
            m_ip = re.search(r"\bip\s+([0-9.]+)", cl, re.I)
            m_an = re.search(r"\ban\s+([0-9.]+)", cl, re.I)
            m_dt = re.search(r"\bdt\s+(-?[0-9.]+)", cl, re.I)
            if m_ip: dip_w = float(m_ip.group(1))
            if m_an: dip_h = float(m_an.group(1))
            if m_dt: dip_dt = float(m_dt.group(1))
            cl = re.sub(r"\s+Dipant(?:\s+[0-9.]+)?(?:\s+(?:ip|an|dt)\s+-?[0-9.]+)*", "", cl, flags=re.I).strip()
            if dip_scale != 1.0 and not dip_w: dip_w = 24.0 * dip_scale
            if dip_scale != 1.0 and not dip_h: dip_h = 54.0 * dip_scale
        desc, vals = self.match_user_rule(cl)
        if desc:
            dl = desc.lower()
            if "воспроизвести звук" in dl:
                import winsound
                snd = vals.get("file", "").strip('"')
                if snd and os.path.exists(snd):
                    winsound.PlaySound(snd, winsound.SND_FILENAME | winsound.SND_ASYNC)
                else:
                    winsound.MessageBeep(winsound.MB_OK)
                self.fire_hooks(cl); return
            if "перетаскивать" in dl:
                tgt = vals.get("target", "")
                for k_o, obj in self.objs.items():
                    if tgt.lower() in k_o.lower(): obj["draggable"] = True
                self.fire_hooks(cl); return
            if "алхимия" in dl:
                if not hasattr(self, "alchemy_recipes"): self.alchemy_recipes = []
                self.alchemy_recipes.append((vals.get("a", "").lower(), vals.get("b", "").lower(), vals.get("c", "")))
                self.fire_hooks(cl); return

            if "тряск" in dl and "power" in vals:
                self.shake_p = self.calc(vals["power"]); self.shake_end = time.monotonic() + self.calc(vals.get("sec", 1)); self.shake_t = 1; self.shake_win = ("dekped" in cl.lower() or "windows" in dl or "окна" in dl); self.shake_obj = vals.get("target", ""); return
            if ("окно" in dl or "мир" in dl) and "w" in vals and "h" in vals:
                self.setFixedSize(int(self.calc(vals["w"])), int(self.calc(vals["h"]))); return
            if "полоск" in dl and "hp" in vals:
                val = self.calc(vals["hp"]); self.vars["hp"] = val
                cur = self.objs.get("ChelHP", {"x": 250.0, "y": 150.0, "w": 120.0, "h": 16.0, "vy": 0.0, "kind": "HP"})
                if "x" in vals and "y" in vals: cur["x"], cur["y"] = self.calc(vals["x"]), self.calc(vals["y"])
                cur["hp"] = val; self.objs["ChelHP"] = cur; self.fire_hooks(cl); return
            if ("игрок" in dl or "челов" in dl) and "n" in vals:
                for i in range(int(self.calc(vals["n"]))):
                    self.objs[f"chel_{i+1}"] = {"x": 40.0 + (i % 15) * 28.0, "y": (i // 15) * 60.0, "w": 28.0, "h": 56.0, "vy": 0.0, "kind": "Player", "bot": (i > 0), "dir": 1, "ai": 30 + i * 5}
                self.fire_hooks(cl); return
            if "игрок" in dl or "человеч" in dl:
                if not re.search(r"\bPed\b", cl):
                    self.fire_hooks(cl); return
                x = self.calc(vals.get("x", 150)); y = self.calc(vals.get("y", 0))
                _m_ch_num = re.search(r"\bchel_(\d+)\b", line, re.I)
                self._cur_obj_tag = ""
                if _m_ch_num:
                    k_pl = f"chel_{_m_ch_num.group(1)}"
                elif "chel" not in self.objs:
                    k_pl = "chel"
                else:
                    sub_cnt = sum(1 for k_o, v_o in self.objs.items() if v_o.get("kind") == "Player" and k_o != "chel") + 1
                    k_pl = f"chel_{sub_cnt}"
                self.objs[k_pl] = {
                    "x": x, "y": y, "w": dip_w or 24.0, "h": dip_h or 54.0, "dt": dip_dt,
                    "vy": 0.0, "kind": "Player", "bot": (k_pl in ("chel_1", "chel_3")), "tag": k_pl, "_last_dir": ("a" if k_pl in ("chel_1", "chel_3") else "d"),
                    "vx": 0.0, "floor_y": (y if re.search(r"\[\s*[^\s\]]+\s+[^\s\]]+\s*\]", line) else -400.0), "nezogl": bool(re.search(r"\bnezogl\b", line, re.I)),
                    "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else (self._sched_paslop if getattr(self, "_sched_paslop", None) is not None else 100))
                }
                self._autoload_anime_60fps(k_pl)
                self.fire_hooks(cl); return
            if "удалить" in dl and ("name" in vals or "target" in vals):
                t = vals.get("name", vals.get("target", ""))
                if t.lower() == "chelhp": self.objs.pop("ChelHP", None)
                elif t.lower() == "chel": [self.objs.pop(k, None) for k in list(self.objs) if k.lower().startswith("chel")]
                else:
                    self.objs.pop(t, None)
                    for _k_del, _v_del in list(self.objs.items()):
                        if _v_del.get("tag", "").lower() == t.lower(): self.objs.pop(_k_del, None)
                self.fire_hooks(cl); return
            if "вывести" in dl and "text" in vals:
                self.logs = (self.logs + [vals["text"].strip('"')])[-5:]; return

    def closeEvent(self, e):
        self.timer.stop()
        e.accept()

    def showEvent(self, e):
        super().showEvent(e)
        if not getattr(self, "_started_once", False):
            self._started_once = True
            self.start_time = time.monotonic()
            for item in getattr(self, "timeline", []):
                item[0] = self.start_time + item[2]

    def tick(self):
        self._frame_hits = set()
        for _ob_r in self.objs.values():
            _rlen = int(_ob_r.get("_rched_len", 0))
            if _rlen > 0:
                _pts_r = _ob_r.setdefault("_rched_pts", [])
                _w_nr = float(_ob_r.get("w", 16.0))
                _h_nr = float(_ob_r.get("h", 16.0))
                _cx_r = float(_ob_r.get("x", 0.0)) + _w_nr * 0.5
                _cy_r = float(_ob_r.get("y", 0.0)) + _h_nr * 0.5
                if not _pts_r or abs(_pts_r[-1][0] - _cx_r) > 0.01 or abs(_pts_r[-1][1] - _cy_r) > 0.01:
                    _pts_r.append((_cx_r, _cy_r, _w_nr, _h_nr))
                    while len(_pts_r) > _rlen: _pts_r.pop(0)
                elif len(_pts_r) > 1:
                    _pts_r.pop(0)
        _now_dt = time.monotonic()
        _prev_dt = getattr(self, "_last_tick_ts", _now_dt - 0.016)
        self._last_tick_ts = _now_dt
        _dt_scale = max(0.5, min(2.0, (_now_dt - _prev_dt) * 60.0))
        self._sync_grand_coords()
        _t_ham = time.monotonic()
        for ha in list(getattr(self, "hamal_anims", [])):
            pr_h = min(1.0, max(0.0, (_t_ham - ha["t0"]) / ha["dur"]))
            if ha["kind"] == "bomkl":
                cur_b = ha["v0"] + (ha["v1"] - ha["v0"]) * (pr_h ** 0.75)
                self.vars["Bomkl"] = cur_b
                if hasattr(self, "hold_binds"):
                    for hk_b, hb_v in list(self.hold_binds.items()):
                        if hb_v[0] == "move":
                            self.hold_binds[hk_b] = ("move", cur_b if hb_v[1] >= 0 else -cur_b)
            elif ha["kind"] == "krowa":
                ob_t = ha["obj"]
                ob_t["_krowa_dx"] = ha["dx0"] + (ha["dx1"] - ha["dx0"]) * pr_h
                ob_t["_krowa_dy"] = ha["dy0"] + (ha["dy1"] - ha["dy0"]) * pr_h
            elif ha["kind"] == "grand":
                ob_t = ha["obj"]
                ob_t["_grand_ox"] = ha["ox0"] + (ha["ox1"] - ha["ox0"]) * pr_h
                ob_t["_grand_oy"] = ha["oy0"] + (ha["oy1"] - ha["oy0"]) * pr_h
            elif ha["kind"] == "obj":
                ob_t = ha["obj"]
                ob_t["w"] = ha["w0"] + (ha["w1"] - ha["w0"]) * pr_h
                ob_t["h"] = ha["h0"] + (ha["h1"] - ha["h0"]) * pr_h
                ang_n = ha["a0"] + (ha["a1"] - ha["a0"]) * pr_h
                ob_t["angle"] = ang_n; ob_t["dt"] = ang_n
                ob_t["x"] = ha["x0"] + (ha["x1"] - ha["x0"]) * pr_h
                ob_t["y"] = ha["y0"] + (ha["y1"] - ha["y0"]) * pr_h
                if "al1" in ha:
                    ob_t["alpha"] = ha["al0"] + (ha["al1"] - ha["al0"]) * pr_h
            if pr_h >= 1.0:
                self.hamal_anims.remove(ha)
        if not self.isVisible():
            self.timer.stop(); self.timeline = []; self.shake_t = 0
            if getattr(self, "_base_pos", None) and getattr(self, "studio_win", None):
                self.studio_win.move(self._base_pos); self._base_pos = None
            return
        now = time.monotonic()
        due = [item for item in getattr(self, "timeline", []) if now >= item[0]]
        if due:
            self.timeline = [item for item in self.timeline if now < item[0]]
            for item in due: self.schedule_line(item[1])
        # Удар ладонью (Drak) по шарикам bis и упругим объектам для ВСЕХ игроков (Chel, Chel_1...)
        for _hk_pl, _ho in list(self.objs.items()):
            if _ho.get("kind") != "Player": continue
            _h_until = _ho.get("drak_until", getattr(self, "drak_until", 0.0) if _hk_pl == "chel" else 0.0)
            if time.monotonic() < _h_until and not _ho.get("_swing_hit_done", False):
                _h_dir = -1.0 if _ho.get("_last_dir", "a" if _ho.get("bot") else getattr(self, "_last_move_key", "d")) == "a" else 1.0
                _hx_c = _ho["x"] + _ho["w"] * 0.5 + _h_dir * (_ho["w"] * 0.65)
                _hy_c = _ho["y"] + (_ho["h"] * 0.35 if _ho.get("crouching") else _ho["h"] * 0.62)
                for _bo in list(self.objs.values()):
                    if _bo is _ho or _bo.get("static"): continue
                    if False and (_bo.get("kind") == "Ball" or _bo.get("jbou", 0.0) > 0.0):
                        if getattr(self, "grand_items", None):
                            self.grand_items = [gi for gi in self.grand_items if gi[1] is not _bo]
                        _bx_c = _bo["x"] + _bo.get("w", 20.0) * 0.5
                        _by_c = _bo["y"] + _bo.get("h", 20.0) * 0.5
                        if abs(_bx_c - _hx_c) <= max(72.0, _ho["w"] * 1.5) and abs(_by_c - _hy_c) <= max(76.0, _ho["h"] * 0.95):
                            if _ho.get("crouching"):
                                _bo["vx"] = 11.8 * _h_dir; _bo["vy"] = 5.4
                            else:
                                _bo["vx"] = 8.6 * _h_dir; _bo["vy"] = 9.8
                            _bo["hold_pos"] = False; _ho["_swing_hit_done"] = True
                            if _hk_pl == "chel": self._swing_hit_done = True
                            break

        # Универсальная упругость jbou (с точным потолком jbou [ip Y] и защитой от пролёта сквозь стены/полы при jbou > 1)
        for _jb_k, _jbo in list(self.objs.items()):
            if _jbo.get("static"): continue
            _jb_val = float(_jbo.get("jbou", 0.0))
            _jb_tgt_y = _jbo.get("_jbou_target_y", None)
            _phys_active = bool(_jbo.get("_phys_on", False) or _jb_val > 0.0 or _jb_tgt_y is not None)
            if _phys_active:
                _prev_x = float(_jbo.get("x", 0.0))
                _prev_y = float(_jbo.get("y", 0.0))
                _jw = float(_jbo.get("w", 20.0))
                _jh = float(_jbo.get("h", 20.0))
                if _jbo.get("kind") != "Player":
                    _jbo["vy"] = max(-38.0, min(38.0, float(_jbo.get("vy", 0.0)) - 0.65))
                    _jbo["x"] = _prev_x + float(_jbo.get("vx", 0.0))
                    _jbo["y"] = _prev_y + float(_jbo["vy"])
                    _jbo["vx"] = float(_jbo.get("vx", 0.0)) * 0.992
                if _jbo["x"] <= 4.0 and _jbo.get("vx", 0.0) < 0:
                    _jbo["x"] = 4.0; _jbo["vx"] = abs(_jbo["vx"]) * max(0.5, min(1.35, _jb_val))
                elif _jbo["x"] + _jw >= self.width() - 4.0 and _jbo.get("vx", 0.0) > 0:
                    _jbo["x"] = self.width() - 4.0 - _jw; _jbo["vx"] = -abs(_jbo["vx"]) * max(0.5, min(1.35, _jb_val))

                def _calc_bounce_vy(surf_y, cur_vy, eff_coef, tgt_y):
                    if tgt_y is not None:
                        _dh = max(4.0, float(tgt_y) - float(surf_y))
                        return min(38.0, (2.0 * 0.65 * _dh) ** 0.5)
                    return min(38.0, abs(float(cur_vy)) * float(eff_coef))

                # Отскок от нижнего пола y=0
                if _jbo.get("kind") != "Player" and _jbo["y"] <= 0.0 and _jbo.get("vy", 0.0) <= 0.0:
                    _jbo["y"] = 0.0
                    _bvy = _calc_bounce_vy(0.0, _jbo.get("vy", 0.0), _jb_val, _jb_tgt_y)
                    _jbo["vy"] = _bvy if (_jb_tgt_y is not None or _bvy > 1.2) else 0.0
                    _jbo["_last_bounce_t"] = time.monotonic()

                # Анти-туннельная проверка по отрезку [_prev_y -> _jbo["y"]] и боковым стенкам zogl!
                for _pl_j in self.objs.values():
                    if _pl_j is _jbo or not _pl_j.get("solid") or _pl_j.get("kind") not in ("Platform", "Shape", "Ball"):
                        continue
                    _px1, _px2 = float(_pl_j["x"]), float(_pl_j["x"]) + float(_pl_j["w"])
                    _py1, _py2 = float(_pl_j["y"]), float(_pl_j["y"]) + float(_pl_j["h"])
                    _eff_jb = max(_jb_val, float(_pl_j.get("jbou", 0.0)))
                    _eff_tgt = _jb_tgt_y if _jb_tgt_y is not None else _pl_j.get("_jbou_target_y", None)

                    # 1) Падение сверху на крышку платформы (swept-пересечение _py2)
                    if (_jbo["x"] + _jw > _px1 + 2.0) and (_jbo["x"] < _px2 - 2.0):
                        if _jbo.get("vy", 0.0) <= 0.0 and _prev_y >= _py2 - 6.0 and _jbo["y"] <= _py2 + 4.0:
                            _jbo["y"] = _py2 + 0.5
                            _bvy = _calc_bounce_vy(_py2, _jbo.get("vy", 0.0), _eff_jb, _eff_tgt)
                            if _eff_tgt is not None or (_eff_jb > 0.0 and _bvy > 1.2):
                                _jbo["vy"] = _bvy
                                _jbo["_in_air"] = True
                                _jbo["_last_bounce_t"] = time.monotonic()
                                _pair_k = (_jbo.get("tag", "").lower(), _pl_j.get("tag", "").lower())
                                _now_fh = time.monotonic()
                                if _now_fh - getattr(self, "_pair_hit_ts", {}).get(_pair_k, 0.0) >= 0.20:
                                    if not hasattr(self, "_pair_hit_ts"): self._pair_hit_ts = {}
                                    self._pair_hit_ts[_pair_k] = _now_fh
                                    self._frame_hits.add(_pair_k)
                            else:
                                _jbo["vy"] = 0.0
                            continue
                        # 2) Удар снизу в потолок платформы
                        if _jbo.get("vy", 0.0) > 0.0 and (_prev_y + _jh) <= _py1 + 6.0 and (_jbo["y"] + _jh) >= _py1 - 2.0:
                            _jbo["y"] = _py1 - _jh - 0.5
                            _jbo["vy"] = -abs(_jbo["vy"]) * max(0.4, min(1.1, _eff_jb or 0.7))
                            _pair_k = (_jbo.get("tag", "").lower(), _pl_j.get("tag", "").lower())
                            _now_fh = time.monotonic()
                            if _now_fh - getattr(self, "_pair_hit_ts", {}).get(_pair_k, 0.0) >= 0.20:
                                if not hasattr(self, "_pair_hit_ts"): self._pair_hit_ts = {}
                                self._pair_hit_ts[_pair_k] = _now_fh
                                self._frame_hits.add(_pair_k)
                            continue

                    # 3) Удар сбоку в стену (pekbatch / zogl) — защита от пролёта насквозь при большой скорости!
                    if (_jbo["y"] + _jh > _py1 + 3.0) and (_jbo["y"] < _py2 - 3.0):
                        if _jbo.get("vx", 0.0) > 0.0 and (_prev_x + _jw) <= _px1 + 8.0 and (_jbo["x"] + _jw) >= _px1:
                            _jbo["x"] = _px1 - _jw - 0.5
                            _jbo["vx"] = -abs(_jbo["vx"]) * max(0.5, min(1.25, _eff_jb or 0.85))
                            _pair_k = (_jbo.get("tag", "").lower(), _pl_j.get("tag", "").lower())
                            _now_fh = time.monotonic()
                            if _now_fh - getattr(self, "_pair_hit_ts", {}).get(_pair_k, 0.0) >= 0.20:
                                if not hasattr(self, "_pair_hit_ts"): self._pair_hit_ts = {}
                                self._pair_hit_ts[_pair_k] = _now_fh
                                self._frame_hits.add(_pair_k)
                        elif _jbo.get("vx", 0.0) < 0.0 and _prev_x >= _px2 - 8.0 and _jbo["x"] <= _px2:
                            _jbo["x"] = _px2 + 0.5
                            _jbo["vx"] = abs(_jbo["vx"]) * max(0.5, min(1.25, _eff_jb or 0.85))
                            _pair_k = (_jbo.get("tag", "").lower(), _pl_j.get("tag", "").lower())
                            _now_fh = time.monotonic()
                            if _now_fh - getattr(self, "_pair_hit_ts", {}).get(_pair_k, 0.0) >= 0.20:
                                if not hasattr(self, "_pair_hit_ts"): self._pair_hit_ts = {}
                                self._pair_hit_ts[_pair_k] = _now_fh
                                self._frame_hits.add(_pair_k)
        if getattr(self, "_obj_actions", None):
            _sc_map = {17: "w", 31: "s", 30: "a", 32: "d", 33: "f", 19: "r", 18: "e"}
            _active_names = {_sc_map[sc] for sc in getattr(self, "_held_scans", set()) if sc in _sc_map}
            for _hk_o in list(self.keys):
                _active_names.add(_pekap_key_name(_hk_o).lower())
            for _ob_tag_a, _kmap_a in self._obj_actions.items():
                for _kn_o in _active_names:
                    if _kn_o in _kmap_a:
                        _it_a = _kmap_a[_kn_o]
                        _aw, _av = _it_a[0], _it_a[1]
                        _is_koja = _it_a[2] if len(_it_a) > 2 else False
                        _sp_o = float(self.vars.get("Bomkl", abs(_av)))
                        for _ok_t, _ob_t in self.objs.items():
                            if _ob_t.get("tag", "").lower() == _ob_tag_a or ("/" not in _ob_tag_a and _ob_t.get("tag", "").lower().split("/")[0] == _ob_tag_a):
                                _lim_w = _ob_t.get("solid", True)
                                if _aw == "perdia": _ob_t["x"] = min(float(self.width() - _ob_t.get("w", 20) - 4), _ob_t["x"] + _sp_o) if _lim_w else (_ob_t["x"] + _sp_o)
                                elif _aw == "vpekrid": _ob_t["x"] = max(4.0, _ob_t["x"] - _sp_o) if _lim_w else (_ob_t["x"] - _sp_o)
                                elif _is_koja and _aw == "pekjump":
                                    _ob_t["y"] = min(float(self.height() - _ob_t.get("h", 20) - 4), _ob_t["y"] + abs(_av) * 4.5) if _lim_w else (_ob_t["y"] + abs(_av) * 4.5)
                                    _ob_t["vy"] = 0.0
                                elif _is_koja and _aw == "prisel":
                                    _ob_t["y"] = max(0.0, _ob_t["y"] - abs(_av) * 4.5) if _lim_w else (_ob_t["y"] - abs(_av) * 4.5)
                                    _ob_t["vy"] = 0.0
        for _oname, o in list(self.objs.items()):
            if o["kind"] == "Player":
                if _oname != "chel":
                    _pb_t = getattr(self, "_player_binds", {}).get(_oname, {}).get("hold", {})
                    _md_sub, _cr_sub = 0, False
                    for _hk_s in list(self.keys):
                        _kn_s = _pekap_key_name(_hk_s).lower()
                        if _hk_s == Qt.Key_Left: _kn_s = "left"
                        elif _hk_s == Qt.Key_Right: _kn_s = "right"
                        elif _hk_s == Qt.Key_Up: _kn_s = "up"
                        elif _hk_s == Qt.Key_Down: _kn_s = "down"
                        if _kn_s in _pb_t:
                            if _pb_t[_kn_s][0] == "move":
                                _sp_s = float(self.vars.get("Bomkl", abs(_pb_t[_kn_s][1]))) * _dt_scale * (1.0 if _pb_t[_kn_s][1] >= 0 else -1.0)
                                o["x"] = max(4.0, min(float(self.width() - o["w"] - 4), o["x"] + _sp_s))
                                _md_sub = 1 if _sp_s > 0 else -1
                                o["_last_dir"] = "d" if _sp_s > 0 else "a"
                            elif _pb_t[_kn_s][0] == "crouch":
                                _cr_sub = True
                    o["move_dir"] = _md_sub; o["crouching"] = _cr_sub
                    _sub_surf = (o.get("floor_y", -400.0) > -399.0 and abs(o["y"] - o["floor_y"]) <= 3.0 and o.get("vy", 0.0) <= 0.2) or any(ob_s is not o and ob_s.get("solid") and ob_s.get("kind") in ("Platform", "Ball", "Shape") and (o["x"] + o["w"] > ob_s["x"] + 2) and (o["x"] < ob_s["x"] + ob_s["w"] - 2) and abs(o["y"] - (ob_s["y"] + ob_s["h"])) <= 3.0 and o.get("vy", 0.0) <= 0.2 for ob_s in self.objs.values())
                    _sub_air = not _sub_surf
                    if o.get("_was_air") and not _sub_air: o["_land_until"] = time.monotonic() + 0.20
                    o["_was_air"] = _sub_air; o["_in_air"] = _sub_air
                if not o.get("bot"):
                    crouch_now = False
                    from PySide6.QtGui import QKeySequence
                    move_dir_tick = 0
                    _c0_b = getattr(self, "_player_binds", {}).get("chel", {"hold": {}, "key": {}})
                    _sub_keys = {k_s for pid_s, bd_s in getattr(self, "_player_binds", {}).items() if pid_s != "chel" for k_s in (list(bd_s["hold"].keys()) + list(bd_s["key"].keys()))}
                    active_keys = sorted([k_i for k_i in self.keys if (_pekap_key_name(k_i).lower() in _c0_b["hold"] or _pekap_key_name(k_i).lower() not in _sub_keys)], key=lambda k_i: 1 if _pekap_key_name(k_i).lower() == getattr(self, "_last_move_key", "") else 0)
                    for hk in active_keys:
                        kn_h = _pekap_key_name(hk).lower()
                        hb = getattr(self, "hold_binds", {}).get(kn_h)
                        if hb:
                            if hb[0] == "move": _sp_m = float(self.vars.get("Bomkl", abs(hb[1]))) * _dt_scale * (1.0 if hb[1] >= 0 else -1.0); o["x"] = max(4.0, min(float(self.width() - o["w"] - 4), o["x"] + _sp_m)); move_dir_tick = (1 if _sp_m > 0 else -1); o["vx"] = 0.0; o["_last_dir"] = ("d" if _sp_m > 0 else "a"); self._last_move_key = o["_last_dir"]
                            elif hb[0] == "crouch": crouch_now = True
                    if move_dir_tick == 0 and abs(o.get("vx", 0.0)) > 0.08:
                        o["x"] = max(4.0, min(float(self.width() - o["w"] - 4), o["x"] + o["vx"]))
                        o["vx"] *= o.get("_slide_decay", 0.90)
                        if abs(o["vx"]) <= 0.08: o["vx"] = 0.0
                    on_surf = (o.get("floor_y", -400.0) > -399.0 and abs(o["y"] - o["floor_y"]) <= 4.0 and abs(o.get("vy", 0.0)) <= 0.8)
                    if not on_surf:
                        for ok_s, ob_s in self.objs.items():
                            if ob_s is not o and ob_s.get("solid") and ob_s.get("kind") in ("Platform", "Ball", "Shape"):
                                if (o["x"] + o["w"] > ob_s["x"] + 2) and (o["x"] < ob_s["x"] + ob_s["w"] - 2):
                                    if abs(o["y"] - (ob_s["y"] + ob_s["h"])) <= 8.0 and abs(o.get("vy", 0.0)) <= 0.8:
                                        on_surf = True; break
                    in_air_now = not on_surf
                    if o.get("_was_air") and not in_air_now: o["_land_until"] = time.monotonic() + 0.20
                    o["_was_air"] = in_air_now; o["_in_air"] = in_air_now
                    is_dipma_now = (move_dir_tick == 0 and not crouch_now and not in_air_now)
                    if is_dipma_now and not o.get("_was_dipma", True):
                        self.hamal_anims = [h for h in getattr(self, "hamal_anims", []) if h.get("kind") != "bomkl"]
                        self.timeline = [it for it in getattr(self, "timeline", []) if "bomkl" not in it[1].lower()]
                        self.fire_hooks("Dipma")
                    o["_was_dipma"] = is_dipma_now
                    o["crouching"] = crouch_now; o["move_dir"] = move_dir_tick
                if False and o.get("bot"):
                    o["ai"] = o.get("ai", 40) - 1
                    if o["ai"] <= 0:
                        o["dir"] = random.choice([-1, 0, 1]); o["ai"] = random.randint(30, 90)
                        if o["vy"] == 0 and random.random() < 0.4: o["vy"] = 11
                    o["x"] = max(10, min(self.width() - 30, o["x"] + o.get("dir", 0) * 3))
            if False and o.get("kind") == "Ball":
                bvx = float(o.get("vx", 0.0))
                bvy = float(o.get("vy", 0.0))
                if not o.get("hold_pos", True) and (abs(bvx) > 0.05 or o.get("y", 0.0) > 0.1 or bvy > 0.05):
                    o["x"] += bvx
                    o["y"] = max(0.0, o.get("y", 0.0) + bvy)
                    if o["y"] > 0.0:
                        o["vy"] = bvy - 0.55
                    else:
                        o["vy"] = 0.0
                    o["vx"] = bvx * 0.985
                    if o["x"] <= 4.0:
                        o["x"] = 4.0; o["vx"] = abs(o["vx"]) * 0.75
                    elif o["x"] + o["w"] >= self.width() - 4.0:
                        o["x"] = float(self.width() - o["w"] - 4.0); o["vx"] = -abs(o["vx"]) * 0.75
            if o.get("kind") not in ("Platform", "Ball", "HP", "Print", "PrintObj", "Timer", "ButtonObj", "CountdownObj") and o.get("_phys_on", True): o["y"] += o["vy"]; o["vy"] -= 0.7
            fl_lim = o.get("floor_y", -400.0)
            if o["y"] <= fl_lim + 0.8 and o["vy"] <= 0: o["y"], o["vy"] = fl_lim, 0.0
            pad_p = 14.0 if (o.get("kind") == "Player" and o["w"] > 32.0) else 2.0
            for pl in [x for x in self.objs.values() if x.get("kind") == "Platform" and x.get("solid", True)]:
                ox1, ox2 = o["x"] + pad_p, o["x"] + o["w"] - pad_p
                px1, px2 = pl["x"], pl["x"] + pl["w"]
                top_p = pl["y"] + pl["h"]
                if ox2 > px1 + 2.0 and ox1 < px2 - 2.0:
                    if o["vy"] <= 0 and (top_p - 8.0 <= o["y"] <= top_p + 4.0):
                        _pjb = max(float(o.get("jbou", 0.0)), float(pl.get("jbou", 0.0)))
                        _ptgt = o.get("_jbou_target_y") if o.get("_jbou_target_y") is not None else pl.get("_jbou_target_y")
                        if _ptgt is not None:
                            o["y"] = top_p + 1.0; o["vy"] = min(38.0, (2.0 * 0.7 * max(4.0, float(_ptgt) - top_p)) ** 0.5); o["_last_bounce_t"] = time.monotonic()
                        elif _pjb > 0.0 and abs(o["vy"]) * _pjb > 2.2:
                            o["y"] = top_p + 1.0; o["vy"] = min(38.0, abs(o["vy"]) * _pjb); o["_last_bounce_t"] = time.monotonic()
                        else:
                            o["y"], o["vy"] = top_p, 0.0
                        continue
                if o.get("kind") == "Player":
                    if (o["y"] + o["h"] > pl["y"] + 4.0) and (o["y"] < top_p - 6.0):
                        if ox2 > px1 and ox1 < px2:
                            if (ox1 + ox2) * 0.5 < (px1 + px2) * 0.5:
                                o["x"] = px1 - (o["w"] - pad_p)
                            else:
                                o["x"] = px2 - pad_p
                            o["vx"] = 0.0
            if o.get("kind") == "Player":
                pad_b = 14.0 if o["w"] > 32.0 else 2.0
                for bl in [x for x in self.objs.values() if x.get("kind") == "Ball" and x.get("solid", True)]:
                    ox1, ox2 = o["x"] + pad_b, o["x"] + o["w"] - pad_b
                    bx1, bx2 = bl["x"], bl["x"] + bl["w"]
                    top_b = bl["y"] + bl["h"]
                    if ox2 > bx1 + 2.0 and ox1 < bx2 - 2.0:
                        if o["vy"] <= 0 and abs(o["y"] - top_b) <= 14.0:
                            o["y"], o["vy"] = top_b, 0.0
                            continue
                    if (o["y"] + o["h"] > bl["y"] + 3.0) and (o["y"] < top_b - 5.0):
                        if ox2 > bx1 and ox1 < bx2:
                            if (ox1 + ox2) * 0.5 < (bx1 + bx2) * 0.5:
                                o["x"] = bx1 - (o["w"] - pad_b)
                            else:
                                o["x"] = bx2 - pad_b
                            o["vx"] = 0.0

        # Обновляем мировые координаты предметов в руке (grand_items) для честных коллизий ~>
        if getattr(self, "grand_items", None) and "chel" in self.objs:
            _pl_g = self.objs["chel"]
            _dh_g = -1.0 if getattr(self, "_last_move_key", "d") == "a" else 1.0
            _px_g = (0.14 if _pl_g.get("crouching") else (0.10 if _pl_g.get("_in_air") else 0.04)) * _dh_g
            _py_g = 0.76 if _pl_g.get("crouching") else (0.58 if _pl_g.get("_in_air") else 0.67)
            _def_ox, _def_oy = getattr(self, "grand_offset", [0.0, 0.0])
            for _gk_i, _gi_v in self.grand_items.items():
                _gw_i, _gh_i = float(_gi_v.get("w", 20.0)), float(_gi_v.get("h", 20.0))
                _cx_i = _pl_g["x"] + _pl_g["w"] * (0.5 + _px_g) + _gi_v.get("ox", _def_ox) * _dh_g
                _cy_i = _pl_g["y"] + _pl_g["h"] * (1.0 - _py_g) - _gi_v.get("oy", _def_oy)
                _gi_v["_wx"] = _cx_i - _gw_i * 0.5
                _gi_v["_wy"] = _cy_i - _gh_i * 0.5
        # Универсальная обработка стрелочки ~> (действие при соприкосновении любых двух объектов A ~> B или игрока с объектом)
        for ev_c, act_c in list(getattr(self, "event_hooks", [])):
            if "~>" not in ev_c or "prepek(" in ev_c.lower():
                continue
            left_s, right_s = [x.strip() for x in ev_c.split("~>", 1)]
            ll = left_s.lower()
            _rs_t_low = right_s.strip().lower()
            _req_grand_t = ("grand" in _rs_t_low)
            tgt_tag = _rs_t_low.split()[0] if _rs_t_low else ""
            m_src_only = re.match(r"^((?:bis|pekstand|pekbatch|recpek)(?:/\d+)?)(?:\s|$)", ll.strip(), re.I)
            if m_src_only:
                _s_tag_o = m_src_only.group(1).lower()
                _s_objs = [o_s for o_s in self.objs.values() if o_s.get("tag", "").lower() == _s_tag_o or ("/" not in _s_tag_o and o_s.get("tag", "").lower().split("/")[0] == _s_tag_o)]
                _t_objs = [o_t for o_t in self.objs.values() if o_t.get("tag", "").lower() == tgt_tag or ("/" not in tgt_tag and o_t.get("tag", "").lower().split("/")[0] == tgt_tag)]
                _overlap_now = False
                for _so in _s_objs:
                    for _to in _t_objs:
                        if _so is _to: continue
                        if (_so["x"] + _so.get("w", 20.0) + 3.0 >= _to["x"] and _so["x"] - 3.0 <= _to["x"] + _to.get("w", 20.0)
                            and _so["y"] + _so.get("h", 20.0) + 3.0 >= _to["y"] and _so["y"] - 3.0 <= _to["y"] + _to.get("h", 20.0)):
                            _overlap_now = True; break
                    if _overlap_now: break
                if not hasattr(self, "_pair_inside"): self._pair_inside = {}
                if _overlap_now:
                    _now_pi = time.monotonic()
                    if not hasattr(self, "_pair_last_t"): self._pair_last_t = {}
                    if not self._pair_inside.get(ev_c, False) and (_now_pi - self._pair_last_t.get(ev_c, 0.0)) >= 0.22:
                        self._pair_inside[ev_c] = True
                        self._pair_last_t[ev_c] = _now_pi
                        if "seksha" not in act_c.lower() and "dipaut" not in act_c.lower():
                            self.run_line(act_c)
                        else:
                            self.schedule_line(act_c)
                else:
                    self._pair_inside[ev_c] = False
                continue
            who_k = "chel_1" if "chel_1" in ll else "chel"
            pl_a = self.objs.get(who_k)
            if not pl_a:
                continue
            # Проверка направления, если указано vpekrid или perdia
            if "dipma" in ll:
                if pl_a.get("move_dir", 0) != 0:
                    continue
            else:
                if "vpekrid" in ll and (pl_a.get("move_dir", 0) > 0 or pl_a.get("_last_dir", "d") == "d"):
                    continue
                if "perdia" in ll and (pl_a.get("move_dir", 0) < 0 or pl_a.get("_last_dir", "d") == "a"):
                    continue
            # Проверка состояния/действия (Prisel, Drak, pekjump)
            act_ok = True
            if "prisel" in ll:
                act_ok = bool(pl_a.get("crouching", False))
            if act_ok and "drak" in ll:
                _du_a = pl_a.get("drak_until", getattr(self, "drak_until", 0.0) if who_k == "chel" else 0.0)
                act_ok = (time.monotonic() < _du_a)
            if act_ok and "pekjump" in ll:
                act_ok = (abs(float(pl_a.get("vy", 0.0))) > 0.25 or float(pl_a.get("y", 0.0)) > 45.0)
            if not act_ok:
                continue
            # Если слева от ~> указан конкретный объект (например bis/2), проверяем пересечение его квадрата с целью:
            m_src_tag = re.search(r"\b((?:bis|pekstand|pekbatch)/\d+)\b", ll)
            src_tag = m_src_tag.group(1) if m_src_tag else ""
            if src_tag:
                src_ob = next((o_s for o_s in self.objs.values() if o_s.get("tag", "").lower() == src_tag), None)
                if src_ob:
                    px1, py1 = src_ob["x"], src_ob["y"]
                    px2, py2 = src_ob["x"] + src_ob.get("w", 20.0), src_ob["y"] + src_ob.get("h", 20.0)
                elif src_tag in getattr(self, "grand_items", {}):
                    gi_s = self.grand_items[src_tag]
                    px1, py1 = gi_s.get("_wx", 0.0), gi_s.get("_wy", 0.0)
                    px2, py2 = px1 + gi_s.get("w", 20.0), py1 + gi_s.get("h", 20.0)
                else:
                    continue
            else:
                pad_x = 95.0 if "drak" in ll else 28.0
                pad_y = 95.0 if "drak" in ll else 28.0
                px1, py1 = pl_a["x"] - pad_x, pl_a["y"] - pad_y
                px2, py2 = pl_a["x"] + pl_a["w"] + pad_x, pl_a["y"] + pl_a["h"] + pad_y
            for ob_t in list(self.objs.values()):
                if ob_t is pl_a:
                    continue
                ob_id_l = ob_t.get("tag", "").lower()
                if ob_id_l == tgt_tag or (tgt_tag in ("bis", "pekstand", "pekbatch") and ob_id_l.startswith(tgt_tag)):
                    if (_req_grand_t and not ob_t.get("_grand_owner")) or (not _req_grand_t and ob_t.get("_grand_owner")):
                        continue
                    bx1, by1 = ob_t["x"], ob_t["y"]
                    bx2, by2 = ob_t["x"] + ob_t.get("w", 20.0), ob_t["y"] + ob_t.get("h", 20.0)
                    if px2 >= bx1 and px1 <= bx2 and py2 >= by1 and py1 <= by2:
                        if not hasattr(self, "_arrow_cd"): self._arrow_cd = {}
                        _k_cd = ev_c
                        _swing_id = pl_a.get("drak_until", getattr(self, "drak_until", 0.0)) if "drak" in ll else round(time.monotonic() * 4)
                        if self._arrow_cd.get(_k_cd) != _swing_id:
                            self._arrow_cd[_k_cd] = _swing_id
                            pl_a["_hit_ball_ok"] = True
                            if "seksha" not in act_c.lower() and "dipaut" not in act_c.lower():
                                self.run_line(act_c)
                            else:
                                self.schedule_line(act_c)
                        break

        for _sk_pl, pl_s in list(self.objs.items()):
            if pl_s.get("kind") != "Player": continue
            _du_s = pl_s.get("drak_until", getattr(self, "drak_until", 0.0) if _sk_pl == "chel" else 0.0)
            if time.monotonic() < _du_s and not pl_s.get("_hook_swing_done", False):
                pl_s["_hook_swing_done"] = True
                dir_s = -1.0 if pl_s.get("_last_dir", "a" if pl_s.get("bot") else getattr(self, "_last_move_key", "d")) == "a" else 1.0
                st_x1 = (pl_s["x"] - 25.0) if dir_s > 0 else (pl_s["x"] - 115.0)
                st_x2 = (pl_s["x"] + pl_s["w"] + 115.0) if dir_s > 0 else (pl_s["x"] + pl_s["w"] + 25.0)
                who_lbl = "Chel" if _sk_pl == "chel" else _sk_pl
                for bl_o in list(self.objs.values()):
                    if bl_o.get("kind") == "Ball":
                        if st_x2 >= bl_o["x"] and st_x1 <= bl_o["x"] + bl_o["w"] and abs(bl_o["y"] - pl_s["y"]) <= 95.0:
                            b_lbl = bl_o.get("tag", "bis/1")
                            side_w = "perdia" if dir_s > 0 else "vpekrid"
                            self.fire_hooks(f"{who_lbl} {side_w} Drak ~> {b_lbl}")
                            self.fire_hooks(f"{who_lbl} {side_w} Drak ~> bis")
            elif time.monotonic() >= _du_s:
                if pl_s.get("_hook_swing_done", False) and not pl_s.get("_hit_ball_ok", False):
                    for _ev_e, _act_e in list(getattr(self, "else_hooks", [])):
                        if "drak" in _ev_e.lower():
                            if "seksha" not in _act_e.lower() and "dipaut" not in _act_e.lower():
                                self.run_line(_act_e)
                            else:
                                self.schedule_line(_act_e)
                pl_s["_hit_ball_ok"] = False
                pl_s["_hook_swing_done"] = False
        for ev_c, act_c in list(getattr(self, "event_hooks", [])):
            m_ev_gr = re.match(r"^(\S+)\s+Grand\s+\[\s*(-?[0-9.]+)\s+(-?[0-9.]+)\s*\]$", ev_c.strip(), re.I)
            if m_ev_gr:
                _tg_g = m_ev_gr.group(1).lower()
                _gox_t, _goy_t = float(m_ev_gr.group(2)), float(m_ev_gr.group(3))
                if not hasattr(self, "_xy_cd"): self._xy_cd = {}
                _in_gr_z = False
                for _ok_g, _ob_g in list(self.objs.items()):
                    if _ob_g.get("_grand_owner") and (_ob_g.get("tag", "").lower() == _tg_g or _tg_g in _ok_g.lower()):
                        if _ob_g.get("_grand_owner") and not any(h.get("obj") is _ob_g for h in getattr(self, "hamal_anims", [])) and abs(float(_ob_g.get("_grand_ox", 0.0)) - _gox_t) <= 3.0 and abs(float(_ob_g.get("_grand_oy", 0.0)) - _goy_t) <= 3.0:
                            _in_gr_z = True
                            if not self._xy_cd.get(ev_c, False):
                                self._xy_cd[ev_c] = True
                                self.fire_hooks(ev_c)
                            break
                if not _in_gr_z:
                    self._xy_cd[ev_c] = False
                continue
            m_ev_var = re.match(r"^([A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*(?:/\d+)?)\s*(==|=|!=|>=|<=|>|<)\s*(.+)$", ev_c.strip())
            if m_ev_var and "~>" not in ev_c and "[" not in ev_c:
                _vn_e = " ".join(m_ev_var.group(1).split())
                _op_e = m_ev_var.group(2)
                _rhs_e = self.calc(m_ev_var.group(3))
                _lhs_e = float(self.vars.get(_vn_e, 0.0))
                _cond_ok = (abs(_lhs_e - _rhs_e) < 1e-6) if _op_e in ("=", "==") else ((abs(_lhs_e - _rhs_e) >= 1e-6) if _op_e == "!=" else ((_lhs_e >= _rhs_e) if _op_e == ">=" else ((_lhs_e <= _rhs_e) if _op_e == "<=" else ((_lhs_e > _rhs_e) if _op_e == ">" else (_lhs_e < _rhs_e)))))
                if not hasattr(self, "_var_hook_cd"): self._var_hook_cd = {}
                if _cond_ok:
                    if not self._var_hook_cd.get(ev_c, False):
                        self._var_hook_cd[ev_c] = True
                        if "seksha" not in act_c.lower() and "dipaut" not in act_c.lower():
                            self.run_line(act_c)
                        else:
                            self.schedule_line(act_c)
                else:
                    self._var_hook_cd[ev_c] = False
                continue
            m_ev_xy = re.match(r"^(\S+)\s+\[\s*(ip|-?[0-9.]+)\s+(an|-?[0-9.]+)\s*\]$", ev_c.strip(), re.I)
            if m_ev_xy:
                t_nm_ev = m_ev_xy.group(1).lower()
                _raw_xe, _raw_ye = m_ev_xy.group(2).lower(), m_ev_xy.group(3).lower()
                tx_ev = None if _raw_xe == "ip" else float(_raw_xe)
                ty_ev = None if _raw_ye == "an" else float(_raw_ye)
                if not hasattr(self, "_xy_cd"): self._xy_cd = {}
                in_zone_any = False
                for ok_ev, ob_ev in list(self.objs.items()):
                    if ob_ev.get("tag", "").lower() == t_nm_ev or t_nm_ev in ok_ev.lower():
                        _x_ok = True if tx_ev is None else (abs(ob_ev["x"] - tx_ev) <= 28.0 or abs(ob_ev["x"] + ob_ev.get("w", 20)*0.5 - tx_ev) <= 28.0)
                        _y_ok = True if ty_ev is None else (abs(ob_ev["y"] - ty_ev) <= 15.0)
                        if (time.monotonic() - ob_ev.get("_spawn_t", 0.0) > 0.15) and _x_ok and _y_ok:
                            in_zone_any = True
                            if not self._xy_cd.get(ev_c, False):
                                self._xy_cd[ev_c] = True
                                self.fire_hooks(ev_c)
                            break
                if not in_zone_any:
                    self._xy_cd[ev_c] = False
        if getattr(self, "shake_t", 0) > 0 and getattr(self, "shake_win", False):
            if time.monotonic() >= getattr(self, "shake_end", 0): self.shake_t = 0
            tgt = getattr(self, "studio_win", self)
            if not getattr(self, "_base_pos", None): self._base_pos = tgt.pos()
            amp = self.shake_p * 4.0; dx, dy = int(random.uniform(-amp, amp)), int(random.uniform(-amp, amp))
            tgt.move(self._base_pos.x() + dx, self._base_pos.y() + dy)
            if self.shake_t == 0 and getattr(self, "_base_pos", None): tgt.move(self._base_pos); self._base_pos = None
        if getattr(self, "_mouse_idle_binds", None) and getattr(self, "_mouse_pos", None) is not None:
            _now_mt = time.monotonic()
            _m_start = getattr(self, "_mouse_only_start", 0.0)
            _m_last = getattr(self, "_last_mouse_move_t", 0.0)
            if _m_start > 0.0 and (_now_mt - _m_last) < 1.2:
                _elapsed_m = _now_mt - _m_start
                _mx_w = float(self._mouse_pos.x())
                _my_w = float(self.height()) - float(self._mouse_pos.y())
                for _mb in self._mouse_idle_binds:
                    if _elapsed_m >= _mb["sec"]:
                        if not _mb["active"]:
                            _mb["active"] = True
                            self.logs = (self.logs + [f"Мышь ({_mb['sec']:.0f}с): управление {_mb['target']} курсором!"])[-3:]
                        _t_nm = _mb["target"]
                        _md = _mb["mode"]
                        for _ok_m, _ob_m in self.objs.items():
                            if _ob_m.get("tag", "").lower() == _t_nm or ("/" not in _t_nm and _ob_m.get("tag", "").lower().split("/")[0] == _t_nm):
                                _ow_m, _oh_m = float(_ob_m.get("w", 20.0)), float(_ob_m.get("h", 20.0))
                                if _md in ("all", "perdia", "vpekrid"):
                                    _ob_m["x"] = max(4.0, min(float(self.width() - _ow_m - 4), _mx_w - _ow_m * 0.5))
                                if _md in ("all", "pekjump", "prisel"):
                                    _ob_m["y"] = max(0.0, min(float(self.height() - _oh_m - 4), _my_w - _oh_m * 0.5))
                                    _ob_m["vy"] = 0.0
        self.update()

    def mouseMoveEvent(self, e):
        _now_m = time.monotonic()
        if getattr(self, "_last_kb_time", 0.0) > getattr(self, "_mouse_only_start", 0.0) or getattr(self, "_mouse_only_start", 0.0) == 0.0:
            self._mouse_only_start = _now_m
        self._last_mouse_move_t = _now_m
        self._mouse_pos = e.position()
        if getattr(self, "_drag_pecpek", None):
            _dk, _ox, _oy = self._drag_pecpek
            if _dk in self.objs:
                self.objs[_dk]["x"] = e.position().x() - _ox
                self.objs[_dk]["y"] = (float(self.height()) - e.position().y()) - _oy
        self.update()

    def mouseReleaseEvent(self, e):
        if e.button() == Qt.LeftButton and getattr(self, "_drag_pecpek", None):
            self._drag_pecpek = None
        super().mouseReleaseEvent(e)

    def mousePressEvent(self, e):
        m_map = {Qt.LeftButton: "lmb", Qt.RightButton: "rmb", Qt.MiddleButton: "mmb"}
        mn = m_map.get(e.button())
        if mn == "lmb":
            _mx_b = e.position().x()
            _my_b = float(self.height()) - e.position().y()
            for _bk_i, _bo_i in reversed(list(self.objs.items())):
                if _bo_i.get("kind") == "ButtonObj":
                    if (_bo_i["x"] <= _mx_b <= _bo_i["x"] + _bo_i["w"]) and (_bo_i["y"] <= _my_b <= _bo_i["y"] + _bo_i["h"]):
                        _b_txt = _bo_i.get("text", "")
                        _b_tg = _bo_i.get("tag", "kojacha")
                        self.fire_hooks(f'Kojacha "{_b_txt}"')
                        self.fire_hooks(f"Kojacha {_b_txt}")
                        self.fire_hooks(_b_tg)
                        self.update()
                        return
            _mx_p = e.position().x()
            _my_p = float(self.height()) - e.position().y()
            for _pk_k, _pk_o in reversed(list(self.objs.items())):
                if (_pk_o.get("pkind") == "pecpek" or _pk_o.get("tag") == "pecpek" or (_pk_o.get("photo_src") and _pk_o.get("kind") != "Player" and _pk_o.get("y", 0) > 10)):
                    if (_pk_o["x"] - 8 <= _mx_p <= _pk_o["x"] + _pk_o["w"] + 8) and (_pk_o["y"] - 8 <= _my_p <= _pk_o["y"] + _pk_o["h"] + 8):
                        self._drag_pecpek = (_pk_k, _mx_p - _pk_o["x"], _my_p - _pk_o["y"])
                        self._last_pecpek_key = _pk_k
                        break
        if mn:
            self._sync_grand_coords()
            for _ev_m, _act_m in list(getattr(self, "event_hooks", [])):
                if "~>" in _ev_m and f"prepek({mn})" in _ev_m.lower():
                    _ls_m, _rs_m = [x.strip() for x in _ev_m.split("~>", 1)]
                    _ll_m, _tgt_m = _ls_m.lower(), _rs_m.strip().lower()
                    _m_stm = re.search(r"\b((?:bis|pekstand|pekbatch)/\d+)\b", _ll_m)
                    _stag_m = _m_stm.group(1) if _m_stm else ""
                    _hit_m2 = False
                    if _stag_m:
                        _sobm = next((o_s for o_s in self.objs.values() if o_s.get("tag", "").lower() == _stag_m), None)
                        if _sobm:
                            _x1, _y1 = _sobm["x"], _sobm["y"]
                            _x2, _y2 = _x1 + _sobm.get("w", 20.0), _y1 + _sobm.get("h", 20.0)
                        elif _stag_m in getattr(self, "grand_items", {}):
                            _gism = self.grand_items[_stag_m]
                            _x1, _y1 = _gism.get("_wx", 0.0), _gism.get("_wy", 0.0)
                            _x2, _y2 = _x1 + _gism.get("w", 20.0), _y1 + _gism.get("h", 20.0)
                        else:
                            _x1 = _y1 = _x2 = _y2 = -9999.0
                        for _obtm in list(self.objs.values()):
                            if _obtm.get("tag", "").lower() == _tgt_m:
                                _bx1, _by1 = _obtm["x"], _obtm["y"]
                                _bx2, _by2 = _bx1 + _obtm.get("w", 20.0), _by1 + _obtm.get("h", 20.0)
                                if _x2 >= _bx1 and _x1 <= _bx2 and _y2 >= _by1 and _y1 <= _by2:
                                    _hit_m2 = True
                                    break
                    if _hit_m2:
                        if "hamal" not in _act_m.lower() and "seksha" not in _act_m.lower() and "dipaut" not in _act_m.lower(): self.run_line(_act_m)
                        else: self.schedule_line(_act_m)
                    else:
                        self.fire_else_hooks(_ev_m)
            self.update()
        if mn and getattr(self, "key_binds", {}).get(mn, (None,))[0] == "drak":
            _has_b_srv = any("_ball" in v for v in getattr(self, "action_pixmaps_src", {}).values()); self._is_serving = _has_b_srv; _srv_dur = 0.85 if _has_b_srv else 0.30; self.drak_until = time.monotonic() + _srv_dur; self._drak_dur = _srv_dur; self._swing_hit_done = False; self.fire_hooks("Drak")
            self.update()
        if mn and mn in getattr(self, "pickup_keys", set()):
            _mpos = e.position()
            for ok_id, ob in list(self.objs.items()):
                _sx_m = float(ob.get("x", 0.0))
                _sy_m = float(self.height()) - float(ob.get("y", 0.0)) - float(ob.get("h", 16.0))
                _hit_m = QRectF(_sx_m - 36, _sy_m - 36, float(ob.get("w", 16.0)) + 72, float(ob.get("h", 16.0)) + 72).contains(_mpos)
                if (ob.get("pickup") or (mn in getattr(self, "pickup_keys", set()) and ob.get("kind") == "Ball")) and not ob.get("_pickup_disabled", False) and not ob.get("_grand_owner") and (ob.get("_hovered") or _hit_m):
                    ox_p, oy_p = int(ob["x"]), int(ob["y"])
                    b_nm = (ob.get("tag") or ob.get("base_name") or ok_id.split("_")[0]).lower()
                    if ob.get("kind") == "Flashlight":
                        self.has_pkoaf = True; self.pkoaf_size = float(ob.get("w", 40.0))
                    else:
                                            self.fire_hooks(f"prepek {b_nm}")
                    self.fire_hooks(f"prepek({mn.upper()}) {b_nm}")
                    if "/" in b_nm:
                        self.fire_hooks(f"prepek({mn.upper()}) {b_nm.split('/')[0]}")
                    self.fire_hooks(f"Chel magpedy {b_nm} [{ox_p} {oy_p}]")
                    who_m_btn = getattr(self, "pickup_owners", {}).get(mn, "")
                    if who_m_btn and who_m_btn != "chel":
                        self.fire_hooks(f"{who_m_btn} prepek({mn.upper()}) {b_nm}")
                        self.fire_hooks(f"{who_m_btn} magpedy {b_nm} [{ox_p} {oy_p}]")
                    self.update()
                    return

    def _is_bound_key(self, kn, scan_code=0):
        if kn == " " or scan_code == 57: kn = "space"
        if not kn and scan_code == 32: kn = "d"
        elif not kn and scan_code == 30: kn = "a"
        elif scan_code == 32: kn = "d"
        elif scan_code == 30: kn = "a"
        if not kn: return False
        if kn in getattr(self, "_obj_binds", {}) or kn in getattr(self, "hold_binds", {}) or kn in getattr(self, "key_binds", {}) or any(kn in b["hold"] or kn in b["key"] for b in getattr(self, "_player_binds", {}).values()):
            return True
        if kn in ("lctrl", "rctrl", "control"): kn = "ctrl"
        if kn in ("lctrl", "rctrl", "control") or scan_code == 29: kn = "ctrl"
        if kn in getattr(self, "pickup_keys", set()):
            return True
        if getattr(self, "pkoaf_toggle_key", None) and (kn == self.pkoaf_toggle_key or (self.pkoaf_toggle_key == "f" and scan_code == 33)):
            return True
        for ev_c, _ in getattr(self, "event_hooks", []):
            if f"prepek({kn})" in ev_c.lower():
                return True
        return False

    def keyPressEvent(self, e):
        if (e.modifiers() & Qt.ControlModifier) and (e.key() in (Qt.Key_C, 1057) or e.nativeScanCode() == 46):
            self.update(); return
        if (e.key() in (Qt.Key_BracketLeft, Qt.Key_BracketRight, 1061, 1066) or e.nativeScanCode() in (26, 27)) and (getattr(self, "grand_items", None) or getattr(self, "has_pkoaf", False)):
            d_ang = 5.0 if (e.key() in (Qt.Key_BracketLeft, 1061) or e.nativeScanCode() == 26) else -5.0
            self.grand_angle = (getattr(self, "grand_angle", 0.0) + d_ang) % 360.0
            for ginfo in getattr(self, "grand_items", {}).values():
                ginfo["angle"] = self.grand_angle
            self.update(); return
        if e.key() in (Qt.Key_Left, Qt.Key_Right, Qt.Key_Up, Qt.Key_Down) and not any(k in b["hold"] or k in b["key"] for b in getattr(self, "_player_binds", {}).values() for k in ("left","right","up","down")) and (getattr(self, "grand_items", None) or getattr(self, "has_pkoaf", False)):
            step = 5.0 if (e.modifiers() & Qt.ShiftModifier) else 1.0
            ox_c, oy_c = getattr(self, "grand_offset", [0.0, 0.0])
            if e.key() == Qt.Key_Left: ox_c -= step
            elif e.key() == Qt.Key_Right: ox_c += step
            elif e.key() == Qt.Key_Up: oy_c -= step
            elif e.key() == Qt.Key_Down: oy_c += step
            self.grand_offset = [ox_c, oy_c]
            self.pkoaf_off = (ox_c, oy_c)
            for ginfo in getattr(self, "grand_items", {}).values():
                ginfo["ox"], ginfo["oy"] = ox_c, oy_c
            self.update(); return

        kn = _pekap_key_name(e.key()).lower()
        if e.key() == Qt.Key_Left: kn = "left"
        elif e.key() == Qt.Key_Right: kn = "right"
        elif e.key() == Qt.Key_Up: kn = "up"
        elif e.key() == Qt.Key_Down: kn = "down"
        elif e.key() in (Qt.Key_Return, Qt.Key_Enter): kn = "enter"
        if e.key() == Qt.Key_Space or kn == " " or e.nativeScanCode() == 57: kn = "space"
        if e.nativeScanCode() == 32: kn = "d"
        elif e.nativeScanCode() == 33: kn = "f"
        elif e.nativeScanCode() == 17: kn = "w"
        elif e.nativeScanCode() == 31: kn = "s"
        elif e.nativeScanCode() == 19: kn = "r"
        if e.nativeScanCode() == 29 or e.key() == Qt.Key_Control: kn = "ctrl"
        elif e.nativeScanCode() == 30: kn = "a"

        # Игнорируем любые неназначенные в коде клавиши!
        if not self._is_bound_key(kn, e.nativeScanCode()):
            return

        if not e.isAutoRepeat() and getattr(self, "pkoaf_toggle_key", None):
            if kn == self.pkoaf_toggle_key or (self.pkoaf_toggle_key == "f" and (e.key() in (Qt.Key_F, 1040) or e.nativeScanCode() == 33)):
                self.pkoaf_on = not getattr(self, "pkoaf_on", True)
                self.update()

        self.keys.add(e.key())
        if not hasattr(self, "_held_scans"): self._held_scans = set()
        self._held_scans.add(e.nativeScanCode())
        if e.nativeScanCode() == 17: self.keys.add(Qt.Key_W)
        elif e.nativeScanCode() == 31: self.keys.add(Qt.Key_S)
        elif e.nativeScanCode() == 30: self.keys.add(Qt.Key_A)
        elif e.nativeScanCode() == 32: self.keys.add(Qt.Key_D)
        if not e.isAutoRepeat():
            self.fire_hooks(f"prepek({kn.upper()})")
            if kn == "r" or e.key() in (Qt.Key_R, 1050) or e.nativeScanCode() == 19: self._toss_until = time.monotonic() + 0.35
            pass
            _kn_sp = {17: "w", 31: "s", 30: "a", 32: "d", 33: "f", 19: "r"}.get(e.nativeScanCode(), kn)
            for _ot_sp, _km_sp in getattr(self, "_obj_actions", {}).items():
                if _kn_sp in _km_sp:
                    _it_sp = _km_sp[_kn_sp]
                    if not (_it_sp[2] if len(_it_sp) > 2 else False):
                        for _ok_sp, _ob_sp in self.objs.items():
                            if _ob_sp.get("tag", "").lower() == _ot_sp or ("/" not in _ot_sp and _ob_sp.get("tag", "").lower().split("/")[0] == _ot_sp):
                                if _it_sp[0] == "pekjump":
                                    _has_ph = bool(_ob_sp.get("_phys_on", False) or float(_ob_sp.get("jbou", 0.0)) > 0.0)
                                    _on_gnd = (_ob_sp.get("y", 0.0) <= 3.0) or any(_pl_g is not _ob_sp and _pl_g.get("solid") and _pl_g.get("kind") in ("Platform", "Shape") and (_ob_sp["x"] + _ob_sp.get("w", 20.0) > _pl_g["x"] + 2.0) and (_ob_sp["x"] < _pl_g["x"] + _pl_g["w"] - 2.0) and abs(_ob_sp["y"] - (_pl_g["y"] + _pl_g["h"])) <= 6.0 for _pl_g in self.objs.values())
                                    if not _has_ph or _on_gnd or (time.monotonic() - float(_ob_sp.get("_last_bounce_t", 0.0)) <= 0.18):
                                        _ob_sp["vy"] = max(14.0, abs(_it_sp[1]) * 9.0)
                                        _ob_sp["hold_pos"] = False
                                elif _it_sp[0] == "prisel":
                                    _ob_sp["y"] = max(0.0, _ob_sp["y"] - abs(_it_sp[1]) * 18.0)
            self._sync_grand_coords()
            for _ev_k, _act_k in list(getattr(self, "event_hooks", [])):
                if "~>" in _ev_k and f"prepek({kn})" in _ev_k.lower():
                    _ls_k, _rs_k = [x.strip() for x in _ev_k.split("~>", 1)]
                    _ll_k = _ls_k.lower()
                    _pl_dir_chk = self.objs.get("chel_1" if "chel_1" in _ll_k else "chel")
                    if _pl_dir_chk:
                        _is_air_k = bool(_pl_dir_chk.get("_in_air", False) or abs(float(_pl_dir_chk.get("vy", 0.0))) > 0.35)
                        _is_cr_k = bool(_pl_dir_chk.get("crouching", False))
                        if "pekjump" in _ll_k and not _is_air_k:
                            continue
                        if "pekjump" not in _ll_k and _is_air_k:
                            continue
                        if "prisel" in _ll_k and not _is_cr_k:
                            continue
                        if "prisel" not in _ll_k and _is_cr_k:
                            continue
                        if "vpekrid" in _ll_k and not (_pl_dir_chk.get("move_dir", 0) < 0 or _pl_dir_chk.get("_last_dir") == "a"):
                            continue
                        if "perdia" in _ll_k and not (_pl_dir_chk.get("move_dir", 0) > 0 or _pl_dir_chk.get("_last_dir", "d") == "d"):
                            continue
                    _rs_low = _rs_k.strip().lower()
                    _req_grand_k = ("grand" in _rs_low)
                    _tgt_k = _rs_low.split()[0] if _rs_low else ""
                    _m_st = re.search(r"\b((?:bis|pekstand|pekbatch)/\d+)\b", _ll_k)
                    _stag = _m_st.group(1) if _m_st else ""
                    _hit_k = False
                    if _stag:
                        _sob = next((o_s for o_s in self.objs.values() if o_s.get("tag", "").lower() == _stag), None)
                        if _sob:
                            _x1, _y1 = _sob["x"] - 45.0, _sob["y"] - 45.0
                            _x2, _y2 = _sob["x"] + _sob.get("w", 20.0) + 45.0, _sob["y"] + _sob.get("h", 20.0) + 45.0
                        elif _stag in getattr(self, "grand_items", {}):
                            _gis = self.grand_items[_stag]
                            _x1, _y1 = _gis.get("_wx", 0.0), _gis.get("_wy", 0.0)
                            _x2, _y2 = _x1 + _gis.get("w", 20.0), _y1 + _gis.get("h", 20.0)
                        else:
                            _x1 = _y1 = _x2 = _y2 = -9999.0
                        for _obt in list(self.objs.values()):
                            if _obt is _sob: continue
                            if _obt.get("tag", "").lower() == _tgt_k or (_tgt_k in ("bis", "pekstand", "pekbatch") and _obt.get("tag", "").lower().startswith(_tgt_k)):
                                if (_req_grand_k and not _obt.get("_grand_owner")) or (not _req_grand_k and _obt.get("_grand_owner")):
                                    continue
                                _bx1, _by1 = _obt["x"], _obt["y"]
                                _bx2, _by2 = _bx1 + _obt.get("w", 20.0), _by1 + _obt.get("h", 20.0)
                                _same_hand = bool(_req_grand_k and _sob and _sob.get("_grand_owner") and _sob.get("_grand_owner") == _obt.get("_grand_owner"))
                                if _same_hand or (_x2 >= _bx1 and _x1 <= _bx2 and _y2 >= _by1 and _y1 <= _by2):
                                    _hit_k = True
                                    break
                    if _hit_k:
                        if "hamal" not in _act_k.lower() and "seksha" not in _act_k.lower() and "dipaut" not in _act_k.lower(): self.run_line(_act_k)
                        else: self.schedule_line(_act_k)
                    else:
                        self.fire_else_hooks(_ev_k)
        if not e.isAutoRepeat():
            _is_sub_btn = any(kn in bd_s["hold"] or kn in bd_s["key"] for pid_s, bd_s in getattr(self, "_player_binds", {}).items() if pid_s != "chel")
            hb_press = None if _is_sub_btn else getattr(self, "hold_binds", {}).get(kn)
            if hb_press:
                if hb_press[0] == "move":
                    _dir_m = "d" if hb_press[1] > 0 else "a"
                    self._last_move_key = _dir_m
                    if "chel" in self.objs: self.objs["chel"]["_last_dir"] = _dir_m
                    self.hamal_anims = [h for h in getattr(self, "hamal_anims", []) if h.get("kind") != "bomkl"]
                act_nm_h = ("perdia" if hb_press[1] > 0 else "vpekrid") if hb_press[0] == "move" else "prisel"
                self.fire_hooks(f"{act_nm_h} prepek({kn.upper()}) koja")
                self.fire_hooks(f"{act_nm_h} prepek({kn.upper()})")
                self.fire_hooks(f"prepek({kn.upper()}) koja")
            if getattr(self, "_obj_actions", None):
                _sc_map = {17: "w", 31: "s", 30: "a", 32: "d", 33: "f", 19: "r", 18: "e"}
                _active_names = {_sc_map[sc] for sc in getattr(self, "_held_scans", set()) if sc in _sc_map}
                for _hk_o in list(self.keys):
                    _active_names.add(_pekap_key_name(_hk_o).lower())
                for _ob_tag_a, _kmap_a in self._obj_actions.items():
                    for _kn_o in _active_names:
                        if _kn_o in _kmap_a:
                            _it_a = _kmap_a[_kn_o]
                            _aw, _av = _it_a[0], _it_a[1]
                            _is_koja = _it_a[2] if len(_it_a) > 2 else False
                            _sp_o = float(self.vars.get("Bomkl", abs(_av)))
                            for _ok_t, _ob_t in self.objs.items():
                                if _ob_t.get("tag", "").lower() == _ob_tag_a or ("/" not in _ob_tag_a and _ob_t.get("tag", "").lower().split("/")[0] == _ob_tag_a):
                                    if _aw == "perdia": _ob_t["x"] = min(float(self.width() - _ob_t.get("w", 20) - 4), _ob_t["x"] + _sp_o)
                                    elif _aw == "vpekrid": _ob_t["x"] = max(4.0, _ob_t["x"] - _sp_o)
                                    elif _is_koja and _aw == "pekjump":
                                        _ob_t["y"] = min(float(self.height() - _ob_t.get("h", 20) - 4), _ob_t["y"] + abs(_av) * 4.5)
                                        _ob_t["vy"] = 0.0
                                    elif _is_koja and _aw == "prisel":
                                        _ob_t["y"] = max(0.0, _ob_t["y"] - abs(_av) * 4.5)
                                        _ob_t["vy"] = 0.0
            for _pk_id, _pb_d in getattr(self, "_player_binds", {}).items():
                if _pk_id in self.objs and kn in _pb_d["hold"] and _pb_d["hold"][kn][0] == "move":
                    self.objs[_pk_id]["_last_dir"] = "d" if _pb_d["hold"][kn][1] > 0 else "a"
                _pact = _pb_d["key"].get(kn)
                if _pact and _pk_id in self.objs:
                    _po = self.objs[_pk_id]
                    if _pact[0] == "drak":
                        if _pk_id == "chel":
                            _has_b_srv = getattr(self, "_has_ball_mode", False) or any("_ball" in v for v in getattr(self, "action_pixmaps_src", {}).values())
                            if _has_b_srv: self._has_ball_mode = False
                            _srv_dur = 0.85 if _has_b_srv else 0.30
                            _po["drak_until"] = time.monotonic() + _srv_dur; _po["_swing_hit_done"] = False
                            self._is_serving = _has_b_srv; self._drak_dur = _srv_dur
                            self.drak_until = _po["drak_until"]; self._swing_hit_done = False
                            self.fire_hooks("Drak")
                        else:
                            _p2_srv = getattr(self, "_p2_has_ball_mode", False) or any("_ball" in v for v in getattr(self, "_p2_pixmaps_src", {}).values())
                            if _p2_srv: self._p2_has_ball_mode = False
                            _p2_dur = 0.85 if _p2_srv else 0.30
                            _po["drak_until"] = time.monotonic() + _p2_dur; _po["_swing_hit_done"] = False
                            _po["_is_serving"] = _p2_srv; _po["_drak_dur"] = _p2_dur
                            self.fire_hooks(f"{_pk_id} Drak"); self.fire_hooks("Drak")
                    elif _pact[0] == "pekjump":
                        if not (abs(float(_po.get("vy", 0.0))) > 0.35) or abs(_po.get("vy", 0.0)) < 0.8:
                            _po["vy"] = max(11.0, abs(_pact[1]) * 7.5) if abs(_pact[1]) < 5.0 else abs(_pact[1])
            act_b = None if any(kn in b["key"] for b in getattr(self, "_player_binds", {}).values()) else getattr(self, "key_binds", {}).get(kn)
            if act_b and act_b[0] == "drak":
                _has_b_srv = any("_ball" in v for v in getattr(self, "action_pixmaps_src", {}).values()); self._is_serving = _has_b_srv; _srv_dur = 0.85 if _has_b_srv else 0.30; self.drak_until = time.monotonic() + _srv_dur; self._drak_dur = _srv_dur; self._swing_hit_done = False; self.fire_hooks("Drak")
            elif act_b and act_b[0] == "pekjump":
                for o in self.objs.values():
                    if o.get("kind") == "Player" and not o.get("bot") and ((time.monotonic() - float(o.get("_last_bounce_t", 0.0)) <= 0.18) or not o.get("_phys_on", True) or any(abs(o["y"] - (pl["y"] + pl["h"])) <= 10.0 and (o["x"] + o["w"] > pl["x"] + 2) and (o["x"] < pl["x"] + pl["w"] - 2) for pl in self.objs.values() if pl.get("solid", True) and pl.get("kind") in ("Platform", "Ball", "Shape"))):
                        o["vy"] = max(11.0, abs(act_b[1]) * 7.5) if abs(act_b[1]) < 5.0 else abs(act_b[1])
            elif act_b and act_b[0] == "lofa":
                self.hp = min(100, max(0, self.hp + act_b[1]))
                for ho in self.objs.values():
                    if ho.get("kind") == "HP": ho["hp"] = self.hp

            if kn in getattr(self, "pickup_keys", set()):
                who_pick = getattr(self, "pickup_owners", {}).get(kn, "chel")
                pl_o = self.objs.get(who_pick)
                if pl_o:
                    for ok_id, ob in list(self.objs.items()):
                        if ob.get("pickup") and not ob.get("_pickup_disabled", False) and not ob.get("_grand_owner") and abs(ob["x"] - pl_o["x"]) < 260 and abs(ob["y"] - pl_o["y"]) < 260:
                            ox_p, oy_p = int(ob["x"]), int(ob["y"])
                            b_nm = (ob.get("tag") or ob.get("base_name") or ok_id.split("_")[0]).lower()
                            if ob.get("kind") == "Flashlight" and who_pick == "chel":
                                self.has_pkoaf = True; self.pkoaf_size = float(ob.get("w", 40.0))
                            if who_pick == "chel":
                                self.fire_hooks(f"prepek {b_nm}")
                                self.fire_hooks(f"prepek({kn.upper()}) {b_nm}")
                                self.fire_hooks(f"Chel magpedy {b_nm} [{ox_p} {oy_p}]")
                            else:
                                self.fire_hooks(f"{who_pick} prepek({kn.upper()}) {b_nm}")
                                self.fire_hooks(f"{who_pick} magpedy {b_nm} [{ox_p} {oy_p}]")
                            break

    def keyReleaseEvent(self, e):
        if getattr(self, "mirror_p2", False):
            if not e.isAutoRepeat():
                nk, nsc = e.key(), e.nativeScanCode()
                if getattr(self, "_p2_use_wasd", True):
                    map_w = {30: (Qt.Key_Right, 77), 32: (Qt.Key_Left, 75), 57: (Qt.Key_Up, 72), 42: (Qt.Key_Down, 80), 33: (Qt.Key_Return, 28)}
                    if nsc in map_w: nk, nsc = map_w[nsc]
                try: self._udp_sock.sendto(json.dumps({"kr": int(nk), "sc": int(nsc)}).encode("utf-8"), self._host_addr)
                except Exception: pass
            return
        if e.isAutoRepeat(): return
        kn_r = _pekap_key_name(e.key()).lower()
        if e.key() == Qt.Key_Left: kn_r = "left"
        elif e.key() == Qt.Key_Right: kn_r = "right"
        elif e.key() == Qt.Key_Up: kn_r = "up"
        elif e.key() == Qt.Key_Down: kn_r = "down"
        elif e.key() in (Qt.Key_Return, Qt.Key_Enter): kn_r = "enter"
        if e.key() == Qt.Key_Space or kn_r == " " or e.nativeScanCode() == 57: kn_r = "space"
        if e.nativeScanCode() == 32: kn_r = "d"
        elif e.nativeScanCode() == 30: kn_r = "a"
        if not self._is_bound_key(kn_r, e.nativeScanCode()):
            return
        self.keys.discard(e.key())
        if hasattr(self, "_held_scans"): self._held_scans.discard(e.nativeScanCode())
        if e.nativeScanCode() == 17: self.keys.discard(Qt.Key_W)
        elif e.nativeScanCode() == 31: self.keys.discard(Qt.Key_S)
        elif e.nativeScanCode() == 30: self.keys.discard(Qt.Key_A)
        elif e.nativeScanCode() == 32: self.keys.discard(Qt.Key_D)
        if "chel" in self.objs: self.objs["chel"]["_was_dipma"] = False
        hb_rel = getattr(self, "hold_binds", {}).get(kn_r)
        if hb_rel:
            if hb_rel[0] == "move":
                still_moving = any(getattr(self, "hold_binds", {}).get(_pekap_key_name(k_o).lower(), (None,))[0] == "move" for k_o in self.keys)
                if not still_moving:
                    act_nm_r = "perdia" if hb_rel[1] > 0 else "vpekrid"
                    self.fire_hooks(f"{act_nm_r} prepek({kn_r.upper()}) kapa")
                    self.fire_hooks(f"prepek({kn_r.upper()}) kapa")
                    self.fire_else_hooks(f"{act_nm_r} prepek({kn_r.upper()}) koja")
                    self.fire_else_hooks(f"prepek({kn_r.upper()}) koja")
            else:
                self.fire_hooks(f"prisel prepek({kn_r.upper()}) kapa")
                self.fire_hooks(f"prepek({kn_r.upper()}) kapa")

    def paintEvent(self, e):
        p = QPainter(self); p.fillRect(self.rect(), QColor(getattr(self, "default_colors", {}).get("pedmir") or getattr(self, "default_colors", {}).get("all") or "#000000"))
        if getattr(self, "shake_t", 0) > 0 and not getattr(self, "shake_win", False):
            if time.monotonic() >= getattr(self, "shake_end", 0): self.shake_t = 0
            else:
                p.translate(int(random.uniform(-self.shake_p, self.shake_p)), int(random.uniform(-self.shake_p, self.shake_p)))
        gy = self.height()
        sprites = getattr(self, "custom_sprites", {})
        if not hasattr(self, "_pix_cache"):
            from PySide6.QtGui import QPixmap
            self._pix_cache = {}
            for k_sp, sts in sprites.items():
                pm = QPixmap(60, 64); pm.fill(Qt.transparent); pp = QPainter(pm)
                pp.scale(60.0/276.0, 64.0/220.0); pp.setPen(QPen(QColor("#ffffff"), 3.0))
                for st in sts:
                    if len(st) > 1:
                        pth = QPainterPath(QPointF(st[0][0], st[0][1]))
                        for pt in st[1:]: pth.lineTo(QPointF(pt[0], pt[1]))
                        pp.drawPath(pth)
                pp.end(); self._pix_cache[k_sp] = pm
        for name, o in sorted(self.objs.items(), key=lambda kv: kv[1].get("paslop", 100 if kv[1].get("kind") == "Player" else 0)):
            shx, shy = o.get("_shk", (0, 0)) if getattr(self, "shake_t", 0) > 0 else (0, 0)
            sx, sy, w, h = int(o["x"] + shx), int(gy - o["y"] - o["h"] + shy), int(o["w"]), int(o["h"])
            p.save()
            if "alpha" in o:
                p.setOpacity(max(0.0, min(1.0, float(o.get("alpha", 1.0)))))
            if o.get("_krowa_on"):
                _dx_val = float(o.get("_krowa_dx", 0.0))
                _dy_val = float(o.get("_krowa_dy", -35.0))
                _dist_k = max(0.0, abs(_dy_val) - 10.0)
                _ksc = max(0.38, 1.0 - _dist_k / 240.0)
                _sh_cx = sx + w * 0.5 + _dx_val
                _sh_cy = sy + h * 0.5 - _dy_val
                p.save()
                p.setPen(Qt.NoPen)
                p.setBrush(QColor(0, 0, 0, int(175 * _ksc)))
                p.drawEllipse(QPointF(_sh_cx, _sh_cy), (w * 0.65) * _ksc, max(3.5, h * 0.30 * _ksc))
                p.restore()
            if int(o.get("_rched_len", 0)) > 0 and len(o.get("_rched_pts", [])) >= 2:
                _rpts = o["_rched_pts"]
                _rcol = QColor(o.get("_rched_col") or o.get("color") or "#ffffff")
                _ral = float(o.get("_rched_alpha", 0.85))
                _r_src = o.get("_rched_img", "")
                _r_pm = _fast_load_pm(_r_src) if _r_src else None
                p.save()
                p.setOpacity(1.0)
                p.setRenderHint(QPainter.Antialiasing, True)
                p.setPen(QPen(QColor("#38bdf8"), 1.2))
                p.drawText(14, 24, f"RChed АКТИВЕН: точек={len(_rpts)}, цвет={_rcol.name()}")
                _base_sz = max(3.0, min(float(_rpts[-1][2] if len(_rpts[-1]) > 2 else w), float(_rpts[-1][3] if len(_rpts[-1]) > 3 else h)))
                if _r_pm is not None and not _r_pm.isNull():
                    p.setPen(Qt.NoPen)
                    for _ri, _pt_it in enumerate(_rpts):
                        _rf = (_ri + 1) / max(1, len(_rpts))
                        _rw_r = max(2.0, float(w) * _rf)
                        _rh_r = max(2.0, float(h) * _rf)
                        p.setOpacity(_ral * _rf)
                        p.drawPixmap(QRectF(_pt_it[0] - _rw_r * 0.5, (float(gy) - _pt_it[1]) - _rh_r * 0.5, _rw_r, _rh_r), _r_pm, QRectF(_r_pm.rect()))
                else:
                    for _ri in range(1, len(_rpts)):
                        _rf = _ri / max(1, len(_rpts) - 1)
                        _p1_t = QPointF(_rpts[_ri - 1][0], float(gy) - _rpts[_ri - 1][1])
                        _p2_t = QPointF(_rpts[_ri][0], float(gy) - _rpts[_ri][1])
                        _pen_t = QPen(QColor(_rcol.red(), _rcol.green(), _rcol.blue(), int(255 * _ral * _rf)), max(1.5, _base_sz * _rf), Qt.SolidLine, Qt.RoundCap)
                        p.setPen(_pen_t)
                        p.drawLine(_p1_t, _p2_t)
                p.restore()
            if o.get("kind") == "Ball":
                _bw = max(4.0, float(o.get("w", 16.0)))
                _bh = max(4.0, float(o.get("h", _bw)))
                _bsx = float(o.get("x", 0.0))
                _bsy = float(self.height()) - float(o.get("y", 0.0)) - _bh
                _can_pk_b = (not o.get("_pickup_disabled", False) and not o.get("_grand_owner") and (bool(o.get("pickup")) or bool(getattr(self, "pickup_keys", set()))))
                if _can_pk_b:
                    from PySide6.QtGui import QCursor
                    hp_pt = QPointF(self.mapFromGlobal(QCursor.pos()))
                    box_r = QRectF(_bsx - 28, _bsy - 28, _bw + 56, _bh + 56)
                    o["_hovered"] = box_r.contains(hp_pt)
                    if o["_hovered"]:
                        p.setPen(QPen(QColor("#38bdf8"), 2.0))
                        p.setBrush(QColor(56, 189, 248, 55))
                        p.drawRoundedRect(box_r, 4, 4)
                        p.drawText(int(_bsx - 10), int(_bsy - 8), f"[{o.get('pickup_key', 'LMB')}] ПОДОБРАТЬ")
                _b_tag = o.get("tag", "").lower()
                _pm_b = getattr(self, "obj_pixmaps", {}).get(name) or getattr(self, "obj_pixmaps", {}).get(_b_tag)
                _al_b = max(0.0, min(1.0, float(o.get("alpha", 1.0))))
                if _al_b <= 0.01:
                    p.restore(); continue
                p.setOpacity(_al_b)
                if _pm_b is not None and not _pm_b.isNull():
                    if _al_b < 0.99:
                        from PySide6.QtGui import QPixmap
                        _pm_al = QPixmap(_pm_b.size())
                        _pm_al.fill(Qt.transparent)
                        _pa = QPainter(_pm_al)
                        _pa.setOpacity(_al_b)
                        _pa.drawPixmap(0, 0, _pm_b)
                        _pa.end()
                        p.drawPixmap(QRectF(_bsx, _bsy, _bw, _bh), _pm_al, QRectF(_pm_al.rect()))
                    else:
                        p.drawPixmap(QRectF(_bsx, _bsy, _bw, _bh), _pm_b, QRectF(_pm_b.rect()))
                else:
                    p.setBrush(QColor(o.get("color") or "#ffffff"))
                    p.setPen(QPen(QColor("#09090b"), 1.6))
                    p.drawEllipse(QRectF(_bsx, _bsy, _bw, _bh))
                p.restore()
                continue
            if o.get("kind") == "Platform":
                if float(o.get("alpha", 1.0)) <= 0.01:
                    p.restore(); continue
                pw_d = float(o["w"])
                ph_d = max(1.0, float(o["h"]))
                sy_d = sy
                p.save()
                o_tag_chk = o.get("tag", o.get("pkind", "")).lower()
                if (getattr(self, "obj_pixmaps", {}).get(name) or getattr(self, "obj_pixmaps", {}).get(o_tag_chk)) is None:
                    p.setPen(QPen(QColor("#ffffff"), 1.2))
                    p.drawText(sx, sy_d - 6, f"[{int(o['x'])} {int(o['y'])}]")
                p.translate(sx + pw_d / 2.0, sy_d + ph_d / 2.0)
                p.rotate(-float(o.get("angle", 0.0)))
                o_tag = o.get("tag", "").lower()
                pm_pl = getattr(self, "obj_pixmaps", {}).get(name)
                if (pm_pl is None or pm_pl.isNull()) and o.get("photo_src"):
                    pm_pl = _fast_load_pm(o["photo_src"])

                if (pm_pl is None or pm_pl.isNull()) and o.get("photo_src"):
                    from PySide6.QtGui import QPixmap
                    pm_pl = _fast_load_pm(o["photo_src"])
                    if not pm_pl.isNull():
                        if not hasattr(self, "obj_pixmaps"): self.obj_pixmaps = {}
                        self.obj_pixmaps[name] = pm_pl
                if pm_pl is not None and not pm_pl.isNull():
                    _al_now = max(0.0, min(1.0, float(o.get("alpha", 1.0))))
                    p.setOpacity(_al_now)
                    if o.get("pkind") == "pecpek" and pw_d <= 60 and ph_d <= 60:
                        p.setPen(QPen(QColor(255, 35, 35, 190), 2.5))
                        p.setBrush(QColor(255, 35, 35, 55))
                        p.drawEllipse(QRectF(-pw_d * 0.68, -ph_d * 0.68, pw_d * 1.36, ph_d * 1.36))
                    p.drawPixmap(QRectF(-pw_d / 2.0, -ph_d / 2.0, pw_d, ph_d), pm_pl, QRectF(pm_pl.rect()))
                    p.restore()
                    if o.get("pickup"):
                        from PySide6.QtGui import QCursor
                        hp_pt = QPointF(self.mapFromGlobal(QCursor.pos()))
                        box_r = QRectF(sx - 4, sy_d - 4, pw_d + 8, ph_d + 8)
                        o["_hovered"] = box_r.contains(hp_pt)
                        if o["_hovered"]:
                            p.setPen(QPen(QColor("#38bdf8"), 2.0))
                            p.setBrush(QColor(56, 189, 248, 40))
                            p.drawRoundedRect(box_r, 4, 4)
                            p.drawText(int(sx), int(sy_d - 8), f"[{o.get('pickup_key', 'LMB')}] ПОДОБРАТЬ")
                    p.restore()
                    continue
                if o.get("pkind") == "pecpek" and pw_d <= 60 and ph_d <= 60:
                    p.setOpacity(max(0.0, min(1.0, float(o.get("alpha", 1.0)))))
                    p.setPen(QPen(QColor("#ff2020"), 2.2, Qt.DashLine))
                    p.setBrush(QColor(255, 32, 32, 60))
                    p.drawEllipse(QRectF(-pw_d / 2.0, -ph_d / 2.0, pw_d, ph_d))
                    p.restore(); p.restore(); continue
                fill_c = QColor(o["own_color"]) if o.get("own_color") else (QColor(o["color"]) if o.get("color") else QColor("#0a0a0a"))
                p.setBrush(fill_c)
                p.setPen(QPen(QColor("#ffffff"), 2.0, Qt.SolidLine))
                p.drawRect(QRectF(-pw_d / 2.0, -ph_d / 2.0, pw_d, ph_d))
                p.restore()
                if o.get("pickup"):
                    from PySide6.QtGui import QCursor
                    hp_pt = QPointF(self.mapFromGlobal(QCursor.pos()))
                    box_r = QRectF(sx - 4, sy_d - 4, pw_d + 8, ph_d + 8)
                    o["_hovered"] = box_r.contains(hp_pt)
                    if o["_hovered"]:
                        p.setPen(QPen(QColor("#38bdf8"), 1.8))
                        p.setBrush(QColor(56, 189, 248, 35))
                        p.drawRoundedRect(box_r, 4, 4)
                        p.drawText(int(sx), int(sy_d - 8), f"[{o.get('pickup_key', 'LMB')}] ПОДОБРАТЬ")
                p.restore()
                continue
            ang = o.get("dt", 0.0)
            if ang:
                cx_r, cy_r = sx + w / 2.0, sy + h / 2.0
                p.translate(cx_r, cy_r); p.rotate(ang); p.translate(-cx_r, -cy_r)
            base_k = re.sub(r"_\d+$", "", name.lower())
            act_pm = None
            if o["kind"] == "Player" and (getattr(self, "action_pixmaps", None) or getattr(self, "action_media", None) or getattr(self, "_p2_media", None)):
                if o.get("bot"):
                    if not hasattr(self, "_base_p2_pixmaps") or not self._base_p2_pixmaps:
                        from PySide6.QtGui import QPixmap
                        _bdir2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_P2_Sprites")
                        self._base_p2_pixmaps = {
                            "dipma": QPixmap(os.path.join(_bdir2, "real_idle.png")),
                            "perdia": QPixmap(os.path.join(_bdir2, "real_walk_1.png")),
                            "vpekrid": QPixmap(os.path.join(_bdir2, "real_walk_1.png")),
                            "pekjump": QPixmap(os.path.join(_bdir2, "real_jump.png")),
                            "prizem": QPixmap(os.path.join(_bdir2, "real_land.png")),
                            "prisel": QPixmap(os.path.join(_bdir2, "real_crouch.png")),
                            "drak": QPixmap(os.path.join(_bdir2, "real_hit.png")),
                        }
                    ap = self._base_p2_pixmaps
                else:
                    ap = self.action_pixmaps
                if not o.get("bot") and time.monotonic() < getattr(self, "_toss_until", 0.0):
                    from PySide6.QtGui import QPixmap
                    _rem_ts = getattr(self, "_toss_until", 0.0) - time.monotonic()
                    _f_ts = min(6, max(1, int((max(0.0, 0.35 - _rem_ts) / 0.35) * 6) + 1))
                    _suf_ts = "_l" if o.get("_last_dir", "d") == "a" else ""
                    _fp_ts = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_Real_Chel", f"real_toss_{_f_ts}{_suf_ts}.png")
                    if os.path.exists(_fp_ts):
                        act_pm = QPixmap(_fp_ts)
                        p.drawPixmap(QRectF(sx - w * 0.75, sy - h * 0.015, w * 2.5, h * 1.14), act_pm, QRectF(act_pm.rect()))
                        p.restore()
                        continue
                if time.monotonic() < o.get("drak_until", self.drak_until if not o.get("bot") else 0.0) and "drak" in ap:
                    rem_d = o.get("drak_until", self.drak_until) - time.monotonic()
                    if o.get("bot") and o.get("_is_serving", False):
                        from PySide6.QtGui import QPixmap, QTransform
                        _tot_s2 = o.get("_drak_dur", 0.85)
                        _prog_s2 = max(0.0, min(0.99, (_tot_s2 - rem_d) / _tot_s2))
                        _s_idx2 = int(_prog_s2 * 6) + 1
                        _sp_srv2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_Real_Chel", f"p2_serve_{_s_idx2}.png")
                        if os.path.exists(_sp_srv2):
                            act_pm = QPixmap(_sp_srv2)
                            if o.get("_last_dir", "a") == "d":
                                act_pm = act_pm.transformed(QTransform().scale(-1.0, 1.0))
                            p.drawPixmap(QRectF(sx - w * 0.75, sy - h * 0.015, w * 2.5, h * 1.14), act_pm, QRectF(act_pm.rect()))
                            p.restore()
                            continue
                    if not o.get("bot") and getattr(self, "_is_serving", False):
                        from PySide6.QtGui import QPixmap, QTransform
                        _tot_s = getattr(self, "_drak_dur", 0.85)
                        _prog_s = max(0.0, min(0.99, (_tot_s - rem_d) / _tot_s))
                        _s_idx = int(_prog_s * 6) + 1
                        _sp_srv = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_Real_Chel", f"real_serve_{_s_idx}.png")
                        if os.path.exists(_sp_srv):
                            act_pm = QPixmap(_sp_srv)
                            if getattr(self, "_last_move_key", "d") == "a":
                                act_pm = act_pm.transformed(QTransform().scale(-1.0, 1.0))
                            _cr_shift = 0.0
                            if o.get("kind") == "Player":
                                _fl_y = float(o.get("floor_y", o.get("y", 0.0)))
                                _air_h = max(0.0, float(o.get("y", 0.0)) - _fl_y)
                                _sh_sc = max(0.38, 1.0 - _air_h / 260.0)
                                _sh_al = int(125 * _sh_sc)
                                _sh_w = w * 1.08 * _sh_sc
                                _sh_h = max(6.0, h * 0.075 * _sh_sc)
                                _sh_sy = float(gy - _fl_y) - _sh_h * 0.42
                                p.save()
                                p.setPen(Qt.NoPen)
                                p.setBrush(QColor(0, 0, 0, _sh_al))
                                p.drawEllipse(QPointF(sx + w * 0.5, _sh_sy), _sh_w * 0.5, _sh_h * 0.5)
                                p.restore()
                            p.drawPixmap(QRectF(sx - w * 0.75, sy - h * 0.015 + _cr_shift, w * 2.5, h * 1.14), act_pm, QRectF(act_pm.rect()))
                            p.restore()
                            continue
                    dir_s = -1.0 if o.get("_last_dir", "a" if o.get("bot") else getattr(self, "_last_move_key", "d")) == "a" else 1.0
                    from PySide6.QtGui import QPixmap
                    _rdir_h = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_Real_Chel")
                    if o.get("bot"):
                        _p2dir_h = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_P2_Sprites")
                        _tot_p2 = float(o.get("_drak_dur", 0.30))
                        _f_p2 = min(6, max(1, int((max(0.0, _tot_p2 - rem_d) / max(0.01, _tot_p2)) * 6) + 1))
                        _suf_p2 = "_r" if o.get("_last_dir", "a") == "d" else ""
                        _is_cr2 = bool(o.get("crouching") or (Qt.Key_Down in getattr(self, "keys", set())))
                        _pfx_p2 = "p2_crouch_hit_" if _is_cr2 else "p2_hit_"
                        fp_p2r = os.path.join(_p2dir_h, f"{_pfx_p2}{_f_p2}{_suf_p2}.png")
                        act_pm = _fast_load_pm(fp_p2r) if os.path.exists(fp_p2r) else ap["drak"]
                    elif o.get("crouching"):
                        _tot_cr = 0.55
                        _f_cr = min(6, max(1, int((max(0.0, _tot_cr - rem_d) / max(0.01, _tot_cr)) * 6) + 1))
                        fp_cr = os.path.join(_rdir_h, f"p1_underleg_hit_{_f_cr}.png")
                        act_pm = QPixmap(fp_cr) if (not o.get("bot") and os.path.exists(fp_cr)) else ap["drak"]
                        if not o.get("bot") and o.get("_last_dir", "d") == "a" and locals().get("_hpfx") != "p1_left_whip_":
                            from PySide6.QtGui import QTransform
                            act_pm = act_pm.transformed(QTransform().scale(-1.0, 1.0))
                    elif False and dir_s < 0:
                        _tot_lhd = 0.55
                        _f_lhd = min(6, max(1, int((max(0.0, _tot_lhd - rem_d) / max(0.01, _tot_lhd)) * 6) + 1))
                        fn_h = ("real_hit_prep_left.png" if rem_d > 0.16 else "real_hit_left.png") if o.get("bot") else f"p1_hit_left_{_f_lhd}.png"
                        fp_h = os.path.join(_rdir_h, fn_h)
                        act_pm = _fast_load_pm(fp_h) if os.path.exists(fp_h) else ap["drak"]
                    else:
                        if o.get("bot"):
                            _p2dir_h = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_P2_Sprites")
                            _tot_p2 = float(o.get("_drak_dur", 0.30))
                            _f_p2 = min(6, max(1, int((max(0.0, _tot_p2 - rem_d) / max(0.01, _tot_p2)) * 6) + 1))
                            _suf_p2 = "_r" if o.get("_last_dir", "a") == "d" else ""
                            _is_cr2 = bool(o.get("crouching") or (Qt.Key_Down in getattr(self, "keys", set())))
                            _pfx_p2 = "p2_crouch_hit_" if _is_cr2 else "p2_hit_"
                            fp_p2r = os.path.join(_p2dir_h, f"{_pfx_p2}{_f_p2}{_suf_p2}.png")
                            act_pm = _fast_load_pm(fp_p2r) if os.path.exists(fp_p2r) else ap["drak"]
                        else:
                            _tot_hd = 0.55
                            _f_hd = min(6, max(1, int((max(0.0, _tot_hd - rem_d) / max(0.01, _tot_hd)) * 6) + 1))
                            _in_jump = bool(getattr(self, "_drak_in_jump", False)); _a_held = any(_pekap_key_name(k_i).lower() == "a" or k_i in (Qt.Key_A, 1060) for k_i in getattr(self, "keys", set())); _hpfx = "p2_hit_" if o.get("bot") else ("p1_jump_hit_" if _in_jump else ("p1_left_whip_" if _a_held else "real_hit_"))
                            fp_h = os.path.join(_rdir_h, f"{_hpfx}{_f_hd}.png")
                            act_pm = _fast_load_pm(fp_h) if os.path.exists(fp_h) else ap["drak"]
                elif bool(getattr(self, "_drak_in_jump", False)) and "pekjump" in ap:
                    act_pm = ap["pekjump"]
                    if (o.get("_last_dir", "a") == "d" if o.get("bot") else o.get("_last_dir", "d") == "a"):
                        from PySide6.QtGui import QPixmap, QTransform
                        _is_jb = ("_ball" in (getattr(self, "_p2_pixmaps_src", {}) if o.get("bot") else getattr(self, "action_pixmaps_src", {})).get("pekjump", ""))
                        _jl_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_Real_Chel", "real_jump_left_ball.png" if _is_jb else "real_jump_left.png")
                        act_pm = QPixmap(_jl_p) if os.path.exists(_jl_p) else act_pm.transformed(QTransform().scale(-1.0, 1.0))
                elif time.monotonic() < o.get("_land_until", 0.0) and "prizem" in ap:
                    act_pm = ap["prizem"]
                    if o.get("_last_dir", "a" if o.get("bot") else "d") == "a":
                        from PySide6.QtGui import QTransform
                        act_pm = act_pm.transformed(QTransform().scale(-1.0, 1.0))
                elif (o.get("_in_air", False) or abs(float(o.get("vy", 0.0))) > 0.75) and "pekjump" in ap:
                    act_pm = ap["pekjump"]
                    if o.get("bot") and o.get("_last_dir", "a") == "d":
                        from PySide6.QtGui import QTransform
                        act_pm = act_pm.transformed(QTransform().scale(-1.0, 1.0))
                elif o.get("crouching") and "prisel" in ap:
                    act_pm = ap["prisel"]
                    if (o.get("_last_dir", "a") == "d" if o.get("bot") else o.get("_last_dir", "d") == "a"):
                        from PySide6.QtGui import QTransform
                        act_pm = act_pm.transformed(QTransform().scale(-1.0, 1.0))
                elif o.get("move_dir", 0) != 0 and ("perdia" in ap or "vpekrid" in ap):
                    _wc_attr = "_walk_cache_p2" if o.get("bot") else "_walk_cache_p1"
                    if not hasattr(self, _wc_attr):
                        from PySide6.QtGui import QPixmap, QTransform
                        _d_wc = {"r": [], "l": []}
                        _wdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_P2_Sprites" if o.get("bot") else "PEKAP_Real_Chel")
                        for _wi in range(1, 13):
                            _wp = os.path.join(_wdir, f"p2_walk_{_wi}.png" if o.get("bot") else f"real_walk_{_wi}.png")
                            if os.path.exists(_wp):
                                _pm_w = _fast_load_pm(_wp)
                                if o.get("bot"):
                                    _d_wc["l"].append(_pm_w)
                                    _wp_p2r = _wp.replace(".png", "_r.png"); _d_wc["r"].append(QPixmap(_wp_p2r) if os.path.exists(_wp_p2r) else _pm_w.transformed(QTransform().scale(-1.0, 1.0)))
                                else:
                                    _d_wc["r"].append(_pm_w)
                                    _wp_l = _wp.replace(".png", "_l.png"); _d_wc["l"].append(QPixmap(_wp_l) if os.path.exists(_wp_l) else _pm_w.transformed(QTransform().scale(-1.0, 1.0)))
                        setattr(self, _wc_attr, _d_wc)
                    self._walk_cache = getattr(self, _wc_attr)
                    _src_d = getattr(self, "_p2_pixmaps_src", {}) if o.get("bot") else getattr(self, "action_pixmaps_src", {})
                    _use_b_walk = ("_ball" in _src_d.get("perdia", "") or "_ball" in _src_d.get("vpekrid", "") or "_ball" in _src_d.get("dipma", ""))
                    if _use_b_walk and not hasattr(self, "_walk_cache_ball"):
                        from PySide6.QtGui import QPixmap, QTransform
                        self._walk_cache_ball = {"r": [], "l": []}
                        _wdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_Real_Chel")
                        for _wi in range(1, 13):
                            _wp = os.path.join(_wdir, f"real_walk_{_wi}_ball.png")
                            if os.path.exists(_wp):
                                _pm_w = _fast_load_pm(_wp)
                                self._walk_cache_ball["r"].append(_pm_w)
                                self._walk_cache_ball["l"].append(_pm_w.transformed(QTransform().scale(-1.0, 1.0)))
                    _wsrc_dict = getattr(self, "_walk_cache_ball", self._walk_cache) if _use_b_walk else self._walk_cache
                    _wlist = _wsrc_dict["r" if o.get("move_dir", 0) > 0 else "l"]
                    if _wlist:
                        act_pm = _wlist[int(time.monotonic() * 12.0) % len(_wlist)]
                    else:
                        act_pm = ap.get("perdia") if o.get("move_dir", 0) > 0 else ap.get("vpekrid")
                elif "dipma" in ap:
                    act_pm = ap["dipma"]
                    if o.get("bot"):
                        if o.get("_last_dir", "a") == "d":
                            from PySide6.QtGui import QPixmap, QTransform
                            _p2r = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_P2_Sprites", "p2_idle_r.png")
                            act_pm = QPixmap(_p2r) if os.path.exists(_p2r) else act_pm.transformed(QTransform().scale(-1.0, 1.0))
                    elif o.get("_last_dir", "d") == "a":
                        from PySide6.QtGui import QTransform
                        act_pm = act_pm.transformed(QTransform().scale(-1.0, 1.0))
                med_dict = getattr(self, '_p2_media', {}) if o.get('bot') else getattr(self, 'action_media', {})
                d_until = o.get('drak_until', self.drak_until if not o.get('bot') else 0.0)
                cur_st = 'drak' if time.monotonic() < d_until else ('pekjump' if o.get('_in_air', False) else ('prisel' if o.get('crouching') else ('perdia' if o.get('move_dir', 0) > 0 else ('vpekrid' if o.get('move_dir', 0) < 0 else 'dipma'))))
                if cur_st in med_dict:
                    m_pm = med_dict[cur_st].step()
                    if m_pm is not None and not m_pm.isNull():
                        act_pm = m_pm
                    if (o.get("_last_dir", "a") == "d" if o.get("bot") else o.get("_last_dir", "d") == "a"):
                        from PySide6.QtGui import QTransform
                        act_pm = act_pm.transformed(QTransform().scale(-1.0, 1.0))
            if act_pm is not None:
                if o.get("kind") == "Player" and not o.get("bot"):
                    if getattr(self, "_chel_has_ball", False) and max(0.0, getattr(self, "drak_until", 0.0) - time.monotonic()) <= 0:
                        _rdir_b = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_Real_Chel")
                        _suf_b = "_l" if o.get("_last_dir", "d") == "a" else ""
                        if o.get("crouching"): _bfn = f"real_crouch_ball{_suf_b}.png"
                        elif float(o.get("y", 0.0)) > 45.0 or abs(float(o.get("vy", 0.0))) > 0.25: _bfn = f"real_jump_ball{_suf_b}.png"
                        elif o.get("move_dir", 0) != 0:
                            _wi_b = (int(time.monotonic() * 14) % 12) + 1
                            _bfn = f"real_walk_{_wi_b}_ball{_suf_b}.png"
                        else: _bfn = f"real_idle_ball{_suf_b}.png"
                        _bp = os.path.join(_rdir_b, _bfn)
                        if os.path.exists(_bp):
                            from PySide6.QtGui import QPixmap
                            act_pm = QPixmap(_bp)
                    if o.get("move_dir", 0) < 0: o["_last_dir"] = "a"
                    elif o.get("move_dir", 0) > 0: o["_last_dir"] = "d"
                    if o.get("_last_dir", getattr(self, "_last_move_key", "d")) != "a" and o.get("move_dir", 0) == 0 and not o.get("crouching") and abs(float(o.get("vy", 0.0))) <= 0.35 and max(0.0, getattr(self, "drak_until", 0.0) - time.monotonic()) <= 0 and time.monotonic() >= getattr(self, "_toss_until", 0.0):
                        _rp_idle_r = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_Real_Chel", "real_idle.png")
                        if os.path.exists(_rp_idle_r):
                            from PySide6.QtGui import QPixmap
                            act_pm = QPixmap(_rp_idle_r)
                    if o.get("_last_dir", getattr(self, "_last_move_key", "d")) == "a":
                        _rdir_l = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_Real_Chel")
                        _rem_now = max(0.0, getattr(self, "drak_until", 0.0) - time.monotonic())
                        if _rem_now > 0:
                            _f_n = min(6, max(1, int((max(0.0, 0.55 - _rem_now) / 0.55) * 6) + 1))
                            _a_h = any(_pekap_key_name(k_i).lower() == "a" or k_i in (Qt.Key_A, 1060) for k_i in getattr(self, "keys", set())) and (o.get("_last_dir", "d") == "a")
                            _cand_l = os.path.join(_rdir_l, f"{'p1_underleg_hit_' if o.get('crouching') else ('p1_left_whip_' if _a_h else 'real_hit_')}{_f_n}_l.png")
                        elif o.get("crouching"):
                            _cand_l = os.path.join(_rdir_l, "real_crouch_l.png")
                        elif abs(float(o.get("vy", 0.0))) > 0.35:
                            _cand_l = os.path.join(_rdir_l, "real_jump_l.png")
                        elif o.get("move_dir", 0) == 0:
                            _cand_l = os.path.join(_rdir_l, "real_idle_l.png")
                        else:
                            _cand_l = ""
                        if _cand_l and os.path.exists(_cand_l):
                            from PySide6.QtGui import QPixmap
                            act_pm = QPixmap(_cand_l)
                    pass
                _cr_shift = 0.0
                if o["kind"] == "Player" and not o.get("bot") and getattr(self, "grand_items", None):
                    _dh = -1.0 if getattr(self, "_last_move_key", "d") == "a" else 1.0
                    _px = (0.14 if o.get("crouching") else (0.10 if o.get("_in_air") else 0.04)) * _dh
                    _py = 0.76 if o.get("crouching") else (0.58 if o.get("_in_air") else 0.67)
                    for _k0, _g0 in sorted(self.grand_items.items(), key=lambda kv: kv[1].get("paslop", 105)):
                        if _g0.get("paslop", 105) < o.get("paslop", 100):
                            _gx = sx + o["w"]*(0.5+_px) + _g0.get("ox",0.0)*_dh
                            _gy = sy + o["h"]*_py + _g0.get("oy",0.0)
                            _gw, _gh = float(_g0.get("w",20.0)), float(_g0.get("h",20.0))
                            p.save(); p.translate(_gx, _gy)
                            if _g0.get("angle"): p.rotate(-_g0["angle"])
                            _pm = getattr(self, "obj_pixmaps", {}).get(_k0.lower())
                            if _pm and not _pm.isNull(): p.drawPixmap(QRectF(-_gw/2,-_gh/2,_gw,_gh), _pm, QRectF(_pm.rect()))
                            elif _k0.startswith("bis") or _g0.get("kind")=="Ball": p.setPen(QPen(QColor("#09090b"),1.6)); p.setBrush(QColor(_g0.get("color","#ffffff"))); p.drawEllipse(QPointF(0,0),_gw/2,_gh/2)
                            p.restore()
                if o.get("kind") == "Player" and act_pm is not None and not act_pm.isNull():
                    _pl_col = getattr(self, "default_colors", {}).get(o.get("tag", "").lower(), "")
                    if _pl_col:
                        if not hasattr(self, "_swap_pm_cache"): self._swap_pm_cache = {}
                        _mode_c = "to_red" if _pl_col.lower() in ("#ef4444", "#ff0000", "#dc2626", "#f87171") else ("to_blue" if _pl_col.lower() in ("#2563eb", "#0000ff", "#3b82f6", "#1d4ed8") else "")
                        if _mode_c:
                            _ck_pl = (_mode_c, act_pm.cacheKey())
                            if _ck_pl not in self._swap_pm_cache:
                                self._swap_pm_cache[_ck_pl] = _recolor_pm_swap_rb(act_pm, _mode_c)
                            act_pm = self._swap_pm_cache[_ck_pl]
                if o.get("tag") in ("chel_2", "chel_3") and act_pm is not None and not act_pm.isNull():
                    if not hasattr(self, "_swap_pm_cache"): self._swap_pm_cache = {}
                    _ck_sw = (o.get("tag"), act_pm.cacheKey())
                    if _ck_sw not in self._swap_pm_cache:
                        self._swap_pm_cache[_ck_sw] = _recolor_pm_swap_rb(act_pm, "to_red" if o.get("tag") == "chel_2" else "to_blue")
                    act_pm = self._swap_pm_cache[_ck_sw]
                if o.get("kind") == "Player":
                    _fl_y = float(o.get("floor_y", o.get("y", 0.0)))
                    _cur_y = float(o.get("y", 0.0))
                    if not o.get("_in_air", False) and abs(float(o.get("vy", 0.0))) <= 0.4:
                        _fl_y = _cur_y
                        o["floor_y"] = _fl_y
                    _air_h = max(0.0, _cur_y - _fl_y)
                    _sh_sc = max(0.40, 1.0 - _air_h / 260.0)
                    _sh_al = int(130 * _sh_sc)
                    _sh_w = w * 1.15 * _sh_sc
                    _sh_h = max(6.0, h * 0.068 * _sh_sc)
                    _dir_sh = -1.0 if o.get("_last_dir", "a" if o.get("bot") else "d") == "a" else 1.0
                    _sh_sx = sx + w * (0.5 + 0.07 * _dir_sh)
                    _sh_sy = float(gy - _fl_y) + 1.5
                    p.save()
                    p.setPen(Qt.NoPen)
                    p.setBrush(QColor(0, 0, 0, _sh_al))
                    p.drawEllipse(QPointF(_sh_sx, _sh_sy), _sh_w * 0.5, _sh_h * 0.5)
                    p.restore()
                p.drawPixmap(QRectF(sx - w * 0.75, sy - h * 0.015 + _cr_shift, w * 2.5, h * 1.14), act_pm, QRectF(act_pm.rect()))
            elif base_k in sprites and sprites[base_k]:
                p.save(); p.translate(sx - w*0.75, sy - h*0.18); p.scale((w*2.5)/276.0, (h*1.18)/220.0); p.setPen(QPen(QColor("#ffffff"), 3.0))
                for st in sprites[base_k]:
                    if len(st) > 1:
                        pth = QPainterPath(QPointF(st[0][0], st[0][1]))
                        for pt in st[1:]: pth.lineTo(QPointF(pt[0], pt[1]))
                        p.drawPath(pth)
                p.restore()
            elif o["kind"] == "Player":
                cx = sx + w / 2.0
                p.setBrush(Qt.NoBrush)
                p.setPen(QPen(QColor("#ffffff"), max(2.2, h * 0.016), Qt.SolidLine, Qt.RoundCap))
                if o.get("crouching"):
                    ch = h * 0.58
                    cy_p = sy + (h - ch)
                    hr = max(5.0, ch * 0.16)
                    p.drawEllipse(QPointF(cx, cy_p + hr), hr, hr)
                    p.drawLine(QPointF(cx, cy_p + hr * 2), QPointF(cx, cy_p + ch * 0.68))
                    p.drawLine(QPointF(cx - hr * 1.6, cy_p + ch * 0.36), QPointF(cx + hr * 1.6, cy_p + ch * 0.36))
                    p.drawLine(QPointF(cx, cy_p + ch * 0.68), QPointF(cx - hr * 1.4, cy_p + ch * 0.84))
                    p.drawLine(QPointF(cx - hr * 1.4, cy_p + ch * 0.84), QPointF(cx - hr * 1.0, sy + h))
                    p.drawLine(QPointF(cx, cy_p + ch * 0.68), QPointF(cx + hr * 1.4, cy_p + ch * 0.84))
                    p.drawLine(QPointF(cx + hr * 1.4, cy_p + ch * 0.84), QPointF(cx + hr * 1.0, sy + h))
                else:
                    hr = max(5.0, h * 0.11)
                    neck_y = sy + hr * 2.0
                    hip_y = sy + h * 0.64
                    arm_y = sy + h * 0.34
                    p.drawEllipse(QPointF(cx, sy + hr), hr, hr)
                    p.drawLine(QPointF(cx, neck_y), QPointF(cx, hip_y))
                    p.drawLine(QPointF(cx - hr * 1.7, arm_y), QPointF(cx + hr * 1.7, arm_y))
                    p.drawLine(QPointF(cx, hip_y), QPointF(cx - hr * 1.3, sy + h))
                    p.drawLine(QPointF(cx, hip_y), QPointF(cx + hr * 1.3, sy + h))
            elif o["kind"] == "AlchItem":
                p.drawRect(sx, sy, w, h)
                p.drawText(sx + 6, sy + 22, o.get("text", name))
                p.restore(); continue
            elif o["kind"] == "ButtonObj":
                from PySide6.QtGui import QCursor
                _hp_b = QPointF(self.mapFromGlobal(QCursor.pos()))
                _br_rect = QRectF(sx, sy, w, h)
                _hov_b = _br_rect.contains(_hp_b)
                _bcol = QColor(o.get("color") or "#2563eb")
                _btcol = QColor(o.get("text_color") or "#ffffff")
                _bpm = getattr(self, "obj_pixmaps", {}).get(name)
                if _bpm is not None and not _bpm.isNull():
                    p.drawPixmap(_br_rect, _bpm, QRectF(_bpm.rect()))
                    if _hov_b:
                        p.setPen(QPen(QColor("#ffffff"), 2.2)); p.setBrush(Qt.NoBrush); p.drawRoundedRect(_br_rect, 6, 6)
                elif not o.get("text_only", False):
                    p.setBrush(_bcol.lighter(120) if _hov_b else _bcol)
                    p.setPen(QPen(QColor("#ffffff"), 2.5 if _hov_b else 1.8))
                    p.drawRoundedRect(_br_rect, 8, 8)
                p.setPen(QPen(QColor("#fde047") if (_hov_b and o.get("text_only")) else _btcol, 2.0))
                _fb = p.font()
                _fb.setPointSizeF(max(11.0, 12.0 * float(o.get("scale", 1.0))))
                _fb.setBold(True)
                p.setFont(_fb)
                p.drawText(_br_rect, Qt.AlignCenter, o.get("text", ""))
                p.restore(); continue
            elif o["kind"] == "CountdownObj":
                _el_t = time.monotonic() - float(o.get("t0", time.monotonic()))
                _st_n = int(o.get("steps", 3))
                if o.get("is_rev", True):
                    _cur_v = _st_n - int(_el_t)
                    if _cur_v < 1:
                        p.restore(); continue
                else:
                    _cur_v = int(_el_t)
                    if _cur_v > _st_n:
                        p.restore(); continue
                p.setPen(QPen(QColor(o.get("color") or "#ffffff"), 2.0))
                _ft = p.font()
                _ft.setPointSizeF(max(10.0, 11.0 * float(o.get("scale", 1.0))))
                _ft.setBold(True)
                p.setFont(_ft)
                p.drawText(max(5, sx), max(24, min(gy - 5, sy + int(18 * float(o.get("scale", 1.0))))), str(_cur_v))
                p.restore(); continue
            elif o["kind"] == "PrintObj":
                p.setPen(QPen(QColor(o.get("color") or "#ffffff"), 2.0))
                f_pr = p.font()
                f_pr.setPointSizeF(max(9.0, 10.0 * float(o.get("scale", 1.0))))
                f_pr.setBold(float(o.get("scale", 1.0)) > 1.2)
                p.setFont(f_pr)
                p.drawText(max(5, sx), max(24, min(gy - 5, sy + int(16 * float(o.get("scale", 1.0))))), o.get("text", ""))
                p.restore(); continue
            elif o["kind"] == "Timer":
                t_val = max(0.0, time.monotonic() - getattr(self, "start_time", time.monotonic()))
                p.drawText(sx, sy + 16, f"{t_val:.1f} сек")
                p.restore(); continue
            elif o["kind"] == "HP":
                hp = max(0.0, min(100.0, o.get("hp", 100.0)))
                p.drawRect(sx, sy, 120, 16); p.fillRect(sx + 2, sy + 2, int(116 * (hp / 100.0)), 12, QColor("#ffffff"))
            elif o["kind"] == "Ball":
                continue
            else: p.drawRect(sx, sy, w, h)
            is_hov = False
            if o.get("pickup"):
                from PySide6.QtGui import QCursor
                hp_pt = QPointF(self.mapFromGlobal(QCursor.pos()))
                box_r = QRectF(sx - 4, sy - 4, o["w"] + 8, o["h"] + 8)
                sp_key = "pkoaf" if o.get("kind") == "Flashlight" else o.get("sp_name", "")
                sp_pts = [pt for st in (getattr(self, "custom_sprites", {}).get(sp_key) or []) for pt in st]
                if sp_pts:
                    min_x = min(pt[0] for pt in sp_pts) * (o["w"] / 276.0)
                    max_x = max(pt[0] for pt in sp_pts) * (o["w"] / 276.0)
                    min_y = min(pt[1] for pt in sp_pts) * (o["h"] / 260.0)
                    max_y = max(pt[1] for pt in sp_pts) * (o["h"] / 260.0)
                    box_r = QRectF(sx + min_x - 4, sy + min_y - 4, max(1.0, max_x - min_x + 8), max(1.0, max_y - min_y + 8))
                is_hov = box_r.adjusted(-6, -6, 6, 6).contains(hp_pt)
                o["_hovered"] = is_hov
                if is_hov:
                    p.save()
                    p.setPen(QPen(QColor("#38bdf8"), 1.8))
                    p.setBrush(QColor(56, 189, 248, 35))
                    p.drawRoundedRect(box_r, 4, 4)
                    p.restore()
            lbl_top = f"[{o.get('pickup_key', 'E')}] ПОДОБРАТЬ" if o.get("pickup") else ("" if o.get("kind") in ("Platform", "Ball", "Player") else name)
            if is_hov:
                p.setPen(QPen(QColor("#38bdf8"), 1.5))
            p.drawText(sx - 10 if o.get("pickup") else sx, sy - 8, lbl_top)
            if o["kind"] == "Player" and not o.get("bot") and getattr(self, "grand_items", None):
                import math
                _dir_h = -1.0 if getattr(self, "_last_move_key", "d") == "a" else 1.0
                _cx_p = sx + o["w"] * 0.5
                # Точная фиксация ладони под спрайты без паразитного полёта:
                if o.get("crouching"):
                    _px_rel, _py_rel = 0.14 * _dir_h, 0.76
                elif bool(getattr(self, "_drak_in_jump", False)) or o.get("_in_air", False):
                    _px_rel, _py_rel = 0.10 * _dir_h, 0.58
                elif o.get("move_dir", 0) != 0:
                    _px_rel, _py_rel = 0.04 * _dir_h, 0.67
                else:
                    _px_rel, _py_rel = 0.04 * _dir_h, 0.67
                def_ox, def_oy = getattr(self, "grand_offset", [0.0, 0.0])
                for gi, ginfo in self.grand_items.items():
                    if ginfo.get("paslop", 105) < o.get("paslop", 100): continue
                    gox = ginfo.get("ox", def_ox) * _dir_h
                    goy = ginfo.get("oy", def_oy)
                    gx_h = _cx_p + o["w"] * _px_rel + gox
                    gy_h = sy + o["h"] * _py_rel + goy
                    gw, gh = float(ginfo.get("w", 150.0)), float(ginfo.get("h", 34.0))
                    p.save()
                    p.translate(gx_h, gy_h)
                    if ginfo.get("angle"): p.rotate(-ginfo["angle"])
                    pm_g = getattr(self, "obj_pixmaps", {}).get(gi.lower())
                    sp_g = next((v for k, v in getattr(self, "custom_sprites", {}).items() if k.lower() == gi and v), None)
                    if pm_g is not None and not pm_g.isNull():
                        p.drawPixmap(QRectF(-gw / 2.0, -gh / 2.0, gw, gh), pm_g, QRectF(pm_g.rect()))
                    elif sp_g:
                        p.scale(gw / 276.0, gh / 260.0)
                        p.setPen(QPen(QColor(ginfo.get("color", "#ffffff")), 3.0))
                        for st in sp_g:
                            if len(st) > 1:
                                pth = QPainterPath(QPointF(st[0][0], st[0][1]))
                                for pt in st[1:]: pth.lineTo(QPointF(pt[0], pt[1]))
                                p.drawPath(pth)
                    else:
                        p.setPen(QPen(QColor(ginfo.get("color", "#ffffff")), 1.8))
                        p.setBrush(QColor("#0a0a0a"))
                        if gi in ("pekstand", "pekbatch"):
                            p.drawRect(QRectF(-gw/2, -gh/2, gw, gh))
                            p.setPen(QPen(QColor(ginfo.get("color", "#ffffff")), 1.2))
                            if gi == "pekbatch":
                                p.drawLine(QPointF(-gw/2 + 6, -gh/2), QPointF(-gw/2 + 6, gh/2))
                                p.drawLine(QPointF(gw/2 - 6, -gh/2), QPointF(gw/2 - 6, gh/2))
                                yy = -gh/2 + 7.0
                                while yy + 16.0 < gh/2 - 4.0:
                                    p.drawLine(QPointF(-gw/2 + 6, yy), QPointF(gw/2 - 6, yy + 16.0))
                                    p.drawLine(QPointF(gw/2 - 6, yy), QPointF(-gw/2 + 6, yy + 16.0))
                                    yy += 20.0
                            else:
                                p.drawLine(QPointF(-gw/2, -gh/2 + 6), QPointF(gw/2, -gh/2 + 6))
                                p.drawLine(QPointF(-gw/2, gh/2 - 6), QPointF(gw/2, gh/2 - 6))
                                xx = -gw/2 + 7.0
                                while xx + 16.0 < gw/2 - 4.0:
                                    p.drawLine(QPointF(xx, -gh/2 + 6), QPointF(xx + 16.0, gh/2 - 6))
                                    p.drawLine(QPointF(xx + 16.0, -gh/2 + 6), QPointF(xx, gh/2 - 6))
                                    xx += 20.0
                        elif gi.startswith("bis") or ginfo.get("kind") == "Ball": p.setBrush(QColor(ginfo.get("color", "#ffffff"))); p.drawEllipse(QPointF(0, 0), gw/2, gh/2)
                        else: p.drawRect(QRectF(-13, -10, 26, 20)); p.drawText(-10, 4, gi[:4])
                    p.restore()
            if o["kind"] == "Player" and not o.get("bot") and getattr(self, "has_pkoaf", False):
                _psz = getattr(self, "pkoaf_size", 40.0)
                c_off = (o["h"] * 0.42) if o.get("crouching") else 0.0
                pox, poy = getattr(self, "pkoaf_off", (0.0, 0.0))
                fx_h = sx + o["w"] * 0.72 + pox
                fy_h = sy + o["h"] * 0.35 - _psz * 0.35 + c_off - poy
                sp_fl = next((v for k, v in getattr(self, "custom_sprites", {}).items() if k.lower() == "pkoaf" and v), None)
                _pang = getattr(self, "grand_angle", 0.0)
                if sp_fl:
                    p.save()
                    p.translate(fx_h + _psz * 0.4, fy_h + _psz * 0.4)
                    if _pang: p.rotate(-_pang)
                    p.translate(-_psz * 0.4, -_psz * 0.4)
                    p.scale(_psz / 276.0, _psz / 260.0)
                    p.setPen(QPen(QColor("#ffffff"), 3.0))
                    for st in sp_fl:
                        if len(st) > 1:
                            pth = QPainterPath(QPointF(st[0][0], st[0][1]))
                            for pt in st[1:]: pth.lineTo(QPointF(pt[0], pt[1]))
                            p.drawPath(pth)
                    p.restore()
                if getattr(self, "pkoaf_on", True):
                    gc = QColor("#fff5cc"); gc.setAlpha(80)
                    p.setPen(Qt.NoPen); p.setBrush(gc)
                    cn = QPainterPath(QPointF(fx_h + _psz * 0.88, fy_h + _psz * 0.48))
                    cn.lineTo(fx_h + _psz * 0.88 + 240, fy_h + _psz * 0.48 - 70)
                    cn.lineTo(fx_h + _psz * 0.88 + 240, fy_h + _psz * 0.48 + 70)
                    cn.closeSubpath()
                    p.drawPath(cn)
            if is_hov:
                p.setPen(QPen(QColor("#ffffff"), 1.2))
            p.restore()
        if "Bomkl" in getattr(self, "vars", {}):
            p.setPen(QPen(QColor("#ffffff"), 1.2))
            p.drawText(self.width() - 195, 22, f"Bomkl: {self.vars['Bomkl']:.1f}  (H:{len(getattr(self, 'hamal_anims', []))})")
        for i, msg in enumerate(self.logs):
            p.setPen(Qt.NoPen); p.setBrush(QColor(10, 10, 10, 210))
            p.drawRoundedRect(10, 10 + i * 24, 340, 20, 4, 4)
            p.setPen(QPen(QColor("#38bdf8"), 1.5))
            p.drawText(16, 24 + i * 24, msg)
        mp = getattr(self, "_mouse_pos", None)
        if mp is not None:
            mx_w = int(round(mp.x()))
            my_w = int(round(gy - mp.y()))
            hud_txt = f"[{mx_w} {my_w}]"
            pl_c = self.objs.get("chel")
            if pl_c:
                hx_base = pl_c["x"] + pl_c["w"] * 0.72
                hy_base = pl_c["y"] + pl_c["h"] * 0.65
                dx_h = int(round(mx_w - hx_base))
                dy_h = int(round(hy_base - my_w))
                if (dx_h * dx_h + dy_h * dy_h) <= 55 * 55:
                    hud_txt += f"  (Grand [{dx_h} {dy_h}])"
            hov_objs = [
                (nm_h, ob_h) for nm_h, ob_h in self.objs.items()
                if ob_h.get("kind") not in ("PrintObj", "Timer")
                and (ob_h["x"] <= mx_w <= ob_h["x"] + ob_h["w"])
                and (ob_h["y"] <= my_w <= ob_h["y"] + ob_h["h"])
            ]
            if hov_objs:
                top_nm, top_ob = max(hov_objs, key=lambda kv: kv[1].get("paslop", 100 if kv[1].get("kind") == "Player" else 0))
                lbl_h = top_ob.get("tag") or top_nm
                pas_h = top_ob.get("paslop", 100 if top_ob.get("kind") == "Player" else 0)
                hud_txt += f"  (Paslop: {pas_h})"
            f_hud = p.font()
            f_hud.setPointSize(11)
            f_hud.setBold(True)
            p.setFont(f_hud)
            fm_h = p.fontMetrics()
            tw_h = fm_h.horizontalAdvance(hud_txt) + 14
            th_h = fm_h.height() + 6
            hx = min(self.width() - tw_h - 6, int(mp.x()) + 14)
            hy = max(6, int(mp.y()) - th_h - 6)
            p.setPen(QPen(QColor("#ffffff"), 1.5))
            p.setBrush(QColor(10, 10, 10, 220))
            p.drawRoundedRect(hx, hy, tw_h, th_h, 4, 4)
            p.drawText(hx + 7, hy + fm_h.ascent() + 3, hud_txt)

class PekapVoyage(QWidget):
    BASES = [
        {"name": "БАЗА БОЛЬШИХ РУК (СЕКТОР 1)", "x": 0.0, "y": 0.0, "zone": 0},
        {"name": "БАЗА ПЕЩЕРНОГО ЛАБИРИНТА", "x": 26000.0, "y": 0.0, "zone": 1},
        {"name": "БЕЛАЯ ЦИТАДЕЛЬ (СЕКТОР 3)", "x": 45000.0, "y": 0.0, "zone": 2},
        {"name": "СТАНЦИЯ БЕЗДНЫ (СЕКТОР 4)", "x": 63000.0, "y": 0.0, "zone": 3}
    ]

    def __init__(self, studio):
        super().__init__()
        self.studio = studio
        self.setWindowTitle("PEKAP — ПУТЕШЕСТВИЕ: ПРОЛОГ, ПЕЩЕРЫ И БЕЗДНА")
        self.setFixedSize(1080, 720)
        self.setFocusPolicy(Qt.StrongFocus); self.setMouseTracking(True); self._hover_pos = QPointF(-999, -999)
        self.keys = set()
        self.phase = "menu"
        self.saved_phase = "prologue"
        self.menu_idx = 0
        self.my_nick = "Виктор-_-BesSi"
        self.coop_url = "http://26.51.215.167:8765"
        self.coop_guest = {"connected": False, "x": 0.0, "y": 0.0, "facing": 1, "name": "Напарник"}
        self._net_tick = 0
        try:
            import sys
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import pekap_coop_server
            pekap_coop_server.start_bg_server(8765)
            self._srv_started = True
        except Exception:
            self._srv_started = True
        self.cut_t = 0
        self.astro_x, self.astro_y = -95.0, 20.0
        self.astro_vx, self.astro_vy = 0.0, 0.0
        self.pro_wb_pos = (165.0, -95.0)
        self.pro_debris = []
        self.ship_parts = []
        self.sx, self.sy, self.sz = 0.0, 0.0, 0.0
        self.vx, self.vy, self.vz = 0.0, 0.0, 0.0
        self.facing = 1
        self.hull_hp = 100.0
        self.light_on = False
        self.cargo, self.scrap_storage, self.base_storage = [], [], []
        self.voyage_words, self.custom_wb_words = {}, ["Pektin", "Pkoaf"]
        self.gateway_open = self.wb_open = self.upg_open = self.inv_open = False
        self.bp_open = self.art_open = self.rep_open = False
        self.wb_tab = self.wb_sel_idx = self.wb_flash = self.save_banner_t = 0
        self.wb_my_word = self.wb_msg = self.ship_cmd_buf = self.ship_log = ""
        self.ship_cmd_mode = False
        self.last_save_ts = time.monotonic()
        self.sonar_pulse = 0.0
        self.stats = {"speed": 1, "cargo": 1, "oxygen": 1, "armor_pierce": 1, "attack": 1}
        self.sp = 1
        self.collected_total = 0
        self.quest_goal = 10
        self.o2 = 100.0
        self.projectiles, self.blueprints = [], []
        self.ship_mods = {"gun_count": 1, "hyper_tp": False, "dmg_bonus": 0, "pkoaf": False}
        self.leviathan = {"active": False, "x": 0.0, "y": 0.0, "hp": 140}
        self.bp_catalog = [
            {"id": "build_ship", "name": "Чертёж: Космолодка (Пролог)", "reqs": ["Создать объект", "Космолодка", "Винт", "Реактор"], "reward": "Собирает многопалубную космолодку и пересаживает тебя за штурвал!"},
            {
                "id": "twin_gun",
                "name": "Чертёж: Дополнительная Пушка (до 5 шт.)",
                "reqs": ["Создать объект", "Пушка", "Добавить", "Космолодка"],
                "reward": "Добавляет +1 бортовую пушку на субмарину (максимум 5 пушек!)"
            },
            {
                "id": "dmg_up",
                "name": "Чертёж: Фокусировщик Урона",
                "reqs": ["Усилить", "Урон", "Пушка", "Мощь"],
                "reward": "Навсегда увеличивает урон всех орудий лодки"
            },
            {
                "id": "hyper_tp",
                "name": "Чертёж: Гиперпрыжок Субмарины",
                "reqs": ["Телепортироваться", "Космолодка", "Координаты", "Мгновенно"],
                "reward": "Открывает команду телепортации лодки в любую точку [X Y]"
            }
        ]
        self.tier1_pool = [
            ("Создать объект", "{word} {name} [{x} {y}] = создать объект {name} в [{x} {y}]"),
            ("Пушка", "{word} = модуль бортового орудия"),
            ("Добавить", "{word} {part} = присоединить модуль к корпусу"),
            ("Космолодка", "{word} = корпус космической субмарины"),
            ("Винт", "{word} = маршевый двигатель и винт"),
            ("Реактор", "{word} = энергетическое ядро лодки"),
            ("Усилить", "{word} {stat} = усилить характеристику"),
            ("Урон", "{word} = параметр боевой мощи"),
            ("Мощь", "{word} = прибавка +15 к параметру")
        ]
        self.tier2_pool = [
            ("Телепортироваться", "{word} [{x} {y}] = телепорт субмарины в [{x} {y}]"),
            ("Космолодка", "{word} = корпус космической субмарины"),
            ("Винт", "{word} = маршевый двигатель и винт"),
            ("Реактор", "{word} = энергетическое ядро лодки"),
            ("Координаты", "{word} [{x} {y}] = вектор пространственных координат"),
            ("Мгновенно", "{word} = исполнение без задержки"),
            ("Воспроизвести звук", "{word} = акустический импульс субмарины"),
            ("Алхимия: соединить A + B", "{word} {a} + {b} -> {c} = слияние {a} и {b} в {c}")
        ]
        self.stars = [(random.uniform(-5000, 5000), random.uniform(-5000, 5000), random.uniform(-100, 100), random.choice([1, 2])) for _ in range(360)]
        self._build_cave_walls()
        self._load_voyage_save()
        self.wild_nodes = []
        for _ in range(4): self._spawn_wild(initial=True)

        self.btn_wb = QPushButton("ВЕРСТАК [F]", self)
        self.btn_wb.setGeometry(16, 86, 110, 26)
        self.btn_wb.setStyleSheet("background:#fff;color:#000;font-weight:bold;border:1px solid #fff")
        self.btn_wb.setFocusPolicy(Qt.NoFocus)
        self.btn_wb.clicked.connect(self._toggle_wb_btn)

        self.btn_sv = QPushButton("МЕНЮ / СЛОТ [ESC]", self)
        self.btn_sv.setGeometry(134, 86, 145, 26)
        self.btn_sv.setStyleSheet("background:#fff;color:#000;font-weight:bold;border:1px solid #fff")
        self.btn_sv.setFocusPolicy(Qt.NoFocus)
        self.btn_sv.clicked.connect(self._open_main_menu)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(16)

    def _open_main_menu(self):
        if self.phase != "menu":
            self.saved_phase = self.phase
            self.phase = "menu"
            self.wb_open = self.upg_open = self.inv_open = self.bp_open = self.art_open = self.rep_open = False
            self._sfx("click")

    def _init_prologue_debris(self):
        import math
        rng = random.Random()
        self.pro_debris = []
        pro_pool = [
            ("Создать объект", "{word} {name} [{x} {y}] = создать объект {name}"),
            ("Космолодка", "{word} = корпус космической субмарины"),
            ("Винт", "{word} = маршевый двигатель и винт"),
            ("Реактор", "{word} = энергетическое ядро лодки")
        ]
        # Сначала гарантированный чертёж космолодки неподалёку (360м) + 14 кусков космического мусора
        bp_ship = self.bp_catalog[0]
        self.pro_debris.append({"x": 340.0, "y": 170.0, "rot": 15.0, "rot_spd": 0.5, "is_bp": True, "bp": bp_ship, "pts": [(-20,-14),(20,-14),(20,14),(-20,14)]})
        for idx_d in range(14):
            ang = rng.uniform(0, 6.283)
            dist = rng.uniform(330.0, 1050.0)
            fn, tmpl = pro_pool[idx_d % len(pro_pool)]
            pts = [(math.cos(6.283/7*v)*rng.uniform(14, 26), math.sin(6.283/7*v)*rng.uniform(14, 26)) for v in range(7)]
            self.pro_debris.append({
                "x": dist * math.cos(ang), "y": dist * math.sin(ang),
                "func": fn, "tmpl": tmpl, "zone_lvl": 0, "is_scrap": True,
                "pts": pts, "rot": rng.uniform(0, 360), "rot_spd": rng.uniform(-0.8, 0.8)
            })

    def _start_new_game(self):
        self.phase = "cutscene"
        self.saved_phase = "prologue"
        self.cut_t = 0
        self.astro_x, self.astro_y = -95.0, 20.0
        self.astro_vx, self.astro_vy = 0.0, 0.0
        self._init_prologue_debris()
        self.sx = self.sy = self.sz = 0.0
        self.vx = self.vy = self.vz = 0.0
        self.hull_hp = 100.0
        self.cargo.clear(); self.scrap_storage.clear(); self.base_storage.clear()
        self.voyage_words.clear(); self.blueprints.clear()
        self.ship_mods = {"gun_count": 1, "hyper_tp": False, "dmg_bonus": 0, "pkoaf": False}
        self.stats = {"speed": 1, "cargo": 1, "oxygen": 1, "armor_pierce": 1, "attack": 1}
        self.sp = 1; self.collected_total = 0; self.quest_goal = 10; self.o2 = 100.0
        self._save_voyage_progress(False)
        self._sfx("levelup")

    def _build_cave_walls(self):
        rng = random.Random(70010071)
        self.cave_rocks = []
        for _ in range(170):
            ang = rng.uniform(0, 6.283)
            dist = rng.uniform(18600, 35400)
            rx = dist * __import__("math").cos(ang)
            ry = dist * __import__("math").sin(ang)
            if ((rx - 26000.0)**2 + ry**2)**0.5 < 520: continue
            self.cave_rocks.append({"x": rx, "y": ry, "r": rng.uniform(95, 195)})

    def _nearest_base(self):
        return min(self.BASES, key=lambda b: ((b["x"] - self.sx)**2 + (b["y"] - self.sy)**2)**0.5)

    def _max_cargo(self):
        return 2 + self.stats["cargo"] * 2

    def _max_o2(self):
        return 80.0 + self.stats["oxygen"] * 20.0

    def _voyage_save_path(self):
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "pekap_slot1.json")

    def _save_voyage_progress(self, show_banner=True):
        try:
            ph_to_save = self.saved_phase if self.phase == "menu" else self.phase
            if ph_to_save in ("menu", "cutscene"): ph_to_save = "prologue"
            data = {
                "phase": ph_to_save, "ship_parts": self.ship_parts,
                "astro_x": self.astro_x, "astro_y": self.astro_y,
                "pro_debris": getattr(self, "pro_debris", []),
                "sx": self.sx, "sy": self.sy, "sz": self.sz, "hull_hp": self.hull_hp,
                "cargo": self.cargo, "scrap_storage": self.scrap_storage,
                "base_storage": self.base_storage, "voyage_words": self.voyage_words,
                "custom_wb_words": self.custom_wb_words, "blueprints": self.blueprints,
                "ship_mods": self.ship_mods, "stats": self.stats,
                "sp": self.sp, "collected_total": self.collected_total,
                "quest_goal": self.quest_goal, "o2": self.o2
            }
            raw_json = json.dumps(data, ensure_ascii=False, indent=2)
            with open(self._voyage_save_path(), "w", encoding="utf-8") as f:
                f.write(raw_json)
            if os.path.exists("D:/"):
                try:
                    os.makedirs("D:/PEKAP_SAFE", exist_ok=True)
                    with open("D:/PEKAP_SAFE/pekap_slot1.json", "w", encoding="utf-8") as df:
                        df.write(raw_json)
                except Exception:
                    pass
            if show_banner:
                self.save_banner_t = 180
                self.ship_log = "МИР И ПРОГРЕСС СОХРАНЕНЫ В СЛОТ #1!"
        except Exception as ex:
            self.ship_log = f"Ошибка сейва: {ex}"

    def _load_voyage_save(self):
        fp = self._voyage_save_path()
        if not os.path.exists(fp) and os.path.exists("D:/PEKAP_SAFE/pekap_slot1.json"):
            fp = "D:/PEKAP_SAFE/pekap_slot1.json"
        if os.path.exists(fp):
            try:
                d = json.load(open(fp, encoding="utf-8"))
                self.saved_phase = d.get("phase", "prologue")
                if self.saved_phase in ("menu", "cutscene"): self.saved_phase = "prologue"
                if "ship_parts" in d: self.ship_parts = d["ship_parts"]
                self.astro_x = float(d.get("astro_x", -95.0))
                self.astro_y = float(d.get("astro_y", 20.0))
                if "pro_debris" in d and d["pro_debris"]: self.pro_debris = d["pro_debris"]
                self.sx, self.sy, self.sz = float(d.get("sx", 0)), float(d.get("sy", 0)), float(d.get("sz", 0))
                self.hull_hp = float(d.get("hull_hp", 100.0))
                self.cargo = d.get("cargo", [])
                self.scrap_storage = d.get("scrap_storage", [])
                self.base_storage = d.get("base_storage", [])
                self.voyage_words = d.get("voyage_words", {})
                self.custom_wb_words = d.get("custom_wb_words", ["Pektin", "Pkoaf"]) or ["Pektin", "Pkoaf"]
                self.blueprints = d.get("blueprints", [])
                if "ship_mods" in d: self.ship_mods.update(d["ship_mods"])
                if "stats" in d: self.stats.update(d["stats"])
                self.sp = int(d.get("sp", 1))
                self.collected_total = int(d.get("collected_total", 0))
                self.quest_goal = int(d.get("quest_goal", 10))
                self.o2 = float(d.get("o2", self._max_o2()))
            except Exception:
                pass

    def _toggle_wb_btn(self):
        nb = self._nearest_base()
        if ((self.sx - nb["x"])**2 + (self.sy - nb["y"])**2)**0.5 < 360 and abs(self.sz) < 35:
            if not hasattr(self, "scrap_storage"): self.scrap_storage = []
            if not hasattr(self, "wb_tab"): self.wb_tab = 0
            if self.cargo:
                for it_c in self.cargo:
                    if it_c.get("is_scrap"): self.scrap_storage.append(it_c)
                    else: self.base_storage.append(it_c)
                self.cargo.clear(); self._save_voyage_progress(False)
            self.wb_open = not self.wb_open; self.upg_open = False; self.inv_open = False; self.rep_open = False; self._sfx("click")
            words = self._get_wb_words()
            if self.wb_open and (not self.wb_my_word or self.wb_my_word not in words) and words:
                self.wb_my_word = words[0]
        else:
            self.ship_log = "Подплыви к Базе Больших Рук (до 360м, глубина Z=0), чтобы открыть Верстак!"

    def _get_zone(self):
        d = (self.sx**2 + self.sy**2)**0.5
        return 4 if d >= 72000.0 else (3 if d >= 54000.0 else (2 if d >= 36000.0 else (1 if d >= 18000.0 else 0)))

    def _spawn_wild(self, initial=False):
        import math
        ang = random.uniform(0, 6.283)
        dist = random.uniform(1800, 5200) if initial else random.uniform(2500, 6800)
        nx, ny = self.sx + dist * math.cos(ang), self.sy + dist * math.sin(ang)
        in_white = (nx**2 + ny**2)**0.5 >= 18000.0
        pool = self.tier2_pool if in_white else self.tier1_pool
        fn, tmpl = random.choice(pool)
        z_val = round(self.sz + random.uniform(-24, 24), 1)
        pts = []
        verts = random.randint(6, 9)
        for vi in range(verts):
            a_v = (6.283 / verts) * vi + random.uniform(-0.25, 0.25)
            r_v = random.uniform(16, 32)
            pts.append((math.cos(a_v) * r_v, math.sin(a_v) * r_v))
        is_bp = (random.random() < 0.08)
        bp_data = random.choice(self.bp_catalog) if is_bp else None
        self.wild_nodes.append({
            "x": nx, "y": ny, "z": z_val, "func": fn, "tmpl": tmpl,
            "rare": in_white, "pts": pts, "rot": random.uniform(0, 360),
            "rot_spd": random.uniform(-0.8, 0.8), "is_bp": is_bp, "bp": bp_data, "zone_lvl": 2 if (nx**2 + ny**2)**0.5 >= 36000.0 else (1 if in_white else 0)
        })


    def _sfx(self, kind):
        if kind == "sonar": return
        import math, struct
        try:
            from PySide6.QtMultimedia import QAudioSink, QAudioFormat, QMediaDevices
            dev = QMediaDevices.defaultAudioOutput()
            if dev.isNull(): return
            if not hasattr(self, "_pcm_cache"): self._pcm_cache = {}
            if not hasattr(self, "_sinks"): self._sinks = []
            sr = 44100
            if kind not in self._pcm_cache:
                dur = 0.28 if kind == "engine" else (0.22 if kind == "shot" else (0.45 if kind in ("absorb", "melt", "levelup") else 0.12))
                n = int(sr * dur)
                buf = bytearray()
                for i in range(n):
                    t = i / sr
                    env = math.sin(math.pi * min(1.0, t / dur)) ** 0.75
                    if kind == "engine":
                        val = (math.sin(2 * math.pi * 62 * t) * 0.65 + math.sin(2 * math.pi * 124 * t) * 0.35) * env * 0.65
                    elif kind == "shot":
                        val = math.sin(2 * math.pi * (820 * math.exp(-6.0 * t) + 130) * t) * env * 0.65
                    elif kind == "gate":
                        val = math.sin(2 * math.pi * (140 + 95 * (t / dur)) * t) * env * 0.55
                    elif kind == "absorb":
                        val = (math.sin(2 * math.pi * 330 * t) * 0.5 + math.sin(2 * math.pi * 495 * t) * 0.5) * env * 0.60
                    elif kind == "melt":
                        val = math.sin(2 * math.pi * (480 - 260 * (t / dur)) * t) * env * 0.55
                    elif kind == "levelup":
                        f_ch = 440 if t < 0.15 else (554.37 if t < 0.30 else 659.25)
                        val = (math.sin(2 * math.pi * f_ch * t) + 0.3 * math.sin(2 * math.pi * f_ch * 2 * t)) * env * 0.65
                    else:
                        val = math.sin(2 * math.pi * 420 * t) * env * 0.40
                    s16 = int(max(-32767, min(32767, val * 32767)))
                    buf += struct.pack("<hh", s16, s16)
                self._pcm_cache[kind] = bytes(buf)
            fmt = QAudioFormat()
            fmt.setSampleRate(44100)
            fmt.setChannelCount(2)
            fmt.setSampleFormat(QAudioFormat.SampleFormat.Int16)
            sink = QAudioSink(dev, fmt, self)
            sink.setBufferSize(len(self._pcm_cache[kind]) + 4096)
            sink.setVolume(0.95)
            io_dev = sink.start()
            if io_dev:
                io_dev.write(self._pcm_cache[kind])
            self._sinks.append(sink)
            if len(self._sinks) > 10:
                old_s = self._sinks.pop(0)
                old_s.stop(); old_s.deleteLater()
        except Exception:
            pass

    def _load_my_words_vault(self):
        d = "D:/PEKAP_SAFE" if os.path.exists("D:/") else os.path.expanduser("~/PEKAP_SAFE")
        wf = os.path.join(d, "my_created_words.json")
        base_def = ["Pektin", "Pkoaf"]
        if os.path.exists(wf):
            try:
                saved = json.load(open(wf, encoding="utf-8"))
                return list(dict.fromkeys(base_def + saved))
            except Exception: pass
        return base_def

    def _save_my_words_vault(self):
        try:
            d = "D:/PEKAP_SAFE" if os.path.exists("D:/") else os.path.expanduser("~/PEKAP_SAFE")
            os.makedirs(d, exist_ok=True)
            wf = os.path.join(d, "my_created_words.json")
            old = json.load(open(wf, encoding="utf-8")) if os.path.exists(wf) else []
            merged = list(dict.fromkeys(["Pektin", "Pkoaf"] + old + getattr(self, "custom_wb_words", [])))
            self.custom_wb_words = merged
            with open(wf, "w", encoding="utf-8") as f:
                json.dump(merged, f, ensure_ascii=False, indent=2)
        except Exception: pass

    def _known_studio_word(self, func_name):
        fl = func_name.lower()
        # Сначала проверяем уже вплавленные слова в путешествии
        for wk, fv in getattr(self, "voyage_words", {}).items():
            if fv.lower() == fl:
                return wk
        # Ищем в памяти связей ниточками (word_memory)
        mem = getattr(self.studio.linker, "word_memory", {})
        for wk, desc in mem.items():
            dl = str(desc).lower()
            if (fl in dl or dl in fl) and len(wk) > 1:
                return wk
        # Ищем в правилах словаря (_full_dict)
        kw_map = {
            "создать объект": "созда",
            "удалить объект": "удал",
            "фонарик": "фонар",
            "воспроизвести звук": "звук",
            "телепортироваться": "телепорт",
            "алхимия: соединить a + b": "алхим"
        }
        needle = kw_map.get(fl, fl[:6])
        for line in getattr(self.studio, "_full_dict", "").splitlines():
            if "=" not in line: continue
            left, right = [x.strip() for x in line.split("=", 1)]
            if needle and needle in right.lower():
                w0 = left.split()[0]
                if w0 and not w0.startswith("{") and not w0.startswith("["):
                    return w0
        if "фонарик" in fl: return "Pkoaf"
        if "добавить" in fl: return "Pektin"
        return ""

    def _get_wb_words(self):
        base = [n["text"] for n in self.studio.linker.top_nodes if re.match(r"^[A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*$", n["text"])]
        custom = self._load_my_words_vault()
        return list(dict.fromkeys(custom + base))

    def keyPressEvent(self, e):
        sc = e.nativeScanCode(); ch = e.text(); chl = ch.lower()
        if getattr(self, "coop_url", "") and not getattr(self, "_url_copied", False):
            self._url_copied = True
            QApplication.clipboard().setText(self.coop_url)
            self.ship_log = f"ССЫЛКА СКОПИРОВАНА В БУФЕР! Пароль: 2222 | {self.coop_url}"
        if self.phase == "menu":
            if e.key() == Qt.Key_N or chl in ("n", "т") or sc == 49:
                self._change_my_nick(); return
            if ch == "1":
                self._load_voyage_save(); self.phase = self.saved_phase or "prologue"; self._sfx("levelup"); return
            if ch == "2":
                self._start_new_game(); return
            if ch == "3":
                self._save_voyage_progress(True); self._sfx("levelup"); return
            if ch == "4":
                self._host_coop_lobby(); return
            if ch == "5":
                self._join_coop_lobby(); return
            if e.key() in (Qt.Key_Up, Qt.Key_W) or chl in ("w", "ц"):
                self.menu_idx = (self.menu_idx - 1) % 5; self._sfx("click")
            elif e.key() in (Qt.Key_Down, Qt.Key_S) or chl in ("s", "ы"):
                self.menu_idx = (self.menu_idx + 1) % 5; self._sfx("click")
            elif e.key() in (Qt.Key_Return, Qt.Key_Enter) or sc == 28:
                if self.menu_idx == 0: self._load_voyage_save(); self.phase = self.saved_phase or "prologue"; self._sfx("levelup")
                elif self.menu_idx == 1: self._start_new_game()
                elif self.menu_idx == 2: self._save_voyage_progress(True); self._sfx("levelup")
                elif self.menu_idx == 3: self._host_coop_lobby()
                else: self._join_coop_lobby()
            return

        if self.phase == "cutscene":
            if e.key() in (Qt.Key_Space, Qt.Key_Return, Qt.Key_Enter, Qt.Key_Escape):
                self.phase = "prologue"; self._sfx("gate")
            return
        if self.phase == "prologue":
            self._sync_coop_step()
            if not getattr(self, "pro_debris", []):
                import math
                rng_r = random.Random()
                for idx_r in range(8):
                    ang_r = rng_r.uniform(0, 6.283)
                    dist_r = rng_r.uniform(290.0, 560.0)
                    pts_r = [(math.cos(6.283/7*v)*rng_r.uniform(14, 24), math.sin(6.283/7*v)*rng_r.uniform(14, 24)) for v in range(7)]
                    self.pro_debris.append({"x": dist_r*math.cos(ang_r), "y": dist_r*math.sin(ang_r), "func": "Винт", "tmpl": "{word} = маршевый двигатель и винт", "zone_lvl": 0, "is_scrap": True, "pts": pts_r, "rot": rng_r.uniform(0, 360), "rot_spd": 0.5})
            if getattr(self, "wb_new_mode", False) or self.wb_open:
                pass
            else:
                self.keys.add(e.key()); self.keys.add(sc)
                if e.key() == Qt.Key_Escape: self._open_main_menu(); return
                if e.key() == Qt.Key_E or chl in ("e", "у") or sc == 18:
                    for db in list(self.pro_debris):
                        if ((self.astro_x - db["x"])**2 + (self.astro_y - db["y"])**2)**0.5 < 85:
                            if db.get("is_bp"):
                                self.pro_debris.remove(db)
                                if not any(x["id"] == db["bp"]["id"] for x in self.blueprints):
                                    self.blueprints.append(db["bp"])
                                self._sfx("levelup"); self.ship_log = "НАЙДЕН ЧЕРТЁЖ КОСМОЛОДКИ! Лети к Полевому Верстаку у Белой Дыры [F]!"
                            else:
                                if len(self.cargo) >= 4:
                                    self.ship_log = "Рюкзак скафандра полон (4/4)! Сдай мусор в Полевой Верстак [F]!"; break
                                self.pro_debris.remove(db); self.cargo.append(db); self._sfx("absorb")
                                self.ship_log = f"Подобран обломок мусора ({len(self.cargo)}/4). Очисти его на Полевом Верстаке [F]!"
                            break
                    return
                if e.key() == Qt.Key_F or chl in ("f", "а") or sc == 33:
                    wx_p, wy_p = getattr(self, "pro_wb_pos", (165.0, -95.0))
                    if ((self.astro_x - wx_p)**2 + (self.astro_y - wy_p)**2)**0.5 < 140:
                        if self.cargo:
                            self.scrap_storage.extend(self.cargo); self.cargo.clear()
                        self.wb_open = True; self.wb_tab = 0; self._sfx("click")
                        words = self._get_wb_words()
                        if (not self.wb_my_word or self.wb_my_word not in words) and words: self.wb_my_word = words[0]
                    else:
                        self.ship_log = "Подлети ближе к Полевому Верстаку у Белой Дыры, чтобы открыть его [F]!"
                    return
        if e.key() == Qt.Key_L or chl in ("l", "д") or sc == 38:
            if not (self.wb_open or self.upg_open or self.inv_open or self.ship_cmd_mode):
                if not self.ship_mods.get("pkoaf", False): self.ship_log = "Прожектор Pkoaf ещё не установлен! Найди артефакт Pkoaf и собери чертёж на Базе [F]."; return
                self.light_on = not getattr(self, "light_on", False); self._sfx("click"); return
        if getattr(self, "wb_new_mode", False):
            if e.key() == Qt.Key_Escape: self.wb_new_mode = False; self.wb_new_buf = ""
            elif e.key() in (Qt.Key_Return, Qt.Key_Enter):
                nw = self.wb_new_buf.strip()
                if nw:
                    if not hasattr(self, "custom_wb_words"): self.custom_wb_words = []
                    if nw not in self.custom_wb_words: self.custom_wb_words.append(nw)
                    self._save_my_words_vault()
                    self.wb_my_word = nw
                    self.wb_msg = f"Создано новое слово: «{nw}»!"
                    self._sfx("levelup")
                self.wb_new_mode = False; self.wb_new_buf = ""
            elif e.key() == Qt.Key_Backspace: self.wb_new_buf = self.wb_new_buf[:-1]
            elif ch and ch.isprintable() and ch != " ": self.wb_new_buf += ch
            return
        if self.ship_cmd_mode:
            if e.key() == Qt.Key_Escape: self.ship_cmd_mode = False; self.ship_cmd_buf = ""
            elif e.key() in (Qt.Key_Return, Qt.Key_Enter):
                self._exec_ship_pekap(self.ship_cmd_buf.strip()); self.ship_cmd_mode = False; self.ship_cmd_buf = ""
            elif e.key() == Qt.Key_Backspace: self.ship_cmd_buf = self.ship_cmd_buf[:-1]
            elif ch and ch.isprintable(): self.ship_cmd_buf += ch
            return
        self.keys.add(e.key()); self.keys.add(sc)
        if e.key() == Qt.Key_F5 or sc == 63:
            self._save_voyage_progress(True); self._sfx("levelup"); return
        if e.key() == Qt.Key_Escape:
            if any([self.wb_open, self.upg_open, self.inv_open, self.bp_open, self.art_open, self.rep_open]):
                self.wb_open = self.upg_open = self.inv_open = self.bp_open = self.art_open = self.rep_open = False
            else:
                self._open_main_menu()
            return
        if not (self.wb_open or self.upg_open or self.inv_open) and (e.key() == Qt.Key_O or chl in ("o", "щ") or sc == 24):
            self.rep_open = not getattr(self, "rep_open", False); self.bp_open = False; self.art_open = False; self._sfx("click"); return
        if not (self.wb_open or self.upg_open or self.inv_open or getattr(self, "art_open", False)) and (e.key() == Qt.Key_B or chl in ("b", "и") or sc == 48):
            self.bp_open = not getattr(self, "bp_open", False); self.rep_open = False; self._sfx("click"); return
        if not (self.wb_open or self.upg_open or self.inv_open or getattr(self, "bp_open", False)) and (e.key() == Qt.Key_K or chl in ("k", "л") or sc == 37):
            self.art_open = not getattr(self, "art_open", False); self.rep_open = False; self._sfx("click"); return
        if not (self.wb_open or self.upg_open) and (e.key() == Qt.Key_I or chl in ("i", "ш") or sc == 23):
            self.inv_open = not self.inv_open; self._sfx("click"); return
        if not (self.wb_open or self.inv_open) and (e.key() == Qt.Key_U or chl in ("u", "г") or sc == 22):
            self.upg_open = not self.upg_open; self._sfx("click"); return
        if not (self.wb_open or self.upg_open or self.inv_open) and (e.key() == Qt.Key_G or chl in ("g", "п") or sc == 34):
            self.ship_cmd_mode = True; self.ship_cmd_buf = ""; return
        if e.key() == Qt.Key_E or chl in ("e", "у") or sc == 18:
            if not (self.wb_open or self.upg_open):
                self.gateway_open = not self.gateway_open; self._sfx("gate")
        if (e.key() == Qt.Key_Space or sc == 57) and not e.isAutoRepeat() and not (self.wb_open or self.upg_open or self.inv_open or self.ship_cmd_mode):
            if getattr(self, "_fire_cd", 0) <= 0:
                self._fire_cd = 12
                dmg = self.stats["attack"] * 10 + self.stats["armor_pierce"] * 5 + getattr(self, "ship_mods", {}).get("dmg_bonus", 0)
                g_cnt = max(1, min(5, getattr(self, "ship_mods", {}).get("gun_count", 2 if getattr(self, "ship_mods", {}).get("twin_gun") else 1)))
                offsets = [-14, 14, -26, 26, 0][:g_cnt]
                for off_y in offsets:
                    self.projectiles.append({"x": self.sx + self.facing * 162, "y": self.sy + off_y, "vx": self.vx + self.facing * 19.5, "life": 55, "dmg": dmg})
                self._sfx("shot")
            return
        if e.key() == Qt.Key_F or chl in ("f", "а") or sc == 33:
            self._toggle_wb_btn(); return
        if self.upg_open and ch in ("1", "2", "3", "4", "5"):
            keys_map = {"1": "speed", "2": "cargo", "3": "oxygen", "4": "armor_pierce", "5": "attack"}
            sk = keys_map[ch]
            if self.sp > 0:
                self.stats[sk] += 1; self.sp -= 1
                if sk == "oxygen": self.o2 = self._max_o2()
                self._sfx("levelup"); self._save_voyage_progress(False)
            return
        if getattr(self, "rep_open", False) and (e.key() == Qt.Key_C or chl in ("c", "с")):
            rep_txt = self._build_research_report()
            QApplication.clipboard().setText(rep_txt)
            self.ship_log = "Отчёт скопирован в буфер и сохранён в research_report.txt!"
            self._sfx("levelup"); return
        if self.wb_open:
            if not hasattr(self, "scrap_storage"): self.scrap_storage = []
            if not hasattr(self, "wb_tab"): self.wb_tab = 0
            if e.key() == Qt.Key_Tab or sc == 15:
                self.wb_tab = (self.wb_tab + 1) % 4; self.wb_sel_idx = 0; self.wb_msg = ""; self._sfx("click"); return
            if self.wb_tab == 2:
                charged = list(self.voyage_words.keys())
                if not hasattr(self, "bp_idx"): self.bp_idx = 0
                if not hasattr(self, "bp_w_pick"): self.bp_w_pick = 0
                if not hasattr(self, "bp_code_line"): self.bp_code_line = []
                if e.key() == Qt.Key_Q or chl in ("q", "й"):
                    if self.blueprints: self.bp_idx = (self.bp_idx - 1) % len(self.blueprints); self.bp_code_line = []; self._sfx("click")
                elif e.key() == Qt.Key_E or chl in ("e", "у"):
                    if self.blueprints: self.bp_idx = (self.bp_idx + 1) % len(self.blueprints); self.bp_code_line = []; self._sfx("click")
                elif e.key() in (Qt.Key_Left, Qt.Key_A) or chl in ("a", "ф"):
                    if charged: self.bp_w_pick = (self.bp_w_pick - 1) % len(charged); self._sfx("click")
                elif e.key() in (Qt.Key_Right, Qt.Key_D) or chl in ("d", "в"):
                    if charged: self.bp_w_pick = (self.bp_w_pick + 1) % len(charged); self._sfx("click")
                elif e.key() == Qt.Key_Space or sc == 57:
                    if charged:
                        self.bp_code_line.append(charged[self.bp_w_pick % len(charged)]); self._sfx("click")
                elif e.key() == Qt.Key_Backspace:
                    if self.bp_code_line: self.bp_code_line.pop(); self._sfx("click")
                elif e.key() in (Qt.Key_Return, Qt.Key_Enter) or sc == 28:
                    self._do_craft_blueprint()
                return
            if self.wb_tab == 3: return
            if self.wb_tab == 0:
                if e.key() in (Qt.Key_Up, Qt.Key_W) or chl in ("w", "ц"):
                    if self.scrap_storage: self.wb_sel_idx = (self.wb_sel_idx - 1) % len(self.scrap_storage); self._sfx("click")
                elif e.key() in (Qt.Key_Down, Qt.Key_S) or chl in ("s", "ы"):
                    if self.scrap_storage: self.wb_sel_idx = (self.wb_sel_idx + 1) % len(self.scrap_storage); self._sfx("click")
                elif e.key() in (Qt.Key_Return, Qt.Key_Enter):
                    self._do_clean_scrap()
                return
            words = self._get_wb_words()
            if e.key() in (Qt.Key_Up, Qt.Key_W) or chl in ("w", "ц"):
                if self.base_storage:
                    self.wb_sel_idx = (self.wb_sel_idx - 1) % len(self.base_storage); self._sfx("click")
                    kw_auto = self._known_studio_word(self.base_storage[self.wb_sel_idx]["func"])
                    if kw_auto: self.wb_my_word = kw_auto
            elif e.key() in (Qt.Key_Down, Qt.Key_S) or chl in ("s", "ы"):
                if self.base_storage:
                    self.wb_sel_idx = (self.wb_sel_idx + 1) % len(self.base_storage); self._sfx("click")
                    kw_auto = self._known_studio_word(self.base_storage[self.wb_sel_idx]["func"])
                    if kw_auto: self.wb_my_word = kw_auto
            elif e.key() in (Qt.Key_Right, Qt.Key_D) or chl in ("d", "в"):
                if words:
                    cur_i = words.index(self.wb_my_word) if self.wb_my_word in words else -1
                    self.wb_my_word = words[(cur_i + 1) % len(words)]; self._sfx("click")
            elif e.key() in (Qt.Key_Left, Qt.Key_A) or chl in ("a", "ф"):
                if words:
                    cur_i = words.index(self.wb_my_word) if self.wb_my_word in words else 0
                    self.wb_my_word = words[(cur_i - 1) % len(words)]; self._sfx("click")
            elif e.key() == Qt.Key_N or chl in ("n", "т") or sc == 49:
                self.wb_new_mode = True; self.wb_new_buf = ""; self._sfx("click")
            elif e.key() in (Qt.Key_Return, Qt.Key_Enter) or sc == 28: self._do_in_game_absorb()
            elif e.key() == Qt.Key_X or chl in ("x", "ч") or sc == 45: self._do_in_game_melt()
            elif e.key() == Qt.Key_M or chl in ("m", "ь") or sc == 50: self._do_recycle_10_to_sp()
            return

    def mousePressEvent(self, e):
        if self.phase == "menu" and e.button() == Qt.LeftButton:
            mx, my = e.position().x(), e.position().y()
            if 340 <= mx <= 740 and 158 <= my <= 194:
                self._change_my_nick(); return
            if 270 <= mx <= 810 and 585 <= my <= 655:
                self._load_voyage_save(); self.phase = self.saved_phase or "prologue"; self._sfx("levelup"); return
            for bi in range(5):
                by = 215 + bi * 54
                if 320 <= mx <= 760 and by <= my <= by + 44:
                    self.menu_idx = bi
                    if bi == 0: self._load_voyage_save(); self.phase = self.saved_phase or "prologue"; self._sfx("levelup")
                    elif bi == 1: self._start_new_game()
                    elif bi == 2: self._save_voyage_progress(True); self._sfx("levelup")
                    elif bi == 3: self._host_coop_lobby()
                    else: self._join_coop_lobby()
                    return
            return
        if self.wb_open and e.button() == Qt.LeftButton:
            mx, my = e.position().x(), e.position().y()
            wx0, wy0, ww, wh = 180, 115, self.width() - 360, 445
            if wy0 <= my <= wy0 + 38 and wx0 <= mx <= wx0 + ww:
                self.wb_tab = int((mx - wx0) // (ww / 4.0))
                self.wb_sel_idx = 0; self.wb_msg = ""; self._sfx("click"); return
            if self.wb_tab == 1 and wx0 + 28 <= mx <= wx0 + 278 and wy0 + 165 <= my <= wy0 + 210:
                self.wb_new_mode = True; self.wb_new_buf = ""; self._sfx("click"); return
            if self.wb_tab == 2 and wx0 + 24 <= mx <= wx0 + ww - 24 and wy0 + 144 <= my <= wy0 + 220:
                charged = list(self.voyage_words.keys())
                col_i = int((mx - (wx0 + 24)) // 224)
                row_i = int((my - (wy0 + 144)) // 38)
                idx_hit = row_i * 3 + col_i
                if 0 <= idx_hit < len(charged):
                    if not hasattr(self, "bp_code_line"): self.bp_code_line = []
                    self.bp_w_pick = idx_hit
                    self.bp_code_line.append(charged[idx_hit]); self._sfx("click")
                return
            if wy0 + 290 <= my <= wy0 + 332 and wx0 <= mx <= wx0 + ww:
                if self.wb_tab == 0: self._do_clean_scrap()
                elif self.wb_tab == 2: self._do_craft_blueprint()
                else:
                    if mx < wx0 + ww * 0.36: self._do_in_game_absorb()
                    elif mx < wx0 + ww * 0.62: self._do_in_game_melt()
                    elif mx < wx0 + ww * 0.85: self._do_recycle_10_to_sp()
                    else: self.wb_open = False
                return
    def keyReleaseEvent(self, e):
        self.keys.discard(e.key()); self.keys.discard(e.nativeScanCode())

    def _build_research_report(self):
        g_cnt = max(1, min(5, getattr(self, "ship_mods", {}).get("gun_count", 1)))
        lines = [
            "=== ЭКСПЕДИЦИОННЫЙ ОТЧЁТ ПО ИССЛЕДОВАНИЮ КОСМОСА PEKAP ===",
            f"Открыто артефактов: {self.collected_total}  |  Чертежей: {len(self.blueprints)}  |  Пушек на лодке: {g_cnt}/5  |  Бонус урона: +{self.ship_mods.get('dmg_bonus',0)}",
            "",
            "--- ВЫПЛАВЛЕННЫЕ СЛОВА (ГОТОВЫЕ ПРАВИЛА ДЛЯ СЛОВАРЯ PEKAP) ---"
        ]
        if not self.voyage_words:
            lines.append("(Пока нет выплавленных слов)")
        else:
            for w_k, fn_v in self.voyage_words.items():
                lines.append(f"{w_k} = {fn_v}")
        lines.append("")
        lines.append("--- ОЧИЩЕННЫЕ КРИСТАЛЛЫ НА СКЛАДЕ БАЗЫ ---")
        for it in self.base_storage:
            lines.append(f"• {it['func']}   (шаблон: {it.get('tmpl', '')})")
        lines.append("")
        lines.append("--- ИЗУЧЕННЫЕ ЧЕРТЕЖИ ---")
        for bp in self.blueprints:
            reqs = " -> ".join(bp.get("reqs", []))
            lines.append(f"• {bp['name']}: [{reqs}] => {bp['reward']}")
        txt = "\n".join(lines)
        try:
            d = "D:/PEKAP_SAFE" if os.path.exists("D:/") else os.path.expanduser("~/PEKAP_SAFE")
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "research_report.txt"), "w", encoding="utf-8") as rf:
                rf.write(txt)
        except Exception:
            pass
        return txt

    def _exec_ship_pekap(self, cmd):
        if not cmd: return
        w0 = cmd.split()[0]
        fn = self.voyage_words.get(w0, "")
        if not fn:
            self.ship_log = f"Слово «{w0}» ещё не выплавлено в Верстаке!"; return
        fl = fn.lower()
        if "телепорт" in fl:
            m_xy = re.search(r"\[\s*(-?[0-9.]+)\s+(-?[0-9.]+)\s*\]", cmd)
            tx = float(m_xy.group(1)) if m_xy else 0.0
            ty = float(m_xy.group(2)) if m_xy else 0.0
            self.sx, self.sy, self.sz = tx, ty, 0.0; self.vx = self.vy = self.vz = 0.0
            self._sfx("absorb"); self.ship_log = f"ТЕЛЕПОРТ СУБМАРИНЫ В [{int(tx)} {int(ty)}]!"
        elif "звук" in fl:
            self._sfx("sonar"); self.ship_log = "АКУСТИЧЕСКИЙ ИМПУЛЬС СУБМАРИНЫ!"
        else:
            self.ship_log = f"Активировано на борту: {w0} ({fn})"

    def _do_craft_blueprint(self):
        if not self.blueprints:
            self.wb_msg = "Нет найденных чертежей! Ищи контейнеры чертежей в космосе."; return
        bp = self.blueprints[getattr(self, "bp_idx", 0) % len(self.blueprints)]
        reqs = bp.get("reqs", [bp.get("req1", ""), bp.get("req2", "")])
        line_words = getattr(self, "bp_code_line", [])
        if len(line_words) != len(reqs):
            self.wb_msg = f"В строке кода должно быть {len(reqs)} слов(а) по чертежу (сейчас: {len(line_words)})!"; return
        for idx_r, req_fn in enumerate(reqs):
            w_cand = line_words[idx_r]
            got_fn = self.voyage_words.get(w_cand, "")
            if got_fn != req_fn:
                self.wb_msg = f"Слово «{w_cand}» имеет силу [{got_fn or 'пусто'}], а по чертежу на {idx_r+1}-м месте нужно [{req_fn}]!"; return
        slots = list(line_words)
        self.bp_code_line = []
        if bp["id"] == "build_ship":
            self.phase = "voyage"; self.saved_phase = "prologue"; self.wb_open = False
            self.sx = self.sy = self.sz = 0.0; self.o2 = self._max_o2(); self.hull_hp = 100.0
            self._save_voyage_progress(True); self._sfx("levelup")
            self.ship_log = "КОД ИСПОЛНЕН: КОСМОЛОДКА ПОСТРОЕНА! ДОБРО ПОЖАЛОВАТЬ НА БОРТ!"; return
        if bp["id"] == "twin_gun":
            cur_g = self.ship_mods.get("gun_count", 2 if self.ship_mods.get("twin_gun") else 1)
            if cur_g >= 5:
                self.wb_msg = "На субмарине уже установлено максимум (5 из 5 пушек)!"; return
            self.ship_mods["gun_count"] = cur_g + 1
        elif bp["id"] == "dmg_up": self.ship_mods["dmg_bonus"] = self.ship_mods.get("dmg_bonus", 0) + 15
        elif bp["id"] == "hyper_tp": self.ship_mods["hyper_tp"] = True
        elif bp["id"] == "pkoaf": self.ship_mods["pkoaf"] = True
        self.wb_flash = 55
        self.wb_msg = f"СИНТЕЗ ЗАВЕРШЁН! Цепочка «{' '.join(slots)}» собрана! {bp['reward']}"
        self._sfx("levelup"); self._save_voyage_progress(True)

    def _do_clean_scrap(self):
        if not getattr(self, "scrap_storage", []):
            self.wb_msg = "Нет металлолома для очистки! Собери обломки в космосе."; return
        idx = min(self.wb_sel_idx, len(self.scrap_storage) - 1)
        scrap = self.scrap_storage.pop(idx)
        self.wb_sel_idx = max(0, idx - 1)
        zlvl = scrap.get("zone_lvl", 0)
        chance = 0.20 if zlvl == 2 else (0.35 if zlvl == 1 else 0.50)
        roll = random.random()
        if zlvl == 2 and roll < 0.02:
            scrap["is_scrap"] = False
            scrap["func"] = random.choice(["Ядро Абсолюта (Всесильный модификатор)", "Сингулярность PEKAP (Мгновенный синтез)", "Код Демиурга (x5 Урон и Скорость)"])
            self.base_storage.append(scrap)
            self.collected_total += 1
            self.wb_flash = 85
            self.wb_msg = f"ЛЕГЕНДАРНАЯ НАХОДКА БЕЗДНЫ (2%)!\nВЫ НАШЛИ АРТЕФАКТ: «{scrap['func']}»! ПОЗДРАВЛЯЕМ!"
            self._sfx("levelup")
            if self.collected_total >= self.quest_goal:
                self.sp += 1; self.quest_goal += 10
                self.ship_log = f"ЗАДАНИЕ ВЫПОЛНЕНО! +1 ОЧКО ПРОКАЧКИ [U]!"
        elif roll < chance or (zlvl == 0 and any(m not in (set(self.voyage_words.values()) | {x["func"] for x in self.base_storage}) for m in ("Создать объект", "Космолодка", "Винт", "Реактор"))):
            owned = set(self.voyage_words.values()) | {x["func"] for x in self.base_storage}
            pool_cur = self.tier2_pool if zlvl >= 1 else self.tier1_pool
            missing = [it for it in pool_cur if it[0] not in owned]
            if missing and random.random() < 0.85:
                fn_new, tmpl_new = random.choice(missing)
            else:
                fn_new, tmpl_new = random.choice(pool_cur)
            scrap["func"], scrap["tmpl"] = fn_new, tmpl_new
            scrap["is_scrap"] = False
            self.base_storage.append(scrap)
            self.collected_total += 1
            self.wb_flash = 45
            art_name = random.choice(["Кристалл Эха", "Сфера Импульса", "Ядро Пустоты", "Осколок Разума", "Модуль Бездны", "Артефакт Синтеза"])
            self.wb_msg = f"ВЫ НАШЛИ НОВЫЙ ИНОРОДНЫЙ ОБЪЕКТ: «{art_name}»!\nСкрытая способность: [{scrap['func']}]. ПОЗДРАВЛЯЕМ!"
            self._sfx("levelup")
            if self.collected_total >= self.quest_goal:
                self.sp += 1; self.quest_goal += 10
                self.ship_log = f"ЗАДАНИЕ ВЫПОЛНЕНО! +1 ОЧКО ПРОКАЧКИ [U]!"
        else:
            self.wb_flash = 0
            self.wb_msg = "ОЧИСТКА ЗАВЕРШЕНА: внутри оказался только пустой космический хлам."
            self._sfx("melt")
        self._save_voyage_progress(False)

    def _do_in_game_absorb(self):
        if not self.wb_my_word or not self.base_storage:
            self.wb_msg = "Выбери слово [A/D] и кристалл [W/S]!"; return
        if self.wb_my_word in self.voyage_words:
            self.wb_msg = f"«{self.wb_my_word}» уже заряжено — нажми [X], чтобы сначала расплавить!"; return
        idx = min(self.wb_sel_idx, len(self.base_storage) - 1)
        stolen = self.base_storage.pop(idx)
        self.wb_sel_idx = max(0, idx - 1)
        self.voyage_words[self.wb_my_word] = stolen["func"]
        self._sfx("absorb"); self._save_voyage_progress(True)
        self.wb_msg = f"ГОТОВО: «{self.wb_my_word}» = [{stolen['func']}]"

    def _do_recycle_10_to_sp(self):
        if len(self.base_storage) < 10:
            self.wb_msg = f"Для переплавки в Очко Прокачки нужно 10 кристаллов на складе (сейчас: {len(self.base_storage)}/10)!"; return
        seen = set()
        dups, uniq = [], []
        for it in self.base_storage:
            if it["func"] in seen: dups.append(it)
            else: seen.add(it["func"]); uniq.append(it)
        pool_burn = dups + uniq
        burned = pool_burn[:10]
        self.base_storage = pool_burn[10:]
        self.wb_sel_idx = 0
        self.sp += 1
        self.wb_flash = 50
        self.wb_msg = f"ПЕРЕПЛАВКА ЗАВЕРШЕНА! 10 кристаллов-дубликатов переплавлены в +1 ОЧКО ПРОКАЧКИ (SP: {self.sp})!"
        self._sfx("levelup"); self._save_voyage_progress(True)

    def _do_in_game_melt(self):
        if not self.wb_my_word or self.wb_my_word not in self.voyage_words:
            self.wb_msg = "Слово чистое — нечего расплавлять!"; return
        fn = self.voyage_words.pop(self.wb_my_word)
        self.base_storage.append({"func": fn, "tmpl": f"{{word}} = {fn}", "rare": False})
        self._sfx("melt"); self._save_voyage_progress(True)
        self.wb_msg = f"РАСПЛАВЛЕНО: [{fn}] возвращено в кристалл!"

    def _change_my_nick(self):
        nm, ok = QInputDialog.getText(self, "Позывной игрока", "Впиши своё имя (чтобы не путать игроков):", text=getattr(self, "my_nick", "Господин Анунак"))
        if ok and nm.strip():
            self.my_nick = nm.strip()[:22]
            self.ship_log = f"Твой позывной: {self.my_nick}"
            self._sfx("click")

    def _join_coop_lobby(self):
        nm, ok0 = QInputDialog.getText(self, "Твой позывной", "Впиши своё имя:", text=getattr(self, "my_nick", "Напарник"))
        if ok0 and nm.strip(): self.my_nick = nm.strip()[:22]
        url, ok1 = QInputDialog.getText(self, "Присоединиться к лобби", "Вставь ссылку друга (https://...trycloudflare.com):")
        if not ok1 or not url.strip(): return
        pwd, ok2 = QInputDialog.getText(self, "Пароль лобби", "Введи пароль лобби друга:", QLineEdit.Password)
        if not ok2: return
        u = url.strip().rstrip("/")
        import urllib.request
        try:
            req = urllib.request.Request(u + "/api/auth", data=json.dumps({"pwd": pwd.strip(), "nick": self.my_nick}).encode("utf-8"), headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=6) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                if res.get("ok"):
                    self.coop_join_url = u
                    self.phase = res.get("host", {}).get("phase", "prologue")
                    self._sfx("levelup")
                    self.ship_log = f"ПОДКЛЮЧЕНО К ЛОББИ ДРУГА: {u}"
                else:
                    self.ship_log = "Неверный пароль лобби!"
        except Exception as ex:
            self.ship_log = f"Ошибка подключения: {ex}"

    def _host_coop_lobby(self):
        import threading, urllib.request, subprocess, re, sys
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import pekap_coop_server
        if not getattr(self, "_srv_started", False):
            try:
                pekap_coop_server.start_bg_server(8765)
                self._srv_started = True
            except Exception as ex_s:
                self.ship_log = f"Порт 8765: {ex_s}"

        self.phase = "menu"
        self.coop_guest = {"connected": False, "name": "Напарник"}
        pekap_coop_server.GUEST_STATE["connected"] = False
        self._sync_coop_step()
        dlg = QDialog(self)
        dlg.setWindowTitle("PEKAP — Настройка лобби и ожидание напарника")
        dlg.setFixedSize(660, 390)
        dlg.setStyleSheet("QWidget{background:#050505;color:#fff;font-family:Consolas,monospace;font-size:13px}QLineEdit{background:#000;color:#fff;border:1px solid #fff;padding:7px}QPushButton{background:#fff;color:#000;font-weight:bold;padding:8px 12px}")
        lay = QVBoxLayout(dlg)
        lay.addWidget(QLabel("ПАРАМЕТРЫ СЕТЕВОГО ЛОББИ (Локальный сервер 8765 ЗАПУЩЕН):"))
        r1 = QHBoxLayout(); r1.addWidget(QLabel("Твой позывной:")); nick_e = QLineEdit(getattr(self, "my_nick", "Виктор-_-BesSi")); r1.addWidget(nick_e); lay.addLayout(r1)
        r2 = QHBoxLayout(); r2.addWidget(QLabel("Пароль лобби:")); pwd_e = QLineEdit("2222"); r2.addWidget(pwd_e); lay.addLayout(r2)
        url_e = QLineEdit(getattr(self, "coop_url", "")); url_e.setReadOnly(True); url_e.setPlaceholderText("Нажми кнопку 1 ниже, чтобы получить публичную ссылку для друга...")
        lay.addWidget(QLabel("Публичная ссылка для друга (пароль лобби: 2222):"))
        lay.addWidget(url_e)
        self._lobby_status = "Статус: сервер 8765 активен! Нажми «1. Создать ссылку для друга»"
        st_lbl = QLabel(self._lobby_status)
        st_lbl.setWordWrap(True)
        lay.addWidget(st_lbl)
        row_b1 = QHBoxLayout()
        b_run = QPushButton("1. Создать ссылку для друга")
        b_copy = QPushButton("2. Скопировать ссылку")
        row_b1.addWidget(b_run); row_b1.addWidget(b_copy)
        row_b2 = QHBoxLayout()
        b_test_br = QPushButton("3. Тест (открыть окно друга)")
        b_go_new = QPushButton("4. НАЧАТЬ С НАЧАЛА (ПРОЛОГ)")
        b_go_cont = QPushButton("5. ПРОДОЛЖИТЬ СЛОТ #1")
        row_b2.addWidget(b_test_br); row_b2.addWidget(b_go_new); row_b2.addWidget(b_go_cont)
        lay.addLayout(row_b1); lay.addLayout(row_b2)

        def start_srv():
            self.my_nick = nick_e.text().strip() or "Виктор-_-BesSi"
            pw = pwd_e.text().strip() or "2222"
            pekap_coop_server.ROOM_PASS = pw
            self.coop_url = "http://26.51.215.167:8765"
            url_e.setText(self.coop_url)
            QApplication.clipboard().setText(self.coop_url)
            self._lobby_status = "ГОТОВО! Ссылка Radmin VPN скопирована в буфер! Пароль: " + pw + " — Ожидание друга..."
            st_lbl.setText(self._lobby_status)
            self._sfx("levelup")

        poll_t = QTimer(dlg)
        def check_net():
            if getattr(self, "_srv_started", False):
                self._sync_coop_step()
            st_lbl.setText(getattr(self, "_lobby_status", ""))
            if getattr(self, "coop_url", "") and url_e.text() != self.coop_url:
                url_e.setText(self.coop_url)
                QApplication.clipboard().setText(self.coop_url)
            if getattr(self, "coop_guest", {}).get("connected") and (time.monotonic() - self.coop_guest.get("ts", time.monotonic()) < 3.5):
                g_nm = self.coop_guest.get("name", "Напарник")
                if not getattr(dlg, "_g_notified", False):
                    dlg._g_notified = True
                    self._sfx("levelup")
                self._lobby_status = f"ПОДКЛЮЧЁН НАПАРНИК: «{g_nm}»  |  Лобби: {self.my_nick} + {g_nm}"
                st_lbl.setText(self._lobby_status)
        poll_t.timeout.connect(check_net)
        poll_t.start(350)

        b_run.clicked.connect(start_srv)
        b_copy.clicked.connect(lambda: (QApplication.clipboard().setText(url_e.text()), setattr(self, "_lobby_status", "Ссылка скопирована в буфер обмена!")) if url_e.text() else None)
        b_test_br.clicked.connect(lambda: __import__("webbrowser").open("http://127.0.0.1:8765"))
        b_go_new.clicked.connect(lambda: (dlg.accept(), self._start_new_game(), self._sync_coop_step()))
        b_go_cont.clicked.connect(lambda: (dlg.accept(), self._load_voyage_save(), setattr(self, "phase", self.saved_phase or "prologue"), self._sync_coop_step()))
        dlg.exec()
        poll_t.stop()

    def _sync_coop_step(self):
        if getattr(self, "is_client_mode", False) and getattr(self, "coop_join_url", ""):
            import urllib.request
            try:
                spd_now = (self.astro_vx**2 + self.astro_vy**2)**0.5 if self.phase == "prologue" else (self.vx**2 + self.vy**2)**0.5
                payload = {
                    "token": "pekap_ok",
                    "x": float(self.astro_x if self.phase == "prologue" else self.sx),
                    "y": float(self.astro_y if self.phase == "prologue" else self.sy),
                    "facing": int(self.facing), "thrust": bool(spd_now > 0.45),
                    "light": bool(getattr(self, "light_on", False)),
                    "nick": getattr(self, "my_nick", "Напарник")
                }
                req = urllib.request.Request(self.coop_join_url + "/api/sync", data=json.dumps(payload, ensure_ascii=False).encode("utf-8"), headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=0.2) as resp:
                    res = json.loads(resp.read().decode("utf-8"))
                    h = res.get("host", {})
                    if h:
                        if h.get("phase") in ("prologue", "voyage"): self.phase = h["phase"]
                        self.coop_guest = {
                            "connected": True, "name": h.get("host_name", "Хост"),
                            "x": float(h.get("x", 0.0)), "y": float(h.get("y", 0.0)),
                            "facing": int(h.get("facing", 1)), "thrust": bool(h.get("thrust", False)),
                            "light": bool(h.get("light", False))
                        }
                        if isinstance(h.get("words"), dict): self.voyage_words = h["words"]
                        if isinstance(h.get("cargo"), list): self.cargo = h["cargo"]
                        if isinstance(h.get("storage"), list): self.base_storage = h["storage"]
                        if isinstance(h.get("nodes"), list):
                            self.pro_debris = [{"x": n["x"], "y": n["y"], "rot": n.get("rot", 0.0), "pts": n.get("pts", []), "is_bp": n.get("bp", False)} for n in h["nodes"]]
            except Exception:
                pass
            return
        try:
            import sys
            srv_dir = os.path.dirname(os.path.abspath(__file__))
            if srv_dir not in sys.path:
                sys.path.insert(0, srv_dir)
            import pekap_coop_server as srv
            nodes_src = self.pro_debris if self.phase == "prologue" else self.wild_nodes
            nodes_out = [{"x": n["x"], "y": n["y"], "rot": n.get("rot", 0.0), "pts": n.get("pts", []), "bp": bool(n.get("is_bp"))} for n in list(nodes_src)[:20]]
            spd_now = (self.astro_vx**2 + self.astro_vy**2)**0.5 if self.phase == "prologue" else (self.vx**2 + self.vy**2)**0.5
            with srv.LOCK:
                srv.HOST_STATE.update({
                    "ver": "4", "phase": self.phase, "started": (self.phase != "menu"),
                    "host_name": getattr(self, "my_nick", "Виктор-_-BesSi"),
                    "x": float(self.astro_x if self.phase == "prologue" else self.sx),
                    "y": float(self.astro_y if self.phase == "prologue" else self.sy),
                    "facing": int(self.facing), "thrust": bool(spd_now > 0.45),
                    "o2": float(self.o2), "hull": float(self.hull_hp),
                    "log": str(self.ship_log), "wb_msg": str(getattr(self, "wb_msg", "")), "cargo": list(self.cargo),
                    "scrap": list(self.scrap_storage), "storage": list(self.base_storage),
                    "words": dict(self.voyage_words),
                    "bps": [b["name"] for b in list(self.blueprints)],
                    "nodes": nodes_out,
                    "guns": int(self.ship_mods.get("gun_count", 1)),
                    "light": bool(getattr(self, "light_on", False)),
                    "ts": time.monotonic()
                })
                if srv.GUEST_STATE.get("connected") and (time.monotonic() - srv.GUEST_STATE.get("ts", 0.0) > 3.0):
                    srv.GUEST_STATE["connected"] = False
                g = dict(srv.GUEST_STATE)
                g_acts = list(srv.GUEST_STATE.get("actions", []))
                srv.GUEST_STATE["grab_req"] = None
                srv.GUEST_STATE["actions"] = []
            self.coop_guest = g
            for act_d in g_acts:
                at = act_d.get("type")
                if at == "deposit" and self.cargo:
                    self.scrap_storage.extend(self.cargo)
                    self.cargo.clear()
                    self.ship_log = "Напарник сдал мусор на Полевой Верстак!"
                elif at == "clean" and self.scrap_storage:
                    self.wb_sel_idx = int(act_d.get("idx", 0)) % len(self.scrap_storage)
                    self._do_clean_scrap()
                elif at == "absorb" and self.base_storage:
                    w_m = act_d.get("word", "")
                    if w_m:
                        self.wb_my_word = w_m
                        self.wb_sel_idx = int(act_d.get("idx", 0)) % len(self.base_storage)
                        self._do_in_game_absorb()
                elif at == "melt":
                    w_m = act_d.get("word", "")
                    if w_m:
                        self.wb_my_word = w_m
                        self._do_in_game_melt()
                elif at == "craft" and self.blueprints:
                    self.bp_idx = int(act_d.get("bp_idx", 0)) % len(self.blueprints)
                    self.bp_code_line = list(act_d.get("code_line", []))
                    self._do_craft_blueprint()
            gr = g.get("grab_req")
            if gr:
                for lst_n in (self.pro_debris, self.wild_nodes):
                    for item_n in list(lst_n):
                        if abs(item_n["x"] - gr["x"]) < 95 and abs(item_n["y"] - gr["y"]) < 95:
                            lst_n.remove(item_n)
                            if item_n.get("is_bp") and item_n.get("bp"):
                                if not any(x["id"] == item_n["bp"]["id"] for x in self.blueprints):
                                    self.blueprints.append(item_n["bp"])
                                self.ship_log = f"Напарник подобрал чертёж: {item_n['bp']['name']}!"
                            else:
                                item_n["is_scrap"] = True
                                self.cargo.append(item_n)
                                self.ship_log = f"Напарник подобрал мусор в общий инвентарь ({len(self.cargo)})!"
                            break
        except Exception:
            pass

    def tick(self):
        if not self.isVisible():
            self._save_voyage_progress(False); self.timer.stop(); return
        if not hasattr(self, "_anim_t"): self._anim_t = 0.0
        self._anim_t += 0.06
        if self.save_banner_t > 0: self.save_banner_t -= 1
        if getattr(self, "wb_flash", 0) > 0: self.wb_flash -= 1
        if self.phase == "menu":
            self._sync_coop_step(); self.update(); return
        if self.phase == "cutscene":
            self._sync_coop_step()
            self.cut_t += 1
            if self.cut_t == 15: self._sfx("shot")
            if self.cut_t == 85: self._sfx("absorb")
            if self.cut_t >= 260:
                self.phase = "prologue"; self.o2 = 100.0
                self.ship_log = "Белая дыра дарует кислород! Собери 5 модулей [E], чтобы построить космолодку!"
            self.update(); return
        if self.phase == "prologue":
            self._sync_coop_step()
            if not getattr(self, "pro_debris", []):
                import math
                rng_r = random.Random()
                for idx_r in range(8):
                    ang_r = rng_r.uniform(0, 6.283)
                    dist_r = rng_r.uniform(290.0, 560.0)
                    pts_r = [(math.cos(6.283/7*v)*rng_r.uniform(14, 24), math.sin(6.283/7*v)*rng_r.uniform(14, 24)) for v in range(7)]
                    self.pro_debris.append({"x": dist_r*math.cos(ang_r), "y": dist_r*math.sin(ang_r), "func": "Винт", "tmpl": "{word} = маршевый двигатель и винт", "zone_lvl": 0, "is_scrap": True, "pts": pts_r, "rot": rng_r.uniform(0, 360), "rot_spd": 0.5})
            for db in self.pro_debris: db["rot"] = (db.get("rot", 0.0) + db.get("rot_spd", 0.4)) % 360.0
            if self.wb_open or getattr(self, "wb_new_mode", False):
                self.update(); return
            ax = ay = 0.0
            if any(k in self.keys for k in (Qt.Key_A, Qt.Key_Left, 30)): ax -= 0.22; self.facing = -1
            if any(k in self.keys for k in (Qt.Key_D, Qt.Key_Right, 32)): ax += 0.22; self.facing = 1
            if any(k in self.keys for k in (Qt.Key_W, Qt.Key_Up, 17)): ay -= 0.22
            if any(k in self.keys for k in (Qt.Key_S, Qt.Key_Down, 31)): ay += 0.22
            self.astro_vx = (self.astro_vx + ax) * 0.94
            self.astro_vy = (self.astro_vy + ay) * 0.94
            self.astro_x += self.astro_vx; self.astro_y += self.astro_vy
            dist_wh = (self.astro_x**2 + self.astro_y**2)**0.5
            if dist_wh <= 270.0:
                self.o2 = min(100.0, self.o2 + 0.55)
            else:
                self.o2 = max(0.0, self.o2 - 0.28)
                if self.o2 <= 0.0:
                    self.astro_x, self.astro_y = 0.0, 0.0; self.astro_vx = self.astro_vy = 0.0
                    self.o2 = 100.0; self.ship_log = "Кислород кончился — Белая дыра притянула тебя обратно в купол!"
            self.update(); return

        if time.monotonic() - self.last_save_ts >= 300.0:
            self.last_save_ts = time.monotonic(); self._save_voyage_progress(True)
        if not hasattr(self, "_wake"): self._wake = []
        self.sonar_pulse = (self.sonar_pulse + 3.2) % 260.0

        nb = self._nearest_base()
        on_base = ((self.sx - nb["x"])**2 + (self.sy - nb["y"])**2)**0.5 < 340 and abs(self.sz) < 30
        if on_base:
            self.o2 = min(self._max_o2(), self.o2 + 0.50)
            self.hull_hp = min(100.0, self.hull_hp + 0.35)
        else:
            self.o2 = max(0.0, self.o2 - 0.018)
            if self.o2 <= 0.0:
                self.sx, self.sy, self.sz = nb["x"], nb["y"], 0.0; self.vx = self.vy = self.vz = 0.0
                self.o2 = self._max_o2(); self.ship_log = f"КИСЛОРОД ИСЧЕРПАН — БУКСИРОВКА НА {nb['name']}!"

        if not (self.wb_open or self.upg_open or self.inv_open or self.ship_cmd_mode or getattr(self, "wb_new_mode", False)):
            pwr = 0.14 + self.stats["speed"] * 0.055
            ax = ay = az = 0.0
            if any(k in self.keys for k in (Qt.Key_A, Qt.Key_Left, 30)): ax -= pwr; self.facing = -1
            if any(k in self.keys for k in (Qt.Key_D, Qt.Key_Right, 32)): ax += pwr; self.facing = 1
            if any(k in self.keys for k in (Qt.Key_W, Qt.Key_Up, 17)): ay -= pwr
            if any(k in self.keys for k in (Qt.Key_S, Qt.Key_Down, 31)): ay += pwr
            if any(k in self.keys for k in (Qt.Key_R, 19)): az += 0.16
            if any(k in self.keys for k in (Qt.Key_C, 46)): az -= 0.16
            if abs(ax) > 0 or abs(ay) > 0:
                if int(self._anim_t * 16) % 12 == 0: self._sfx("engine")
                self._wake.append({"x": self.sx - self.facing * 175, "y": self.sy + random.uniform(-10, 10), "r": random.uniform(3, 7), "life": 28})
            self.vx = (self.vx + ax) * 0.965; self.vy = (self.vy + ay) * 0.965; self.vz = (self.vz + az) * 0.95
            self.sx += self.vx; self.sy += self.vy; self.sz += self.vz

        # Столкновения со стенами лабиринта в секторе Пещер (18 000 .. 36 000 м)
        d0 = (self.sx**2 + self.sy**2)**0.5
        if 18000.0 <= d0 < 36000.0:
            for rk in getattr(self, "cave_rocks", []):
                dx_r, dy_r = self.sx - rk["x"], self.sy - rk["y"]
                dist_r = (dx_r**2 + dy_r**2)**0.5
                min_d = rk["r"] + 62.0
                if dist_r < min_d and dist_r > 0.1:
                    nx_r, ny_r = dx_r / dist_r, dy_r / dist_r
                    self.sx = rk["x"] + nx_r * (min_d + 3.0)
                    self.sy = rk["y"] + ny_r * (min_d + 3.0)
                    spd_hit = (self.vx**2 + self.vy**2)**0.5
                    self.vx = nx_r * max(1.5, spd_hit * 0.5)
                    self.vy = ny_r * max(1.5, spd_hit * 0.5)
                    dmg_wall = max(2.0, (12.0 - self.stats["armor_pierce"] * 1.5))
                    self.hull_hp = max(0.0, self.hull_hp - dmg_wall)
                    self._sfx("melt")
                    self.ship_log = f"УДАР О СКАЛУ ПЕЩЕРЫ! Включи фонарик [L]! Корпус: {int(self.hull_hp)}%"
                    if self.hull_hp <= 0.0:
                        self.sx, self.sy, self.sz = nb["x"], nb["y"], 0.0; self.vx = self.vy = self.vz = 0.0
                        self.hull_hp = 100.0; self.ship_log = f"КОРПУС ПРОБИТ — АВАРИЙНЫЙ РЕМОНТ НА {nb['name']}!"
                    break

        # Мёртвая Зона (> 72 000 м): атака Левиафана
        if d0 >= 72000.0:
            if not self.leviathan["active"]:
                self.leviathan = {"active": True, "x": self.sx + self.facing * 560.0, "y": self.sy - 80.0, "hp": 140}
                self._sfx("gate")
                self.ship_log = "ВНИМАНИЕ: МЁРТВАЯ ЗОНА! ИЗ ТЕМНОТЫ ВЫПЛЫВАЕТ ТВАРЬ!"
            lx, ly = self.leviathan["x"], self.leviathan["y"]
            ang_l = __import__("math").atan2(self.sy - ly, self.sx - lx)
            self.leviathan["x"] += __import__("math").cos(ang_l) * 5.2
            self.leviathan["y"] += __import__("math").sin(ang_l) * 5.2
            if ((self.sx - self.leviathan["x"])**2 + (self.sy - self.leviathan["y"])**2)**0.5 < 145.0:
                self.leviathan["active"] = False
                self.sx, self.sy, self.sz = 63000.0, 0.0, 0.0; self.vx = self.vy = self.vz = 0.0
                self.hull_hp = 100.0; self._sfx("melt")
                self.ship_log = "ТВАРЬ СОЖРАЛА СУБМАРИНУ В МЁРТВОЙ ЗОНЕ! ВОЗВРАТ НА СТАНЦИЮ БЕЗДНЫ!"
        else:
            self.leviathan["active"] = False

        for wk in list(self._wake):
            wk["life"] -= 1; wk["r"] += 0.15
            if wk["life"] <= 0: self._wake.remove(wk)
        if getattr(self, "_fire_cd", 0) > 0: self._fire_cd -= 1
        for pr in list(self.projectiles):
            pr["x"] += pr["vx"]; pr["life"] -= 1
            if self.leviathan["active"] and ((pr["x"] - self.leviathan["x"])**2 + (pr["y"] - self.leviathan["y"])**2)**0.5 < 110.0:
                self.leviathan["hp"] -= pr.get("dmg", 15)
                pr["life"] = 0; self._sfx("absorb")
                if self.leviathan["hp"] <= 0:
                    self.leviathan["active"] = False; self.sp += 2; self._sfx("levelup")
                    self.ship_log = "ТВАРЬ МЁРТВОЙ ЗОНЫ ПОВЕРЖЕНА! ПОЛУЧЕНО +2 ОЧКА ПРОКАЧКИ [U]!"
            if pr["life"] <= 0: self.projectiles.remove(pr)

        self.wild_nodes = [w for w in self.wild_nodes if ((w["x"]-self.sx)**2 + (w["y"]-self.sy)**2)**0.5 < 7500]
        while len(self.wild_nodes) < 4: self._spawn_wild()
        for wn in self.wild_nodes: wn["rot"] = (wn.get("rot", 0.0) + wn.get("rot_spd", 0.4)) % 360.0
        if self.gateway_open and not self.wb_open:
            for wn in list(self.wild_nodes):
                if not wn.get("is_bp") and len(self.cargo) >= self._max_cargo():
                    continue
                dx, dy, dz = wn["x"] - self.sx, wn["y"] - self.sy, wn["z"] - self.sz
                if abs(dx) < 125 and 10 <= dy <= 185 and abs(dz) < 28:
                    wn["x"] += (self.sx - wn["x"]) * 0.18
                    wn["z"] += (self.sz - wn["z"]) * 0.18
                    wn["y"] -= 4.8
                    if dy <= 48:
                        self.wild_nodes.remove(wn)
                        if wn.get("is_bp") and wn.get("bp"):
                            bp = wn["bp"]
                            if not any(x["id"] == bp["id"] for x in self.blueprints):
                                self.blueprints.append(bp)
                            self._sfx("levelup")
                            self.ship_log = f"НАЙДЕН ЧЕРТЁЖ: {bp['name']}! Открой [B] или Верстак [F]!"
                            self._save_voyage_progress(False)
                        else:
                            wn["is_scrap"] = True
                            self.cargo.append(wn)
                            self._save_voyage_progress(False)
                            self._sfx("absorb")
                            self.ship_log = "В шлюз затянут кусок металлолома! Отвези на ближайшую Базу [F]."
        self.update()

    def paintEvent(self, e):
        import math
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        p.setRenderHint(QPainter.SmoothPixmapTransform)
        self.btn_wb.setVisible(self.phase == "voyage")
        self.btn_sv.setVisible(self.phase == "voyage")
        if hasattr(self, "btn_net"): self.btn_net.setVisible(self.phase in ("prologue", "voyage", "menu"))

        if self.phase == "menu":
            p.fillRect(self.rect(), QColor("#030303"))
            p.setPen(Qt.NoPen)
            for stx, sty, stz, sr in self.stars:
                p.setBrush(QColor(255, 255, 255, 160 if sr == 2 else 80))
                p.drawEllipse(QPointF(stx % self.width(), sty % self.height()), sr, sr)
            p.setPen(QPen(QColor("#ffffff"), 2)); p.setBrush(Qt.NoBrush)
            p.drawRect(220, 75, 640, 600)
            p.drawText(QRectF(220, 92, 640, 34), Qt.AlignCenter, "PEKAP — КОСМИЧЕСКАЯ ЭКСПЕДИЦИЯ")
            p.drawText(QRectF(220, 124, 640, 24), Qt.AlignCenter, "Чёрно-белая вселенная • Кооператив [Пароль: 2222] • Бездна")
            p.drawRect(340, 158, 400, 36)
            p.drawText(QRectF(340, 158, 400, 36), Qt.AlignCenter, f"ТВОЙ ПОЗЫВНОЙ: «{getattr(self, 'my_nick', 'Виктор-_-BesSi')}»  [N / КЛИК]")
            opts = [
                "1. ПРОДОЛЖИТЬ ИГРУ (ЗАГРУЗИТЬ СЛОТ)",
                "2. НОВАЯ ИГРА (КАТ-СЦЕНА И ПРОЛОГ)",
                "3. СОХРАНИТЬ ТЕКУЩУЮ ИГРУ В СЛОТ",
                "4. СОЗДАТЬ ЛОББИ И ССЫЛКУ ДРУГУ [2222]",
                "5. ПРИСОЕДИНИТЬСЯ К ЛОББИ ПО ССЫЛКЕ"
            ]
            for bi, opt_t in enumerate(opts):
                by = 215 + bi * 54
                if bi == self.menu_idx:
                    p.fillRect(320, by, 440, 44, QColor("#ffffff"))
                    p.setPen(QPen(QColor("#000000"), 1.5))
                    p.drawText(QRectF(320, by, 440, 44), Qt.AlignCenter, opt_t)
                    p.setPen(QPen(QColor("#ffffff"), 1.5))
                else:
                    p.drawRect(320, by, 440, 44)
                    p.drawText(QRectF(320, by, 440, 44), Qt.AlignCenter, opt_t)
            if getattr(self, "coop_url", ""):
                p.fillRect(250, 495, 580, 42, QColor("#ffffff"))
                p.setPen(QPen(QColor("#000000"), 1.5))
                p.drawText(QRectF(255, 495, 570, 42), Qt.AlignCenter, f"ССЫЛКА ДЛЯ ДРУГА: {self.coop_url}  |  ПАРОЛЬ: 2222")
                p.setPen(QPen(QColor("#ffffff"), 1.5))
            elif self.ship_log:
                p.drawText(QRectF(240, 500, 600, 32), Qt.AlignCenter, self.ship_log)
            p.setPen(QPen(QColor("#ffffff"), 1.5)); p.setBrush(QColor(12, 12, 12, 230))
            p.drawRect(270, 585, 540, 70)
            fp_s = self._voyage_save_path()
            if os.path.exists(fp_s):
                z_cur = self._get_zone() + 1
                g_cnt = self.ship_mods.get("gun_count", 1)
                nl = chr(10)
                slot_info = f"СЛОТ #1 [СОХРАНЁН]  |  Режим: {'ПРОЛОГ' if self.saved_phase == 'prologue' else f'СЕКТОР {z_cur}'}  |  Корпус: {int(self.hull_hp)}%{nl}Слов: {len(self.voyage_words)}  |  Артефактов: {self.collected_total}  |  Чертежей: {len(self.blueprints)}  |  Пушек: {g_cnt}/5  |  SP: {self.sp}"
            else:
                slot_info = "СЛОТ #1 [ПУСТО]  —  Нажми «3. СОХРАНИТЬ ТЕКУЩУЮ ИГРУ В СЛОТ», чтобы записать прогресс"
            p.drawText(QRectF(280, 588, 520, 64), Qt.AlignCenter | Qt.TextWordWrap, slot_info)
            return

        if self.phase == "cutscene":
            p.fillRect(self.rect(), QColor("#020202"))
            cx, cy = self.width() / 2.0, self.height() / 2.0
            t = self.cut_t
            p.setPen(Qt.NoPen)
            for stx, sty, stz, sr in self.stars:
                p.setBrush(QColor(255, 255, 255, 140))
                p.drawEllipse(QPointF((stx - t * 4) % self.width(), sty % self.height()), sr, sr)
            if t < 95:
                rx = cx - 220 + t * 2.5
                shk = random.uniform(-6, 6) if t > 50 else 0
                p.setPen(QPen(QColor("#ffffff"), 2.5)); p.setBrush(QColor("#050505"))
                p.drawPolygon([QPointF(rx+50, cy+shk), QPointF(rx-40, cy-22+shk), QPointF(rx-40, cy+22+shk)])
                p.drawText(QRectF(140, 90, 800, 40), Qt.AlignCenter, "ТРЕВОГА! АВАРИЯ РЕАКТОРА РАКЕТЫ В ГЛУБОКОМ КОСМОСЕ...")
            else:
                wh_r = min(130.0, (t - 95) * 1.4)
                p.setPen(QPen(QColor("#ffffff"), 3)); p.setBrush(QColor("#ffffff"))
                p.drawEllipse(QPointF(cx + 140, cy), wh_r * 0.45, wh_r * 0.45)
                p.setBrush(Qt.NoBrush); p.setPen(QPen(QColor("#ffffff"), 1.5, Qt.DashLine))
                p.drawEllipse(QPointF(cx + 140, cy), wh_r * 1.8, wh_r * 1.8)
                ax_c = cx - 180 + min(260, (t - 95) * 1.9)
                p.save(); p.translate(ax_c, cy); p.rotate(18.0)
                p.setPen(QPen(QColor("#ffffff"), 2.0)); p.setBrush(QColor("#060606"))
                p.drawRoundedRect(QRectF(-16, -13, 9, 25), 2, 2)
                p.drawLine(QPointF(-2, 13), QPointF(-8, 25)); p.drawLine(QPointF(-8, 25), QPointF(-12, 34))
                p.drawLine(QPointF(4, 13), QPointF(8, 24)); p.drawLine(QPointF(8, 24), QPointF(6, 34))
                p.drawRoundedRect(QRectF(-7, -12, 16, 26), 4, 4)
                p.drawRect(QRectF(-1, -7, 7, 9)); p.drawLine(-7, 6, 9, 6)
                p.drawLine(QPointF(2, -8), QPointF(12, 1)); p.drawLine(QPointF(12, 1), QPointF(18, -4))
                p.drawEllipse(QPointF(1, -21), 10, 10)
                p.setBrush(QColor("#ffffff")); p.drawEllipse(QPointF(5, -21), 5, 6)
                p.setPen(QPen(QColor("#000000"), 1.3)); p.drawLine(QPointF(6, -24), QPointF(8, -20))
                p.restore()
                if getattr(self, "coop_guest", {}).get("connected"):
                    ax_c2 = ax_c - 42.0
                    cy2 = cy + 36.0
                    p.save(); p.translate(ax_c2, cy2); p.rotate(-14.0)
                    p.setPen(QPen(QColor("#ffffff"), 2.0)); p.setBrush(QColor("#060606"))
                    p.drawRoundedRect(QRectF(-16, -13, 9, 25), 2, 2)
                    p.drawLine(QPointF(-2, 13), QPointF(-8, 25)); p.drawLine(QPointF(-8, 25), QPointF(-12, 34))
                    p.drawLine(QPointF(4, 13), QPointF(8, 24)); p.drawLine(QPointF(8, 24), QPointF(6, 34))
                    p.drawRoundedRect(QRectF(-7, -12, 16, 26), 4, 4)
                    p.drawRect(QRectF(-1, -7, 7, 9)); p.drawLine(-7, 6, 9, 6)
                    p.drawLine(QPointF(2, -8), QPointF(12, 1)); p.drawLine(QPointF(12, 1), QPointF(18, -4))
                    p.drawEllipse(QPointF(1, -21), 10, 10)
                    p.setBrush(QColor("#ffffff")); p.drawEllipse(QPointF(5, -21), 5, 6)
                    p.setPen(QPen(QColor("#000000"), 1.3)); p.drawLine(QPointF(6, -24), QPointF(8, -20))
                    p.restore()
                    p.setPen(QPen(QColor("#ffffff"), 1))
                    p.drawText(QRectF(ax_c2 - 70, cy2 - 48, 140, 20), Qt.AlignCenter, self.coop_guest.get("name", "Напарник"))
                p.setPen(QPen(QColor("#ffffff"), 1))
                p.drawText(QRectF(ax_c - 70, cy - 48, 140, 20), Qt.AlignCenter, getattr(self, "my_nick", "Виктор-_-BesSi"))
                p.drawText(QRectF(120, 90, 840, 50), Qt.AlignCenter, "ВАС ВЫБРОСИЛО В ВАКУУМ... НО БЕЛАЯ ДЫРА ДАРОВАЛА ВАМ КУПОЛ КИСЛОРОДА!")
            p.setPen(QPen(QColor("#ffffff"), 1))
            p.drawText(QRectF(240, 640, 600, 30), Qt.AlignCenter, "[ПРОБЕЛ / ENTER] — ПРОПУСТИТЬ КАТ-СЦЕНУ")
            return

        if self.phase == "prologue":
            p.fillRect(self.rect(), QColor("#030303"))
            cx, cy = self.width() / 2.0, self.height() / 2.0
            anim = getattr(self, "_anim_t", 0.0)
            p.setPen(Qt.NoPen)
            for stx, sty, stz, sr in self.stars:
                px = (stx - self.astro_x * 0.5) % self.width(); py = (sty - self.astro_y * 0.5) % self.height()
                p.setBrush(QColor(255, 255, 255, 160 if sr == 2 else 85))
                p.drawEllipse(QPointF(px, py), sr, sr)
            wx, wy = cx - self.astro_x, cy - self.astro_y
            p.setPen(QPen(QColor("#ffffff"), 2, Qt.DashLine)); p.setBrush(QColor(255, 255, 255, 18))
            p.drawEllipse(QPointF(wx, wy), 270, 270)
            p.setPen(Qt.NoPen); p.setBrush(QColor("#ffffff"))
            p.drawEllipse(QPointF(wx, wy), 46 + math.sin(anim * 3) * 4, 46 + math.sin(anim * 3) * 4)
            p.setPen(QPen(QColor("#ffffff"), 1))
            p.drawText(QRectF(wx - 130, wy + 55, 260, 26), Qt.AlignCenter, "БЕЛАЯ ДЫРА (КУПОЛ O2)")
            wx_p, wy_p = getattr(self, "pro_wb_pos", (165.0, -95.0))
            swx, swy = cx + (wx_p - self.astro_x), cy + (wy_p - self.astro_y) + math.sin(anim * 1.4) * 3.0
            p.save(); p.translate(swx, swy)
            p.setPen(QPen(QColor("#ffffff"), 2)); p.setBrush(QColor("#080808"))
            p.drawRect(QRectF(-12, -23, 24, 7))
            p.drawRoundedRect(QRectF(-28, -16, 56, 32), 3, 3)
            p.drawLine(QPointF(-28, -5), QPointF(28, -5))
            p.drawRect(QRectF(-16, -8, 6, 7))
            p.drawRect(QRectF(10, -8, 6, 7))
            p.setPen(QPen(QColor("#ffffff"), 1.3))
            p.drawLine(QPointF(-10, 5), QPointF(10, 5))
            p.drawEllipse(QPointF(-12, 5), 3, 3)
            p.drawEllipse(QPointF(12, 5), 3, 3)
            p.drawText(QRectF(-40, 18, 80, 18), Qt.AlignCenter, "ВЕРСТАК [F]")
            p.restore()

            for db in getattr(self, "pro_debris", []):
                dx_d, dy_d = cx + (db["x"] - self.astro_x), cy + (db["y"] - self.astro_y)
                if -120 < dx_d < self.width() + 120 and -120 < dy_d < self.height() + 120:
                    p.save(); p.translate(dx_d, dy_d); p.rotate(db.get("rot", 0.0))
                    p.setPen(QPen(QColor("#ffffff"), 2)); p.setBrush(QColor("#0a0a0a"))
                    if db.get("is_bp"):
                        p.drawRect(QRectF(-20, -14, 40, 28))
                        p.drawLine(-20, -4, 20, -4); p.drawLine(0, -14, 0, 14)
                    else:
                        pts = db.get("pts") or [(-18,-12),(12,-20),(22,-2),(14,18),(-14,18)]
                        p.drawPolygon([QPointF(px, py) for px, py in pts])
                        p.setPen(QPen(QColor("#ffffff"), 1))
                        p.drawLine(QPointF(pts[0][0], pts[0][1]), QPointF(pts[2][0], pts[2][1]))
                    p.restore()

            if getattr(self, "coop_guest", {}).get("connected") and (time.monotonic() - self.coop_guest.get("ts", time.monotonic()) < 3.5):
                if not hasattr(self, "_gx_vis"):
                    self._gx_vis, self._gy_vis = float(self.coop_guest["x"]), float(self.coop_guest["y"])
                self._gx_vis += (float(self.coop_guest["x"]) - self._gx_vis) * 0.35
                self._gy_vis += (float(self.coop_guest["y"]) - self._gy_vis) * 0.35
                gx_p = cx + (self._gx_vis - self.astro_x)
                gy_p = cy + (self._gy_vis - self.astro_y) + math.sin(anim * 1.7 + 1.0) * 3.0
                g_sw = math.sin(anim * 2.2) * 5.0
                p.save(); p.translate(gx_p, gy_p); p.scale(self.coop_guest.get("facing", 1), 1.0)
                if self.coop_guest.get("thrust"):
                    jl_g = 16.0 + math.sin(anim * 14.0) * 6.0
                    p.setPen(QPen(QColor("#ffffff"), 1.5)); p.setBrush(QColor(255, 255, 255, 190))
                    p.drawPolygon([QPointF(-15, -4), QPointF(-15 - jl_g, -10), QPointF(-15 - jl_g * 0.7, 0), QPointF(-15 - jl_g, 10), QPointF(-15, 6)])
                p.setPen(QPen(QColor("#ffffff"), 2.0)); p.setBrush(QColor("#080808"))
                p.drawRoundedRect(QRectF(-16, -13, 9, 25), 2, 2)
                p.drawLine(-16, -5, -7, -5); p.drawLine(-16, 4, -7, 4)
                p.drawLine(QPointF(-2, 13), QPointF(-6 - g_sw * 0.5, 24)); p.drawLine(QPointF(-6 - g_sw * 0.5, 24), QPointF(-9 - g_sw * 0.8, 34))
                p.drawLine(QPointF(4, 13), QPointF(6 + g_sw * 0.6, 23)); p.drawLine(QPointF(6 + g_sw * 0.6, 23), QPointF(4 + g_sw * 0.9, 34))
                p.drawRoundedRect(QRectF(-7, -12, 16, 26), 4, 4)
                p.drawRect(QRectF(-1, -7, 7, 9)); p.drawLine(-7, 6, 9, 6)
                p.drawLine(QPointF(2, -8), QPointF(10 + g_sw * 0.4, 1)); p.drawLine(QPointF(10 + g_sw * 0.4, 1), QPointF(16 + g_sw * 0.5, -4))
                p.drawEllipse(QPointF(1, -21), 10, 10)
                p.setBrush(QColor("#ffffff")); p.drawEllipse(QPointF(5, -21), 5, 6)
                p.setPen(QPen(QColor("#000000"), 1.3)); p.drawLine(QPointF(6, -24), QPointF(8, -20))
                p.restore()
                p.setPen(QPen(QColor("#ffffff"), 1))
                p.drawText(QRectF(gx_p - 85, gy_p - 52, 170, 20), Qt.AlignCenter, self.coop_guest.get("name", "Напарник"))
            # Реалистичный анимированный космонавт с реактивным ранцем и плазмой
            spd_a = math.hypot(self.astro_vx, self.astro_vy)
            tilt = max(-26.0, min(26.0, self.astro_vx * 4.2))
            limb_sw = math.sin(anim * (3.2 if spd_a > 0.6 else 1.3)) * (7.0 if spd_a > 0.6 else 2.5)
            float_y = math.sin(anim * 1.5) * 3.0
            p.save(); p.translate(cx, cy + float_y); p.rotate(tilt); p.scale(self.facing, 1.0)
            if spd_a > 0.45:
                jet_len = 16.0 + math.sin(anim * 14.0) * 6.0 + spd_a * 2.5
                p.setPen(QPen(QColor("#ffffff"), 1.6)); p.setBrush(QColor(255, 255, 255, 190))
                p.drawPolygon([QPointF(-15, -4), QPointF(-15 - jet_len, -10), QPointF(-15 - jet_len * 0.7, 0), QPointF(-15 - jet_len, 10), QPointF(-15, 6)])
            p.setPen(QPen(QColor("#ffffff"), 2.0)); p.setBrush(QColor("#080808"))
            # Реактивный ранец с соплами
            p.drawRoundedRect(QRectF(-16, -13, 9, 25), 2, 2)
            p.drawLine(-16, -5, -7, -5); p.drawLine(-16, 4, -7, 4)
            # Ноги в невесомости (бедро + голень + ботинок)
            p.drawLine(QPointF(-2, 13), QPointF(-6 - limb_sw * 0.5, 24))
            p.drawLine(QPointF(-6 - limb_sw * 0.5, 24), QPointF(-9 - limb_sw * 0.8, 34))
            p.drawLine(QPointF(4, 13), QPointF(6 + limb_sw * 0.6, 23))
            p.drawLine(QPointF(6 + limb_sw * 0.6, 23), QPointF(4 + limb_sw * 0.9, 34))
            # Торс скафандра и нагрудный блок
            p.drawRoundedRect(QRectF(-7, -12, 16, 26), 4, 4)
            p.drawRect(QRectF(-1, -7, 7, 9))
            p.drawLine(-7, 6, 9, 6)
            # Руки (плечо + предплечье)
            p.drawLine(QPointF(2, -8), QPointF(10 + limb_sw * 0.4, 1))
            p.drawLine(QPointF(10 + limb_sw * 0.4, 1), QPointF(16 + limb_sw * 0.5, -4))
            # Гермошлем с панорамным визором и бликом
            p.drawEllipse(QPointF(1, -21), 10, 10)
            p.setBrush(QColor("#ffffff"))
            p.drawEllipse(QPointF(5, -21), 5, 6)
            p.setPen(QPen(QColor("#000000"), 1.3))
            p.drawLine(QPointF(6, -24), QPointF(8, -20))
            p.restore()
            p.setPen(QPen(QColor("#ffffff"), 1))
            p.drawText(QRectF(cx - 80, cy - 52, 160, 20), Qt.AlignCenter, getattr(self, "my_nick", "Господин Анунак"))
            p.drawText(16, 26, f"ПРОЛОГ ВЫЖИВАНИЯ У БЕЛОЙ ДЫРЫ  |  Мусор в рюкзаке: {len(self.cargo)}/4  |  Чертежи: {len(self.blueprints)}")
            p.drawText(16, 48, "WASD: ранец | [E]: подобрать мусор/чертёж | [F] у Полевого Верстака: очистить мусор и написать код лодки!")
            p.setBrush(Qt.NoBrush)
            p.drawRect(16, 60, 220, 16)
            p.fillRect(18, 62, int(216.0 * max(0.0, min(1.0, float(self.o2) / 100.0))), 12, QColor("#ffffff"))
            p.drawText(246, 73, f"КИСЛОРОД СКАФАНДРА: {int(self.o2)}%")
            if self.ship_log: p.drawText(16, self.height() - 16, f"[БОРТОВОЙ ЖУРНАЛ]: {self.ship_log}")
            if not self.wb_open:
                return
            bg, fg, panel_bg = QColor("#050505"), QColor("#ffffff"), QColor("#080808")
            wx0, wy0, ww, wh = 180, 115, self.width() - 360, 445
            p.setBrush(panel_bg); p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(wx0, wy0, ww, wh))
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(wx0, wy0, ww, wh))
            w_tab = getattr(self, "wb_tab", 0)
            scrap_lst = getattr(self, "scrap_storage", [])
            t_w = ww / 4.0
            for ti_i, t_lbl in enumerate([f"1. ОЧИСТКА ({len(scrap_lst)})", f"2. ПЛАВКА ({len(self.base_storage)})", f"3. ЧЕРТЕЖИ ({len(self.blueprints)})", f"4. АРТЕФАКТЫ ({len(self.voyage_words)})"]):
                tr = QRectF(wx0 + ti_i * t_w, wy0, t_w, 38)
                if w_tab == ti_i:
                    p.fillRect(tr, fg); p.setPen(QPen(bg, 1.5)); p.drawText(tr, Qt.AlignCenter, t_lbl)
                else:
                    p.setPen(QPen(fg, 1.5)); p.drawRect(tr); p.drawText(tr, Qt.AlignCenter, t_lbl)
            p.setPen(QPen(fg, 1))
            if w_tab == 0:
                p.drawText(QRectF(wx0 + 20, wy0 + 52, ww - 40, 24), Qt.AlignCenter, "ВЫБЕРИ ОБЛОМОК МУСОРА [W/S] И ОЧИСТИ ЕГО НА СТАНКЕ [ENTER]")
                p.drawRect(QRectF(wx0 + 90, wy0 + 88, ww - 180, 185))
                if not scrap_lst:
                    p.drawText(QRectF(wx0 + 90, wy0 + 155, ww - 180, 30), Qt.AlignCenter, "Рюкзак пуст — вылети в космос за мусором [E]!")
                else:
                    for i_s, sc_it in enumerate(scrap_lst[:5]):
                        yy = wy0 + 116 + i_s * 28
                        if i_s == self.wb_sel_idx:
                            p.fillRect(QRectF(wx0 + 104, yy - 17, ww - 208, 24), fg)
                            p.setPen(QPen(bg, 1)); p.drawText(wx0 + 116, yy, f"> Космический мусор #{i_s + 1}"); p.setPen(QPen(fg, 1))
                        else:
                            p.drawText(wx0 + 116, yy, f"  Космический мусор #{i_s + 1}")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[ENTER] ОЧИСТИТЬ МУСОР   |   [TAB] ВКЛАДКА   |   [F / ESC] ЗАКРЫТЬ")
            elif w_tab == 2:
                p.drawText(QRectF(wx0 + 20, wy0 + 44, ww - 40, 20), Qt.AlignCenter, "НАЖИМАЙ НА СВОИ ЗАРЯЖЕННЫЕ СЛОВА [A/D + ПРОБЕЛ] И СОБЕРИ СТРОКУ КОДА СНИЗУ")
                if not self.blueprints:
                    p.drawRect(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48))
                    p.drawText(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48), Qt.AlignCenter, "ЧЕРТЁЖ НЕ НАЙДЕН — Подбери прямоугольный контейнер с чертежом в космосе [E]!")
                else:
                    bp = self.blueprints[getattr(self, "bp_idx", 0) % len(self.blueprints)]
                    reqs = bp.get("reqs", [])
                    p.drawRect(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48))
                    p.drawText(wx0 + 36, wy0 + 88, f"{bp['name']}   —   {bp['reward']}")
                    p.drawText(wx0 + 36, wy0 + 108, "Рецепт чертежа:   " + "   +   ".join(f"[{r}]" for r in reqs))
                charged = list(self.voyage_words.items())
                p.drawText(wx0 + 28, wy0 + 136, f"Твои заряженные слова ({len(charged)}):")
                if not charged:
                    p.drawText(wx0 + 28, wy0 + 162, "Сначала вплавь кристаллы в свои слова во вкладке «2. ПЛАВКА»!")
                else:
                    pk = getattr(self, "bp_w_pick", 0) % len(charged)
                    for idx_c, (wk_c, fn_c) in enumerate(charged[:6]):
                        cx_b = wx0 + 24 + (idx_c % 3) * 224
                        cy_b = wy0 + 144 + (idx_c // 3) * 38
                        if idx_c == pk:
                            p.fillRect(QRectF(cx_b, cy_b, 216, 32), fg); p.setPen(QPen(bg, 1))
                            p.drawText(QRectF(cx_b + 4, cy_b, 208, 32), Qt.AlignCenter, f"{wk_c} [{fn_c[:13]}]"); p.setPen(QPen(fg, 1))
                        else:
                            p.drawRect(QRectF(cx_b, cy_b, 216, 32))
                            p.drawText(QRectF(cx_b + 4, cy_b, 208, 32), Qt.AlignCenter, f"{wk_c} [{fn_c[:13]}]")
                code_str = " ".join(getattr(self, "bp_code_line", []))
                p.drawRect(QRectF(wx0 + 24, wy0 + 228, ww - 48, 48))
                p.drawText(wx0 + 36, wy0 + 246, "ЖИВАЯ СТРОКА КОДА PEKAP:")
                p.drawText(wx0 + 36, wy0 + 266, f"> {code_str}_")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[ПРОБЕЛ] ДОБАВИТЬ СЛОВО   |   [BACKSPACE] СТЕРЕТЬ   |   [ENTER] ЗАПУСТИТЬ КОД")
            else:
                p.drawRect(QRectF(wx0 + 28, wy0 + 58, 250, 150))
                p.drawText(QRectF(wx0 + 28, wy0 + 66, 250, 22), Qt.AlignCenter, "ТВОЁ СЛОВО [A / D]")
                p.drawText(QRectF(wx0 + 28, wy0 + 96, 250, 32), Qt.AlignCenter, f"<  {self.wb_my_word or '---'}  >")
                p.drawText(QRectF(wx0 + 34, wy0 + 132, 238, 34), Qt.AlignCenter | Qt.TextWordWrap, self.voyage_words.get(self.wb_my_word, "чистое (пусто)"))
                p.drawText(QRectF(wx0 + 28, wy0 + 174, 250, 22), Qt.AlignCenter, "[N] — СОЗДАТЬ СЛОВО")
                p.drawText(QRectF(wx0 + 285, wy0 + 115, 70, 30), Qt.AlignCenter, "<<<")
                p.drawRect(QRectF(wx0 + 362, wy0 + 58, 290, 195))
                p.drawText(QRectF(wx0 + 362, wy0 + 66, 290, 22), Qt.AlignCenter, f"КРИСТАЛЛЫ ({len(self.base_storage)}) [W/S]")
                for i_b, item in enumerate(self.base_storage[:5]):
                    yy = wy0 + 105 + i_b * 26
                    if i_b == self.wb_sel_idx:
                        p.fillRect(QRectF(wx0 + 372, yy - 16, 270, 22), fg)
                        p.setPen(QPen(bg, 1)); p.drawText(wx0 + 380, yy, f"> {item['func']}"); p.setPen(QPen(fg, 1))
                    else:
                        p.drawText(wx0 + 380, yy, f"  {item['func']}")
                if getattr(self, "wb_new_mode", False):
                    p.fillRect(QRectF(wx0 + 110, wy0 + 215, ww - 220, 44), bg)
                    p.drawRect(QRectF(wx0 + 110, wy0 + 215, ww - 220, 44))
                    p.drawText(QRectF(wx0 + 120, wy0 + 215, ww - 240, 44), Qt.AlignCenter, f"ВПИШИ СЛОВО [ENTER]: {getattr(self, 'wb_new_buf', '')}_")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[ENTER] ВПЛАВИТЬ | [X] РАСПЛАВИТЬ | [F / ESC] ЗАКРЫТЬ")
            if self.wb_msg:
                p.drawText(QRectF(wx0 + 20, wy0 + 342, ww - 40, 65), Qt.AlignCenter | Qt.TextWordWrap, self.wb_msg)
            return

        dist_0 = (self.sx**2 + self.sy**2)**0.5
        zone = 2 if dist_0 >= 36000.0 else (1 if dist_0 >= 18000.0 else 0)
        if dist_0 < 15500.0:
            w_mix, star_fade = 0.0, 1.0
        elif dist_0 < 18000.0:
            w_mix = (dist_0 - 15500.0) / 2500.0
            star_fade = 1.0
        elif dist_0 < 33500.0:
            w_mix, star_fade = 1.0, 1.0
        elif dist_0 < 36000.0:
            t_b = (dist_0 - 33500.0) / 2500.0
            w_mix = 1.0 - t_b
            star_fade = 1.0 - t_b
        else:
            w_mix, star_fade = 0.0, 0.0
        inv = (w_mix > 0.5)
        bg_v = int(3 + w_mix * 241)
        fg_v = int(255 - w_mix * 250)
        bg = QColor(bg_v, bg_v, bg_v)
        fg = QColor(fg_v, fg_v, fg_v)
        panel_bg = QColor(bg_v, bg_v, bg_v, 240)
        p.fillRect(self.rect(), bg)
        cx, cy = self.width() / 2.0, self.height() / 2.0
        anim = getattr(self, "_anim_t", 0.0)
        if star_fade > 0.02:
            p.setPen(Qt.NoPen)
            for stx, sty, stz, sr in self.stars:
                if abs(((stz - self.sz + 50) % 100) - 50) > 45: continue
                px = (stx - self.sx * 0.6) % self.width(); py = (sty - self.sy * 0.6) % self.height()
                al_st = int((190 if sr == 2 else 95) * star_fade)
                p.setBrush(QColor(fg_v, fg_v, fg_v, al_st))
                p.drawEllipse(QPointF(px, py), sr, sr)
        bx, by = cx - self.sx, cy - self.sy
        if -440 < bx < self.width() + 440 and -440 < by < self.height() + 440 and abs(self.sz) < 35:
            p.save(); p.translate(bx, by)
            p.setPen(QPen(fg, 2)); p.setBrush(panel_bg); p.drawEllipse(QPointF(0, 0), 220, 220)
            p.setPen(QPen(fg, 1, Qt.DashLine)); p.drawEllipse(QPointF(0, 0), 175 + math.sin(anim) * 4, 175 + math.sin(anim) * 4)
            p.setPen(QPen(fg, 1.6))
            for ang_h in (-35, 35, 145, 215):
                p.save(); p.rotate(ang_h + math.sin(anim * 1.4) * 3); p.translate(160, -22)
                p.drawRect(0, 0, 50, 12); p.drawRect(46, -8, 18, 28); p.restore()
            p.drawRect(-125, -155, 250, 36)
            p.drawText(QRectF(-125, -155, 250, 36), Qt.AlignCenter, "БАЗА БОЛЬШИХ РУК [O2: 100%]\n[F] — ВЕРСТАК  |  [U] — ПРОКАЧКА")
            p.restore()
        for wk in getattr(self, "_wake", []):
            wx, wy = cx + (wk["x"] - self.sx), cy + (wk["y"] - self.sy)
            al = max(20, int(wk["life"] * 7))
            p.setPen(QPen(QColor(0, 0, 0, al) if inv else QColor(255, 255, 255, al), 1)); p.setBrush(Qt.NoBrush)
            p.drawEllipse(QPointF(wx, wy), wk["r"], wk["r"])
        p.setPen(QPen(fg, 3))
        for pr in self.projectiles:
            px, py = cx + (pr["x"] - self.sx), cy + (pr["y"] - self.sy)
            p.drawLine(QPointF(px - 14, py), QPointF(px + 14, py))
        for wn in self.wild_nodes:
            dz = wn["z"] - self.sz
            if abs(dz) > 55: continue
            wx, wy = cx + (wn["x"] - self.sx), cy + (wn["y"] - self.sy)
            if -140 < wx < self.width() + 140 and -140 < wy < self.height() + 140:
                al_w = max(55, int(255 - abs(dz) * 3.5))
                p.save(); p.translate(wx, wy); p.rotate(wn.get("rot", 0.0))
                p.setPen(QPen(QColor(fg.red(), fg.green(), fg.blue(), al_w), 2.0)); p.setBrush(panel_bg)
                pts = wn.get("pts") or [(-22,-14),(10,-24),(26,-4),(18,20),(-14,22),(-26,4)]
                if wn.get("is_bp"):
                    p.drawRect(QRectF(-20, -14, 40, 28))
                    p.drawLine(-20, -4, 20, -4); p.drawLine(0, -14, 0, 14)
                else:
                    p.drawPolygon([QPointF(px, py) for px, py in pts])
                    p.setPen(QPen(fg, 1.0))
                    p.drawLine(QPointF(pts[0][0], pts[0][1]), QPointF(pts[len(pts)//2][0], pts[len(pts)//2][1]))
                    p.drawLine(QPointF(pts[1][0], pts[1][1]), QPointF(pts[-1][0], pts[-1][1]))
                p.restore()
        if getattr(self, "coop_guest", {}).get("connected") and (time.monotonic() - self.coop_guest.get("ts", time.monotonic()) < 3.5):
            gx_s = cx + (self.coop_guest["x"] - self.sx)
            gy_s = cy + (self.coop_guest["y"] - self.sy) + math.sin(anim * 1.6 + 1.2) * 2.5
            p.save(); p.translate(gx_s, gy_s); p.scale(self.coop_guest.get("facing", 1), 1.0)
            if self.coop_guest.get("light"):
                p.setPen(Qt.NoPen); p.setBrush(QColor(fg.red(), fg.green(), fg.blue(), 38))
                p.drawPolygon([QPointF(164, -6), QPointF(600, -160), QPointF(600, 160), QPointF(164, 6)])
            p.setPen(QPen(fg, 2.4)); p.setBrush(bg)
            ghull = QPainterPath()
            ghull.moveTo(-165, 0); ghull.lineTo(-140, -34); ghull.lineTo(-65, -42); ghull.lineTo(95, -42); ghull.lineTo(158, -12)
            ghull.lineTo(164, 0); ghull.lineTo(154, 16); ghull.lineTo(90, 44); ghull.lineTo(-95, 44); ghull.lineTo(-145, 28); ghull.closeSubpath()
            p.drawPath(ghull); p.drawRect(-35, -64, 72, 22); p.drawRect(-12, -78, 22, 14)
            p.setPen(QPen(fg, 1.2)); p.drawLine(-125, 0, 130, 0)
            for bx_i in (-85, -35, 25, 80): p.drawLine(bx_i, -38, bx_i, 40)
            p.drawEllipse(QPointF(112, -18), 8, 8)
            p.restore()
            p.setPen(QPen(fg, 1))
            p.drawText(QRectF(gx_s - 90, gy_s - 92, 180, 22), Qt.AlignCenter, self.coop_guest.get("name", "Напарник"))
        bob_y = math.sin(anim * 1.6) * 2.5
        p.save(); p.translate(cx, cy + bob_y); p.scale(self.facing, 1.0)
        p.setPen(QPen(fg, 2.5)); p.setBrush(bg)
        hull = QPainterPath()
        hull.moveTo(-165, 0); hull.lineTo(-140, -34); hull.lineTo(-65, -42); hull.lineTo(95, -42); hull.lineTo(158, -12)
        hull.lineTo(164, 0); hull.lineTo(154, 16); hull.lineTo(90, 44); hull.lineTo(-95, 44); hull.lineTo(-145, 28); hull.closeSubpath()
        p.drawPath(hull); p.drawRect(-35, -64, 72, 22); p.drawRect(-12, -78, 22, 14)
        p.setPen(QPen(fg, 1.2)); p.drawLine(-125, 0, 130, 0)
        for bx_i in (-85, -35, 25, 80): p.drawLine(bx_i, -38, bx_i, 40)
        p.drawLine(-18, -60, -18, 40); p.drawLine(-8, -60, -8, 40); p.drawEllipse(QPointF(112, -18), 8, 8)
        g_cnt = max(1, min(5, getattr(self, "ship_mods", {}).get("gun_count", 2 if getattr(self, "ship_mods", {}).get("twin_gun") else 1)))
        gun_slots = [(75, -52), (75, 42), (25, -54), (25, 44), (118, -14)]
        for gi in range(1, g_cnt):
            gx, gy_g = gun_slots[gi - 1]
            p.drawRect(gx, gy_g, 38, 9); p.drawLine(gx + 38, gy_g + 4, gx + 60, gy_g + 4)
        if self.gateway_open:
            p.setPen(QPen(fg, 1.8, Qt.DashLine)); p.drawLine(-45, 44, -85, 165); p.drawLine(35, 44, 75, 165)
            p.scale(self.facing, 1.0); p.drawText(QRectF(-90, 68, 180, 26), Qt.AlignCenter, "ГРАВИ-ЛУЧ ШЛЮЗА [E]")
        p.restore()
        rx, ry, rrad = self.width() - 105, 105, 82
        p.setPen(QPen(fg, 2)); p.setBrush(panel_bg); p.drawEllipse(QPointF(rx, ry), rrad, rrad)
        p.setPen(QPen(QColor(0, 0, 0, 60) if inv else QColor(255, 255, 255, 60), 1))
        p.drawEllipse(QPointF(rx, ry), self.sonar_pulse * (rrad / 260.0), self.sonar_pulse * (rrad / 260.0))
        p.drawLine(rx - rrad, ry, rx + rrad, ry); p.drawLine(rx, ry - rrad, rx, ry + rrad)
        if self.wild_nodes:
            near = min(self.wild_nodes, key=lambda n: (n["x"]-self.sx)**2 + (n["y"]-self.sy)**2 + ((n["z"]-self.sz)*15)**2)
            dx, dy, dz = near["x"] - self.sx, near["y"] - self.sy, near["z"] - self.sz
            dist = math.hypot(dx, dy); ang = math.atan2(dy, dx); pr = min(rrad - 10, (dist / 6500.0) * (rrad - 10))
            p.setBrush(QColor("#ff2222")); p.setPen(Qt.NoPen); p.drawEllipse(QPointF(rx + math.cos(ang) * pr, ry + math.sin(ang) * pr), 5, 5)
            h_hint = "ВЫШЕ [R]" if dz > 6 else ("НИЖЕ [C]" if dz < -6 else "НА УРОВНЕ")
            p.setPen(QPen(fg, 1)); p.drawText(rx - 95, ry + rrad + 18, f"Цель: {int(dist)}м | {h_hint}")
        b_dist = math.hypot(-self.sx, -self.sy)
        if b_dist > 140:
            b_ang = math.atan2(-self.sy, -self.sx)
            p.save(); p.translate(rx + math.cos(b_ang) * (rrad - 6), ry + math.sin(b_ang) * (rrad - 6)); p.rotate(math.degrees(b_ang))
            p.setPen(QPen(fg, 1.5)); p.setBrush(fg)
            p.drawPolygon([QPointF(8, 0), QPointF(-6, -5), QPointF(-3, 0), QPointF(-6, 5)])
            p.restore()
        bh_hint = "ВЫШЕ [R]" if self.sz < -8 else ("НИЖЕ [C]" if self.sz > 8 else "Z=0")
        p.setPen(QPen(fg, 1)); p.drawText(rx - 95, ry + rrad + 35, f"Стрелка Базы: {int(b_dist)}м | {bh_hint}")
        p.setPen(QPen(fg, 1)); p.setBrush(Qt.NoBrush)
        zone_lbl = "ЧЁРНЫЙ МИР БЕЗ ЗВЁЗД (3 УРОВЕНЬ)" if zone == 2 else ("ИНВЕРСИВНЫЙ БЕЛЫЙ КОСМОС (2 УРОВЕНЬ)" if zone == 1 else "ТЁМНЫЙ КОСМОС (1 УРОВЕНЬ)")
        p.drawText(16, 22, f"{zone_lbl}  |  Глубина Z: {self.sz:+.1f}  |  До Базы: {int(math.hypot(self.sx, self.sy))}м")
        p.drawText(16, 42, f"ЗАДАНИЕ: Собери {self.quest_goal} слов ({self.collected_total}/{self.quest_goal})   |   ОЧКИ ПРОКАЧКИ (SP): {self.sp} [U]")
        p.drawRect(16, 52, 220, 16)
        o2_ratio = max(0.0, min(1.0, self.o2 / max(1.0, self._max_o2())))
        p.fillRect(18, 54, int(216 * o2_ratio), 12, fg)
        p.drawText(246, 65, f"КИСЛОРОД O2: {int(self.o2)} / {int(self._max_o2())}")

        max_c = self._max_cargo(); slot_w = 54; hb_w = max_c * (slot_w + 6) + 12
        hb_x = (self.width() - hb_w) / 2.0; hb_y = self.height() - 108
        p.setBrush(panel_bg); p.setPen(QPen(fg, 1.5)); p.drawRect(QRectF(hb_x, hb_y, hb_w, 64))
        for si in range(max_c):
            sx_i = hb_x + 8 + si * (slot_w + 6); p.drawRect(QRectF(sx_i, hb_y + 6, slot_w, 52))
            if si < len(self.cargo):
                it = self.cargo[si]; p.drawRect(QRectF(sx_i + 17, hb_y + 12, 20, 16))
                raw_lbl = "Лом" if it.get("is_scrap") else it["func"]
                lbl_s = raw_lbl[:7] + "." if len(raw_lbl) > 7 else raw_lbl
                p.drawText(QRectF(sx_i + 2, hb_y + 32, slot_w - 4, 24), Qt.AlignCenter, lbl_s)
        p.drawText(16, self.height() - 28, "WASD: ход | E: шлюз | ПРОБЕЛ: огонь | I: Отсек | K: Артефакты | B: Чертежи | O: Отчёт | U: Прокачка | F: Верстак | G: Команда")
        if self.ship_log: p.drawText(16, self.height() - 10, f"[БОРТОВОЙ ЖУРНАЛ]: {self.ship_log}")
        if self.ship_cmd_mode:
            p.fillRect(QRectF(220, self.height() - 165, self.width() - 440, 44), panel_bg)
            p.drawRect(QRectF(220, self.height() - 165, self.width() - 440, 44))
            p.drawText(232, self.height() - 138, f"КОМАНДА ЛОДКЕ [ENTER]: {self.ship_cmd_buf}_")
        if self.save_banner_t > 0:
            p.fillRect(QRectF(self.width()/2 - 140, 16, 280, 32), fg); p.setPen(QPen(bg, 1.5))
            p.drawText(QRectF(self.width()/2 - 140, 16, 280, 32), Qt.AlignCenter, "СОХРАНЕНИЕ ПРОГРЕССА"); p.setPen(QPen(fg, 1))
        if self.inv_open:
            p.fillRect(QRectF(170, 95, self.width() - 340, self.height() - 220), panel_bg)
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(170, 95, self.width() - 340, self.height() - 220)); p.setPen(QPen(fg, 1))
            p.drawText(QRectF(180, 108, self.width() - 360, 26), Qt.AlignCenter, f"ГРУЗОВОЙ ОТСЕК СУБМАРИНЫ ({len(self.cargo)} / {max_c} СЛОТОВ)  [I / ESC]")
            for idx_s in range(max_c):
                r_i, c_i = idx_s // 6, idx_s % 6; bx_s = 205 + c_i * 112; by_s = 150 + r_i * 88
                p.drawRect(QRectF(bx_s, by_s, 102, 78))
                if idx_s < len(self.cargo):
                    item = self.cargo[idx_s]; p.drawRect(QRectF(bx_s + 38, by_s + 10, 26, 20))
                    p.drawText(QRectF(bx_s + 4, by_s + 34, 94, 40), Qt.AlignCenter | Qt.TextWordWrap, "Металлолом" if item.get("is_scrap") else item["func"])
                else: p.drawText(QRectF(bx_s, by_s, 102, 78), Qt.AlignCenter, "ПУСТО")
        if self.upg_open:
            p.fillRect(QRectF(190, 105, self.width() - 380, self.height() - 230), panel_bg)
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(190, 105, self.width() - 380, self.height() - 230)); p.setPen(QPen(fg, 1))
            p.drawText(QRectF(200, 118, self.width() - 400, 28), Qt.AlignCenter, f"ИНЖЕНЕРНЫЙ ОТСЕК: ПРОКАЧКА СУБМАРИНЫ  |  ОЧКИ (SP): {self.sp}")
            rows_u = [
                ("[1] СКОРОСТЬ ДВИГАТЕЛЯ", self.stats["speed"], "Увеличивает тягу и крейсерскую скорость"),
                ("[2] ПЕРЕНОСИМЫЙ ГРУЗ", self.stats["cargo"], f"+2 слота в инвентаре (сейчас: {self._max_cargo()})"),
                ("[3] КИСЛОРОДНЫЙ БАК (O2)", self.stats["oxygen"], f"Запас воздуха в космосе (сейчас: {int(self._max_o2())})"),
                ("[4] БРОНЕБОЙНОСТЬ", self.stats["armor_pierce"], "Пробитие бронированных слоёв и целей"),
                ("[5] АТАКА (ОРУДИЯ)", self.stats["attack"], f"Урон импульсной пушки [ПРОБЕЛ]: {self.stats['attack']*10 + self.stats['armor_pierce']*5}")
            ]
            for i_u, (nm, lv, dsc) in enumerate(rows_u):
                yy = 168 + i_u * 54; p.drawRect(QRectF(215, yy - 18, self.width() - 430, 44))
                p.drawText(228, yy + 2, f"{nm}  [УР. {lv}]   —   {dsc}")
            p.drawText(QRectF(200, self.height() - 165, self.width() - 400, 26), Qt.AlignCenter, "Нажми клавишу [1]..[5] чтобы вложить очко прокачки  |  [U / ESC] — закрыть")
        if getattr(self, "rep_open", False):
            p.fillRect(QRectF(120, 80, self.width() - 240, self.height() - 175), panel_bg)
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(120, 80, self.width() - 240, self.height() - 175)); p.setPen(QPen(fg, 1))
            p.drawText(QRectF(130, 92, self.width() - 260, 26), Qt.AlignCenter, "ОТЧЁТ ПО ИССЛЕДОВАНИЮ КОСМОСА (ДЛЯ ПЕРЕНОСА В ОСНОВНОЙ КОД)  [O / ESC]")
            rep_lines = self._build_research_report().splitlines()
            for idx_r, rl in enumerate(rep_lines[1:18]):
                p.drawText(142, 132 + idx_r * 22, rl[:96])
            p.drawLine(135, self.height() - 135, self.width() - 135, self.height() - 135)
            p.drawText(QRectF(130, self.height() - 128, self.width() - 260, 26), Qt.AlignCenter, "Нажми [C] — СКОПИРОВАТЬ ВСЁ В БУФЕР И СОХРАНИТЬ В D:/PEKAP_SAFE/research_report.txt")

        if getattr(self, "art_open", False):
            p.fillRect(QRectF(140, 90, self.width() - 280, self.height() - 190), panel_bg)
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(140, 90, self.width() - 280, self.height() - 190)); p.setPen(QPen(fg, 1))
            p.drawText(QRectF(150, 104, self.width() - 300, 26), Qt.AlignCenter, "ИНВЕНТАРЬ АРТЕФАКТОВ И ВЫПЛАВЛЕННЫХ СЛОВ  [K / ESC]")
            if not self.voyage_words:
                p.drawText(QRectF(160, 220, self.width() - 320, 40), Qt.AlignCenter, "Пока нет выплавленных слов. Очисти металлолом на Базе [F] и вплавь кристалл в слово!")
            else:
                ex_map = {
                    "Создать объект": "G -> Chel Kamen [200 100]",
                    "Удалить объект": "G -> Chel Kamen",
                    "Вывести текст": "G -> Chel \"Привет космос\" [150 80]",
                    "Телепортироваться в [X Y]": "G -> Chel [0 0] (возврат на Базу)",
                    "Воспроизвести звук": "G -> Chel (акустический импульс)",
                    "Таймер отсчёта": "G -> Chel 30 [300 200]"
                }
                for idx_w, (w_k, fn_v) in enumerate(list(self.voyage_words.items())[:8]):
                    yy = 148 + idx_w * 44
                    p.drawRect(QRectF(165, yy - 16, self.width() - 330, 36))
                    ex_s = ex_map.get(fn_v, f"G -> {w_k} (активация способности)")
                    p.drawText(178, yy + 6, f"Слово «{w_k}»  =  [{fn_v}]    |    Пример: {ex_s}")

        if getattr(self, "bp_open", False):
            p.fillRect(QRectF(140, 90, self.width() - 280, self.height() - 190), panel_bg)
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(140, 90, self.width() - 280, self.height() - 190)); p.setPen(QPen(fg, 1))
            p.drawText(QRectF(150, 104, self.width() - 300, 26), Qt.AlignCenter, f"НАЙДЕННЫЕ ЧЕРТЕЖИ СИНТЕЗА ({len(self.blueprints)})  [B / ESC]")
            if not self.blueprints:
                p.drawText(QRectF(160, 220, self.width() - 320, 40), Qt.AlignCenter, "Чертежей пока нет. Ищи прямоугольные контейнеры чертежей в космосе!")
            else:
                for idx_bp, bp_it in enumerate(self.blueprints[:5]):
                    yy = 148 + idx_bp * 68
                    p.drawRect(QRectF(165, yy - 14, self.width() - 330, 58))
                    p.drawText(178, yy + 6, f"{bp_it['name']}   —   {bp_it['reward']}")
                    reqs_str = "  ->  ".join(f"[{r}]" for r in bp_it.get("reqs", [bp_it.get("req1",""), bp_it.get("req2","")]))
                    p.drawText(178, yy + 28, f"Логическая цепь слов:  {reqs_str}")

        if self.wb_open:
            wx0, wy0, ww, wh = 180, 115, self.width() - 360, 445
            p.fillRect(QRectF(wx0, wy0, ww, wh), QColor(5, 5, 5, 245))
            p.setBrush(Qt.NoBrush); p.setPen(QPen(QColor("#ffffff"), 2.5)); p.drawRect(QRectF(wx0, wy0, ww, wh))
            w_tab = getattr(self, "wb_tab", 0)
            scrap_lst = getattr(self, "scrap_storage", [])
            t_w = ww / 4.0
            for ti_i, t_lbl in enumerate([f"1. ОЧИСТКА ({len(scrap_lst)})", f"2. ПЛАВКА ({len(self.base_storage)})", f"3. ЧЕРТЕЖИ ({len(self.blueprints)})", f"4. АРТЕФАКТЫ ({len(self.voyage_words)})"]):
                tr = QRectF(wx0 + ti_i * t_w, wy0, t_w, 38)
                if w_tab == ti_i:
                    p.fillRect(tr, fg); p.setPen(QPen(bg, 1.5)); p.drawText(tr, Qt.AlignCenter, t_lbl)
                else:
                    p.setPen(QPen(fg, 1.5)); p.drawRect(tr); p.drawText(tr, Qt.AlignCenter, t_lbl)
            p.setPen(QPen(fg, 1))
            if w_tab == 0:
                p.drawText(QRectF(wx0 + 20, wy0 + 52, ww - 40, 24), Qt.AlignCenter, "ВЫБЕРИ ОБЛОМОК МЕТАЛЛОЛОМА [W/S] И ОЧИСТИ ЕГО НА СТАНКЕ [ENTER]")
                p.drawRect(QRectF(wx0 + 90, wy0 + 88, ww - 180, 185))
                if not scrap_lst:
                    p.drawText(QRectF(wx0 + 90, wy0 + 155, ww - 180, 30), Qt.AlignCenter, "Металлолома нет — собери обломки в космосе шлюзом [E]!")
                else:
                    for i_s, sc_it in enumerate(scrap_lst[:5]):
                        yy = wy0 + 116 + i_s * 28
                        if i_s == self.wb_sel_idx:
                            p.fillRect(QRectF(wx0 + 104, yy - 17, ww - 208, 24), fg)
                            p.setPen(QPen(bg, 1)); p.drawText(wx0 + 116, yy, f"> Космический металлолом #{i_s + 1} (Неизучено)"); p.setPen(QPen(fg, 1))
                        else: p.drawText(wx0 + 116, yy, f"  Космический металлолом #{i_s + 1} (Неизучено)")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[ENTER] ОЧИСТИТЬ ОТ МЕТАЛЛА (50% НАХОДКА)     |     [TAB] В СЛИЯНИЕ     |     [F] ЗАКРЫТЬ")
            elif w_tab == 3:
                p.drawText(QRectF(wx0 + 20, wy0 + 46, ww - 40, 22), Qt.AlignCenter, "ВЫПЛАВЛЕННЫЕ СЛОВА, ИХ СИЛЫ И ПРИМЕРЫ ИСПОЛЬЗОВАНИЯ В PEKAP")
                if not self.voyage_words:
                    p.drawText(QRectF(wx0 + 40, wy0 + 145, ww - 80, 34), Qt.AlignCenter, "Пока нет выплавленных слов. Вплавь кристалл в слово во вкладке «2. ПЛАВКА»!")
                else:
                    ex_map = {
                        "Создать объект": "G -> Chel Kamen [200 100]",
                        "Фонарик": "L -> включить прожектор Pkoaf",
                        "Пушка": "Пробел -> залп бортовых орудий",
                        "Телепортироваться": "G -> Chel [0 0] (прыжок на Базу)",
                        "Воспроизвести звук": "G -> Chel (акустический импульс)"
                    }
                    for idx_w, (w_k, fn_v) in enumerate(list(self.voyage_words.items())[:6]):
                        yy = wy0 + 78 + idx_w * 33
                        p.drawRect(QRectF(wx0 + 26, yy, ww - 52, 27))
                        ex_s = ex_map.get(fn_v, f"G -> {w_k} (активация силы)")
                        p.drawText(wx0 + 36, yy + 18, f"«{w_k}»  =  [{fn_v}]    |    Пример: {ex_s}")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[TAB] СЛЕДУЮЩАЯ ВКЛАДКА     |     [F] ЗАКРЫТЬ ВЕРСТАК")
            elif w_tab == 2:
                p.drawText(QRectF(wx0 + 20, wy0 + 44, ww - 40, 20), Qt.AlignCenter, "НАЖИМАЙ НА СВОИ ЗАРЯЖЕННЫЕ СЛОВА [A/D + ПРОБЕЛ] И СОБЕРИ СТРОКУ КОДА СНИЗУ")
                if not self.blueprints:
                    p.drawRect(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48))
                    p.drawText(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48), Qt.AlignCenter, "ЧЕРТЁЖ НЕ НАЙДЕН — Подбери прямоугольный контейнер с чертежом в космосе [E]!")
                else:
                    bp = self.blueprints[getattr(self, "bp_idx", 0) % len(self.blueprints)]
                    reqs = bp.get("reqs", [])
                    p.drawRect(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48))
                    p.drawText(wx0 + 36, wy0 + 88, f"{bp['name']}   —   {bp['reward']}")
                    p.drawText(wx0 + 36, wy0 + 108, "Рецепт чертежа:   " + "   +   ".join(f"[{r}]" for r in reqs))
                charged = list(self.voyage_words.items())
                p.drawText(wx0 + 28, wy0 + 136, f"Твои заряженные слова ({len(charged)}):")
                if not charged:
                    p.drawText(wx0 + 28, wy0 + 162, "Сначала вплавь кристаллы в свои слова во вкладке «2. ПЛАВКА»!")
                else:
                    pk = getattr(self, "bp_w_pick", 0) % len(charged)
                    for idx_c, (wk_c, fn_c) in enumerate(charged[:6]):
                        cx_b = wx0 + 24 + (idx_c % 3) * 224
                        cy_b = wy0 + 144 + (idx_c // 3) * 38
                        if idx_c == pk:
                            p.fillRect(QRectF(cx_b, cy_b, 216, 32), fg); p.setPen(QPen(bg, 1))
                            p.drawText(QRectF(cx_b + 4, cy_b, 208, 32), Qt.AlignCenter, f"{wk_c} [{fn_c[:13]}]"); p.setPen(QPen(fg, 1))
                        else:
                            p.drawRect(QRectF(cx_b, cy_b, 216, 32))
                            p.drawText(QRectF(cx_b + 4, cy_b, 208, 32), Qt.AlignCenter, f"{wk_c} [{fn_c[:13]}]")
                code_str = " ".join(getattr(self, "bp_code_line", []))
                p.drawRect(QRectF(wx0 + 24, wy0 + 228, ww - 48, 48))
                p.drawText(wx0 + 36, wy0 + 246, "ЖИВАЯ СТРОКА КОДА PEKAP:")
                p.drawText(wx0 + 36, wy0 + 266, f"> {code_str}_")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[ПРОБЕЛ] ДОБАВИТЬ СЛОВО   |   [BACKSPACE] СТЕРЕТЬ   |   [ENTER] ЗАПУСТИТЬ КОД")
            else:
                p.drawRect(QRectF(wx0 + 28, wy0 + 58, 250, 150))
                p.drawText(QRectF(wx0 + 28, wy0 + 66, 250, 22), Qt.AlignCenter, "ТВОЁ СЛОВО [A / D]")
                p.drawText(QRectF(wx0 + 28, wy0 + 96, 250, 32), Qt.AlignCenter, f"<  {self.wb_my_word or '---'}  >")
                cur_fn = self.voyage_words.get(self.wb_my_word, "чистое (пусто)")
                p.drawText(QRectF(wx0 + 34, wy0 + 132, 238, 34), Qt.AlignCenter | Qt.TextWordWrap, cur_fn)
                p.drawText(QRectF(wx0 + 28, wy0 + 174, 250, 22), Qt.AlignCenter, "[N] — СОЗДАТЬ НОВОЕ СЛОВО")
                p.drawText(QRectF(wx0 + 285, wy0 + 115, 70, 30), Qt.AlignCenter, "<<<")
                p.drawRect(QRectF(wx0 + 362, wy0 + 58, 290, 195))
                p.drawText(QRectF(wx0 + 362, wy0 + 66, 290, 22), Qt.AlignCenter, f"ОЧИЩЕННЫЕ КРИСТАЛЛЫ ({len(self.base_storage)}) [W/S]")
                if not self.base_storage:
                    p.drawText(QRectF(wx0 + 362, wy0 + 135, 290, 30), Qt.AlignCenter, "Очисти металлолом во вкладке 1!")
                else:
                    for i_b, item in enumerate(self.base_storage[:5]):
                        yy = wy0 + 105 + i_b * 26
                        if i_b == self.wb_sel_idx:
                            p.fillRect(QRectF(wx0 + 372, yy - 16, 270, 22), fg)
                            p.setPen(QPen(bg, 1)); p.drawText(wx0 + 380, yy, f"> {item['func']}"); p.setPen(QPen(fg, 1))
                        else: p.drawText(wx0 + 380, yy, f"  {item['func']}")
                if getattr(self, "wb_new_mode", False):
                    p.fillRect(QRectF(wx0 + 110, wy0 + 215, ww - 220, 44), bg); p.drawRect(QRectF(wx0 + 110, wy0 + 215, ww - 220, 44))
                    p.drawText(QRectF(wx0 + 120, wy0 + 215, ww - 240, 44), Qt.AlignCenter, f"ВПИШИ НОВОЕ СЛОВО [ENTER]: {getattr(self, 'wb_new_buf', '')}_")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[ENTER] ВПЛАВИТЬ   |   [X] РАСПЛАВИТЬ   |   [M] 10 ПОВТОРОК -> +1 SP   |   [F] ЗАКРЫТЬ")
            wfl = getattr(self, "wb_flash", 0)
            if wfl > 0:
                p.fillRect(QRectF(wx0 + 4, wy0 + 4, ww - 8, wh - 8), QColor(fg.red(), fg.green(), fg.blue(), min(210, wfl * 4)))
            if self.wb_msg:
                if wfl > 0:
                    p.fillRect(QRectF(wx0 + 35, wy0 + 334, ww - 70, 88), fg); p.setPen(QPen(bg, 2))
                    p.drawText(QRectF(wx0 + 45, wy0 + 340, ww - 90, 76), Qt.AlignCenter | Qt.TextWordWrap, self.wb_msg); p.setPen(QPen(fg, 1))
                else: p.drawText(QRectF(wx0 + 20, wy0 + 342, ww - 40, 65), Qt.AlignCenter | Qt.TextWordWrap, self.wb_msg)

from PySide6.QtGui import QSyntaxHighlighter, QTextCharFormat

class PekapSyntaxHighlighter(QSyntaxHighlighter):
    KNOWN_WORDS = {
        "pedmir", "ped", "pid", "dip", "chel", "chelhp", "pekstand", "pekbatch",
        "bis", "pkoaf", "tikbis", "print", "pska", "top", "varysh", "seksha",
        "dipaut", "hamal", "vamz", "Vamz", "pedmir", "Pedmir", "all", "spektr", "zogl", "nezogl", "dipant", "ip",
        "an", "dt", "paslop", "bomkl", "pektin", "prepek", "perdia", "vpekrid",
        "prisel", "pekjump", "prizem", "dipma", "drak", "lofa", "magpedy",
        "kripek", "kriped", "kropid", "grand", "recpek", "speklo", "psianuna", "kojacha", "rched", "krowa", "lovilof", "reped", "koja", "kapa", "ridstof",
        "popit", "dimple", "tusa", "dekped", "cherknut", "lmb", "rmb", "mmb", "mouse", "мышь",
        "space", "shift", "ctrl", "alt", "enter", "esc", "tab"
    }

    def __init__(self, doc, studio):
        super().__init__(doc)
        self.studio = studio
        self.err_fmt = QTextCharFormat()
        self.err_fmt.setUnderlineColor(QColor("#ff3b30"))
        self.err_fmt.setUnderlineStyle(QTextCharFormat.SingleUnderline)
        self.err_fmt.setBackground(QColor(255, 59, 48, 65))
        self.sec_fmt = QTextCharFormat()
        self.sec_fmt.setForeground(QColor("#4ade80"))
        self.sec_fmt.setFontWeight(700)
        self.room_fmt = QTextCharFormat()
        self.room_fmt.setForeground(QColor("#38bdf8"))
        self.room_fmt.setBackground(QColor(56, 189, 248, 35))
        self.room_fmt.setFontWeight(700)
        self.op_fmt = QTextCharFormat()
        self.op_fmt.setForeground(QColor("#60a5fa"))
        self.op_fmt.setFontWeight(700)
        self.cond_fmt = QTextCharFormat()
        self.cond_fmt.setForeground(QColor("#f472b6"))
        self.cond_fmt.setFontWeight(700)
        self.orange_fmt = QTextCharFormat()
        self.orange_fmt.setForeground(QColor("#fb923c"))
        self.purple_fmt = QTextCharFormat()
        self.purple_fmt.setForeground(QColor("#c084fc"))
        self.purple_fmt.setFontWeight(700)
        self.macro_fmt = QTextCharFormat()
        self.macro_fmt.setForeground(QColor("#2dd4bf"))
        self.macro_fmt.setFontWeight(700)

    def _valid(self):
        words = set(self.KNOWN_WORDS)
        for pat, _ in self.studio.get_rules():
            for w in re.findall(r"[A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*", pat):
                words.add(w.lower())
        for w in getattr(self.studio.linker, "word_memory", {}).keys():
            words.add(w.lower())
        return words

    def highlightBlock(self, text):
        s = text.strip()
        if s.startswith("═══"):
            self.setFormat(0, len(text), self.sec_fmt)
            return
        if s.startswith("//"):
            self.setFormat(0, len(text), self.sec_fmt)
            return
        if re.match(r"^_[A-Za-zА-Яа-я0-9_]+_\s*=", s):
            self.setFormat(0, len(text), self.macro_fmt)
            return
        if re.match(r"^Psianuna\b", s, re.I):
            self.setFormat(0, len(text), self.room_fmt)
            return
        if not s or re.match(r"^Dip\s+Psianuna\b", s, re.I) or re.match(r"^[A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*(?:/\d+)?\s*=", s):
            return
        # Маскируем всё в кавычках и цвета #HEX без регулярных выражений со слешами
        chars = list(text)
        in_q = None
        for idx, ch in enumerate(chars):
            if ch in ('"', "'"):
                if in_q is None: in_q = ch
                elif in_q == ch: in_q = None
                chars[idx] = " "
            elif in_q is not None:
                chars[idx] = " "
        masked = "".join(chars)
        masked = re.sub(r"\([^()]*\)", lambda m: " " * len(m.group(0)), masked)
        masked = re.sub(r"#[0-9A-Fa-f]+", lambda m: " " * len(m.group(0)), masked)

        # Строгое правило запятых: запятая ставится только вплотную перед оператором (,Ped ,Pid ,Dip ,Pektin и т.д.)
        for m_cm in re.finditer(r",", masked):
            after_cm = masked[m_cm.end():]
            if not re.match(r"^(?:Ped|Pid|Dip|Pektin|Vamz|Seksha|Kropid|pska|Reped)\b", after_cm):
                self.setFormat(0, len(text), self.err_fmt)
                return

        # Запрет повторного Ped или Pid в одной строке без запятой (,Ped / ,Pid)
        ped_pid_hits = list(re.finditer(r"\b(Ped|Pid)\b", masked))
        if len(ped_pid_hits) > 1:
            for m_pp in ped_pid_hits[1:]:
                if m_pp.start() == 0 or masked[m_pp.start() - 1] != ",":
                    self.setFormat(0, len(text), self.err_fmt)
                    return

        if masked.count("(") != masked.count(")") or masked.count("[") != masked.count("]") or masked.count("{") != masked.count("}"):
            self.setFormat(0, len(text), self.err_fmt)
            return

        if re.search(r"\bhamal\b", masked, re.I) and not re.search(r"\bDip\b[\s\S]*?\bhamal\b", masked, re.I):
            self.setFormat(0, len(text), self.err_fmt)
            return

        if s.lower().startswith("pska"):
            if masked.count("-") < 2 or "top top" not in " ".join(masked.lower().split()):
                self.setFormat(0, len(text), self.err_fmt)
                return

        valid = self._valid()
        i = 0
        n = len(masked)
        while i < n:
            if masked[i].isalpha() or masked[i] == "_":
                j = i
                while j < n and (masked[j].isalnum() or masked[j] == "_"):
                    j += 1
                w = masked[i:j]
                wl = w.lower()
                is_hex = (i > 0 and masked[i - 1] == "#")
                if not is_hex:
                    if wl in ("ped", "pid", "dip") and w not in ("Ped", "Pid", "Dip"):
                        self.setFormat(i, len(w), self.err_fmt)
                    elif len(wl) > 1 and wl not in valid and not re.match(r"^chel_\d+$", wl) and not (wl.startswith("h") and wl.endswith("p") and wl[1:-1].isdigit()):
                        self.setFormat(i, len(w), self.err_fmt)
                    elif wl in ("pska", "top", "varysh", "reped"):
                        self.setFormat(i, len(w), self.cond_fmt)
                    elif wl == "hamal":
                        self.setFormat(i, len(w), self.purple_fmt)
                    elif wl in ("ped", "pid", "dip", "seksha", "dipaut", "pektin", "vamz", "kropid", "grand", "kripek", "kriped", "kojacha", "psianuna", "recpek", "rched", "krowa", "lovilof"):
                        self.setFormat(i, len(w), self.op_fmt)
                i = j
            else:
                i += 1
        for _m_or in re.finditer(r"-[^-]+-", masked):
            self.setFormat(_m_or.start() + 1, max(0, _m_or.end() - _m_or.start() - 2), self.orange_fmt)
        for _m_mc in re.finditer(r"_[A-Za-zА-Яа-я0-9_]+_", masked):
            self.setFormat(_m_mc.start(), _m_mc.end() - _m_mc.start(), self.macro_fmt)

class PekapBlackWhiteStudio(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PEKAP — ЧЁРНО-БЕЛОЕ ЯДРО")
        self.resize(1060, 700)
        self.setStyleSheet("QWidget{background:#000;color:#fff;font-family:Consolas,monospace;font-size:13px}QTextEdit,QLineEdit{background:#050505;color:#fff;border:1px solid #fff;padding:6px}QPushButton{background:#fff;color:#000;font-weight:bold;padding:6px 10px;border:none}QTabWidget::pane{border:1px solid #fff}QTabBar::tab{background:#050505;color:#fff;border:1px solid #fff;padding:6px 16px}QTabBar::tab:selected{background:#fff;color:#000;font-weight:bold}")
        main = QVBoxLayout(self); self.tabs = QTabWidget(); main.addWidget(self.tabs)
        tab_code = QWidget(); tc_lay = QVBoxLayout(tab_code); cols = QHBoxLayout(); left, right = QVBoxLayout(), QVBoxLayout()
        top_left_bar = QHBoxLayout()
        b_exe = QPushButton("Скомпилировать в .EXE")
        b_exe.setStyleSheet("background:#2563eb;color:#ffffff;font-weight:bold;padding:5px 12px")
        b_exe.clicked.connect(self.build_game_exe)
        top_left_bar.addWidget(b_exe)
        top_left_bar.addWidget(QLabel("1. КОД PEKAP:"))
        from PySide6.QtWidgets import QComboBox
        self.nav_combo = QComboBox()
        self.nav_combo.setMinimumWidth(230)
        self.nav_combo.setStyleSheet("background:#0a0a0a;color:#38bdf8;border:1px solid #38bdf8;padding:4px 8px;font-weight:bold")
        self.nav_combo.activated.connect(self._jump_to_nav_item)
        self.code_find_in = QLineEdit()
        self.code_find_in.setPlaceholderText("Найти в коде...")
        self.code_find_in.setMaximumWidth(155)
        self.code_find_in.returnPressed.connect(self._find_in_code)
        top_left_bar.addWidget(self.nav_combo)
        top_left_bar.addWidget(self.code_find_in)
        left.addLayout(top_left_bar);         self.code_box = QTextEdit(); self.code_box.setLineWrapMode(QTextEdit.NoWrap); self.code_box.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        left.addWidget(self.code_box)
        self._code_font_sz = 13
        self._orig_code_wheel = self.code_box.wheelEvent
        def _code_zoom_wheel(ev):
            if ev.modifiers() & Qt.ControlModifier:
                delta = 1 if ev.angleDelta().y() > 0 else -1
                self._code_font_sz = max(7, min(32, self._code_font_sz + delta))
                self.code_box.setStyleSheet(f"background:#050505;color:#fff;border:1px solid #fff;padding:6px;font-family:Consolas,monospace;font-size:{self._code_font_sz}px")
                ev.accept(); return
            self._orig_code_wheel(ev)
        self.code_box.wheelEvent = _code_zoom_wheel
        def _pad_1000_lines():
            txt_cur = self.code_box.toPlainText()
            tail_nl = len(txt_cur) - len(txt_cur.rstrip("\n"))
            if tail_nl < 800:
                sb = self.code_box.verticalScrollBar()
                v_save = sb.value()
                pos_save = self.code_box.textCursor().position()
                self.code_box.blockSignals(True)
                self.code_box.setPlainText(txt_cur.rstrip("\n") + "\n" * 1000)
                tc = self.code_box.textCursor()
                tc.setPosition(min(pos_save, len(self.code_box.toPlainText())))
                self.code_box.setTextCursor(tc)
                sb.setValue(v_save)
                self.code_box.blockSignals(False)
        _pad_1000_lines()
        self._highlighter = PekapSyntaxHighlighter(self.code_box.document(), self)
        self._ghost_suffix = ""
        self._orig_code_paint = self.code_box.paintEvent
        def _code_ghost_paint(ev):
            self._orig_code_paint(ev)
            suf = getattr(self, "_ghost_suffix", "")
            if suf and self.code_box.hasFocus():
                cr = self.code_box.cursorRect()
                gp = QPainter(self.code_box.viewport())
                gp.setFont(self.code_box.font())
                gp.setPen(QColor("#6b7280"))
                gp.drawText(cr.right() + 2, cr.bottom() - 3, suf)
                gp.end()
        self.code_box.paintEvent = _code_ghost_paint
        self.report_lbl = QLabel("ОТЧЁТ ПОНИМАЕМОСТИ: нажми на строку кода..."); self.report_lbl.setWordWrap(True); left.addWidget(self.report_lbl)
        nb_bar = QHBoxLayout()
        nb_lbl = QLabel("МИНИ-БЛОКНОТ СТРОКИ (виден целиком):")
        nb_lbl.setStyleSheet("color:#38bdf8;font-weight:bold")
        b_nb_pull = QPushButton("Взять строку из кода")
        b_nb_copy = QPushButton("Скопировать в 1 строку")
        b_nb_ins = QPushButton("Заменить строку в коде")
        b_nb_copy.setStyleSheet("background:#2563eb;color:#ffffff;font-weight:bold;padding:4px 8px")
        b_nb_ins.setStyleSheet("background:#16a34a;color:#ffffff;font-weight:bold;padding:4px 8px")
        nb_bar.addWidget(nb_lbl); nb_bar.addStretch(1); nb_bar.addWidget(b_nb_pull); nb_bar.addWidget(b_nb_copy); nb_bar.addWidget(b_nb_ins)
        left.addLayout(nb_bar)
        self.mini_pad = QTextEdit()
        self.mini_pad.setMaximumHeight(95)
        self.mini_pad.setLineWrapMode(QTextEdit.WidgetWidth)
        self.mini_pad.setPlaceholderText("Пиши длинную команду здесь (можно столбиком с новой строки) -> нажми «Скопировать в 1 строку» или «Заменить строку в коде»!")
        self._mini_hl = PekapSyntaxHighlighter(self.mini_pad.document(), self)
        left.addWidget(self.mini_pad)
        def _nb_pull_line():
            tc_m = self.code_box.textCursor()
            txt_m = tc_m.selectedText().replace("\u2029", "\n") if tc_m.hasSelection() else tc_m.block().text()
            self.mini_pad.setPlainText(txt_m.strip())
        self._orig_mini_kp = self.mini_pad.keyPressEvent
        def _mini_kp(ev):
            if ev.key() == Qt.Key_F1 or ev.nativeScanCode() == 59:
                tc_s = self.mini_pad.textCursor()
                tc_s.insertText("\n════════════════════════════════════════\n")
                self.mini_pad.setTextCursor(tc_s)
                ev.accept(); return
            self._orig_mini_kp(ev)
        self.mini_pad.keyPressEvent = _mini_kp
        def _nb_one_line():
            full_t = self.mini_pad.toPlainText()
            cur_pos = self.mini_pad.textCursor().position()
            sep = "════════════════════════════════════════"
            if sep in full_t:
                before_c = full_t[:cur_pos]
                after_c = full_t[cur_pos:]
                st_idx = before_c.rfind(sep)
                st_idx = 0 if st_idx == -1 else st_idx + len(sep)
                en_idx = after_c.find(sep)
                en_idx = len(full_t) if en_idx == -1 else cur_pos + en_idx
                part_t = full_t[st_idx:en_idx]
            else:
                part_t = full_t
            lines_m = [l.strip() for l in part_t.splitlines() if l.strip() and sep not in l]
            return " ".join(lines_m)
        def _nb_copy_one():
            one_s = _nb_one_line()
            if one_s:
                QApplication.clipboard().setText(one_s)
                self.report_lbl.setText(f"Скопировано в 1 строку: {one_s[:90]}...")
        def _nb_replace_in_code():
            one_s = _nb_one_line()
            if not one_s: return
            tc_c = self.code_box.textCursor()
            if not tc_c.hasSelection():
                blk_c = tc_c.block()
                tc_c.setPosition(blk_c.position())
                tc_c.setPosition(blk_c.position() + len(blk_c.text()), tc_c.MoveMode.KeepAnchor)
            tc_c.insertText(one_s)
            self.code_box.setTextCursor(tc_c)
            self.save_all()
            self.report_lbl.setText("Готово! Строка склеена в 1 линию и вставлена в основной код!")
        b_nb_pull.clicked.connect(_nb_pull_line)
        b_nb_copy.clicked.connect(_nb_copy_one)
        b_nb_ins.clicked.connect(_nb_replace_in_code)
        right.addWidget(QLabel("2. СЛОВАРЬ И ПРАВИЛА:"))
        bar = QHBoxLayout(); self.search_box = QLineEdit(); self.search_box.setPlaceholderText("Поиск...")
        b_add = QPushButton("+ Правило"); b_del = QPushButton("- Удалить"); b_json = QPushButton("Весь словарь")
        bar.addWidget(self.search_box, 2); bar.addWidget(b_add); bar.addWidget(b_del); bar.addWidget(b_json); right.addLayout(bar)
        self.dict_box = QTextEdit(); right.addWidget(self.dict_box); cols.addLayout(left, 3); cols.addLayout(right, 2); tc_lay.addLayout(cols)
        self.tabs.addTab(tab_code, "Код и Словарь")
        tab_links = QWidget(); tl_lay = QVBoxLayout(tab_links); top_bar = QHBoxLayout()
        self.link_input = QLineEdit(); self.link_input.setPlaceholderText("Вставь строку кода и нажми Enter...")
        b_new_act = QPushButton("+ Действие снизу")
        b_save_lnk = QPushButton("Сохранить правило"); b_ins_code = QPushButton("Вставить в код")
        b_sq = QPushButton("+ Квадратик"); b_grp = QPushButton("Сгруппировать команду"); b_ungrp = QPushButton("Разгруппировать"); b_grp.setCheckable(True); self.b_grp = b_grp; b_safe = QPushButton("Сейф / Откат"); b_zip = QPushButton("ZIP для Netlify (на стол)"); b_imp = QPushButton("Влить .JSON с сайта")
        top_bar.addWidget(self.link_input, 3); top_bar.addWidget(b_new_act)
        self.sky_search = QLineEdit(); self.sky_search.setPlaceholderText("Найти на карте..."); top_bar.addWidget(self.sky_search, 1); top_bar.addWidget(b_sq); top_bar.addWidget(b_grp); top_bar.addWidget(b_ungrp)
        tl_lay.addLayout(top_bar)
        tl_lay.addWidget(QLabel("Колёсико: зум | ЛКМ: двигать | Ctrl+ЛКМ по нижнему блоку: изменить текст | 2xЛКМ: оранжевая нить | Ctrl+Z: отмена | P: база"))
        self.linker = ThreadLinker(self.on_thread_linked, self.save_all); sky_split = QHBoxLayout(); base_col = QVBoxLayout()
        base_bar = QHBoxLayout(); base_bar.addWidget(QLabel("КОРОБКА СВЯЗЕЙ:")); b_copy_db = QPushButton("Только новое"); b_all_txt = QPushButton("Всё в TXT"); base_bar.addWidget(b_copy_db); base_bar.addWidget(b_all_txt); base_col.addLayout(base_bar)
        self.links_db_box = QTextEdit(); self.links_db_box.setReadOnly(True); self.links_db_box.setMaximumWidth(330); base_col.addWidget(self.links_db_box)
        self.base_panel = QWidget(); self.base_panel.setLayout(base_col); self.base_panel.setVisible(False)
        sky_split.addWidget(self.base_panel, 1); sky_split.addWidget(self.linker, 3); tl_lay.addLayout(sky_split, 1)
        self.tabs.addTab(tab_links, "Связи ниточками")
        tab_ai = QWidget(); ai_lay = QVBoxLayout(tab_ai)
        ai_top = QHBoxLayout()
        b_ai_test = QPushButton("Протестировать мой код"); b_ai_gen = QPushButton("Написать код на PEKAP"); b_ai_ins = QPushButton("Вставить в код"); b_ai_clr = QPushButton("Очистить чат")
        ai_top.addWidget(b_ai_test); ai_top.addWidget(b_ai_gen); ai_top.addWidget(b_ai_ins); ai_top.addWidget(b_ai_clr); ai_lay.addLayout(ai_top)
        self.ai_chat = QTextEdit(); self.ai_chat.setReadOnly(True); ai_lay.addWidget(self.ai_chat)
        ai_bot = QHBoxLayout(); self.ai_in = QLineEdit(); self.ai_in.setPlaceholderText("Спроси ИИ-напарника (RTX 3060)...")
        b_ai_send = QPushButton("Отправить ИИ"); ai_bot.addWidget(self.ai_in, 1); ai_bot.addWidget(b_ai_send); ai_lay.addLayout(ai_bot)
        self.tabs.addTab(tab_ai, "ИИ-Напарник")
        self._last_ai_ans = ""
        b_ai_send.clicked.connect(lambda: self.ask_local_ai())
        self.ai_in.returnPressed.connect(lambda: self.ask_local_ai())
        b_ai_test.clicked.connect(lambda: self.ask_local_ai("Протестируй мой текущий код на языке PEKAP по моим правилам: разбери каждую строку, скажи что сработает, где ошибки и дай 3 совета."))
        b_ai_gen.clicked.connect(lambda: self.ask_local_ai("Напиши НОВЫЙ игровой сценарий на PEKAP. СТРОГИЙ ФОРМАТ ОТВЕТА: 1) Сначала выведи ВЕСЬ готовый цельный код ОДНИМ чистым блоком ```pekap ... ``` без нумерации строк и без комментариев внутри (используй строго Ped TikBis 60 [X Y], dipaut с маленькой буквы, Ped Chel, pska -...- top top, Dip tusa и Dip Dekped tusa). 2) ПОСЛЕ блока кода кратко распиши по пунктам каждую строку."))
        b_ai_ins.clicked.connect(self.insert_clean_ai_code); b_ai_clr.clicked.connect(lambda: (self.ai_chat.clear(), self.save_all()))
        tab_safe = QWidget(); sf_lay = QVBoxLayout(tab_safe)
        sf_lay.addWidget(QLabel("УПРАВЛЕНИЕ СОХРАНЕНИЯМИ, ОТКАТАМИ И ПЕРЕНОСОМ НА САЙТ:"))
        sf_row1 = QHBoxLayout(); sf_row1.addWidget(b_safe); sf_row1.addWidget(b_zip); sf_row1.addWidget(b_imp); sf_lay.addLayout(sf_row1)
        sf_row2 = QHBoxLayout(); sf_row2.addWidget(b_save_lnk); sf_row2.addWidget(b_ins_code); sf_lay.addLayout(sf_row2)
        sf_lay.addWidget(QLabel("ПАСПОРТ ЯЗЫКА PEKAP (ВСЕ ЗАКОНЫ СИНТАКСИСА + БАЗА ДЛЯ ЛЮБОГО БОТА):"))
        self.spec_box = QTextEdit(); self.spec_box.setReadOnly(True); self.spec_box.setPlainText(self.build_pekap_spec())
        sf_lay.addWidget(self.spec_box, 1)
        b_copy_spec = QPushButton("Скопировать Паспорт PEKAP для ИИ / Бота")
        b_copy_spec.clicked.connect(self.copy_pekap_spec)
        sf_lay.addWidget(b_copy_spec)
        b_push_gh = QPushButton("Обновить Ключ на GitHub (Viktro777/Pekap)")
        b_push_gh.setStyleSheet("background:#16a34a;color:#ffffff;font-weight:bold;padding:8px")
        b_push_gh.clicked.connect(self.push_ai_key_to_github)
        sf_lay.addWidget(b_push_gh)
        self.gh_status_lbl = QLabel("Статус GitHub: готов к отправке")
        self.gh_status_lbl.setWordWrap(True)
        self.gh_status_lbl.setStyleSheet("color:#38bdf8;font-weight:bold;padding:4px")
        sf_lay.addWidget(self.gh_status_lbl)
        sf_lay.addStretch(1)
        self.tabs.addTab(tab_safe, "Сейф и Перенос")
        tab_lib = QWidget(); lib_lay = QVBoxLayout(tab_lib)
        lib_lay.addWidget(QLabel("КАТАЛОГ ВСЕХ ВОЗМОЖНОСТЕЙ ДВИЖКА НА РУССКОМ (ПОИСК + ПРИВЯЗКА К СВОЕМУ СЛОВУ):"))
        self.lib_search = QLineEdit(); self.lib_search.setPlaceholderText("Поиск на русском: звук, алхимия, соединить, мышь, столкновение, удалить, счёт, таймер...")
        lib_lay.addWidget(self.lib_search)
        from PySide6.QtWidgets import QListWidget
        self.lib_list = QListWidget()
        lib_lay.addWidget(self.lib_list, 1)
        lib_row = QHBoxLayout()
        self.lib_word_in = QLineEdit(); self.lib_word_in.setPlaceholderText("Впиши СВОЁ слово PEKAP (например: Zvon или Slit)...")
        b_bind_word = QPushButton("Привязать к моему слову")
        b_lib_ai = QPushButton("Проверить с ИИ (RTX 3060)")
        lib_row.addWidget(self.lib_word_in, 2); lib_row.addWidget(b_bind_word, 1); lib_row.addWidget(b_lib_ai, 1)
        lib_lay.addLayout(lib_row)
        self.lib_ai_status = QLabel("ИИ-Напарник (RTX 3060): готов проверить твою связку и показать пример кода.")
        self.lib_ai_status.setWordWrap(True)
        lib_lay.addWidget(self.lib_ai_status)
        self.tabs.addTab(tab_lib, "Библиотека движка")
        tab_voy = QWidget(); voy_lay = QVBoxLayout(tab_voy)
        voy_lay.addWidget(QLabel("КОСМИЧЕСКОЕ ПУТЕШЕСТВИЕ PEKAP — СУБМАРИНА, ЭХОЛОКАТОР И МАСТЕРСКАЯ БОЛЬШИХ РУК"))
        voy_lay.addWidget(QLabel("1. Нажми «НАЧАТЬ ПУТЕШЕСТВИЕ», чтобы появиться на большой чёрно-белой космической субмарине.\n2. Следи за красной точкой эхолокатора и индикатором глубины (R — всплыть выше, C — опуститься ниже).\n3. Подлети сверху к квадратику слова, открой нижний шлюз клавишей [E] и забери его на борт.\n4. Вернись на Базу Больших Рук (0, 0, глубина 0) и нажми [F] (или кнопку ниже), чтобы открыть Верстак Поглощения!"))
        voy_btns = QHBoxLayout()
        b_start_voy = QPushButton("НАЧАТЬ ПУТЕШЕСТВИЕ")
        b_open_wb = QPushButton("Открыть Мастерскую / Верстак на Базе")
        voy_btns.addWidget(b_start_voy); voy_btns.addWidget(b_open_wb)
        voy_lay.addLayout(voy_btns)
        voy_lay.addStretch(1)
        self.tabs.addTab(tab_voy, "Путешествие")
        self._base_loot = []
        b_start_voy.clicked.connect(self.start_voyage)
        b_open_wb.clicked.connect(lambda: self.open_workbench(self._base_loot))



        self.engine_catalog = [
            ("Воспроизвести звук (файл .wav / .mp3 или сигнал)", "{word} {file} = воспроизвести звук {file}"),
            ("Соединить два объекта при касании (Алхимия: A + B -> C)", "{word} {a} + {b} -> {c} = алхимия: при соединении {a} и {b} создать {c}"),
            ("Разрешить перетаскивать объект мышкой по экрану", "{word} {target} = разрешить перетаскивать {target} мышкой"),
            ("Создать новый объект / карточку элемента", "{word} {name} [{x} {y}] = создать объект {name} в координатах [{x} {y}]"),
            ("Удалить объект с экрана", "{word} {target} = удалить объект {target}"),
            ("При столкновении двух объектов выполнить действие", "{word} {a} * {b} -> {act} = столкновение {a} и {b}"),
            ("Изменить счёт / очки / переменную (+ или -)", "{word} {var} {val} = изменить значение {var} на {val}"),
            ("Показать текст / надпись на экране", "{word} \"{text}\" [{x} {y}] = вывести текст \"{text}\" в [{x} {y}]"),
            ("Запустить таймер (прямой до N или обратный N-)", "{word} {sec} [{x} {y}] = таймер на {sec} сек в [{x} {y}]"),
            ("Тряска игрового мира", "{word} {power} ({sec}) = тряска мира мощностью {power} на ({sec}) сек"),
            ("Тряска самого окна Windows (Dekped)", "{word} Dekped {power} ({sec}) = тряска окна Windows мощностью {power} на ({sec}) сек"),
            ("Телепортировать / переместить объект в [X Y]", "{word} {target} [{x} {y}] = переместить {target} в [{x} {y}]"),
            ("Изменить размер и наклон объекта (ip, an, dt)", "{word} {target} ip {w} an {h} dt {deg} = размер и угол {target}"),
            ("Включить гравитацию (падение вниз) для объекта", "{word} {target} = включить гравитацию для {target}"),
            ("Выключить гравитацию (зависание в воздухе) для объекта", "{word} {target} = отключить гравитацию для {target}"),
            ("Сменить цвет фона мира (чёрный / белый)", "{word} {color} = сменить фон мира на {color}"),
            ("Клонировать / размножить объект N раз", "{word} {target} {count} = создать {count} копий {target}"),
            ("Пауза внутри цепочки команд (секунд)", "{word} ({sec}) = пауза ({sec}) секунд между действиями"),
            ("Запуск команды через N секунд от старта игры", "{word} ({sec}) {cmd} = выполнить {cmd} через ({sec}) сек от старта"),
            ("Условие: если произошло событие, выполнить реакцию", "{word} -{event}- top top {act} = реакция на событие {event}")
        ]
        def fill_lib(q=""):
            self.lib_list.clear()
            ql = q.strip().lower()
            for title, tmpl in self.engine_catalog:
                if not ql or ql in title.lower() or ql in tmpl.lower():
                    self.lib_list.addItem(f"{title}   |   Шаблон: {tmpl}")
        fill_lib()
        self.lib_search.textChanged.connect(fill_lib)
        b_bind_word.clicked.connect(self.bind_catalog_word); b_lib_ai.clicked.connect(self.check_lib_with_ai)


        btn = QPushButton("ЗАПУСТИТЬ МИР PEKAP"); btn.clicked.connect(self.launch); main.addWidget(btn)
        self._full_dict = "\n".join(f"{p} = {d}" for p, d in DEFAULT_RULES)
        if os.path.exists(SAVE_STATE):
            try:
                with open(SAVE_STATE, "r", encoding="utf-8") as f: data = json.load(f)
                self.code_box.setPlainText(data.get("code", ""))
                if data.get("rules_dict"): self._full_dict = re.sub(r"\bprepek\b", "Pektin", data["rules_dict"], flags=re.I)
                if "link_text" in data: self.link_input.setText(data["link_text"])
                if data.get("top_nodes"): self.linker.top_nodes = data["top_nodes"]
                if data.get("bot_nodes"): self.linker.bot_nodes = data["bot_nodes"]
                if data.get("links"): self.linker.links = [tuple(x) for x in data["links"]]
                if data.get("seq_links"): self.linker.seq_links = [tuple(x) for x in data["seq_links"]]
                if data.get("groups"): self.linker.groups = data["groups"]
                if data.get("word_memory"): self.linker.word_memory = data["word_memory"];
                if "zoom" in data: self.linker.zoom = float(data["zoom"])
                if "pan" in data and len(data["pan"]) == 2: self.linker.pan = QPointF(float(data["pan"][0]), float(data["pan"][1]))
                self.linker.blue_links = [tuple(x) for x in data.get("blue_links", [])]; self.linker.photo_links = data.get("photo_links", {}); self.linker.custom_sprites = data.get("custom_sprites", {}); self.ai_chat.setPlainText(data.get("ai_chat", ""))
                self.linker.update(); self.refresh_links_db()
            except Exception: pass
        self.dict_box.setPlainText(self._full_dict)
        _pad_1000_lines()
        self._refresh_code_nav()
        self.link_input.returnPressed.connect(lambda: (self.linker.set_code_line(self.link_input.text()), self.save_all()))
        b_new_act.clicked.connect(self.add_linker_target); b_save_lnk.clicked.connect(lambda: (self.save_all(), self.tabs.setCurrentIndex(0)))
        b_ins_code.clicked.connect(lambda: (self.code_box.append(self.link_input.text().strip()), self.tabs.setCurrentIndex(0)) if self.link_input.text().strip() else None)
        self.sky_search.textChanged.connect(self.fly_to_node); self.sky_search.returnPressed.connect(self.fly_to_node)
        b_sq.clicked.connect(self.add_square_word); b_grp.clicked.connect(self.group_selected_nodes); b_copy_db.clicked.connect(self.export_links_txt); b_all_txt.clicked.connect(self.export_all_txt); b_safe.clicked.connect(self.open_vault_dialog); b_zip.clicked.connect(self.make_site_zip); b_imp.clicked.connect(self.import_site_json)
        b_add.clicked.connect(self.add_rule); b_del.clicked.connect(self.del_rule); b_json.clicked.connect(self.load_full_json)
        self.search_box.textChanged.connect(self.on_search); self.code_box.textChanged.connect(self.on_code_change)
        self.code_box.cursorPositionChanged.connect(self.update_report); self.code_box.mouseDoubleClickEvent = self._code_word_click
        self._orig_code_kp = self.code_box.keyPressEvent
        def _find_ghost_completion():
            cur = self.code_box.textCursor()
            before = cur.block().text()[:cur.positionInBlock()]
            after = cur.block().text()[cur.positionInBlock():]
            if after and after[0].isalnum():
                return ""
            m_w = re.search(r"([A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]{1,})$", before)
            if not m_w:
                return ""
            pref = m_w.group(1)
            pref_l = pref.lower()
            candidates = [
                "Pedmir", "Ped", "Pid", "Dip", "Psianuna", "Kojacha", "Chel", "ChelHP", "Pekstand", "Pekbatch",
                "bis", "pkoaf", "TikBis", "print", "pska", "top top", "varysh", "Seksha",
                "dipaut", "Hamal", "Vamz", "sPektr", "zogl", "nezogl", "Dipant", "Paslop",
                "Bomkl", "Pektin", "prepek(", "perdia", "vpekrid", "prisel", "pekjump",
                "prizem", "Dipma", "Drak", "lofa", "magpedy", "kripek", "kriped:",
                "Kropid", "Grand", "koja", "kapa", "ridstof", "popit", "tusa", "Dekped"
            ]
            for pat, _ in self.get_rules():
                for w in re.findall(r"[A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*", pat):
                    if w not in candidates: candidates.append(w)
            for w in getattr(self.linker, "word_memory", {}).keys():
                if w not in candidates: candidates.append(w)
            for cand in candidates:
                if cand.lower().startswith(pref_l) and cand.lower() != pref_l:
                    return cand[len(pref):]
            return ""

        def _pekap_code_kp(ev):
            cur = self.code_box.textCursor()
            if ev.key() == Qt.Key_Tab and getattr(self, "_ghost_suffix", ""):
                cur.insertText(self._ghost_suffix)
                self._ghost_suffix = ""
                self.code_box.viewport().update()
                ev.accept(); return
            before = cur.block().text()[:cur.positionInBlock()]
            if re.search(r"\bprepek\s*\($", before, re.I) and ev.key() != Qt.Key_Backspace:
                k_name = _pekap_key_name(ev.key())
                if k_name:
                    cur.insertText(f"{k_name})")
                    self._ghost_suffix = ""
                    return
            self._orig_code_kp(ev)
            if ev.key() == Qt.Key_Space:
                _c_ps = self.code_box.textCursor()
                _b_ps = _c_ps.block().text()[:_c_ps.positionInBlock()]
                if re.match(r"^\s*Psianuna\s+$", _b_ps, re.I):
                    _ph = "Назвите свою комнату"
                    _c_ps.insertText(f"({_ph})\n")
                    _c_ps.movePosition(_c_ps.MoveOperation.Up, _c_ps.MoveMode.MoveAnchor, 1)
                    _c_ps.movePosition(_c_ps.MoveOperation.EndOfLine)
                    _c_ps.movePosition(_c_ps.MoveOperation.Left, _c_ps.MoveMode.MoveAnchor, 1)
                    _c_ps.movePosition(_c_ps.MoveOperation.Left, _c_ps.MoveMode.KeepAnchor, len(_ph))
                    self.code_box.setTextCursor(_c_ps)
                    self._ghost_suffix = ""
                    return
            if ev.key() not in (Qt.Key_Backspace, Qt.Key_Delete, Qt.Key_Left, Qt.Key_Right, Qt.Key_Up, Qt.Key_Down):
                cur2 = self.code_box.textCursor()
                bn = cur2.blockNumber()
                doc = self.code_box.document()
                blk = doc.findBlockByNumber(bn)
                txt = blk.text()
                m_obj = re.match(r"^(\s*Ped\s+(pekstand|pekbatch|bis))(?!/)\b(.*)$", txt, re.I)
                if False and m_obj:
                    kw = m_obj.group(2).lower()
                    prev_idxs = [idx_l for idx_l in range(bn) if re.match(rf"^\s*Ped\s+{kw}(?:/\d+)?\b", doc.findBlockByNumber(idx_l).text(), re.I)]
                    for num_i, idx_p in enumerate(prev_idxs, start=1):
                        b_prev = doc.findBlockByNumber(idx_p)
                        t_prev = b_prev.text()
                        if re.match(rf"^\s*Ped\s+{kw}(?!/)\b", t_prev, re.I):
                            t_new_p = re.sub(rf"^(\s*Ped\s+{kw})\b", rf"\1/{num_i}", t_prev, count=1, flags=re.I)
                            tc_p = self.code_box.textCursor()
                            tc_p.setPosition(b_prev.position())
                            tc_p.setPosition(b_prev.position() + len(t_prev), tc_p.MoveMode.KeepAnchor)
                            tc_p.insertText(t_new_p)
                    blk = doc.findBlockByNumber(bn)
                    txt = blk.text()
                    m_obj = re.match(r"^(\s*Ped\s+(pekstand|pekbatch|bis))(?!/)\b(.*)$", txt, re.I)
                    if m_obj:
                        pos_save = self.code_box.textCursor().position()
                        ins_pos = blk.position() + len(m_obj.group(1))
                        tc = self.code_box.textCursor()
                        tc.setPosition(ins_pos)
                        tag_s = f"/{len(prev_idxs) + 1}"
                        tc.insertText(tag_s)
                        if ev.key() not in (Qt.Key_Return, Qt.Key_Enter):
                            tc.setPosition(pos_save + len(tag_s))
                            self.code_box.setTextCursor(tc)
            self._ghost_suffix = _find_ghost_completion()
            self.code_box.viewport().update()
        self.code_box.keyPressEvent = _pekap_code_kp
        self._orig_code_mp = self.code_box.mousePressEvent
        def _pekap_code_mp(ev):
            cur = self.code_box.textCursor()
            before = cur.block().text()[:cur.positionInBlock()]
            if re.search(r"\bprepek\s*\($", before, re.I):
                m_map = {Qt.LeftButton: "LMB", Qt.RightButton: "RMB", Qt.MiddleButton: "MMB"}
                m_nm = m_map.get(ev.button())
                if m_nm:
                    cur.insertText(f"{m_nm})")
                    return
            self._orig_code_mp(ev)
        self.code_box.mousePressEvent = _pekap_code_mp


        self.dict_box.textChanged.connect(self.on_dict_edit); self.dict_box.mouseDoubleClickEvent = self._dict_dbl_click
        self._gh_poll_t = QTimer(self)
        self._gh_poll_t.timeout.connect(lambda: (self._on_gh_push_done(self._pending_gh_msg), setattr(self, "_pending_gh_msg", None)) if getattr(self, "_pending_gh_msg", None) else None)
        self._gh_poll_t.start(200)

    def _code_word_click(self, e):
        QTextEdit.mouseDoubleClickEvent(self.code_box, e); w = self.code_box.textCursor().selectedText().strip()
        if w:
            wp = QPointF(self.linker.mouse_world); self.linker.top_nodes.append({"text": w, "x": wp.x() - 40.0, "y": wp.y() - 17.0})
            self.linker.update(); self.refresh_links_db(); self.save_all()

    def _dict_dbl_click(self, e):
        cur = self.code_box.textCursor(); w = self.dict_box.textCursor().block().text().split("=")[0].strip()
        cur.insertText(w if cur.hasSelection() else w + " "); self.code_box.setFocus()

    def fly_to_node(self, txt=None):
        q = self.sky_search.text().strip()
        if not q: return
        exact, similar = [], []
        for kind, lst in (("top", self.linker.top_nodes), ("bot", self.linker.bot_nodes)):
            for idx, n in enumerate(lst):
                t = n["text"].strip()
                is_exact = (t == q) if q in ("Ped", "Pid", "Dip") else (t.lower() == q.lower() and t not in ("Ped", "Pid", "Dip"))
                if is_exact: exact.append((kind, idx, n))
                elif q.lower() in t.lower(): similar.append((kind, idx, n))
        hits = exact if exact else similar
        if not hits: return
        self.linker.multi_sel = [(k, i) for k, i, _ in hits]; self.linker.sel_node = (hits[0][0], hits[0][1]) if len(hits) == 1 else None
        xs = [n["x"] for _, _, n in hits]; ys = [n["y"] for _, _, n in hits]
        min_x, max_x = min(xs), max(xs) + 110.0; min_y, max_y = min(ys), max(ys) + 45.0
        ax, ay = (min_x + max_x) / 2.0, (min_y + max_y) / 2.0
        if len(hits) == 1: self.linker.zoom = 1.15
        else:
            zx = (self.linker.width() * 0.78) / max(120.0, max_x - min_x); zy = (self.linker.height() * 0.78) / max(80.0, max_y - min_y)
            self.linker.zoom = max(0.08, min(1.15, min(zx, zy)))
        cx, cy = self.linker.width() / 2.0, self.linker.height() / 2.0
        self.linker.pan = QPointF(cx - ax * self.linker.zoom, cy - ay * self.linker.zoom); self.linker.update(); self.save_all()

    def group_selected_nodes(self):
        if self.b_grp.isChecked():
            self.linker.group_mode = True; self.linker.multi_sel = []; self.b_grp.setText("● Выделяй рамкой (Готово)")
            self.b_grp.setStyleSheet("background:#000;color:#fff;border:2px solid #fff;font-weight:bold;padding:6px 10px"); self.linker.update(); return
        self.linker.group_mode = False; self.b_grp.setText("Сгруппировать команду")
        self.b_grp.setStyleSheet("background:#fff;color:#000;font-weight:bold;padding:6px 10px;border:none")
        ms = self.linker.multi_sel
        if not ms: self.linker.update(); return
        name, ok = QInputDialog.getText(self, "Сгруппировать команду", "Название этой полноценной команды:")
        if ok and name.strip():
            tops = [i for k, i in ms if k == "top"]; bots = [j for k, j in ms if k == "bot"]
            sub_g = [gi for gi, g in enumerate(self.linker.groups) if any(x in tops for x in g["top"])]
            self.linker.groups.append({"name": name.strip(), "top": tops, "bot": bots, "sub_groups": sub_g})
            w_list = [self.linker.top_nodes[i]["text"] for i in tops if i < len(self.linker.top_nodes)]
            if w_list:
                pat_g = " ".join("[{x} {y}]" if w.startswith("[") else ("H{hp}P" if re.match(r"^H\d+P$", w, re.I) else w) for w in w_list)
                self._full_dict = (self._full_dict + f"\n{pat_g} = {name.strip()}").strip(); self.dict_box.setPlainText(self._full_dict)
        self.linker.multi_sel = []; self.linker.update(); self.save_all()

    def add_square_word(self):
        d = QDialog(self); d.setWindowTitle("+ Квадратик"); d.setModal(False); d.resize(380, 130)
        l = QVBoxLayout(d); l.addWidget(QLabel("Напиши слово или [X Y]:")); inp = QLineEdit(); ok_b = QPushButton("Создать"); l.addWidget(inp); l.addWidget(ok_b)
        def do_ok():
            w = inp.text().strip()
            if w:
                wp = QPointF(self.linker.mouse_world); self.linker.top_nodes.append({"text": w, "x": wp.x() - 40.0, "y": wp.y() - 17.0})
                self.linker.update(); self.refresh_links_db(); self.save_all()
            d.close()
        ok_b.clicked.connect(do_ok); d.show(); self._popup = d

    def add_linker_target(self):
        d = QDialog(self); d.setWindowTitle("+ Действие снизу"); d.setModal(False); d.resize(420, 140)
        l = QVBoxLayout(d); l.addWidget(QLabel("Напиши на русском или тег [SPAWN]/[MOVE]:")); inp = QLineEdit(); ok_b = QPushButton("Добавить"); l.addWidget(inp); l.addWidget(ok_b)
        def do_ok():
            if inp.text().strip(): self.linker.add_target(inp.text().strip())
            d.close()
        ok_b.clicked.connect(do_ok); d.show(); self._popup = d

    def on_thread_linked(self, top_nodes, links, bot_nodes): self.save_all(); self.update_report()
    def get_rules(self): return [[x.strip() for x in l.split("=", 1)] for l in self._full_dict.splitlines() if "=" in l and not l.strip().startswith("#")]

    def update_report(self):
        line = self.code_box.textCursor().block().text().strip()
        if line and not line.startswith("//"):
            if re.search(r",\s+", line) or re.search(r",(?!Ped\b|Pid\b|Dip\b|Pektin\b|Vamz\b|Seksha\b|Kropid\b|pska\b|Reped\b)", line):
                self.report_lbl.setText("ОТЧЁТ ПОНИМАЕМОСТИ:\nОШИБКА ЗАПЯТОЙ: запятую можно ставить только вплотную перед оператором (,Ped ,Pid ,Dip ,Pektin)!")
                return
            _pp_rep = list(re.finditer(r"\b(Ped|Pid)\b", line))
            if len(_pp_rep) > 1 and any(_m.start() == 0 or line[_m.start() - 1] != "," for _m in _pp_rep[1:]):
                self.report_lbl.setText("ОТЧЁТ ПОНИМАЕМОСТИ:\nОШИБКА ПОВТОРА: второй Ped или Pid в одной строке пишется только через запятую (,Ped или ,Pid)!")
                return
        if not line: self.report_lbl.setText("ОТЧЁТ ПОНИМАЕМОСТИ: пустая строка"); return
        dummy = PekapWorld("", self.get_rules()); full_desc, _ = dummy.match_user_rule(line)
        if full_desc: self.report_lbl.setText(f"ОТЧЁТ ПОНИМАЕМОСТИ:\nПОНЯЛ (ГРУППА): {full_desc}"); return
        parts = re.split(r"\b(?:dipaut|seksha)\s*\([^)]*\)|,", line, flags=re.I); notes = []
        for p in [x.strip() for x in parts if x.strip()]:
            m_ev = re.match(r"^pska\s+-(.+?)-(?=\s+(?:Seksha|top\s*top)\b)(?:\s+Seksha\s*\(\s*([^)]+)\s*\))?(?:\s+top\s*top)?\s+(.+)$", p, re.I)
            if m_ev:
                pv = re.split(r"\bvarysh\b", m_ev.group(3).strip(), maxsplit=1, flags=re.I)
                d1, _ = dummy.match_user_rule(m_ev.group(1).strip()); d2, _ = dummy.match_user_rule(pv[0].strip())
                if len(pv) > 1:
                    d3, _ = dummy.match_user_rule(pv[1].strip())
                    notes.append(f"Условие с ИНАЧЕ (pska ... top top ... varysh): если [{d1 or m_ev.group(1)}], ТО [{d2 or pv[0].strip()}], ИНАЧЕ (varysh) [{d3 or pv[1].strip()}]")
                else:
                    notes.append(f"Условие (pska -...- top top): если [{d1 or m_ev.group(1)}], ТО [{d2 or pv[0].strip()}]")
                continue
            if p.lower() == "tenbis":
                notes.append("ПОНЯЛ: режим игры Tenbis (ТенБис — настольный теннис руками)")
                continue
            if re.search(r"\brched\b", p, re.I):
                notes.append(f"ПОНЯЛ: включить шлейф RChed ({p})")
                continue
            if re.search(r"\bkrowa\b", p, re.I):
                notes.append(f"ПОНЯЛ: включить тень krowa ({p})")
                continue
            if re.search(r"\bspeklo\b", p, re.I) and "hamal" not in p.lower():
                notes.append(f"ПОНЯЛ: задать прозрачность Speklo ({p})")
                continue
            if re.match(r"^(?:Dip\s+)?Psianuna\b", p, re.I):
                notes.append(f"ПОНЯЛ: комната/сцена Psianuna ({p})")
                continue
            if re.search(r"\bKojacha\b", p, re.I):
                notes.append(f"ПОНЯЛ: кликабельная кнопка Kojacha ({p})")
                continue
            if re.match(r"^(?:Ped\s+)?RecPeK\b", p, re.I):
                notes.append("ПОНЯЛ: вывести PNG-картинку / прицел PecPek на экран")
                continue
            if re.match(r"^Ped\s+print\b", p, re.I):
                notes.append(f"ПОНЯЛ: вывести надпись на экран ({p})")
                continue
            if p.lower().startswith("pkoaf popit"):
                notes.append(f"ПОНЯЛ: переключать свет фонарика ({p})")
                continue
            if "kriped:" in p.lower():
                notes.append(f"ПОНЯЛ: назначить картинку для действия ({p.split(":")[0].strip()})")
                continue
            if re.match(r"^Pektin\s+\S+.*\bprepek\b", p, re.I):
                notes.append(f"ПОНЯЛ: назначить кнопки управления ({p})")
                continue
            if "magpedy" in p.lower():
                notes.append(f"ПОНЯЛ: сделать объект подбираемым ({p})")
                continue
            if "hamal" in p.lower():
                if not re.search(r"\bDip\b", p):
                    notes.append("ОШИБКА: перед Hamal обязателен глагол Dip!")
                    continue
                notes.append("ПОНЯЛ: плавная анимация Hamal (" + p + ")")
                continue
            if re.search(r"\bbomkl\b", p, re.I) and not p.lower().startswith("pska"):
                notes.append("ПОНЯЛ: задать скорость движения Bomkl (" + p + ")")
                continue
            if p.lower().startswith("vamz ") and "spektr" in p.lower():
                notes.append("ПОНЯЛ: задать цвет объекта (" + p + ")")
                continue
            if re.match(r"^(?:Kropid|Kropid)\b", p, re.I):
                notes.append(f"ПОНЯЛ: прикрепить конкретный предмет к руке ({p})")
                continue
            if "kripek" in p.lower() or "kriped" in p.lower():
                m_tg_r = re.search(r"\b((?:pekstand|pekbatch|bis)(?:/\d+)?)\b", p, re.I)
                lbl_k = m_tg_r.group(1) if m_tg_r else p.split()[0]
                notes.append(f"ПОНЯЛ: назначить картинку для {lbl_k}")
                continue
            if re.search(r"\blofa\b", p, re.I):
                notes.append(f"ПОНЯЛ: изменить здоровье lofa ({p})")
                continue
            if re.search(r"\bpekjump\b", p, re.I):
                if "prepek" in p.lower():
                    notes.append(f"ПОНЯЛ: назначить прыжок pekjump на клавишу ({p})")
                else:
                    notes.append(f"ПОНЯЛ: подбросить персонажа вверх ({p})")
                continue
            m_bs_r = re.match(r"^Ped\s+bis(?:/(\d+))?\b", p, re.I)
            if m_bs_r:
                ns_b = f" #{m_bs_r.group(1)}" if m_bs_r.group(1) else ""
                notes.append(f"ПОНЯЛ: создать шар bis{ns_b} (" + ("прозрачный" if "nezogl" in p.lower() else "твёрдый zogl") + (", упругий jbou" if "jbou" in p.lower() else "") + ")")
                continue
            m_pl_r = re.match(r"^Ped\s+(pekstand|pekbatch)(?:/(\d+))?(.*)$", p, re.I)
            if m_pl_r:
                num_s = f" #{m_pl_r.group(2)}" if m_pl_r.group(2) else ""
                kp = "горизонтальную платформу" if m_pl_r.group(1).lower() == "pekstand" else "вертикальную стенку"
                col_s = "прозрачную (nezogl)" if "nezogl" in p.lower() else "твёрдую (zogl)"
                notes.append(f"ПОНЯЛ: создать {col_s} {kp}{num_s}")
                continue
            p_clean = re.sub(r"\bchel_\d+\b", "chel", re.sub(r"\s*\bPaslop\s*[\{\(]?\s*-?[0-9]+\s*[\}\)]?", "", p, flags=re.I), flags=re.I)
            p_clean = re.sub(r"\s+Dipant(?:\s+[0-9.]+)?(?:\s+(?:ip|an|dt)\s+-?[0-9.]+)*|\s+Bomkl\s+[0-9.]+", "", p, flags=re.I).strip()
            desc, _ = dummy.match_user_rule(p_clean)
            if desc: notes.append(f"ПОНЯЛ: {desc}")
            elif "=" in p: notes.append(f"ПОНЯЛ: математика ({p})")
            else: notes.append(f"НЕ ПОНЯЛ: «{p}»")
        self.report_lbl.setText("ОТЧЁТ ПОНИМАЕМОСТИ:\n" + " -> ".join(notes))

    def _refresh_code_nav(self):
        if not hasattr(self, "nav_combo"): return
        cur_txt = self.nav_combo.currentText()
        self.nav_combo.blockSignals(True)
        self.nav_combo.clear()
        self.nav_combo.addItem("Разделы и комнаты...", -1)
        for idx_l, ln in enumerate(self.code_box.toPlainText().splitlines()):
            s = ln.strip()
            if s.startswith("//") and len(s) > 2:
                self.nav_combo.addItem(f"§ {s[2:].strip()[:36]}", idx_l)
            elif re.match(r"^Psianuna\s*\(", s, re.I):
                self.nav_combo.addItem(f"[Комната] {s[:34]}", idx_l)
        idx_keep = self.nav_combo.findText(cur_txt)
        if idx_keep >= 0: self.nav_combo.setCurrentIndex(idx_keep)
        self.nav_combo.blockSignals(False)

    def _jump_to_nav_item(self, idx):
        line_no = self.nav_combo.itemData(idx)
        if line_no is None or line_no < 0: return
        blk = self.code_box.document().findBlockByNumber(int(line_no))
        if blk.isValid():
            tc = self.code_box.textCursor()
            tc.setPosition(blk.position())
            self.code_box.setTextCursor(tc)
            self.code_box.centerCursor()
            self.code_box.setFocus()

    def _find_in_code(self):
        q = self.code_find_in.text().strip()
        if not q: return
        if not self.code_box.find(q):
            tc = self.code_box.textCursor()
            tc.movePosition(tc.MoveOperation.Start)
            self.code_box.setTextCursor(tc)
            self.code_box.find(q)
        self.code_box.setFocus()

    def on_code_change(self): self._refresh_code_nav(); self.save_all(); self.update_report()

    def refresh_links_db(self):
        if not hasattr(self, "links_db_box"): return
        boxes = {"СОЗДАНИЕ (Ped)": [], "ДЕЙСТВИЯ (Dip)": [], "УДАЛЕНИЕ (Pid)": [], "УСЛОВИЯ И ВРЕМЯ": [], "ГРУППЫ-КОМАНДЫ": [], "ПРОЧЕЕ": []}
        link_map = {ti: self.linker.bot_nodes[bi]["text"] for ti, bi in self.linker.links if bi < len(self.linker.bot_nodes)}
        seen_words = set()
        for idx, nd in enumerate(self.linker.top_nodes):
            w = nd["text"]; act = link_map.get(idx) or self.linker.lookup_mem(w)
            if not act or w in seen_words: continue
            seen_words.add(w); entry = f"{w} => {act}"
            if w == "Ped" or "созда" in act.lower(): boxes["СОЗДАНИЕ (Ped)"].append(entry)
            elif w == "Dip" or "действ" in act.lower(): boxes["ДЕЙСТВИЯ (Dip)"].append(entry)
            elif w == "Pid" or "удал" in act.lower(): boxes["УДАЛЕНИЕ (Pid)"].append(entry)
            elif w in ("pska", "Seksha", "dipaut", "top top") or w.startswith("-"): boxes["УСЛОВИЯ И ВРЕМЯ"].append(entry)
            else: boxes["ПРОЧЕЕ"].append(entry)
        for g in self.linker.groups:
            words = [self.linker.top_nodes[i]["text"] for i in g["top"] if i < len(self.linker.top_nodes)]
            boxes["ГРУППЫ-КОМАНДЫ"].append(f"[{g['name']}] :: {' '.join(words)}")
        out = []
        for bname, items in boxes.items():
            if items: out.append(f"=== КОРОБКА: {bname} ({len(items)}) ==="); out.extend(items)
        txt_out = "\n".join(out); self.links_db_box.setPlainText(txt_out)
        try:
            with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pekap_box_full.txt"), "w", encoding="utf-8") as tf: tf.write(txt_out)
        except Exception: pass

    def export_all_txt(self):
        self.refresh_links_db()
        txt = self.links_db_box.toPlainText()
        fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pekap_box_full.txt")
        with open(fp, "w", encoding="utf-8") as f: f.write(txt)
        QApplication.clipboard().setText(txt)
        self.report_lbl.setText("Вся база выгружена в pekap_box_full.txt и скопирована!")

    def export_links_txt(self):
        self.refresh_links_db(); base_dir = os.path.dirname(os.path.abspath(__file__))
        sent_f = os.path.join(base_dir, "pekap_sent_cache.json")
        sent = set(json.load(open(sent_f, encoding="utf-8"))) if os.path.exists(sent_f) else set()
        cur_lines = [l for l in self.links_db_box.toPlainText().splitlines() if l and not l.startswith("===")]
        new_only = [l for l in cur_lines if l not in sent]
        patch_txt = "\n".join(new_only) if new_only else "Новых слов с прошлого раза нет."
        with open(os.path.join(base_dir, "pekap_new_patch.txt"), "w", encoding="utf-8") as pf: pf.write(patch_txt)
        sent.update(new_only)
        with open(sent_f, "w", encoding="utf-8") as sf: json.dump(list(sent), sf, ensure_ascii=False, indent=2)
        QApplication.clipboard().setText(patch_txt); self.report_lbl.setText(f"Упаковано в pekap_new_patch.txt ({len(new_only)} новых записей)!")

    def make_site_zip(self):
        self.save_all()
        import zipfile, re
        desk = os.path.dirname(os.path.abspath(__file__))
        hf = os.path.join(desk, "pekap_studio.html")
        rf = os.path.join(desk, "pekap_studio.html")
        src = rf if os.path.exists(rf) else hf
        with open(src, "r", encoding="utf-8") as f: html_txt = f.read()
        state_obj = {
            "code": self.code_box.toPlainText(),
            "rules_dict": self._full_dict,
            "top_nodes": self.linker.top_nodes,
            "bot_nodes": self.linker.bot_nodes,
            "links": [list(x) for x in self.linker.links],
            "seq_links": [list(x) for x in self.linker.seq_links],
            "groups": self.linker.groups,
            "word_memory": self.linker.word_memory,
            "blue_links": getattr(self.linker, "blue_links", []),
            "custom_sprites": getattr(self.linker, "custom_sprites", {})
        }
        safe_j = json.dumps(state_obj, ensure_ascii=False).replace("</", "<\\/")
        html_txt = re.sub(r'<script id="pekap-init-json"[\s\S]*?</script>\s*', '', html_txt)
        html_txt = re.sub(r'<script>\s*\(function\(\)\{[\s\S]*?\}\)\(\);\s*</script>\s*', '', html_txt)
        html_txt = re.sub(r'const\s+embedded\s*=\s*\{[^\n]*\};', 'const embedded = ' + safe_j + ';', html_txt, count=1)
        html_txt = html_txt.replace("const raw = localStorage.getItem('pekap_studio_v3')", "const raw = JSON.stringify(embedded)")
        with open(hf, "w", encoding="utf-8") as f: f.write(html_txt)
        zf = os.path.join(desk, "pekap_site.zip")
        with zipfile.ZipFile(zf, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(hf, "index.html")
        self.report_lbl.setText(f"Готово! Рабочий pekap_site.zip ({os.path.getsize(zf)} байт) сохранён!")
        os.startfile(desk)

    def import_site_json(self):
        from PySide6.QtWidgets import QFileDialog
        fn, _ = QFileDialog.getOpenFileName(self, "Выбери сейф .JSON с сайта", os.path.expanduser("~"), "JSON (*.json)")
        if not fn: return
        with open(fn, "r", encoding="utf-8") as f: data = json.load(f)
        self.code_box.setPlainText(data.get("code", ""))
        if data.get("rules_dict"): self._full_dict = data["rules_dict"]; self.dict_box.setPlainText(self._full_dict)
        self.linker.top_nodes = data.get("top_nodes", []); self.linker.bot_nodes = data.get("bot_nodes", [])
        self.linker.links = [tuple(x) for x in data.get("links", [])]; self.linker.seq_links = [tuple(x) for x in data.get("seq_links", [])]
        self.linker.groups = data.get("groups", []); self.linker.word_memory = data.get("word_memory", {})
        if "blue_links" in data: self.linker.blue_links = data["blue_links"]
        if "custom_sprites" in data: self.linker.custom_sprites = data["custom_sprites"]
        if hasattr(self.linker, "auto_capture_to_spheres"): self.linker.auto_capture_to_spheres()
        self.linker.update(); self.save_all()
        self.report_lbl.setText("Данные с сайта успешно влиты и сохранены в .py!")

    def get_constellations_text(self):
        out = []
        for g in getattr(self.linker, "groups", []):
            words = [self.linker.top_nodes[i]["text"] for i in g.get("top", []) if i < len(self.linker.top_nodes)]
            if words:
                out.append(f"- Созвездие «{g['name']}»: {' '.join(words)}")
        links_info = []
        for ti, bi in getattr(self.linker, "links", []):
            if ti < len(self.linker.top_nodes) and bi < len(self.linker.bot_nodes):
                links_info.append(f"{self.linker.top_nodes[ti]['text']} = {self.linker.bot_nodes[bi]['text']}")
        return "МОИ СОЗВЕЗДИЯ (ГОТОВЫЕ РУКИ-КОМАНДЫ):\n" + "\n".join(out) + "\n\nСВЯЗКИ СЛОВ НА КАРТЕ:\n" + "\n".join(links_info)

    def build_live_ai_key(self):
        try:
            src_code = open(__file__, encoding="utf-8-sig").read()
            kw_found = sorted(set(PekapSyntaxHighlighter.KNOWN_WORDS))
            mem_lines = [f"- `{k}` => {v}" for k, v in sorted(getattr(self.linker, "word_memory", {}).items())]
            rules_lines = [f"- `{p}` = {d}" for p, d in self.get_rules()]
            parts = [
                "# PEKAP ENGINE — ЖИВОЙ КЛЮЧ ДЛЯ НЕЙРОСЕТИ (АВТООБНОВЛЯЕМЫЙ)",
                f"> Сгенерировано напрямую из ядра `pekap_core.py` ({len(src_code.splitlines())} строк).",
                "",
                "## 1. ЖЁСТКИЕ ЗАКОНЫ СИНТАКСИСА PEKAP",
                "- **Регистр глаголов строгий:** `Ped` (создать), `Pid` (удалить), `Dip` (действие). С маленькой буквы запрещено.",
                "- **Запятые и повторы:** Повторный `Ped` или `Pid` в одной строке разрешён ТОЛЬКО вплотную через запятую (`,Ped` / `,Pid`). Запятая ставится строго вплотную перед оператором (`,Ped`, `,Pid`, `,Dip`, `,Pektin`). `Dip` и `Pektin` можно писать несколько раз как без запятой, так и через `,Dip` / `,Pektin`.",
                "- **Нумерация объектов и переменных:** вплотную через слэш (`pekstand/1`, `pekbatch/2`, `bis/1`, `Grow/1`, `Grow/2`).",
                "- **Слои:** `Paslop {N}` (строго в фигурных скобках; `Chel` по умолчанию на слое `{100}`).",
                "- **Твёрдость и цвет:** `zogl` (твёрдый), `nezogl` (проходимый насквозь). Цвет: `sPektr #HEX` (например `pekstand/2 sPektr #ff0000`).",
                "- **Координаты `[X Y]`, рандом и списки:** `ip` = любая X (не менять X), `an` = любая Y (не менять Y). Диапазон: `Lovilof [1 -> 800 an]`. Выбор из списка: `[ip 29 ^ 180 ^ 44 ^ 20 ^ 11 ^ 1 ^ 77]`.",
                "- **Физика и отскок (`jbou`):** `jbou 1.1` (коэффициент), `jbou [ip 800]` (прыжок строго до высоты 800), `jbou [500 800]` (полёт по параболе в точку `[500 800]`).",
                "- **Условия (`pska`):** Строго с дефисами: `pska -Условие- top top Действие_1 varysh Действие_2` (`varysh` = ИНАЧЕ).",
                "- **Циклы (`Reped`):** `Reped ... Reped 4` или от первого `Ped` до `Reped 4` (бесконечный: `Reped` без числа).",
                "- **Анимации, шлейфы и тени:** `Hamal (объект [X Y] (сек))`, `RChed 15 (Speklo 50% sPektr #ff5500)`, `krowa [dX dY]`, `Speklo N%`, `Psianuna (Комната)`, `Kojacha \"Текст\" [X Y]`, `RecPeK \"путь\" [X Y]`.",
                "- **Управление (`Pektin`):** `prepek(КЛАВИША)` (`D`, `A`, `Space`, `Shift`, `LMB`, `mouse 3` — управление мышью после 3 сек движения мышью).",
                "",
                "## 2. ВСЕ АКТИВНЫЕ КЛЮЧЕВЫЕ СЛОВА ЯДРА (`KNOWN_WORDS`)",
                ", ".join(f"`{w}`" for w in kw_found),
                "",
                "## 3. ПОЛЬЗОВАТЕЛЬСКИЙ СЛОВАРЬ ПРАВИЛ",
                "\n".join(rules_lines),
                "",
                "## 4. КОРОБКА СВЯЗЕЙ НИТОЧКАМИ (`word_memory`)",
                "\n".join(mem_lines) if mem_lines else "- (пока пусто)",
            ]
            key_md = "\n".join(parts) + "\n"
            for out_dir in (os.path.dirname(os.path.abspath(__file__)), r"D:\PEKAP"):
                if os.path.isdir(out_dir):
                    with open(os.path.join(out_dir, "PEKAP_AI_KEY.md"), "w", encoding="utf-8") as kf:
                        kf.write(key_md)
        except Exception:
            pass

    def build_pekap_spec(self):
        laws = (
            "=== ПАСПОРТ ПРОЕКТА И ЯЗЫКА PEKAP (ДЛЯ ЛЮБОГО ИИ / БОТА) ===\n"
            "ПРАВИЛО БЕЗОПАСНОСТИ ДЛЯ ИИ: Никогда не переписывай pekap_core.py целиком и не удаляй существующие методы! Делай только точечные патчи с проверкой ast.parse().\n\n"
            "1. РЕГИСТР И ЗАПЯТЫЕ: Ped (создать), Pid (удалить), Dip (действие). Повторный Ped или Pid в одной строке разрешён ТОЛЬКО вплотную через запятую (,Ped / ,Pid). Запятая ставится строго вплотную перед оператором (,Ped ,Pid ,Dip ,Pektin). Dip и Pektin можно писать несколько раз как без запятой, так и через ,Dip / ,Pektin.\n"
            "2. ОБЪЕКТЫ И НУМЕРАЦИЯ: Chel (игрок), pekstand/1 (платформа), pekbatch/1 (стенка), bis/1 (шар/шайба), ChelHP (здоровье), TikBis (таймер). Номер пишется вплотную через /N.\n"
            "3. ТВЕРДОСТЬ И ЦВЕТ: zogl (твёрдый с коллизией сбоку и сверху), nezogl (проходимый насквозь; визуально zogl и nezogl идентичны). Цвет задаётся через sPektr #HEX или Vamz объект sPektr #HEX.\n"
            "4. КООРДИНАТЫ [X Y]: ip = любая X (не менять X), an = любая Y (не менять Y), диапазон: Lovilof [1 -> 800 an], выбор из списка: [ip 29 ^ 180 ^ 44 ^ 20 ^ 11 ^ 1 ^ 77].\n            4.1. РАЗМЕРЫ, УГЛЫ И СЛОИ: Dipant M (масштаб), ip W (ширина), an H (высота), dt DEG (угол наклона), Paslop {N} (слой строго в фигурных скобках; Chel по умолчанию на слое {100} поверх всех).\n"
            "5. УПРАВЛЕНИЕ И СОСТОЯНИЯ: Pektin Chel prisel prepek(Shift) perdia prepek(D) vpekrid prepek(A) pekjump 1.5 prepek(Space) Drak prepek(F). Состояния клавиш: koja (нажата/удерживается), kapa (отпущена).\n"
            "6. УСЛОВИЯ И ВЕТВЛЕНИЕ ИНАЧЕ (varysh): pska -Условие- top top Действие_1 varysh Действие_2. Слово varysh принадлежит строго своему pska и срабатывает при выключении условия.\n"
            "7. ВРЕМЯ И ПЛАВНАЯ АНИМАЦИЯ (Hamal):\n"
            "   - Seksha (N) = запуск через N секунд; dipaut (N) = пауза N секунд между командами в одной строке.\n"
            "   - Hamal (Команда (N)) = плавное изменение параметра за N секунд (например: Hamal (vamz chel Bomkl 15 (2))).\n"
            "8. ПЕРЕМЕННЫЕ И СЧЁТЧИКИ: Grow/1 = 0, Grow/1 = Grow/1 + 1 (нумерация строго через /N вплотную). Вывод на табло: Ped print \"Grow/1:Grow/2\".\n9. ГРАФИКА, ПОДБОР И РУКА: kripek \"путь\" назначает картинку объекту или действию (Dipma, perdia, vpekrid, prisel, pekjump, prizem, Drak); magpedy prepek(LMB) объект включает подбор; Kropid Объект Chel Grand [X Y] крепит объект в руку.\n\n"
        )
        self.refresh_links_db()
        spec_txt = laws + "=== АКТУАЛЬНАЯ КОРОБКА СВЯЗЕЙ И СЛОВАРЬ ===\n" + self.links_db_box.toPlainText()
        try:
            with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "README_AI_PEKAP.md"), "w", encoding="utf-8") as rf:
                rf.write(spec_txt)
        except Exception:
            pass
        return spec_txt

    def push_ai_key_to_github(self):
        self.save_all()
        self.build_live_ai_key()
        tok_f = os.path.join(os.path.expanduser("~"), ".pekap_gh_token")
        tok = open(tok_f, encoding="utf-8").read().strip() if os.path.exists(tok_f) else ""
        if not tok:
            tok, ok = QInputDialog.getText(self, "Токен GitHub (1 раз)", "Вставь GitHub Token (ghp_... с правом repo):", QLineEdit.Password)
            if not ok or not tok.strip():
                return
            tok = tok.strip()
            open(tok_f, "w", encoding="utf-8").write(tok)
        if hasattr(self, "gh_status_lbl"): self.gh_status_lbl.setText("Отправка PEKAP_AI_KEY.md и pekap_core.py на GitHub...")
        QApplication.processEvents()
        import threading, base64, urllib.request
        def _w_api():
            try:
                sub_api = chr(97) + chr(112) + chr(105)
                sub_raw = chr(114) + chr(97) + chr(119)
                dom_gh = chr(103) + chr(105) + chr(116) + chr(104) + chr(117) + chr(98) + ".com"
                dom_raw = chr(103) + chr(105) + chr(116) + chr(104) + chr(117) + chr(98) + "usercontent.com"
                hdrs = {"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github.v3+json", "User-Agent": "PEKAP-Studio"}
                owner_nm = "Viktro777"
                try:
                    req_u = urllib.request.Request(f"https://{sub_api}.{dom_gh}/user", headers=hdrs)
                    with urllib.request.urlopen(req_u, timeout=10) as ru:
                        owner_nm = json.loads(ru.read().decode("utf-8")).get("login") or owner_nm
                except Exception:
                    pass
                for fn_up in ("PEKAP_AI_KEY.md", "pekap_core.py"):
                    fp_up = os.path.join(r"D:\PEKAP", fn_up)
                    if not os.path.exists(fp_up): continue
                    b64 = base64.b64encode(open(fp_up, "rb").read()).decode("ascii")
                    api_u = f"https://{sub_api}.{dom_gh}/repos/{owner_nm}/Pekap/contents/{fn_up}"
                    sha = None
                    try:
                        req_g = urllib.request.Request(api_u, headers=hdrs)
                        with urllib.request.urlopen(req_g, timeout=15) as rg:
                            sha = json.loads(rg.read().decode("utf-8")).get("sha")
                    except Exception:
                        pass
                    body = {"message": f"Auto-update {fn_up}", "content": b64, "branch": "main"}
                    if sha: body["sha"] = sha
                    req_p = urllib.request.Request(api_u, data=json.dumps(body).encode("utf-8"), headers=hdrs, method="PUT")
                    with urllib.request.urlopen(req_p, timeout=25) as rp:
                        rp.read()
                url_k = f"https://{sub_raw}.{dom_raw}/{owner_nm}/Pekap/main/PEKAP_AI_KEY.md"
                self._last_gh_key_url = url_k
                msg = f"ГОТОВО! Ссылка скопирована в буфер: {url_k}"
            except Exception as ex:
                msg = f"Ошибка отправки на GitHub: {ex}"
            self._pending_gh_msg = msg
        threading.Thread(target=_w_api, daemon=True).start()

    def _on_gh_push_done(self, msg):
        if hasattr(self, "_last_gh_key_url") and self._last_gh_key_url:
            QApplication.clipboard().setText(self._last_gh_key_url)
        if hasattr(self, "gh_status_lbl"): self.gh_status_lbl.setText(msg)
        self.report_lbl.setText(msg)

    def copy_pekap_spec(self):
        txt = self.build_pekap_spec()
        self.spec_box.setPlainText(txt)
        fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pekap_spec.txt")
        with open(fp, "w", encoding="utf-8") as f: f.write(txt)
        QApplication.clipboard().setText(txt)
        self.report_lbl.setText("Паспорт PEKAP сохранён в pekap_spec.txt и скопирован для любого бота!")

    def check_lib_with_ai(self, auto_w=None, auto_desc=None):
        item = self.lib_list.currentItem()
        w_name = auto_w or self.lib_word_in.text().strip() or "NovoeSlovo"
        desc_txt = auto_desc or (item.text() if item else "выбранная команда")
        self.lib_ai_status.setText("ИИ (RTX 3060) проверяет работоспособность связки...")
        QApplication.processEvents()
        import urllib.request, threading
        ctx = self.build_pekap_spec()
        q = f"Господин Анунак привязал слово '{w_name}' к функции '{desc_txt}'. Кратко в 2 строках проверь: 1) Нет ли конфликта со старыми словами и работает ли это в движке PEKAP; 2) Дай 1 рабочий пример строки кода с '{w_name}'."
        def w():
            try:
                body = json.dumps({"model": "qwen2.5-coder:7b", "stream": False, "options": {"num_ctx": 2048, "num_predict": 160, "temperature": 0.25}, "messages": [{"role": "system", "content": ctx}, {"role": "user", "content": q}]}).encode("utf-8")
                req = urllib.request.Request("http://localhost:11434/api/chat", data=body, headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    ans = json.loads(resp.read().decode("utf-8")).get("message", {}).get("content", "").replace("\n", "  |  ")
            except Exception as ex:
                ans = f"Служба RTX 3060 запускается ({ex})..."
            from PySide6.QtCore import QMetaObject, Q_ARG
            QMetaObject.invokeMethod(self.lib_ai_status, "setText", Qt.QueuedConnection, Q_ARG(str, f"ИИ (RTX 3060): {ans}"))
        threading.Thread(target=w, daemon=True).start()

    def studio_host_coop(self):
        import threading, urllib.request, subprocess, re, sys
        self.coop_status_lbl.setText("Запуск сервера лобби (порт 8765) и создание публичной ссылки Cloudflare...")
        QApplication.processEvents()
        def worker():
            try:
                sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
                import pekap_coop_server
                if not getattr(self, "_coop_srv_on", False):
                    self._coop_srv_on = True
                    pekap_coop_server.start_bg_server(8765)
                import tempfile
                d = os.path.join(tempfile.gettempdir(), "pekap_cf")
                os.makedirs(d, exist_ok=True)
                cf = os.path.join(d, "cloudflared.exe")
                if not os.path.exists(cf):
                    urllib.request.urlretrieve("https://github.com", cf)
                proc = subprocess.Popen([cf, "tunnel", "--url", "http://127.0.0.1:8765"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, creationflags=0x08000000)
                for line in proc.stdout:
                    m = re.search(r"https://[a-zA-Z0-9-]+\.trycloudflare\.com", line)
                    if m:
                        url = m.group(0)
                        from PySide6.QtCore import QMetaObject, Q_ARG
                        QMetaObject.invokeMethod(self.coop_link_out, "setText", Qt.QueuedConnection, Q_ARG(str, url))
                        QMetaObject.invokeMethod(self.coop_status_lbl, "setText", Qt.QueuedConnection, Q_ARG(str, f"ГОТОВО! Кидай ссылку другу (Пароль: 2222): {url}"))
                        break
            except Exception as ex:
                from PySide6.QtCore import QMetaObject, Q_ARG
                QMetaObject.invokeMethod(self.coop_status_lbl, "setText", Qt.QueuedConnection, Q_ARG(str, f"Локальный сервер запущен на http://127.0.0.1:8765 ({ex})"))
        threading.Thread(target=worker, daemon=True).start()

    def studio_join_coop(self):
        if not getattr(self, "voy_win", None) or not self.voy_win.isVisible():
            self.start_voyage()
        self.voy_win.my_nick = self.coop_nick_in.text().strip() or "Напарник"
        self.voy_win._join_coop_lobby()

    def start_voyage(self):
        if getattr(self, "voy_win", None):
            try: self.voy_win.close()
            except Exception: pass
        self.voy_win = PekapVoyage(self)
        if hasattr(self, "coop_nick_in"): self.voy_win.my_nick = self.coop_nick_in.text().strip() or "Господин Анунак"
        if getattr(self, "_coop_srv_on", False): self.voy_win._srv_started = True
        self.voy_win.show()

    def open_workbench(self, loot_list):
        self._base_loot = loot_list
        dlg = QDialog(self)
        dlg.setWindowTitle("БАЗА БОЛЬШИХ РУК — ВЕРСТАК ПОГЛОЩЕНИЯ СЛОВ")
        dlg.resize(620, 440)
        dlg.setStyleSheet("QWidget{background:#000;color:#fff;font-family:Consolas,monospace}QPushButton{background:#fff;color:#000;font-weight:bold;padding:8px}QLineEdit,QListWidget,QTextEdit{background:#080808;color:#fff;border:1px solid #fff;padding:5px}")
        lay = QVBoxLayout(dlg)
        lay.addWidget(QLabel("МАСТЕРСКАЯ БОЛЬШИХ РУК: СПЛАВЛЕНИЕ И ВЫСАСЫВАНИЕ ФУНКЦИЙ"))
        row = QHBoxLayout()
        col_my = QVBoxLayout(); col_my.addWidget(QLabel("1. ТВОЁ СЛОВО (источник):"))
        my_in = QLineEdit(); my_in.setPlaceholderText("Впиши своё слово (например: Chel или Zvon)...")
        col_my.addWidget(my_in)
        from PySide6.QtWidgets import QListWidget
        my_list = QListWidget()
        for n in self.linker.top_nodes:
            if n["text"] not in [my_list.item(i).text() for i in range(my_list.count())]:
                my_list.addItem(n["text"])
        my_list.currentTextChanged.connect(my_in.setText)
        col_my.addWidget(my_list)

        col_wild = QVBoxLayout(); col_wild.addWidget(QLabel("2. НАЙДЕННЫЙ КРИСТАЛЛ (будет стёрт):"))
        wild_list = QListWidget()
        for it in self._base_loot:
            wild_list.addItem(f"{it['func']}   ||   {it['tmpl']}")
        col_wild.addWidget(wild_list)
        row.addLayout(col_my, 1); row.addLayout(col_wild, 1)
        lay.addLayout(row, 1)

        test_box = QTextEdit(); test_box.setMaximumHeight(90)
        test_box.setPlaceholderText("Здесь появится тестовая команда после поглощения...")
        lay.addWidget(test_box)

        b_absorb = QPushButton("ВЫСОСАТЬ ФУНКЦИЮ И СТЕРЕТЬ НАЙДЕННОЕ СЛОВО")
        b_test_wb = QPushButton("ПРОТЕСТИРОВАТЬ В ВЕРСТАКЕ (ЗАПУСТИТЬ)")
        b_row = QHBoxLayout(); b_row.addWidget(b_absorb); b_row.addWidget(b_test_wb)
        lay.addLayout(b_row)

        def do_absorb():
            w_my = my_in.text().strip()
            idx_w = wild_list.currentRow()
            if not w_my or idx_w < 0 or idx_w >= len(self._base_loot):
                test_box.setPlainText("Выбери своё слово слева и найденный модуль справа!"); return
            stolen = self._base_loot.pop(idx_w)
            wild_list.takeItem(idx_w)
            new_rule = stolen["tmpl"].replace("{word}", w_my)
            if new_rule not in self._full_dict:
                self._full_dict = (self._full_dict + "\n" + new_rule).strip()
                self.dict_box.setPlainText(self._full_dict)
            if not any(n["text"] == w_my for n in self.linker.top_nodes):
                self.linker.top_nodes.append({"text": w_my, "x": 160.0, "y": 140.0})
            self.linker.word_memory[w_my] = stolen["func"]
            self.linker.update(); self.save_all()
            sample_cmd = new_rule.split("=")[0].strip()
            sample_cmd = sample_cmd.replace("{file}", "sound.wav").replace("{target}", "chel").replace("{name}", "Kamen").replace("{x}", "200").replace("{y}", "100").replace("{sec}", "10").replace("{power}", "4").replace("{text}", "Привет!").replace("{a}", "Voda").replace("{b}", "Pesok").replace("{c}", "Glina")
            test_box.setPlainText(f"ПОГЛОЩЕНИЕ ЗАВЕРШЕНО! Кристалл стёрт, а «{w_my}» забрал функцию: {stolen['func']}.\nТестовая строка для проверки:\nPedmir 500 300\n{sample_cmd}")

        def do_test():
            lines = [l for l in test_box.toPlainText().splitlines() if l.strip() and not l.startswith("ПОГЛОЩЕНИЕ") and not l.startswith("Тестовая")]
            if lines:
                self.win = PekapWorld("\n".join(lines), self.get_rules())
                self.win.setAttribute(Qt.WA_DeleteOnClose); self.win.studio_win = self; self.win.show()

        b_absorb.clicked.connect(do_absorb)
        b_test_wb.clicked.connect(do_test)
        dlg.exec()

    def bind_catalog_word(self):
        item = self.lib_list.currentItem()
        w_name = self.lib_word_in.text().strip()
        if not item or not w_name:
            self.report_lbl.setText("Выбери действие из списка и впиши своё слово PEKAP!"); return
        parts = item.text().split("   |   Шаблон: ")
        ru_desc = parts[0].split(" (")[0]
        tmpl = parts[1].replace("{word}", w_name)
        if tmpl not in self._full_dict:
            self._full_dict = (self._full_dict + "\n" + tmpl).strip()
            self.dict_box.setPlainText(self._full_dict)
        nx = 120.0 + (len(self.linker.top_nodes) % 6) * 140.0
        ny = 120.0 + (len(self.linker.top_nodes) // 6) * 130.0
        ti = len(self.linker.top_nodes)
        bi = len(self.linker.bot_nodes)
        self.linker.top_nodes.append({"text": w_name, "x": nx, "y": ny})
        self.linker.bot_nodes.append({"text": ru_desc, "x": nx, "y": ny + 75.0})
        self.linker.links.append((ti, bi))
        self.linker.word_memory[w_name] = ru_desc
        self.lib_word_in.clear()
        self.linker.update(); self.save_all()
        self.report_lbl.setText(f"Готово! Слово «{w_name}» привязано к «{ru_desc}» и добавлено на карту!"); self.check_lib_with_ai(auto_w=w_name, auto_desc=ru_desc)

    def open_vault_dialog(self):
        idx = 0
        import os
        vdir = os.path.join(os.path.expanduser("~"), "Documents", "PEKAP_VAULT")
        bdir = os.path.join(os.path.dirname(SAVE_STATE), "pekap_backups")
        files = sorted(glob.glob(os.path.join(vdir, "*.json")) + glob.glob(os.path.join(bdir, "*.json")), key=os.path.getmtime, reverse=True)
        if not files:
            self.report_lbl.setText("В сейфе пока нет снимков."); return
        items = [f"{os.path.basename(f)} ({os.path.getsize(f)} байт)" for f in files[:40]]
        choice, ok = QInputDialog.getItem(self, "Сейф PEKAP — Откат", "Выбери снимок для восстановления:", items, 0, False)
        if ok and choice:
            idx = items.index(choice)
            with open(files[idx], "r", encoding="utf-8") as f: data = json.load(f)
            self.code_box.setPlainText(data.get("code", ""))
            if data.get("rules_dict"): self._full_dict = data["rules_dict"]; self.dict_box.setPlainText(self._full_dict)
            self.linker.top_nodes = data.get("top_nodes", []); self.linker.bot_nodes = data.get("bot_nodes", [])
            self.linker.links = [tuple(x) for x in data.get("links", [])]; self.linker.seq_links = [tuple(x) for x in data.get("seq_links", [])]
            self.linker.groups = data.get("groups", []); self.linker.word_memory = data.get("word_memory", {})
            if hasattr(self.linker, "auto_capture_to_spheres"): self.linker.auto_capture_to_spheres()
        self.linker.update(); self.save_all(); self.report_lbl.setText(f"Восстановлено из: {os.path.basename(files[idx])}")
    def save_all(self):
        try:
            _fp_chk = r"D:\PEKAP\pekap_autosave.json"
            if os.path.exists(_fp_chk) and os.path.getsize(_fp_chk) > 1500:
                _cur_rules = self.dict_edit.toPlainText().strip() if hasattr(self, "dict_edit") else ""
                if len(_cur_rules) < 80 and not getattr(self.linker, "top_nodes", []):
                    return
        except Exception:
            pass
        self.refresh_links_db()
        if len(self.linker.top_nodes) == 0 and len(self.linker.bot_nodes) == 0 and os.path.exists(SAVE_STATE): return
        try:
            payload = {"code": self._get_unfolded_code(), "folded_paths": {str(k): v for k, v in getattr(self, "_folded_paths", {}).items()}, "rules_dict": self._full_dict, "link_text": self.link_input.text(), "top_nodes": self.linker.top_nodes, "bot_nodes": self.linker.bot_nodes, "links": self.linker.links, "seq_links": self.linker.seq_links, "groups": self.linker.groups, "word_memory": self.linker.word_memory, "blue_links": getattr(self.linker, "blue_links", []), "custom_sprites": getattr(self.linker, "custom_sprites", {}), "ai_chat": self.ai_chat.toPlainText() if hasattr(self, "ai_chat") else "", "zoom": self.linker.zoom, "pan": [self.linker.pan.x(), self.linker.pan.y()]}
            with open(SAVE_STATE, "w", encoding="utf-8") as f: json.dump(payload, f, ensure_ascii=False, indent=2)
            bdir = os.path.join(os.path.dirname(SAVE_STATE), "pekap_backups"); os.makedirs(bdir, exist_ok=True); vdir = os.path.join(os.path.expanduser("~"), "Documents", "PEKAP_VAULT"); os.makedirs(vdir, exist_ok=True); import shutil; shutil.copyfile(__file__, os.path.join(vdir, "pekap_core_backup.py"))
            with open(SAVE_STATE + ".bak", "w", encoding="utf-8") as bf: json.dump(payload, bf, ensure_ascii=False, indent=2)
            try:
                d_root = "D:/PEKAP_SAFE" if os.path.exists("D:/") else os.path.expanduser("~/PEKAP_SAFE")
                os.makedirs(d_root, exist_ok=True)
                with open(os.path.join(d_root, "pekap_master.json"), "w", encoding="utf-8") as mf:
                    json.dump(payload, mf, ensure_ascii=False, indent=2)
            except Exception:
                pass
            self.build_live_ai_key()
            if hasattr(self, "spec_box"): self.spec_box.setPlainText(self.build_pekap_spec())
            h_f = os.path.join(os.path.dirname(SAVE_STATE), "pekap_studio.html")
            if os.path.exists(h_f):
                ht = open(h_f, encoding="utf-8").read()
                ht = re.sub(r"const embedded = \{[\s\S]*?\}; const raw =", f"const embedded = {json.dumps(payload, ensure_ascii=False)}; const raw =", ht, count=1)
                open(h_f, "w", encoding="utf-8").write(ht)
            bfile = os.path.join(bdir, f"backup_{time.strftime('%Y%m%d_%H%M%S')}.json")
            if not os.path.exists(bfile):
                with open(bfile, "w", encoding="utf-8") as tf: json.dump(payload, tf, ensure_ascii=False, indent=2)
                with open(os.path.join(vdir, f"vault_{time.strftime('%Y%m%d_%H%M%S')}.json"), "w", encoding="utf-8") as vf: json.dump(payload, vf, ensure_ascii=False, indent=2)
        except Exception: pass

    def on_search(self, txt):
        q = txt.strip().lower(); self.dict_box.blockSignals(True)
        self.dict_box.setPlainText(self._full_dict if not q else "\n".join(l for l in self._full_dict.splitlines() if q in l.lower()))
        self.dict_box.blockSignals(False)

    def on_dict_edit(self):
        if not self.search_box.text().strip(): self._full_dict = self.dict_box.toPlainText(); self.save_all(); self.update_report(); getattr(self, "_highlighter", None) and self._highlighter.rehighlight()

    def load_full_json(self):
        jf = r"D:\PEKAP\PEKAP_Engine\pekap_grammar.json"
        if os.path.exists(jf):
            with open(jf, "r", encoding="utf-8") as f:
                j_lines = [f"{re.sub(r'\bprepek\b', 'Pektin', w, flags=re.I)} = {v.get('function','') if isinstance(v,dict) else v}" for w, v in json.load(f).items()]
            self.search_box.clear(); self._full_dict = (self._full_dict + "\n" + "\n".join(j_lines)).strip(); self.dict_box.setPlainText(self._full_dict); self.save_all()

    def add_rule(self):
        d = QDialog(self); d.setWindowTitle("+ Правило"); d.setModal(False); d.resize(480, 200)
        l = QVBoxLayout(d); l.addWidget(QLabel("Шаблон команды:")); p_in = QLineEdit(); l.addWidget(p_in); l.addWidget(QLabel("Что делает на русском:")); d_in = QLineEdit(); l.addWidget(d_in); ok_b = QPushButton("Сохранить правило"); l.addWidget(ok_b)
        def do_save():
            if p_in.text().strip() and d_in.text().strip():
                self.search_box.clear(); self._full_dict = (self._full_dict + f"\n{p_in.text().strip()} = {d_in.text().strip()}").strip(); self.dict_box.setPlainText(self._full_dict); self.save_all(); self.update_report()
            d.close()
        ok_b.clicked.connect(do_save); d.show(); self._popup = d

    def del_rule(self):
        d = QDialog(self); d.setWindowTitle("- Удалить правило"); d.setModal(False); d.resize(400, 140)
        l = QVBoxLayout(d); l.addWidget(QLabel("Начало шаблона:")); w_in = QLineEdit(); ok_b = QPushButton("Удалить"); l.addWidget(w_in); l.addWidget(ok_b)
        def do_del():
            t = w_in.text().strip().lower()
            if t:
                self.search_box.clear(); self._full_dict = "\n".join(x for x in self._full_dict.splitlines() if not x.lower().startswith(t)); self.dict_box.setPlainText(self._full_dict); self.save_all(); self.update_report()
            d.close()
        ok_b.clicked.connect(do_del); d.show(); self._popup = d

    def closeEvent(self, e): self.save_all(); e.accept()
    def insert_clean_ai_code(self):
        if not self._last_ai_ans: return
        m = re.search(r"```(?:pekap)?\s*([\s\(\S\)]*?)```", self._last_ai_ans, re.I)
        clean = m.group(1).strip() if m else "\n".join(l for l in self._last_ai_ans.splitlines() if re.match(r"^(Ped|Pid|Dip|Seksha|pska|Pedmir|print|[A-Za-z_]+\s*=)", l.strip()))
        if clean:
            self.code_box.append("\n" + clean)
            self.tabs.setCurrentIndex(0)
            self.save_all()

    def ask_local_ai(self, preset=None):
        q = preset or self.ai_in.text().strip()
        if not q: return
        if not preset:
            self.ai_in.clear()
            en = "qwertyuiop[]asdfghjkl;'zxcvbnm,./`QWERTYUIOP{}ASDFGHJKL:\"ZXCVBNM<>?~"
            ru = "йцукенгшщзхъфывапролджэячсмитьбю.ёЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ,Ё"
            tr = str.maketrans(en, ru)
            if "\n" not in q and not re.search(r"[а-яА-ЯёЁ]", q) and not re.search(r"\b(pekap|ped|pid|dip|chel|chelhp|seksha|dipaut|pska|top|pektin|pedmir|tikbis|tusa|dekped)\b", q, re.I):
                q_ru = q.translate(tr)
                if q_ru != q: q = f"{q_ru} (в англ. раскладке: {q})"
        self.ai_chat.append(f"\n[ГОСПОДИН АНУНАК]: {q}\n[ИИ-НАПАРНИК (RTX 3060)]: Думаю...")
        QApplication.processEvents()
        import urllib.request, threading
        ctx = (
            "Ты живой соавтор Господина Анунака в студии PEKAP. "
            "ГЛАВНЫЙ ЗАКОН: Пиши код ТОЛЬКО используя слова, шаблоны и созвездия (руки-команды) из списка ниже! "
            "КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО придумывать английские слова (типа down to zero), которых нет в моих созвездиях! "
            "1) Начинай код с Pedmir W H. 2) Seksha (N) пиши в одной строке с командой. 3) dipaut (N) только между двумя командами в одной строке.\n\n"
            + self.get_constellations_text()
            + "\n\nПРАВИЛА СЛОВАРЯ:\n" + "\n".join(self._full_dict.splitlines()[:40])
        )
        def worker():
            try:
                body = json.dumps({"model": "qwen2.5-coder:7b", "stream": False, "options": {"num_ctx": 4096, "num_predict": 900, "temperature": 0.25, "repeat_penalty": 1.25}, "messages": [{"role": "system", "content": ctx}, {"role": "user", "content": q}]}).encode("utf-8")
                req = urllib.request.Request("http://localhost:11434/api/chat", data=body, headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=90) as resp:
                    ans = json.loads(resp.read().decode("utf-8")).get("message", {}).get("content", "")
            except Exception as ex:
                ans = f"Ollama не отвечает ({ex}). Запускаю службу..."
                os.system(r'start "" /B "D:\PEKAP_AI\Ollama\ollama.exe" serve')
            ans = ans.replace("{", "").replace("}", "")
            ans = re.sub(r"(?m)^\s*(Seksha\s*\([^)]+\))\s*\r?\n\s*", r"\1 ", ans)
            ans = re.sub(r"(?m)\s+dipaut\s*\([^)]+\)\s*$", "", ans)
            ans = re.sub(r"(?m)^\s*dipaut\s*\([^)]+\)\s+", "", ans)
            self._last_ai_ans = ans
            from PySide6.QtCore import QMetaObject, Q_ARG
            QMetaObject.invokeMethod(self.ai_chat, "append", Qt.QueuedConnection, Q_ARG(str, f"[ОТВЕТ RTX 3060]:\n{ans}\n"))
        threading.Thread(target=worker, daemon=True).start()

    def build_game_exe(self):
        self.save_all()
        g_name, ok = QInputDialog.getText(self, "Компиляция игры PEKAP в .EXE", "Введи название итогового .EXE файла (латиницей):", text="TenBis_Game")
        if not ok or not g_name.strip():
            return
        safe_nm = re.sub(r"[^A-Za-z0-9_-]", "_", g_name.strip())
        self.report_lbl.setText(f"Сборка {safe_nm}.exe началась... Подожди 15-30 секунд, окно не закрывай!")
        QApplication.processEvents()
        import threading
        code_txt = self._get_unfolded_code()
        rules_txt = self._full_dict
        def _worker_exe():
            try:
                build_dir = os.path.join(r"D:\PEKAP", "_exe_build")
                os.makedirs(build_dir, exist_ok=True)
                entry_py = os.path.join(build_dir, f"{safe_nm}_entry.py")
                base_dir = r"D:\PEKAP"
                stub = (
                    "import sys, os\n"
                    "from PySide6.QtWidgets import QApplication\n"
                    "base_d = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))\n"
                    "sys.path.insert(0, base_d)\n"
                    "import pekap_core\n"
                    f"CODE = {repr(code_txt)}\n"
                    f"RULES = {repr(rules_txt)}\n"
                    "for fld in ('PEKAP_Real_Chel', 'PEKAP_P2_Sprites', 'PEKAP_Sprites_PNG', 'PEKAP_Anim_Chel'):\n"
                    "    src_f = os.path.join(base_d, fld)\n"
                    "    if os.path.exists(src_f):\n"
                    "        CODE = CODE.replace('D:\\\\PEKAP\\\\' + fld, src_f.replace('\\', '\\\\'))\n"
                    "        CODE = CODE.replace('D:\\PEKAP\\' + fld, src_f)\n"
                    "rules_list = [[x.strip() for x in l.split('=', 1)] for l in RULES.splitlines() if '=' in l and not l.strip().startswith('#')]\n"
                    "app = QApplication(sys.argv)\n"
                    "w = pekap_core.PekapWorld(CODE, rules_list)\n"
                    f"w.setWindowTitle({repr(safe_nm)})\n"
                    "w.show()\n"
                    "sys.exit(app.exec())\n"
                )
                with open(entry_py, "w", encoding="utf-8") as ef:
                    ef.write(stub)
                try:
                    import PyInstaller
                except ImportError:
                    subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"], check=True)
                add_data = [f"--add-data={os.path.join(base_dir, 'pekap_core.py')};."]
                for fld in ("PEKAP_Real_Chel", "PEKAP_P2_Sprites", "PEKAP_Sprites_PNG", "PEKAP_Anim_Chel"):
                    fp_d = os.path.join(base_dir, fld)
                    if os.path.isdir(fp_d):
                        add_data.append(f"--add-data={fp_d};{fld}")
                desk_out = os.path.join(os.path.expanduser("~"), "OneDrive", "Рабочий стол")
                if not os.path.isdir(desk_out):
                    desk_out = os.path.join(os.path.expanduser("~"), "Desktop")
                cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--onefile", "--windowed", "--name", safe_nm, "--distpath", desk_out, "--workpath", os.path.join(build_dir, "work"), "--specpath", build_dir] + add_data + [entry_py]
                subprocess.run(cmd, check=True)
                msg_ok = f"ГОТОВО! Игра скомпилирована в {os.path.join(desk_out, safe_nm + '.exe')}!"
            except Exception as ex:
                msg_ok = f"Ошибка сборки .EXE: {ex}"
            from PySide6.QtCore import QMetaObject, Q_ARG
            QMetaObject.invokeMethod(self.report_lbl, "setText", Qt.QueuedConnection, Q_ARG(str, msg_ok))
        threading.Thread(target=_worker_exe, daemon=True).start()

    def _get_unfolded_code(self):
        return self.code_box.toPlainText()

    def launch(self):
        if getattr(self, "win", None):
            try: self.win.close(); self.win.deleteLater()
            except RuntimeError: pass
        self.win = PekapWorld(self._get_unfolded_code(), self.get_rules()); self.win.setAttribute(Qt.WA_DeleteOnClose); self.win.studio_win = self; self.win.custom_sprites = dict(getattr(self.linker, "custom_sprites", {})); self.win.photo_links = dict(getattr(self.linker, "photo_links", {})); self.win.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ed = PekapBlackWhiteStudio(); ed.show(); sys.exit(app.exec())













