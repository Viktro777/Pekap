import ctypes as _ct_h
try:
    _hwnd_c = _ct_h.windll.kernel32.GetConsoleWindow()
    if _hwnd_c:
        _ct_h.windll.user32.ShowWindow(_hwnd_c, 0)
        _ct_h.windll.kernel32.FreeConsole()
        import sys as _s_fc, os as _o_fc, subprocess as _sp_fc
        _s_fc.stdout = open(_o_fc.devnull, "w", encoding="utf-8")
        _s_fc.stderr = open(_o_fc.devnull, "w", encoding="utf-8")
        _s_fc.stdin = open(_o_fc.devnull, "r", encoding="utf-8")
        _orig_sp_popen = _sp_fc.Popen
        class _SafePopen(_orig_sp_popen):
            def __init__(self, *a, **kw):
                kw.setdefault("stdin", _sp_fc.DEVNULL)
                kw.setdefault("stdout", _sp_fc.PIPE)
                kw.setdefault("stderr", _sp_fc.PIPE)
                super().__init__(*a, **kw)
        _sp_fc.Popen = _SafePopen
except Exception:
    pass
from PySide6.QtCore import qInstallMessageHandler
qInstallMessageHandler(lambda *a: None)
from PySide6.QtGui import QTextCursor, QFont
# ==============================================================================
# [\u0418\u041d\u0421\u0422\u0420\u0423\u041a\u0426\u0418\u042f \u0414\u041b\u042f \u041b\u042e\u0411\u041e\u0413\u041e \u0418\u0418 / \u0411\u041e\u0422\u0410 \u041f\u041e \u041f\u0420\u041e\u0415\u041a\u0422\u0423 PEKAP \u2014 \u0427\u0418\u0422\u0410\u0422\u042c \u041f\u0415\u0420\u0415\u0414 \u041f\u0420\u0410\u0412\u041a\u0410\u041c\u0418!]
# 1. \u041d\u0418\u041a\u041e\u0413\u0414\u0410 \u043d\u0435 \u043f\u0435\u0440\u0435\u043f\u0438\u0441\u044b\u0432\u0430\u0439 \u044d\u0442\u043e\u0442 \u0444\u0430\u0439\u043b \u0441 \u043d\u0443\u043b\u044f. \u0414\u0435\u043b\u0430\u0439 \u0442\u043e\u043b\u044c\u043a\u043e \u0442\u043e\u0447\u0435\u0447\u043d\u044b\u0435 \u0437\u0430\u043c\u0435\u043d\u044b.
# 2. \u041f\u043e\u0441\u043b\u0435 \u041b\u042e\u0411\u041e\u0419 \u043f\u0440\u0430\u0432\u043a\u0438 \u043a\u043e\u0434\u0430 \u043e\u0431\u044f\u0437\u0430\u0442\u0435\u043b\u044c\u043d\u043e \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0439 \u0441\u0438\u043d\u0442\u0430\u043a\u0441\u0438\u0441 \u0447\u0435\u0440\u0435\u0437 ast.parse().
# 3. \u0413\u043b\u0430\u0432\u043d\u044b\u0435 \u043a\u043b\u0430\u0441\u0441\u044b:
#    - ThreadLinker: \u0432\u0438\u0437\u0443\u0430\u043b\u044c\u043d\u044b\u0439 \u0440\u0435\u0434\u0430\u043a\u0442\u043e\u0440 \u043d\u0438\u0442\u043e\u0447\u0435\u043a (\u0431\u0435\u043b\u044b\u0435, \u043e\u0440\u0430\u043d\u0436\u0435\u0432\u044b\u0435, \u0441\u0438\u043d\u0438\u0435 \u043d\u0438\u0442\u0438).
#    - PekapWorld: \u0438\u0433\u0440\u043e\u0432\u043e\u0439 \u0434\u0432\u0438\u0436\u043e\u043a (schedule_line, run_line, tick, paintEvent).
#    - PekapBlackWhiteStudio: \u0433\u043b\u0430\u0432\u043d\u043e\u0435 \u043e\u043a\u043d\u043e, \u043e\u0442\u0447\u0451\u0442 \u043f\u043e\u043d\u0438\u043c\u0430\u0435\u043c\u043e\u0441\u0442\u0438 (update_report) \u0438 \u0441\u0435\u0439\u0444.
# 4. \u0413\u043b\u0430\u0432\u043d\u044b\u0435 \u0437\u0430\u043a\u043e\u043d\u044b \u044f\u0437\u044b\u043a\u0430 PEKAP:
#    - \u0420\u0435\u0433\u0438\u0441\u0442\u0440 \u0433\u043b\u0430\u0433\u043e\u043b\u043e\u0432 \u0441\u0442\u0440\u043e\u0433\u0438\u0439: Ped (\u0441\u043e\u0437\u0434\u0430\u0442\u044c), Pid (\u0443\u0434\u0430\u043b\u0438\u0442\u044c), Dip (\u0434\u0435\u0439\u0441\u0442\u0432\u0438\u0435).
#    - \u0421\u043b\u043e\u0438: Paslop {N} (\u0441\u0442\u0440\u043e\u0433\u043e \u0432 \u0444\u0438\u0433\u0443\u0440\u043d\u044b\u0445 \u0441\u043a\u043e\u0431\u043a\u0430\u0445). Chel \u0432\u0441\u0435\u0433\u0434\u0430 \u043d\u0430 \u0441\u043b\u043e\u0435 {100} \u043f\u043e\u0432\u0435\u0440\u0445 \u0432\u0441\u0435\u0445, \u0435\u0441\u043b\u0438 \u043d\u0435 \u0437\u0430\u0434\u0430\u043d\u043e \u043d\u0438\u0436\u0435.
#    - \u0422\u0432\u0451\u0440\u0434\u043e\u0441\u0442\u044c: zogl (\u0442\u0432\u0451\u0440\u0434\u044b\u0439), nezogl (\u043f\u0440\u043e\u0437\u0440\u0430\u0447\u043d\u044b\u0439 \u0434\u043b\u044f \u043f\u0440\u043e\u0445\u043e\u0436\u0434\u0435\u043d\u0438\u044f, \u0432\u0438\u0437\u0443\u0430\u043b\u044c\u043d\u043e \u043d\u0435 \u043e\u0442\u043b\u0438\u0447\u0430\u044e\u0442\u0441\u044f).
#    - \u041d\u0443\u043c\u0435\u0440\u0430\u0446\u0438\u044f: pekstand/1, pekbatch/1, bis/1 (\u0432\u043f\u043b\u043e\u0442\u043d\u0443\u044e \u0447\u0435\u0440\u0435\u0437 \u0441\u043b\u044d\u0448).
#    - \u0423\u0441\u043b\u043e\u0432\u0438\u044f: pska -\u0421\u043e\u0431\u044b\u0442\u0438\u0435- top top \u0414\u0435\u0439\u0441\u0442\u0432\u0438\u0435_1 varysh \u0414\u0435\u0439\u0441\u0442\u0432\u0438\u0435_2 (varysh = \u0418\u041d\u0410\u0427\u0415, \u043f\u0440\u0438\u043d\u0430\u0434\u043b\u0435\u0436\u0438\u0442 \u0442\u043e\u043b\u044c\u043a\u043e \u0441\u0432\u043e\u0435\u043c\u0443 pska).
#    - \u0421\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u044f \u043a\u043b\u0430\u0432\u0438\u0448: koja (\u0437\u0430\u0436\u0430\u0442\u0430), kapa (\u043e\u0442\u0436\u0430\u0442\u0430), prepek(\u041a\u041b\u0410\u0412\u0418\u0428\u0410).
#    - \u0410\u043d\u0438\u043c\u0430\u0446\u0438\u0438: Hamal (\u0446\u0435\u043b\u044c \u043f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b (\u0441\u0435\u043a\u0443\u043d\u0434\u044b)).
#    - \u041a\u0430\u0440\u0442\u0438\u043d\u043a\u0438: kripek "\u043f\u0443\u0442\u044c" (\u0434\u043b\u044f \u043e\u0431\u044a\u0435\u043a\u0442\u043e\u0432 \u0438 \u0434\u0435\u0439\u0441\u0442\u0432\u0438\u0439), Kropid \u041e\u0431\u044a\u0435\u043a\u0442 Chel Grand [X Y] (\u0432 \u0440\u0443\u043a\u0443).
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
    if s.startswith("[") and s.endswith("]") and ":" in s:
        fn = s[s.find(":") + 1:-1].strip()
        for fld in ("PEKAP_Real_Chel", "PEKAP_P2_Sprites", "PEKAP_Sprites_PNG", "PEKAP_Anim_Chel", ""):
            cand = os.path.join(r"D:\PEKAP", fld, fn) if fld else os.path.join(r"D:\PEKAP", fn)
            if os.path.exists(cand):
                return cand
    if s and not os.path.exists(s) and not os.path.splitext(s)[1]:
        for _ext_c in (".png", ".jpg", ".jpeg", ".webp"):
            if os.path.exists(s + _ext_c):
                return s + _ext_c
    return s

def _load_fbx_3d_anim(path):
    path = _resolve_pekap_photo(path)
    if not path or not os.path.exists(path):
        return None
    global _PEKAP_FBX_ANIM_CACHE
    if "_PEKAP_FBX_ANIM_CACHE" not in globals():
        _PEKAP_FBX_ANIM_CACHE = {}
    key = os.path.normpath(path).lower()
    if key in _PEKAP_FBX_ANIM_CACHE:
        return _PEKAP_FBX_ANIM_CACHE[key]
    try:
        import zlib, struct, math
        data = open(path, "rb").read()
        if not data.startswith(b"Kaydara FBX Binary"):
            return None
        fbx_ver = struct.unpack_from("<I", data, 23)[0]
        is_64 = (fbx_ver >= 7500)
        hdr_sz = 25 if is_64 else 13
        hdr_fmt = "<QQQb" if is_64 else "<IIIb"
        n_bytes = len(data)

        def _read_prop(p):
            tc = chr(data[p]); p += 1
            if tc == "Y": return struct.unpack_from("<h", data, p)[0], p + 2
            if tc == "C": return bool(data[p]), p + 1
            if tc == "I": return struct.unpack_from("<i", data, p)[0], p + 4
            if tc == "F": return struct.unpack_from("<f", data, p)[0], p + 4
            if tc == "D": return struct.unpack_from("<d", data, p)[0], p + 8
            if tc == "L": return struct.unpack_from("<q", data, p)[0], p + 8
            if tc in ("S", "R"):
                ln = struct.unpack_from("<I", data, p)[0]; p += 4
                val = data[p:p+ln]
                if tc == "S":
                    try: val = val.decode("utf-8", errors="ignore")
                    except Exception: pass
                return val, p + ln
            if tc in ("f", "d", "l", "i", "b"):
                arr_len, enc, comp_len = struct.unpack_from("<III", data, p); p += 12
                raw = data[p:p+comp_len]; p += comp_len
                if enc == 1:
                    raw = zlib.decompress(raw)
                fmt_c = {"f": "f", "d": "d", "l": "q", "i": "i", "b": "B"}[tc]
                return list(struct.unpack(f"<{arr_len}{fmt_c}", raw)), p
            return None, p

        models = {}
        curves = {}
        cnodes = {}
        conns = []

        def _walk(p, end_p, cur_id=0, cur_type=""):
            while p <= end_p - hdr_sz:
                end_off, num_props, prop_len, name_len = struct.unpack_from(hdr_fmt, data, p)
                if end_off == 0 or end_off > end_p:
                    break
                name = data[p+hdr_sz:p+hdr_sz+name_len].decode("utf-8", errors="ignore")
                cp = p + hdr_sz + name_len
                props = []
                for _ in range(num_props):
                    v, cp = _read_prop(cp)
                    props.append(v)
                nid = cur_id
                ntype = cur_type
                if name == "Model" and len(props) >= 2 and isinstance(props[0], int):
                    nid = props[0]; ntype = "Model"
                    _raw_bn = props[1].decode("utf-8", errors="ignore") if isinstance(props[1], (bytes, bytearray)) else str(props[1])
                    bname = _raw_bn.split(chr(0))[0].split(":")[-1].strip()
                    models[nid] = {"name": bname, "parent": 0, "t": [0.0, 0.0, 0.0], "pre": [0.0, 0.0, 0.0], "r": [0.0, 0.0, 0.0]}
                elif name == "AnimationCurve" and len(props) >= 1 and isinstance(props[0], int):
                    nid = props[0]; ntype = "Curve"
                    curves[nid] = {"times": [], "vals": []}
                elif name == "AnimationCurveNode" and len(props) >= 1 and isinstance(props[0], int):
                    nid = props[0]; ntype = "CNode"
                    cnodes[nid] = {"dx": 0.0, "dy": 0.0, "dz": 0.0}
                elif name == "KeyTime" and ntype == "Curve" and props and isinstance(props[0], list):
                    curves[nid]["times"] = [t / 46186158000.0 for t in props[0]]
                elif name == "KeyValueFloat" and ntype == "Curve" and props and isinstance(props[0], list):
                    curves[nid]["vals"] = [float(v) for v in props[0]]
                elif name == "P" and len(props) >= 7 and isinstance(props[0], str):
                    pnm = props[0]
                    if ntype == "Model" and nid in models:
                        if pnm == "Lcl Translation":
                            models[nid]["t"] = [float(props[4]), float(props[5]), float(props[6])]
                        elif pnm == "Lcl Rotation":
                            models[nid]["r"] = [float(props[4]), float(props[5]), float(props[6])]
                        elif pnm == "PreRotation":
                            models[nid]["pre"] = [float(props[4]), float(props[5]), float(props[6])]
                    elif ntype == "CNode" and nid in cnodes and pnm in ("d|X", "d|Y", "d|Z"):
                        cnodes[nid][pnm.lower().replace("|", "")] = float(props[4])
                elif name == "C" and len(props) >= 3:
                    conns.append((str(props[0]), props[1], props[2], str(props[3]) if len(props) >= 4 else ""))
                if cp < end_off:
                    _walk(cp, end_off, nid, ntype)
                p = end_off

        _walk(27, n_bytes)

        # Связываем кости -> AnimationCurveNode -> AnimationCurve
        bone_tracks = {}
        cnode_to_bone = {}
        for ctype, src, dst, prop_lbl in conns:
            s_id = int(src) if isinstance(src, (int, float)) else 0
            d_id = int(dst) if isinstance(dst, (int, float)) else 0
            pl_s = prop_lbl.decode("utf-8", errors="ignore") if isinstance(prop_lbl, (bytes, bytearray)) else str(prop_lbl)
            pl_s = pl_s.split(chr(0))[0].strip()
            if ctype == "OO" and s_id in models and d_id in models:
                models[s_id]["parent"] = d_id
            elif ctype == "OP" and s_id in cnodes and d_id in models:
                cnode_to_bone[s_id] = (models[d_id]["name"], pl_s)
        for ctype, src, dst, prop_lbl in conns:
            s_id = int(src) if isinstance(src, (int, float)) else 0
            d_id = int(dst) if isinstance(dst, (int, float)) else 0
            pl_s = prop_lbl.decode("utf-8", errors="ignore") if isinstance(prop_lbl, (bytes, bytearray)) else str(prop_lbl)
            pl_s = pl_s.split(chr(0))[0].strip()
            if ctype == "OP" and s_id in curves and d_id in cnode_to_bone:
                bname, bprop = cnode_to_bone[d_id]
                ax = pl_s.lower().replace("d|", "")
                bone_tracks.setdefault(bname, {}).setdefault(bprop, {})[ax] = curves[s_id]

        dur = 0.0
        for bt in bone_tracks.values():
            for bp in bt.values():
                for cv in bp.values():
                    if cv["times"]:
                        dur = max(dur, cv["times"][-1])
        res = {"dur": max(0.1, dur), "models": models, "tracks": bone_tracks}
        _PEKAP_FBX_ANIM_CACHE[key] = res
        return res
    except Exception:
        _PEKAP_FBX_ANIM_CACHE[key] = None
        return None

def _eval_fbx_anim_pose(anim_data, t_sec):
    if not anim_data or not anim_data.get("tracks"):
        return {}
    dur = anim_data["dur"]
    t = t_sec % dur
    pose = {}
    for bname, props in anim_data["tracks"].items():
        b_out = {}
        for pnm, axes in props.items():
            vec = [0.0, 0.0, 0.0]
            for idx_a, ax in enumerate(("x", "y", "z")):
                cv = axes.get(ax)
                if not cv or not cv["times"]:
                    continue
                ts, vs = cv["times"], cv["vals"]
                if t <= ts[0]:
                    vec[idx_a] = vs[0]
                elif t >= ts[-1]:
                    vec[idx_a] = vs[-1]
                else:
                    lo, hi = 0, len(ts) - 1
                    while lo + 1 < hi:
                        mid = (lo + hi) // 2
                        if ts[mid] <= t: lo = mid
                        else: hi = mid
                    dt_s = max(1e-6, ts[hi] - ts[lo])
                    f = (t - ts[lo]) / dt_s
                    vec[idx_a] = vs[lo] + (vs[hi] - vs[lo]) * f
            b_out[pnm] = vec
        pose[bname] = b_out
    return pose

def _euler_xyz_to_mat3(rx_d, ry_d, rz_d, math_mod):
    rx, ry, rz = math_mod.radians(rx_d), math_mod.radians(ry_d), math_mod.radians(rz_d)
    cx, sx = math_mod.cos(rx), math_mod.sin(rx)
    cy, sy = math_mod.cos(ry), math_mod.sin(ry)
    cz, sz = math_mod.cos(rz), math_mod.sin(rz)
    # Rz * Ry * Rx (стандартный порядок вращения FBX Euler XYZ)
    return (
        (cz * cy, cz * sy * sx - sz * cx, cz * sy * cx + sz * sx),
        (sz * cy, sz * sy * sx + cz * cx, sz * sy * cx - cz * sx),
        (-sy,     cy * sx,                cy * cx)
    )

def _mat3_mul(A, B):
    return (
        (A[0][0]*B[0][0] + A[0][1]*B[1][0] + A[0][2]*B[2][0], A[0][0]*B[0][1] + A[0][1]*B[1][1] + A[0][2]*B[2][1], A[0][0]*B[0][2] + A[0][1]*B[1][2] + A[0][2]*B[2][2]),
        (A[1][0]*B[0][0] + A[1][1]*B[1][0] + A[1][2]*B[2][0], A[1][0]*B[0][1] + A[1][1]*B[1][1] + A[1][2]*B[2][1], A[1][0]*B[0][2] + A[1][1]*B[1][2] + A[1][2]*B[2][2]),
        (A[2][0]*B[0][0] + A[2][1]*B[1][0] + A[2][2]*B[2][0], A[2][0]*B[0][1] + A[2][1]*B[1][1] + A[2][2]*B[2][1], A[2][0]*B[0][2] + A[2][1]*B[1][2] + A[2][2]*B[2][2])
    )

def _mat3_transpose(M):
    return ((M[0][0], M[1][0], M[2][0]), (M[0][1], M[1][1], M[2][1]), (M[0][2], M[1][2], M[2][2]))

def _mat3_to_shader_euler(M, math_mod):
    # Извлекаем углы (rx, ry, rz) для функции rot3 шейдера (Rz * Ry * Rx)
    sy = max(-1.0, min(1.0, -M[2][0]))
    ry = math_mod.asin(sy)
    if abs(sy) < 0.9999:
        rx = math_mod.atan2(M[2][1], M[2][2])
        rz = math_mod.atan2(M[1][0], M[0][0])
    else:
        rx = math_mod.atan2(-M[1][2], M[1][1])
        rz = 0.0
    return (rx, ry, rz)

def _compute_real_fbx_bone_rots(anim_clip, pose_now, math_mod):
    # Вычисляем точные локальные матрицы M = R_pre * R_lcl(t) * R_bind_inv для каждой кости скелета Mixamo!
    b_rots = [(0.0, 0.0, 0.0)] * 7
    if not anim_clip or not pose_now:
        return b_rots
    models_by_name = {}
    for m_inf in anim_clip.get("models", {}).values():
        models_by_name[m_inf["name"]] = m_inf

    def _bone_delta_rot(bname, scale_w=1.0):
        m_inf = models_by_name.get(bname)
        r_cur = pose_now.get(bname, {}).get("Lcl Rotation")
        if not m_inf or not r_cur:
            return (0.0, 0.0, 0.0)
        pre = m_inf.get("pre", [0.0, 0.0, 0.0])
        r0 = m_inf.get("r", [0.0, 0.0, 0.0])
        R_pre = _euler_xyz_to_mat3(pre[0], pre[1], pre[2], math_mod)
        R_bind = _mat3_mul(R_pre, _euler_xyz_to_mat3(r0[0], r0[1], r0[2], math_mod))
        R_anim = _mat3_mul(R_pre, _euler_xyz_to_mat3(r_cur[0], r_cur[1], r_cur[2], math_mod))
        # Дельта-матрица в пространстве персонажа: R_anim * R_bind^T
        M_delta = _mat3_mul(R_anim, _mat3_transpose(R_bind))
        rx, ry, rz = _mat3_to_shader_euler(M_delta, math_mod)
        return (rx * scale_w, ry * scale_w, rz * scale_w)

    b_rots[1] = _bone_delta_rot("LeftUpLeg", 0.90)
    b_rots[2] = _bone_delta_rot("RightUpLeg", 0.90)
    b_rots[3] = _bone_delta_rot("LeftArm", 0.85)
    b_rots[4] = _bone_delta_rot("RightArm", 0.85)
    b_rots[5] = _bone_delta_rot("Head", 0.85)
    b_rots[6] = _bone_delta_rot("Spine", 0.75)
    return b_rots

def _blend_fbx_poses(p_from, p_to, alpha):
    if not p_from or alpha >= 0.999:
        return p_to
    if not p_to or alpha <= 0.001:
        return p_from
    out = {}
    all_bones = set(p_from.keys()) | set(p_to.keys())
    for bn in all_bones:
        b1 = p_from.get(bn, {})
        b2 = p_to.get(bn, {})
        b_res = {}
        for prop in set(b1.keys()) | set(b2.keys()):
            v1 = b1.get(prop, [0.0, 0.0, 0.0])
            v2 = b2.get(prop, [0.0, 0.0, 0.0])
            b_res[prop] = [v1[i] + (v2[i] - v1[i]) * alpha for i in range(3)]
        out[bn] = b_res
    return out

def _apply_fbx_bone_skinning(fbx_m, pose_now, math_mod, cut_head=False):
    import array
    base_arr = fbx_m.get("_arr_base")
    if base_arr is None:
        base_arr = array.array("f", fbx_m["floats"])
        fbx_m["_arr_base"] = base_arr
        groups = fbx_m.get("groups", [])
        is_head_list = fbx_m.get("is_head", [])
        n_v = len(base_arr) // 8
        la_idx, ra_idx, head_only_idxs = [], [], []
        for i in range(n_v):
            k = i * 8
            g = groups[i] if i < len(groups) else "Spine"
            if g in ("LeftArm", "LeftForeArm"): la_idx.append(k)
            elif g in ("RightArm", "RightForeArm"): ra_idx.append(k)
            if i < len(is_head_list) and is_head_list[i]:
                head_only_idxs.append(k)

        def _arm_piv(idxs, is_left):
            if not idxs: return (0.0, 0.65, 0.0)
            xs = [base_arr[k] for k in idxs]
            ys = [base_arr[k + 1] for k in idxs]
            zs = [base_arr[k + 2] for k in idxs]
            px0 = min(xs) if abs(min(xs)) < abs(max(xs)) else max(xs)
            return (px0, sum(ys) / len(ys), sum(zs) / len(zs))

        # Один раз при загрузке аккуратно опускаем руки из T-позы вдоль штанин
        def _drop_arm(idxs, piv):
            if not idxs: return
            ax = sum(base_arr[k] for k in idxs) / len(idxs) - piv[0]
            az = sum(base_arr[k + 2] for k in idxs) / len(idxs) - piv[2]
            if abs(ax) >= abs(az):
                ang = math_mod.radians(-64.0 if ax > 0 else 64.0)
                ca, sa = math_mod.cos(ang), math_mod.sin(ang)
                for k in idxs:
                    x, y = base_arr[k] - piv[0], base_arr[k + 1] - piv[1]
                    base_arr[k] = x * ca - y * sa + piv[0]
                    base_arr[k + 1] = x * sa + y * ca + piv[1]
            else:
                ang = math_mod.radians(64.0 if az > 0 else -64.0)
                ca, sa = math_mod.cos(ang), math_mod.sin(ang)
                for k in idxs:
                    y, z = base_arr[k + 1] - piv[1], base_arr[k + 2] - piv[2]
                    base_arr[k + 1] = y * ca - z * sa + piv[1]
                    base_arr[k + 2] = y * sa + z * ca + piv[2]

        _drop_arm(la_idx, _arm_piv(la_idx, True))
        _drop_arm(ra_idx, _arm_piv(ra_idx, False))
        fbx_m["_head_only_idx"] = head_only_idxs

    if not cut_head:
        return base_arr.tobytes()
    out = array.array("f", base_arr)
    for k in fbx_m.get("_head_only_idx", []):
        out[k] = 0.0
        out[k + 1] = 0.72
        out[k + 2] = 0.0
    return out.tobytes()


def _load_fbx_3d_mesh(path):
    path = _resolve_pekap_photo(path)
    if not path or not os.path.exists(path):
        return {"err": "файл не найден"}
    global _PEKAP_FBX_CACHE
    if "_PEKAP_FBX_CACHE" not in globals():
        _PEKAP_FBX_CACHE = {}
    key = os.path.normpath(path).lower()
    if key in _PEKAP_FBX_CACHE:
        return _PEKAP_FBX_CACHE[key]
    try:
        import zlib, struct, math, re, hashlib
        data = open(path, "rb").read()
        verts_raw = []
        poly_idx = []
        norms_raw = []
        uvs_raw = []
        uv_indices = []
        tex_blobs = []
        models = {}
        deformers = {}
        conns = []

        if data.startswith(b"Kaydara FBX Binary"):
            fbx_ver = struct.unpack_from("<I", data, 23)[0]
            is_64 = (fbx_ver >= 7500)
            hdr_sz = 25 if is_64 else 13
            hdr_fmt = "<QQQb" if is_64 else "<IIIb"
            n_bytes = len(data)

            def _read_prop(p):
                tc = chr(data[p]); p += 1
                if tc == "Y": return struct.unpack_from("<h", data, p)[0], p + 2
                if tc == "C": return bool(data[p]), p + 1
                if tc == "I": return struct.unpack_from("<i", data, p)[0], p + 4
                if tc == "F": return struct.unpack_from("<f", data, p)[0], p + 4
                if tc == "D": return struct.unpack_from("<d", data, p)[0], p + 8
                if tc == "L": return struct.unpack_from("<q", data, p)[0], p + 8
                if tc in ("S", "R"):
                    ln = struct.unpack_from("<I", data, p)[0]; p += 4
                    val = data[p:p+ln]
                    if tc == "S":
                        try: val = val.decode("utf-8", errors="ignore")
                        except Exception: pass
                    return val, p + ln
                if tc in ("f", "d", "l", "i", "b"):
                    arr_len, enc, comp_len = struct.unpack_from("<III", data, p); p += 12
                    raw = data[p:p+comp_len]; p += comp_len
                    if enc == 1:
                        raw = zlib.decompress(raw)
                    fmt_c = {"f": "f", "d": "d", "l": "q", "i": "i", "b": "B"}[tc]
                    return list(struct.unpack(f"<{arr_len}{fmt_c}", raw)), p
                return None, p

            def _walk_nodes(p, end_p, cur_id=0, cur_type=""):
                while p <= end_p - hdr_sz:
                    end_off, num_props, prop_len, name_len = struct.unpack_from(hdr_fmt, data, p)
                    if end_off == 0 or end_off > end_p:
                        break
                    name = data[p+hdr_sz:p+hdr_sz+name_len].decode("utf-8", errors="ignore")
                    cp = p + hdr_sz + name_len
                    props = []
                    for _ in range(num_props):
                        v, cp = _read_prop(cp)
                        props.append(v)
                    nid = cur_id
                    ntype = cur_type
                    if name == "Model" and len(props) >= 2 and isinstance(props[0], int):
                        nid = int(props[0]); ntype = "Model"
                        raw_n = props[1].decode("utf-8", errors="ignore") if isinstance(props[1], (bytes, bytearray)) else str(props[1])
                        models[nid] = raw_n.split(chr(0))[0].split(":")[-1].strip()
                    elif name == "Deformer" and len(props) >= 3 and isinstance(props[0], int):
                        nid = int(props[0]); ntype = "Deformer"
                        deformers[nid] = {"idxs": [], "wts": [], "bone": ""}
                    elif name == "Indexes" and ntype == "Deformer" and props and isinstance(props[0], list):
                        deformers[nid]["idxs"] = props[0]
                    elif name == "Weights" and ntype == "Deformer" and props and isinstance(props[0], list):
                        deformers[nid]["wts"] = props[0]
                    elif name == "C" and len(props) >= 3:
                        conns.append((str(props[0]), props[1], props[2]))
                    elif name == "Vertices" and props and isinstance(props[0], list) and len(props[0]) >= 9:
                        verts_raw.extend(props[0])
                    elif name == "PolygonVertexIndex" and props and isinstance(props[0], list) and len(props[0]) >= 3:
                        poly_idx.extend(props[0])
                    elif name == "Normals" and props and isinstance(props[0], list) and len(props[0]) >= 9:
                        norms_raw.extend(props[0])
                    elif name == "UV" and props and isinstance(props[0], list) and len(props[0]) >= 2 and not uvs_raw:
                        uvs_raw.extend(props[0])
                    elif name == "UVIndex" and props and isinstance(props[0], list) and len(props[0]) >= 3 and not uv_indices:
                        uv_indices.extend(props[0])
                    elif name == "Content" and props and isinstance(props[0], (bytes, bytearray)) and len(props[0]) > 256:
                        tex_blobs.append(bytes(props[0]))
                    if cp < end_off:
                        _walk_nodes(cp, end_off, nid, ntype)
                    p = end_off

            _walk_nodes(27, n_bytes)

        if len(verts_raw) < 9 or len(poly_idx) < 3:
            res_err = {"err": "в FBX нет 3D-меша"}
            _PEKAP_FBX_CACHE[key] = res_err
            return res_err

        # Связываем Deformer Cluster -> Bone Model и собираем карту весов каждой вершины!
        for ctype, src, dst in conns:
            s_id = int(src) if isinstance(src, (int, float)) else 0
            d_id = int(dst) if isinstance(dst, (int, float)) else 0
            if ctype == "OO" and s_id in models and d_id in deformers:
                deformers[d_id]["bone"] = models[s_id]

        n_pts = len(verts_raw) // 3
        vert_bone_groups = ["Spine"] * n_pts
        vert_best_w = [0.0] * n_pts
        head_vert_set = set()

        def _map_bone_group(bn):
            bl = bn.lower()
            if "head" in bl: return "Head"
            if "neck" in bl: return "Neck"
            if "leftarm" in bl or "leftshoulder" in bl: return "LeftArm"
            if "leftforearm" in bl or "lefthand" in bl or "leftfinger" in bl or "leftthumb" in bl or "leftindex" in bl or "leftmiddle" in bl or "leftring" in bl or "leftpinky" in bl: return "LeftForeArm"
            if "rightarm" in bl or "rightshoulder" in bl: return "RightArm"
            if "rightforearm" in bl or "righthand" in bl or "rightfinger" in bl or "rightthumb" in bl or "rightindex" in bl or "rightmiddle" in bl or "rightring" in bl or "rightpinky" in bl: return "RightForeArm"
            if "leftupleg" in bl: return "LeftUpLeg"
            if "leftleg" in bl or "leftfoot" in bl or "lefttoe" in bl: return "LeftLeg"
            if "rightupleg" in bl: return "RightUpLeg"
            if "rightleg" in bl or "rightfoot" in bl or "righttoe" in bl: return "RightLeg"
            return "Spine"

        for df in deformers.values():
            bn = df.get("bone", "")
            if not bn or not df["idxs"]: continue
            grp = _map_bone_group(bn)
            is_head_b = ("head" in bn.lower())
            for vi, wt in zip(df["idxs"], df["wts"]):
                if 0 <= vi < n_pts:
                    if is_head_b and wt > 0.30:
                        head_vert_set.add(vi)
                    if wt > vert_best_w[vi]:
                        vert_best_w[vi] = wt
                        vert_bone_groups[vi] = grp

        emb_tex_path = ""
        if tex_blobs:
            def _pick_albedo_blob(blobs):
                from PySide6.QtGui import QImage
                best_b, best_score = blobs[0], -1.0
                for b_it in blobs:
                    im = QImage.fromData(b_it)
                    if im.isNull(): continue
                    sm = im.scaled(32, 32)
                    r_sum = g_sum = b_sum = diff_rg = 0.0
                    for yy in range(sm.height()):
                        for xx in range(sm.width()):
                            col = sm.pixelColor(xx, yy)
                            r_sum += col.red(); g_sum += col.green(); b_sum += col.blue()
                            diff_rg += abs(col.red() - col.green()) + abs(col.red() - col.blue())
                    cnt_p = max(1, sm.width() * sm.height())
                    avg_b = b_sum / cnt_p
                    avg_r = r_sum / cnt_p
                    is_norm = (avg_b > 190 and 105 < avg_r < 155)
                    score = (diff_rg / cnt_p) * (0.05 if is_norm else 1.0) + (len(b_it) / 1e7)
                    if score > best_score:
                        best_score = score
                        best_b = b_it
                return best_b
            best_blob = _pick_albedo_blob(tex_blobs)
            ext_t = ".jpg" if best_blob[:3] == bytes([0xFF, 0xD8, 0xFF]) else ".png"
            h_nm = hashlib.md5(key.encode("utf-8")).hexdigest()[:10]
            cache_dir = os.path.join(os.path.expanduser("~"), ".pekap_fbx_tex")
            os.makedirs(cache_dir, exist_ok=True)
            emb_tex_path = os.path.join(cache_dir, f"fbx_tex_{h_nm}{ext_t}")
            if not os.path.exists(emb_tex_path):
                from PySide6.QtGui import QImage
                im_s = QImage.fromData(best_blob)
                if not im_s.isNull() and max(im_s.width(), im_s.height()) > 1024:
                    im_s = im_s.scaled(1024, 1024, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                    im_s.save(emb_tex_path, "PNG")
                else:
                    open(emb_tex_path, "wb").write(best_blob)

        pts = [(verts_raw[i], verts_raw[i+1], verts_raw[i+2]) for i in range(0, len(verts_raw) - 2, 3)]
        min_x = min(p[0] for p in pts); max_x = max(p[0] for p in pts)
        min_y = min(p[1] for p in pts); max_y = max(p[1] for p in pts)
        min_z = min(p[2] for p in pts); max_z = max(p[2] for p in pts)
        cx, cz = (min_x + max_x) * 0.5, (min_z + max_z) * 0.5
        span_y = max(1e-4, max_y - min_y)
        span_xz = max(1e-4, max(max_x - min_x, max_z - min_z))
        norm_pts = [((p[0] - cx) / span_y, (p[1] - min_y) / span_y, (p[2] - cz) / span_y) for p in pts]

        # Кодируем ID кости в v_val со смещением +10.0 * bone_id (0=тело/низ, 1=лев.нога, 2=прав.нога, 3=лев.рука, 4=прав.рука, 5=голова, 6=спина),
        # чтобы не менять stride=32 и считать вращение костей прямо на видеокарте (GPU) за 0.01 мс!
        bone_id_map = {
            "LeftUpLeg": 1, "LeftLeg": 1,
            "RightUpLeg": 2, "RightLeg": 2,
            "LeftArm": 3, "LeftForeArm": 3,
            "RightArm": 4, "RightForeArm": 4,
            "Head": 5, "Neck": 5,
            "Spine": 6,
        }
        piv_sums = [[0.0, 0.0, 0.0, 0] for _ in range(7)]
        piv_min_y = [999.0] * 7
        piv_max_y = [-999.0] * 7
        for vi_p, (px_p, py_p, pz_p) in enumerate(norm_pts):
            bid = bone_id_map.get(vert_bone_groups[vi_p] if vi_p < len(vert_bone_groups) else "Spine", 0)
            piv_sums[bid][0] += px_p; piv_sums[bid][1] += py_p; piv_sums[bid][2] += pz_p; piv_sums[bid][3] += 1
            if py_p < piv_min_y[bid]: piv_min_y[bid] = py_p
            if py_p > piv_max_y[bid]: piv_max_y[bid] = py_p
        bone_pivots = [(0.0, 0.5, 0.0)] * 7
        for b_i in range(7):
            cnt_b = max(1, piv_sums[b_i][3])
            cx_b, cy_b, cz_b = piv_sums[b_i][0]/cnt_b, piv_sums[b_i][1]/cnt_b, piv_sums[b_i][2]/cnt_b
            if b_i in (1, 2): cy_b = piv_max_y[b_i] if piv_max_y[b_i] > -900 else 0.46
            elif b_i in (3, 4): cy_b = (piv_max_y[b_i] - (piv_max_y[b_i] - piv_min_y[b_i]) * 0.15) if piv_max_y[b_i] > -900 else 0.65
            elif b_i in (5, 6): cy_b = piv_min_y[b_i] if piv_min_y[b_i] < 900 else 0.50
            bone_pivots[b_i] = (cx_b, cy_b, cz_b)
        tri_buf, tri_groups, tri_is_head = [], [], []
        poly, pvi_cursor = [], 0
        for raw_idx in poly_idx:
            is_end = (raw_idx < 0)
            v_idx = (~raw_idx) if is_end else raw_idx
            poly.append((v_idx, pvi_cursor)); pvi_cursor += 1
            if is_end:
                if len(poly) >= 3:
                    for t_i in range(1, len(poly) - 1):
                        tri = (poly[0], poly[t_i], poly[t_i + 1])
                        p0, p1, p2 = norm_pts[tri[0][0]], norm_pts[tri[1][0]], norm_pts[tri[2][0]]
                        ux, uy, uz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
                        vx, vy, vz = p2[0] - p0[0], p2[1] - p0[1], p2[2] - p0[2]
                        fnx, fny, fnz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
                        fl = self.math.hypot(fnx, fny, fnz) or 1.0
                        fn = (fnx / fl, fny / fl, fnz / fl)
                        for v_i, c_i in tri:
                            px, py, pz = norm_pts[v_i]
                            if len(norms_raw) >= (c_i + 1) * 3:
                                nx, ny, nz = norms_raw[c_i*3], norms_raw[c_i*3+1], norms_raw[c_i*3+2]
                                nl = self.math.hypot(nx, ny, nz) or 1.0
                                nx, ny, nz = nx / nl, ny / nl, nz / nl
                            else:
                                nx, ny, nz = fn
                            u_val, v_val = 0.0, 0.0
                            if uvs_raw:
                                ui = uv_indices[c_i] if c_i < len(uv_indices) else (v_i if (v_i + 1) * 2 <= len(uvs_raw) else c_i)
                                if 0 <= ui and (ui * 2 + 1) < len(uvs_raw):
                                    u_val = float(uvs_raw[ui * 2])
                                    v_val = 1.0 - float(uvs_raw[ui * 2 + 1])
                            bid_v = bone_id_map.get(vert_bone_groups[v_i] if v_i < len(vert_bone_groups) else "Spine", 0)
                            v_packed = (v_val % 1.0) + float(bid_v) * 10.0
                            tri_buf.extend((px, py, pz, nx, ny, nz, u_val, v_packed))
                            tri_groups.append(vert_bone_groups[v_i] if v_i < len(vert_bone_groups) else "Spine")
                            tri_is_head.append(v_i in head_vert_set)
                poly.clear()
        if not tri_buf:
            res_err = {"err": "пустая геометрия FBX"}
            _PEKAP_FBX_CACHE[key] = res_err
            return res_err
        res = {"floats": tri_buf, "groups": tri_groups, "is_head": tri_is_head, "pivots": bone_pivots, "count": len(tri_buf) // 8, "stride": 32, "tex_path": emb_tex_path, "vbo": None}
        _PEKAP_FBX_CACHE[key] = res
        return res
    except Exception as ex:
        res_err = {"err": f"ошибка FBX: {ex}"}
        _PEKAP_FBX_CACHE[key] = res_err
        return res_err


def _pekap_normalize_free_syntax(raw_line):
    import re
    s = (raw_line or "").strip()
    if not s or s.startswith("//") or s.startswith("??") or "=" in s.split()[0:2]:
        return raw_line
    # ?? ??????? ??? ???????????? pska -...- top top
    if re.match(r"^pska\s+-", s, re.I) and "top top" in s.lower():
        return raw_line
    # 1) ???? pska ????? ? ???????? ??? ? ????? ????? (????????: "Chel RChed 15 pska Chel [an >= 300]" ??? "Chel Dipant 0.58 pska Chel ~> pekstand/2")
    m_mid_pska = re.search(r"\bpska\b\s*(.+)$", s, re.I)
    if m_mid_pska and m_mid_pska.start() > 0:
        act_part = s[:m_mid_pska.start()].strip().rstrip(",").strip()
        cond_part = m_mid_pska.group(1).strip()
        # ???? ? ????? ??????? ????????? "varysh ...", ????????
        m_var = re.search(r"\bvarysh\b\s*(.+)$", cond_part, re.I)
        var_part = ""
        if m_var:
            var_part = " varysh " + _pekap_normalize_free_syntax(m_var.group(1).strip())
            cond_part = cond_part[:m_var.start()].strip()
        cond_part = cond_part.strip("-").strip()
        act_norm = _pekap_normalize_free_syntax(act_part)
        return f"pska -{cond_part}- top top {act_norm}{var_part}"

    # 2) ???? ? ?????? ??? Ped/Pid/Dip/Pektin/Vamz/pska ? ?????? ?????? ?????? + ???????? (???????? "sPektr #ff0000 pekstand/2" ??? "Chel RChed 15")
    if not re.match(r"^(?:Ped|Pid|Dip|Pektin|Vamz|Seksha|pska|Kropid|pereGrand|Ako|Psianuna|Pedmir|PedmirGitik|Pedmirvijma|PedmirBotik|pedmirPromt|print|Blog|Grand|Skriped|Reped|_)\b", s, re.I):
        m_subj = re.search(r"\b(chel(?:_\d+)?|(?:pekstand|pekbatch|bis|kojacha|recpek|pecpek|lusjura|raoba|kovirnez|chelandgo)(?:/\d+)?)\b", s, re.I)
        if m_subj:
            subj = m_subj.group(1)
            rest_words = (s[:m_subj.start()] + " " + s[m_subj.end():]).strip()
            rest_words = " ".join(rest_words.split())
            if rest_words:
                return f"Dip {subj} {rest_words}"
    return raw_line

def _pekap_resolve_bag_file(raw_fn, bags_dir=""):
    import os
    fn = (raw_fn or "").strip().strip('"').strip("'")
    if not fn:
        return ""
    if not fn.lower().endswith(".pekap") and "." not in os.path.basename(fn):
        fn += ".pekap"
    cands = [fn]
    if bags_dir:
        cands.append(os.path.join(bags_dir, fn))
    cands.extend([
        os.path.join(r"D:\PEKAP\Desktop", fn),
        os.path.join(r"D:\PEKAP", fn),
        os.path.join(os.path.expanduser("~"), "Desktop", fn),
    ])
    for c in cands:
        if os.path.isfile(c):
            return c
    return ""

def _pekap_unfold_bags(code_str, bags_dir="", _seen=None, _is_root=True):
    import os, re
    if _seen is None:
        _seen = set()
    out = []
    for ln in code_str.splitlines():
        st = ln.strip()
        # ??????? 1: Pektin Pachka "???????.pekap" (?????????? ??????? ? ???)
        m_b1 = re.match(r'^(?:Pektin|Ped|Dip)\s+Pachka\s+"([^"]+)"\s*$', st, re.I)
        # ??????? 2: Pektin pekstand/2 Pachka "?????.pekap" (?????? ?? ?????????? ??????, self -> pekstand/2)
        m_b2 = re.match(r'^(?:Pektin|Ped|Dip)\s+(\S+)\s+Pachka\s+"([^"]+)"\s*$', st, re.I)
        if m_b1 or m_b2:
            self_tag = m_b2.group(1).strip() if m_b2 else ""
            raw_f = (m_b1.group(1) if m_b1 else m_b2.group(2)).strip()
            fp = _pekap_resolve_bag_file(raw_f, bags_dir)
            if fp:
                norm_k = (os.path.normpath(fp).lower(), self_tag.lower()); _seen.add((os.path.normpath(fp).lower(), ""))
                if norm_k not in _seen:
                    _seen.add(norm_k)
                    bag_txt = open(fp, encoding="utf-8-sig").read()
                    if self_tag:
                        bag_txt = re.sub(r"\bself\b", self_tag, bag_txt, flags=re.I)
                    out.append(f"// --- [МЕШОЧЕК: {os.path.basename(fp)}] ---")
                    out.append(_pekap_unfold_bags(bag_txt, os.path.dirname(fp), _seen, _is_root=False))
                continue
        out.append(ln)
    if _is_root and bags_dir and os.path.isdir(bags_dir):
        for fn_auto in sorted(os.listdir(bags_dir)):
            if fn_auto.lower().endswith(".pekap") and fn_auto.lower() != "main.pekap":
                fp_auto = os.path.join(bags_dir, fn_auto)
                norm_auto = (os.path.normpath(fp_auto).lower(), "")
                if norm_auto not in _seen and not any(k[0] == norm_auto[0] for k in _seen) and os.path.isfile(fp_auto):
                    _seen.add(norm_auto)
                    bag_auto_txt = open(fp_auto, encoding="utf-8-sig").read()
                    out.append(f"// --- [\u0410\u0412\u0422\u041e-\u041c\u0415\u0428\u041e\u0427\u0415\u041a: {fn_auto}] ---")
                    out.append(_pekap_unfold_bags(bag_auto_txt, bags_dir, _seen, _is_root=False))
    return "\n".join(out)

def _pekap_pachka_kv(raw_path, mode, var_name="", vars_dict=None, macros_dict=None):
    import os
    p = raw_path.strip()
    if macros_dict and p.lower() in macros_dict:
        p = macros_dict[p.lower()].strip()
    if len(p) >= 2 and p[0] in ('"', "'") and p[-1] == p[0]:
        p = p[1:-1]
    if vars_dict:
        for vk, vv in vars_dict.items():
            p = p.replace(vk, str(vv))
    if not os.path.isabs(p):
        p = os.path.join(r"D:\PEKAP", p)
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    data = {}
    if os.path.exists(p):
        try:
            for ln in open(p, encoding="utf-8-sig"):
                s = ln.strip()
                if "=" in s and not s.startswith("//"):
                    k_f, v_f = [x.strip() for x in s.split("=", 1)]
                    if k_f:
                        try:
                            fv = float(v_f)
                            data[k_f] = int(fv) if fv.is_integer() else fv
                        except Exception:
                            data[k_f] = v_f
        except Exception:
            pass
    if mode == "save" and var_name and vars_dict is not None:
        vn = " ".join(var_name.split())
        if vn in vars_dict:
            data[vn] = vars_dict[vn]
        with open(p, "w", encoding="utf-8") as wf:
            for k_w, v_w in data.items():
                wf.write(f"{k_w} = {v_w}\n")
    elif mode == "load_one" and var_name and vars_dict is not None:
        vn = " ".join(var_name.split())
        if vn in data:
            vars_dict[vn] = data[vn]
    elif mode == "load_all" and vars_dict is not None:
        for k_a, v_a in data.items():
            vars_dict[k_a] = v_a

def _play_pekap_skriped_note(note_tok, dur_sec=1.0, vol=0.85, oct_shift=0):
    import os, math, struct
    from PySide6.QtMultimedia import QAudioSink, QAudioFormat, QMediaDevices, QAudioDecoder
    from PySide6.QtCore import QBuffer, QByteArray, QIODevice, QUrl, QEventLoop, QTimer
    dev = QMediaDevices.defaultAudioOutput()
    if dev.isNull():
        return
    tok = str(note_tok).strip().lstrip("&").strip().lower()
    oct1_hz = {
        "om": 261.63, "c": 261.63,
        "di": 293.66, "d": 293.66,
        "pe": 329.63, "e": 329.63,
        "li": 349.23, "f": 349.23,
        "mo": 392.00, "g": 392.00,
        "tu": 440.00, "a": 440.00,
        "je": 493.88, "b": 493.88, "h": 493.88,
    }
    if tok in oct1_hz:
        freq = oct1_hz[tok] * (2.0 ** int(oct_shift))
    else:
        try:
            freq = float(tok) * (2.0 ** int(oct_shift))
        except Exception:
            freq = 329.63 * (2.0 ** int(oct_shift))
    freq = max(20.0, min(4000.0, freq))
    d_sec = max(0.05, min(30.0, float(dur_sec)))
    v_gain = max(0.05, min(1.0, float(vol)))

    # ????????? ? ???????? ???????? ????????? ?????? ?????? ????? Yamaha C5
    global _PEKAP_PIANO_SAMPLES
    if "_PEKAP_PIANO_SAMPLES" not in globals():
        _PEKAP_PIANO_SAMPLES = {}
    piano_dir = r"D:\PEKAP\PEKAP_Sounds\piano"
    sample_table = [
        ("A0.mp3", 27.50), ("C1.mp3", 32.70), ("Ds1.mp3", 38.89), ("Fs1.mp3", 46.25),
        ("A1.mp3", 55.00), ("C2.mp3", 65.41), ("Ds2.mp3", 77.78), ("Fs2.mp3", 92.50),
        ("A2.mp3", 110.00), ("C3.mp3", 130.81), ("Ds3.mp3", 155.56), ("Fs3.mp3", 185.00),
        ("A3.mp3", 220.00), ("C4.mp3", 261.63), ("Ds4.mp3", 311.13), ("Fs4.mp3", 369.99),
        ("A4.mp3", 440.00), ("C5.mp3", 523.25), ("A5.mp3", 880.00),
    ]
    avail = [(os.path.join(piano_dir, fn), f0) for fn, f0 in sample_table if os.path.exists(os.path.join(piano_dir, fn))]
    if avail:
        best_fp, base_f = min(avail, key=lambda it: abs(math.log2(freq / it[1])))
        if best_fp not in _PEKAP_PIANO_SAMPLES:
            dec = QAudioDecoder()
            fmt_d = QAudioFormat()
            fmt_d.setSampleRate(44100)
            fmt_d.setChannelCount(2)
            fmt_d.setSampleFormat(QAudioFormat.SampleFormat.Int16)
            dec.setAudioFormat(fmt_d)
            dec.setSource(QUrl.fromLocalFile(best_fp))
            chunks = bytearray()
            loop = QEventLoop()
            def _on_buf():
                b = dec.read()
                if b.isValid():
                    chunks.extend(bytes(b.data()))
            dec.bufferReady.connect(_on_buf)
            dec.finished.connect(loop.quit)
            dec.error.connect(lambda _: loop.quit())
            QTimer.singleShot(2500, loop.quit)
            dec.start()
            t_dl0 = time.monotonic()
            while dec.isDecoding() and (time.monotonic() - t_dl0) < 0.35:
                QApplication.processEvents()
            if len(chunks) > 4000:
                n_s = len(chunks) // 4
                unp = struct.unpack(f"<{n_s * 2}h", bytes(chunks[:n_s * 4]))
                _PEKAP_PIANO_SAMPLES[best_fp] = (unp[0::2], unp[1::2])
            else:
                _PEKAP_PIANO_SAMPLES[best_fp] = None

        smp_pair = _PEKAP_PIANO_SAMPLES.get(best_fp)
        if smp_pair is not None:
            left_s, right_s = smp_pair
            ratio = freq / base_f
            sr = 44100
            out_len = min(int(sr * d_sec), int((len(left_s) - 2) / max(0.25, ratio)))
            if out_len > 200:
                pcm = bytearray()
                rel_smp = int(sr * 0.045)
                for i in range(out_len):
                    pos = i * ratio
                    idx = int(pos)
                    frac = pos - idx
                    l_v = left_s[idx] + (left_s[idx + 1] - left_s[idx]) * frac
                    r_v = right_s[idx] + (right_s[idx + 1] - right_s[idx]) * frac
                    env = min(1.0, (out_len - i) / float(max(1, rel_smp))) * v_gain
                    pcm += struct.pack("<hh", int(max(-32767, min(32767, l_v * env))), int(max(-32767, min(32767, r_v * env))))
                fmt = QAudioFormat()
                fmt.setSampleRate(sr)
                fmt.setChannelCount(2)
                fmt.setSampleFormat(QAudioFormat.SampleFormat.Int16)
                qba = QByteArray(bytes(pcm))
                qbuf = QBuffer(qba)
                qbuf.open(QIODevice.OpenModeFlag.ReadOnly)
                sink = QAudioSink(dev, fmt)
                sink.setVolume(v_gain)
                sink._qba_ref = qba
                sink._qbuf_ref = qbuf
                sink.start(qbuf)
                global _PEKAP_AUDIO_SINKS
                if "_PEKAP_AUDIO_SINKS" not in globals():
                    _PEKAP_AUDIO_SINKS = []
                _PEKAP_AUDIO_SINKS.append(sink)
                if len(_PEKAP_AUDIO_SINKS) > 16:
                    old_s = _PEKAP_AUDIO_SINKS.pop(0)
                    old_s.stop()
                    old_s.deleteLater()
                return

    sr = 44100
    n_smp = max(440, int(sr * d_sec))
    pcm = bytearray()
    two_pi = 2.0 * math.pi
    for i in range(n_smp):
        t = i / float(sr)
        env = min(1.0, t / 0.005) * math.exp(-1.8 * (t / max(0.3, d_sec))) * min(1.0, (n_smp - i) / float(sr * 0.04))
        val = (math.sin(two_pi * freq * t) * 0.55 + math.sin(two_pi * freq * 2.0 * t) * 0.30 * math.exp(-2.4 * t) + math.sin(two_pi * freq * 3.0 * t) * 0.15 * math.exp(-3.6 * t)) * env * v_gain
        s16 = int(max(-32767, min(32767, val * 32767)))
        pcm += struct.pack("<hh", s16, s16)
    fmt = QAudioFormat()
    fmt.setSampleRate(sr); fmt.setChannelCount(2); fmt.setSampleFormat(QAudioFormat.SampleFormat.Int16)
    qba = QByteArray(bytes(pcm)); qbuf = QBuffer(qba); qbuf.open(QIODevice.OpenModeFlag.ReadOnly)
    sink = QAudioSink(dev, fmt); sink.setVolume(v_gain); sink._qba_ref = qba; sink._qbuf_ref = qbuf; sink.start(qbuf)
    if "_PEKAP_AUDIO_SINKS" not in globals(): _PEKAP_AUDIO_SINKS = []
    _PEKAP_AUDIO_SINKS.append(sink)

def _play_pekap_sound_pooled(path, vol=0.85):
    path = _resolve_pekap_photo(path)
    if not path or not os.path.exists(path) or float(vol) <= 0.0:
        return
    try:
        import wave, struct
        from PySide6.QtMultimedia import QAudioSink, QAudioFormat, QMediaDevices
        dev = QMediaDevices.defaultAudioOutput()
        if dev.isNull():
            return
        global _PEKAP_WAV_PCM, _PEKAP_AUDIO_SINKS
        if "_PEKAP_WAV_PCM" not in globals():
            _PEKAP_WAV_PCM = {}
        if "_PEKAP_AUDIO_SINKS" not in globals():
            _PEKAP_AUDIO_SINKS = []
        key = os.path.normpath(path).lower()
        info = _PEKAP_WAV_PCM.get(key)
        if info is None:
            with wave.open(path, "rb") as wf:
                ch = wf.getnchannels()
                sr = wf.getframerate()
                sw = wf.getsampwidth()
                raw = wf.readframes(wf.getnframes())
            if sw == 2:
                pcm = raw
            elif sw == 1:
                arr = [(b - 128) << 8 for b in raw]
                pcm = struct.pack(f"<{len(arr)}h", *arr)
            elif sw == 3:
                arr = [int.from_bytes(raw[i:i+3], "little", signed=True) >> 8 for i in range(0, len(raw), 3)]
                pcm = struct.pack(f"<{len(arr)}h", *arr)
            elif sw == 4:
                arr = [int.from_bytes(raw[i:i+4], "little", signed=True) >> 16 for i in range(0, len(raw), 4)]
                pcm = struct.pack(f"<{len(arr)}h", *arr)
            else:
                pcm = raw
            info = (ch, sr, pcm)
            _PEKAP_WAV_PCM[key] = info
        ch, sr, pcm = info
        fmt = QAudioFormat()
        fmt.setSampleRate(sr)
        fmt.setChannelCount(ch)
        fmt.setSampleFormat(QAudioFormat.SampleFormat.Int16)
        sink = QAudioSink(dev, fmt)
        sink.setBufferSize(len(pcm) + 4096)
        sink.setVolume(max(0.01, min(1.0, float(vol))))
        io_dev = sink.start()
        if io_dev:
            io_dev.write(pcm)
        _PEKAP_AUDIO_SINKS.append(sink)
        if len(_PEKAP_AUDIO_SINKS) > 16:
            old_s = _PEKAP_AUDIO_SINKS.pop(0)
            old_s.stop()
            old_s.deleteLater()
    except Exception:
        pass

def _stop_all_pekap_sounds():
    global _PEKAP_AUDIO_SINKS
    for _sk in list(globals().get("_PEKAP_AUDIO_SINKS", [])):
        try:
            _sk.reset()
            _sk.stop()
            _sk.deleteLater()
        except Exception:
            pass
    _PEKAP_AUDIO_SINKS = []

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

SAVE_STATE = r"D:\\PEKAP\\pekap_autosave.json"

DEFAULT_RULES = [
    ("Pedmir {w} {h}", "\u0441\u043e\u0437\u0434\u0430\u0435\u0442 \u043c\u0438\u0440 \u0440\u0430\u0437\u043c\u0435\u0440\u043e\u043c {w} \u043d\u0430 {h}"),
    ("Ped Chel", "\u0435\u0441\u043b\u0438 \u043f\u0438\u0448\u0435\u0442\u0441\u044f \u043f\u043e\u0441\u043b\u0435 Ped \u0442\u043e \u0441\u043e\u0437\u0434\u0430\u0435\u0442 \u043d\u0430 \u043a\u0430\u0440\u0442\u0443 \u0447\u0435\u043b\u043e\u0432\u0435\u0447\u043a\u0430"),
    ("Ped Chel [{x} {y}]", "\u0441\u043e\u0437\u0434\u0430\u0435\u0442 \u043d\u0430 \u043a\u0430\u0440\u0442\u0443 \u0447\u0435\u043b\u043e\u0432\u0435\u0447\u043a\u0430 \u0432 \u043a\u043e\u043e\u0440\u0434\u0438\u043d\u0430\u0442\u0430\u0445 [{x} {y}]"),
    ("Ped Chel {n}", "\u0421\u043e\u0437\u0434\u0430\u0435\u0442 \u0432 Pedmir {n} \u0447\u0435\u043b\u043e\u0432\u0435\u0447\u043a\u043e\u0432"),
    ("Ped ChelHP H{hp}P [{x} {y}] dipaut ({sec}) Pid {target}", "\u0421\u043e\u0437\u0434\u0430\u043d\u0438\u0435 ChelHP \u0441\u043e H{hp}P \u043f\u043e \u043a\u043e\u043e\u0440\u0434\u0438\u043d\u0430\u0442\u0430\u043c [{x} {y}] \u0438 \u0443\u0434\u0430\u043b\u0435\u043d\u0438\u0435 {target} \u0447\u0435\u0440\u0435\u0437 ({sec}) \u0441\u0435\u043a\u0443\u043d\u0434"),
    ("Ped ChelHP H{hp}P [{x} {y}]", "\u0441\u043e\u0437\u0434\u0430\u0442\u044c \u043f\u043e\u043b\u043e\u0441\u043a\u0443 \u0437\u0434\u043e\u0440\u043e\u0432\u044c\u044f \u0441\u043e \u0437\u043d\u0430\u0447\u0435\u043d\u0438\u0435\u043c {hp} \u0432 \u043a\u043e\u043e\u0440\u0434\u0438\u043d\u0430\u0442\u0430\u0445 [{x} {y}]"),
    ("Ped ChelHP H{hp}P", "\u0441\u043e\u0437\u0434\u0430\u0442\u044c \u043f\u043e\u043b\u043e\u0441\u043a\u0443 \u0437\u0434\u043e\u0440\u043e\u0432\u044c\u044f \u0441\u043e \u0437\u043d\u0430\u0447\u0435\u043d\u0438\u0435\u043c {hp}"),
    ("Dip ChelHP H{hp}P", "\u0438\u0437\u043c\u0435\u043d\u0438\u0442\u044c \u043f\u043e\u043b\u043e\u0441\u043a\u0443 \u0437\u0434\u043e\u0440\u043e\u0432\u044c\u044f \u043d\u0430 {hp} \u0435\u0434\u0438\u043d\u0438\u0446"),
    ("Pid {name}", "\u0443\u0434\u0430\u043b\u0438\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442 {name}"),
    ("print {text}", "\u0432\u044b\u0432\u0435\u0441\u0442\u0438 \u043d\u0430 \u044d\u043a\u0440\u0430\u043d {text}"),("Dip Dekped tusa {power} ({sec})", "\u0442\u0440\u044f\u0441\u043a\u0430 \u0432\u0441\u0435\u0433\u043e \u043e\u043a\u043d\u0430 \u043d\u0430 \u044d\u043a\u0440\u0430\u043d\u0435 \u043c\u043e\u0449\u043d\u043e\u0441\u0442\u044c\u044e {power} \u0432 \u0442\u0435\u0447\u0435\u043d\u0438\u0435 ({sec}) \u0441\u0435\u043a\u0443\u043d\u0434"),("Dip tusa {target} {power} ({sec})", "\u0442\u0440\u044f\u0441\u043a\u0430 \u043e\u0431\u044a\u0435\u043a\u0442\u0430 {target} \u043c\u043e\u0449\u043d\u043e\u0441\u0442\u044c\u044e {power} \u0432 \u0442\u0435\u0447\u0435\u043d\u0438\u0435 ({sec}) \u0441\u0435\u043a\u0443\u043d\u0434"),("Dip tusa {power} ({sec})", "\u0442\u0440\u044f\u0441\u043a\u0430 \u043c\u0438\u0440\u0430 \u043c\u043e\u0449\u043d\u043e\u0441\u0442\u044c\u044e {power} \u0432 \u0442\u0435\u0447\u0435\u043d\u0438\u0435 ({sec}) \u0441\u0435\u043a\u0443\u043d\u0434")]

class CherknutDialog(QDialog):
    def __init__(self, word, existing, on_done):
        super().__init__()
        self.setWindowTitle(f"Cherknut \u2014 \u041d\u0430\u0440\u0438\u0441\u0443\u0439: {word}")
        self.setFixedSize(300, 350)
        self.setStyleSheet("background:#000;color:#fff;font-family:Consolas,monospace")
        self.strokes = [list(s) for s in existing] if existing else []
        self.cur = []
        lay = QVBoxLayout(self)
        lay.addWidget(QLabel(f"\u0420\u0438\u0441\u0443\u0439 \u043c\u044b\u0448\u043a\u043e\u0439 \u0432\u0438\u0434 \u0434\u043b\u044f \xab{word}\xbb:"))
        self.pad = QWidget(); self.pad.setFixedSize(276, 260)
        self.pad.paintEvent = self._paint_pad
        self.pad.mousePressEvent = self._mp
        self.pad.mouseMoveEvent = self._mm
        self.pad.mouseReleaseEvent = self._mr
        lay.addWidget(self.pad)
        row = QHBoxLayout()
        b_clr = QPushButton("\u041e\u0447\u0438\u0441\u0442\u0438\u0442\u044c"); b_ok = QPushButton("\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u0432\u0438\u0434")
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
        base = ["\u0441\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442", "\u043f\u043e\u043b\u043e\u0441\u043a\u0430 \u0437\u0434\u043e\u0440\u043e\u0432\u044c\u044f", "\u0437\u043d\u0430\u0447\u0435\u043d\u0438\u0435 \u0437\u0434\u043e\u0440\u043e\u0432\u044c\u044f", "\u043a\u043e\u043e\u0440\u0434\u0438\u043d\u0430\u0442\u044b [X Y]", "\u0443\u0434\u0430\u043b\u0438\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442", "\u0432\u044b\u0432\u0435\u0441\u0442\u0438 \u0442\u0435\u043a\u0441\u0442", "\u0436\u0434\u0430\u0442\u044c \u0432\u0440\u0435\u043c\u044f", "\u0432\u0440\u0435\u043c\u0435\u043d\u043d\u0430\u044f \u043f\u0430\u0443\u0437\u0430 \u0432 \u0441\u0442\u0440\u043e\u043a\u0435", "\u0441\u043a\u043e\u043b\u044c\u043a\u043e \u0441\u0435\u043a\u0443\u043d\u0434 \u0436\u0434\u0430\u0442\u044c. \u0432 \u0441\u043b\u0443\u0447\u0430\u0435 \u0435\u0441\u043b\u0438 \u043f\u043e\u0441\u043b\u0435 dipaut", "Cherknut", "\u0423\u0441\u043b\u043e\u0432\u0438\u0435: \u043f\u0438\u0441\u0430\u0442\u044c \u0441\u0442\u0440\u043e\u0433\u043e \u0432 -...- \u0438 \u043f\u0440\u0438 \u0441\u0440\u0430\u0431\u0430\u0442\u044b\u0432\u0430\u043d\u0438\u0438 \u0432\u043d\u0443\u0442\u0440\u0438 \u0432\u044b\u043f\u043e\u043b\u043d\u0438\u0442\u044c \u0434\u0435\u0439\u0441\u0442\u0432\u0438\u0435 \u043f\u043e\u0441\u043b\u0435 top top", "[SPAWN] \u0441\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442 {name} \u0432 [{x} {y}]", "[DELETE] \u0443\u0434\u0430\u043b\u0438\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442 {name}", "[HP_SET] \u0437\u0430\u0434\u0430\u0442\u044c \u0437\u0434\u043e\u0440\u043e\u0432\u044c\u0435 {hp} \u043e\u0431\u044a\u0435\u043a\u0442\u0443 {name}", "[HP_ADD] \u0438\u0437\u043c\u0435\u043d\u0438\u0442\u044c \u0437\u0434\u043e\u0440\u043e\u0432\u044c\u0435 \u043d\u0430 {hp} \u0443 {name}", "[MOVE] \u0441\u0434\u0432\u0438\u043d\u0443\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442 {name} \u043d\u0430 [{x} {y}]", "[SIZE] \u0438\u0437\u043c\u0435\u043d\u0438\u0442\u044c \u0440\u0430\u0437\u043c\u0435\u0440 {name} \u043d\u0430 {n}"]
        x = 20.0
        for t in base:
            self.bot_nodes.append({"text": t, "x": x, "y": 240.0})
            x += max(95.0, len(t) * 8.5 + 24.0)

    def set_code_line(self, line):
        toks = [t.strip() for t in re.findall(r"-[^-]+-|\[[^\]]+\]|\([^()]*\([^()]*\)[^()]*\)|\([^)]+\)|\S+", line.strip()) if t.strip()]
        if not toks: return
        bx, by = self.mouse_world.x(), self.mouse_world.y()
        cur_x = bx
        for t in toks:
            self.top_nodes.append({"text": t, "x": cur_x, "y": by})
            cur_x += max(75.0, len(t) * 9.5 + 34.0)
        if getattr(self, "blog_2d_target", None):
            _bt_nm = str(self.blog_2d_target).lower()
            tgt_o2 = self.objs.get(_bt_nm) or next((v for k, v in self.objs.items() if k.lower() == _bt_nm or v.get("tag", "").lower() == _bt_nm), None)
            if tgt_o2 is not None:
                _wh_c = float(getattr(self, "world_h", self.height()) or self.height())
                _ww_c = float(getattr(self, "world_w", self.width()) or self.width())
                _fit_c = (float(self.height()) / _wh_c) if (_ww_c > 2200.0 and _wh_c > 0) else ((float(self.width()) / _ww_c) if (0 < _ww_c <= 2200.0) else 1.0)
                vw_2 = (float(self.width()) / max(0.1, _fit_c)) / max(0.25, float(getattr(self, "cam_zoom_2d", 1.0)))
                ww_2 = max(vw_2, _ww_c)
                cx_hero = float(tgt_o2["x"]) + float(tgt_o2["w"]) * 0.5
                if getattr(self, "blog_2d_smooth", True):
                    # ????? pekati: ??????????????? ? ????? ???? (?? ???????? ? ???????) ? ??????? ????? ???????, ???? ????? ????? ?????? ??????? ???????!
                    _house_ob = None
                    for _ho in self.objs.values():
                        if _ho is tgt_o2 or _ho.get("kind") != "Platform":
                            continue
                        _pas_h = int(_ho.get("paslop", 0))
                        _pas_t = int(tgt_o2.get("paslop", 100))
                        if _pas_h > _pas_t and float(_ho["w"]) >= 160.0 and float(_ho["h"]) >= 140.0 and _ho.get("alpha", 1.0) >= 0.85:
                            if float(_ho["x"]) <= cx_hero <= float(_ho["x"]) + float(_ho["w"]) and float(_ho["y"]) <= float(tgt_o2["y"]) <= float(_ho["y"]) + float(_ho["h"]):
                                _house_ob = _ho
                                break
                    if _house_ob is not None:
                        _target_cx = float(_house_ob["x"]) + float(_house_ob["w"]) * 0.5 - vw_2 * 0.5
                    else:
                        _target_cx = cx_hero - vw_2 * 0.5
                    des_cx = max(0.0, min(max(0.0, ww_2 - vw_2), _target_cx))
                    self.cam_x_2d += (des_cx - float(getattr(self, "cam_x_2d", 0.0))) * 0.12
                else:
                    _cz_kr = max(0.25, float(getattr(self, "cam_zoom_2d", 1.0) or 1.0))
                    _vw_kr = 1920.0 / _cz_kr
                    _vh_kr = 1080.0 / _cz_kr
                    cy_hero = float(tgt_o2["y"]) + float(tgt_o2["h"]) * 0.5
                    self.cam_x_2d = cx_hero - _vw_kr * 0.5
                    self.cam_y_2d = cy_hero - _vh_kr * 0.5
        if "chel" in self.objs and getattr(self, "blog_2d_target", None) in ("chel", self.objs["chel"].get("tag", "").lower()):
            _ch_f = self.objs["chel"]
            _max_wxf = max(float(self.width()), float(getattr(self, "world_w", self.width()) or self.width()))
            _cz_f = max(0.25, float(getattr(self, "cam_zoom_2d", 1.0) or 1.0))
            _vw_f = 1920.0 / _cz_f
            _vh_f = 1080.0 / _cz_f
            _hcx_f = float(_ch_f["x"]) + float(_ch_f["w"]) * 0.5
            _hcy_f = float(_ch_f["y"]) + float(_ch_f["h"]) * 0.5
            if not getattr(self, "blog_2d_smooth", True):
                self.cam_x_2d = _hcx_f - _vw_f * 0.5
                self.cam_y_2d = _hcy_f - _vh_f * 0.5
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
                self.logs = (self.logs + [f"F9 \u2014 \u0421\u043a\u043e\u043f\u0438\u0440\u043e\u0432\u0430\u043d\u043e PecPek: {_res_p}"])[-3:]
                self.update()
            return
        if e.key() in (Qt.Key_K, 1051) or e.nativeScanCode() == 37:
            hb = getattr(self, "hover_blue", -1)
            hs = getattr(self, "hover_seq", -1)
            hl = getattr(self, "hover_link", -1)
            if (0 <= hb < len(getattr(self, "blue_links", []))) or (0 <= hs < len(self.seq_links)) or (0 <= hl < len(self.links)):
                pwd, ok = QInputDialog.getText(self, "\u0417\u0430\u0449\u0438\u0442\u0430 PEKAP", "\u041f\u0430\u0440\u043e\u043b\u044c \u0434\u043b\u044f \u0443\u0434\u0430\u043b\u0435\u043d\u0438\u044f \u043d\u0438\u0442\u0438:", QLineEdit.Password)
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
                w_nm, ok_w = QInputDialog.getItem(self, "\u0421\u0438\u043d\u044f\u044f \u043d\u0438\u0442\u043e\u0447\u043a\u0430 (kripek)", "\u0412\u044b\u0431\u0435\u0440\u0438 \u0441\u043b\u043e\u0432\u043e \u0434\u043b\u044f \u043f\u0440\u0438\u0432\u044f\u0437\u043a\u0438 \u0444\u043e\u0442\u043e:", words_avail, 0, False)
                if not ok_w or not w_nm: return
                word_node_idx = next((i for i, n in enumerate(self.top_nodes) if n["text"].strip() == w_nm), -1)
        w_nm = self.top_nodes[word_node_idx]["text"].strip()
        def_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pekbatch_vertical.png" if "batch" in w_nm.lower() else "pekstand_horizontal.png")
        url_p, ok_p = QInputDialog.getText(self, f"\u0424\u043e\u0442\u043e \u0434\u043b\u044f \xab{w_nm}\xbb", f"\u0412\u0441\u0442\u0430\u0432\u044c \u0441\u0441\u044b\u043b\u043a\u0443 \u043d\u0430 \u0444\u043e\u0442\u043e \u0438\u043b\u0438 \u043f\u0443\u0442\u044c \u043a \u0444\u0430\u0439\u043b\u0443 \u0434\u043b\u044f \xab{w_nm}\xbb:", text=def_path)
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
        new_txt, ok = QInputDialog.getText(self, "\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u043e\u043f\u0438\u0441\u0430\u043d\u0438\u0435 \u043a\u043e\u043c\u0430\u043d\u0434\u044b", "\u0418\u0437\u043c\u0435\u043d\u0438 \u0442\u0435\u043a\u0441\u0442 \u043d\u0438\u0436\u043d\u0435\u0433\u043e \u043a\u0432\u0430\u0434\u0440\u0430\u0442\u0438\u043a\u0430:", text=old_txt)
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
                    self.drag_node = None; self.drag_pan = None
                    self.wire_from = i; self.wire_orange = True; self._just_started_orange = True; self.mouse_world = wp; self.update(); return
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
                        pwd, ok = QInputDialog.getText(self, "\u0417\u0430\u0449\u0438\u0442\u0430 PEKAP", "\u041f\u0430\u0440\u043e\u043b\u044c:", QLineEdit.Password)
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
                        pwd, ok = QInputDialog.getText(self, "\u0417\u0430\u0449\u0438\u0442\u0430 PEKAP", "\u041f\u0430\u0440\u043e\u043b\u044c:", QLineEdit.Password)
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
            if getattr(self, "_just_started_orange", False):
                self._just_started_orange = False; return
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
            self._stars = [(random.randint(-2000, 5000), random.randint(-2000, 5000), random.choice([1, 1, 2])) for _ in range(280)]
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
                    p.setPen(QPen(QColor("#ffffff"), 1.5)); p.drawText(QRectF(px + 66, py, 20, 20), Qt.AlignCenter, "\u270e"); p.setBrush(Qt.NoBrush)
                w_orig = self.top_nodes[ti]["text"].strip()
                if not is_b and bi < len(self.top_nodes) and "kripek" in self.top_nodes[bi]["text"].lower():
                    same_k = [k_i for k_i, (a_i, b_i, ib_i) in enumerate(getattr(self, "blue_links", [])) if not ib_i and b_i == bi]
                    row_off = same_k.index(idx) * 26 if idx in same_k else 0
                    bx_e, by_e = r2.right() + 8, r2.center().y() - 11 + row_off
                    p.setBrush(QColor("#0088ff")); p.setPen(Qt.NoPen)
                    p.drawRect(QRectF(bx_e, by_e, 22, 22))
                    p.setPen(QPen(QColor("#ffffff"), 1.5))
                    p.drawText(QRectF(bx_e, by_e, 22, 22), Qt.AlignCenter, "\u270e")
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
            n["text"] = n["text"].strip()
            p.setPen(QPen(QColor("#ffffff"), 3 if (self.sel_node == ("top", idx) or ("top", idx) in self.multi_sel) else 1))
            r = self._node_rect(n, True); p.drawRect(r); p.drawText(r, Qt.AlignCenter, n["text"])
            is_spawn_obj = n.get("blue_pin") or any(self.top_nodes[a]["text"] == "Ped" and b == idx for a, b in self.seq_links) or any(ti == idx and "\u0441\u043e\u0437\u0434\u0430\u0442" in self.bot_nodes[bi]["text"].lower() for ti, bi in self.links if bi < len(self.bot_nodes))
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

class PekapBassGuitarListener:
    def __init__(self, on_bass_frame):
        self.on_bass_frame = on_bass_frame
        self.running = False
        self._src = None
        self._io = None
        self._buf = bytearray()
        self._sys_thread = None

    def _find_physical_mic(self):
        from PySide6.QtMultimedia import QMediaDevices
        for d in QMediaDevices.audioInputs():
            nm = d.description().lower()
            if "virtual" not in nm and "cable" not in nm and "stereo mix" not in nm:
                return d
        return None

    def _detect_yin(self, norm, sr):
        import math
        n_smp = len(norm)
        rms = math.sqrt(sum(x * x for x in norm) / float(max(1, n_smp)))
        freq = 0.0
        if rms > 0.0005:
            min_lag = max(8, int(sr / 650.0))
            max_lag = min(n_smp - 32, int(sr / 34.0))
            win_n = n_smp - max_lag
            if win_n > 64:
                diff = [0.0] * max_lag
                for tau in range(min_lag, max_lag):
                    d_sum = 0.0
                    for i in range(0, win_n, 2):
                        dv = norm[i] - norm[i + tau]
                        d_sum += dv * dv
                    diff[tau] = d_sum
                cmndf = [1.0] * max_lag
                run_sum = 0.0
                for tau in range(1, max_lag):
                    run_sum += diff[tau]
                    if run_sum > 1e-9 and tau >= min_lag:
                        cmndf[tau] = diff[tau] * tau / run_sum
                best_tau = 0
                for tau in range(min_lag + 1, max_lag - 1):
                    if cmndf[tau] < 0.24 and cmndf[tau] <= cmndf[tau - 1] and cmndf[tau] <= cmndf[tau + 1]:
                        best_tau = tau
                        break
                if best_tau == 0:
                    min_v = min(cmndf[min_lag:max_lag])
                    if min_v < 0.42:
                        best_tau = cmndf.index(min_v, min_lag, max_lag)
                if best_tau > 0:
                    t_exact = float(best_tau)
                    if min_lag < best_tau < max_lag - 1:
                        y0, y1, y2 = cmndf[best_tau - 1], cmndf[best_tau], cmndf[best_tau + 1]
                        den = (y0 - 2.0 * y1 + y2)
                        if abs(den) > 1e-7:
                            t_exact += 0.5 * (y0 - y2) / den
                    freq = sr / max(1.0, t_exact)
        return freq, rms

    def start(self):
        if self.running:
            return
        self.running = True
        chosen = None
        try:
            chosen = self._find_physical_mic()
        except Exception:
            chosen = None

        if chosen is not None:
            # 1. ?????????? ???????? ????????? -> ???????? ?????? ? ????
            try:
                from PySide6.QtMultimedia import QAudioSource, QAudioFormat
                fmt = QAudioFormat()
                fmt.setSampleRate(44100)
                fmt.setChannelCount(1)
                fmt.setSampleFormat(QAudioFormat.SampleFormat.Int16)
                if not chosen.isFormatSupported(fmt):
                    fmt = chosen.preferredFormat()
                self._fmt = fmt
                self._src = QAudioSource(chosen, fmt)
                self._src.setBufferSize(8192)
                self._io = self._src.start()
                if self._io is not None:
                    self._io.readyRead.connect(self._on_ready_read)
                    return
            except Exception:
                pass

        # 2. ???????? ?????? ?????????? ????? ?????????? ????? pyaudiowpatch (WASAPI Loopback)
        import threading
        def _sys_loopback_worker():
            try:
                import struct
                import pyaudiowpatch as pyaudio
                pa = pyaudio.PyAudio()
                try:
                    wasapi_info = pa.get_host_api_info_by_type(pyaudio.paWASAPI)
                    def_spk = pa.get_device_info_by_index(wasapi_info["defaultOutputDevice"])
                    loop_dev = None
                    for i in range(pa.get_device_count()):
                        di = pa.get_device_info_by_index(i)
                        if di.get("isLoopbackDevice") and def_spk["name"] in di["name"]:
                            loop_dev = di
                            break
                    if loop_dev is None:
                        for i in range(pa.get_device_count()):
                            di = pa.get_device_info_by_index(i)
                            if di.get("isLoopbackDevice"):
                                loop_dev = di
                                break
                    if loop_dev is not None:
                        sr_sys = int(loop_dev["defaultSampleRate"])
                        ch_sys = max(1, int(loop_dev["maxInputChannels"]))
                        chunk_sys = 2048 if sr_sys >= 32000 else 1024
                        stream = pa.open(
                            format=pyaudio.paInt16,
                            channels=ch_sys,
                            rate=sr_sys,
                            input=True,
                            input_device_index=int(loop_dev["index"]),
                            frames_per_buffer=chunk_sys
                        )
                        try:
                            while self.running:
                                raw = stream.read(chunk_sys, exception_on_overflow=False)
                                vals_all = struct.unpack(f"<{chunk_sys * ch_sys}h", raw)
                                vals = vals_all[0::ch_sys] if ch_sys > 1 else vals_all
                                mean_v = sum(vals) / float(len(vals))
                                norm = [(v - mean_v) / 32768.0 for v in vals]
                                f_s, r_s = self._detect_yin(norm, sr_sys)
                                self.on_bass_frame(f_s, r_s)
                        finally:
                            stream.stop_stream()
                            stream.close()
                finally:
                    pa.terminate()
            except Exception:
                pass
        self._sys_thread = threading.Thread(target=_sys_loopback_worker, daemon=True)
        self._sys_thread.start()

    def stop(self):
        self.running = False
        try:
            if self._src is not None:
                self._src.stop()
                self._src.deleteLater()
                self._src = None
        except Exception:
            pass

    def _on_ready_read(self):
        if not self.running or self._io is None:
            return
        import struct
        data = bytes(self._io.readAll())
        if not data:
            return
        self._buf.extend(data)
        sr = int(self._fmt.sampleRate() or 44100)
        ch = int(self._fmt.channelCount() or 1)
        need_samples = 2048 if sr >= 32000 else 1024
        need_bytes = need_samples * 2 * ch
        if len(self._buf) < need_bytes:
            return
        chunk_b = bytes(self._buf[-need_bytes:])
        del self._buf[:-need_bytes // 2]
        raw_vals = struct.unpack(f"<{need_samples * ch}h", chunk_b)
        vals = raw_vals[0::ch] if ch > 1 else raw_vals
        n_smp = len(vals)
        mean_v = sum(vals) / float(n_smp)
        norm = [(v - mean_v) / 32768.0 for v in vals]
        f_m, r_m = self._detect_yin(norm, sr)
        self.on_bass_frame(f_m, r_m)

def _send_pekap_redstof_signal(cfg, turn_on=True, hex_color=""):
    if not cfg:
        return
    import threading, urllib.request, json as _js_rs
    url = cfg.get("on_url" if turn_on else "off_url") or cfg.get("url", "")
    if not url:
        return
    payload = cfg.get("on_body" if turn_on else "off_body")
    token = cfg.get("token", "")
    method = cfg.get("method", "POST" if (payload is not None or hex_color) else "GET")
    def _worker_rs():
        try:
            u_low = url.lower()
            if "openbeken" in u_low or "/cm" in u_low or u_low.startswith("obk://"):
                import urllib.parse
                base_u = url.replace("obk://", "http://").split("/cm")[0].rstrip("/")
                cmd_str = f"Color {hex_color.lstrip('#')}" if hex_color else ("Power ON" if turn_on else "Power OFF")
                full_u = f"{base_u}/cm?cmnd={urllib.parse.quote(cmd_str)}"
                with urllib.request.urlopen(urllib.request.Request(full_u, method="GET"), timeout=3) as _:
                    return
        except Exception:
            pass
        try:
            hdrs = {"User-Agent": "PEKAP-Engine/1.0"}
            if token:
                hdrs["Authorization"] = f"Bearer {token}" if not token.lower().startswith("bearer ") else token
            data_b = None
            if hex_color:
                hdrs["Content-Type"] = "application/json"
                body_obj = {"on": bool(turn_on), "color": hex_color}
                if isinstance(payload, dict):
                    body_obj.update(payload)
                data_b = _js_rs.dumps(body_obj).encode("utf-8")
            elif payload is not None:
                hdrs["Content-Type"] = "application/json"
                data_b = (payload if isinstance(payload, str) else _js_rs.dumps(payload)).encode("utf-8")
            req = urllib.request.Request(url, data=data_b, headers=hdrs, method=method)
            with urllib.request.urlopen(req, timeout=4) as _:
                pass
        except Exception:
            pass
    threading.Thread(target=_worker_rs, daemon=True).start()

class PekapWorld(QWidget):
    def __init__(self, code, rules_list):
        super().__init__()
        self.setWindowTitle("PEKAP \u2014 \u0418\u0413\u0420\u041e\u0412\u041e\u0419 \u041c\u0418\u0420")
        self.resize(800, 500)
        self.setFocusPolicy(Qt.StrongFocus); self.setMouseTracking(True); self._hover_pos = QPointF(-999, -999)
        self.vars, self.objs, self.event_hooks, self.keys, self.logs, self.shake_t, self.shake_p, self.start_time, self.timeline, self.print_q = {}, {}, [], set(), [], 0, 0.0, time.monotonic(), [], []
        self._player_binds = {}; self.rules_list = rules_list; self.setFocusPolicy(Qt.StrongFocus); self.setFocus(); self.grand_items = {}; self.grand_offset = [0.0, 0.0]; self.grand_angle = 0.0; self.hamal_anims = []; self.action_pixmaps = {}; self.obj_pixmaps = {}; self.action_media = {}; self.obj_media = {}; self._p2_media = {}; self.drak_until = 0.0; pass; self._mouse_pos = None
        self.world_w = 800.0
        self.world_h = 500.0
        self.cam_x_2d = 0.0
        self.cam_y_2d = 0.0
        self.cam_zoom_2d = 1.0
        self.blogs_2d = {"blog": {"target": None, "smooth": True, "zoom": 1.0}, "blog/1": {"target": None, "smooth": True, "zoom": 1.0}}
        self.active_blog_2d = "blog"
        self.blog_2d_deleted = False
        self.blog_2d_target = None
        self.blog_2d_wheel = False
        self.rooms = {}
        self.current_room = ""
        self.timer = QTimer(self); self.timer.timeout.connect(self.tick)
        self._init_code_with_rooms(code)
        if not getattr(self, "_closed_early", False):
            self.timer.start(16)

    def _expand_macros(self, code_str):
        code_str = _pekap_unfold_bags(code_str, getattr(self, '_bags_dir', ''))
        macros = {}
        clean_lines = []
        in_mac2 = None
        buf2 = []
        for ln in code_str.splitlines():
            s_ln = ln.strip()
            if in_mac2 is not None:
                if s_ln == "_":
                    macros[in_mac2] = " ".join(x.strip() for x in buf2 if x.strip() and not x.strip().startswith("//"))
                    in_mac2 = None; buf2 = []
                else:
                    buf2.append(s_ln)
                continue
            m_op2 = re.match(r"^(_[^_\s][^_]*_)(?:\s*=\s*(.*))?$", s_ln) or re.match(r"^([A-Za-z\u0410-\u042f\u0430-\u044f][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*)\s*=\s*(.+)$", s_ln)
            if m_op2 and m_op2.group(2) is not None and not m_op2.group(1).startswith("_"):
                rhs_chk = m_op2.group(2).strip()
                if not re.match(r"^(?:Ped|Pid|Dip|Pektin|Vamz|Seksha|pska|Kropid|Hamal|Reped|fbx)\b", rhs_chk, re.I):
                    m_op2 = None
            if m_op2:
                mk2 = m_op2.group(1).strip()
                t2 = (m_op2.group(2) or "").strip()
                if m_op2.group(2) is not None and t2:
                    macros[mk2] = t2
                else:
                    in_mac2 = mk2; buf2 = []
                continue
            clean_lines.append(ln)
        res = "\n".join(clean_lines)
        for _ in range(2):
            changed = False
            for mk, mv in sorted(macros.items(), key=lambda x: len(x[0]), reverse=True):
                m_kj_mac = re.match(r'^(Kojacha(?:/\d+)?\s+"[^"]*")', mv.strip(), re.I)
                if m_kj_mac:
                    res = re.sub(rf"pska\s+-{re.escape(mk)}-", f"pska -{m_kj_mac.group(1)}-", res, flags=re.I)
                pat_m = re.compile(rf"(?:(?:Ped|Dip)\s+)?{re.escape(mk)}(?:/\d+)?(?:\s+\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\])?", re.I)
                if pat_m.search(res):
                    def _rep_mac2(m_call, body_tpl=mv):
                        out_b = body_tpl
                        if m_call.group(1) and m_call.group(2):
                            out_b = re.sub(r"\[\s*ip\s+an\s*\]", f"[{m_call.group(1)} {m_call.group(2)}]", out_b, flags=re.I)
                        return out_b
                    res = pat_m.sub(_rep_mac2, res)
                    changed = True
            if not changed:
                break
        # \u0420\u0430\u0437\u0432\u043e\u0440\u0430\u0447\u0438\u0432\u0430\u0435\u043c \u043c\u043d\u043e\u0433\u043e\u0441\u0442\u0440\u043e\u0447\u043d\u044b\u0435 \u0446\u0438\u043a\u043b\u044b: Reped ... Reped N (\u0438\u043b\u0438 \u0431\u0435\u0441\u043a\u043e\u043d\u0435\u0447\u043d\u044b\u0439 Reped)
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
        self.macros = {k.lower(): v for k, v in macros.items()}
        return "\n".join(out_rep)

    def live_reload_2d(self, code, rules_list):
        saved_players = {
            k: (v["x"], v["y"], v.get("_last_dir", "d"), v.get("floor_y", v["y"]))
            for k, v in self.objs.items() if v.get("kind") == "Player"
        }
        self.rules_list = rules_list
        self.objs.clear()
        if hasattr(self, "obj_pixmaps"): self.obj_pixmaps.clear()
        if hasattr(self, "obj_alpha_imgs"): self.obj_alpha_imgs.clear()
        self._xray_zones_3d = []
        self.event_hooks.clear()
        self.else_hooks_3d = []
        if hasattr(self, "else_hooks"): self.else_hooks.clear()
        self.timeline.clear()
        self.hamal_anims.clear()
        self.print_q.clear()
        self.grand_items.clear()
        self.vamz_global = {"color": None, "solid": None}
        if hasattr(self, "default_colors"): self.default_colors.clear()
        self.start_time = time.monotonic()
        self._init_code_with_rooms(code)
        _t_now = time.monotonic()
        for _it in self.timeline:
            _it[0] = _t_now + float(_it[2])
        for pk, pstate in saved_players.items():
            if pk in self.objs and self.objs[pk].get("kind") == "Player":
                self.objs[pk]["x"], self.objs[pk]["y"], self.objs[pk]["_last_dir"], self.objs[pk]["floor_y"] = pstate
        self.update()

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
            self.logs = (self.logs + [f"\u041a\u043e\u043c\u043d\u0430\u0442\u0430 ({room_name}) \u043d\u0435 \u043d\u0430\u0439\u0434\u0435\u043d\u0430!"])[-3:]
            return
        orig_nm, r_lines = self.rooms[rk]
        self.current_room = orig_nm
        self.objs.clear()
        self._xray_zones_3d = []
        if hasattr(self, "obj_pixmaps"): self.obj_pixmaps.clear()
        if hasattr(self, "custom_sprites"): self.custom_sprites.clear()
        self.event_hooks.clear()
        self.else_hooks_3d = []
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
            _fobj = getattr(self, "_active_family_obj", None)
            if _fobj is not None and tok.lower().startswith("grow"):
                return str(_fobj.setdefault("_local_vars", {}).get(tok, 0))
            if tok in self.vars:
                return str(self.vars[tok])
            if "." in tok:
                o, p = tok.split(".", 1)
                return str(self.objs.get(o, {}).get(p, 0))
            return str(self.vars.get(tok, tok))
        clean = re.sub(r"[A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_.]*(?:/\d+)?", repl, str(expr))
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
            g_acc = 0.25
            if ty_j > cur_y + 4.0:
                vy_need = min(38.0, (2.0 * g_acc * (ty_j - cur_y)) ** 0.5)
                t_frames = max(8.0, vy_need / g_acc)
            else:
                vy_need = 4.0
                t_frames = max(12.0, ((2.0 * max(10.0, cur_y - ty_j)) / g_acc) ** 0.5)
            t_total = t_frames + max(8.0, ((2.0 * max(10.0, (cur_y + (vy_need * vy_need) / (2.0 * g_acc)) - ty_j)) / g_acc) ** 0.5)
            obj["vy"] = vy_need
            obj["vx"] = max(-22.0, min(22.0, (tx_j - cur_x) / t_total))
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
                if not parts_c:
                    return ""
                tl = random.choice(parts_c)
            if "->" in tl:
                a, b = [float(v.strip()) for v in tl.split("->", 1)]
                val = random.uniform(min(a, b), max(a, b))
                return str(int(round(val)))
            return tl
        def _rep_br(m):
            inner = re.sub(r"\s*->\s*", "->", re.sub(r"\s*\^\s*", "^", m.group(1).strip()))
            if inner.lower().startswith("ip "):
                return "[ip " + _pick_tok(inner[3:]) + "]"
            if inner.lower().endswith(" an"):
                return "[" + _pick_tok(inner[:-3]) + " an]"
            toks = [x for x in re.split(r" +", inner) if x]
            return "[" + " ".join(_pick_tok(t) for t in toks if _pick_tok(t)) + "]"
        res = re.sub(r"Lovilof *\[ *([^\]]+?) *\]", _rep_br, txt, flags=re.I)
        res = re.sub(r"Lovilof +(#[0-9A-Fa-f]{3,8}(?: *\^ *#[0-9A-Fa-f]{3,8})+)", lambda m: random.choice([x.strip() for x in m.group(1).split("^") if x.strip()]), res, flags=re.I)
        res = re.sub(r"Lovilof +(-?[0-9.]+(?: *\^ *-?[0-9.]+)+|-?[0-9.]+ *-> *-?[0-9.]+)", lambda m: _pick_tok(m.group(1)), res, flags=re.I)
        return res

    def _handle_reped_line(self, line):
        s = line.strip()
        if not s or s.startswith("//") or s.lower().startswith("pska"):
            return False
        m_tail = re.search(r"\bReped(?:\s+(\d+))?(?:\s*\(\s*([0-9.]+)\s*\))?\s*$", s, re.I)
        if not m_tail:
            return False
        # \u0415\u0441\u043b\u0438 \u0432 \u0441\u0442\u0440\u043e\u043a\u0435 \u0442\u043e\u043b\u044c\u043a\u043e \u043e\u0434\u043d\u043e \u0441\u043b\u043e\u0432\u043e "Reped" \u0431\u0435\u0437 \u0442\u0435\u043b\u0430 \u2014 \u043d\u0435 \u0446\u0438\u043a\u043b
        if m_tail.start() == 0:
            return False
        cnt = int(m_tail.group(1)) if m_tail.group(1) is not None else -1  # -1 = \u0431\u0435\u0441\u043a\u043e\u043d\u0435\u0447\u043d\u044b\u0439 \u0446\u0438\u043a\u043b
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

        # \u0412\u044b\u0447\u0438\u0441\u043b\u044f\u0435\u043c \u0434\u043b\u0438\u0442\u0435\u043b\u044c\u043d\u043e\u0441\u0442\u044c \u043e\u0434\u043d\u043e\u0439 \u0438\u0442\u0435\u0440\u0430\u0446\u0438\u0438 \u0446\u0438\u043a\u043b\u0430 (\u0441\u0443\u043c\u043c\u0430 dipaut / Seksha \u0432\u043d\u0443\u0442\u0440\u0438 body, \u043c\u0438\u043d\u0438\u043c\u0443\u043c 0.05 \u0441\u0435\u043a)
        step_dur = 0.0
        for m_d in re.finditer(r"\b(?:dipaut|seksha)\s*\(\s*([0-9]+(?:[.,][0-9]+)?)\s*\)", body, re.I):
            step_dur += float(m_d.group(1).replace(",", "."))
        if m_tail.lastindex and m_tail.lastindex >= 2 and m_tail.group(2) is not None:
            step_dur = float(m_tail.group(2))
        elif step_dur <= 0.01:
            step_dur = 0.15

        # \u041e\u0447\u0438\u0449\u0430\u0435\u043c \u0445\u0432\u043e\u0441\u0442\u043e\u0432\u043e\u0439 dipaut \u0438\u0437 \u0441\u0430\u043c\u043e\u0433\u043e \u0442\u0435\u043b\u0430 \u0438\u0442\u0435\u0440\u0430\u0446\u0438\u0438, \u0447\u0442\u043e\u0431\u044b \u043d\u0435 \u043f\u043b\u043e\u0434\u0438\u0442\u044c \u043f\u0443\u0441\u0442\u044b\u0435 \u043f\u0430\u0443\u0437\u044b
        body_clean = re.sub(r"\s*\b(?:dipaut|seksha)\s*\(\s*[0-9]+(?:[.,][0-9]+)?\s*\)\s*$", "", body, flags=re.I).strip()
        if not body_clean:
            return True

        if cnt > 0:
            now_t = time.monotonic()
            for it_i in range(cnt):
                delay_i = it_i * step_dur
                if delay_i <= 0.001:
                    self._in_reped_spawn = True
                    try:
                        self.schedule_line(body_clean)
                    finally:
                        self._in_reped_spawn = False
                else:
                    self.timeline.append([now_t + delay_i, f"__REPED_SPAWN__ {body_clean}", delay_i])
        else:
            # \u0411\u0435\u0441\u043a\u043e\u043d\u0435\u0447\u043d\u044b\u0439 \u0446\u0438\u043a\u043b Reped (\u043f\u043b\u0430\u043d\u0438\u0440\u0443\u0435\u043c \u0441\u043b\u0435\u0434\u0443\u044e\u0449\u0438\u0439 \u0432\u0438\u0442\u043e\u043a \u0447\u0435\u0440\u0435\u0437 step_dur)
            self.schedule_line(body_clean)
            self.timeline.append([time.monotonic() + step_dur, f"{body_clean} dipaut ({step_dur}) Reped", step_dur])
        return True

    def schedule_line(self, line):
        line = _pekap_normalize_free_syntax(line)
        if self._handle_reped_line(line):
            return
        if not line.lstrip().lower().startswith("pska"):
            line = self._eval_lovilof(line)
        m_ts_rl = re.match(r"^(?:Dip\s+)?tusa\s+([0-9.]+)(?:\s*\(([0-9.]+)\))?$", line.strip(), re.I)
        if m_ts_rl:
            self.shake_p = float(m_ts_rl.group(1)); self.shake_end = time.monotonic() + (float(m_ts_rl.group(2)) if m_ts_rl.group(2) else 0.45); self.shake_t = 1; self.shake_win = False; return
        m_dk_rl = re.match(r"^(?:Dip\s+)?Dekped\s+tusa\s+([0-9.]+)(?:\s*\(([0-9.]+)\))?$", line.strip(), re.I)
        if m_dk_rl:
            self.shake_p = float(m_dk_rl.group(1)); self.shake_end = time.monotonic() + (float(m_dk_rl.group(2)) if m_dk_rl.group(2) else 0.45); self.shake_t = 1; self.shake_win = True; return
        m_ts = re.match(r"^(?:Dip\s+)?tusa\s+([0-9.]+)(?:\s*\(([0-9.]+)\))?$", line.strip(), re.I)
        if m_ts:
            self.shake_p = float(m_ts.group(1)); self.shake_end = time.monotonic() + (float(m_ts.group(2)) if m_ts.group(2) else 0.45); self.shake_t = 1; self.shake_win = False; return
        m_dk = re.match(r"^Dip\s+Dekped\s+tusa\s+([0-9.]+)\s*\(([0-9.]+)\)$", line.strip(), re.I)
        if m_dk:
            self.shake_p = float(m_dk.group(1)); self.shake_end = time.monotonic() + float(m_dk.group(2)); self.shake_t = 1; self.shake_win = True; return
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
                _m_rcol_g = re.search(r"RChed *[0-9.]+[^\
]*?sPektr *(#[0-9A-Fa-f]{3,8})", line, re.I)
                self._pending_rched_col = _m_rcol_g.group(1).strip() if _m_rcol_g else ""
        if "speklo" in cl.lower() and re.match(r"^(?:Ped\s+)?(bis(?:/\d+)?)", cl, re.I):
            _tg_sb = re.match(r"^(?:Ped\s+)?(bis(?:/\d+)?)", cl, re.I).group(1).lower()
            _vl_sb = re.search(r"speklo *([0-9.]+)", cl, re.I)
            if _vl_sb:
                if not hasattr(self, "_tag_alphas"): self._tag_alphas = {}
                self._tag_alphas[_tg_sb] = max(0.0, min(1.0, float(_vl_sb.group(1)) / 100.0))
        m_pachka_cmd = re.match(r'^(?:Dip\s+|Ped\s+)?Pachka\s+"([^"]+)"\s*$', cl, re.I)
        if m_pachka_cmd:
            import subprocess as _sp_pc
            _cmd_pc = m_pachka_cmd.group(1).strip()
            for _vk, _vv in self.vars.items():
                _cmd_pc = _cmd_pc.replace("{" + _vk + "}", str(_vv))
            _cands = [
                _cmd_pc,
                os.path.join(os.path.dirname(os.path.abspath(__file__)), _cmd_pc),
                os.path.join(os.path.expanduser("~"), "Desktop", _cmd_pc),
                os.path.join(r"D:\PEKAP", _cmd_pc),
            ]
            _hit_path = next((p for p in _cands if os.path.exists(p)), None)
            if _hit_path:
                os.startfile(_hit_path)
            else:
                _sp_pc.Popen(_cmd_pc, shell=True)
            self.fire_hooks(cl); return

        if re.match(r"^(?:(?:Dip|Pid)\s+)?(?:P(?:id|ed)mir|pedmirPromt)$", cl, re.I):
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
        if m_bmk and not re.search(r"\bbis(?:/\d+)?\b", cl, re.I) and not cl.lower().startswith("pska") and "hamal" not in cl.lower() and "seksha" not in cl.lower() and "dipaut" not in cl.lower():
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
        m_vm_koj = re.match(r'^(?:Vamz|Dip)\s+(Kojacha(?:/\d+)?)\s*(?:"([^"]*)"|\'([^\']*)\'|(\S+))?\s+sPektr\s+(#[0-9A-Fa-f]{3,8})(?:\s+print\s+sPektr\s+(#[0-9A-Fa-f]{3,8}))?$', cl, re.I)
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
        m_ev = re.match(r"^pska\s+-(.+)-(?=\s*(?:Seksha|top\s*top)\b)(?:\s*Seksha\s*\(\s*([^)]+)\s*\))?(?:\s*top\s*top)?\s+(.+)$", cl, re.I)
        if m_ev:
            ev_c, d_s, act_raw = m_ev.group(1).strip(), m_ev.group(2), m_ev.group(3).strip()
            parts_v = re.split(r"\bv[a]r[yi]sh\b", act_raw, maxsplit=1, flags=re.I)
            act_true = parts_v[0].strip()
            act_false = parts_v[1].strip() if len(parts_v) > 1 else ""
            if act_false and re.match(r"^sPektr\s+#[0-9A-Fa-f]{3,8}$", act_false, re.I):
                m_subj_v = re.match(r'^(Dip\s+print(?:\s+"[^"]*")?|Dip\s+\S+|\S+)\s+sPektr\b', act_true, re.I)
                if m_subj_v:
                    act_false = f"{m_subj_v.group(1)} {act_false}"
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
            if _ev_n.startswith("_") and _ev_n.endswith("_") and len(_ev_n) > 2 and norm.startswith("kojacha"):
                _kw_btn = _ev_n[1:-1].strip()
                _is_hit_fh = (_kw_btn in norm)
            elif _ev_n.startswith("kojacha"):
                _ev_clean_k = re.sub(r"^kojacha(?:/\d+)?\s*", "kojacha ", _ev_n).replace(" (", "(").strip()
                _norm_clean_k = re.sub(r"^kojacha(?:/\d+)?\s*", "kojacha ", norm).replace(" (", "(").strip()
                _is_hit_fh = (_ev_clean_k == _norm_clean_k)
            else:
                _is_hit_fh = (_ev_n == norm) if _ev_n.startswith("bass") else (_ev_n in norm)
            if _is_hit_fh:
                m_sk = re.match(r"^seksha\s*\(\s*([0-9]+(?:[.,][0-9]+)?)\s*\)\s+(.+)$", act_c.strip(), re.I)
                if m_sk:
                    d_sec = float(m_sk.group(1).replace(",", "."))
                    self.timeline.append([time.monotonic() + d_sec, m_sk.group(2).strip(), d_sec])
                elif "^" in act_c and "skriped" in act_c.lower():
                    self.run_line(act_c)
                elif "hamal" not in act_c.lower() and "seksha" not in act_c.lower() and "dipaut" not in act_c.lower():
                    self.run_line(act_c)
                else:
                    self.schedule_line(act_c)

    def fire_else_hooks(self, cmd):
        norm = re.sub(r"\s+\(", "(", " ".join(cmd.split())).lower()
        for ev_c, act_else in list(getattr(self, "else_hooks", [])):
            _ev_el_n = re.sub(r"\s+\(", "(", " ".join(ev_c.split())).lower()
            if _ev_el_n == norm or _ev_el_n in norm:
                self.timeline = [it for it in getattr(self, "timeline", []) if "bomkl" not in it[1].lower()]
                self.hamal_anims = [h for h in getattr(self, "hamal_anims", []) if h.get("kind") != "bomkl"]
                if "hamal" not in act_else.lower() and "seksha" not in act_else.lower() and "dipaut" not in act_else.lower():
                    self.run_line(act_else)
                    self.update()
                else:
                    self.schedule_line(act_else)

    def run_line(self, line):
        _s_bl = (line or "").strip()
        if not hasattr(self, "blogs_2d"):
            self.blogs_2d = {}
            self.active_blog_2d = "blog"
        def _apply_active_blog_2d(b_nm):
            self.active_blog_2d = b_nm
            cfg = self.blogs_2d.setdefault(b_nm, {"target": None, "smooth": True, "zoom": 1.0})
            self.blog_2d_target = cfg.get("target")
            self.blog_2d_smooth = cfg.get("smooth", True)
            self.cam_zoom_2d = cfg.get("zoom", 1.0)

        # ???????? ??????: Pid Blog -> ?????? ????? (???? ?? ?????? ????? Ped Blog / Dip Blog)
        if re.match(r"^Pid\s+Blog(?:/\d+)?\s*$", _s_bl, re.I):
            self.blog_2d_deleted = True
            self.update()
            self.fire_hooks(_s_bl)
            return

        # ???????? ????? ?????? (Ped Blog/2, Ped Blog/3...)
        _m_bl_ped = re.match(r"^Ped\s+(Blog(?:/\d+)?)\s*$", _s_bl, re.I)
        if _m_bl_ped:
            _bn = _m_bl_ped.group(1).lower()
            self.blogs_2d.setdefault(_bn, {"target": None, "smooth": True, "zoom": 1.0})
            self.blog_2d_deleted = False
            _apply_active_blog_2d(_bn)
            self.update()
            self.fire_hooks(_s_bl)
            return

        # ???????????? ??????: Dip Blog / Dip Blog/2 (?????? ? ????? ????? ?????????????? ??????? ????? Ped Blog/2!)
        _m_bl_sw = re.match(r"^(?:Dip|Vamz)\s+(Blog(?:/\d+)?)\s*$", _s_bl, re.I)
        if _m_bl_sw:
            _bn = _m_bl_sw.group(1).lower()
            if _bn in ("blog", "blog/1") or _bn in self.blogs_2d:
                self.blog_2d_deleted = False
                _apply_active_blog_2d(_bn)
                self.update()
            self.fire_hooks(_s_bl)
            return

        # ???????? ?????? Blog ??? Blog/N: Dip Blog/1 pekati Chel | Dip Blog/2 Kropid Chel | Kropid Blog/2 Chel
        _m_bl_tr = re.match(r"^(?:(?:Dip|Kropid|Pektin)\s+(?:(?:zogl|nezogl)\s+)?(Blog(?:/\d+)?)(?:\s+(?:Kropid|Pektin|pekati|->))?|(Blog(?:/\d+)?)\s+(?:(?:zogl|nezogl)\s+)?(?:Kropid|Pektin)|Dip\s+(Blog(?:/\d+)?)\s*(?:->|pekati))\s+(\S+)(?:\s+Bomkl\s+[0-9.]+)?\s*$", _s_bl, re.I)
        if _m_bl_tr:
            _bn = (_m_bl_tr.group(1) or _m_bl_tr.group(2) or _m_bl_tr.group(3) or "blog").lower()
            _t_b = _m_bl_tr.group(4).strip().lower()
            _is_sm = ("pekati" in _s_bl.lower() or "->" in _s_bl)
            cfg = self.blogs_2d.setdefault(_bn, {"target": None, "smooth": True, "zoom": 1.0})
            cfg["target"] = None if _t_b == "re" else _t_b
            cfg["smooth"] = _is_sm
            _apply_active_blog_2d(_bn)
            self.update()
            self.fire_hooks(_s_bl)
            return

        # ??? ?????? Blog ??? Blog/N: Dip Blog/2 nemig 8 | Blog/2 = nemig 8
        _m_bl_nm = re.match(r"^(?:(?:Ped|Dip|Vamz|Pektin)\s+(Blog(?:/\d+)?)\s+nemig|(Blog(?:/\d+)?)\s*=\s*nemig)\s*([+-]?\s*[0-9.]+)\s*$", _s_bl, re.I)
        if _m_bl_nm:
            _bn = (_m_bl_nm.group(1) or _m_bl_nm.group(2) or "blog").lower()
            _nv_b = float(_m_bl_nm.group(3).replace(" ", ""))
            _zm = max(0.35, min(3.2, 1.0 + _nv_b * 0.08))
            cfg = self.blogs_2d.setdefault(_bn, {"target": None, "smooth": True, "zoom": 1.0})
            cfg["zoom"] = _zm
            if getattr(self, "active_blog_2d", "blog") == _bn or _bn == "blog":
                _apply_active_blog_2d(_bn)
            self.update()
            self.fire_hooks(_s_bl)
            return
        if not line.lstrip().lower().startswith("pska"):
            line = self._eval_lovilof(line)
        m_plonik_open = re.match(r'^Pektin\s+Plonik\s+Cherknut(?:\s+Dip)?\s+"([^"]+)"(?:\s+Ako\s+([0-9.]+)%?)?\s*$', line.strip(), re.I)
        if m_plonik_open:
            import sys as _sp_o
            if r"D:\PEKAP" not in _sp_o.path: _sp_o.path.insert(0, r"D:\PEKAP")
            import pekap_phone_draw as _ppd_o
            self._plonik_ako = float(m_plonik_open.group(2)) if m_plonik_open.group(2) else 20.0
            _ppd_o.open_canvas_url(m_plonik_open.group(1))
            self.fire_hooks(line); return
        m_plonik_cut = re.match(r"^(?:Dip\s+)?(?:Plonik|Cherknut)(?:\s+Pachka\s+(.+?))?(?:\s+Ako\s+([0-9.]+)%?)?\s*$", line.strip(), re.I)
        if m_plonik_cut:
            import sys as _sp_c
            if r"D:\PEKAP" not in _sp_c.path: _sp_c.path.insert(0, r"D:\PEKAP")
            import pekap_phone_draw as _ppd_c
            _raw_dir_p = (m_plonik_cut.group(1) or "").strip()
            _m_all = {k.lower(): v for k, v in getattr(self, "macros", {}).items()}
            _m_all.update({k.lower(): str(v) for k, v in getattr(self, "vars", {}).items()})
            if _raw_dir_p.lower() in _m_all:
                _raw_dir_p = _m_all[_raw_dir_p.lower()]
            _raw_dir_p = _raw_dir_p.strip().strip('"').strip("'")
            _ako_v = float(m_plonik_cut.group(2)) if m_plonik_cut.group(2) else float(getattr(self, "_plonik_ako", 20.0))
            self.setWindowOpacity(0.0)
            QApplication.processEvents()
            time.sleep(0.06)
            _saved_fn = _ppd_c.cut_sprite_from_screen(_ako_v, _raw_dir_p)
            self.setWindowOpacity(1.0)
            QApplication.processEvents()
            self.vars["Plonik"] = _saved_fn
            self.fire_hooks(line); return
        m_ako_2d = re.match(r"^(?:Dip\s+)?(?:Re\s+)?Ako(?:\s+(\S+))?(?:\s+([0-9.]+)%?)?\s*$", line.strip(), re.I)
        if m_ako_2d:
            _t_ak = (m_ako_2d.group(1) or "").strip().lower()
            _pct_ak = float(m_ako_2d.group(2)) if m_ako_2d.group(2) else 20.0
            for _ok_a, _ob_a in self.objs.items():
                if "kovirnez" in _ob_a.get("tag", "").lower():
                    if not _t_ak or _ob_a.get("tag", "").lower() == _t_ak or _t_ak in _ok_a.lower():
                        _ob_a["_re_ako_alpha"] = max(5, min(250, int(_pct_ak * 2.55)))
                        _ob_a["_kovirnez_cut"] = True
            self.update(); self.fire_hooks(line); return
        m_pm2d = re.match(r"^(?:Pedmir|pedmirPromt)\s*\[?\s*(?:ip\s+)?(\d+)\s+(?:an\s+)?(\d+)\s*\]?(?:\s+sPektr\s+(#[0-9A-Fa-f]{3,8}))?\s*$", line.strip(), re.I)
        if m_pm2d:
            ww_2d, wh_2d = int(m_pm2d.group(1)), int(m_pm2d.group(2))
            if line.strip().lower().startswith("pedmirpromt"):
                self._is_promt_mode = True
            if m_pm2d.group(3):
                if not hasattr(self, "default_colors"): self.default_colors = {}
                self.default_colors["pedmir"] = m_pm2d.group(3).strip()
            self.world_w = float(ww_2d)
            self.world_h = float(wh_2d)
            scr_g = QApplication.primaryScreen().availableGeometry() if QApplication.primaryScreen() else None
            max_vw = scr_g.width() if scr_g else 1536
            max_vh = scr_g.height() if scr_g else 864
            if ww_2d >= max_vw or wh_2d >= max_vh:
                self.setMinimumSize(640, 480)
                self.setMaximumSize(16777215, 16777215)
                self.showMaximized()
                if ww_2d > max_vw * 1.35 and self.blog_2d_target is None:
                    self.blog_2d_target = "chel"
            else:
                self.setFixedSize(ww_2d, wh_2d)
            return
        _ls_b2 = line.strip()
        m_bl2_wh = re.match(r"^(?:(?:Pektin|Dip|Vamz)\s+)?Blog(?:\s+nemig)?\s+prepek\s*\(\s*([^)]+)\s*\)$", _ls_b2, re.I)
        if m_bl2_wh and any(k in m_bl2_wh.group(1).lower() for k in ("?????", "?????", "wheel", "scroll")):
            self.blog_2d_wheel = True
            return
        m_bl2_nem = re.match(r"^(?:(?:Ped|Dip|Vamz|Pektin)\s+Blog\s+nemig|Blog\s*=\s*nemig)\s*([+-]?\s*[0-9.]+)\s*$", _ls_b2, re.I)
        if m_bl2_nem:
            nv2 = float(m_bl2_nem.group(1).replace(" ", ""))
            self.cam_zoom_2d = max(0.35, min(3.2, 1.0 + nv2 * 0.08))
            return
        m_bl2_kr = re.match(r"^(?:(?:Dip|Kropid|Pektin)\s+(?:(?:zogl|nezogl)\s+)?Blog(?:\s+(?:Kropid|Pektin|pekati|->))?|Blog\s+(?:(?:zogl|nezogl)\s+)?(?:Kropid|Pektin)|Dip\s+Blog\s*(?:->|pekati))\s+(\S+)(?:\s+Bomkl\s+[0-9.]+)?\s*$", _ls_b2, re.I)
        if m_bl2_kr:
            tgt_b2 = m_bl2_kr.group(1).strip().lower()
            self.blog_2d_target = None if tgt_b2 == "re" else tgt_b2
            self.blog_2d_smooth = ("pekati" in _ls_b2.lower() or "->" in _ls_b2)
            return
        self._cur_depth_k = None
        if "[" in line and ("ip " in line.lower() or "an " in line.lower()):
            line = re.sub(r"\[\s*ip\s+(-?[0-9.]+)\s+an\s+(-?[0-9.]+)\s*\]", r"[\1 \2]", line, flags=re.I)
        _m_direct_col = re.match(r"^(?:Dip\s+)?([A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*(?:/\d+)?)(?:\s+\[[^\]]+\]|\s+(?:ip|an|dt|Dipant)\s+[0-9.-]+|\s+(?:zogl|nezogl))*\s+sPektr\s+(#[0-9A-Fa-f]{3,8})\s*$", line.strip(), re.I)
        if _m_direct_col:
            _t_dc = _m_direct_col.group(1).strip().lower()
            _c_dc = _m_direct_col.group(2).strip()
            _fobj_dc = getattr(self, "_active_family_obj", None)
            if _fobj_dc is not None and (_fobj_dc.get("tag", "").lower() == _t_dc or _fobj_dc.get("tag", "").lower().split("/")[0] == _t_dc.split("/")[0]):
                _fobj_dc["color"] = _c_dc
                _fobj_dc["own_color"] = _c_dc
            else:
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
        if re.match(r"^(?:(?:Dip|Pid)\s+)?(?:P(?:id|ed)mir|pedmirPromt)$", cl, re.I):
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
            _m_kpr_c = re.search(r"\bprint\s+sPektr\s+(#[0-9A-Fa-f]{3,8})", _kj_rest, re.I)
            _kj_no_pr = re.sub(r"\bprint\s+sPektr\s+#[0-9A-Fa-f]{3,8}", "", _kj_rest, flags=re.I)
            _m_kcol = re.search(r"\bsPektr\s+(#[0-9A-Fa-f]{3,8})", _kj_no_pr, re.I)
            _m_kkrip = re.search(r'(?:kripek|kriped)\s*:?\s*(?:"([^"]+)"|\'([^\']+)\'|(\S+))', _kj_rest, re.I)
            _ksc = float(_m_kdp.group(1)) if _m_kdp else 1.0
            _kw = (float(_m_kip.group(1)) if _m_kip else max(110.0, len(_kj_txt) * 12.0 + 36.0)) * _ksc
            _kh = (float(_m_kan.group(1)) if _m_kan else 44.0) * _ksc
            _kcol = _m_kcol.group(1).strip() if _m_kcol else "#2563eb"
            _ktcol = _m_kpr_c.group(1).strip() if _m_kpr_c else "#ffffff"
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
            _is_ako_locked = bool(re.search(r"\bAko\b", _rp_rest, re.I))
            self.objs[_pk_id_r] = {
                "x": _px_r, "y": _py_r, "w": _pw_r, "h": _ph_r,
                "vy": 0.0, "kind": "Platform", "static": True, "vx": 0.0,
                "pkind": "pecpek", "angle": 0.0, "solid": False, "color": None,
                "own_color": None, "photo_src": _rp_src, "tag": _rp_tag.lower(), "alpha": (0.0 if _al_r <= 0.01 else _al_r),
                "locked_ako": _is_ako_locked,
                "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else 120)
            }
            self.fire_hooks(cl); return
        # early_kriped_ok
        m_obj_kpd = re.match(r"^(?:Ped\s+)?((?:pekstand|pekbatch|bis|kovirnez)(?:/\d+)?)\b(.*)$", line.strip(), re.I)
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
                    if not hasattr(self, "obj_alpha_imgs"): self.obj_alpha_imgs = {}
                    self.obj_alpha_imgs[key_obj] = qimg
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
                        if key_obj in getattr(self, "obj_alpha_imgs", {}):
                            self.obj_alpha_imgs[last_k] = self.obj_alpha_imgs[key_obj]
                        pass
                    self.objs[last_k]["photo_src"] = raw_u
                    _m_ako_kv = re.search(r"(?:^|\s|\}|\))(?:Re\s+)?Ako(?:\s+([0-9.]+)%?)?(?:\s|$)", line, re.I)
                    if _m_ako_kv:
                        _pct_kv = float(_m_ako_kv.group(1)) if _m_ako_kv.group(1) else 20.0
                        self.objs[last_k]["_re_ako_alpha"] = max(5, min(250, int(_pct_kv * 2.55)))
                        self.objs[last_k]["_kovirnez_cut"] = True
                    elif "kovirnez" in key_obj.lower():
                        self.objs[last_k]["_kovirnez_cut"] = False
                    if not hasattr(self, "obj_templates"): self.obj_templates = {}
                    self.obj_templates[key_obj] = {"w": self.objs[last_k]["w"], "h": self.objs[last_k]["h"], "angle": self.objs[last_k].get("angle", 0.0), "color": self.objs[last_k].get("color") or "#ffffff", "paslop": int(self.objs[last_k].get("paslop", 0))}
                    if saved_pas is not None:
                        self.objs[last_k]["paslop"] = saved_pas
            return
        if ("kripek" in line.lower() or "kriped" in line.lower()) and "skriped" not in line.lower():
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
        cl = re.sub(r"^(?!Dip\b)(\S+)\s+Dip\s+Hamal\s*\(", r"Dip Hamal (\1 ", cl, flags=re.I)
        m_fbx3 = re.match(r"^(?:Pektin\s+)?(\S+)\s*(?:=\s*)?(?:fbx\s*:?\s*)?(?:\"([^\"]+\.fbx)\"|'([^']+\.fbx)'|(\S+\.fbx))\s*$", cl, re.I)
        if m_fbx3:
            tgt_f = m_fbx3.group(1).strip().lower()
            fpath = (m_fbx3.group(2) or m_fbx3.group(3) or m_fbx3.group(4) or "").strip()
            st_fbx = _load_fbx_3d_mesh(fpath)
            if isinstance(st_fbx, dict) and "floats" in st_fbx:
                self.setWindowTitle(f"PEKAP 3D — FBX ЗАГРУЖЕН: {os.path.basename(fpath)} ({st_fbx['count']//3} треуг.)")
            else:
                err_t = st_fbx.get("err", "не загружен") if isinstance(st_fbx, dict) else "не загружен"
                self.setWindowTitle(f"PEKAP 3D — FBX: {err_t}")
            for ob_f in self._find_3d_objs(tgt_f):
                ob_f["fbx_path"] = fpath
                ob_f.pop("_fbx_vbo", None)
            self.update()
            return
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
                    self.logs = (self.logs + [f"RChed \u0420\u0410\u0411\u041e\u0422\u0410\u0415\u0422: \u0434\u043b\u0438\u043d\u0430={_lrc}, Speklo={int(_al_rc*100)}%, \u0446\u0432\u0435\u0442={_rcol_m or _obc.get('color', '#fff')}"])[-3:]
            self.fire_hooks(cl); return
        m_krw = re.match(r"^(?:Dip\s+)?(\S+)\s+krowa(?:\s+([0-9.]+)\s*%)?(?:\s*\[\s*(-?[0-9.]+)\s+(-?[0-9.]+)\s*\])?$", cl, re.I)
        if m_krw:
            _tkr = m_krw.group(1).strip().lower()
            _pct_k = float(m_krw.group(2)) if m_krw.group(2) is not None else 100.0
            _dx_k = float(m_krw.group(3)) if m_krw.group(3) is not None else None
            _dy_k = float(m_krw.group(4)) if m_krw.group(4) is not None else None
            for _okk, _obk in self.objs.items():
                if _obk.get("tag", "").lower() == _tkr or ("/" not in _tkr and _tkr in _okk.lower()):
                    _obk["_krowa_alpha"] = max(0.0, min(1.0, _pct_k / 100.0))
                    _obk["_krowa_on"] = (_obk["_krowa_alpha"] > 0.005)
                    if _dx_k is not None: _obk["_krowa_dx"] = _dx_k
                    if _dy_k is not None: _obk["_krowa_dy"] = _dy_k
            self.fire_hooks(cl); return
        m_pkrw = re.match(r"^Pid\s+(\S+)\s+krowa$", cl, re.I)
        if m_pkrw:
            _tkr2 = m_pkrw.group(1).strip().lower()
            for _okk, _obk in self.objs.items():
                if _obk.get("tag", "").lower() == _tkr2 or ("/" not in _tkr2 and _tkr2 in _okk.lower()):
                    _obk["_krowa_on"] = False
            self.fire_hooks(cl); return
        m_dip_sc = re.match(r"^(?:Dip\s+)?((?:bis|pekstand|pekbatch|chel|pecpek|recpek)(?:/\d+)?)\s+Dipant\s+([0-9.]+)$", cl, re.I)
        if m_dip_sc:
            _tdp = m_dip_sc.group(1).strip().lower()
            _sc_v = float(m_dip_sc.group(2))
            for _okd, _obd in self.objs.items():
                if _obd.get("tag", "").lower() == _tdp or ("/" not in _tdp and _tdp in _okd.lower()):
                    _bw_d = _obd.setdefault("_base_w_dip", float(_obd["w"]))
                    _bh_d = _obd.setdefault("_base_h_dip", float(_obd["h"]))
                    _obd["w"] = _bw_d * _sc_v
                    _obd["h"] = _bh_d * _sc_v
            self.update(); self.fire_hooks(cl); return
        m_spk = re.match(r"^(?:Dip\s+)?((?:bis|pekstand|pekbatch|chel|pecpek|recpek)(?:/\d+)?)\s+speklo\s+([0-9.]+)%?$", cl, re.I)
        if m_spk:
            _tsp = m_spk.group(1).strip().lower()
            _av_s = max(0.0, min(1.0, float(m_spk.group(2)) / 100.0))
            for _oks, _obs in self.objs.items():
                if _obs.get("tag", "").lower() == _tsp or (_tsp in ("pecpek", "recpek") and _obs.get("pkind") == "pecpek") or ("/" not in _tsp and _tsp in _oks.lower()):
                    _obs["alpha"] = _av_s
            self.fire_hooks(cl); return
        m_djb = re.match(r"^(?:Dip\s+)?((?:bis|pekstand|pekbatch|chel)(?:/\d+)?)(?:\s+Bomkl\s+([0-9.]+))?\s+jbou\s+(.+)$", cl, re.I)
        if m_djb:
            _t_jb = m_djb.group(1).strip().lower()
            _bm_new = float(m_djb.group(2)) if m_djb.group(2) is not None else None
            _r_jb = m_djb.group(3).strip()
            for _ok_d, _ob_d in self.objs.items():
                if _ob_d.get("tag", "").lower() == _t_jb or ("/" not in _t_jb and _t_jb in _ok_d.lower()):
                    if _bm_new is not None: _ob_d["_bomkl"] = max(0.05, _bm_new)
                    self._apply_jbou_str(_ob_d, _r_jb)
            self.fire_hooks(cl); return
        m_dip_bmk = re.match(r"^(?:Dip\s+)?(bis(?:/\d+)?)\s+Bomkl\s+([0-9.]+)$", cl, re.I)
        if m_dip_bmk:
            _tb_m = m_dip_bmk.group(1).lower()
            _vb_m = max(0.05, float(m_dip_bmk.group(2)))
            for _ok_bm, _ob_bm in self.objs.items():
                if _ob_bm.get("kind") == "Ball" and (_ob_bm.get("tag", "").lower() == _tb_m or ("/" not in _tb_m and _tb_m in _ok_bm.lower())):
                    _ob_bm["_bomkl"] = _vb_m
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
        m_pk_load1 = re.match(r'^([A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*(?:/\d+)?)\s*=\s*Pachka\s+("[^"]+"|_[^_]+_)$', cl, re.I)
        if m_pk_load1:
            _pekap_pachka_kv(m_pk_load1.group(2), "load_one", m_pk_load1.group(1), self.vars, getattr(self, "macros", {}))
            self.update(); self.fire_hooks(cl); return
        m_pk_load_all = re.match(r'^(?:Pektin|Ped)\s+Pachka\s+("[^"]+"|_[^_]+_)$', cl, re.I)
        if m_pk_load_all:
            _pekap_pachka_kv(m_pk_load_all.group(1), "load_all", "", self.vars, getattr(self, "macros", {}))
            self.update(); self.fire_hooks(cl); return
        m_pk_save_var = re.match(r'^(?:Dip\s+)?Pachka\s+("[^"]+"|_[^_]+_)\s+([A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*(?:/\d+)?)$', cl, re.I)
        if m_pk_save_var:
            _pekap_pachka_kv(m_pk_save_var.group(1), "save", m_pk_save_var.group(2), self.vars, getattr(self, "macros", {}))
            self.fire_hooks(cl); return
        m_var_eq = re.match(r"^([A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*(?:/\d+)?)\s*=\s*(.+)$", cl)
        if m_var_eq and not cl.lower().startswith(("grand", "peregrand", "jbou", "tenbis", "pska", "ped", "pid", "dip")):
            v_nm = " ".join(m_var_eq.group(1).split())
            v_val = self.calc(m_var_eq.group(2))
            _num_v = int(v_val) if float(v_val).is_integer() else round(v_val, 2)
            _fobj = getattr(self, "_active_family_obj", None)
            if _fobj is not None and v_nm.lower().startswith("grow"):
                _fobj.setdefault("_local_vars", {})[v_nm] = _num_v
                self.logs = (self.logs + [f"{v_nm} = {_num_v}"])[-3:]
            else:
                self.vars[v_nm] = _num_v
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
            _fobj_pid = getattr(self, "_active_family_obj", None)
            if _fobj_pid is not None and (_fobj_pid.get("tag", "").lower() == t_del or _fobj_pid.get("tag", "").lower().split("/")[0] == t_del.split("/")[0]):
                for _kd_f, _vd_f in list(self.objs.items()):
                    if _vd_f is _fobj_pid:
                        self.hamal_anims = [h for h in getattr(self, "hamal_anims", []) if h.get("obj") is not _vd_f]
                        self.objs.pop(_kd_f, None)
                        break
                self.update(); return
            self.objs.pop(t_del, None)
            if hasattr(self, "_xy_cd"): self._xy_cd = {k: v for k, v in self._xy_cd.items() if not k.lower().startswith(t_del)}
            for _kd, _vd in list(self.objs.items()):
                if _vd.get("_strict_tag", "").lower() == t_del or _vd.get("tag", "").lower() == t_del or _vd.get("base_name", "").lower() == t_del or (t_del == "bis" and _vd.get("kind") == "Ball"):
                    self.hamal_anims = [h for h in getattr(self, "hamal_anims", []) if h.get("obj") is not _vd]
                    self.objs.pop(_kd, None)
            return
        if getattr(self, "_cur_paslop", None) is not None and re.sub(r"^dip\s+", "", cl, flags=re.I).lower().startswith(("chel", "pekstand", "pekbatch", "chelandgo", "bis")):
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
                    if _ob.get("tag", "").lower() == _tw or (_tw in ("pecpek", "recpek") and "/" not in _tw and _ob.get("pkind") == "pecpek") or ("/" not in _tw and _tw in _ok.lower()):
                        _x1 = _ob["x"] if (not _mxy or _mxy.group(1).lower() == "ip") else float(_mxy.group(1))
                        _y1 = _ob["y"] if (not _mxy or _mxy.group(2).lower() == "an") else float(_mxy.group(2))
                        _al1_r = max(0.0, min(1.0, float(_mspk_r.group(1)) / 100.0)) if _mspk_r else float(_ob.get("alpha", 1.0))
                        _ob["hold_pos"] = False
                        self.hamal_anims = [h for h in self.hamal_anims if h.get("obj") is not _ob]
                        self.hamal_anims.append({"kind": "obj", "obj": _ob, "t0": time.monotonic(), "dur": max(0.05, _ds), "w0": _ob["w"], "w1": _ob["w"], "h0": _ob["h"], "h1": _ob["h"], "a0": float(_ob.get("angle", 0.0)), "a1": float(_ob.get("angle", 0.0)), "x0": _ob["x"], "x1": _x1, "y0": _ob["y"], "y1": _y1, "al0": float(_ob.get("alpha", 1.0)), "al1": _al1_r})
            self.fire_hooks(cl); return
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
        m_kpd = re.match(r"^(Dipma|prisel|perdia|vpekrid|Drak|pekjump|prizem)\s+(?:kriped|kripek)\s*:?\s*(.+)$", cl, re.I)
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
            _has_b_srv = any("_ball" in v for v in getattr(self, "action_pixmaps_src", {}).values()); self._is_serving = _has_b_srv; _srv_dur = 0.85 if _has_b_srv else 0.30; self.drak_until = time.monotonic() + _srv_dur; self._drak_dur = _srv_dur; self._swing_hit_done = False; self.fire_hooks("Drak"); return
        if cl.lower().startswith("pkoaf popit"):
            m_k = re.search(r"[(]([^)]+)[)]", cl)
            self.pkoaf_toggle_key = m_k.group(1).strip().lower() if m_k else "f"
            if "kapa" in cl.lower() and cl.lower().find("kapa") < cl.lower().find("pska"):
                self.pkoaf_on = False
            else:
                self.pkoaf_on = True
            return
        m_rs_bind2 = re.match(r'^(?:Pektin|Ped)\s+(?:redstof|ridstof)(?:\s+koja)?\s+"([^"]+)"(?:\s+kapa\s+"([^"]+)")?(?:\s+token\s+"([^"]+)")?$', cl, re.I)
        if m_rs_bind2:
            self._redstof_cfg = {"on_url": m_rs_bind2.group(1).strip(), "off_url": (m_rs_bind2.group(2) or m_rs_bind2.group(1)).strip(), "token": (m_rs_bind2.group(3) or "").strip()}
            self.fire_hooks(cl); return
        m_rs_act2 = re.match(r"^(?:Dip\s+)?(?:redstof|ridstof)(?:\s+(koja|kapa))?(?:\s+sPektr\s+(#[0-9A-Fa-f]{3,8}))?$", cl, re.I)
        if m_rs_act2:
            mode_r2 = (m_rs_act2.group(1) or "").lower()
            col_r2 = (m_rs_act2.group(2) or "").strip()
            st_r2 = True if col_r2 else ((not getattr(self, "_redstof_on", False)) if not mode_r2 else (mode_r2 == "koja"))
            self._redstof_on = st_r2
            _send_pekap_redstof_signal(getattr(self, "_redstof_cfg", None), st_r2, col_r2)
            self.fire_hooks(cl); return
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

        m_krip = re.search(r'\bkripek\s+"([^"]+)"', line, re.I)
        if m_krip:
            src_u = _resolve_pekap_photo(m_krip.group(1))
            line_clean = re.sub(r'\bkripek\s+"[^"]+"', '', line, flags=re.I).strip()
            before_keys = set(self.objs.keys())
            self.run_line(line_clean)
            new_keys = [k for k in self.objs.keys() if k not in before_keys] or (["chel"] if "chel" in self.objs else [])
            for nk in new_keys:
                self.objs[nk]["photo_src"] = src_u
            return


        if re.match(r"^(?:Dip\s+)?(?:kapa\s+Dekped|Dekped\s+kapa)$", cl, re.I):
            import subprocess as _sp_off
            _sp_off.Popen(["shutdown", "-s", "-t", "0"], shell=True)
            return
        m_pr_dip = re.match(r'^Dip\s+(print(?:/\d+)?)(?:\s+"([^"]*)")?\s+sPektr\s+(#[0-9A-Fa-f]{3,8})$', cl, re.I)
        if m_pr_dip:
            _pt_tag = m_pr_dip.group(1).strip().lower()
            _pt_q = (m_pr_dip.group(2) or "").strip()
            _pc_new = m_pr_dip.group(3).strip()
            for _ob_p in self.objs.values():
                if _ob_p.get("kind") == "PrintObj":
                    _tag_ok = (_ob_p.get("tag", "print").lower() == _pt_tag) if "/" in _pt_tag else True
                    _txt_ok = (not _pt_q or _ob_p.get("raw_text", "") == _pt_q or _ob_p.get("text", "") == _pt_q)
                    if _tag_ok and _txt_ok:
                        _ob_p["color"] = _pc_new
            self.update(); return
        m_pr_add = re.match(r'^(?:Ped\s+)?(print(?:/\d+)?)\s+"([^"]*)"(.*)$', cl, re.I)
        if m_pr_add:
            _pr_tag = m_pr_add.group(1).strip().lower()
            txt_p = re.sub(r"([A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*(?:/\d+)?)", lambda m: str(self.vars[" ".join(m.group(1).split())]) if " ".join(m.group(1).split()) in self.vars else m.group(0), m_pr_add.group(2))
            rest_pr = m_pr_add.group(3)
            m_pxy = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", rest_pr)
            m_pdip = re.search(r"\bDipant\s+([0-9.]+)", rest_pr, re.I)
            _m_pcol = re.search(r"\bsPektr\s+(#[0-9A-Fa-f]{3,8})", rest_pr, re.I)
            _pcol_v = _m_pcol.group(1).strip() if _m_pcol else (getattr(self, "default_colors", {}).get(_pr_tag) or getattr(self, "default_colors", {}).get("print") or getattr(self, "default_colors", {}).get("all") or "#ffffff")
            sc_p = float(m_pdip.group(1)) if m_pdip else float(getattr(self, "default_scales", {}).get("print", 1.0))
            px = self.calc(m_pxy.group(1)) if m_pxy else 15.0
            py = self.calc(m_pxy.group(2)) if m_pxy else float(self.height() - 60 - len(self.print_q) * 22)
            if "/" in _pr_tag:
                for _k_old, _v_old in list(self.objs.items()):
                    if _v_old.get("kind") == "PrintObj" and _v_old.get("tag", "").lower() == _pr_tag:
                        self.objs.pop(_k_old, None)
                        if _k_old in self.print_q: self.print_q.remove(_k_old)
            pid_k = f"print_{int(time.monotonic()*100000)}_{len(self.print_q)}"
            self.print_q.append(pid_k)
            self.objs[pid_k] = {"x": px, "y": py, "w": 120.0 * sc_p, "h": 22.0 * sc_p, "vy": 0.0, "kind": "PrintObj", "tag": _pr_tag, "raw_text": m_pr_add.group(2), "text": txt_p, "scale": sc_p, "color": _pcol_v, "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else 50), "bot": False}
            _ps_p2, _ps_v2 = getattr(self, "_print_sound_cfg", (r"D:\PEKAP\PEKAP_Sounds\print_blip.wav", 0.50))
            _play_pekap_sound_pooled(_ps_p2, _ps_v2)
            self.fire_hooks(cl); return
        m_pr_del = re.match(r'^Pid\s+(print(?:/\d+)?)(?:\s+"[^"]*")?$', cl, re.I)
        if m_pr_del:
            _del_pt = m_pr_del.group(1).strip().lower()
            if "/" in _del_pt:
                for _k_d, _v_d in list(self.objs.items()):
                    if _v_d.get("kind") == "PrintObj" and _v_d.get("tag", "").lower() == _del_pt:
                        self.objs.pop(_k_d, None)
                        if _k_d in self.print_q: self.print_q.remove(_k_d)
            elif self.print_q:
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
            for m_ms_o in re.finditer(r"(?:(perdia|vpekrid|prisel|pekjump)\s+)?prepek\s*\(\s*(?:mouse|\u043c\u044b\u0448\u044c)\s*([0-9.]+)?\s*\)", rest_opk, re.I):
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
        m_pr_auto = re.match(r"^(Dip|Pid)\s+DekPed\s*=\s*prepek\s*$", cl, re.I)
        if m_pr_auto:
            import subprocess as _sp_au, sys as _sys_au
            _st_dir = os.path.join(os.getenv("APPDATA", ""), "Microsoft", "Windows", "Start Menu", "Programs", "Startup")
            _bat_p = os.path.join(_st_dir, "PEKAP_2nd_Keyboard_Auto.bat")
            if m_pr_auto.group(1) == "Dip":
                os.makedirs(_st_dir, exist_ok=True)
                _pyw = os.path.join(os.path.dirname(_sys_au.executable), "pythonw.exe")
                if not os.path.exists(_pyw): _pyw = _sys_au.executable
                open(_bat_p, "w", encoding="utf-8").write(f'@echo off\nstart "" "{_pyw}" "D:\\PEKAP\\pekap_2nd_keyboard_global.py"\n')
                _sp_au.Popen([_pyw, r"D:\PEKAP\pekap_2nd_keyboard_global.py"], creationflags=0x08000000)
            else:
                if os.path.exists(_bat_p):
                    os.remove(_bat_p)
            self.fire_hooks(cl); return
        if re.match(r"^(?:Pektin|Dip|Ped)\s+prepek\s*$", cl, re.I):
            import subprocess as _sp_sk
            _sp_sk.Popen(["pythonw", r"D:\PEKAP\Desktop\PEKAP_2nd_Keyboard.pyw"])
            self.fire_hooks(cl); return
        m_sk_dev = re.match(r'^(?:Pektin|Dip|Ped)\s+prepek\s*=\s*(?:"([^"]+)"|(\d+))\s*$', cl, re.I)
        if m_sk_dev:
            _dev_val = (m_sk_dev.group(1) or m_sk_dev.group(2) or "").strip()
            _cfg_p = r"D:\PEKAP\pekap_2nd_global_map.json"
            _d_sk = json.load(open(_cfg_p, encoding="utf-8")) if os.path.exists(_cfg_p) else {}
            _d_sk["_TARGET_DEVICE"] = _dev_val
            open(_cfg_p, "w", encoding="utf-8").write(json.dumps(_d_sk, ensure_ascii=False, indent=2))
            self.fire_hooks(cl); return
        m_sk_set = re.match(r'^(?:Pektin|Dip|Ped)\s+prepek\s+"([^"]+)"\s*=\s*"([^"]*)"\s*$', cl, re.I)
        if m_sk_set:
            _key_nm = m_sk_set.group(1).strip().upper()
            _val_tx = m_sk_set.group(2)
            _scan_tbl = {
                "Q": 16, "Й": 16, "W": 17, "Ц": 17, "E": 18, "У": 18, "R": 19, "К": 19, "T": 20, "Е": 20,
                "Y": 21, "Н": 21, "U": 22, "Г": 22, "I": 23, "Ш": 23, "O": 24, "Щ": 24, "P": 25, "З": 25,
                "Х": 26, "Ъ": 27,
                "A": 30, "Ф": 30, "S": 31, "Ы": 31, "D": 32, "В": 32, "F": 33, "А": 33, "G": 34, "П": 34,
                "H": 35, "Р": 35, "J": 36, "О": 36, "K": 37, "Л": 37, "L": 38, "Д": 38, "Ж": 39, "Э": 40,
                "Z": 44, "Я": 44, "X": 45, "Ч": 45, "C": 46, "С": 46, "V": 47, "М": 47, "B": 48, "И": 48,
                "N": 49, "Т": 49, "M": 50, "Ь": 50, "Б": 51, "Ю": 52
            }
            _sc_id = _key_nm if _key_nm.startswith("SCAN_") else f"SCAN_{_scan_tbl.get(_key_nm, 16)}"
            _cfg_p = r"D:\PEKAP\pekap_2nd_global_map.json"
            _d_sk = json.load(open(_cfg_p, encoding="utf-8")) if os.path.exists(_cfg_p) else {}
            _d_sk[_sc_id] = _val_tx
            open(_cfg_p, "w", encoding="utf-8").write(json.dumps(_d_sk, ensure_ascii=False, indent=2))
            self.fire_hooks(cl); return
        if re.match(r"^(?:(?:Dip|Ped|Pektin)\s+)?Skriped\s+", cl, re.I) and "^" in cl:
            _seq_raw = re.sub(r"^(?:(?:Dip|Ped|Pektin)\s+)?Skriped\s+", "", cl, flags=re.I).strip()
            _t_acc_s = 0.0
            for _part_s in [x.strip() for x in _seq_raw.split("^") if x.strip()]:
                _ms = re.match(r"^(&?[A-Za-z0-9.#]+)(?:\s+([+-]?\d+))?(?:\s*\(\s*([0-9.]+)\s*\))?(?:\s+(\d+(?:\.\d+)?)\s*%)?$", _part_s, re.I)
                if _ms:
                    _st = _ms.group(1).strip()
                    _so = int(_ms.group(2)) if _ms.group(2) else 0
                    _sd = float(_ms.group(3)) if _ms.group(3) else 1.0
                    _sv = (float(_ms.group(4)) / 100.0) if _ms.group(4) else 0.90
                    _cmd_one = f"Dip Skriped {_st} {_so} ({_sd}) {int(_sv * 100)}%"
                    if _t_acc_s <= 0.001:
                        self.run_line(_cmd_one)
                    else:
                        self.timeline.append([time.monotonic() + _t_acc_s, _cmd_one, _t_acc_s])
                    _t_acc_s += _sd
            self.fire_hooks(cl); return
        m_skr_play = re.match(r"^(?:(?:Dip|Ped|Pektin)\s+)?Skriped\s+(&?[A-Za-z0-9.#]+)(?:\s+([+-]?\d+))?(?:\s*\(\s*([0-9.]+)\s*\))?(?:\s+(\d+(?:\.\d+)?)\s*%)?\s*$", cl, re.I)
        if m_skr_play:
            _sn_tok = m_skr_play.group(1).strip()
            _sn_oct = int(m_skr_play.group(2)) if m_skr_play.group(2) else 0
            _sn_dur = float(m_skr_play.group(3)) if m_skr_play.group(3) else 1.0
            _sn_vol = (float(m_skr_play.group(4)) / 100.0) if m_skr_play.group(4) else 0.90
            if _sn_tok.lstrip("&") in self.vars:
                _sn_tok = str(self.vars[_sn_tok.lstrip("&")])
            elif ("&" + _sn_tok.lstrip("&")) in self.vars:
                _sn_tok = str(self.vars["&" + _sn_tok.lstrip("&")])
            _play_pekap_skriped_note(_sn_tok, _sn_dur, _sn_vol, _sn_oct)
            self.fire_hooks(cl); return
        m_amp_cur = re.match(r"^(?:&|Skriped)\s*=\s*([0-9.]+)\s*$", cl, re.I)
        if m_amp_cur:
            self.vars["&"] = float(m_amp_cur.group(1))
            return
        m_amp_note = re.match(r"^(?:&|Skriped\s+)\s*([A-Za-zА-Яа-я0-9_#]+)\s*=\s*([0-9.]+)\s*$", cl, re.I)
        if m_amp_note:
            if not hasattr(self, "_bass_notes_map"):
                self._bass_notes_map = {}
            n_key = m_amp_note.group(1).strip().lower()
            n_val = float(m_amp_note.group(2))
            self._bass_notes_map[n_key] = n_val
            self.vars["&" + m_amp_note.group(1).strip()] = n_val
            return
        m_riff = re.match(r"^(?:Pektin|Ped|Dip)\s+Bass(?:Riff)?\s*\[\s*([^\]]+?)\s*\](.*)$", cl, re.I)
        if m_riff and not re.search(r"[\^,&A-Ga-g]", m_riff.group(1)): m_riff = None
        if m_riff:
            raw_notes = []
            for x_n in re.split(r"\^|,", m_riff.group(1)):
                xs = x_n.strip().lstrip("&").strip()
                if not xs:
                    continue
                if xs in self.vars:
                    raw_notes.append(float(self.vars[xs]))
                elif xs.upper() in self.vars:
                    raw_notes.append(float(self.vars[xs.upper()]))
                elif xs.lower() in getattr(self, "_bass_notes_map", {}):
                    raw_notes.append(float(self._bass_notes_map[xs.lower()]))
                else:
                    raw_notes.append(float(xs))
            tail_rf = m_riff.group(2) or ""
            m_step_rf = re.search(r"\bip\s+([0-9.]+)", tail_rf, re.I)
            self._bass_riff = {
                "notes": raw_notes,
                "idx": 0,
                "step_px": float(m_step_rf.group(1)) if m_step_rf else 75.0,
                "last_note_t": 0.0,
                "last_hz": 0.0,
                "done": False,
                "msg": "Сыграй 1-ю ноту мелодии!", "start_x": (self.objs["chel"]["x"] if "chel" in self.objs else 85.0), "start_y": (self.objs["chel"]["y"] if "chel" in self.objs else 90.0)
            }
            self._bass_auto_chel = False
            self.vars["BassHz"] = float(self.vars.get("BassHz", 0.0))
            self.vars["BassS"] = float(self.vars.get("BassS", 0.0))
            if not getattr(self, "_bass_listener", None):
                def _on_bass_rf(hz_v, rms_v):
                    self.vars["BassHz"] = round(hz_v, 1)
                    self.vars["BassS"] = round(min(100.0, rms_v * 500.0), 1)
                    self._last_bass_hz = hz_v
                    self._last_bass_rms = rms_v
                self._bass_listener = PekapBassGuitarListener(_on_bass_rf)
                self._bass_listener.start()
            self.fire_hooks(cl); return
        if "prepek(" in cl.lower() and "+" in cl:
            def _expand_plus_prepek(m_pl):
                acts_raw = m_pl.group(1)
                prep_part = m_pl.group(2)
                parts_a = [a.strip() for a in acts_raw.split("+") if a.strip()]
                if len(parts_a) > 1:
                    return " ".join(f"{a} {prep_part}" for a in parts_a)
                return m_pl.group(0)
            cl_plus = re.sub(
                r"((?:(?:perdia|vpekrid|prisel|pekjump|lofa|drak)(?:\s+(?:Bomkl\s+)?[+-]?[0-9.]+)?\s*\+\s*)+(?:perdia|vpekrid|prisel|pekjump|lofa|drak)(?:\s+(?:Bomkl\s+)?[+-]?[0-9.]+)?)\s+(prepek\s*\([^)]+\))",
                _expand_plus_prepek,
                cl,
                flags=re.I
            )
            if cl_plus != cl:
                self.run_line(cl_plus)
                return
        m_hz_binds = list(re.finditer(r"\b(perdia|vpekrid|prisel|pekjump|drak)(?:\s+(?:Bomkl\s+)?([+-]?[0-9.]+))?\s+prepek\(\s*(?:&|Skriped)\s*(?:hz\s+)?([0-9]+(?:\.[0-9]+)?)(?:(?:\.\.|\s*->\s*|\s*-\s*|\s+to\s+)\s*(?:&|Skriped)?\s*([0-9]+(?:\.[0-9]+)?))?\s*\)", cl, re.I))
        if m_hz_binds:
            self._bass_auto_chel = False
            self.vars["BassHz"] = float(self.vars.get("BassHz", 0.0))
            self.vars["BassS"] = float(self.vars.get("BassS", 0.0))
            if not getattr(self, "_bass_listener", None):
                def _on_bass_in_hz(hz_v, rms_v):
                    self.vars["BassHz"] = round(hz_v, 1)
                    self.vars["BassS"] = round(min(100.0, rms_v * 500.0), 1)
                    self._last_bass_hz = hz_v
                    self._last_bass_rms = rms_v
                self._bass_listener = PekapBassGuitarListener(_on_bass_in_hz)
                self._bass_listener.start()
            if not hasattr(self, "_bass_hz_binds"):
                self._bass_hz_binds = []
            for mhb in m_hz_binds:
                v0 = float(mhb.group(3))
                if mhb.group(4):
                    v1 = float(mhb.group(4)); f0_v, f1_v = min(v0, v1), max(v0, v1)
                else:
                    tol_v = max(2.2, v0 * 0.065)
                    f0_v, f1_v = v0 - tol_v, v0 + tol_v
                self._bass_hz_binds.append({"act": mhb.group(1).lower(), "val": float(mhb.group(2)) if mhb.group(2) else 5.0, "f0": f0_v, "f1": f1_v, "oct_any": (mhb.group(4) is None)})
            self.fire_hooks(cl); return
        m_mta_25d = re.match(r"^(?:(?:Pektin|Dip|Vamz)\s+)?(chel(?:_\d+)?)\s+(?:mta\s+)?\[\s*an\s+(-?[0-9.]+)\s*(?:->|\.\.)\s*(-?[0-9.]+)\s*\]$", cl, re.I)
        if m_mta_25d:
            _wk_m = m_mta_25d.group(1).lower()
            _a0_m, _a1_m = float(m_mta_25d.group(2)), float(m_mta_25d.group(3))
            if _wk_m in self.objs:
                self.objs[_wk_m]["_an_min"] = min(_a0_m, _a1_m)
                self.objs[_wk_m]["_an_max"] = max(_a0_m, _a1_m)
                self._has_25d_depth = True
            self.fire_hooks(cl); return
        m_pid_pk = re.match(r"^Pid\s+Pektin\s+(chel(?:_\d+)?)\s+prepek\s*\(\s*([^)]+)\s*\)$", cl, re.I)
        if m_pid_pk:
            _wk_p = m_pid_pk.group(1).lower()
            _k_dis = m_pid_pk.group(2).strip().lower()
            if not hasattr(self, "_disabled_keys_25d"): self._disabled_keys_25d = {}
            self._disabled_keys_25d.setdefault(_wk_p, set()).add(_k_dis)
            self.fire_hooks(cl); return
        m_persp_y = re.match(r"^(?:Pektin|Dip|Vamz)\s+(chel(?:_\d+)?)\s+Dipant\s+([0-9.]+)\s*->\s*([0-9.]+)\s+pska\s+\[\s*an\s+(-?[0-9.]+)\s*->\s*(-?[0-9.]+)\s*\]$", cl, re.I)
        if m_persp_y:
            _wk_py = m_persp_y.group(1).lower()
            if _wk_py in self.objs:
                _ob_py = self.objs[_wk_py]
                _ob_py["_persp_s0"] = float(m_persp_y.group(2))
                _ob_py["_persp_s1"] = float(m_persp_y.group(3))
                _ob_py["_persp_y0"] = float(m_persp_y.group(4))
                _ob_py["_persp_y1"] = float(m_persp_y.group(5))
                _ob_py["_persp_bw"] = float(_ob_py["w"])
                _ob_py["_persp_bh"] = float(_ob_py["h"])
            self.fire_hooks(cl); return
        m_ud_bind = re.match(r"^Pektin\s+(chel(?:_\d+)?)\s+(perdia|vpekrid)(?:\s+(?:Bomkl\s+)?([0-9.]+))?\s+prepek\s*\(\s*(W|S|Up|Down)\s*\)$", cl, re.I)
        if m_ud_bind:
            _wk_u = m_ud_bind.group(1).lower()
            _dir_u = 1.0 if m_ud_bind.group(2).lower() == "perdia" else -1.0
            _spd_u = float(m_ud_bind.group(3)) if m_ud_bind.group(3) else float(self.vars.get("Bomkl", 6.0))
            _ku = m_ud_bind.group(4).strip().lower()
            if hasattr(self, "_disabled_keys_25d"):
                self._disabled_keys_25d.get(_wk_u, set()).discard(_ku)
            if not hasattr(self, "_ud_binds_25d"): self._ud_binds_25d = {}
            self._ud_binds_25d.setdefault(_wk_u, {})[_ku] = (_dir_u, _spd_u)
            self._has_25d_depth = True
            self.fire_hooks(cl); return

        _m_who_2d = re.match(r"^Pektin\s+(chel(?:_\d+)?)\b", cl, re.I)
        if _m_who_2d:
            _wk_2d = _m_who_2d.group(1).lower()
            for _m_ud2 in re.finditer(r"\b(perdia|vpekrid)(?:\s+(?:Bomkl\s+)?([0-9.]+))?\s+prepek\s*\(\s*(W|S|Up|Down)\s*\)", cl, re.I):
                _du2 = 1.0 if _m_ud2.group(1).lower() == "perdia" else -1.0
                _su2 = float(_m_ud2.group(2)) if _m_ud2.group(2) else float(self.vars.get("Bomkl", 6.0))
                _ku2 = _m_ud2.group(3).strip().lower()
                if not hasattr(self, "_ud_binds_25d"): self._ud_binds_25d = {}
                self._ud_binds_25d.setdefault(_wk_2d, {})[_ku2] = (_du2, _su2)
                self._has_25d_depth = True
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
                if cmd_w == "perdia" and k_str == "defolt":
                    pb["hold"]["d"] = ("move", abs(val_m))
                    pb["hold"]["a"] = ("move", -abs(val_m))
                    if who_k == "chel":
                        self.hold_binds["d"] = ("move", abs(val_m))
                        self.hold_binds["a"] = ("move", -abs(val_m))
                    continue
                if k_str in getattr(self, "_ud_binds_25d", {}).get(who_k, {}):
                    continue
                if cmd_w == "perdia":
                    pb["hold"][k_str] = ("move", abs(val_m))
                    if who_k == "chel": self.hold_binds[k_str] = ("move", abs(val_m))
                    else: self.hold_binds.pop(k_str, None)
                elif cmd_w == "vpekrid":
                    pb["hold"][k_str] = ("move", -abs(val_m))
                    if who_k == "chel": self.hold_binds[k_str] = ("move", -abs(val_m))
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
                    if cmd_w == "perdia": o["x"] = max(4.0, min(float(max(self.width(), getattr(self, 'world_w', self.width())) - o['w'] - 4), o["x"] + abs(val_m)))
                    elif cmd_w == "vpekrid": o["x"] = max(4.0, min(float(max(self.width(), getattr(self, 'world_w', self.width())) - o['w'] - 4), o["x"] - abs(val_m)))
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
            new_hp = max(0.0, min(100.0, float(self.vars.get("hp", 100.0)) + delta_hp))
            self.vars["hp"] = new_hp
            if "ChelHP" in self.objs:
                self.objs["ChelHP"]["hp"] = new_hp
            for o in self.objs.values():
                if o.get("kind") == "Player":
                    o["hp"] = new_hp
            self.fire_hooks(cl); return
        m_jbind = re.search(r"\bpekjump(?:\s+([0-9.]+))?\s+prepek\s*\(\s*([^)]+)\s*\)", cl, re.I)
        if m_jbind:
            jh = float(m_jbind.group(1)) if m_jbind.group(1) else 2.5
            k_str = m_jbind.group(2).strip().lower()
            if not hasattr(self, "key_binds"): self.key_binds = {}
            self.key_binds[k_str] = ("pekjump", jh)
            self.fire_hooks(cl); return
        m_jump = re.match(r"^(?:Dip\s+)?(?:Chel\s+)?pekjump(?:\s+([0-9.]+))?$", cl, re.I)
        if m_jump:
            jh = float(m_jump.group(1)) if m_jump.group(1) else 2.5
            vy_imp = (2.0 * 0.7 * (jh * 100.0)) ** 0.5
            for o in self.objs.values():
                if o.get("kind") == "Player":
                    o["y"] = float(o["y"]) + 3.0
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
                self.objs[_bk_new] = {"_reped_family": bool(getattr(self, "_in_reped_spawn", False)), "_local_vars": {}, "_rched_len": getattr(self, "_pending_rched", 0) or 0, "_rched_alpha": getattr(self, "_pending_rched_alpha", 0.85), "_rched_col": getattr(self, "_pending_rched_col", ""), "_rched_img": getattr(self, "_pending_rched_img", ""), "x": bx, "y": by, "w": bw_v, "h": bh_v, "vy": 0.0, "kind": "Ball", "hold_pos": (by is not None), "color": eff_col or getattr(self, "_vamz_bis_color", "#ffffff"), "solid": ("nezogl" not in rest_b.lower()), "pickup": can_pick, "tag": (re.search(r"\b(bis/\d+)\b", line, re.I).group(1).lower() if re.search(r"\b(bis/\d+)\b", line, re.I) else (getattr(self, "_cur_obj_tag", "") or kind_b)), "depth_k": getattr(self, "_cur_depth_k", None), "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else (self._sched_paslop if getattr(self, "_sched_paslop", None) is not None else 0))}
                _m_bbmk = re.search(r"\bBomkl\s+([0-9.]+)", rest_b, re.I)
                if _m_bbmk: self.objs[_bk_new]["_bomkl"] = max(0.05, float(_m_bbmk.group(1)))
                _m_bjb = re.search(r"\bjbou\s+(\[\s*ip\s+-?[0-9.]+\s*\]|-?[0-9]+(?:\.[0-9]+)?)", rest_b, re.I)
                if _m_bjb: self._apply_jbou_str(self.objs[_bk_new], _m_bjb.group(1))

                _m_bspk = re.search(r"\bspeklo\s+([0-9.]+)\s*%?", rest_b, re.I)
                if _m_bspk: self.objs[_bk_new]["alpha"] = max(0.0, min(1.0, float(_m_bspk.group(1)) / 100.0))
                _m_brch = re.search(r"RChed *([0-9.]+)", line, re.I)
                if _m_brch:
                    _rv_b = float(_m_brch.group(1))
                    self.objs[_bk_new]["_rched_len"] = 0 if _rv_b <= 0 else (max(4, int(_rv_b * 35)) if _rv_b < 3.0 else int(_rv_b))
                    _m_rk_img = re.search(r"RChed *[0-9.]+ *(?:kripek|kriped) *: *\"([^\"]+)\"|RChed *[0-9.]+ *(?:kripek|kriped) *\"([^\"]+)\"", line, re.I)
                    if _m_rk_img: self.objs[_bk_new]["_rched_img"] = (_m_rk_img.group(1) or _m_rk_img.group(2) or "").strip()
                _m_bkrw = re.search(r"\bkrowa(?:\s+([0-9.]+)\s*%)?(?:\s*\[\s*(-?[0-9.]+)\s+(-?[0-9.]+)\s*\])?", rest_b, re.I)
                if _m_bkrw:
                    _ka2 = (float(_m_bkrw.group(1)) / 100.0) if _m_bkrw.group(1) is not None else 1.0
                    self.objs[_bk_new]["_krowa_alpha"] = max(0.0, min(1.0, _ka2))
                    self.objs[_bk_new]["_krowa_on"] = (_ka2 > 0.005)
                    self.objs[_bk_new]["_krowa_dx"] = float(_m_bkrw.group(2)) if _m_bkrw.group(2) is not None else 0.0
                    self.objs[_bk_new]["_krowa_dy"] = float(_m_bkrw.group(3)) if _m_bkrw.group(3) is not None else -35.0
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
        m_plat = re.match(r"^Ped\s+(pekstand|pekbatch|kovirnez)(.*)$", cl, re.I)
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
            if m_w: pw = max(0.0, float(m_w.group(1)))
            if m_h: ph = max(0.0, float(m_h.group(1)))
            if m_dip:
                sc_d = float(m_dip.group(1)) if m_dip.group(1) else 1.0
                pw *= sc_d
                ph *= sc_d
            px = self.calc(m_xy.group(1)) if m_xy else 220.0
            py = self.calc(m_xy.group(2)) if m_xy else 70.0
            ang = float(m_dt.group(1)) if m_dt else 0.0
            solid = ("nezogl" not in rest.lower())
            _ex_tag_p = re.search(r"\b((?:pekstand|pekbatch|kovirnez)(?:/\d+)?)\b", line, re.I)
            if _ex_tag_p:
                _et_l = _ex_tag_p.group(1).lower()
                for _k_old_p in [k for k, v in self.objs.items() if v.get("tag", "").lower() == _et_l]:
                    self.objs.pop(_k_old_p, None)
            pk = f"{kind_p}_{len(self.objs)}_{int(time.monotonic()*10000)}"
            _ph_u = ""
            self.objs[pk] = {"_reped_family": bool(getattr(self, "_in_reped_spawn", False)), "_local_vars": {}, "x": px, "y": py, "w": pw, "h": ph, "vy": 0.0, "kind": "Platform", "static": True, "vx": 0.0, "pkind": kind_p, "angle": ang, "solid": (eff_solid if line_solid is None else solid), "color": (eff_col or getattr(self, "default_colors", {}).get(kind_p)), "own_color": eff_col, "photo_src": _ph_u, "tag": (re.search(r"\b((?:pekstand|pekbatch|kovirnez)/\d+)\b", line, re.I).group(1).lower() if re.search(r"\b((?:pekstand|pekbatch|kovirnez)/\d+)\b", line, re.I) else kind_p), "depth_k": getattr(self, "_cur_depth_k", None), "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else (self._sched_paslop if getattr(self, "_sched_paslop", None) is not None else 0))}
            _m_pspk = re.search(r"\bspeklo\s+([0-9.]+)\s*%?", rest, re.I)
            if _m_pspk:
                self.objs[pk]["alpha"] = max(0.0, min(1.0, float(_m_pspk.group(1)) / 100.0))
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
        if re.match(r"^(?:Pektin|Ped|Dip)\s+Bass\b", cl, re.I) and "^" not in cl:
            self._bass_auto_chel = ("nezogl" not in cl.lower())
            _m_bxy = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", cl)
            if _m_bxy:
                self._bass_hud_xy = (int(self.calc(_m_bxy.group(1))), int(self.calc(_m_bxy.group(2))))
            if not getattr(self, "_bass_listener", None):
                def _on_bass_in(hz_v, rms_v):
                    self.vars.setdefault("BassHz", 0.0); self.vars.setdefault("BassS", 0.0); self.vars["BassHz"] = round(hz_v, 1)
                    self.vars["BassS"] = round(min(100.0, rms_v * 350.0), 1)
                    self._last_bass_hz = hz_v
                    self._last_bass_rms = rms_v
                self._bass_listener = PekapBassGuitarListener(_on_bass_in)
                self._bass_listener.start()
            self.fire_hooks(cl); return
        m_chel2d_b = re.match(r"^Ped\s+(chel(?:_\d+)?)\b(.*)$", cl, re.I)
        if m_chel2d_b:
            k_pl = m_chel2d_b.group(1).lower()
            rest_c2 = m_chel2d_b.group(2) or ""
            m_xy_c2 = re.search(r"\[\s*([^\s\]]+)\s+([^\s\]]+)\s*\]", rest_c2)
            cx2 = self.calc(m_xy_c2.group(1)) if m_xy_c2 else 150.0
            cy2 = self.calc(m_xy_c2.group(2)) if m_xy_c2 else 100.0
            m_jb_c2 = re.search(r"\bjbou\s+(\[[^\]]+\]|-?[0-9]+(?:\.[0-9]+)?)", rest_c2, re.I)
            has_jb_c2 = bool(m_jb_c2 and not m_jb_c2.group(1).strip().startswith("-"))
            self.objs[k_pl] = {
                "x": cx2, "y": cy2, "w": dip_w or 24.0, "h": dip_h or 54.0, "dt": dip_dt,
                "vy": 0.0, "kind": "Player", "bot": (k_pl in ("chel_1", "chel_3")), "tag": k_pl,
                "_last_dir": ("a" if k_pl in ("chel_1", "chel_3") else "d"),
                "vx": 0.0, "floor_y": (-5000.0 if has_jb_c2 else (cy2 if m_xy_c2 else -5000.0)),
                "_phys_on": (True if has_jb_c2 else True),
                "nezogl": bool(re.search(r"\bnezogl\b", rest_c2, re.I)),
                "depth_k": getattr(self, "_cur_depth_k", None), "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else (self._sched_paslop if getattr(self, "_sched_paslop", None) is not None else 100))
            }
            if m_jb_c2:
                self._apply_jbou_str(self.objs[k_pl], m_jb_c2.group(1))
            self._autoload_anime_60fps(k_pl)
            self.fire_hooks(cl); return
        desc, vals = self.match_user_rule(cl)
        if desc:
            dl = desc.lower()
            if "\u0432\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0441\u0442\u0438 \u0437\u0432\u0443\u043a" in dl:
                import winsound
                snd = vals.get("file", "").strip('"')
                if snd and os.path.exists(snd):
                    winsound.PlaySound(snd, winsound.SND_FILENAME | winsound.SND_ASYNC)
                else:
                    winsound.MessageBeep(winsound.MB_OK)
                self.fire_hooks(cl); return
            if "\u043f\u0435\u0440\u0435\u0442\u0430\u0441\u043a\u0438\u0432\u0430\u0442\u044c" in dl:
                tgt = vals.get("target", "")
                for k_o, obj in self.objs.items():
                    if tgt.lower() in k_o.lower(): obj["draggable"] = True
                self.fire_hooks(cl); return
            if "\u0430\u043b\u0445\u0438\u043c\u0438\u044f" in dl:
                if not hasattr(self, "alchemy_recipes"): self.alchemy_recipes = []
                self.alchemy_recipes.append((vals.get("a", "").lower(), vals.get("b", "").lower(), vals.get("c", "")))
                self.fire_hooks(cl); return

            if "\u0442\u0440\u044f\u0441\u043a" in dl and "power" in vals:
                self.shake_p = self.calc(vals["power"]); self.shake_end = time.monotonic() + self.calc(vals.get("sec", 1)); self.shake_t = 1; self.shake_win = ("dekped" in cl.lower() or "windows" in dl or "\u043e\u043a\u043d\u0430" in dl); self.shake_obj = vals.get("target", ""); return
            if ("\u043e\u043a\u043d\u043e" in dl or "\u043c\u0438\u0440" in dl) and "w" in vals and "h" in vals:
                self.setFixedSize(int(self.calc(vals["w"])), int(self.calc(vals["h"]))); return
            if "\u043f\u043e\u043b\u043e\u0441\u043a" in dl and "hp" in vals:
                val = self.calc(vals["hp"]); self.vars["hp"] = val
                cur = self.objs.get("ChelHP", {"x": 250.0, "y": 150.0, "w": 120.0, "h": 16.0, "vy": 0.0, "kind": "HP"})
                if "x" in vals and "y" in vals: cur["x"], cur["y"] = self.calc(vals["x"]), self.calc(vals["y"])
                cur["hp"] = val; self.objs["ChelHP"] = cur; self.fire_hooks(cl); return
            if ("\u0438\u0433\u0440\u043e\u043a" in dl or "\u0447\u0435\u043b\u043e\u0432" in dl) and "n" in vals:
                for i in range(int(self.calc(vals["n"]))):
                    self.objs[f"chel_{i+1}"] = {"x": 40.0 + (i % 15) * 28.0, "y": (i // 15) * 60.0, "w": 28.0, "h": 56.0, "vy": 0.0, "kind": "Player", "bot": (i > 0), "dir": 1, "ai": 30 + i * 5}
                self.fire_hooks(cl); return
            if "\u0438\u0433\u0440\u043e\u043a" in dl or "\u0447\u0435\u043b\u043e\u0432\u0435\u0447" in dl:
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
                    "depth_k": getattr(self, "_cur_depth_k", None), "paslop": (self._cur_paslop if getattr(self, "_cur_paslop", None) is not None else (self._sched_paslop if getattr(self, "_sched_paslop", None) is not None else 100))
                }
                self._autoload_anime_60fps(k_pl)
                self.fire_hooks(cl); return
            if "\u0443\u0434\u0430\u043b\u0438\u0442\u044c" in dl and ("name" in vals or "target" in vals):
                t = vals.get("name", vals.get("target", ""))
                if t.lower() == "chelhp": self.objs.pop("ChelHP", None)
                elif t.lower() == "chel": [self.objs.pop(k, None) for k in list(self.objs) if k.lower().startswith("chel")]
                else:
                    self.objs.pop(t, None)
                    for _k_del, _v_del in list(self.objs.items()):
                        if _v_del.get("tag", "").lower() == t.lower(): self.objs.pop(_k_del, None)
                self.fire_hooks(cl); return
            if "\u0432\u044b\u0432\u0435\u0441\u0442\u0438" in dl and "text" in vals:
                self.logs = (self.logs + [vals["text"].strip('"')])[-5:]; return

    def wheelEvent(self, e):
        if getattr(self, "blog_2d_wheel", False):
            dy = e.angleDelta().y()
            if dy != 0:
                self.cam_zoom_2d = max(0.45, min(2.4, float(getattr(self, "cam_zoom_2d", 1.0)) + (dy / 120.0) * 0.12))
                self.update()
        e.accept()

    def closeEvent(self, e):
        self._closed_early = True
        if getattr(self, "_bass_listener", None): self._bass_listener.stop()
        self.timeline.clear(); _stop_all_pekap_sounds()
        if hasattr(self, "timer") and self.timer is not None:
            self.timer.stop()
        e.accept()

    def showEvent(self, e):
        super().showEvent(e)
        if not getattr(self, "_started_once", False):
            self._started_once = True
            self.start_time = time.monotonic()
            for item in getattr(self, "timeline", []):
                item[0] = self.start_time + item[2]

    def _trigger_3d_impact_sound(self, tag_a, tag_b, impact_spd):
        if impact_spd < 0.5 or not getattr(self, "collision_sounds", None):
            return
        ta = tag_a.lower()
        tb = tag_b.lower()
        now_s = time.monotonic()
        if not hasattr(self, "_snd_cd_3d"):
            self._snd_cd_3d = {}
        def _match_t(obj_t, pat_t):
            if pat_t in ("all", "*"): return True
            return (obj_t == pat_t) if "/" in pat_t else (obj_t.split("/")[0] == pat_t)
        for pa, pb, snd_p in self.collision_sounds:
            if (_match_t(ta, pa) and _match_t(tb, pb)) or (_match_t(ta, pb) and _match_t(tb, pa)):
                cd_k = (pa, pb)
                if now_s - self._snd_cd_3d.get(cd_k, 0.0) >= 0.065:
                    self._snd_cd_3d[cd_k] = now_s
                    vol = max(0.20, min(1.0, impact_spd / 9.5))
                    _play_pekap_sound_pooled(snd_p, vol)

    def _step_balls_physics_fast(self):
        if isinstance(self.objs, dict):
            return
        import numpy as np
        math = self.math
        balls = [o for o in self.objs if o["kind"] == "bis" and o.get("solid", True) and float(o.get("alpha", 1.0)) > 0.01 and o.get("_morph_target_obj") is None]
        n_b = len(balls)
        if n_b == 0:
            return

        # 1. Собираем массивы NumPy для всех N шаров (работает за ~0.3 мс даже для 10 000 шаров!)
        pos = np.array([[b["x"], b["y"], b["z"]] for b in balls], dtype=np.float32)
        vel = np.array([[b["vx"], b["vy"], b["vz"]] for b in balls], dtype=np.float32)
        rad = np.array([b["w"] * 0.5 for b in balls], dtype=np.float32)
        jbou = np.array([float(b.get("jbou", 0.0)) for b in balls], dtype=np.float32)
        has_cap = np.array([b.get("jbou_cap_y") is not None for b in balls], dtype=bool)
        cap_y = np.array([float(b["jbou_cap_y"]) if b.get("jbou_cap_y") is not None else 0.0 for b in balls], dtype=np.float32)

        # Гравитация и ограничение скорости (чтобы не пробивали тонкие стены за 1 кадр)
        vel[:, 1] = np.clip(vel[:, 1] - 0.35, -13.0, 26.0)
        vel[:, 0] = np.clip(vel[:, 0], -11.0, 11.0)
        vel[:, 2] = np.clip(vel[:, 2], -11.0, 11.0)
        pos += vel

        # Пол Y = 0
        hit_floor = pos[:, 1] <= 0.0
        if np.any(hit_floor):
            pos[hit_floor, 1] = 0.0
            cap_mask = hit_floor & has_cap
            if np.any(cap_mask):
                vel[cap_mask, 1] = np.sqrt(2.0 * 0.35 * np.maximum(4.0, cap_y[cap_mask]))
            bnc_mask = hit_floor & (~has_cap) & (jbou > 0.0) & (np.abs(vel[:, 1]) * jbou > 1.2)
            if np.any(bnc_mask):
                vel[bnc_mask, 1] = np.abs(vel[bnc_mask, 1]) * jbou[bnc_mask]
            stop_mask = hit_floor & (~cap_mask) & (~bnc_mask)
            if np.any(stop_mask):
                vel[stop_mask, 1] = 0.0
                vel[stop_mask, 0] *= 0.92
                vel[stop_mask, 2] *= 0.92

        # 2. Пространственная хэш-сетка (Spatial Hash Grid) для столкновений шар-шар за O(N)!
        if n_b > 1:
            cell_sz = float(max(24.0, np.max(rad) * 2.2))
            cx = np.floor(pos[:, 0] / cell_sz).astype(np.int32)
            cy = np.floor((pos[:, 1] + rad) / cell_sz).astype(np.int32)
            cz = np.floor(pos[:, 2] / cell_sz).astype(np.int32)
            grid = {}
            for idx_i in range(n_b):
                key = (int(cx[idx_i]), int(cy[idx_i]), int(cz[idx_i]))
                grid.setdefault(key, []).append(idx_i)

            # Проверяем только 27 соседних ячеек
            offsets = [(dx, dy, dz) for dx in (-1, 0, 1) for dy in (-1, 0, 1) for dz in (-1, 0, 1)]
            for (gx, gy, gz), bucket in grid.items():
                neighbors = []
                for ox, oy, oz in offsets:
                    nb = grid.get((gx + ox, gy + oy, gz + oz))
                    if nb:
                        neighbors.extend(nb)
                if len(neighbors) <= 1:
                    continue
                nb_arr = np.array(neighbors, dtype=np.int32)
                for i in bucket:
                    cand = nb_arr[nb_arr > i]
                    if cand.size == 0:
                        continue
                    dx_v = pos[i, 0] - pos[cand, 0]
                    dy_v = (pos[i, 1] + rad[i]) - (pos[cand, 1] + rad[cand])
                    dz_v = pos[i, 2] - pos[cand, 2]
                    dist2 = dx_v * dx_v + dy_v * dy_v + dz_v * dz_v
                    min_r = rad[i] + rad[cand]
                    hit_m = dist2 < (min_r * min_r)
                    if not np.any(hit_m):
                        continue
                    for j_idx, d2 in zip(cand[hit_m], dist2[hit_m]):
                        j = int(j_idx)
                        mr = float(rad[i] + rad[j])
                        if d2 < 1e-6:
                            nx, ny, nz = 0.7, 0.25, 0.7
                            dist = 0.0
                        else:
                            dist = float(d2 ** 0.5)
                            nx = float((pos[i, 0] - pos[j, 0]) / dist)
                            ny = float(((pos[i, 1] + rad[i]) - (pos[j, 1] + rad[j])) / dist)
                            nz = float((pos[i, 2] - pos[j, 2]) / dist)
                        ov = min(4.0, (mr - dist) * 0.34)
                        pos[i, 0] += nx * ov; pos[i, 1] = max(0.0, pos[i, 1] + ny * ov); pos[i, 2] += nz * ov
                        pos[j, 0] -= nx * ov; pos[j, 1] = max(0.0, pos[j, 1] - ny * ov); pos[j, 2] -= nz * ov
                        rvx = float(vel[i, 0] - vel[j, 0])
                        rvy = float(vel[i, 1] - vel[j, 1])
                        rvz = float(vel[i, 2] - vel[j, 2])
                        vn = rvx * nx + rvy * ny + rvz * nz
                        if vn < -0.25:
                            rest = min(0.55, max(float(jbou[i]), float(jbou[j])) * 0.65)
                            imp = max(-5.5, -(1.0 + rest) * vn * 0.45)
                            vel[i, 0] += imp * nx; vel[i, 1] += imp * ny; vel[i, 2] += imp * nz
                            vel[j, 0] -= imp * nx; vel[j, 1] -= imp * ny; vel[j, 2] -= imp * nz

        # 3. Железная коллизия со всеми твёрдыми стенами и полами (2 прохода OBB — ни один шар не пройдёт сквозь стенку!)
        for b in balls:
            if b.get("jbou_cap_y") is None and abs(b["vx"]) < 0.18 and abs(b["vy"]) < 0.42 and abs(b["vz"]) < 0.18:
                b["vx"] = 0.0; b["vy"] = 0.0; b["vz"] = 0.0

        walls = [pl for pl in self.objs if pl["solid"] and pl["kind"] not in ("bis", "chel")]
        for _pass in range(4):
            for pl in walls:
                rx = math.radians(float(pl.get("rx", 0.0)))
                ry = math.radians(float(pl.get("ry", 0.0)))
                rz = math.radians(float(pl.get("rz", 0.0)))
                pw, ph, pd = float(pl["w"]) * 0.5, float(pl["h"]) * 0.5, float(pl["d"]) * 0.5
                pcx, pcy, pcz = float(pl["x"]), float(pl["y"]) + ph, float(pl["z"])

                lx = pos[:, 0] - pcx
                ly = (pos[:, 1] + rad) - pcy
                lz = pos[:, 2] - pcz

                if abs(rz) > 1e-4:
                    cz, sz = self.math.cos(-rz), self.math.sin(-rz)
                    lx, ly = lx * cz - ly * sz, lx * sz + ly * cz
                if abs(ry) > 1e-4:
                    cy, sy = self.math.cos(-ry), self.math.sin(-ry)
                    lx, lz = lx * cy + lz * sy, -lx * sy + lz * cy
                if abs(rx) > 1e-4:
                    cx, sx = self.math.cos(-rx), self.math.sin(-rx)
                    ly, lz = ly * cx - lz * sx, ly * sx + lz * cx

                ex = pw + rad
                ey = ph + rad
                ez = pd + rad
                inside = (np.abs(lx) < ex) & (np.abs(ly) < ey) & (np.abs(lz) < ez)
                if not np.any(inside):
                    continue

                idxs = np.where(inside)[0]
                for i in idxs:
                    px_p = float(ex[i] - abs(lx[i]))
                    py_p = float(ey[i] - abs(ly[i]))
                    pz_p = float(ez[i] - abs(lz[i]))
                    mp = min(px_p, py_p, pz_p)
                    nlx = nly = nlz = 0.0
                    if mp == py_p:
                        nly = py_p if ly[i] >= 0.0 else -py_p
                    elif mp == px_p:
                        nlx = px_p if lx[i] >= 0.0 else -px_p
                    else:
                        nlz = pz_p if lz[i] >= 0.0 else -pz_p

                    if abs(rx) > 1e-4:
                        cx, sx = self.math.cos(rx), self.math.sin(rx)
                        nly, nlz = nly * cx - nlz * sx, nly * sx + nlz * cx
                    if abs(ry) > 1e-4:
                        cy, sy = self.math.cos(ry), self.math.sin(ry)
                        nlx, nlz = nlx * cy + nlz * sy, -nlx * sy + nlz * cy
                    if abs(rz) > 1e-4:
                        cz, sz = self.math.cos(rz), self.math.sin(rz)
                        nlx, nly = nlx * cz - nly * sz, nlx * sz + nly * cz

                    pos[i, 0] += nlx
                    pos[i, 1] = max(0.0, pos[i, 1] + nly)
                    pos[i, 2] += nlz

                    # Гасим составляющую скорости, направленную внутрь стены
                    n_len = self.math.hypot(nlx, nly, nlz)
                    if n_len > 1e-5:
                        unx, uny, unz = nlx / n_len, nly / n_len, nlz / n_len
                        vn_w = float(vel[i, 0] * unx + vel[i, 1] * uny + vel[i, 2] * unz)
                        if vn_w < 0.0:
                            if uny > 0.65:
                                if has_cap[i]:
                                    vel[i, 1] = (2.0 * 0.35 * max(4.0, float(cap_y[i]) - float(pos[i, 1]))) ** 0.5
                                elif jbou[i] > 0.0 and abs(vn_w) * jbou[i] > 1.2:
                                    vel[i, 1] = abs(vn_w) * float(jbou[i])
                                else:
                                    vel[i, 1] = 0.0
                                    vel[i, 0] *= 0.92
                                    vel[i, 2] *= 0.92
                            else:
                                rest_w = min(0.45, float(jbou[i]) * 0.5)
                                imp_w = -(1.0 + rest_w) * vn_w
                                vel[i, 0] += imp_w * unx
                                vel[i, 1] += imp_w * uny
                                vel[i, 2] += imp_w * unz

        # Записываем обновлённые координаты и скорости обратно в объекты
        for i, b in enumerate(balls):
            b["x"] = float(pos[i, 0])
            b["y"] = float(pos[i, 1])
            b["z"] = float(pos[i, 2])
            b["vx"] = float(vel[i, 0])
            b["vy"] = float(vel[i, 1])
            b["vz"] = float(vel[i, 2])
            if b.get("_jbou_land_target") is not None and abs(vel[i, 1]) < 0.05:
                b.pop("_jbou_land_target", None)

    def _check_sprite_pixel_solid(self, pl, ox1, ox2, oy, oh):
        if "kovirnez" in pl.get("tag", "").lower() and not pl.get("_kovirnez_cut", False):
            return True
        _aimg = getattr(self, "obj_alpha_imgs", {}).get(pl.get("tag", "").lower())
        if _aimg is None or pl.get("w", 0) <= 1.0 or pl.get("h", 0) <= 1.0:
            return True
        _ath = int(pl.get("_re_ako_alpha", 50))
        _fh = 2.0 if getattr(self, "_has_25d_depth", False) else oh
        _fy1, _fy2 = oy, oy + _fh
        if _fy2 < pl["y"] or _fy1 > pl["y"] + pl["h"]:
            return False
        _y_pts = (_fy1, (_fy1 + _fy2) * 0.5, _fy2)
        _x_pts = (ox1 + 1.0, ox1 + (ox2 - ox1) * 0.25, (ox1 + ox2) * 0.5, ox1 + (ox2 - ox1) * 0.75, ox2 - 1.0)
        for _fy in _y_pts:
            if not (pl["y"] <= _fy <= pl["y"] + pl["h"]):
                continue
            _ry_c = max(0.0, min(1.0, 1.0 - ((_fy - pl["y"]) / pl["h"])))
            _py_i = int(_ry_c * (_aimg.height() - 1))
            for _fx in _x_pts:
                if pl["x"] <= _fx <= pl["x"] + pl["w"]:
                    _rx_c = max(0.0, min(1.0, (_fx - pl["x"]) / pl["w"]))
                    _px_i = int(_rx_c * (_aimg.width() - 1))
                    if _aimg.pixelColor(_px_i, _py_i).alpha() > _ath:
                        return True
        return False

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
                ox_old_2d, oy_old_2d = float(ob_t["x"]), float(ob_t["y"])
                top_old_2d = oy_old_2d + float(ob_t["h"])
                ob_t["w"] = ha["w0"] + (ha["w1"] - ha["w0"]) * pr_h
                ob_t["h"] = ha["h0"] + (ha["h1"] - ha["h0"]) * pr_h
                ang_n = ha["a0"] + (ha["a1"] - ha["a0"]) * pr_h
                ob_t["angle"] = ang_n; ob_t["dt"] = ang_n
                ob_t["x"] = ha["x0"] + (ha["x1"] - ha["x0"]) * pr_h
                ob_t["y"] = ha["y0"] + (ha["y1"] - ha["y0"]) * pr_h
                dx_pl2 = float(ob_t["x"]) - ox_old_2d
                dy_pl2 = float(ob_t["y"]) - oy_old_2d
                top_new_2d = float(ob_t["y"]) + float(ob_t["h"])
                if ob_t.get("solid", True) and (abs(dx_pl2) > 1e-4 or abs(dy_pl2) > 1e-4):
                    for _rider in self.objs.values():
                        if _rider is ob_t or _rider.get("static"):
                            continue
                        pad_r = 14.0 if (_rider.get("kind") == "Player" and _rider["w"] > 32.0) else 2.0
                        if (_rider["x"] + _rider["w"] - pad_r > ox_old_2d + 1.0) and (_rider["x"] + pad_r < ox_old_2d + float(ob_t["w"]) - 1.0):
                            if (top_old_2d - 16.0 <= float(_rider["y"]) <= top_old_2d + 8.0) and float(_rider.get("vy", 0.0)) <= 1.0:
                                _rider["x"] += dx_pl2
                                _rider["y"] = top_new_2d
                                _rider["vy"] = 0.0
                                _rider["_in_air"] = False
                                if float(_rider.get("jbou", 0.0)) <= 0.0 and _rider.get("floor_y", -5000.0) > -4999.0:
                                    _rider["floor_y"] = top_new_2d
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
        # \u0423\u0434\u0430\u0440 \u043b\u0430\u0434\u043e\u043d\u044c\u044e (Drak) \u043f\u043e \u0448\u0430\u0440\u0438\u043a\u0430\u043c bis \u0438 \u0443\u043f\u0440\u0443\u0433\u0438\u043c \u043e\u0431\u044a\u0435\u043a\u0442\u0430\u043c \u0434\u043b\u044f \u0412\u0421\u0415\u0425 \u0438\u0433\u0440\u043e\u043a\u043e\u0432 (Chel, Chel_1...)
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

        # \u0423\u043d\u0438\u0432\u0435\u0440\u0441\u0430\u043b\u044c\u043d\u0430\u044f \u0443\u043f\u0440\u0443\u0433\u043e\u0441\u0442\u044c jbou (\u0441 \u0442\u043e\u0447\u043d\u044b\u043c \u043f\u043e\u0442\u043e\u043b\u043a\u043e\u043c jbou [ip Y] \u0438 \u0437\u0430\u0449\u0438\u0442\u043e\u0439 \u043e\u0442 \u043f\u0440\u043e\u043b\u0451\u0442\u0430 \u0441\u043a\u0432\u043e\u0437\u044c \u0441\u0442\u0435\u043d\u044b/\u043f\u043e\u043b\u044b \u043f\u0440\u0438 jbou > 1)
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
                    _bm_sp = max(0.05, float(_jbo.get("_bomkl", 1.0)))
                    _jbo["vy"] = float(_jbo.get("vy", 0.0)) - 0.25 * _bm_sp
                    _jbo["x"] = _prev_x + float(_jbo.get("vx", 0.0)) * _bm_sp
                    _jbo["y"] = _prev_y + float(_jbo["vy"]) * _bm_sp
                    _jbo["vx"] = float(_jbo.get("vx", 0.0)) * (0.992 ** _bm_sp)
                if _jbo["x"] <= 4.0 and _jbo.get("vx", 0.0) < 0:
                    _jbo["x"] = 4.0; _jbo["vx"] = abs(_jbo["vx"]) * max(0.5, min(1.35, _jb_val))
                elif _jbo["x"] + _jw >= self.width() - 4.0 and _jbo.get("vx", 0.0) > 0:
                    _jbo["x"] = max(float(self.width()), float(getattr(self, 'world_w', self.width()))) - 4.0 - _jw; _jbo["vx"] = -abs(_jbo["vx"]) * max(0.5, min(1.35, _jb_val))

                def _calc_bounce_vy(surf_y, cur_vy, eff_coef, tgt_y, bm_k=1.0):
                    if tgt_y is not None:
                        _dh = max(4.0, float(tgt_y) - float(surf_y))
                        return (2.0 * 0.25 * _dh) ** 0.5
                    return abs(float(cur_vy)) * float(eff_coef)

                # \u041e\u0442\u0441\u043a\u043e\u043a \u043e\u0442 \u043d\u0438\u0436\u043d\u0435\u0433\u043e \u043f\u043e\u043b\u0430 y=0
                if _jbo.get("kind") != "Player" and _jbo["y"] <= 0.0 and _jbo.get("vy", 0.0) <= 0.0:
                    _jbo["y"] = 0.0
                    _bvy = _calc_bounce_vy(0.0, _jbo.get("vy", 0.0), _jb_val, _jb_tgt_y, float(_jbo.get("_bomkl", 1.0)))
                    _jbo["vy"] = _bvy if (_jb_tgt_y is not None or _bvy > 1.2) else 0.0
                    _jbo["_last_bounce_t"] = time.monotonic()

                # \u0410\u043d\u0442\u0438-\u0442\u0443\u043d\u043d\u0435\u043b\u044c\u043d\u0430\u044f \u043f\u0440\u043e\u0432\u0435\u0440\u043a\u0430 \u043f\u043e \u043e\u0442\u0440\u0435\u0437\u043a\u0443 [_prev_y -> _jbo["y"]] \u0438 \u0431\u043e\u043a\u043e\u0432\u044b\u043c \u0441\u0442\u0435\u043d\u043a\u0430\u043c zogl!
                for _pl_j in self.objs.values():
                    if _pl_j is _jbo or not _pl_j.get("solid") or _pl_j.get("kind") not in ("Platform", "Shape", "Ball"):
                        continue
                    _px1, _px2 = float(_pl_j["x"]), float(_pl_j["x"]) + float(_pl_j["w"])
                    _py1, _py2 = float(_pl_j["y"]), float(_pl_j["y"]) + float(_pl_j["h"])
                    _eff_jb = max(_jb_val, float(_pl_j.get("jbou", 0.0)))
                    _eff_tgt = _jb_tgt_y if _jb_tgt_y is not None else _pl_j.get("_jbou_target_y", None)

                    # 1) \u041f\u0430\u0434\u0435\u043d\u0438\u0435 \u0441\u0432\u0435\u0440\u0445\u0443 \u043d\u0430 \u043a\u0440\u044b\u0448\u043a\u0443 \u043f\u043b\u0430\u0442\u0444\u043e\u0440\u043c\u044b (swept-\u043f\u0435\u0440\u0435\u0441\u0435\u0447\u0435\u043d\u0438\u0435 _py2)
                    if (_jbo["x"] + _jw > _px1 + 2.0) and (_jbo["x"] < _px2 - 2.0):
                        if _jbo.get("vy", 0.0) <= 0.0 and _prev_y >= _py2 - 6.0 and _jbo["y"] <= _py2 + 4.0:
                            _jbo["y"] = _py2 + 0.5
                            _bvy = _calc_bounce_vy(_py2, _jbo.get("vy", 0.0), _eff_jb, _eff_tgt, float(_jbo.get("_bomkl", 1.0)))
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
                        # 2) \u0423\u0434\u0430\u0440 \u0441\u043d\u0438\u0437\u0443 \u0432 \u043f\u043e\u0442\u043e\u043b\u043e\u043a \u043f\u043b\u0430\u0442\u0444\u043e\u0440\u043c\u044b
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

                    # 3) \u0423\u0434\u0430\u0440 \u0441\u0431\u043e\u043a\u0443 \u0432 \u0441\u0442\u0435\u043d\u0443 (pekbatch / zogl) \u2014 \u0437\u0430\u0449\u0438\u0442\u0430 \u043e\u0442 \u043f\u0440\u043e\u043b\u0451\u0442\u0430 \u043d\u0430\u0441\u043a\u0432\u043e\u0437\u044c \u043f\u0440\u0438 \u0431\u043e\u043b\u044c\u0448\u043e\u0439 \u0441\u043a\u043e\u0440\u043e\u0441\u0442\u0438!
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
                                o["x"] = max(4.0, min(float(max(self.width(), getattr(self, 'world_w', self.width())) - o['w'] - 4), o["x"] + _sp_s))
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
                            if hb[0] == "move":
                                _sp_m = float(self.vars.get("Bomkl", abs(hb[1]))) * _dt_scale * (1.0 if hb[1] >= 0 else -1.0)
                                _max_wx = max(float(self.width()), float(getattr(self, "world_w", self.width()) or self.width()))
                                _cand_x = max(4.0, min(_max_wx - float(o["w"]) - 4.0, float(o["x"]) + _sp_m))
                                _pad_pre = 14.0 if o["w"] > 32.0 else 2.0
                                _f_h_pre = 2.0 if getattr(self, "_has_25d_depth", False) else o["h"]
                                _hit_x_pre = False
                                for _pl_x in self.objs.values():
                                    if _pl_x is o or not _pl_x.get("solid", True) or _pl_x.get("kind") != "Platform":
                                        continue
                                    if (_cand_x + o["w"] - _pad_pre > _pl_x["x"]) and (_cand_x + _pad_pre < _pl_x["x"] + _pl_x["w"]):
                                        if (o["y"] + _f_h_pre > _pl_x["y"] + 2.0) and (o["y"] < _pl_x["y"] + _pl_x["h"] - 2.0):
                                            if self._check_sprite_pixel_solid(_pl_x, _cand_x + _pad_pre, _cand_x + o["w"] - _pad_pre, o["y"], o["h"]):
                                                _hit_x_pre = True
                                                break
                                if not _hit_x_pre:
                                    o["x"] = _cand_x
                                move_dir_tick = (1 if _sp_m > 0 else -1)
                                o["vx"] = 0.0
                                o["_last_dir"] = ("d" if _sp_m > 0 else "a")
                                self._last_move_key = o["_last_dir"]
                            elif hb[0] == "crouch": crouch_now = True
                    # 2.5D ???????? ?????? ????? (W = ?????? ? ??? an+, S = ????? ? ?????? an-)
                    _ud_map = getattr(self, "_ud_binds_25d", {}).get(_oname, {})
                    if _ud_map or getattr(self, "_has_25d_depth", False):
                        self._has_25d_depth = True
                        _z_dir = 0
                        _dis_set = getattr(self, "_disabled_keys_25d", {}).get(_oname, set())
                        if (("w" in _ud_map or "up" in _ud_map or "?????" in _ud_map) and (Qt.Key_W in self.keys or Qt.Key_Up in self.keys or 17 in getattr(self, "_held_scans", set())) and "w" not in _dis_set and "up" not in _dis_set):
                            _z_dir += 1
                        if (("s" in _ud_map or "down" in _ud_map or "????" in _ud_map) and (Qt.Key_S in self.keys or Qt.Key_Down in self.keys or 31 in getattr(self, "_held_scans", set())) and "s" not in _dis_set and "down" not in _dis_set):
                            _z_dir -= 1
                        _dis_set = getattr(self, "_disabled_keys_25d", {}).get(_oname, set())
                        if "w" in _dis_set and _z_dir > 0:
                            _z_dir = 0
                        if "s" in _dis_set and _z_dir < 0:
                            _z_dir = 0
                        if _z_dir != 0 and not o.get("has_jb", False):
                            _sp_y = float(self.vars.get("Bomkl", 6.0)) * _dt_scale
                            _cand_y = float(o["y"]) + _z_dir * _sp_y
                            for _ev_chk_z, _act_chk_z in getattr(self, "event_hooks", []):
                                _mz_lim = re.match(r"^chel(?:_\d+)?\s+\[\s*an\s*(>=|<=|>|<)\s*(-?[0-9.]+)\s*\]$", _ev_chk_z.strip(), re.I)
                                if _mz_lim and "pid pektin" in _act_chk_z.lower():
                                    _op_l, _v_l = _mz_lim.group(1), float(_mz_lim.group(2))
                                    if _op_l in (">=", ">") and _z_dir > 0 and _cand_y >= _v_l:
                                        _cand_y = _v_l
                                    elif _op_l in ("<=", "<") and _z_dir < 0 and _cand_y <= _v_l:
                                        _cand_y = _v_l
                            _blocked_y = False
                            _pad_y25 = 14.0 if o["w"] > 32.0 else 2.0
                            for _pl_y in self.objs.values():
                                if _pl_y is o or not _pl_y.get("solid", True) or _pl_y.get("kind") != "Platform":
                                    continue
                                if (o["x"] + o["w"] - _pad_y25 > _pl_y["x"]) and (o["x"] + _pad_y25 < _pl_y["x"] + _pl_y["w"]):
                                    if (_cand_y + 2.0 > _pl_y["y"]) and (_cand_y < _pl_y["y"] + _pl_y["h"]):
                                        if self._check_sprite_pixel_solid(_pl_y, o["x"] + _pad_y25, o["x"] + o["w"] - _pad_y25, _cand_y, o["h"]):
                                            _blocked_y = True; break
                            if not _blocked_y:
                                o["y"] = _cand_y
                                o["floor_y"] = _cand_y
                                if "_persp_y0" in o:
                                    _py0, _py1 = o["_persp_y0"], o["_persp_y1"]
                                    _ps0, _ps1 = o["_persp_s0"], o["_persp_s1"]
                                    _t_py = max(0.0, min(1.0, (_cand_y - _py0) / max(1.0, _py1 - _py0)))
                                    _sc_py = _ps0 + (_ps1 - _ps0) * _t_py
                                    o["w"] = o["_persp_bw"] * _sc_py
                                    o["h"] = o["_persp_bh"] * _sc_py
                            if move_dir_tick == 0:
                                move_dir_tick = 1 if o.get("_last_dir", "d") == "d" else -1
                    if move_dir_tick == 0 and abs(o.get("vx", 0.0)) > 0.08:
                        o["x"] = max(4.0, min(float(max(self.width(), getattr(self, 'world_w', self.width())) - o['w'] - 4), o["x"] + o["vx"]))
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
                    if getattr(self, "blog_2d_target", None) in (_oname, o.get("tag", "").lower()):
                        _max_wx2 = max(float(self.width()), float(getattr(self, "world_w", self.width()) or self.width()))
                        _vw_vis = 1920.0 / max(0.25, float(getattr(self, "cam_zoom_2d", 1.0) or 1.0))
                        _hero_cx = float(o["x"]) + float(o["w"]) * 0.5
                        _vh_vis = 1080.0 / max(0.25, float(getattr(self, "cam_zoom_2d", 1.0) or 1.0))
                        _hero_cy = float(o["y"]) + float(o["h"]) * 0.5
                        if getattr(self, "blog_2d_smooth", True):
                            _des_x = max(0.0, min(max(0.0, _max_wx2 - _vw_vis), _hero_cx - _vw_vis * 0.5))
                            self.cam_x_2d = float(getattr(self, "cam_x_2d", 0.0)) + (_des_x - float(getattr(self, "cam_x_2d", 0.0))) * 0.14
                            self.cam_y_2d = 0.0
                        else:
                            self.cam_x_2d = _hero_cx - _vw_vis * 0.5
                            self.cam_y_2d = _hero_cy - _vh_vis * 0.5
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
            prev_y_pl = float(o["y"])
            if o.get("kind") not in ("Platform", "Ball", "HP", "Print", "PrintObj", "Timer", "ButtonObj", "CountdownObj") and o.get("_phys_on", True): o["y"] += o["vy"]; o["vy"] -= 0.7
            fl_lim = o.get("floor_y", -400.0)
            if o["y"] <= fl_lim + 0.8 and o["vy"] <= 0: o["y"], o["vy"] = fl_lim, 0.0
            pad_p = 14.0 if (o.get("kind") == "Player" and o["w"] > 32.0) else 2.0
            for pl in [x for x in self.objs.values() if x.get("kind") == "Platform" and x.get("solid", True)]:
                ox1, ox2 = o["x"] + pad_p, o["x"] + o["w"] - pad_p
                px1, px2 = pl["x"], pl["x"] + pl["w"]
                top_p = pl["y"] + pl["h"]
                if ox2 > px1 + 2.0 and ox1 < px2 - 2.0:
                    if (not getattr(self, "_has_25d_depth", False)) and o["vy"] <= 0 and (prev_y_pl >= top_p - 6.0 and o["y"] <= top_p + 4.0):
                        _pjb = max(float(o.get("jbou", 0.0)), float(pl.get("jbou", 0.0)))
                        _ptgt = o.get("_jbou_target_y") if o.get("_jbou_target_y") is not None else pl.get("_jbou_target_y")
                        if _ptgt is not None:
                            o["y"] = top_p + 1.0; o["vy"] = min(38.0, (2.0 * 0.7 * max(4.0, float(_ptgt) - top_p)) ** 0.5); o["_last_bounce_t"] = time.monotonic()
                        elif _pjb > 0.0 and abs(o["vy"]) * _pjb > 2.2:
                            o["y"] = top_p + 1.0; o["vy"] = min(38.0, abs(o["vy"]) * _pjb); o["_last_bounce_t"] = time.monotonic()
                        else:
                            o["y"], o["vy"] = top_p, 0.0
                            if o.get("_slide_decay") == 1.0:
                                o["vx"] = 0.0
                                o["_slide_decay"] = 0.90
                                o.pop("_parkour_jump", None)
                        continue
                if o.get("kind") == "Player" and not o.get("_parkour_jump", False):
                    _z_ok_25d = True
                    if o.get("depth_k") is not None and pl.get("depth_k") is not None:
                        _z_ok_25d = (abs(float(o["depth_k"]) - float(pl["depth_k"])) < 8.0)
                    _foot_h_chk = 2.0 if getattr(self, "_has_25d_depth", False) else o["h"]
                    if self._check_sprite_pixel_solid(pl, ox1, ox2, o["y"], o["h"]) and (_z_ok_25d and (o["y"] + _foot_h_chk > pl["y"] + 2.0) and (o["y"] < top_p - 2.0)):
                        if ox2 > px1 and ox1 < px2:
                            if pl.get("_kovirnez_cut", False):
                                _dir_out = -1.0 if ((ox1 + ox2) * 0.5 < (px1 + px2) * 0.5) else 1.0
                                for _st_o in range(18):
                                    if not self._check_sprite_pixel_solid(pl, o["x"] + pad_p, o["x"] + o["w"] - pad_p, o["y"], o["h"]):
                                        break
                                    o["x"] += _dir_out
                            elif not getattr(self, "_has_25d_depth", False):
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

        # \u041e\u0431\u043d\u043e\u0432\u043b\u044f\u0435\u043c \u043c\u0438\u0440\u043e\u0432\u044b\u0435 \u043a\u043e\u043e\u0440\u0434\u0438\u043d\u0430\u0442\u044b \u043f\u0440\u0435\u0434\u043c\u0435\u0442\u043e\u0432 \u0432 \u0440\u0443\u043a\u0435 (grand_items) \u0434\u043b\u044f \u0447\u0435\u0441\u0442\u043d\u044b\u0445 \u043a\u043e\u043b\u043b\u0438\u0437\u0438\u0439 ~>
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
        # \u0423\u043d\u0438\u0432\u0435\u0440\u0441\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u0440\u0430\u0431\u043e\u0442\u043a\u0430 \u0441\u0442\u0440\u0435\u043b\u043e\u0447\u043a\u0438 ~> (\u0434\u0435\u0439\u0441\u0442\u0432\u0438\u0435 \u043f\u0440\u0438 \u0441\u043e\u043f\u0440\u0438\u043a\u043e\u0441\u043d\u043e\u0432\u0435\u043d\u0438\u0438 \u043b\u044e\u0431\u044b\u0445 \u0434\u0432\u0443\u0445 \u043e\u0431\u044a\u0435\u043a\u0442\u043e\u0432 A ~> B \u0438\u043b\u0438 \u0438\u0433\u0440\u043e\u043a\u0430 \u0441 \u043e\u0431\u044a\u0435\u043a\u0442\u043e\u043c)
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
                _s_objs = [(ks, o_s) for ks, o_s in list(self.objs.items()) if o_s.get("tag", "").lower() == _s_tag_o or ("/" not in _s_tag_o and o_s.get("tag", "").lower().split("/")[0] == _s_tag_o)]
                _t_objs = [(kt, o_t) for kt, o_t in list(self.objs.items()) if o_t.get("tag", "").lower() == tgt_tag or ("/" not in tgt_tag and o_t.get("tag", "").lower().split("/")[0] == tgt_tag)]
                _fam_targets = [(kt, o_t) for kt, o_t in _t_objs if o_t.get("_reped_family")]
                if _fam_targets:
                    if not hasattr(self, "_fam_inside"): self._fam_inside = set()
                    if not hasattr(self, "_fam_last_t"): self._fam_last_t = {}
                    _now_pi = time.monotonic()
                    for _ks, _so in _s_objs:
                        for _kt, _to in _fam_targets:
                            if _so is _to: continue
                            _fk = (_ks, _kt, ev_c)
                            _ov_f = (_so["x"] + _so.get("w", 20.0) + 3.0 >= _to["x"] and _so["x"] - 3.0 <= _to["x"] + _to.get("w", 20.0)
                                     and _so["y"] + _so.get("h", 20.0) + 3.0 >= _to["y"] and _so["y"] - 3.0 <= _to["y"] + _to.get("h", 20.0))
                            if _ov_f:
                                if _fk not in self._fam_inside and (_now_pi - self._fam_last_t.get(_fk, 0.0)) >= 0.22:
                                    self._fam_inside.add(_fk)
                                    self._fam_last_t[_fk] = _now_pi
                                    self._active_family_obj = _to
                                    try:
                                        if "seksha" not in act_c.lower() and "dipaut" not in act_c.lower():
                                            self.run_line(act_c)
                                        else:
                                            self.schedule_line(act_c)
                                        for _ev_sub, _act_sub in list(getattr(self, "event_hooks", [])):
                                            _mv_sub = re.match(r"^([A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*(?:/\d+)?)\s*(==|=|!=|>=|<=|>|<)\s*(.+)$", _ev_sub.strip())
                                            if _mv_sub and "~>" not in _ev_sub and "[" not in _ev_sub and _mv_sub.group(1).strip().lower().startswith("grow"):
                                                _lhs_s = float(_to.get("_local_vars", {}).get(" ".join(_mv_sub.group(1).split()), 0.0))
                                                _rhs_s = self.calc(_mv_sub.group(3))
                                                _op_s = _mv_sub.group(2)
                                                _ok_s = (abs(_lhs_s - _rhs_s) < 1e-6) if _op_s in ("=", "==") else ((abs(_lhs_s - _rhs_s) >= 1e-6) if _op_s == "!=" else ((_lhs_s >= _rhs_s) if _op_s == ">=" else ((_lhs_s <= _rhs_s) if _op_s == "<=" else ((_lhs_s > _rhs_s) if _op_s == ">" else (_lhs_s < _rhs_s)))))
                                                if _ok_s:
                                                    if "seksha" not in _act_sub.lower() and "dipaut" not in _act_sub.lower():
                                                        self.run_line(_act_sub)
                                                    else:
                                                        self.schedule_line(_act_sub)
                                    finally:
                                        self._active_family_obj = None
                            else:
                                self._fam_inside.discard(_fk)
                    continue
                _overlap_now = False
                for _ks, _so in _s_objs:
                    for _kt, _to in _t_objs:
                        if _so is _to or _to.get("_reped_family"): continue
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
            # \u041f\u0440\u043e\u0432\u0435\u0440\u043a\u0430 \u043d\u0430\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u0438\u044f, \u0435\u0441\u043b\u0438 \u0443\u043a\u0430\u0437\u0430\u043d\u043e vpekrid \u0438\u043b\u0438 perdia
            if "dipma" in ll:
                if pl_a.get("move_dir", 0) != 0:
                    continue
            else:
                if "vpekrid" in ll and (pl_a.get("move_dir", 0) > 0 or pl_a.get("_last_dir", "d") == "d"):
                    continue
                if "perdia" in ll and (pl_a.get("move_dir", 0) < 0 or pl_a.get("_last_dir", "d") == "a"):
                    continue
            # \u041f\u0440\u043e\u0432\u0435\u0440\u043a\u0430 \u0441\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u044f/\u0434\u0435\u0439\u0441\u0442\u0432\u0438\u044f (Prisel, Drak, pekjump)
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
            # \u0415\u0441\u043b\u0438 \u0441\u043b\u0435\u0432\u0430 \u043e\u0442 ~> \u0443\u043a\u0430\u0437\u0430\u043d \u043a\u043e\u043d\u043a\u0440\u0435\u0442\u043d\u044b\u0439 \u043e\u0431\u044a\u0435\u043a\u0442 (\u043d\u0430\u043f\u0440\u0438\u043c\u0435\u0440 bis/2), \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u043c \u043f\u0435\u0440\u0435\u0441\u0435\u0447\u0435\u043d\u0438\u0435 \u0435\u0433\u043e \u043a\u0432\u0430\u0434\u0440\u0430\u0442\u0430 \u0441 \u0446\u0435\u043b\u044c\u044e:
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
                        _k_cd = (ev_c, act_c)
                        if "drak" in ll:
                            _swing_id = pl_a.get("drak_until", getattr(self, "drak_until", 0.0))
                            if self._arrow_cd.get(_k_cd) != _swing_id:
                                self._arrow_cd[_k_cd] = _swing_id
                                pl_a["_hit_ball_ok"] = True
                                if "seksha" not in act_c.lower() and "dipaut" not in act_c.lower(): self.run_line(act_c)
                                else: self.schedule_line(act_c)
                        else:
                            if not self._arrow_cd.get(_k_cd, False):
                                self._arrow_cd[_k_cd] = True
                                if "seksha" not in act_c.lower() and "dipaut" not in act_c.lower(): self.run_line(act_c)
                                else: self.schedule_line(act_c)
                        break
                else:
                    continue
                break
            else:
                if "drak" not in ll and hasattr(self, "_arrow_cd"):
                    self._arrow_cd[(ev_c, act_c)] = False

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
            m_ev_var = re.match(r"^([A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*(?:/\d+)?)\s*(==|=|!=|>=|<=|>|<)\s*(.+)$", ev_c.strip())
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
            m_ev_an25 = re.match(r"^(\S+)\s+\[\s*an\s*(>=|<=|>|<|==|=)\s*(-?[0-9.]+)\s*\]$", ev_c.strip(), re.I)
            if m_ev_an25:
                _t_a25 = m_ev_an25.group(1).lower()
                _op_a25 = m_ev_an25.group(2)
                _val_a25 = float(m_ev_an25.group(3))
                if not hasattr(self, "_xy_cd"): self._xy_cd = {}
                _hit_a25 = False
                for _ok_a, _ob_a in list(self.objs.items()):
                    if _ob_a.get("tag", "").lower() == _t_a25 or _t_a25 in _ok_a.lower():
                        _cur_a = float(_ob_a.get("y") or 0.0)
                        _cmp_a = (_cur_a >= _val_a25) if _op_a25 == ">=" else ((_cur_a <= _val_a25) if _op_a25 == "<=" else ((_cur_a > _val_a25) if _op_a25 == ">" else ((_cur_a < _val_a25) if _op_a25 == "<" else abs(_cur_a - _val_a25) < 1.5)))
                        if _cmp_a:
                            _hit_a25 = True; break
                if _hit_a25 and not self._xy_cd.get(ev_c, False):
                    self._xy_cd[ev_c] = True
                    if "hamal" not in act_c.lower() and "seksha" not in act_c.lower() and "dipaut" not in act_c.lower(): self.run_line(act_c)
                    else: self.schedule_line(act_c)
                elif not _hit_a25 and self._xy_cd.get(ev_c, False):
                    self._xy_cd[ev_c] = False
                    self.fire_else_hooks(ev_c)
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
            import ctypes
            from ctypes import wintypes
            u32 = ctypes.windll.user32
            if not getattr(self, "_win32_shake_orig", None):
                orig_wins = {}
                WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
                def _enum_cb(hwnd, lparam):
                    if u32.IsWindowVisible(hwnd) and not u32.IsIconic(hwnd) and not u32.IsZoomed(hwnd):
                        ln = u32.GetWindowTextLengthW(hwnd)
                        if ln > 0:
                            buf_t = ctypes.create_unicode_buffer(ln + 1)
                            u32.GetWindowTextW(hwnd, buf_t, ln + 1)
                            if buf_t.value not in ("Program Manager", "Windows Input Experience"):
                                rc = wintypes.RECT()
                                if u32.GetWindowRect(hwnd, ctypes.byref(rc)):
                                    orig_wins[int(hwnd)] = (rc.left, rc.top)
                    return True
                u32.EnumWindows(WNDENUMPROC(_enum_cb), 0)
                self._win32_shake_orig = orig_wins
            if time.monotonic() >= getattr(self, "shake_end", 0):
                self.shake_t = 0
                for hw_i, (ox_w, oy_w) in list(getattr(self, "_win32_shake_orig", {}).items()):
                    if u32.IsWindow(hw_i):
                        u32.SetWindowPos(hw_i, 0, ox_w, oy_w, 0, 0, 0x0001 | 0x0004 | 0x0010)
                self._win32_shake_orig = None
            else:
                amp = self.shake_p * 4.0
                dx, dy = int(random.uniform(-amp, amp)), int(random.uniform(-amp, amp))
                for hw_i, (ox_w, oy_w) in list(getattr(self, "_win32_shake_orig", {}).items()):
                    if u32.IsWindow(hw_i):
                        u32.SetWindowPos(hw_i, 0, ox_w + dx, oy_w + dy, 0, 0, 0x0001 | 0x0004 | 0x0010)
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
                            self.logs = (self.logs + [f"\u041c\u044b\u0448\u044c ({_mb['sec']:.0f}\u0441): \u0443\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u0438\u0435 {_mb['target']} \u043a\u0443\u0440\u0441\u043e\u0440\u043e\u043c!"])[-3:]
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
        if getattr(self, "_bass_listener", None) and getattr(self, "_bass_riff", None):
            rf = self._bass_riff
            _bhz_r = float(getattr(self, "_last_bass_hz", 0.0))
            _brms_r = float(getattr(self, "_last_bass_rms", 0.0))
            _now_r = time.monotonic()
            if _brms_r < 0.008 or _bhz_r < 32.0:
                rf["armed"] = True
            elif rf.get("armed", True) and (_now_r - rf["last_note_t"] >= 0.24) and not rf["done"] and rf["notes"]:
                prev_h = rf.get("cand_hz", 0.0)
                if prev_h > 0.0 and abs(_bhz_r - prev_h) / max(1.0, prev_h) <= 0.055:
                    rf["stab_cnt"] = rf.get("stab_cnt", 0) + 1
                else:
                    rf["stab_cnt"] = 0
                rf["cand_hz"] = _bhz_r
                if rf.get("stab_cnt", 0) >= 2:
                    rf["stab_cnt"] = 0
                    rf["armed"] = False
                    rf["cand_hz"] = 0.0
                    rf["last_note_t"] = _now_r
                    tgt_hz = rf["notes"][rf["idx"]]
                    if abs(_bhz_r - tgt_hz) <= max(1.5, tgt_hz * 0.045):
                        rf["idx"] += 1
                        if rf["idx"] >= len(rf["notes"]):
                            rf["done"] = True
                            self.fire_hooks("Bass")
                            self.fire_hooks("BassRiff")
                    else:
                        rf["idx"] = 0
                else:
                    rf["cand_hz"] = _bhz_r
        if getattr(self, "_bass_listener", None):
            _bhz_chk = float(getattr(self, "_last_bass_hz", 0.0))
            _brms_chk = float(getattr(self, "_last_bass_rms", 0.0))
            if not hasattr(self, "_bass_hz_hook_state"): self._bass_hz_hook_state = {}
            for _ev_b, _act_b in list(getattr(self, "event_hooks", [])):
                _m_prc = re.match(r"^(print(?:/\d+)?)\s+sPektr\s+(#[0-9A-Fa-f]{3,8})(?:\s+Bass\s*&\s*([0-9]+(?:\.[0-9]+)?)(?:(?:\s*->\s*|\s*\.\.\s*)&?\s*([0-9]+(?:\.[0-9]+)?))?)?$", _ev_b.strip(), re.I)
                if _m_prc:
                    _pt_c = _m_prc.group(1).strip().lower()
                    _col_c = _m_prc.group(2).strip().lower()
                    _col_ok = any(
                        _ob_p.get("kind") == "PrintObj"
                        and (_ob_p.get("tag", "print").lower() == _pt_c if "/" in _pt_c else True)
                        and str(_ob_p.get("color", "")).strip().lower() == _col_c
                        for _ob_p in self.objs.values()
                    )
                    _bass_ok = True
                    if _m_prc.group(3):
                        _bf1 = float(_m_prc.group(3))
                        if _m_prc.group(4):
                            _bf2 = float(_m_prc.group(4))
                            _blo, _bhi = min(_bf1, _bf2) - 0.8, max(_bf1, _bf2) + 0.8
                            _bass_ok = (_brms_chk > 0.0004 and _bhz_chk >= 32.0 and ((_blo <= _bhz_chk <= _bhi) or (_blo <= _bhz_chk * 0.5 <= _bhi)))
                        else:
                            _btol = 0.85 if float(_bf1).is_integer() else 0.65
                            _bass_ok = (_brms_chk > 0.0004 and _bhz_chk >= 32.0 and abs(_bhz_chk - _bf1) <= _btol)
                    _hit_c = bool(_col_ok and _bass_ok)
                    _pr_k = ("__prcol__", _ev_b, _act_b)
                    _prev_c = self._bass_hz_hook_state.get(_pr_k, False)
                    if _hit_c and not _prev_c:
                        self._bass_hz_hook_state[_pr_k] = True
                        if "hamal" not in _act_b.lower() and "seksha" not in _act_b.lower() and "dipaut" not in _act_b.lower(): self.run_line(_act_b)
                        else: self.schedule_line(_act_b)
                    elif not _hit_c and _prev_c:
                        self._bass_hz_hook_state[_pr_k] = False
                        self.fire_else_hooks(_ev_b)
                    continue
                _m_bh = re.match(r"^Bass\s*&\s*([0-9]+(?:\.[0-9]+)?)(?:(?:\s*->\s*|\s*\.\.\s*)&?\s*([0-9]+(?:\.[0-9]+)?))?$", _ev_b.strip(), re.I)
                if _m_bh:
                    _f1 = float(_m_bh.group(1))
                    if _m_bh.group(2):
                        _f2 = float(_m_bh.group(2))
                        _lo_f, _hi_f = min(_f1, _f2), max(_f1, _f2)
                        _hit_f = (_brms_chk > 0.0004 and _bhz_chk >= 32.0 and (_lo_f <= _bhz_chk <= _hi_f))
                    else:
                        _tol_f = 0.85 if float(_f1).is_integer() else 0.65
                        _nota_ok = ("&" not in self.vars) or (abs(float(self.vars.get("&", 0.0)) - _f1) <= 0.15)
                        _hit_f = (_nota_ok and _brms_chk > 0.0004 and _bhz_chk >= 32.0 and abs(_bhz_chk - _f1) <= _tol_f)
                    _bh_k = (_ev_b, _act_b)
                    _bh_ts_k = ("__last_hit__", _ev_b, _act_b)
                    if _hit_f:
                        self._bass_hz_hook_state[_bh_ts_k] = _now_dt
                    _hold_hit = _hit_f or ((_now_dt - self._bass_hz_hook_state.get(_bh_ts_k, 0.0)) < 0.40)
                    _prev_f = self._bass_hz_hook_state.get(_bh_k, False)
                    if _hold_hit and not _prev_f:
                        self._bass_hz_hook_state[_bh_k] = True
                        if "hamal" not in _act_b.lower() and "seksha" not in _act_b.lower() and "dipaut" not in _act_b.lower(): self.run_line(_act_b)
                        else: self.schedule_line(_act_b)
                    elif not _hold_hit and _prev_f:
                        self._bass_hz_hook_state[_bh_k] = False
                        self.fire_else_hooks(_ev_b)
        if getattr(self, "_bass_listener", None) and getattr(self, "_bass_hz_binds", None) and "chel" in self.objs:
            _bhz_u = float(getattr(self, "_last_bass_hz", 0.0))
            _brms_u = float(getattr(self, "_last_bass_rms", 0.0))
            _pl_u = self.objs["chel"]
            if _brms_u > 0.013 and _bhz_u > 34.0:
                for _hb_it in self._bass_hz_binds:
                    if (_hb_it["f0"] <= _bhz_u <= _hb_it["f1"]):
                        _aw_u = _hb_it["act"]
                        _sp_u = float(self.vars.get("Bomkl", _hb_it["val"]))
                        if _aw_u == "perdia":
                            _pl_u["x"] = min(float(self.width() - _pl_u["w"] - 4), _pl_u["x"] + _sp_u); _pl_u["move_dir"] = 1; _pl_u["_last_dir"] = "d"
                        elif _aw_u == "vpekrid":
                            _pl_u["x"] = max(4.0, _pl_u["x"] - _sp_u); _pl_u["move_dir"] = -1; _pl_u["_last_dir"] = "a"
                        elif _aw_u == "pekjump" and not _pl_u.get("_in_air", False) and abs(float(_pl_u.get("vy", 0.0))) < 0.3 and (time.monotonic() - getattr(self, "_last_bass_jump_t", 0.0) >= 0.45):
                            self._last_bass_jump_t = time.monotonic()
                            _pl_u["vy"] = max(12.5, _hb_it["val"] * 7.5)
                        elif _aw_u == "drak" and time.monotonic() >= getattr(self, "drak_until", 0.0):
                            self.drak_until = time.monotonic() + 0.30; self._swing_hit_done = False; self.fire_hooks("Drak")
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
            _m_sx_b = (float(getattr(self, "world_w", self.width())) / max(1.0, float(self.width()))) if getattr(self, "world_w", 0) > 0 and float(getattr(self, "world_w", 0)) <= 2200.0 else 1.0
            _m_sy_b = (float(getattr(self, "world_h", self.height())) / max(1.0, float(self.height()))) if getattr(self, "world_h", 0) > 0 and float(getattr(self, "world_h", 0)) <= 1400.0 else 1.0
            _mx_b = e.position().x() * _m_sx_b
            _my_b = (float(self.height()) * _m_sy_b) - e.position().y() * _m_sy_b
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
                if not _pk_o.get("locked_ako", False) and (_pk_o.get("pkind") == "pecpek" or _pk_o.get("tag", "").startswith("pecpek")):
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
        if kn in ("w", "s") and (getattr(self, "_has_25d_depth", False) or any(ob_z.get("depth_k") is not None for ob_z in self.objs.values())):
            return True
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

        # \u0418\u0433\u043d\u043e\u0440\u0438\u0440\u0443\u0435\u043c \u043b\u044e\u0431\u044b\u0435 \u043d\u0435\u043d\u0430\u0437\u043d\u0430\u0447\u0435\u043d\u043d\u044b\u0435 \u0432 \u043a\u043e\u0434\u0435 \u043a\u043b\u0430\u0432\u0438\u0448\u0438!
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

                if getattr(self, "_pending_pd_flip", None) is not None:
                    _pk_k, _pk_v = self._pending_pd_flip
                    self._pd_step_3d[_pk_k] = _pk_v
                    self._pending_pd_flip = None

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
        if getattr(self, "blog_2d_deleted", False):
            return
        if getattr(self, "shake_t", 0) > 0 and not getattr(self, "shake_win", False):
            if time.monotonic() >= getattr(self, "shake_end", 0): self.shake_t = 0
            else:
                _sh_amp = self.shake_p * 2.5; p.translate(int(random.uniform(-_sh_amp, _sh_amp)), int(random.uniform(-_sh_amp, _sh_amp)))
        _ww_f = float(getattr(self, "world_w", self.width()) or self.width())
        _wh_f = float(getattr(self, "world_h", self.height()) or self.height())
        if _ww_f > 2200.0 and _wh_f > 0:
            _sy_fit = float(self.height()) / _wh_f
            _sx_fit = _sy_fit
        else:
            _sx_fit = (float(self.width()) / _ww_f) if 0 < _ww_f <= 2200.0 else 1.0
            _sy_fit = (float(self.height()) / _wh_f) if 0 < _wh_f <= 1400.0 else 1.0
        _cz2 = float(getattr(self, "cam_zoom_2d", 1.0) or 1.0)
        if abs(_sx_fit * _cz2 - 1.0) > 0.01 or abs(_sy_fit * _cz2 - 1.0) > 0.01:
            p.scale(_sx_fit * _cz2, _sy_fit * _cz2)
        gy = int(float(self.height()) / max(0.1, _sy_fit * _cz2))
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
        def _z_order_25d(kv):
            ob_z = kv[1]
            dk = ob_z.get("depth_k")
            if dk is not None:
                return 100.0 - float(dk)
            return float(ob_z.get("paslop", 100 if ob_z.get("kind") == "Player" else 0))
        for name, o in sorted(self.objs.items(), key=_z_order_25d):
            shx, shy = o.get("_shk", (0, 0)) if getattr(self, "shake_t", 0) > 0 else (0, 0)
            _pas_v = int(o.get("paslop", 100 if o.get("kind") == "Player" else 0))
            _dk_v = o.get("depth_k")
            _cx2 = float(getattr(self, "cam_x_2d", 0.0))
            _cy2 = float(getattr(self, "cam_y_2d", 0.0))
            _k_scale = 1.0
            if o.get("kind") in ("PrintObj", "ButtonObj", "CountdownObj", "HP", "Timer"):
                _par_k = 0.0
            elif _dk_v is not None:
                _dk_f = float(_dk_v)
                _par_k = max(0.25, min(1.55, 1.0 - _dk_f * 0.0035))
                _k_scale = max(0.42, min(1.50, 1.0 - _dk_f * 0.0032))
            else:
                _par_k = float(o.get("_parallax_k", 1.0))
            _depth_lift = (float(_dk_v) * 0.85) if _dk_v is not None else 0.0
            w = max(1, int(o["w"] * _k_scale))
            h = max(1, int(o["h"] * _k_scale))
            sx = int(o["x"] - _cx2 * _par_k + shx)
            sy = int(gy - (o["y"] - _cy2 * _par_k) - _depth_lift - h + shy)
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
                p.setBrush(QColor(0, 0, 0, int(175 * _ksc * float(o.get("_krowa_alpha", 1.0)))))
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
                pass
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
                        p.drawText(int(_bsx - 10), int(_bsy - 8), f"[{o.get('pickup_key', 'LMB')}] \u041f\u041e\u0414\u041e\u0411\u0420\u0410\u0422\u042c")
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
                if float(o.get("alpha", 1.0)) <= 0.01 or float(o.get("w", 0.0)) < 0.5 or float(o.get("h", 0.0)) < 0.5:
                    p.restore(); continue
                pw_d = float(o["w"])
                ph_d = max(1.0, float(o["h"]))
                sy_d = sy
                p.save()
                o_tag_chk = o.get("tag", o.get("pkind", "")).lower()
                pass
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
                    pm_pl.setDevicePixelRatio(1.0)
                    p.drawPixmap(QRectF(-pw_d / 2.0, -ph_d / 2.0, pw_d, ph_d), pm_pl, QRectF(0.0, 0.0, float(pm_pl.width()), float(pm_pl.height())))
                    if "kovirnez" in o.get("tag", "").lower() and not o.get("_kovirnez_cut", False):
                        p.setBrush(QColor(239, 68, 68, 85))
                        p.setPen(QPen(QColor("#ef4444"), 2.2, Qt.SolidLine))
                        p.drawRect(QRectF(-pw_d / 2.0, -ph_d / 2.0, pw_d, ph_d))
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
                            p.drawText(int(sx), int(sy_d - 8), f"[{o.get('pickup_key', 'LMB')}] \u041f\u041e\u0414\u041e\u0411\u0420\u0410\u0422\u042c")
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
                        p.drawText(int(sx), int(sy_d - 8), f"[{o.get('pickup_key', 'LMB')}] \u041f\u041e\u0414\u041e\u0411\u0420\u0410\u0422\u042c")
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
                            if o.get("kind") == "Player" and o.get("_krowa_on"):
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
                    _has_custom_dipma = ("creepy_hero" in getattr(self, "action_pixmaps_src", {}).get("dipma", "") or ("dipma" in getattr(self, "action_pixmaps_src", {}) and "real_idle" not in getattr(self, "action_pixmaps_src", {}).get("dipma", "")))
                    if not _has_custom_dipma and o.get("_last_dir", getattr(self, "_last_move_key", "d")) != "a" and o.get("move_dir", 0) == 0 and not o.get("crouching") and abs(float(o.get("vy", 0.0))) <= 0.35 and max(0.0, getattr(self, "drak_until", 0.0) - time.monotonic()) <= 0 and time.monotonic() >= getattr(self, "_toss_until", 0.0):
                        _rp_idle_r = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PEKAP_Real_Chel", "real_idle.png")
                        if os.path.exists(_rp_idle_r):
                            from PySide6.QtGui import QPixmap
                            act_pm = QPixmap(_rp_idle_r)
                    if _has_custom_dipma and o.get("_last_dir", getattr(self, "_last_move_key", "d")) == "a" and act_pm is not None:
                        from PySide6.QtGui import QTransform
                        if o.get("move_dir", 0) != 0:
                            act_pm = act_pm.transformed(QTransform().scale(-1.0, 1.0))
                    if not _has_custom_dipma and o.get("_last_dir", getattr(self, "_last_move_key", "d")) == "a":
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
                if o.get("kind") == "Player" and o.get("_krowa_on"):
                    _fl_y = float(o.get("floor_y", o.get("y", 0.0)))
                    _cur_y = float(o.get("y", 0.0))
                    if not o.get("_in_air", False) and abs(float(o.get("vy", 0.0))) <= 0.4:
                        _fl_y = _cur_y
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
            elif o["kind"] == "Player" and o.get("photo_src"):
                _pm_ch = _fast_load_pm(o["photo_src"])
                if _pm_ch is not None and not _pm_ch.isNull():
                    if o.get("_last_dir", "d") == "a":
                        from PySide6.QtGui import QTransform
                        _pm_ch = _pm_ch.transformed(QTransform().scale(-1.0, 1.0))
                    p.drawPixmap(QRectF(sx - w * 0.25, sy - h * 0.05, w * 1.5, h * 1.1), _pm_ch, QRectF(_pm_ch.rect()))
                else:
                    cx = sx + w / 2.0
                    p.drawRect(sx, sy, w, h)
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
                _hp_raw = self.mapFromGlobal(QCursor.pos())
                _hp_b = QPointF(_hp_raw.x() / max(0.1, _sx_fit), _hp_raw.y() / max(0.1, _sy_fit))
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
                disp_pr = re.sub(r"([A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*(?:/\d+)?)", lambda m: str(self.vars[" ".join(m.group(1).split())]) if " ".join(m.group(1).split()) in self.vars else m.group(0), o.get("raw_text", o.get("text", ""))); p.drawText(max(5, sx), max(24, min(gy - 5, sy + int(16 * float(o.get("scale", 1.0))))), disp_pr)
                p.restore(); continue
            elif o["kind"] == "Timer":
                t_val = max(0.0, time.monotonic() - getattr(self, "start_time", time.monotonic()))
                p.drawText(sx, sy + 16, f"{t_val:.1f} \u0441\u0435\u043a")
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
            lbl_top = f"[{o.get('pickup_key', 'E')}] \u041f\u041e\u0414\u041e\u0411\u0420\u0410\u0422\u042c" if o.get("pickup") else ("" if o.get("kind") in ("Platform", "Ball", "Player") else name)
            if is_hov:
                p.setPen(QPen(QColor("#38bdf8"), 1.5))
            p.drawText(sx - 10 if o.get("pickup") else sx, sy - 8, lbl_top)
            if o["kind"] == "Player" and not o.get("bot") and getattr(self, "grand_items", None):
                import math
                _dir_h = -1.0 if getattr(self, "_last_move_key", "d") == "a" else 1.0
                _cx_p = sx + o["w"] * 0.5
                # \u0422\u043e\u0447\u043d\u0430\u044f \u0444\u0438\u043a\u0441\u0430\u0446\u0438\u044f \u043b\u0430\u0434\u043e\u043d\u0438 \u043f\u043e\u0434 \u0441\u043f\u0440\u0430\u0439\u0442\u044b \u0431\u0435\u0437 \u043f\u0430\u0440\u0430\u0437\u0438\u0442\u043d\u043e\u0433\u043e \u043f\u043e\u043b\u0451\u0442\u0430:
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
        pass
        pass
        if getattr(self, "_bass_listener", None) is not None:
            _bhz_d = float(self.vars.get("BassHz", 0.0))
            _bs_d = float(self.vars.get("BassS", 0.0))
            p.setPen(QPen(QColor("#38bdf8"), 1.5))
            _bx_d, _by_d = getattr(self, "_bass_hud_xy", (16, self.height() - 26))
            p.drawText(_bx_d, max(22, self.height() - _by_d), f"BASS: {_bhz_d} Hz  (S: {_bs_d})")
        mp = getattr(self, "_mouse_pos", None)
        if mp is not None and not getattr(self, "_is_promt_mode", False) and "promt" not in self.windowTitle().lower():
            _m_sx = (float(getattr(self, "world_w", self.width())) / max(1.0, float(self.width()))) if getattr(self, "world_w", 0) > 0 and float(getattr(self, "world_w", 0)) <= 2200.0 else 1.0
            _m_sy = (float(getattr(self, "world_h", self.height())) / max(1.0, float(self.height()))) if getattr(self, "world_h", 0) > 0 and float(getattr(self, "world_h", 0)) <= 1400.0 else 1.0
            mx_w = int(round(mp.x() * _m_sx))
            my_w = int(round(gy - mp.y() * _m_sy))
            hud_txt = f"[ip {mx_w} an {my_w}]"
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
                dk_h = top_ob.get("depth_k")
                an_str = ""
                hud_txt += f"  [{lbl_h}{an_str} | Paslop: {pas_h}]"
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
        {"name": "\u0411\u0410\u0417\u0410 \u0411\u041e\u041b\u042c\u0428\u0418\u0425 \u0420\u0423\u041a (\u0421\u0415\u041a\u0422\u041e\u0420 1)", "x": 0.0, "y": 0.0, "zone": 0},
        {"name": "\u0411\u0410\u0417\u0410 \u041f\u0415\u0429\u0415\u0420\u041d\u041e\u0413\u041e \u041b\u0410\u0411\u0418\u0420\u0418\u041d\u0422\u0410", "x": 26000.0, "y": 0.0, "zone": 1},
        {"name": "\u0411\u0415\u041b\u0410\u042f \u0426\u0418\u0422\u0410\u0414\u0415\u041b\u042c (\u0421\u0415\u041a\u0422\u041e\u0420 3)", "x": 45000.0, "y": 0.0, "zone": 2},
        {"name": "\u0421\u0422\u0410\u041d\u0426\u0418\u042f \u0411\u0415\u0417\u0414\u041d\u042b (\u0421\u0415\u041a\u0422\u041e\u0420 4)", "x": 63000.0, "y": 0.0, "zone": 3}
    ]

    def __init__(self, studio):
        super().__init__()
        self.studio = studio
        self.setWindowTitle("PEKAP \u2014 \u041f\u0423\u0422\u0415\u0428\u0415\u0421\u0422\u0412\u0418\u0415: \u041f\u0420\u041e\u041b\u041e\u0413, \u041f\u0415\u0429\u0415\u0420\u042b \u0418 \u0411\u0415\u0417\u0414\u041d\u0410")
        self.setFixedSize(1080, 720)
        self.setFocusPolicy(Qt.StrongFocus); self.setMouseTracking(True); self._hover_pos = QPointF(-999, -999)
        self.keys = set()
        self.phase = "menu"
        self.saved_phase = "prologue"
        self.menu_idx = 0
        self.my_nick = "\u0412\u0438\u043a\u0442\u043e\u0440-_-BesSi"
        self.coop_url = "http://26.51.215.167:8765"
        self.coop_guest = {"connected": False, "x": 0.0, "y": 0.0, "facing": 1, "name": "\u041d\u0430\u043f\u0430\u0440\u043d\u0438\u043a"}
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
            {"id": "build_ship", "name": "\u0427\u0435\u0440\u0442\u0451\u0436: \u041a\u043e\u0441\u043c\u043e\u043b\u043e\u0434\u043a\u0430 (\u041f\u0440\u043e\u043b\u043e\u0433)", "reqs": ["\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442", "\u041a\u043e\u0441\u043c\u043e\u043b\u043e\u0434\u043a\u0430", "\u0412\u0438\u043d\u0442", "\u0420\u0435\u0430\u043a\u0442\u043e\u0440"], "reward": "\u0421\u043e\u0431\u0438\u0440\u0430\u0435\u0442 \u043c\u043d\u043e\u0433\u043e\u043f\u0430\u043b\u0443\u0431\u043d\u0443\u044e \u043a\u043e\u0441\u043c\u043e\u043b\u043e\u0434\u043a\u0443 \u0438 \u043f\u0435\u0440\u0435\u0441\u0430\u0436\u0438\u0432\u0430\u0435\u0442 \u0442\u0435\u0431\u044f \u0437\u0430 \u0448\u0442\u0443\u0440\u0432\u0430\u043b!"},
            {
                "id": "twin_gun",
                "name": "\u0427\u0435\u0440\u0442\u0451\u0436: \u0414\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u041f\u0443\u0448\u043a\u0430 (\u0434\u043e 5 \u0448\u0442.)",
                "reqs": ["\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442", "\u041f\u0443\u0448\u043a\u0430", "\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c", "\u041a\u043e\u0441\u043c\u043e\u043b\u043e\u0434\u043a\u0430"],
                "reward": "\u0414\u043e\u0431\u0430\u0432\u043b\u044f\u0435\u0442 +1 \u0431\u043e\u0440\u0442\u043e\u0432\u0443\u044e \u043f\u0443\u0448\u043a\u0443 \u043d\u0430 \u0441\u0443\u0431\u043c\u0430\u0440\u0438\u043d\u0443 (\u043c\u0430\u043a\u0441\u0438\u043c\u0443\u043c 5 \u043f\u0443\u0448\u0435\u043a!)"
            },
            {
                "id": "dmg_up",
                "name": "\u0427\u0435\u0440\u0442\u0451\u0436: \u0424\u043e\u043a\u0443\u0441\u0438\u0440\u043e\u0432\u0449\u0438\u043a \u0423\u0440\u043e\u043d\u0430",
                "reqs": ["\u0423\u0441\u0438\u043b\u0438\u0442\u044c", "\u0423\u0440\u043e\u043d", "\u041f\u0443\u0448\u043a\u0430", "\u041c\u043e\u0449\u044c"],
                "reward": "\u041d\u0430\u0432\u0441\u0435\u0433\u0434\u0430 \u0443\u0432\u0435\u043b\u0438\u0447\u0438\u0432\u0430\u0435\u0442 \u0443\u0440\u043e\u043d \u0432\u0441\u0435\u0445 \u043e\u0440\u0443\u0434\u0438\u0439 \u043b\u043e\u0434\u043a\u0438"
            },
            {
                "id": "hyper_tp",
                "name": "\u0427\u0435\u0440\u0442\u0451\u0436: \u0413\u0438\u043f\u0435\u0440\u043f\u0440\u044b\u0436\u043e\u043a \u0421\u0443\u0431\u043c\u0430\u0440\u0438\u043d\u044b",
                "reqs": ["\u0422\u0435\u043b\u0435\u043f\u043e\u0440\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c\u0441\u044f", "\u041a\u043e\u0441\u043c\u043e\u043b\u043e\u0434\u043a\u0430", "\u041a\u043e\u043e\u0440\u0434\u0438\u043d\u0430\u0442\u044b", "\u041c\u0433\u043d\u043e\u0432\u0435\u043d\u043d\u043e"],
                "reward": "\u041e\u0442\u043a\u0440\u044b\u0432\u0430\u0435\u0442 \u043a\u043e\u043c\u0430\u043d\u0434\u0443 \u0442\u0435\u043b\u0435\u043f\u043e\u0440\u0442\u0430\u0446\u0438\u0438 \u043b\u043e\u0434\u043a\u0438 \u0432 \u043b\u044e\u0431\u0443\u044e \u0442\u043e\u0447\u043a\u0443 [X Y]"
            }
        ]
        self.tier1_pool = [
            ("\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442", "{word} {name} [{x} {y}] = \u0441\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442 {name} \u0432 [{x} {y}]"),
            ("\u041f\u0443\u0448\u043a\u0430", "{word} = \u043c\u043e\u0434\u0443\u043b\u044c \u0431\u043e\u0440\u0442\u043e\u0432\u043e\u0433\u043e \u043e\u0440\u0443\u0434\u0438\u044f"),
            ("\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c", "{word} {part} = \u043f\u0440\u0438\u0441\u043e\u0435\u0434\u0438\u043d\u0438\u0442\u044c \u043c\u043e\u0434\u0443\u043b\u044c \u043a \u043a\u043e\u0440\u043f\u0443\u0441\u0443"),
            ("\u041a\u043e\u0441\u043c\u043e\u043b\u043e\u0434\u043a\u0430", "{word} = \u043a\u043e\u0440\u043f\u0443\u0441 \u043a\u043e\u0441\u043c\u0438\u0447\u0435\u0441\u043a\u043e\u0439 \u0441\u0443\u0431\u043c\u0430\u0440\u0438\u043d\u044b"),
            ("\u0412\u0438\u043d\u0442", "{word} = \u043c\u0430\u0440\u0448\u0435\u0432\u044b\u0439 \u0434\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u044c \u0438 \u0432\u0438\u043d\u0442"),
            ("\u0420\u0435\u0430\u043a\u0442\u043e\u0440", "{word} = \u044d\u043d\u0435\u0440\u0433\u0435\u0442\u0438\u0447\u0435\u0441\u043a\u043e\u0435 \u044f\u0434\u0440\u043e \u043b\u043e\u0434\u043a\u0438"),
            ("\u0423\u0441\u0438\u043b\u0438\u0442\u044c", "{word} {stat} = \u0443\u0441\u0438\u043b\u0438\u0442\u044c \u0445\u0430\u0440\u0430\u043a\u0442\u0435\u0440\u0438\u0441\u0442\u0438\u043a\u0443"),
            ("\u0423\u0440\u043e\u043d", "{word} = \u043f\u0430\u0440\u0430\u043c\u0435\u0442\u0440 \u0431\u043e\u0435\u0432\u043e\u0439 \u043c\u043e\u0449\u0438"),
            ("\u041c\u043e\u0449\u044c", "{word} = \u043f\u0440\u0438\u0431\u0430\u0432\u043a\u0430 +15 \u043a \u043f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u0443")
        ]
        self.tier2_pool = [
            ("\u0422\u0435\u043b\u0435\u043f\u043e\u0440\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c\u0441\u044f", "{word} [{x} {y}] = \u0442\u0435\u043b\u0435\u043f\u043e\u0440\u0442 \u0441\u0443\u0431\u043c\u0430\u0440\u0438\u043d\u044b \u0432 [{x} {y}]"),
            ("\u041a\u043e\u0441\u043c\u043e\u043b\u043e\u0434\u043a\u0430", "{word} = \u043a\u043e\u0440\u043f\u0443\u0441 \u043a\u043e\u0441\u043c\u0438\u0447\u0435\u0441\u043a\u043e\u0439 \u0441\u0443\u0431\u043c\u0430\u0440\u0438\u043d\u044b"),
            ("\u0412\u0438\u043d\u0442", "{word} = \u043c\u0430\u0440\u0448\u0435\u0432\u044b\u0439 \u0434\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u044c \u0438 \u0432\u0438\u043d\u0442"),
            ("\u0420\u0435\u0430\u043a\u0442\u043e\u0440", "{word} = \u044d\u043d\u0435\u0440\u0433\u0435\u0442\u0438\u0447\u0435\u0441\u043a\u043e\u0435 \u044f\u0434\u0440\u043e \u043b\u043e\u0434\u043a\u0438"),
            ("\u041a\u043e\u043e\u0440\u0434\u0438\u043d\u0430\u0442\u044b", "{word} [{x} {y}] = \u0432\u0435\u043a\u0442\u043e\u0440 \u043f\u0440\u043e\u0441\u0442\u0440\u0430\u043d\u0441\u0442\u0432\u0435\u043d\u043d\u044b\u0445 \u043a\u043e\u043e\u0440\u0434\u0438\u043d\u0430\u0442"),
            ("\u041c\u0433\u043d\u043e\u0432\u0435\u043d\u043d\u043e", "{word} = \u0438\u0441\u043f\u043e\u043b\u043d\u0435\u043d\u0438\u0435 \u0431\u0435\u0437 \u0437\u0430\u0434\u0435\u0440\u0436\u043a\u0438"),
            ("\u0412\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0441\u0442\u0438 \u0437\u0432\u0443\u043a", "{word} = \u0430\u043a\u0443\u0441\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u0438\u043c\u043f\u0443\u043b\u044c\u0441 \u0441\u0443\u0431\u043c\u0430\u0440\u0438\u043d\u044b"),
            ("\u0410\u043b\u0445\u0438\u043c\u0438\u044f: \u0441\u043e\u0435\u0434\u0438\u043d\u0438\u0442\u044c A + B", "{word} {a} + {b} -> {c} = \u0441\u043b\u0438\u044f\u043d\u0438\u0435 {a} \u0438 {b} \u0432 {c}")
        ]
        self.stars = [(random.uniform(-5000, 5000), random.uniform(-5000, 5000), random.uniform(-100, 100), random.choice([1, 2])) for _ in range(360)]
        self._build_cave_walls()
        self._load_voyage_save()
        self.wild_nodes = []
        for _ in range(4): self._spawn_wild(initial=True)

        self.btn_wb = QPushButton("\u0412\u0415\u0420\u0421\u0422\u0410\u041a [F]", self)
        self.btn_wb.setGeometry(16, 86, 110, 26)
        self.btn_wb.setStyleSheet("background:#fff;color:#000;font-weight:bold;border:1px solid #fff")
        self.btn_wb.setFocusPolicy(Qt.NoFocus)
        self.btn_wb.clicked.connect(self._toggle_wb_btn)

        self.btn_sv = QPushButton("\u041c\u0415\u041d\u042e / \u0421\u041b\u041e\u0422 [ESC]", self)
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
            ("\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442", "{word} {name} [{x} {y}] = \u0441\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442 {name}"),
            ("\u041a\u043e\u0441\u043c\u043e\u043b\u043e\u0434\u043a\u0430", "{word} = \u043a\u043e\u0440\u043f\u0443\u0441 \u043a\u043e\u0441\u043c\u0438\u0447\u0435\u0441\u043a\u043e\u0439 \u0441\u0443\u0431\u043c\u0430\u0440\u0438\u043d\u044b"),
            ("\u0412\u0438\u043d\u0442", "{word} = \u043c\u0430\u0440\u0448\u0435\u0432\u044b\u0439 \u0434\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u044c \u0438 \u0432\u0438\u043d\u0442"),
            ("\u0420\u0435\u0430\u043a\u0442\u043e\u0440", "{word} = \u044d\u043d\u0435\u0440\u0433\u0435\u0442\u0438\u0447\u0435\u0441\u043a\u043e\u0435 \u044f\u0434\u0440\u043e \u043b\u043e\u0434\u043a\u0438")
        ]
        # \u0421\u043d\u0430\u0447\u0430\u043b\u0430 \u0433\u0430\u0440\u0430\u043d\u0442\u0438\u0440\u043e\u0432\u0430\u043d\u043d\u044b\u0439 \u0447\u0435\u0440\u0442\u0451\u0436 \u043a\u043e\u0441\u043c\u043e\u043b\u043e\u0434\u043a\u0438 \u043d\u0435\u043f\u043e\u0434\u0430\u043b\u0451\u043a\u0443 (360\u043c) + 14 \u043a\u0443\u0441\u043a\u043e\u0432 \u043a\u043e\u0441\u043c\u0438\u0447\u0435\u0441\u043a\u043e\u0433\u043e \u043c\u0443\u0441\u043e\u0440\u0430
        bp_ship = self.bp_catalog[0]
        self.pro_debris.append({"x": 340.0, "y": 170.0, "rot": 15.0, "rot_spd": 0.5, "is_bp": True, "bp": bp_ship, "pts": [(-20,-14),(20,-14),(20,14),(-20,14)]})
        for idx_d in range(14):
            ang = rng.uniform(0, 6.283)
            dist = rng.uniform(330.0, 1050.0)
            fn, tmpl = pro_pool[idx_d % len(pro_pool)]
            pts = [(self.math.cos(6.283/7*v)*rng.uniform(14, 26), self.math.sin(6.283/7*v)*rng.uniform(14, 26)) for v in range(7)]
            self.pro_debris.append({
                "x": dist * self.math.cos(ang), "y": dist * self.math.sin(ang),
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
                self.ship_log = "\u041c\u0418\u0420 \u0418 \u041f\u0420\u041e\u0413\u0420\u0415\u0421\u0421 \u0421\u041e\u0425\u0420\u0410\u041d\u0415\u041d\u042b \u0412 \u0421\u041b\u041e\u0422 #1!"
        except Exception as ex:
            self.ship_log = f"\u041e\u0448\u0438\u0431\u043a\u0430 \u0441\u0435\u0439\u0432\u0430: {ex}"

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
            self.ship_log = "\u041f\u043e\u0434\u043f\u043b\u044b\u0432\u0438 \u043a \u0411\u0430\u0437\u0435 \u0411\u043e\u043b\u044c\u0448\u0438\u0445 \u0420\u0443\u043a (\u0434\u043e 360\u043c, \u0433\u043b\u0443\u0431\u0438\u043d\u0430 Z=0), \u0447\u0442\u043e\u0431\u044b \u043e\u0442\u043a\u0440\u044b\u0442\u044c \u0412\u0435\u0440\u0441\u0442\u0430\u043a!"

    def _get_zone(self):
        d = (self.sx**2 + self.sy**2)**0.5
        return 4 if d >= 72000.0 else (3 if d >= 54000.0 else (2 if d >= 36000.0 else (1 if d >= 18000.0 else 0)))

    def _spawn_wild(self, initial=False):
        import math
        ang = random.uniform(0, 6.283)
        dist = random.uniform(1800, 5200) if initial else random.uniform(2500, 6800)
        nx, ny = self.sx + dist * self.math.cos(ang), self.sy + dist * self.math.sin(ang)
        in_white = (nx**2 + ny**2)**0.5 >= 18000.0
        pool = self.tier2_pool if in_white else self.tier1_pool
        fn, tmpl = random.choice(pool)
        z_val = round(self.sz + random.uniform(-24, 24), 1)
        pts = []
        verts = random.randint(6, 9)
        for vi in range(verts):
            a_v = (6.283 / verts) * vi + random.uniform(-0.25, 0.25)
            r_v = random.uniform(16, 32)
            pts.append((self.math.cos(a_v) * r_v, self.math.sin(a_v) * r_v))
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
                    env = self.math.sin(self.math.pi * min(1.0, t / dur)) ** 0.75
                    if kind == "engine":
                        val = (self.math.sin(2 * self.math.pi * 62 * t) * 0.65 + self.math.sin(2 * self.math.pi * 124 * t) * 0.35) * env * 0.65
                    elif kind == "shot":
                        val = self.math.sin(2 * self.math.pi * (820 * math.exp(-6.0 * t) + 130) * t) * env * 0.65
                    elif kind == "gate":
                        val = self.math.sin(2 * self.math.pi * (140 + 95 * (t / dur)) * t) * env * 0.55
                    elif kind == "absorb":
                        val = (self.math.sin(2 * self.math.pi * 330 * t) * 0.5 + self.math.sin(2 * self.math.pi * 495 * t) * 0.5) * env * 0.60
                    elif kind == "melt":
                        val = self.math.sin(2 * self.math.pi * (480 - 260 * (t / dur)) * t) * env * 0.55
                    elif kind == "levelup":
                        f_ch = 440 if t < 0.15 else (554.37 if t < 0.30 else 659.25)
                        val = (self.math.sin(2 * self.math.pi * f_ch * t) + 0.3 * self.math.sin(2 * self.math.pi * f_ch * 2 * t)) * env * 0.65
                    else:
                        val = self.math.sin(2 * self.math.pi * 420 * t) * env * 0.40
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
        # \u0421\u043d\u0430\u0447\u0430\u043b\u0430 \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u043c \u0443\u0436\u0435 \u0432\u043f\u043b\u0430\u0432\u043b\u0435\u043d\u043d\u044b\u0435 \u0441\u043b\u043e\u0432\u0430 \u0432 \u043f\u0443\u0442\u0435\u0448\u0435\u0441\u0442\u0432\u0438\u0438
        for wk, fv in getattr(self, "voyage_words", {}).items():
            if fv.lower() == fl:
                return wk
        # \u0418\u0449\u0435\u043c \u0432 \u043f\u0430\u043c\u044f\u0442\u0438 \u0441\u0432\u044f\u0437\u0435\u0439 \u043d\u0438\u0442\u043e\u0447\u043a\u0430\u043c\u0438 (word_memory)
        mem = getattr(getattr(self.studio, "linker", None), "word_memory", {})
        for wk, desc in mem.items():
            dl = str(desc).lower()
            if (fl in dl or dl in fl) and len(wk) > 1:
                return wk
        # \u0418\u0449\u0435\u043c \u0432 \u043f\u0440\u0430\u0432\u0438\u043b\u0430\u0445 \u0441\u043b\u043e\u0432\u0430\u0440\u044f (_full_dict)
        kw_map = {
            "\u0441\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442": "\u0441\u043e\u0437\u0434\u0430",
            "\u0443\u0434\u0430\u043b\u0438\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442": "\u0443\u0434\u0430\u043b",
            "\u0444\u043e\u043d\u0430\u0440\u0438\u043a": "\u0444\u043e\u043d\u0430\u0440",
            "\u0432\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0441\u0442\u0438 \u0437\u0432\u0443\u043a": "\u0437\u0432\u0443\u043a",
            "\u0442\u0435\u043b\u0435\u043f\u043e\u0440\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c\u0441\u044f": "\u0442\u0435\u043b\u0435\u043f\u043e\u0440\u0442",
            "\u0430\u043b\u0445\u0438\u043c\u0438\u044f: \u0441\u043e\u0435\u0434\u0438\u043d\u0438\u0442\u044c a + b": "\u0430\u043b\u0445\u0438\u043c"
        }
        needle = kw_map.get(fl, fl[:6])
        for line in getattr(self.studio, "_full_dict", "").splitlines():
            if "=" not in line: continue
            left, right = [x.strip() for x in line.split("=", 1)]
            if needle and needle in right.lower():
                w0 = left.split()[0]
                if w0 and not w0.startswith("{") and not w0.startswith("["):
                    return w0
        if "\u0444\u043e\u043d\u0430\u0440\u0438\u043a" in fl: return "Pkoaf"
        if "\u0434\u043e\u0431\u0430\u0432\u0438\u0442\u044c" in fl: return "Pektin"
        return ""

    def _get_wb_words(self):
        base = [n["text"] for n in self.studio.linker.top_nodes if re.match(r"^[A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*$", n["text"])]
        custom = self._load_my_words_vault()
        return list(dict.fromkeys(custom + base))

    def keyPressEvent(self, e):
        sc = e.nativeScanCode(); ch = e.text(); chl = ch.lower()
        if getattr(self, "coop_url", "") and not getattr(self, "_url_copied", False):
            self._url_copied = True
            QApplication.clipboard().setText(self.coop_url)
            self.ship_log = f"\u0421\u0421\u042b\u041b\u041a\u0410 \u0421\u041a\u041e\u041f\u0418\u0420\u041e\u0412\u0410\u041d\u0410 \u0412 \u0411\u0423\u0424\u0415\u0420! \u041f\u0430\u0440\u043e\u043b\u044c: 2222 | {self.coop_url}"
        if self.phase == "menu":
            if e.key() == Qt.Key_N or chl in ("n", "\u0442") or sc == 49:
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
            if e.key() in (Qt.Key_Up, Qt.Key_W) or chl in ("w", "\u0446"):
                self.menu_idx = (self.menu_idx - 1) % 5; self._sfx("click")
            elif e.key() in (Qt.Key_Down, Qt.Key_S) or chl in ("s", "\u044b"):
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
                    pts_r = [(self.math.cos(6.283/7*v)*rng_r.uniform(14, 24), self.math.sin(6.283/7*v)*rng_r.uniform(14, 24)) for v in range(7)]
                    self.pro_debris.append({"x": dist_r*math.cos(ang_r), "y": dist_r*math.sin(ang_r), "func": "\u0412\u0438\u043d\u0442", "tmpl": "{word} = \u043c\u0430\u0440\u0448\u0435\u0432\u044b\u0439 \u0434\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u044c \u0438 \u0432\u0438\u043d\u0442", "zone_lvl": 0, "is_scrap": True, "pts": pts_r, "rot": rng_r.uniform(0, 360), "rot_spd": 0.5})
            if getattr(self, "wb_new_mode", False) or self.wb_open:
                pass
            else:
                self.keys.add(e.key()); self.keys.add(sc)
                if e.key() == Qt.Key_Escape: self._open_main_menu(); return
                if e.key() == Qt.Key_E or chl in ("e", "\u0443") or sc == 18:
                    for db in list(self.pro_debris):
                        if ((self.astro_x - db["x"])**2 + (self.astro_y - db["y"])**2)**0.5 < 85:
                            if db.get("is_bp"):
                                self.pro_debris.remove(db)
                                if not any(x["id"] == db["bp"]["id"] for x in self.blueprints):
                                    self.blueprints.append(db["bp"])
                                self._sfx("levelup"); self.ship_log = "\u041d\u0410\u0419\u0414\u0415\u041d \u0427\u0415\u0420\u0422\u0401\u0416 \u041a\u041e\u0421\u041c\u041e\u041b\u041e\u0414\u041a\u0418! \u041b\u0435\u0442\u0438 \u043a \u041f\u043e\u043b\u0435\u0432\u043e\u043c\u0443 \u0412\u0435\u0440\u0441\u0442\u0430\u043a\u0443 \u0443 \u0411\u0435\u043b\u043e\u0439 \u0414\u044b\u0440\u044b [F]!"
                            else:
                                if len(self.cargo) >= 4:
                                    self.ship_log = "\u0420\u044e\u043a\u0437\u0430\u043a \u0441\u043a\u0430\u0444\u0430\u043d\u0434\u0440\u0430 \u043f\u043e\u043b\u043e\u043d (4/4)! \u0421\u0434\u0430\u0439 \u043c\u0443\u0441\u043e\u0440 \u0432 \u041f\u043e\u043b\u0435\u0432\u043e\u0439 \u0412\u0435\u0440\u0441\u0442\u0430\u043a [F]!"; break
                                self.pro_debris.remove(db); self.cargo.append(db); self._sfx("absorb")
                                self.ship_log = f"\u041f\u043e\u0434\u043e\u0431\u0440\u0430\u043d \u043e\u0431\u043b\u043e\u043c\u043e\u043a \u043c\u0443\u0441\u043e\u0440\u0430 ({len(self.cargo)}/4). \u041e\u0447\u0438\u0441\u0442\u0438 \u0435\u0433\u043e \u043d\u0430 \u041f\u043e\u043b\u0435\u0432\u043e\u043c \u0412\u0435\u0440\u0441\u0442\u0430\u043a\u0435 [F]!"
                            break
                    return
                if e.key() == Qt.Key_F or chl in ("f", "\u0430") or sc == 33:
                    wx_p, wy_p = getattr(self, "pro_wb_pos", (165.0, -95.0))
                    if ((self.astro_x - wx_p)**2 + (self.astro_y - wy_p)**2)**0.5 < 140:
                        if self.cargo:
                            self.scrap_storage.extend(self.cargo); self.cargo.clear()
                        self.wb_open = True; self.wb_tab = 0; self._sfx("click")
                        words = self._get_wb_words()
                        if (not self.wb_my_word or self.wb_my_word not in words) and words: self.wb_my_word = words[0]
                    else:
                        self.ship_log = "\u041f\u043e\u0434\u043b\u0435\u0442\u0438 \u0431\u043b\u0438\u0436\u0435 \u043a \u041f\u043e\u043b\u0435\u0432\u043e\u043c\u0443 \u0412\u0435\u0440\u0441\u0442\u0430\u043a\u0443 \u0443 \u0411\u0435\u043b\u043e\u0439 \u0414\u044b\u0440\u044b, \u0447\u0442\u043e\u0431\u044b \u043e\u0442\u043a\u0440\u044b\u0442\u044c \u0435\u0433\u043e [F]!"
                    return
        if e.key() == Qt.Key_L or chl in ("l", "\u0434") or sc == 38:
            if not (self.wb_open or self.upg_open or self.inv_open or self.ship_cmd_mode):
                if not self.ship_mods.get("pkoaf", False): self.ship_log = "\u041f\u0440\u043e\u0436\u0435\u043a\u0442\u043e\u0440 Pkoaf \u0435\u0449\u0451 \u043d\u0435 \u0443\u0441\u0442\u0430\u043d\u043e\u0432\u043b\u0435\u043d! \u041d\u0430\u0439\u0434\u0438 \u0430\u0440\u0442\u0435\u0444\u0430\u043a\u0442 Pkoaf \u0438 \u0441\u043e\u0431\u0435\u0440\u0438 \u0447\u0435\u0440\u0442\u0451\u0436 \u043d\u0430 \u0411\u0430\u0437\u0435 [F]."; return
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
                    self.wb_msg = f"\u0421\u043e\u0437\u0434\u0430\u043d\u043e \u043d\u043e\u0432\u043e\u0435 \u0441\u043b\u043e\u0432\u043e: \xab{nw}\xbb!"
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
        if not (self.wb_open or self.upg_open or self.inv_open) and (e.key() == Qt.Key_O or chl in ("o", "\u0449") or sc == 24):
            self.rep_open = not getattr(self, "rep_open", False); self.bp_open = False; self.art_open = False; self._sfx("click"); return
        if not (self.wb_open or self.upg_open or self.inv_open or getattr(self, "art_open", False)) and (e.key() == Qt.Key_B or chl in ("b", "\u0438") or sc == 48):
            self.bp_open = not getattr(self, "bp_open", False); self.rep_open = False; self._sfx("click"); return
        if not (self.wb_open or self.upg_open or self.inv_open or getattr(self, "bp_open", False)) and (e.key() == Qt.Key_K or chl in ("k", "\u043b") or sc == 37):
            self.art_open = not getattr(self, "art_open", False); self.rep_open = False; self._sfx("click"); return
        if not (self.wb_open or self.upg_open) and (e.key() == Qt.Key_I or chl in ("i", "\u0448") or sc == 23):
            self.inv_open = not self.inv_open; self._sfx("click"); return
        if not (self.wb_open or self.inv_open) and (e.key() == Qt.Key_U or chl in ("u", "\u0433") or sc == 22):
            self.upg_open = not self.upg_open; self._sfx("click"); return
        if not (self.wb_open or self.upg_open or self.inv_open) and (e.key() == Qt.Key_G or chl in ("g", "\u043f") or sc == 34):
            self.ship_cmd_mode = True; self.ship_cmd_buf = ""; return
        if e.key() == Qt.Key_E or chl in ("e", "\u0443") or sc == 18:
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
        if e.key() == Qt.Key_F or chl in ("f", "\u0430") or sc == 33:
            self._toggle_wb_btn(); return
        if self.upg_open and ch in ("1", "2", "3", "4", "5"):
            keys_map = {"1": "speed", "2": "cargo", "3": "oxygen", "4": "armor_pierce", "5": "attack"}
            sk = keys_map[ch]
            if self.sp > 0:
                self.stats[sk] += 1; self.sp -= 1
                if sk == "oxygen": self.o2 = self._max_o2()
                self._sfx("levelup"); self._save_voyage_progress(False)
            return
        if getattr(self, "rep_open", False) and (e.key() == Qt.Key_C or chl in ("c", "\u0441")):
            rep_txt = self._build_research_report()
            QApplication.clipboard().setText(rep_txt)
            self.ship_log = "\u041e\u0442\u0447\u0451\u0442 \u0441\u043a\u043e\u043f\u0438\u0440\u043e\u0432\u0430\u043d \u0432 \u0431\u0443\u0444\u0435\u0440 \u0438 \u0441\u043e\u0445\u0440\u0430\u043d\u0451\u043d \u0432 research_report.txt!"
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
                if e.key() == Qt.Key_Q or chl in ("q", "\u0439"):
                    if self.blueprints: self.bp_idx = (self.bp_idx - 1) % len(self.blueprints); self.bp_code_line = []; self._sfx("click")
                elif e.key() == Qt.Key_E or chl in ("e", "\u0443"):
                    if self.blueprints: self.bp_idx = (self.bp_idx + 1) % len(self.blueprints); self.bp_code_line = []; self._sfx("click")
                elif e.key() in (Qt.Key_Left, Qt.Key_A) or chl in ("a", "\u0444"):
                    if charged: self.bp_w_pick = (self.bp_w_pick - 1) % len(charged); self._sfx("click")
                elif e.key() in (Qt.Key_Right, Qt.Key_D) or chl in ("d", "\u0432"):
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
                if e.key() in (Qt.Key_Up, Qt.Key_W) or chl in ("w", "\u0446"):
                    if self.scrap_storage: self.wb_sel_idx = (self.wb_sel_idx - 1) % len(self.scrap_storage); self._sfx("click")
                elif e.key() in (Qt.Key_Down, Qt.Key_S) or chl in ("s", "\u044b"):
                    if self.scrap_storage: self.wb_sel_idx = (self.wb_sel_idx + 1) % len(self.scrap_storage); self._sfx("click")
                elif e.key() in (Qt.Key_Return, Qt.Key_Enter):
                    self._do_clean_scrap()
                return
            words = self._get_wb_words()
            if e.key() in (Qt.Key_Up, Qt.Key_W) or chl in ("w", "\u0446"):
                if self.base_storage:
                    self.wb_sel_idx = (self.wb_sel_idx - 1) % len(self.base_storage); self._sfx("click")
                    kw_auto = self._known_studio_word(self.base_storage[self.wb_sel_idx]["func"])
                    if kw_auto: self.wb_my_word = kw_auto
            elif e.key() in (Qt.Key_Down, Qt.Key_S) or chl in ("s", "\u044b"):
                if self.base_storage:
                    self.wb_sel_idx = (self.wb_sel_idx + 1) % len(self.base_storage); self._sfx("click")
                    kw_auto = self._known_studio_word(self.base_storage[self.wb_sel_idx]["func"])
                    if kw_auto: self.wb_my_word = kw_auto
            elif e.key() in (Qt.Key_Right, Qt.Key_D) or chl in ("d", "\u0432"):
                if words:
                    cur_i = words.index(self.wb_my_word) if self.wb_my_word in words else -1
                    self.wb_my_word = words[(cur_i + 1) % len(words)]; self._sfx("click")
            elif e.key() in (Qt.Key_Left, Qt.Key_A) or chl in ("a", "\u0444"):
                if words:
                    cur_i = words.index(self.wb_my_word) if self.wb_my_word in words else 0
                    self.wb_my_word = words[(cur_i - 1) % len(words)]; self._sfx("click")
            elif e.key() == Qt.Key_N or chl in ("n", "\u0442") or sc == 49:
                self.wb_new_mode = True; self.wb_new_buf = ""; self._sfx("click")
            elif e.key() in (Qt.Key_Return, Qt.Key_Enter) or sc == 28: self._do_in_game_absorb()
            elif e.key() == Qt.Key_X or chl in ("x", "\u0447") or sc == 45: self._do_in_game_melt()
            elif e.key() == Qt.Key_M or chl in ("m", "\u044c") or sc == 50: self._do_recycle_10_to_sp()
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
            "=== \u042d\u041a\u0421\u041f\u0415\u0414\u0418\u0426\u0418\u041e\u041d\u041d\u042b\u0419 \u041e\u0422\u0427\u0401\u0422 \u041f\u041e \u0418\u0421\u0421\u041b\u0415\u0414\u041e\u0412\u0410\u041d\u0418\u042e \u041a\u041e\u0421\u041c\u041e\u0421\u0410 PEKAP ===",
            f"\u041e\u0442\u043a\u0440\u044b\u0442\u043e \u0430\u0440\u0442\u0435\u0444\u0430\u043a\u0442\u043e\u0432: {self.collected_total}  |  \u0427\u0435\u0440\u0442\u0435\u0436\u0435\u0439: {len(self.blueprints)}  |  \u041f\u0443\u0448\u0435\u043a \u043d\u0430 \u043b\u043e\u0434\u043a\u0435: {g_cnt}/5  |  \u0411\u043e\u043d\u0443\u0441 \u0443\u0440\u043e\u043d\u0430: +{self.ship_mods.get('dmg_bonus',0)}",
            "",
            "--- \u0412\u042b\u041f\u041b\u0410\u0412\u041b\u0415\u041d\u041d\u042b\u0415 \u0421\u041b\u041e\u0412\u0410 (\u0413\u041e\u0422\u041e\u0412\u042b\u0415 \u041f\u0420\u0410\u0412\u0418\u041b\u0410 \u0414\u041b\u042f \u0421\u041b\u041e\u0412\u0410\u0420\u042f PEKAP) ---"
        ]
        if not self.voyage_words:
            lines.append("(\u041f\u043e\u043a\u0430 \u043d\u0435\u0442 \u0432\u044b\u043f\u043b\u0430\u0432\u043b\u0435\u043d\u043d\u044b\u0445 \u0441\u043b\u043e\u0432)")
        else:
            for w_k, fn_v in self.voyage_words.items():
                lines.append(f"{w_k} = {fn_v}")
        lines.append("")
        lines.append("--- \u041e\u0427\u0418\u0429\u0415\u041d\u041d\u042b\u0415 \u041a\u0420\u0418\u0421\u0422\u0410\u041b\u041b\u042b \u041d\u0410 \u0421\u041a\u041b\u0410\u0414\u0415 \u0411\u0410\u0417\u042b ---")
        for it in self.base_storage:
            lines.append(f"\u2022 {it['func']}   (\u0448\u0430\u0431\u043b\u043e\u043d: {it.get('tmpl', '')})")
        lines.append("")
        lines.append("--- \u0418\u0417\u0423\u0427\u0415\u041d\u041d\u042b\u0415 \u0427\u0415\u0420\u0422\u0415\u0416\u0418 ---")
        for bp in self.blueprints:
            reqs = " -> ".join(bp.get("reqs", []))
            lines.append(f"\u2022 {bp['name']}: [{reqs}] => {bp['reward']}")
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
            self.ship_log = f"\u0421\u043b\u043e\u0432\u043e \xab{w0}\xbb \u0435\u0449\u0451 \u043d\u0435 \u0432\u044b\u043f\u043b\u0430\u0432\u043b\u0435\u043d\u043e \u0432 \u0412\u0435\u0440\u0441\u0442\u0430\u043a\u0435!"; return
        fl = fn.lower()
        if "\u0442\u0435\u043b\u0435\u043f\u043e\u0440\u0442" in fl:
            m_xy = re.search(r"\\[\\s*(-?[0-9.]+)\\s+(-?[0-9.]+)\\s*\\]", cmd)
            tx = float(m_xy.group(1)) if m_xy else 0.0
            ty = float(m_xy.group(2)) if m_xy else 0.0
            self.sx, self.sy, self.sz = tx, ty, 0.0; self.vx = self.vy = self.vz = 0.0
            self._sfx("absorb"); self.ship_log = f"\u0422\u0415\u041b\u0415\u041f\u041e\u0420\u0422 \u0421\u0423\u0411\u041c\u0410\u0420\u0418\u041d\u042b \u0412 [{int(tx)} {int(ty)}]!"
        elif "\u0437\u0432\u0443\u043a" in fl:
            self._sfx("sonar"); self.ship_log = "\u0410\u041a\u0423\u0421\u0422\u0418\u0427\u0415\u0421\u041a\u0418\u0419 \u0418\u041c\u041f\u0423\u041b\u042c\u0421 \u0421\u0423\u0411\u041c\u0410\u0420\u0418\u041d\u042b!"
        else:
            self.ship_log = f"\u0410\u043a\u0442\u0438\u0432\u0438\u0440\u043e\u0432\u0430\u043d\u043e \u043d\u0430 \u0431\u043e\u0440\u0442\u0443: {w0} ({fn})"

    def _do_craft_blueprint(self):
        if not self.blueprints:
            self.wb_msg = "\u041d\u0435\u0442 \u043d\u0430\u0439\u0434\u0435\u043d\u043d\u044b\u0445 \u0447\u0435\u0440\u0442\u0435\u0436\u0435\u0439! \u0418\u0449\u0438 \u043a\u043e\u043d\u0442\u0435\u0439\u043d\u0435\u0440\u044b \u0447\u0435\u0440\u0442\u0435\u0436\u0435\u0439 \u0432 \u043a\u043e\u0441\u043c\u043e\u0441\u0435."; return
        bp = self.blueprints[getattr(self, "bp_idx", 0) % len(self.blueprints)]
        reqs = bp.get("reqs", [bp.get("req1", ""), bp.get("req2", "")])
        line_words = getattr(self, "bp_code_line", [])
        if len(line_words) != len(reqs):
            self.wb_msg = f"\u0412 \u0441\u0442\u0440\u043e\u043a\u0435 \u043a\u043e\u0434\u0430 \u0434\u043e\u043b\u0436\u043d\u043e \u0431\u044b\u0442\u044c {len(reqs)} \u0441\u043b\u043e\u0432(\u0430) \u043f\u043e \u0447\u0435\u0440\u0442\u0435\u0436\u0443 (\u0441\u0435\u0439\u0447\u0430\u0441: {len(line_words)})!"; return
        for idx_r, req_fn in enumerate(reqs):
            w_cand = line_words[idx_r]
            got_fn = self.voyage_words.get(w_cand, "")
            if got_fn != req_fn:
                self.wb_msg = f"\u0421\u043b\u043e\u0432\u043e \xab{w_cand}\xbb \u0438\u043c\u0435\u0435\u0442 \u0441\u0438\u043b\u0443 [{got_fn or '\u043f\u0443\u0441\u0442\u043e'}], \u0430 \u043f\u043e \u0447\u0435\u0440\u0442\u0435\u0436\u0443 \u043d\u0430 {idx_r+1}-\u043c \u043c\u0435\u0441\u0442\u0435 \u043d\u0443\u0436\u043d\u043e [{req_fn}]!"; return
        slots = list(line_words)
        self.bp_code_line = []
        if bp["id"] == "build_ship":
            self.phase = "voyage"; self.saved_phase = "prologue"; self.wb_open = False
            self.sx = self.sy = self.sz = 0.0; self.o2 = self._max_o2(); self.hull_hp = 100.0
            self._save_voyage_progress(True); self._sfx("levelup")
            self.ship_log = "\u041a\u041e\u0414 \u0418\u0421\u041f\u041e\u041b\u041d\u0415\u041d: \u041a\u041e\u0421\u041c\u041e\u041b\u041e\u0414\u041a\u0410 \u041f\u041e\u0421\u0422\u0420\u041e\u0415\u041d\u0410! \u0414\u041e\u0411\u0420\u041e \u041f\u041e\u0416\u0410\u041b\u041e\u0412\u0410\u0422\u042c \u041d\u0410 \u0411\u041e\u0420\u0422!"; return
        if bp["id"] == "twin_gun":
            cur_g = self.ship_mods.get("gun_count", 2 if self.ship_mods.get("twin_gun") else 1)
            if cur_g >= 5:
                self.wb_msg = "\u041d\u0430 \u0441\u0443\u0431\u043c\u0430\u0440\u0438\u043d\u0435 \u0443\u0436\u0435 \u0443\u0441\u0442\u0430\u043d\u043e\u0432\u043b\u0435\u043d\u043e \u043c\u0430\u043a\u0441\u0438\u043c\u0443\u043c (5 \u0438\u0437 5 \u043f\u0443\u0448\u0435\u043a)!"; return
            self.ship_mods["gun_count"] = cur_g + 1
        elif bp["id"] == "dmg_up": self.ship_mods["dmg_bonus"] = self.ship_mods.get("dmg_bonus", 0) + 15
        elif bp["id"] == "hyper_tp": self.ship_mods["hyper_tp"] = True
        elif bp["id"] == "pkoaf": self.ship_mods["pkoaf"] = True
        self.wb_flash = 55
        self.wb_msg = f"\u0421\u0418\u041d\u0422\u0415\u0417 \u0417\u0410\u0412\u0415\u0420\u0428\u0401\u041d! \u0426\u0435\u043f\u043e\u0447\u043a\u0430 \xab{' '.join(slots)}\xbb \u0441\u043e\u0431\u0440\u0430\u043d\u0430! {bp['reward']}"
        self._sfx("levelup"); self._save_voyage_progress(True)

    def _do_clean_scrap(self):
        if not getattr(self, "scrap_storage", []):
            self.wb_msg = "\u041d\u0435\u0442 \u043c\u0435\u0442\u0430\u043b\u043b\u043e\u043b\u043e\u043c\u0430 \u0434\u043b\u044f \u043e\u0447\u0438\u0441\u0442\u043a\u0438! \u0421\u043e\u0431\u0435\u0440\u0438 \u043e\u0431\u043b\u043e\u043c\u043a\u0438 \u0432 \u043a\u043e\u0441\u043c\u043e\u0441\u0435."; return
        idx = min(self.wb_sel_idx, len(self.scrap_storage) - 1)
        scrap = self.scrap_storage.pop(idx)
        self.wb_sel_idx = max(0, idx - 1)
        zlvl = scrap.get("zone_lvl", 0)
        chance = 0.20 if zlvl == 2 else (0.35 if zlvl == 1 else 0.50)
        roll = random.random()
        if zlvl == 2 and roll < 0.02:
            scrap["is_scrap"] = False
            scrap["func"] = random.choice(["\u042f\u0434\u0440\u043e \u0410\u0431\u0441\u043e\u043b\u044e\u0442\u0430 (\u0412\u0441\u0435\u0441\u0438\u043b\u044c\u043d\u044b\u0439 \u043c\u043e\u0434\u0438\u0444\u0438\u043a\u0430\u0442\u043e\u0440)", "\u0421\u0438\u043d\u0433\u0443\u043b\u044f\u0440\u043d\u043e\u0441\u0442\u044c PEKAP (\u041c\u0433\u043d\u043e\u0432\u0435\u043d\u043d\u044b\u0439 \u0441\u0438\u043d\u0442\u0435\u0437)", "\u041a\u043e\u0434 \u0414\u0435\u043c\u0438\u0443\u0440\u0433\u0430 (x5 \u0423\u0440\u043e\u043d \u0438 \u0421\u043a\u043e\u0440\u043e\u0441\u0442\u044c)"])
            self.base_storage.append(scrap)
            self.collected_total += 1
            self.wb_flash = 85
            self.wb_msg = f"\u041b\u0415\u0413\u0415\u041d\u0414\u0410\u0420\u041d\u0410\u042f \u041d\u0410\u0425\u041e\u0414\u041a\u0410 \u0411\u0415\u0417\u0414\u041d\u042b (2%)!\
\u0412\u042b \u041d\u0410\u0428\u041b\u0418 \u0410\u0420\u0422\u0415\u0424\u0410\u041a\u0422: \xab{scrap['func']}\xbb! \u041f\u041e\u0417\u0414\u0420\u0410\u0412\u041b\u042f\u0415\u041c!"
            self._sfx("levelup")
            if self.collected_total >= self.quest_goal:
                self.sp += 1; self.quest_goal += 10
                self.ship_log = f"\u0417\u0410\u0414\u0410\u041d\u0418\u0415 \u0412\u042b\u041f\u041e\u041b\u041d\u0415\u041d\u041e! +1 \u041e\u0427\u041a\u041e \u041f\u0420\u041e\u041a\u0410\u0427\u041a\u0418 [U]!"
        elif roll < chance or (zlvl == 0 and any(m not in (set(self.voyage_words.values()) | {x["func"] for x in self.base_storage}) for m in ("\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442", "\u041a\u043e\u0441\u043c\u043e\u043b\u043e\u0434\u043a\u0430", "\u0412\u0438\u043d\u0442", "\u0420\u0435\u0430\u043a\u0442\u043e\u0440"))):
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
            art_name = random.choice(["\u041a\u0440\u0438\u0441\u0442\u0430\u043b\u043b \u042d\u0445\u0430", "\u0421\u0444\u0435\u0440\u0430 \u0418\u043c\u043f\u0443\u043b\u044c\u0441\u0430", "\u042f\u0434\u0440\u043e \u041f\u0443\u0441\u0442\u043e\u0442\u044b", "\u041e\u0441\u043a\u043e\u043b\u043e\u043a \u0420\u0430\u0437\u0443\u043c\u0430", "\u041c\u043e\u0434\u0443\u043b\u044c \u0411\u0435\u0437\u0434\u043d\u044b", "\u0410\u0440\u0442\u0435\u0444\u0430\u043a\u0442 \u0421\u0438\u043d\u0442\u0435\u0437\u0430"])
            self.wb_msg = f"\u0412\u042b \u041d\u0410\u0428\u041b\u0418 \u041d\u041e\u0412\u042b\u0419 \u0418\u041d\u041e\u0420\u041e\u0414\u041d\u042b\u0419 \u041e\u0411\u042a\u0415\u041a\u0422: \xab{art_name}\xbb!\
\u0421\u043a\u0440\u044b\u0442\u0430\u044f \u0441\u043f\u043e\u0441\u043e\u0431\u043d\u043e\u0441\u0442\u044c: [{scrap['func']}]. \u041f\u041e\u0417\u0414\u0420\u0410\u0412\u041b\u042f\u0415\u041c!"
            self._sfx("levelup")
            if self.collected_total >= self.quest_goal:
                self.sp += 1; self.quest_goal += 10
                self.ship_log = f"\u0417\u0410\u0414\u0410\u041d\u0418\u0415 \u0412\u042b\u041f\u041e\u041b\u041d\u0415\u041d\u041e! +1 \u041e\u0427\u041a\u041e \u041f\u0420\u041e\u041a\u0410\u0427\u041a\u0418 [U]!"
        else:
            self.wb_flash = 0
            self.wb_msg = "\u041e\u0427\u0418\u0421\u0422\u041a\u0410 \u0417\u0410\u0412\u0415\u0420\u0428\u0415\u041d\u0410: \u0432\u043d\u0443\u0442\u0440\u0438 \u043e\u043a\u0430\u0437\u0430\u043b\u0441\u044f \u0442\u043e\u043b\u044c\u043a\u043e \u043f\u0443\u0441\u0442\u043e\u0439 \u043a\u043e\u0441\u043c\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u0445\u043b\u0430\u043c."
            self._sfx("melt")
        self._save_voyage_progress(False)

    def _do_in_game_absorb(self):
        if not self.wb_my_word or not self.base_storage:
            self.wb_msg = "\u0412\u044b\u0431\u0435\u0440\u0438 \u0441\u043b\u043e\u0432\u043e [A/D] \u0438 \u043a\u0440\u0438\u0441\u0442\u0430\u043b\u043b [W/S]!"; return
        if self.wb_my_word in self.voyage_words:
            self.wb_msg = f"\xab{self.wb_my_word}\xbb \u0443\u0436\u0435 \u0437\u0430\u0440\u044f\u0436\u0435\u043d\u043e \u2014 \u043d\u0430\u0436\u043c\u0438 [X], \u0447\u0442\u043e\u0431\u044b \u0441\u043d\u0430\u0447\u0430\u043b\u0430 \u0440\u0430\u0441\u043f\u043b\u0430\u0432\u0438\u0442\u044c!"; return
        idx = min(self.wb_sel_idx, len(self.base_storage) - 1)
        stolen = self.base_storage.pop(idx)
        self.wb_sel_idx = max(0, idx - 1)
        self.voyage_words[self.wb_my_word] = stolen["func"]
        self._sfx("absorb"); self._save_voyage_progress(True)
        self.wb_msg = f"\u0413\u041e\u0422\u041e\u0412\u041e: \xab{self.wb_my_word}\xbb = [{stolen['func']}]"

    def _do_recycle_10_to_sp(self):
        if len(self.base_storage) < 10:
            self.wb_msg = f"\u0414\u043b\u044f \u043f\u0435\u0440\u0435\u043f\u043b\u0430\u0432\u043a\u0438 \u0432 \u041e\u0447\u043a\u043e \u041f\u0440\u043e\u043a\u0430\u0447\u043a\u0438 \u043d\u0443\u0436\u043d\u043e 10 \u043a\u0440\u0438\u0441\u0442\u0430\u043b\u043b\u043e\u0432 \u043d\u0430 \u0441\u043a\u043b\u0430\u0434\u0435 (\u0441\u0435\u0439\u0447\u0430\u0441: {len(self.base_storage)}/10)!"; return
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
        self.wb_msg = f"\u041f\u0415\u0420\u0415\u041f\u041b\u0410\u0412\u041a\u0410 \u0417\u0410\u0412\u0415\u0420\u0428\u0415\u041d\u0410! 10 \u043a\u0440\u0438\u0441\u0442\u0430\u043b\u043b\u043e\u0432-\u0434\u0443\u0431\u043b\u0438\u043a\u0430\u0442\u043e\u0432 \u043f\u0435\u0440\u0435\u043f\u043b\u0430\u0432\u043b\u0435\u043d\u044b \u0432 +1 \u041e\u0427\u041a\u041e \u041f\u0420\u041e\u041a\u0410\u0427\u041a\u0418 (SP: {self.sp})!"
        self._sfx("levelup"); self._save_voyage_progress(True)

    def _do_in_game_melt(self):
        if not self.wb_my_word or self.wb_my_word not in self.voyage_words:
            self.wb_msg = "\u0421\u043b\u043e\u0432\u043e \u0447\u0438\u0441\u0442\u043e\u0435 \u2014 \u043d\u0435\u0447\u0435\u0433\u043e \u0440\u0430\u0441\u043f\u043b\u0430\u0432\u043b\u044f\u0442\u044c!"; return
        fn = self.voyage_words.pop(self.wb_my_word)
        self.base_storage.append({"func": fn, "tmpl": f"{{word}} = {fn}", "rare": False})
        self._sfx("melt"); self._save_voyage_progress(True)
        self.wb_msg = f"\u0420\u0410\u0421\u041f\u041b\u0410\u0412\u041b\u0415\u041d\u041e: [{fn}] \u0432\u043e\u0437\u0432\u0440\u0430\u0449\u0435\u043d\u043e \u0432 \u043a\u0440\u0438\u0441\u0442\u0430\u043b\u043b!"

    def _change_my_nick(self):
        nm, ok = QInputDialog.getText(self, "\u041f\u043e\u0437\u044b\u0432\u043d\u043e\u0439 \u0438\u0433\u0440\u043e\u043a\u0430", "\u0412\u043f\u0438\u0448\u0438 \u0441\u0432\u043e\u0451 \u0438\u043c\u044f (\u0447\u0442\u043e\u0431\u044b \u043d\u0435 \u043f\u0443\u0442\u0430\u0442\u044c \u0438\u0433\u0440\u043e\u043a\u043e\u0432):", text=getattr(self, "my_nick", "\u0413\u043e\u0441\u043f\u043e\u0434\u0438\u043d \u0410\u043d\u0443\u043d\u0430\u043a"))
        if ok and nm.strip():
            self.my_nick = nm.strip()[:22]
            self.ship_log = f"\u0422\u0432\u043e\u0439 \u043f\u043e\u0437\u044b\u0432\u043d\u043e\u0439: {self.my_nick}"
            self._sfx("click")

    def _join_coop_lobby(self):
        nm, ok0 = QInputDialog.getText(self, "\u0422\u0432\u043e\u0439 \u043f\u043e\u0437\u044b\u0432\u043d\u043e\u0439", "\u0412\u043f\u0438\u0448\u0438 \u0441\u0432\u043e\u0451 \u0438\u043c\u044f:", text=getattr(self, "my_nick", "\u041d\u0430\u043f\u0430\u0440\u043d\u0438\u043a"))
        if ok0 and nm.strip(): self.my_nick = nm.strip()[:22]
        url, ok1 = QInputDialog.getText(self, "\u041f\u0440\u0438\u0441\u043e\u0435\u0434\u0438\u043d\u0438\u0442\u044c\u0441\u044f \u043a \u043b\u043e\u0431\u0431\u0438", "\u0412\u0441\u0442\u0430\u0432\u044c \u0441\u0441\u044b\u043b\u043a\u0443 \u0434\u0440\u0443\u0433\u0430 (https://...trycloudflare.com):")
        if not ok1 or not url.strip(): return
        pwd, ok2 = QInputDialog.getText(self, "\u041f\u0430\u0440\u043e\u043b\u044c \u043b\u043e\u0431\u0431\u0438", "\u0412\u0432\u0435\u0434\u0438 \u043f\u0430\u0440\u043e\u043b\u044c \u043b\u043e\u0431\u0431\u0438 \u0434\u0440\u0443\u0433\u0430:", QLineEdit.Password)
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
                    self.ship_log = f"\u041f\u041e\u0414\u041a\u041b\u042e\u0427\u0415\u041d\u041e \u041a \u041b\u041e\u0411\u0411\u0418 \u0414\u0420\u0423\u0413\u0410: {u}"
                else:
                    self.ship_log = "\u041d\u0435\u0432\u0435\u0440\u043d\u044b\u0439 \u043f\u0430\u0440\u043e\u043b\u044c \u043b\u043e\u0431\u0431\u0438!"
        except Exception as ex:
            self.ship_log = f"\u041e\u0448\u0438\u0431\u043a\u0430 \u043f\u043e\u0434\u043a\u043b\u044e\u0447\u0435\u043d\u0438\u044f: {ex}"

    def _host_coop_lobby(self):
        import threading, urllib.request, subprocess, re, sys
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import pekap_coop_server
        if not getattr(self, "_srv_started", False):
            try:
                pekap_coop_server.start_bg_server(8765)
                self._srv_started = True
            except Exception as ex_s:
                self.ship_log = f"\u041f\u043e\u0440\u0442 8765: {ex_s}"

        self.phase = "menu"
        self.coop_guest = {"connected": False, "name": "\u041d\u0430\u043f\u0430\u0440\u043d\u0438\u043a"}
        pekap_coop_server.GUEST_STATE["connected"] = False
        self._sync_coop_step()
        dlg = QDialog(self)
        dlg.setWindowTitle("PEKAP \u2014 \u041d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0430 \u043b\u043e\u0431\u0431\u0438 \u0438 \u043e\u0436\u0438\u0434\u0430\u043d\u0438\u0435 \u043d\u0430\u043f\u0430\u0440\u043d\u0438\u043a\u0430")
        dlg.setFixedSize(660, 390)
        dlg.setStyleSheet("QWidget{background:#050505;color:#fff;font-family:Consolas,monospace;font-size:13px}QLineEdit{background:#000;color:#fff;border:1px solid #fff;padding:7px}QPushButton{background:#fff;color:#000;font-weight:bold;padding:8px 12px}")
        lay = QVBoxLayout(dlg)
        lay.addWidget(QLabel("\u041f\u0410\u0420\u0410\u041c\u0415\u0422\u0420\u042b \u0421\u0415\u0422\u0415\u0412\u041e\u0413\u041e \u041b\u041e\u0411\u0411\u0418 (\u041b\u043e\u043a\u0430\u043b\u044c\u043d\u044b\u0439 \u0441\u0435\u0440\u0432\u0435\u0440 8765 \u0417\u0410\u041f\u0423\u0429\u0415\u041d):"))
        r1 = QHBoxLayout(); r1.addWidget(QLabel("\u0422\u0432\u043e\u0439 \u043f\u043e\u0437\u044b\u0432\u043d\u043e\u0439:")); nick_e = QLineEdit(getattr(self, "my_nick", "\u0412\u0438\u043a\u0442\u043e\u0440-_-BesSi")); r1.addWidget(nick_e); lay.addLayout(r1)
        r2 = QHBoxLayout(); r2.addWidget(QLabel("\u041f\u0430\u0440\u043e\u043b\u044c \u043b\u043e\u0431\u0431\u0438:")); pwd_e = QLineEdit("2222"); r2.addWidget(pwd_e); lay.addLayout(r2)
        url_e = QLineEdit(getattr(self, "coop_url", "")); url_e.setReadOnly(True); url_e.setPlaceholderText("\u041d\u0430\u0436\u043c\u0438 \u043a\u043d\u043e\u043f\u043a\u0443 1 \u043d\u0438\u0436\u0435, \u0447\u0442\u043e\u0431\u044b \u043f\u043e\u043b\u0443\u0447\u0438\u0442\u044c \u043f\u0443\u0431\u043b\u0438\u0447\u043d\u0443\u044e \u0441\u0441\u044b\u043b\u043a\u0443 \u0434\u043b\u044f \u0434\u0440\u0443\u0433\u0430...")
        lay.addWidget(QLabel("\u041f\u0443\u0431\u043b\u0438\u0447\u043d\u0430\u044f \u0441\u0441\u044b\u043b\u043a\u0430 \u0434\u043b\u044f \u0434\u0440\u0443\u0433\u0430 (\u043f\u0430\u0440\u043e\u043b\u044c \u043b\u043e\u0431\u0431\u0438: 2222):"))
        lay.addWidget(url_e)
        self._lobby_status = "\u0421\u0442\u0430\u0442\u0443\u0441: \u0441\u0435\u0440\u0432\u0435\u0440 8765 \u0430\u043a\u0442\u0438\u0432\u0435\u043d! \u041d\u0430\u0436\u043c\u0438 \xab1. \u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0441\u0441\u044b\u043b\u043a\u0443 \u0434\u043b\u044f \u0434\u0440\u0443\u0433\u0430\xbb"
        st_lbl = QLabel(self._lobby_status)
        st_lbl.setWordWrap(True)
        lay.addWidget(st_lbl)
        row_b1 = QHBoxLayout()
        b_run = QPushButton("1. \u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0441\u0441\u044b\u043b\u043a\u0443 \u0434\u043b\u044f \u0434\u0440\u0443\u0433\u0430")
        b_copy = QPushButton("2. \u0421\u043a\u043e\u043f\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u0441\u0441\u044b\u043b\u043a\u0443")
        row_b1.addWidget(b_run); row_b1.addWidget(b_copy)
        row_b2 = QHBoxLayout()
        b_test_br = QPushButton("3. \u0422\u0435\u0441\u0442 (\u043e\u0442\u043a\u0440\u044b\u0442\u044c \u043e\u043a\u043d\u043e \u0434\u0440\u0443\u0433\u0430)")
        b_go_new = QPushButton("4. \u041d\u0410\u0427\u0410\u0422\u042c \u0421 \u041d\u0410\u0427\u0410\u041b\u0410 (\u041f\u0420\u041e\u041b\u041e\u0413)")
        b_go_cont = QPushButton("5. \u041f\u0420\u041e\u0414\u041e\u041b\u0416\u0418\u0422\u042c \u0421\u041b\u041e\u0422 #1")
        row_b2.addWidget(b_test_br); row_b2.addWidget(b_go_new); row_b2.addWidget(b_go_cont)
        lay.addLayout(row_b1); lay.addLayout(row_b2)

        def start_srv():
            self.my_nick = nick_e.text().strip() or "\u0412\u0438\u043a\u0442\u043e\u0440-_-BesSi"
            pw = pwd_e.text().strip() or "2222"
            pekap_coop_server.ROOM_PASS = pw
            self.coop_url = "http://26.51.215.167:8765"
            url_e.setText(self.coop_url)
            QApplication.clipboard().setText(self.coop_url)
            self._lobby_status = "\u0413\u041e\u0422\u041e\u0412\u041e! \u0421\u0441\u044b\u043b\u043a\u0430 Radmin VPN \u0441\u043a\u043e\u043f\u0438\u0440\u043e\u0432\u0430\u043d\u0430 \u0432 \u0431\u0443\u0444\u0435\u0440! \u041f\u0430\u0440\u043e\u043b\u044c: " + pw + " \u2014 \u041e\u0436\u0438\u0434\u0430\u043d\u0438\u0435 \u0434\u0440\u0443\u0433\u0430..."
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
                g_nm = self.coop_guest.get("name", "\u041d\u0430\u043f\u0430\u0440\u043d\u0438\u043a")
                if not getattr(dlg, "_g_notified", False):
                    dlg._g_notified = True
                    self._sfx("levelup")
                self._lobby_status = f"\u041f\u041e\u0414\u041a\u041b\u042e\u0427\u0401\u041d \u041d\u0410\u041f\u0410\u0420\u041d\u0418\u041a: \xab{g_nm}\xbb  |  \u041b\u043e\u0431\u0431\u0438: {self.my_nick} + {g_nm}"
                st_lbl.setText(self._lobby_status)
        poll_t.timeout.connect(check_net)
        poll_t.start(350)

        b_run.clicked.connect(start_srv)
        b_copy.clicked.connect(lambda: (QApplication.clipboard().setText(url_e.text()), setattr(self, "_lobby_status", "\u0421\u0441\u044b\u043b\u043a\u0430 \u0441\u043a\u043e\u043f\u0438\u0440\u043e\u0432\u0430\u043d\u0430 \u0432 \u0431\u0443\u0444\u0435\u0440 \u043e\u0431\u043c\u0435\u043d\u0430!")) if url_e.text() else None)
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
                    "nick": getattr(self, "my_nick", "\u041d\u0430\u043f\u0430\u0440\u043d\u0438\u043a")
                }
                req = urllib.request.Request(self.coop_join_url + "/api/sync", data=json.dumps(payload, ensure_ascii=False).encode("utf-8"), headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=0.2) as resp:
                    res = json.loads(resp.read().decode("utf-8"))
                    h = res.get("host", {})
                    if h:
                        if h.get("phase") in ("prologue", "voyage"): self.phase = h["phase"]
                        self.coop_guest = {
                            "connected": True, "name": h.get("host_name", "\u0425\u043e\u0441\u0442"),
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
                    "host_name": getattr(self, "my_nick", "\u0412\u0438\u043a\u0442\u043e\u0440-_-BesSi"),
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
                    self.ship_log = "\u041d\u0430\u043f\u0430\u0440\u043d\u0438\u043a \u0441\u0434\u0430\u043b \u043c\u0443\u0441\u043e\u0440 \u043d\u0430 \u041f\u043e\u043b\u0435\u0432\u043e\u0439 \u0412\u0435\u0440\u0441\u0442\u0430\u043a!"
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
                                self.ship_log = f"\u041d\u0430\u043f\u0430\u0440\u043d\u0438\u043a \u043f\u043e\u0434\u043e\u0431\u0440\u0430\u043b \u0447\u0435\u0440\u0442\u0451\u0436: {item_n['bp']['name']}!"
                            else:
                                item_n["is_scrap"] = True
                                self.cargo.append(item_n)
                                self.ship_log = f"\u041d\u0430\u043f\u0430\u0440\u043d\u0438\u043a \u043f\u043e\u0434\u043e\u0431\u0440\u0430\u043b \u043c\u0443\u0441\u043e\u0440 \u0432 \u043e\u0431\u0449\u0438\u0439 \u0438\u043d\u0432\u0435\u043d\u0442\u0430\u0440\u044c ({len(self.cargo)})!"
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
                self.ship_log = "\u0411\u0435\u043b\u0430\u044f \u0434\u044b\u0440\u0430 \u0434\u0430\u0440\u0443\u0435\u0442 \u043a\u0438\u0441\u043b\u043e\u0440\u043e\u0434! \u0421\u043e\u0431\u0435\u0440\u0438 5 \u043c\u043e\u0434\u0443\u043b\u0435\u0439 [E], \u0447\u0442\u043e\u0431\u044b \u043f\u043e\u0441\u0442\u0440\u043e\u0438\u0442\u044c \u043a\u043e\u0441\u043c\u043e\u043b\u043e\u0434\u043a\u0443!"
            self.update(); return
        if self.phase == "prologue":
            self._sync_coop_step()
            if not getattr(self, "pro_debris", []):
                import math
                rng_r = random.Random()
                for idx_r in range(8):
                    ang_r = rng_r.uniform(0, 6.283)
                    dist_r = rng_r.uniform(290.0, 560.0)
                    pts_r = [(self.math.cos(6.283/7*v)*rng_r.uniform(14, 24), self.math.sin(6.283/7*v)*rng_r.uniform(14, 24)) for v in range(7)]
                    self.pro_debris.append({"x": dist_r*math.cos(ang_r), "y": dist_r*math.sin(ang_r), "func": "\u0412\u0438\u043d\u0442", "tmpl": "{word} = \u043c\u0430\u0440\u0448\u0435\u0432\u044b\u0439 \u0434\u0432\u0438\u0433\u0430\u0442\u0435\u043b\u044c \u0438 \u0432\u0438\u043d\u0442", "zone_lvl": 0, "is_scrap": True, "pts": pts_r, "rot": rng_r.uniform(0, 360), "rot_spd": 0.5})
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
                    self.o2 = 100.0; self.ship_log = "\u041a\u0438\u0441\u043b\u043e\u0440\u043e\u0434 \u043a\u043e\u043d\u0447\u0438\u043b\u0441\u044f \u2014 \u0411\u0435\u043b\u0430\u044f \u0434\u044b\u0440\u0430 \u043f\u0440\u0438\u0442\u044f\u043d\u0443\u043b\u0430 \u0442\u0435\u0431\u044f \u043e\u0431\u0440\u0430\u0442\u043d\u043e \u0432 \u043a\u0443\u043f\u043e\u043b!"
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
                self.o2 = self._max_o2(); self.ship_log = f"\u041a\u0418\u0421\u041b\u041e\u0420\u041e\u0414 \u0418\u0421\u0427\u0415\u0420\u041f\u0410\u041d \u2014 \u0411\u0423\u041a\u0421\u0418\u0420\u041e\u0412\u041a\u0410 \u041d\u0410 {nb['name']}!"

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

        # \u0421\u0442\u043e\u043b\u043a\u043d\u043e\u0432\u0435\u043d\u0438\u044f \u0441\u043e \u0441\u0442\u0435\u043d\u0430\u043c\u0438 \u043b\u0430\u0431\u0438\u0440\u0438\u043d\u0442\u0430 \u0432 \u0441\u0435\u043a\u0442\u043e\u0440\u0435 \u041f\u0435\u0449\u0435\u0440 (18 000 .. 36 000 \u043c)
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
                    self.ship_log = f"\u0423\u0414\u0410\u0420 \u041e \u0421\u041a\u0410\u041b\u0423 \u041f\u0415\u0429\u0415\u0420\u042b! \u0412\u043a\u043b\u044e\u0447\u0438 \u0444\u043e\u043d\u0430\u0440\u0438\u043a [L]! \u041a\u043e\u0440\u043f\u0443\u0441: {int(self.hull_hp)}%"
                    if self.hull_hp <= 0.0:
                        self.sx, self.sy, self.sz = nb["x"], nb["y"], 0.0; self.vx = self.vy = self.vz = 0.0
                        self.hull_hp = 100.0; self.ship_log = f"\u041a\u041e\u0420\u041f\u0423\u0421 \u041f\u0420\u041e\u0411\u0418\u0422 \u2014 \u0410\u0412\u0410\u0420\u0418\u0419\u041d\u042b\u0419 \u0420\u0415\u041c\u041e\u041d\u0422 \u041d\u0410 {nb['name']}!"
                    break

        # \u041c\u0451\u0440\u0442\u0432\u0430\u044f \u0417\u043e\u043d\u0430 (> 72 000 \u043c): \u0430\u0442\u0430\u043a\u0430 \u041b\u0435\u0432\u0438\u0430\u0444\u0430\u043d\u0430
        if d0 >= 72000.0:
            if not self.leviathan["active"]:
                self.leviathan = {"active": True, "x": self.sx + self.facing * 560.0, "y": self.sy - 80.0, "hp": 140}
                self._sfx("gate")
                self.ship_log = "\u0412\u041d\u0418\u041c\u0410\u041d\u0418\u0415: \u041c\u0401\u0420\u0422\u0412\u0410\u042f \u0417\u041e\u041d\u0410! \u0418\u0417 \u0422\u0415\u041c\u041d\u041e\u0422\u042b \u0412\u042b\u041f\u041b\u042b\u0412\u0410\u0415\u0422 \u0422\u0412\u0410\u0420\u042c!"
            lx, ly = self.leviathan["x"], self.leviathan["y"]
            ang_l = __import__("math").atan2(self.sy - ly, self.sx - lx)
            self.leviathan["x"] += __import__("math").cos(ang_l) * 5.2
            self.leviathan["y"] += __import__("math").sin(ang_l) * 5.2
            if ((self.sx - self.leviathan["x"])**2 + (self.sy - self.leviathan["y"])**2)**0.5 < 145.0:
                self.leviathan["active"] = False
                self.sx, self.sy, self.sz = 63000.0, 0.0, 0.0; self.vx = self.vy = self.vz = 0.0
                self.hull_hp = 100.0; self._sfx("melt")
                self.ship_log = "\u0422\u0412\u0410\u0420\u042c \u0421\u041e\u0416\u0420\u0410\u041b\u0410 \u0421\u0423\u0411\u041c\u0410\u0420\u0418\u041d\u0423 \u0412 \u041c\u0401\u0420\u0422\u0412\u041e\u0419 \u0417\u041e\u041d\u0415! \u0412\u041e\u0417\u0412\u0420\u0410\u0422 \u041d\u0410 \u0421\u0422\u0410\u041d\u0426\u0418\u042e \u0411\u0415\u0417\u0414\u041d\u042b!"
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
                    self.ship_log = "\u0422\u0412\u0410\u0420\u042c \u041c\u0401\u0420\u0422\u0412\u041e\u0419 \u0417\u041e\u041d\u042b \u041f\u041e\u0412\u0415\u0420\u0416\u0415\u041d\u0410! \u041f\u041e\u041b\u0423\u0427\u0415\u041d\u041e +2 \u041e\u0427\u041a\u0410 \u041f\u0420\u041e\u041a\u0410\u0427\u041a\u0418 [U]!"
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
                            self.ship_log = f"\u041d\u0410\u0419\u0414\u0415\u041d \u0427\u0415\u0420\u0422\u0401\u0416: {bp['name']}! \u041e\u0442\u043a\u0440\u043e\u0439 [B] \u0438\u043b\u0438 \u0412\u0435\u0440\u0441\u0442\u0430\u043a [F]!"
                            self._save_voyage_progress(False)
                        else:
                            wn["is_scrap"] = True
                            self.cargo.append(wn)
                            self._save_voyage_progress(False)
                            self._sfx("absorb")
                            self.ship_log = "\u0412 \u0448\u043b\u044e\u0437 \u0437\u0430\u0442\u044f\u043d\u0443\u0442 \u043a\u0443\u0441\u043e\u043a \u043c\u0435\u0442\u0430\u043b\u043b\u043e\u043b\u043e\u043c\u0430! \u041e\u0442\u0432\u0435\u0437\u0438 \u043d\u0430 \u0431\u043b\u0438\u0436\u0430\u0439\u0448\u0443\u044e \u0411\u0430\u0437\u0443 [F]."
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
            p.drawText(QRectF(220, 92, 640, 34), Qt.AlignCenter, "PEKAP \u2014 \u041a\u041e\u0421\u041c\u0418\u0427\u0415\u0421\u041a\u0410\u042f \u042d\u041a\u0421\u041f\u0415\u0414\u0418\u0426\u0418\u042f")
            p.drawText(QRectF(220, 124, 640, 24), Qt.AlignCenter, "\u0427\u0451\u0440\u043d\u043e-\u0431\u0435\u043b\u0430\u044f \u0432\u0441\u0435\u043b\u0435\u043d\u043d\u0430\u044f \u2022 \u041a\u043e\u043e\u043f\u0435\u0440\u0430\u0442\u0438\u0432 [\u041f\u0430\u0440\u043e\u043b\u044c: 2222] \u2022 \u0411\u0435\u0437\u0434\u043d\u0430")
            p.drawRect(340, 158, 400, 36)
            p.drawText(QRectF(340, 158, 400, 36), Qt.AlignCenter, f"\u0422\u0412\u041e\u0419 \u041f\u041e\u0417\u042b\u0412\u041d\u041e\u0419: \xab{getattr(self, 'my_nick', '\u0412\u0438\u043a\u0442\u043e\u0440-_-BesSi')}\xbb  [N / \u041a\u041b\u0418\u041a]")
            opts = [
                "1. \u041f\u0420\u041e\u0414\u041e\u041b\u0416\u0418\u0422\u042c \u0418\u0413\u0420\u0423 (\u0417\u0410\u0413\u0420\u0423\u0417\u0418\u0422\u042c \u0421\u041b\u041e\u0422)",
                "2. \u041d\u041e\u0412\u0410\u042f \u0418\u0413\u0420\u0410 (\u041a\u0410\u0422-\u0421\u0426\u0415\u041d\u0410 \u0418 \u041f\u0420\u041e\u041b\u041e\u0413)",
                "3. \u0421\u041e\u0425\u0420\u0410\u041d\u0418\u0422\u042c \u0422\u0415\u041a\u0423\u0429\u0423\u042e \u0418\u0413\u0420\u0423 \u0412 \u0421\u041b\u041e\u0422",
                "4. \u0421\u041e\u0417\u0414\u0410\u0422\u042c \u041b\u041e\u0411\u0411\u0418 \u0418 \u0421\u0421\u042b\u041b\u041a\u0423 \u0414\u0420\u0423\u0413\u0423 [2222]",
                "5. \u041f\u0420\u0418\u0421\u041e\u0415\u0414\u0418\u041d\u0418\u0422\u042c\u0421\u042f \u041a \u041b\u041e\u0411\u0411\u0418 \u041f\u041e \u0421\u0421\u042b\u041b\u041a\u0415"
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
                p.drawText(QRectF(255, 495, 570, 42), Qt.AlignCenter, f"\u0421\u0421\u042b\u041b\u041a\u0410 \u0414\u041b\u042f \u0414\u0420\u0423\u0413\u0410: {self.coop_url}  |  \u041f\u0410\u0420\u041e\u041b\u042c: 2222")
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
                slot_info = f"\u0421\u041b\u041e\u0422 #1 [\u0421\u041e\u0425\u0420\u0410\u041d\u0401\u041d]  |  \u0420\u0435\u0436\u0438\u043c: {'\u041f\u0420\u041e\u041b\u041e\u0413' if self.saved_phase == 'prologue' else f'\u0421\u0415\u041a\u0422\u041e\u0420 {z_cur}'}  |  \u041a\u043e\u0440\u043f\u0443\u0441: {int(self.hull_hp)}%{nl}\u0421\u043b\u043e\u0432: {len(self.voyage_words)}  |  \u0410\u0440\u0442\u0435\u0444\u0430\u043a\u0442\u043e\u0432: {self.collected_total}  |  \u0427\u0435\u0440\u0442\u0435\u0436\u0435\u0439: {len(self.blueprints)}  |  \u041f\u0443\u0448\u0435\u043a: {g_cnt}/5  |  SP: {self.sp}"
            else:
                slot_info = "\u0421\u041b\u041e\u0422 #1 [\u041f\u0423\u0421\u0422\u041e]  \u2014  \u041d\u0430\u0436\u043c\u0438 \xab3. \u0421\u041e\u0425\u0420\u0410\u041d\u0418\u0422\u042c \u0422\u0415\u041a\u0423\u0429\u0423\u042e \u0418\u0413\u0420\u0423 \u0412 \u0421\u041b\u041e\u0422\xbb, \u0447\u0442\u043e\u0431\u044b \u0437\u0430\u043f\u0438\u0441\u0430\u0442\u044c \u043f\u0440\u043e\u0433\u0440\u0435\u0441\u0441"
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
                p.drawText(QRectF(140, 90, 800, 40), Qt.AlignCenter, "\u0422\u0420\u0415\u0412\u041e\u0413\u0410! \u0410\u0412\u0410\u0420\u0418\u042f \u0420\u0415\u0410\u041a\u0422\u041e\u0420\u0410 \u0420\u0410\u041a\u0415\u0422\u042b \u0412 \u0413\u041b\u0423\u0411\u041e\u041a\u041e\u041c \u041a\u041e\u0421\u041c\u041e\u0421\u0415...")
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
                    p.drawText(QRectF(ax_c2 - 70, cy2 - 48, 140, 20), Qt.AlignCenter, self.coop_guest.get("name", "\u041d\u0430\u043f\u0430\u0440\u043d\u0438\u043a"))
                p.setPen(QPen(QColor("#ffffff"), 1))
                p.drawText(QRectF(ax_c - 70, cy - 48, 140, 20), Qt.AlignCenter, getattr(self, "my_nick", "\u0412\u0438\u043a\u0442\u043e\u0440-_-BesSi"))
                p.drawText(QRectF(120, 90, 840, 50), Qt.AlignCenter, "\u0412\u0410\u0421 \u0412\u042b\u0411\u0420\u041e\u0421\u0418\u041b\u041e \u0412 \u0412\u0410\u041a\u0423\u0423\u041c... \u041d\u041e \u0411\u0415\u041b\u0410\u042f \u0414\u042b\u0420\u0410 \u0414\u0410\u0420\u041e\u0412\u0410\u041b\u0410 \u0412\u0410\u041c \u041a\u0423\u041f\u041e\u041b \u041a\u0418\u0421\u041b\u041e\u0420\u041e\u0414\u0410!")
            p.setPen(QPen(QColor("#ffffff"), 1))
            p.drawText(QRectF(240, 640, 600, 30), Qt.AlignCenter, "[\u041f\u0420\u041e\u0411\u0415\u041b / ENTER] \u2014 \u041f\u0420\u041e\u041f\u0423\u0421\u0422\u0418\u0422\u042c \u041a\u0410\u0422-\u0421\u0426\u0415\u041d\u0423")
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
            p.drawEllipse(QPointF(wx, wy), 46 + self.math.sin(anim * 3) * 4, 46 + self.math.sin(anim * 3) * 4)
            p.setPen(QPen(QColor("#ffffff"), 1))
            p.drawText(QRectF(wx - 130, wy + 55, 260, 26), Qt.AlignCenter, "\u0411\u0415\u041b\u0410\u042f \u0414\u042b\u0420\u0410 (\u041a\u0423\u041f\u041e\u041b O2)")
            wx_p, wy_p = getattr(self, "pro_wb_pos", (165.0, -95.0))
            swx, swy = cx + (wx_p - self.astro_x), cy + (wy_p - self.astro_y) + self.math.sin(anim * 1.4) * 3.0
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
            p.drawText(QRectF(-40, 18, 80, 18), Qt.AlignCenter, "\u0412\u0415\u0420\u0421\u0422\u0410\u041a [F]")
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
                gy_p = cy + (self._gy_vis - self.astro_y) + self.math.sin(anim * 1.7 + 1.0) * 3.0
                g_sw = self.math.sin(anim * 2.2) * 5.0
                p.save(); p.translate(gx_p, gy_p); p.scale(self.coop_guest.get("facing", 1), 1.0)
                if self.coop_guest.get("thrust"):
                    jl_g = 16.0 + self.math.sin(anim * 14.0) * 6.0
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
                p.drawText(QRectF(gx_p - 85, gy_p - 52, 170, 20), Qt.AlignCenter, self.coop_guest.get("name", "\u041d\u0430\u043f\u0430\u0440\u043d\u0438\u043a"))
            # \u0420\u0435\u0430\u043b\u0438\u0441\u0442\u0438\u0447\u043d\u044b\u0439 \u0430\u043d\u0438\u043c\u0438\u0440\u043e\u0432\u0430\u043d\u043d\u044b\u0439 \u043a\u043e\u0441\u043c\u043e\u043d\u0430\u0432\u0442 \u0441 \u0440\u0435\u0430\u043a\u0442\u0438\u0432\u043d\u044b\u043c \u0440\u0430\u043d\u0446\u0435\u043c \u0438 \u043f\u043b\u0430\u0437\u043c\u043e\u0439
            spd_a = self.math.hypot(self.astro_vx, self.astro_vy)
            tilt = max(-26.0, min(26.0, self.astro_vx * 4.2))
            limb_sw = self.math.sin(anim * (3.2 if spd_a > 0.6 else 1.3)) * (7.0 if spd_a > 0.6 else 2.5)
            float_y = self.math.sin(anim * 1.5) * 3.0
            p.save(); p.translate(cx, cy + float_y); p.rotate(tilt); p.scale(self.facing, 1.0)
            if spd_a > 0.45:
                jet_len = 16.0 + self.math.sin(anim * 14.0) * 6.0 + spd_a * 2.5
                p.setPen(QPen(QColor("#ffffff"), 1.6)); p.setBrush(QColor(255, 255, 255, 190))
                p.drawPolygon([QPointF(-15, -4), QPointF(-15 - jet_len, -10), QPointF(-15 - jet_len * 0.7, 0), QPointF(-15 - jet_len, 10), QPointF(-15, 6)])
            p.setPen(QPen(QColor("#ffffff"), 2.0)); p.setBrush(QColor("#080808"))
            # \u0420\u0435\u0430\u043a\u0442\u0438\u0432\u043d\u044b\u0439 \u0440\u0430\u043d\u0435\u0446 \u0441 \u0441\u043e\u043f\u043b\u0430\u043c\u0438
            p.drawRoundedRect(QRectF(-16, -13, 9, 25), 2, 2)
            p.drawLine(-16, -5, -7, -5); p.drawLine(-16, 4, -7, 4)
            # \u041d\u043e\u0433\u0438 \u0432 \u043d\u0435\u0432\u0435\u0441\u043e\u043c\u043e\u0441\u0442\u0438 (\u0431\u0435\u0434\u0440\u043e + \u0433\u043e\u043b\u0435\u043d\u044c + \u0431\u043e\u0442\u0438\u043d\u043e\u043a)
            p.drawLine(QPointF(-2, 13), QPointF(-6 - limb_sw * 0.5, 24))
            p.drawLine(QPointF(-6 - limb_sw * 0.5, 24), QPointF(-9 - limb_sw * 0.8, 34))
            p.drawLine(QPointF(4, 13), QPointF(6 + limb_sw * 0.6, 23))
            p.drawLine(QPointF(6 + limb_sw * 0.6, 23), QPointF(4 + limb_sw * 0.9, 34))
            # \u0422\u043e\u0440\u0441 \u0441\u043a\u0430\u0444\u0430\u043d\u0434\u0440\u0430 \u0438 \u043d\u0430\u0433\u0440\u0443\u0434\u043d\u044b\u0439 \u0431\u043b\u043e\u043a
            p.drawRoundedRect(QRectF(-7, -12, 16, 26), 4, 4)
            p.drawRect(QRectF(-1, -7, 7, 9))
            p.drawLine(-7, 6, 9, 6)
            # \u0420\u0443\u043a\u0438 (\u043f\u043b\u0435\u0447\u043e + \u043f\u0440\u0435\u0434\u043f\u043b\u0435\u0447\u044c\u0435)
            p.drawLine(QPointF(2, -8), QPointF(10 + limb_sw * 0.4, 1))
            p.drawLine(QPointF(10 + limb_sw * 0.4, 1), QPointF(16 + limb_sw * 0.5, -4))
            # \u0413\u0435\u0440\u043c\u043e\u0448\u043b\u0435\u043c \u0441 \u043f\u0430\u043d\u043e\u0440\u0430\u043c\u043d\u044b\u043c \u0432\u0438\u0437\u043e\u0440\u043e\u043c \u0438 \u0431\u043b\u0438\u043a\u043e\u043c
            p.drawEllipse(QPointF(1, -21), 10, 10)
            p.setBrush(QColor("#ffffff"))
            p.drawEllipse(QPointF(5, -21), 5, 6)
            p.setPen(QPen(QColor("#000000"), 1.3))
            p.drawLine(QPointF(6, -24), QPointF(8, -20))
            p.restore()
            p.setPen(QPen(QColor("#ffffff"), 1))
            p.drawText(QRectF(cx - 80, cy - 52, 160, 20), Qt.AlignCenter, getattr(self, "my_nick", "\u0413\u043e\u0441\u043f\u043e\u0434\u0438\u043d \u0410\u043d\u0443\u043d\u0430\u043a"))
            p.drawText(16, 26, f"\u041f\u0420\u041e\u041b\u041e\u0413 \u0412\u042b\u0416\u0418\u0412\u0410\u041d\u0418\u042f \u0423 \u0411\u0415\u041b\u041e\u0419 \u0414\u042b\u0420\u042b  |  \u041c\u0443\u0441\u043e\u0440 \u0432 \u0440\u044e\u043a\u0437\u0430\u043a\u0435: {len(self.cargo)}/4  |  \u0427\u0435\u0440\u0442\u0435\u0436\u0438: {len(self.blueprints)}")
            p.drawText(16, 48, "WASD: \u0440\u0430\u043d\u0435\u0446 | [E]: \u043f\u043e\u0434\u043e\u0431\u0440\u0430\u0442\u044c \u043c\u0443\u0441\u043e\u0440/\u0447\u0435\u0440\u0442\u0451\u0436 | [F] \u0443 \u041f\u043e\u043b\u0435\u0432\u043e\u0433\u043e \u0412\u0435\u0440\u0441\u0442\u0430\u043a\u0430: \u043e\u0447\u0438\u0441\u0442\u0438\u0442\u044c \u043c\u0443\u0441\u043e\u0440 \u0438 \u043d\u0430\u043f\u0438\u0441\u0430\u0442\u044c \u043a\u043e\u0434 \u043b\u043e\u0434\u043a\u0438!")
            p.setBrush(Qt.NoBrush)
            p.drawRect(16, 60, 220, 16)
            p.fillRect(18, 62, int(216.0 * max(0.0, min(1.0, float(self.o2) / 100.0))), 12, QColor("#ffffff"))
            p.drawText(246, 73, f"\u041a\u0418\u0421\u041b\u041e\u0420\u041e\u0414 \u0421\u041a\u0410\u0424\u0410\u041d\u0414\u0420\u0410: {int(self.o2)}%")
            if self.ship_log: p.drawText(16, self.height() - 16, f"[\u0411\u041e\u0420\u0422\u041e\u0412\u041e\u0419 \u0416\u0423\u0420\u041d\u0410\u041b]: {self.ship_log}")
            if not self.wb_open:
                return
            bg, fg, panel_bg = QColor("#050505"), QColor("#ffffff"), QColor("#080808")
            wx0, wy0, ww, wh = 180, 115, self.width() - 360, 445
            p.setBrush(panel_bg); p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(wx0, wy0, ww, wh))
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(wx0, wy0, ww, wh))
            w_tab = getattr(self, "wb_tab", 0)
            scrap_lst = getattr(self, "scrap_storage", [])
            t_w = ww / 4.0
            for ti_i, t_lbl in enumerate([f"1. \u041e\u0427\u0418\u0421\u0422\u041a\u0410 ({len(scrap_lst)})", f"2. \u041f\u041b\u0410\u0412\u041a\u0410 ({len(self.base_storage)})", f"3. \u0427\u0415\u0420\u0422\u0415\u0416\u0418 ({len(self.blueprints)})", f"4. \u0410\u0420\u0422\u0415\u0424\u0410\u041a\u0422\u042b ({len(self.voyage_words)})"]):
                tr = QRectF(wx0 + ti_i * t_w, wy0, t_w, 38)
                if w_tab == ti_i:
                    p.fillRect(tr, fg); p.setPen(QPen(bg, 1.5)); p.drawText(tr, Qt.AlignCenter, t_lbl)
                else:
                    p.setPen(QPen(fg, 1.5)); p.drawRect(tr); p.drawText(tr, Qt.AlignCenter, t_lbl)
            p.setPen(QPen(fg, 1))
            if w_tab == 0:
                p.drawText(QRectF(wx0 + 20, wy0 + 52, ww - 40, 24), Qt.AlignCenter, "\u0412\u042b\u0411\u0415\u0420\u0418 \u041e\u0411\u041b\u041e\u041c\u041e\u041a \u041c\u0423\u0421\u041e\u0420\u0410 [W/S] \u0418 \u041e\u0427\u0418\u0421\u0422\u0418 \u0415\u0413\u041e \u041d\u0410 \u0421\u0422\u0410\u041d\u041a\u0415 [ENTER]")
                p.drawRect(QRectF(wx0 + 90, wy0 + 88, ww - 180, 185))
                if not scrap_lst:
                    p.drawText(QRectF(wx0 + 90, wy0 + 155, ww - 180, 30), Qt.AlignCenter, "\u0420\u044e\u043a\u0437\u0430\u043a \u043f\u0443\u0441\u0442 \u2014 \u0432\u044b\u043b\u0435\u0442\u0438 \u0432 \u043a\u043e\u0441\u043c\u043e\u0441 \u0437\u0430 \u043c\u0443\u0441\u043e\u0440\u043e\u043c [E]!")
                else:
                    for i_s, sc_it in enumerate(scrap_lst[:5]):
                        yy = wy0 + 116 + i_s * 28
                        if i_s == self.wb_sel_idx:
                            p.fillRect(QRectF(wx0 + 104, yy - 17, ww - 208, 24), fg)
                            p.setPen(QPen(bg, 1)); p.drawText(wx0 + 116, yy, f"> \u041a\u043e\u0441\u043c\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u043c\u0443\u0441\u043e\u0440 #{i_s + 1}"); p.setPen(QPen(fg, 1))
                        else:
                            p.drawText(wx0 + 116, yy, f"  \u041a\u043e\u0441\u043c\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u043c\u0443\u0441\u043e\u0440 #{i_s + 1}")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[ENTER] \u041e\u0427\u0418\u0421\u0422\u0418\u0422\u042c \u041c\u0423\u0421\u041e\u0420   |   [TAB] \u0412\u041a\u041b\u0410\u0414\u041a\u0410   |   [F / ESC] \u0417\u0410\u041a\u0420\u042b\u0422\u042c")
            elif w_tab == 2:
                p.drawText(QRectF(wx0 + 20, wy0 + 44, ww - 40, 20), Qt.AlignCenter, "\u041d\u0410\u0416\u0418\u041c\u0410\u0419 \u041d\u0410 \u0421\u0412\u041e\u0418 \u0417\u0410\u0420\u042f\u0416\u0415\u041d\u041d\u042b\u0415 \u0421\u041b\u041e\u0412\u0410 [A/D + \u041f\u0420\u041e\u0411\u0415\u041b] \u0418 \u0421\u041e\u0411\u0415\u0420\u0418 \u0421\u0422\u0420\u041e\u041a\u0423 \u041a\u041e\u0414\u0410 \u0421\u041d\u0418\u0417\u0423")
                if not self.blueprints:
                    p.drawRect(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48))
                    p.drawText(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48), Qt.AlignCenter, "\u0427\u0415\u0420\u0422\u0401\u0416 \u041d\u0415 \u041d\u0410\u0419\u0414\u0415\u041d \u2014 \u041f\u043e\u0434\u0431\u0435\u0440\u0438 \u043f\u0440\u044f\u043c\u043e\u0443\u0433\u043e\u043b\u044c\u043d\u044b\u0439 \u043a\u043e\u043d\u0442\u0435\u0439\u043d\u0435\u0440 \u0441 \u0447\u0435\u0440\u0442\u0435\u0436\u043e\u043c \u0432 \u043a\u043e\u0441\u043c\u043e\u0441\u0435 [E]!")
                else:
                    bp = self.blueprints[getattr(self, "bp_idx", 0) % len(self.blueprints)]
                    reqs = bp.get("reqs", [])
                    p.drawRect(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48))
                    p.drawText(wx0 + 36, wy0 + 88, f"{bp['name']}   \u2014   {bp['reward']}")
                    p.drawText(wx0 + 36, wy0 + 108, "\u0420\u0435\u0446\u0435\u043f\u0442 \u0447\u0435\u0440\u0442\u0435\u0436\u0430:   " + "   +   ".join(f"[{r}]" for r in reqs))
                charged = list(self.voyage_words.items())
                p.drawText(wx0 + 28, wy0 + 136, f"\u0422\u0432\u043e\u0438 \u0437\u0430\u0440\u044f\u0436\u0435\u043d\u043d\u044b\u0435 \u0441\u043b\u043e\u0432\u0430 ({len(charged)}):")
                if not charged:
                    p.drawText(wx0 + 28, wy0 + 162, "\u0421\u043d\u0430\u0447\u0430\u043b\u0430 \u0432\u043f\u043b\u0430\u0432\u044c \u043a\u0440\u0438\u0441\u0442\u0430\u043b\u043b\u044b \u0432 \u0441\u0432\u043e\u0438 \u0441\u043b\u043e\u0432\u0430 \u0432\u043e \u0432\u043a\u043b\u0430\u0434\u043a\u0435 \xab2. \u041f\u041b\u0410\u0412\u041a\u0410\xbb!")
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
                p.drawText(wx0 + 36, wy0 + 246, "\u0416\u0418\u0412\u0410\u042f \u0421\u0422\u0420\u041e\u041a\u0410 \u041a\u041e\u0414\u0410 PEKAP:")
                p.drawText(wx0 + 36, wy0 + 266, f"> {code_str}_")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[\u041f\u0420\u041e\u0411\u0415\u041b] \u0414\u041e\u0411\u0410\u0412\u0418\u0422\u042c \u0421\u041b\u041e\u0412\u041e   |   [BACKSPACE] \u0421\u0422\u0415\u0420\u0415\u0422\u042c   |   [ENTER] \u0417\u0410\u041f\u0423\u0421\u0422\u0418\u0422\u042c \u041a\u041e\u0414")
            else:
                p.drawRect(QRectF(wx0 + 28, wy0 + 58, 250, 150))
                p.drawText(QRectF(wx0 + 28, wy0 + 66, 250, 22), Qt.AlignCenter, "\u0422\u0412\u041e\u0401 \u0421\u041b\u041e\u0412\u041e [A / D]")
                p.drawText(QRectF(wx0 + 28, wy0 + 96, 250, 32), Qt.AlignCenter, f"<  {self.wb_my_word or '---'}  >")
                p.drawText(QRectF(wx0 + 34, wy0 + 132, 238, 34), Qt.AlignCenter | Qt.TextWordWrap, self.voyage_words.get(self.wb_my_word, "\u0447\u0438\u0441\u0442\u043e\u0435 (\u043f\u0443\u0441\u0442\u043e)"))
                p.drawText(QRectF(wx0 + 28, wy0 + 174, 250, 22), Qt.AlignCenter, "[N] \u2014 \u0421\u041e\u0417\u0414\u0410\u0422\u042c \u0421\u041b\u041e\u0412\u041e")
                p.drawText(QRectF(wx0 + 285, wy0 + 115, 70, 30), Qt.AlignCenter, "<<<")
                p.drawRect(QRectF(wx0 + 362, wy0 + 58, 290, 195))
                p.drawText(QRectF(wx0 + 362, wy0 + 66, 290, 22), Qt.AlignCenter, f"\u041a\u0420\u0418\u0421\u0422\u0410\u041b\u041b\u042b ({len(self.base_storage)}) [W/S]")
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
                    p.drawText(QRectF(wx0 + 120, wy0 + 215, ww - 240, 44), Qt.AlignCenter, f"\u0412\u041f\u0418\u0428\u0418 \u0421\u041b\u041e\u0412\u041e [ENTER]: {getattr(self, 'wb_new_buf', '')}_")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[ENTER] \u0412\u041f\u041b\u0410\u0412\u0418\u0422\u042c | [X] \u0420\u0410\u0421\u041f\u041b\u0410\u0412\u0418\u0422\u042c | [F / ESC] \u0417\u0410\u041a\u0420\u042b\u0422\u042c")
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
            p.setPen(QPen(fg, 1, Qt.DashLine)); p.drawEllipse(QPointF(0, 0), 175 + self.math.sin(anim) * 4, 175 + self.math.sin(anim) * 4)
            p.setPen(QPen(fg, 1.6))
            for ang_h in (-35, 35, 145, 215):
                p.save(); p.rotate(ang_h + self.math.sin(anim * 1.4) * 3); p.translate(160, -22)
                p.drawRect(0, 0, 50, 12); p.drawRect(46, -8, 18, 28); p.restore()
            p.drawRect(-125, -155, 250, 36)
            p.drawText(QRectF(-125, -155, 250, 36), Qt.AlignCenter, "\u0411\u0410\u0417\u0410 \u0411\u041e\u041b\u042c\u0428\u0418\u0425 \u0420\u0423\u041a [O2: 100%]\
[F] \u2014 \u0412\u0415\u0420\u0421\u0422\u0410\u041a  |  [U] \u2014 \u041f\u0420\u041e\u041a\u0410\u0427\u041a\u0410")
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
            gy_s = cy + (self.coop_guest["y"] - self.sy) + self.math.sin(anim * 1.6 + 1.2) * 2.5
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
            p.drawText(QRectF(gx_s - 90, gy_s - 92, 180, 22), Qt.AlignCenter, self.coop_guest.get("name", "\u041d\u0430\u043f\u0430\u0440\u043d\u0438\u043a"))
        bob_y = self.math.sin(anim * 1.6) * 2.5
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
            p.scale(self.facing, 1.0); p.drawText(QRectF(-90, 68, 180, 26), Qt.AlignCenter, "\u0413\u0420\u0410\u0412\u0418-\u041b\u0423\u0427 \u0428\u041b\u042e\u0417\u0410 [E]")
        p.restore()
        rx, ry, rrad = self.width() - 105, 105, 82
        p.setPen(QPen(fg, 2)); p.setBrush(panel_bg); p.drawEllipse(QPointF(rx, ry), rrad, rrad)
        p.setPen(QPen(QColor(0, 0, 0, 60) if inv else QColor(255, 255, 255, 60), 1))
        p.drawEllipse(QPointF(rx, ry), self.sonar_pulse * (rrad / 260.0), self.sonar_pulse * (rrad / 260.0))
        p.drawLine(rx - rrad, ry, rx + rrad, ry); p.drawLine(rx, ry - rrad, rx, ry + rrad)
        if self.wild_nodes:
            near = min(self.wild_nodes, key=lambda n: (n["x"]-self.sx)**2 + (n["y"]-self.sy)**2 + ((n["z"]-self.sz)*15)**2)
            dx, dy, dz = near["x"] - self.sx, near["y"] - self.sy, near["z"] - self.sz
            dist = self.math.hypot(dx, dy); ang = math.atan2(dy, dx); pr = min(rrad - 10, (dist / 6500.0) * (rrad - 10))
            p.setBrush(QColor("#ff2222")); p.setPen(Qt.NoPen); p.drawEllipse(QPointF(rx + self.math.cos(ang) * pr, ry + self.math.sin(ang) * pr), 5, 5)
            h_hint = "\u0412\u042b\u0428\u0415 [R]" if dz > 6 else ("\u041d\u0418\u0416\u0415 [C]" if dz < -6 else "\u041d\u0410 \u0423\u0420\u041e\u0412\u041d\u0415")
            p.setPen(QPen(fg, 1)); p.drawText(rx - 95, ry + rrad + 18, f"\u0426\u0435\u043b\u044c: {int(dist)}\u043c | {h_hint}")
        b_dist = self.math.hypot(-self.sx, -self.sy)
        if b_dist > 140:
            b_ang = math.atan2(-self.sy, -self.sx)
            p.save(); p.translate(rx + self.math.cos(b_ang) * (rrad - 6), ry + self.math.sin(b_ang) * (rrad - 6)); p.rotate(math.degrees(b_ang))
            p.setPen(QPen(fg, 1.5)); p.setBrush(fg)
            p.drawPolygon([QPointF(8, 0), QPointF(-6, -5), QPointF(-3, 0), QPointF(-6, 5)])
            p.restore()
        bh_hint = "\u0412\u042b\u0428\u0415 [R]" if self.sz < -8 else ("\u041d\u0418\u0416\u0415 [C]" if self.sz > 8 else "Z=0")
        p.setPen(QPen(fg, 1)); p.drawText(rx - 95, ry + rrad + 35, f"\u0421\u0442\u0440\u0435\u043b\u043a\u0430 \u0411\u0430\u0437\u044b: {int(b_dist)}\u043c | {bh_hint}")
        p.setPen(QPen(fg, 1)); p.setBrush(Qt.NoBrush)
        zone_lbl = "\u0427\u0401\u0420\u041d\u042b\u0419 \u041c\u0418\u0420 \u0411\u0415\u0417 \u0417\u0412\u0401\u0417\u0414 (3 \u0423\u0420\u041e\u0412\u0415\u041d\u042c)" if zone == 2 else ("\u0418\u041d\u0412\u0415\u0420\u0421\u0418\u0412\u041d\u042b\u0419 \u0411\u0415\u041b\u042b\u0419 \u041a\u041e\u0421\u041c\u041e\u0421 (2 \u0423\u0420\u041e\u0412\u0415\u041d\u042c)" if zone == 1 else "\u0422\u0401\u041c\u041d\u042b\u0419 \u041a\u041e\u0421\u041c\u041e\u0421 (1 \u0423\u0420\u041e\u0412\u0415\u041d\u042c)")
        p.drawText(16, 22, f"{zone_lbl}  |  \u0413\u043b\u0443\u0431\u0438\u043d\u0430 Z: {self.sz:+.1f}  |  \u0414\u043e \u0411\u0430\u0437\u044b: {int(self.math.hypot(self.sx, self.sy))}\u043c")
        p.drawText(16, 42, f"\u0417\u0410\u0414\u0410\u041d\u0418\u0415: \u0421\u043e\u0431\u0435\u0440\u0438 {self.quest_goal} \u0441\u043b\u043e\u0432 ({self.collected_total}/{self.quest_goal})   |   \u041e\u0427\u041a\u0418 \u041f\u0420\u041e\u041a\u0410\u0427\u041a\u0418 (SP): {self.sp} [U]")
        p.drawRect(16, 52, 220, 16)
        o2_ratio = max(0.0, min(1.0, self.o2 / max(1.0, self._max_o2())))
        p.fillRect(18, 54, int(216 * o2_ratio), 12, fg)
        p.drawText(246, 65, f"\u041a\u0418\u0421\u041b\u041e\u0420\u041e\u0414 O2: {int(self.o2)} / {int(self._max_o2())}")

        max_c = self._max_cargo(); slot_w = 54; hb_w = max_c * (slot_w + 6) + 12
        hb_x = (self.width() - hb_w) / 2.0; hb_y = self.height() - 108
        p.setBrush(panel_bg); p.setPen(QPen(fg, 1.5)); p.drawRect(QRectF(hb_x, hb_y, hb_w, 64))
        for si in range(max_c):
            sx_i = hb_x + 8 + si * (slot_w + 6); p.drawRect(QRectF(sx_i, hb_y + 6, slot_w, 52))
            if si < len(self.cargo):
                it = self.cargo[si]; p.drawRect(QRectF(sx_i + 17, hb_y + 12, 20, 16))
                raw_lbl = "\u041b\u043e\u043c" if it.get("is_scrap") else it["func"]
                lbl_s = raw_lbl[:7] + "." if len(raw_lbl) > 7 else raw_lbl
                p.drawText(QRectF(sx_i + 2, hb_y + 32, slot_w - 4, 24), Qt.AlignCenter, lbl_s)
        p.drawText(16, self.height() - 28, "WASD: \u0445\u043e\u0434 | E: \u0448\u043b\u044e\u0437 | \u041f\u0420\u041e\u0411\u0415\u041b: \u043e\u0433\u043e\u043d\u044c | I: \u041e\u0442\u0441\u0435\u043a | K: \u0410\u0440\u0442\u0435\u0444\u0430\u043a\u0442\u044b | B: \u0427\u0435\u0440\u0442\u0435\u0436\u0438 | O: \u041e\u0442\u0447\u0451\u0442 | U: \u041f\u0440\u043e\u043a\u0430\u0447\u043a\u0430 | F: \u0412\u0435\u0440\u0441\u0442\u0430\u043a | G: \u041a\u043e\u043c\u0430\u043d\u0434\u0430")
        if self.ship_log: p.drawText(16, self.height() - 10, f"[\u0411\u041e\u0420\u0422\u041e\u0412\u041e\u0419 \u0416\u0423\u0420\u041d\u0410\u041b]: {self.ship_log}")
        if self.ship_cmd_mode:
            p.fillRect(QRectF(220, self.height() - 165, self.width() - 440, 44), panel_bg)
            p.drawRect(QRectF(220, self.height() - 165, self.width() - 440, 44))
            p.drawText(232, self.height() - 138, f"\u041a\u041e\u041c\u0410\u041d\u0414\u0410 \u041b\u041e\u0414\u041a\u0415 [ENTER]: {self.ship_cmd_buf}_")
        if self.save_banner_t > 0:
            p.fillRect(QRectF(self.width()/2 - 140, 16, 280, 32), fg); p.setPen(QPen(bg, 1.5))
            p.drawText(QRectF(self.width()/2 - 140, 16, 280, 32), Qt.AlignCenter, "\u0421\u041e\u0425\u0420\u0410\u041d\u0415\u041d\u0418\u0415 \u041f\u0420\u041e\u0413\u0420\u0415\u0421\u0421\u0410"); p.setPen(QPen(fg, 1))
        if self.inv_open:
            p.fillRect(QRectF(170, 95, self.width() - 340, self.height() - 220), panel_bg)
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(170, 95, self.width() - 340, self.height() - 220)); p.setPen(QPen(fg, 1))
            p.drawText(QRectF(180, 108, self.width() - 360, 26), Qt.AlignCenter, f"\u0413\u0420\u0423\u0417\u041e\u0412\u041e\u0419 \u041e\u0422\u0421\u0415\u041a \u0421\u0423\u0411\u041c\u0410\u0420\u0418\u041d\u042b ({len(self.cargo)} / {max_c} \u0421\u041b\u041e\u0422\u041e\u0412)  [I / ESC]")
            for idx_s in range(max_c):
                r_i, c_i = idx_s // 6, idx_s % 6; bx_s = 205 + c_i * 112; by_s = 150 + r_i * 88
                p.drawRect(QRectF(bx_s, by_s, 102, 78))
                if idx_s < len(self.cargo):
                    item = self.cargo[idx_s]; p.drawRect(QRectF(bx_s + 38, by_s + 10, 26, 20))
                    p.drawText(QRectF(bx_s + 4, by_s + 34, 94, 40), Qt.AlignCenter | Qt.TextWordWrap, "\u041c\u0435\u0442\u0430\u043b\u043b\u043e\u043b\u043e\u043c" if item.get("is_scrap") else item["func"])
                else: p.drawText(QRectF(bx_s, by_s, 102, 78), Qt.AlignCenter, "\u041f\u0423\u0421\u0422\u041e")
        if self.upg_open:
            p.fillRect(QRectF(190, 105, self.width() - 380, self.height() - 230), panel_bg)
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(190, 105, self.width() - 380, self.height() - 230)); p.setPen(QPen(fg, 1))
            p.drawText(QRectF(200, 118, self.width() - 400, 28), Qt.AlignCenter, f"\u0418\u041d\u0416\u0415\u041d\u0415\u0420\u041d\u042b\u0419 \u041e\u0422\u0421\u0415\u041a: \u041f\u0420\u041e\u041a\u0410\u0427\u041a\u0410 \u0421\u0423\u0411\u041c\u0410\u0420\u0418\u041d\u042b  |  \u041e\u0427\u041a\u0418 (SP): {self.sp}")
            rows_u = [
                ("[1] \u0421\u041a\u041e\u0420\u041e\u0421\u0422\u042c \u0414\u0412\u0418\u0413\u0410\u0422\u0415\u041b\u042f", self.stats["speed"], "\u0423\u0432\u0435\u043b\u0438\u0447\u0438\u0432\u0430\u0435\u0442 \u0442\u044f\u0433\u0443 \u0438 \u043a\u0440\u0435\u0439\u0441\u0435\u0440\u0441\u043a\u0443\u044e \u0441\u043a\u043e\u0440\u043e\u0441\u0442\u044c"),
                ("[2] \u041f\u0415\u0420\u0415\u041d\u041e\u0421\u0418\u041c\u042b\u0419 \u0413\u0420\u0423\u0417", self.stats["cargo"], f"+2 \u0441\u043b\u043e\u0442\u0430 \u0432 \u0438\u043d\u0432\u0435\u043d\u0442\u0430\u0440\u0435 (\u0441\u0435\u0439\u0447\u0430\u0441: {self._max_cargo()})"),
                ("[3] \u041a\u0418\u0421\u041b\u041e\u0420\u041e\u0414\u041d\u042b\u0419 \u0411\u0410\u041a (O2)", self.stats["oxygen"], f"\u0417\u0430\u043f\u0430\u0441 \u0432\u043e\u0437\u0434\u0443\u0445\u0430 \u0432 \u043a\u043e\u0441\u043c\u043e\u0441\u0435 (\u0441\u0435\u0439\u0447\u0430\u0441: {int(self._max_o2())})"),
                ("[4] \u0411\u0420\u041e\u041d\u0415\u0411\u041e\u0419\u041d\u041e\u0421\u0422\u042c", self.stats["armor_pierce"], "\u041f\u0440\u043e\u0431\u0438\u0442\u0438\u0435 \u0431\u0440\u043e\u043d\u0438\u0440\u043e\u0432\u0430\u043d\u043d\u044b\u0445 \u0441\u043b\u043e\u0451\u0432 \u0438 \u0446\u0435\u043b\u0435\u0439"),
                ("[5] \u0410\u0422\u0410\u041a\u0410 (\u041e\u0420\u0423\u0414\u0418\u042f)", self.stats["attack"], f"\u0423\u0440\u043e\u043d \u0438\u043c\u043f\u0443\u043b\u044c\u0441\u043d\u043e\u0439 \u043f\u0443\u0448\u043a\u0438 [\u041f\u0420\u041e\u0411\u0415\u041b]: {self.stats['attack']*10 + self.stats['armor_pierce']*5}")
            ]
            for i_u, (nm, lv, dsc) in enumerate(rows_u):
                yy = 168 + i_u * 54; p.drawRect(QRectF(215, yy - 18, self.width() - 430, 44))
                p.drawText(228, yy + 2, f"{nm}  [\u0423\u0420. {lv}]   \u2014   {dsc}")
            p.drawText(QRectF(200, self.height() - 165, self.width() - 400, 26), Qt.AlignCenter, "\u041d\u0430\u0436\u043c\u0438 \u043a\u043b\u0430\u0432\u0438\u0448\u0443 [1]..[5] \u0447\u0442\u043e\u0431\u044b \u0432\u043b\u043e\u0436\u0438\u0442\u044c \u043e\u0447\u043a\u043e \u043f\u0440\u043e\u043a\u0430\u0447\u043a\u0438  |  [U / ESC] \u2014 \u0437\u0430\u043a\u0440\u044b\u0442\u044c")
        if getattr(self, "rep_open", False):
            p.fillRect(QRectF(120, 80, self.width() - 240, self.height() - 175), panel_bg)
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(120, 80, self.width() - 240, self.height() - 175)); p.setPen(QPen(fg, 1))
            p.drawText(QRectF(130, 92, self.width() - 260, 26), Qt.AlignCenter, "\u041e\u0422\u0427\u0401\u0422 \u041f\u041e \u0418\u0421\u0421\u041b\u0415\u0414\u041e\u0412\u0410\u041d\u0418\u042e \u041a\u041e\u0421\u041c\u041e\u0421\u0410 (\u0414\u041b\u042f \u041f\u0415\u0420\u0415\u041d\u041e\u0421\u0410 \u0412 \u041e\u0421\u041d\u041e\u0412\u041d\u041e\u0419 \u041a\u041e\u0414)  [O / ESC]")
            rep_lines = self._build_research_report().splitlines()
            for idx_r, rl in enumerate(rep_lines[1:18]):
                p.drawText(142, 132 + idx_r * 22, rl[:96])
            p.drawLine(135, self.height() - 135, self.width() - 135, self.height() - 135)
            p.drawText(QRectF(130, self.height() - 128, self.width() - 260, 26), Qt.AlignCenter, "\u041d\u0430\u0436\u043c\u0438 [C] \u2014 \u0421\u041a\u041e\u041f\u0418\u0420\u041e\u0412\u0410\u0422\u042c \u0412\u0421\u0401 \u0412 \u0411\u0423\u0424\u0415\u0420 \u0418 \u0421\u041e\u0425\u0420\u0410\u041d\u0418\u0422\u042c \u0412 D:/PEKAP_SAFE/research_report.txt")

        if getattr(self, "art_open", False):
            p.fillRect(QRectF(140, 90, self.width() - 280, self.height() - 190), panel_bg)
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(140, 90, self.width() - 280, self.height() - 190)); p.setPen(QPen(fg, 1))
            p.drawText(QRectF(150, 104, self.width() - 300, 26), Qt.AlignCenter, "\u0418\u041d\u0412\u0415\u041d\u0422\u0410\u0420\u042c \u0410\u0420\u0422\u0415\u0424\u0410\u041a\u0422\u041e\u0412 \u0418 \u0412\u042b\u041f\u041b\u0410\u0412\u041b\u0415\u041d\u041d\u042b\u0425 \u0421\u041b\u041e\u0412  [K / ESC]")
            if not self.voyage_words:
                p.drawText(QRectF(160, 220, self.width() - 320, 40), Qt.AlignCenter, "\u041f\u043e\u043a\u0430 \u043d\u0435\u0442 \u0432\u044b\u043f\u043b\u0430\u0432\u043b\u0435\u043d\u043d\u044b\u0445 \u0441\u043b\u043e\u0432. \u041e\u0447\u0438\u0441\u0442\u0438 \u043c\u0435\u0442\u0430\u043b\u043b\u043e\u043b\u043e\u043c \u043d\u0430 \u0411\u0430\u0437\u0435 [F] \u0438 \u0432\u043f\u043b\u0430\u0432\u044c \u043a\u0440\u0438\u0441\u0442\u0430\u043b\u043b \u0432 \u0441\u043b\u043e\u0432\u043e!")
            else:
                ex_map = {
                    "\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442": "G -> Chel Kamen [200 100]",
                    "\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442": "G -> Chel Kamen",
                    "\u0412\u044b\u0432\u0435\u0441\u0442\u0438 \u0442\u0435\u043a\u0441\u0442": "G -> Chel \"\u041f\u0440\u0438\u0432\u0435\u0442 \u043a\u043e\u0441\u043c\u043e\u0441\" [150 80]",
                    "\u0422\u0435\u043b\u0435\u043f\u043e\u0440\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c\u0441\u044f \u0432 [X Y]": "G -> Chel [0 0] (\u0432\u043e\u0437\u0432\u0440\u0430\u0442 \u043d\u0430 \u0411\u0430\u0437\u0443)",
                    "\u0412\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0441\u0442\u0438 \u0437\u0432\u0443\u043a": "G -> Chel (\u0430\u043a\u0443\u0441\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u0438\u043c\u043f\u0443\u043b\u044c\u0441)",
                    "\u0422\u0430\u0439\u043c\u0435\u0440 \u043e\u0442\u0441\u0447\u0451\u0442\u0430": "G -> Chel 30 [300 200]"
                }
                for idx_w, (w_k, fn_v) in enumerate(list(self.voyage_words.items())[:8]):
                    yy = 148 + idx_w * 44
                    p.drawRect(QRectF(165, yy - 16, self.width() - 330, 36))
                    ex_s = ex_map.get(fn_v, f"G -> {w_k} (\u0430\u043a\u0442\u0438\u0432\u0430\u0446\u0438\u044f \u0441\u043f\u043e\u0441\u043e\u0431\u043d\u043e\u0441\u0442\u0438)")
                    p.drawText(178, yy + 6, f"\u0421\u043b\u043e\u0432\u043e \xab{w_k}\xbb  =  [{fn_v}]    |    \u041f\u0440\u0438\u043c\u0435\u0440: {ex_s}")

        if getattr(self, "bp_open", False):
            p.fillRect(QRectF(140, 90, self.width() - 280, self.height() - 190), panel_bg)
            p.setPen(QPen(fg, 2.5)); p.drawRect(QRectF(140, 90, self.width() - 280, self.height() - 190)); p.setPen(QPen(fg, 1))
            p.drawText(QRectF(150, 104, self.width() - 300, 26), Qt.AlignCenter, f"\u041d\u0410\u0419\u0414\u0415\u041d\u041d\u042b\u0415 \u0427\u0415\u0420\u0422\u0415\u0416\u0418 \u0421\u0418\u041d\u0422\u0415\u0417\u0410 ({len(self.blueprints)})  [B / ESC]")
            if not self.blueprints:
                p.drawText(QRectF(160, 220, self.width() - 320, 40), Qt.AlignCenter, "\u0427\u0435\u0440\u0442\u0435\u0436\u0435\u0439 \u043f\u043e\u043a\u0430 \u043d\u0435\u0442. \u0418\u0449\u0438 \u043f\u0440\u044f\u043c\u043e\u0443\u0433\u043e\u043b\u044c\u043d\u044b\u0435 \u043a\u043e\u043d\u0442\u0435\u0439\u043d\u0435\u0440\u044b \u0447\u0435\u0440\u0442\u0435\u0436\u0435\u0439 \u0432 \u043a\u043e\u0441\u043c\u043e\u0441\u0435!")
            else:
                for idx_bp, bp_it in enumerate(self.blueprints[:5]):
                    yy = 148 + idx_bp * 68
                    p.drawRect(QRectF(165, yy - 14, self.width() - 330, 58))
                    p.drawText(178, yy + 6, f"{bp_it['name']}   \u2014   {bp_it['reward']}")
                    reqs_str = "  ->  ".join(f"[{r}]" for r in bp_it.get("reqs", [bp_it.get("req1",""), bp_it.get("req2","")]))
                    p.drawText(178, yy + 28, f"\u041b\u043e\u0433\u0438\u0447\u0435\u0441\u043a\u0430\u044f \u0446\u0435\u043f\u044c \u0441\u043b\u043e\u0432:  {reqs_str}")

        if self.wb_open:
            wx0, wy0, ww, wh = 180, 115, self.width() - 360, 445
            p.fillRect(QRectF(wx0, wy0, ww, wh), QColor(5, 5, 5, 245))
            p.setBrush(Qt.NoBrush); p.setPen(QPen(QColor("#ffffff"), 2.5)); p.drawRect(QRectF(wx0, wy0, ww, wh))
            w_tab = getattr(self, "wb_tab", 0)
            scrap_lst = getattr(self, "scrap_storage", [])
            t_w = ww / 4.0
            for ti_i, t_lbl in enumerate([f"1. \u041e\u0427\u0418\u0421\u0422\u041a\u0410 ({len(scrap_lst)})", f"2. \u041f\u041b\u0410\u0412\u041a\u0410 ({len(self.base_storage)})", f"3. \u0427\u0415\u0420\u0422\u0415\u0416\u0418 ({len(self.blueprints)})", f"4. \u0410\u0420\u0422\u0415\u0424\u0410\u041a\u0422\u042b ({len(self.voyage_words)})"]):
                tr = QRectF(wx0 + ti_i * t_w, wy0, t_w, 38)
                if w_tab == ti_i:
                    p.fillRect(tr, fg); p.setPen(QPen(bg, 1.5)); p.drawText(tr, Qt.AlignCenter, t_lbl)
                else:
                    p.setPen(QPen(fg, 1.5)); p.drawRect(tr); p.drawText(tr, Qt.AlignCenter, t_lbl)
            p.setPen(QPen(fg, 1))
            if w_tab == 0:
                p.drawText(QRectF(wx0 + 20, wy0 + 52, ww - 40, 24), Qt.AlignCenter, "\u0412\u042b\u0411\u0415\u0420\u0418 \u041e\u0411\u041b\u041e\u041c\u041e\u041a \u041c\u0415\u0422\u0410\u041b\u041b\u041e\u041b\u041e\u041c\u0410 [W/S] \u0418 \u041e\u0427\u0418\u0421\u0422\u0418 \u0415\u0413\u041e \u041d\u0410 \u0421\u0422\u0410\u041d\u041a\u0415 [ENTER]")
                p.drawRect(QRectF(wx0 + 90, wy0 + 88, ww - 180, 185))
                if not scrap_lst:
                    p.drawText(QRectF(wx0 + 90, wy0 + 155, ww - 180, 30), Qt.AlignCenter, "\u041c\u0435\u0442\u0430\u043b\u043b\u043e\u043b\u043e\u043c\u0430 \u043d\u0435\u0442 \u2014 \u0441\u043e\u0431\u0435\u0440\u0438 \u043e\u0431\u043b\u043e\u043c\u043a\u0438 \u0432 \u043a\u043e\u0441\u043c\u043e\u0441\u0435 \u0448\u043b\u044e\u0437\u043e\u043c [E]!")
                else:
                    for i_s, sc_it in enumerate(scrap_lst[:5]):
                        yy = wy0 + 116 + i_s * 28
                        if i_s == self.wb_sel_idx:
                            p.fillRect(QRectF(wx0 + 104, yy - 17, ww - 208, 24), fg)
                            p.setPen(QPen(bg, 1)); p.drawText(wx0 + 116, yy, f"> \u041a\u043e\u0441\u043c\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u043c\u0435\u0442\u0430\u043b\u043b\u043e\u043b\u043e\u043c #{i_s + 1} (\u041d\u0435\u0438\u0437\u0443\u0447\u0435\u043d\u043e)"); p.setPen(QPen(fg, 1))
                        else: p.drawText(wx0 + 116, yy, f"  \u041a\u043e\u0441\u043c\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u043c\u0435\u0442\u0430\u043b\u043b\u043e\u043b\u043e\u043c #{i_s + 1} (\u041d\u0435\u0438\u0437\u0443\u0447\u0435\u043d\u043e)")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[ENTER] \u041e\u0427\u0418\u0421\u0422\u0418\u0422\u042c \u041e\u0422 \u041c\u0415\u0422\u0410\u041b\u041b\u0410 (50% \u041d\u0410\u0425\u041e\u0414\u041a\u0410)     |     [TAB] \u0412 \u0421\u041b\u0418\u042f\u041d\u0418\u0415     |     [F] \u0417\u0410\u041a\u0420\u042b\u0422\u042c")
            elif w_tab == 3:
                p.drawText(QRectF(wx0 + 20, wy0 + 46, ww - 40, 22), Qt.AlignCenter, "\u0412\u042b\u041f\u041b\u0410\u0412\u041b\u0415\u041d\u041d\u042b\u0415 \u0421\u041b\u041e\u0412\u0410, \u0418\u0425 \u0421\u0418\u041b\u042b \u0418 \u041f\u0420\u0418\u041c\u0415\u0420\u042b \u0418\u0421\u041f\u041e\u041b\u042c\u0417\u041e\u0412\u0410\u041d\u0418\u042f \u0412 PEKAP")
                if not self.voyage_words:
                    p.drawText(QRectF(wx0 + 40, wy0 + 145, ww - 80, 34), Qt.AlignCenter, "\u041f\u043e\u043a\u0430 \u043d\u0435\u0442 \u0432\u044b\u043f\u043b\u0430\u0432\u043b\u0435\u043d\u043d\u044b\u0445 \u0441\u043b\u043e\u0432. \u0412\u043f\u043b\u0430\u0432\u044c \u043a\u0440\u0438\u0441\u0442\u0430\u043b\u043b \u0432 \u0441\u043b\u043e\u0432\u043e \u0432\u043e \u0432\u043a\u043b\u0430\u0434\u043a\u0435 \xab2. \u041f\u041b\u0410\u0412\u041a\u0410\xbb!")
                else:
                    ex_map = {
                        "\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442": "G -> Chel Kamen [200 100]",
                        "\u0424\u043e\u043d\u0430\u0440\u0438\u043a": "L -> \u0432\u043a\u043b\u044e\u0447\u0438\u0442\u044c \u043f\u0440\u043e\u0436\u0435\u043a\u0442\u043e\u0440 Pkoaf",
                        "\u041f\u0443\u0448\u043a\u0430": "\u041f\u0440\u043e\u0431\u0435\u043b -> \u0437\u0430\u043b\u043f \u0431\u043e\u0440\u0442\u043e\u0432\u044b\u0445 \u043e\u0440\u0443\u0434\u0438\u0439",
                        "\u0422\u0435\u043b\u0435\u043f\u043e\u0440\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c\u0441\u044f": "G -> Chel [0 0] (\u043f\u0440\u044b\u0436\u043e\u043a \u043d\u0430 \u0411\u0430\u0437\u0443)",
                        "\u0412\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0441\u0442\u0438 \u0437\u0432\u0443\u043a": "G -> Chel (\u0430\u043a\u0443\u0441\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u0438\u043c\u043f\u0443\u043b\u044c\u0441)"
                    }
                    for idx_w, (w_k, fn_v) in enumerate(list(self.voyage_words.items())[:6]):
                        yy = wy0 + 78 + idx_w * 33
                        p.drawRect(QRectF(wx0 + 26, yy, ww - 52, 27))
                        ex_s = ex_map.get(fn_v, f"G -> {w_k} (\u0430\u043a\u0442\u0438\u0432\u0430\u0446\u0438\u044f \u0441\u0438\u043b\u044b)")
                        p.drawText(wx0 + 36, yy + 18, f"\xab{w_k}\xbb  =  [{fn_v}]    |    \u041f\u0440\u0438\u043c\u0435\u0440: {ex_s}")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[TAB] \u0421\u041b\u0415\u0414\u0423\u042e\u0429\u0410\u042f \u0412\u041a\u041b\u0410\u0414\u041a\u0410     |     [F] \u0417\u0410\u041a\u0420\u042b\u0422\u042c \u0412\u0415\u0420\u0421\u0422\u0410\u041a")
            elif w_tab == 2:
                p.drawText(QRectF(wx0 + 20, wy0 + 44, ww - 40, 20), Qt.AlignCenter, "\u041d\u0410\u0416\u0418\u041c\u0410\u0419 \u041d\u0410 \u0421\u0412\u041e\u0418 \u0417\u0410\u0420\u042f\u0416\u0415\u041d\u041d\u042b\u0415 \u0421\u041b\u041e\u0412\u0410 [A/D + \u041f\u0420\u041e\u0411\u0415\u041b] \u0418 \u0421\u041e\u0411\u0415\u0420\u0418 \u0421\u0422\u0420\u041e\u041a\u0423 \u041a\u041e\u0414\u0410 \u0421\u041d\u0418\u0417\u0423")
                if not self.blueprints:
                    p.drawRect(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48))
                    p.drawText(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48), Qt.AlignCenter, "\u0427\u0415\u0420\u0422\u0401\u0416 \u041d\u0415 \u041d\u0410\u0419\u0414\u0415\u041d \u2014 \u041f\u043e\u0434\u0431\u0435\u0440\u0438 \u043f\u0440\u044f\u043c\u043e\u0443\u0433\u043e\u043b\u044c\u043d\u044b\u0439 \u043a\u043e\u043d\u0442\u0435\u0439\u043d\u0435\u0440 \u0441 \u0447\u0435\u0440\u0442\u0435\u0436\u043e\u043c \u0432 \u043a\u043e\u0441\u043c\u043e\u0441\u0435 [E]!")
                else:
                    bp = self.blueprints[getattr(self, "bp_idx", 0) % len(self.blueprints)]
                    reqs = bp.get("reqs", [])
                    p.drawRect(QRectF(wx0 + 24, wy0 + 68, ww - 48, 48))
                    p.drawText(wx0 + 36, wy0 + 88, f"{bp['name']}   \u2014   {bp['reward']}")
                    p.drawText(wx0 + 36, wy0 + 108, "\u0420\u0435\u0446\u0435\u043f\u0442 \u0447\u0435\u0440\u0442\u0435\u0436\u0430:   " + "   +   ".join(f"[{r}]" for r in reqs))
                charged = list(self.voyage_words.items())
                p.drawText(wx0 + 28, wy0 + 136, f"\u0422\u0432\u043e\u0438 \u0437\u0430\u0440\u044f\u0436\u0435\u043d\u043d\u044b\u0435 \u0441\u043b\u043e\u0432\u0430 ({len(charged)}):")
                if not charged:
                    p.drawText(wx0 + 28, wy0 + 162, "\u0421\u043d\u0430\u0447\u0430\u043b\u0430 \u0432\u043f\u043b\u0430\u0432\u044c \u043a\u0440\u0438\u0441\u0442\u0430\u043b\u043b\u044b \u0432 \u0441\u0432\u043e\u0438 \u0441\u043b\u043e\u0432\u0430 \u0432\u043e \u0432\u043a\u043b\u0430\u0434\u043a\u0435 \xab2. \u041f\u041b\u0410\u0412\u041a\u0410\xbb!")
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
                p.drawText(wx0 + 36, wy0 + 246, "\u0416\u0418\u0412\u0410\u042f \u0421\u0422\u0420\u041e\u041a\u0410 \u041a\u041e\u0414\u0410 PEKAP:")
                p.drawText(wx0 + 36, wy0 + 266, f"> {code_str}_")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[\u041f\u0420\u041e\u0411\u0415\u041b] \u0414\u041e\u0411\u0410\u0412\u0418\u0422\u042c \u0421\u041b\u041e\u0412\u041e   |   [BACKSPACE] \u0421\u0422\u0415\u0420\u0415\u0422\u042c   |   [ENTER] \u0417\u0410\u041f\u0423\u0421\u0422\u0418\u0422\u042c \u041a\u041e\u0414")
            else:
                p.drawRect(QRectF(wx0 + 28, wy0 + 58, 250, 150))
                p.drawText(QRectF(wx0 + 28, wy0 + 66, 250, 22), Qt.AlignCenter, "\u0422\u0412\u041e\u0401 \u0421\u041b\u041e\u0412\u041e [A / D]")
                p.drawText(QRectF(wx0 + 28, wy0 + 96, 250, 32), Qt.AlignCenter, f"<  {self.wb_my_word or '---'}  >")
                cur_fn = self.voyage_words.get(self.wb_my_word, "\u0447\u0438\u0441\u0442\u043e\u0435 (\u043f\u0443\u0441\u0442\u043e)")
                p.drawText(QRectF(wx0 + 34, wy0 + 132, 238, 34), Qt.AlignCenter | Qt.TextWordWrap, cur_fn)
                p.drawText(QRectF(wx0 + 28, wy0 + 174, 250, 22), Qt.AlignCenter, "[N] \u2014 \u0421\u041e\u0417\u0414\u0410\u0422\u042c \u041d\u041e\u0412\u041e\u0415 \u0421\u041b\u041e\u0412\u041e")
                p.drawText(QRectF(wx0 + 285, wy0 + 115, 70, 30), Qt.AlignCenter, "<<<")
                p.drawRect(QRectF(wx0 + 362, wy0 + 58, 290, 195))
                p.drawText(QRectF(wx0 + 362, wy0 + 66, 290, 22), Qt.AlignCenter, f"\u041e\u0427\u0418\u0429\u0415\u041d\u041d\u042b\u0415 \u041a\u0420\u0418\u0421\u0422\u0410\u041b\u041b\u042b ({len(self.base_storage)}) [W/S]")
                if not self.base_storage:
                    p.drawText(QRectF(wx0 + 362, wy0 + 135, 290, 30), Qt.AlignCenter, "\u041e\u0447\u0438\u0441\u0442\u0438 \u043c\u0435\u0442\u0430\u043b\u043b\u043e\u043b\u043e\u043c \u0432\u043e \u0432\u043a\u043b\u0430\u0434\u043a\u0435 1!")
                else:
                    for i_b, item in enumerate(self.base_storage[:5]):
                        yy = wy0 + 105 + i_b * 26
                        if i_b == self.wb_sel_idx:
                            p.fillRect(QRectF(wx0 + 372, yy - 16, 270, 22), fg)
                            p.setPen(QPen(bg, 1)); p.drawText(wx0 + 380, yy, f"> {item['func']}"); p.setPen(QPen(fg, 1))
                        else: p.drawText(wx0 + 380, yy, f"  {item['func']}")
                if getattr(self, "wb_new_mode", False):
                    p.fillRect(QRectF(wx0 + 110, wy0 + 215, ww - 220, 44), bg); p.drawRect(QRectF(wx0 + 110, wy0 + 215, ww - 220, 44))
                    p.drawText(QRectF(wx0 + 120, wy0 + 215, ww - 240, 44), Qt.AlignCenter, f"\u0412\u041f\u0418\u0428\u0418 \u041d\u041e\u0412\u041e\u0415 \u0421\u041b\u041e\u0412\u041e [ENTER]: {getattr(self, 'wb_new_buf', '')}_")
                p.drawLine(wx0 + 20, wy0 + 290, wx0 + ww - 20, wy0 + 290)
                p.drawText(QRectF(wx0, wy0 + 302, ww, 24), Qt.AlignCenter, "[ENTER] \u0412\u041f\u041b\u0410\u0412\u0418\u0422\u042c   |   [X] \u0420\u0410\u0421\u041f\u041b\u0410\u0412\u0418\u0422\u042c   |   [M] 10 \u041f\u041e\u0412\u0422\u041e\u0420\u041e\u041a -> +1 SP   |   [F] \u0417\u0410\u041a\u0420\u042b\u0422\u042c")
            wfl = getattr(self, "wb_flash", 0)
            if wfl > 0:
                p.fillRect(QRectF(wx0 + 4, wy0 + 4, ww - 8, wh - 8), QColor(fg.red(), fg.green(), fg.blue(), min(210, wfl * 4)))
            if self.wb_msg:
                if wfl > 0:
                    p.fillRect(QRectF(wx0 + 35, wy0 + 334, ww - 70, 88), fg); p.setPen(QPen(bg, 2))
                    p.drawText(QRectF(wx0 + 45, wy0 + 340, ww - 90, 76), Qt.AlignCenter | Qt.TextWordWrap, self.wb_msg); p.setPen(QPen(fg, 1))
                else: p.drawText(QRectF(wx0 + 20, wy0 + 342, ww - 40, 65), Qt.AlignCenter | Qt.TextWordWrap, self.wb_msg)

from PySide6.QtGui import QSyntaxHighlighter, QTextCharFormat

class PekapWorld3D(QOpenGLWidget):
    def __init__(self, code, rules_list):
        super().__init__()
        from PySide6.QtGui import QSurfaceFormat
        _fmt_3d = QSurfaceFormat()
        _fmt_3d.setDepthBufferSize(24)
        _fmt_3d.setStencilBufferSize(8)
        _fmt_3d.setSamples(4)
        self.setFormat(_fmt_3d)
        import math
        self.math = math
        self.setWindowTitle("PEKAP 3D — Unreal Mannequin & ZOGL")
        self.resize(1000, 700)
        self.setFocusPolicy(Qt.StrongFocus)
        self.setMouseTracking(True)
        self.rules_list = rules_list
        self.objs = []
        self.vars = {}
        self.event_hooks = []
        self.timeline = []
        self.hamal_anims = []
        self.hud_prints = []
        self.hud_buttons = []
        self.keys = set()
        self.scan_keys = set()
        self.cursor_locked = True
        self.cam_x = 0.0
        self.cam_y = 160.0
        self.cam_z = -380.0
        self.cam_yaw = 0.0
        self.cam_pitch = -0.20
        self.cam_speed = 14.0
        self.cam_dist = 240.0
        self._blog_wheel_zoom = False
        self.follow_chel = False
        self.chel = None
        self.selected_3d_obj = None
        self.keys.clear()
        self.scan_keys.clear()
        self._last_mvp = None
        self.blogs = {}
        self.active_blog = None
        self.bg_color = "#000000"
        self.vamz_col = {}
        self.vamz_tex = {}
        self.collision_sounds = []
        self._gl_tex_cache = {}
        self._chel_3d_binds = {}
        self.start_time = time.monotonic()
        self._parse_3d_code(code)
        if self.chel is not None and self.active_blog is not None and self.active_blog.get('target') == 'chel':
            self.follow_chel = True
        self._lock_mouse(True)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(16)

    def _lock_mouse(self, lock):
        from PySide6.QtGui import QCursor, QPixmap
        self.cursor_locked = bool(lock)
        while QApplication.overrideCursor() is not None:
            QApplication.restoreOverrideCursor()
        if self.cursor_locked:
            if not hasattr(self, "_empty_cur"):
                pm_e = QPixmap(1, 1)
                pm_e.fill(Qt.transparent)
                self._empty_cur = QCursor(pm_e)
            QApplication.setOverrideCursor(self._empty_cur)
            self.setCursor(self._empty_cur)
            QCursor.setPos(self.mapToGlobal(self.rect().center()))
        else:
            self.unsetCursor()
            self.setCursor(Qt.ArrowCursor)
            self._free_mouse_pos = QPointF(self.mapFromGlobal(QCursor.pos()))

    def _eval_lovilof_3d(self, txt):
        if "lovilof" not in txt.lower():
            return txt
        def _pick(tok):
            tl = tok.strip().lower()
            if "^" in tl:
                pts = [v.strip() for v in tl.split("^") if v.strip()]
                tl = random.choice(pts) if pts else "0"
            if "->" in tl:
                a, b = [float(v.strip()) for v in tl.split("->", 1)]
                return str(int(round(random.uniform(min(a, b), max(a, b)))))
            return tl
        def _rep(m):
            inner = re.sub(r"\s*->\s*", "->", re.sub(r"\s*\^\s*", "^", m.group(1).strip()))
            toks = [x for x in re.split(r" +", inner) if x]
            return " ".join(_pick(t) for t in toks)
        res = re.sub(r"Lovilof *\[ *(#[0-9A-Fa-f]{3,8}(?: *\^ *#[0-9A-Fa-f]{3,8})+) *\]", lambda m: random.choice([x.strip() for x in m.group(1).split("^") if x.strip()]), txt, flags=re.I)
        res = re.sub(r"Lovilof *\[ *([^\]]+?) *\]", _rep, res, flags=re.I)
        res = re.sub(r"Lovilof +(-?[0-9.]+(?: *\^ *-?[0-9.]+)+|-?[0-9.]+ *-> *-?[0-9.]+)", lambda m: _pick(m.group(1)), res, flags=re.I)
        res = re.sub(r"Lovilof +(#[0-9A-Fa-f]{3,8}(?: *\^ *#[0-9A-Fa-f]{3,8})+)", lambda m: random.choice([x.strip() for x in m.group(1).split("^") if x.strip()]), res, flags=re.I)
        return res

    def _extract_block_macros_3d(self, code):
        if not hasattr(self, "macros"):
            self.macros = {}
        out_lines = []
        in_mac = None
        buf = []
        for raw_l in code.splitlines():
            st = raw_l.strip()
            if in_mac is not None:
                if st == "_":
                    joined = self._join_macro_lines(buf)
                    self.macros[in_mac] = joined
                    in_mac = None
                    buf = []
                else:
                    buf.append(st)
                continue
            m_open = re.match(r"^(_[^_\s][^_]*_)(?:\s*=\s*(.*))?$", st) or re.match(r"^([A-Za-z\u0410-\u042f\u0430-\u044f][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*)\s*=\s*(.+)$", st)
            if m_open and m_open.group(2) is not None and not m_open.group(1).startswith("_"):
                rhs_chk3 = m_open.group(2).strip()
                if not re.match(r"^(?:Ped|Pid|Dip|Pektin|Vamz|Seksha|pska|Kropid|Hamal|Reped|fbx|nemig)\b", rhs_chk3, re.I):
                    m_open = None
            if m_open:
                m_key = m_open.group(1).strip().lower()
                tail_o = (m_open.group(2) or "").strip()
                if m_open.group(2) is not None and tail_o:
                    self.macros[m_key] = tail_o
                else:
                    in_mac = m_key
                    buf = []
                continue
            out_lines.append(raw_l)
        if in_mac is not None and buf:
            self.macros[in_mac] = self._join_macro_lines(buf)
        return "\n".join(out_lines)

    def _parse_3d_code(self, code):
        self.objs.clear()
        self._xray_zones_3d = []
        self.chel = None
        self.blogs = {}
        self.active_blog = None
        self.bg_color = "#000000"
        self.vamz_col = {}
        self.vamz_tex = {}
        self.collision_sounds = []
        self._gl_tex_cache = {}
        self.event_hooks.clear()
        self.else_hooks_3d = []
        self._cd_3d = {}
        self._blog_wheel_zoom = False
        self.timeline.clear()
        self.hamal_anims.clear()
        self.hud_prints.clear()
        self._chel_3d_binds = {}
        self.rooms_3d = {}
        self.current_room_3d = ""
        if not hasattr(self, "macros"):
            self.macros = {}
        code = _pekap_unfold_bags(code, getattr(self, '_bags_dir', ''))
        code = self._extract_block_macros_3d(code)

        global_lns = []
        cur_rm = None
        cur_rm_lns = []
        for raw_ln in code.splitlines():
            m_rm3 = re.match(r"^\s*Psianuna\s*\(\s*([^)]+?)\s*\)(.*)$", raw_ln.strip(), re.I)
            if m_rm3:
                if cur_rm is not None:
                    self.rooms_3d[cur_rm.lower()] = (cur_rm, cur_rm_lns)
                cur_rm = m_rm3.group(1).strip()
                cur_rm_lns = []
                tail_r3 = m_rm3.group(2).strip().lstrip("{").strip()
                if tail_r3:
                    cur_rm_lns.append(tail_r3)
            elif cur_rm is not None:
                if raw_ln.strip() == "}":
                    continue
                cur_rm_lns.append(raw_ln)
            else:
                global_lns.append(raw_ln)
        if cur_rm is not None:
            self.rooms_3d[cur_rm.lower()] = (cur_rm, cur_rm_lns)

        for raw_ln in global_lns:
            self.schedule_3d_line(raw_ln)
        if self.rooms_3d:
            first_rm = next(iter(self.rooms_3d.keys()))
            self.enter_3d_room(first_rm, combined=False)

    def enter_3d_room(self, room_name, combined=False):
        rk = room_name.strip().strip("()").strip().lower()
        if rk not in getattr(self, "rooms_3d", {}):
            return
        orig_nm, r_lines = self.rooms_3d[rk]
        if self.current_room_3d.lower() == rk:
            return
        self.current_room_3d = orig_nm
        if not combined:
            # Обычный переход на новый уровень: старая комната очищается, но переносим шары двери (если заданы) для красивого разлёта!
            door_balls = [o for o in self.objs if o.get("_portal_door_ball") or o.get("_morph_target_obj") is not None]
            keep_chel = self.chel
            self.objs.clear()
            self._xray_zones_3d = []
            self.event_hooks.clear()
            self.else_hooks_3d = []
            self._cd_3d = {}
            self.timeline.clear()
            self.hamal_anims.clear()
            if keep_chel is not None:
                self.objs.append(keep_chel)
            self.objs.extend(door_balls)
        for rl in r_lines:
            self.schedule_3d_line(rl)
        self.update()

    def schedule_3d_line(self, raw_ln):
        ln = _pekap_normalize_free_syntax(raw_ln).strip()
        if not ln or ln.startswith("//"):
            return
        m_mac_def3 = re.match(r"^(_[^_]+_)\s*=\s*(.+)$", ln)
        if m_mac_def3:
            if not hasattr(self, "macros"):
                self.macros = {}
            self.macros[m_mac_def3.group(1).strip().lower()] = m_mac_def3.group(2).strip()
            return
        m_mac_call3 = re.match(r"^(?:(?:Ped|Dip)\s+)?(_[^_]+_)(?:/(\d+))?(?:\s+(\[[^\]]+\]))?\s*$", ln, re.I)
        if m_mac_call3 and m_mac_call3.group(1).lower() in getattr(self, "macros", {}):
            m_nm3 = m_mac_call3.group(1).lower()
            explicit_idx = int(m_mac_call3.group(2)) if m_mac_call3.group(2) else None
            body_m = self.macros[m_nm3]
            if m_mac_call3.group(3):
                mx_c, my_c, mz_c = self._parse_3d_xyz(m_mac_call3.group(3), 0.0, 20.0, 0.0)
                body_m = re.sub(r"\[\s*ip\s+an\s+k\s*\]", f"[ip {int(mx_c)} an {int(mz_c)} K {int(my_c)}]", body_m, flags=re.I)
            self._macro_inst_seq = getattr(self, "_macro_inst_seq", 0) + 1
            inst_id = explicit_idx if explicit_idx is not None else self._macro_inst_seq
            before_cnt = len(self.objs)
            self._cur_macro_ctx = (m_nm3, inst_id)
            try:
                t_acc = 0.0
                now_m = time.monotonic()
                parts_m = re.split(r"(\b(?:dipaut|seksha)\s*\(\s*[0-9.]+\s*\)|,\s*(?=(?:Ped|Pid|Dip|Pektin|Ako|Vamz|Kropid|_[^_]+_)\b))", body_m, flags=re.I)
                for pm in parts_m:
                    ps = (pm or "").strip().lstrip(",").strip()
                    if not ps:
                        continue
                    mp_m = re.match(r"^(dipaut|seksha)\s*\(\s*([0-9.]+)\s*\)$", ps, re.I)
                    if mp_m:
                        vp = float(mp_m.group(2))
                        t_acc = vp if mp_m.group(1).lower() == "seksha" else (t_acc + vp)
                    elif t_acc <= 0.001:
                        if re.match(r"^(?:(?:Ped|Dip)\s+)?_[^_]+_(?:/\d+)?(?:\s+\[[^\]]+\])?\s*$", ps, re.I):
                            self.schedule_3d_line(ps)
                        else:
                            self._exec_3d_line(ps)
                    else:
                        self.timeline.append([now_m + t_acc, f"__MACCTX_{m_nm3}_{inst_id}__ {ps}"])
            finally:
                self._cur_macro_ctx = None
            for _no in self.objs[before_cnt:]:
                _no["_macro_name"] = m_nm3
                _no["_macro_inst"] = inst_id
                if m_mac_call3.group(3) and abs(_no["x"]) < 250.0 and abs(_no["z"]) < 250.0 and (abs(mx_c) > 300.0 or abs(mz_c) > 300.0):
                    _no["x"] += mx_c
                    _no["z"] += mz_c
            return
        m_mctx = re.match(r"^__MACCTX_(_[^_]+_)_(\d+)__\s+(.+)$", ln)
        if m_mctx:
            mc_nm, mc_id = m_mctx.group(1), int(m_mctx.group(2))
            self._cur_macro_ctx = (mc_nm, mc_id)
            b_cnt_t = len(self.objs)
            try:
                _sub_s = m_mctx.group(3).strip()
                if re.match(r"^(?:(?:Ped|Dip)\s+)?_[^_]+_(?:/\d+)?(?:\s+\[[^\]]+\])?\s*$", _sub_s, re.I):
                    self.schedule_3d_line(_sub_s)
                else:
                    self._exec_3d_line(_sub_s)
            finally:
                self._cur_macro_ctx = None
            for _no_t in self.objs[b_cnt_t:]:
                _no_t["_macro_name"] = mc_nm
                _no_t["_macro_inst"] = mc_id
            return
        is_rep_spawn = False
        if ln.startswith("__REPED3D__ "):
            is_rep_spawn = True
            ln = ln[12:].strip()
        m_rep = re.search(r"(?:^|\s)Reped(?:\s+(\d+))?(?:\s*\(\s*([0-9.]+)\s*\))?\s*$", ln, re.I)
        if m_rep and m_rep.start() > 0 and "krippped" not in ln.lower():
            rep_cnt = int(m_rep.group(1)) if m_rep.group(1) else 1
            body = re.sub(r"^Reped\s*", "", ln[:m_rep.start()].strip(), flags=re.I).strip()
            m_dp_r = re.search(r"\b(?:dipaut|seksha)\s*\(\s*([0-9.]+)\s*\)", body, re.I)
            step_d = float(m_rep.group(2)) if m_rep.group(2) else (float(m_dp_r.group(1)) if m_dp_r else 0.06)
            body = re.sub(r"\s*\b(?:dipaut|seksha)\s*\(\s*[0-9.]+\s*\)\s*", " ", body, flags=re.I).strip()
            now_t = time.monotonic()
            for idx_r in range(max(1, rep_cnt)):
                if idx_r == 0 or step_d <= 0.001:
                    self.schedule_3d_line(f"__REPED3D__ {body}")
                else:
                    self.timeline.append([now_t + idx_r * step_d, f"__REPED3D__ {body}"])
            return
        self._last_raw_3d_ln = ln
        if re.match(r"^Ped\s+Chelandgo\b", ln, re.I):
            self._exec_3d_line(ln, is_rep_spawn=is_rep_spawn)
            return
        if not ln.lower().startswith("pska"):
            ln = self._eval_lovilof_3d(ln)
        else:
            m_ev = re.match(r"^pska\s+-(.+)-(?=\s*(?:Seksha|top\s*top)\b)\s*(?:Seksha\s*\(\s*([^)]+)\s*\)\s*)?top\s*top\s+(.+)$", ln, re.I)
            if m_ev:
                ev_c, d_s, act_raw = m_ev.group(1).strip(), m_ev.group(2), m_ev.group(3).strip()
                parts_v = re.split(r"\s+varysh\s+", act_raw, maxsplit=1, flags=re.I)
                act_t = f"Seksha ({d_s}) {parts_v[0].strip()}" if d_s else parts_v[0].strip()
                act_f = parts_v[1].strip() if len(parts_v) > 1 else ""
                m_cs_p = re.match(r"^(\S+)\s*~>\s*(\S+)$", ev_c)
                m_ks_p = re.search(r"\bkrippped\s*:?\s*(?:\"([^\"]+)\"|'([^']+)'|(\S+))(?:\s+(\d+(?:\.\d+)?)\s*%)?", act_t, re.I)
                if m_cs_p and m_ks_p and "chel" not in ev_c.lower():
                    if not hasattr(self, "collision_sounds"): self.collision_sounds = []
                    sp_p = _resolve_pekap_photo((m_ks_p.group(1) or m_ks_p.group(2) or m_ks_p.group(3) or "").strip())
                    vm_p = (float(m_ks_p.group(4)) / 100.0) if m_ks_p.group(4) else 1.0
                    self.collision_sounds.append((m_cs_p.group(1).strip().lower(), m_cs_p.group(2).strip().lower(), sp_p, vm_p))
                    return
                self.event_hooks.append((ev_c, act_t))
                if act_f:
                    if not hasattr(self, "else_hooks_3d"): self.else_hooks_3d = []
                    self.else_hooks_3d.append((ev_c, act_t, act_f))
            return
        # Единый разбор цепочек с запятыми "," и паузами dipaut (N) / Seksha (N) в 3D
        if re.search(r"\b(?:dipaut|seksha)\s*\(", ln, re.I):
            toks_d = re.split(r"(\b(?:dipaut|seksha)\s*\(\s*[0-9.]+\s*\)|\s*,\s*(?=(?:Ped|Pid|Dip|Pektin|Ako|Vamz|Kropid|_[^_]+_)\b))", ln, flags=re.I)
            cur_delay = 0.0
            now_d = time.monotonic()
            for tk_d in toks_d:
                tk_s = (tk_d or "").strip().lstrip(",").strip()
                if not tk_s:
                    continue
                m_pause = re.match(r"^(dipaut|seksha)\s*\(\s*([0-9.]+)\s*\)$", tk_s, re.I)
                if m_pause:
                    val_p = float(m_pause.group(2))
                    cur_delay = val_p if m_pause.group(1).lower() == "seksha" else (cur_delay + val_p)
                else:
                    if cur_delay <= 0.001:
                        self._exec_3d_line(tk_s, is_rep_spawn=is_rep_spawn)
                    else:
                        self.timeline.append([now_d + cur_delay, (f"__MACCTX_{self._cur_macro_ctx[0]}_{self._cur_macro_ctx[1]}__ " + tk_s) if getattr(self, "_cur_macro_ctx", None) else tk_s])
            return
        parts = [x.lstrip(",").strip() for x in re.split(r"\s*,\s*(?=(?:Dip|Ped|Pid|Ako|Vamz|Pektin|Kropid|ReKropid|Re|pska|Seksha|dipaut|_[^_]+_)\b)", ln, flags=re.I) if x.strip()]
        for p in parts:
            self._exec_3d_line(p, is_rep_spawn=is_rep_spawn)

    def _check_force_expr(self, cur_s, op_s, req_s):
        if op_s == ">": return cur_s > req_s
        if op_s == ">=": return cur_s >= req_s
        if op_s == "<": return cur_s < req_s
        if op_s == "<=": return cur_s <= req_s
        return abs(cur_s - req_s) < 1e-4

    def _sum_force_on_target(self, sb, src_filter=""):
        total_s = 0.0
        sf = src_filter.strip().lower()
        for sa in self.objs:
            if sa is sb or sa.get("kind") in ("chel", "lusjura", "raoba", "kovirnez"):
                continue
            # Не считаем статические стены и полы (считаем только физические объекты/шары с jbou > 0 или явно указанный тег)
            if not sf and float(sa.get("jbou", 0.0)) <= 0.0:
                continue
            if sf and not (sa["tag"].lower() == sf or sa["kind"].lower() == sf):
                continue
            if (abs(sa["x"] - sb["x"]) <= (sa["w"] + sb["w"]) * 0.48 and
                abs(sa["z"] - sb["z"]) <= (sa["d"] + sb["d"]) * 0.48 and
                sa["y"] + sa["h"] + 10.0 >= sb["y"] and sa["y"] - 10.0 <= sb["y"] + sb["h"]):
                total_s += float(sa.get("s_val", 1.0))
        return total_s

    def _raycast_aim_3d(self, max_dist, target_tag=""):
        if self.chel is None:
            return None
        cp_b = self.math.cos(self.cam_pitch)
        sp_b = self.math.sin(self.cam_pitch)
        sy_b = self.math.sin(self.cam_yaw)
        cy_b = self.math.cos(self.cam_yaw)

        dx_r = -sy_b * cp_b
        dy_r = sp_b
        dz_r = cy_b * cp_b

        if getattr(self, "cam_dist", 240.0) < 42.0:
            ox_r, oy_r, oz_r = float(self.cam_x), float(self.cam_y), float(self.cam_z)
        else:
            ox_r = float(self.chel["x"])
            oy_r = float(self.chel["y"]) + float(self.chel["h"]) * 0.78
            oz_r = float(self.chel["z"])

        tgt_l = target_tag.strip().lower()
        first_hit_ob = None
        first_hit_t = float(max_dist)

        for ob_any in self.objs:
            if ob_any is self.chel or ob_any.get("invisible", False) or ob_any["kind"] in ("lusjura", "raoba", "kovirnez"):
                continue
            is_tgt = bool(tgt_l) and (ob_any["tag"].lower() == tgt_l or ob_any["kind"].lower() == tgt_l)
            if not ob_any.get("solid", True) and not is_tgt:
                continue

            if ob_any["kind"] == "bis":
                r_sp = float(ob_any["w"]) * 0.5
                cx_s, cy_s, cz_s = float(ob_any["x"]), float(ob_any["y"]) + r_sp, float(ob_any["z"])
                ocx, ocy, ocz = ox_r - cx_s, oy_r - cy_s, oz_r - cz_s
                b_c = ocx * dx_r + ocy * dy_r + ocz * dz_r
                c_c = (ocx * ocx + ocy * ocy + ocz * ocz) - r_sp * r_sp
                disc = b_c * b_c - c_c
                if disc >= 0.0:
                    sq_d = self.math.sqrt(disc)
                    t1_s = -b_c - sq_d
                    t2_s = -b_c + sq_d
                    if t2_s > 0.05:
                        t_hit = max(0.0, t1_s)
                        if t_hit < first_hit_t:
                            first_hit_t = t_hit
                            first_hit_ob = ob_any
            elif ob_any["kind"] == "pekbatch" and abs(float(ob_any.get("rx", 0.0))) < 1e-4 and abs(float(ob_any.get("rz", 0.0))) < 1e-4:
                # Точное пересечение луча с вертикальным цилиндром (кнопкой/бочкой pekbatch)
                rx_c = max(1.0, float(ob_any["w"]) * 0.5)
                rz_c = max(1.0, float(ob_any["d"]) * 0.5)
                y0_c, y1_c = float(ob_any["y"]), float(ob_any["y"]) + float(ob_any["h"])
                cx_c, cz_c = float(ob_any["x"]), float(ob_any["z"])
                ocx, ocz = (ox_r - cx_c) / rx_c, (oz_r - cz_c) / rz_c
                rdx, rdz = dx_r / rx_c, dz_r / rz_c
                a_q = rdx * rdx + rdz * rdz
                b_q = 2.0 * (ocx * rdx + ocz * rdz)
                c_q = ocx * ocx + ocz * ocz - 1.0
                t_cand = []
                if a_q > 1e-8:
                    disc_c = b_q * b_q - 4.0 * a_q * c_q
                    if disc_c >= 0.0:
                        sq_c = self.math.sqrt(disc_c)
                        for tc in ((-b_q - sq_c) / (2.0 * a_q), (-b_q + sq_c) / (2.0 * a_q)):
                            if tc >= 0.0:
                                yh = oy_r + dy_r * tc
                                if y0_c <= yh <= y1_c:
                                    t_cand.append(tc)
                if abs(dy_r) > 1e-6:
                    for y_cap in (y0_c, y1_c):
                        tc = (y_cap - oy_r) / dy_r
                        if tc >= 0.0:
                            xh = (ox_r + dx_r * tc - cx_c) / rx_c
                            zh = (oz_r + dz_r * tc - cz_c) / rz_c
                            if (xh * xh + zh * zh) <= 1.0:
                                t_cand.append(tc)
                # Проверяем также, не находится ли сам глаз камеры внутри этого цилиндра
                in_xz = (((ox_r - cx_c) / rx_c) ** 2 + ((oz_r - cz_c) / rz_c) ** 2) <= 1.0
                if in_xz and (y0_c <= oy_r <= y1_c):
                    t_cand.append(0.0)
                if t_cand:
                    t_hit = max(0.0, min(t_cand))
                    if t_hit < first_hit_t:
                        first_hit_t = t_hit
                        first_hit_ob = ob_any
            else:
                min_x, max_x = ob_any["x"] - ob_any["w"] * 0.5, ob_any["x"] + ob_any["w"] * 0.5
                min_y, max_y = ob_any["y"], ob_any["y"] + ob_any["h"]
                min_z, max_z = ob_any["z"] - ob_any["d"] * 0.5, ob_any["z"] + ob_any["d"] * 0.5
                tmin, tmax = -1e9, 1e9
                ok_r = True
                for o_v, d_v, b0, b1 in ((ox_r, dx_r, min_x, max_x), (oy_r, dy_r, min_y, max_y), (oz_r, dz_r, min_z, max_z)):
                    if abs(d_v) < 1e-6:
                        if o_v < b0 or o_v > b1:
                            ok_r = False
                            break
                    else:
                        t1, t2 = (b0 - o_v) / d_v, (b1 - o_v) / d_v
                        if t1 > t2:
                            t1, t2 = t2, t1
                        tmin, tmax = max(tmin, t1), min(tmax, t2)
                        if tmin > tmax:
                            ok_r = False
                            break
                if ok_r and tmax > 0.05:
                    t_hit = max(0.0, tmin)
                    if t_hit < first_hit_t:
                        first_hit_t = t_hit
                        first_hit_ob = ob_any

        if first_hit_ob is None:
            return None
        # Пошаговая проверка всего отрезка луча от глаз игрока до точки касания кнопки (шаг 2.0 пикс.):
        # если на пути или в самой точке касания есть любой другой твёрдый блок/цилиндр/пол — кнопка закрыта!
        steps_m = max(2, int(first_hit_t / 2.0) + 1)
        for st_i in range(1, steps_m + 1):
            t_cur = first_hit_t * (st_i / float(steps_m))
            px_h = ox_r + dx_r * t_cur
            py_h = oy_r + dy_r * t_cur
            pz_h = oz_r + dz_r * t_cur
            for ob_occ in self.objs:
                if ob_occ is first_hit_ob or ob_occ is self.chel or ob_occ.get("invisible", False):
                    continue
                if not ob_occ.get("solid", True) or ob_occ["kind"] in ("lusjura", "raoba", "kovirnez"):
                    continue
                if ob_occ["kind"] == "pekbatch" and abs(float(ob_occ.get("rx", 0.0))) < 1e-4 and abs(float(ob_occ.get("rz", 0.0))) < 1e-4:
                    rx_o = max(1.0, float(ob_occ["w"]) * 0.5)
                    rz_o = max(1.0, float(ob_occ["d"]) * 0.5)
                    in_c = (((px_h - float(ob_occ["x"])) / rx_o) ** 2 + ((pz_h - float(ob_occ["z"])) / rz_o) ** 2) <= 1.001
                    if in_c and (float(ob_occ["y"]) <= py_h <= float(ob_occ["y"]) + float(ob_occ["h"])):
                        return None
                elif ob_occ["kind"] == "bis":
                    r_bo = float(ob_occ["w"]) * 0.5
                    if self.math.hypot(px_h - float(ob_occ["x"]), py_h - (float(ob_occ["y"]) + r_bo), pz_h - float(ob_occ["z"])) <= r_bo:
                        return None
                else:
                    bx0, bx1 = float(ob_occ["x"]) - float(ob_occ["w"]) * 0.5, float(ob_occ["x"]) + float(ob_occ["w"]) * 0.5
                    by0, by1 = float(ob_occ["y"]), float(ob_occ["y"]) + float(ob_occ["h"])
                    bz0, bz1 = float(ob_occ["z"]) - float(ob_occ["d"]) * 0.5, float(ob_occ["z"]) + float(ob_occ["d"]) * 0.5
                    if bx0 <= px_h <= bx1 and by0 <= py_h <= by1 and bz0 <= pz_h <= bz1:
                        return None
        return first_hit_ob

    def _find_3d_objs(self, tag_q):
        tl = tag_q.strip().lower()
        if "/" in tl:
            return [o for o in self.objs if o["tag"].lower() == tl]
        return [o for o in self.objs if o["tag"].lower().split("/")[0] == tl]

    def _parse_3d_xyz(self, txt, def_x=0.0, def_y=0.0, def_z=0.0):
        m_br = re.search(r"\[\s*([^\]]+?)\s*\]", txt)
        if not m_br:
            return def_x, def_y, def_z
        inner = m_br.group(1).strip()
        if any(k in inner.lower() for k in ("ip", "an", "k")):
            mx = re.search(r"(?:^|\s)ip\s+(-?[0-9.]+)", inner, re.I)
            man = re.search(r"(?:^|\s)an\s+(-?[0-9.]+)", inner, re.I)
            mk = re.search(r"(?:^|\s)k\s+(-?[0-9.]+)", inner, re.I)
            return (float(mx.group(1)) if mx else def_x,
                    float(mk.group(1)) if mk else def_y,
                    float(man.group(1)) if man else def_z)
        nums = re.findall(r"-?[0-9.]+", inner)
        x = float(nums[0]) if len(nums) >= 1 else def_x
        z_depth = float(nums[1]) if len(nums) >= 2 else def_z
        y_height = float(nums[2]) if len(nums) >= 3 else def_y
        return x, y_height, z_depth

    def _open_vijma_at_origin(self, origin_xyz=None):
        import sys as _sys_v
        if r"D:\PEKAP" not in _sys_v.path:
            _sys_v.path.insert(0, r"D:\PEKAP")
        from pekap_vijma_3d import PekapVijma3D
        ox, oy, oz = origin_xyz if origin_xyz is not None else getattr(self, "_vijma_origin", (0.0, 20.0, 0.0))
        self._vijma_origin = (float(ox), float(oy), float(oz))
        self._lock_mouse(False)

        def _on_fbx_in_world(fbx_fp):
            px0, py0, pz0 = getattr(self, "_vijma_origin", (0.0, 20.0, 0.0))
            tag_new = f"pekstand/{sum(1 for o in self.objs if o['kind'] == 'pekstand') + 1}"
            self.objs.append({
                "kind": "pekstand", "tag": tag_new,
                "x": px0, "y": py0, "z": pz0,
                "w": 120.0, "h": 120.0, "d": 120.0,
                "color": "#cbd5e1", "tex_path": "", "fbx_path": fbx_fp, "alpha": 1.0,
                "rx": 0.0, "ry": 0.0, "rz": 0.0,
                "solid": True, "keep_solid": False,
                "brightness": 1.0, "light_radius": 0.0,
                "vx": 0.0, "vy": 0.0, "vz": 0.0,
                "jbou": 0.0, "jbou_cap_y": None, "walk_phase": 0.0, "yaw": 0.0
            })
            st_win = getattr(self, "studio_win", None)
            if st_win is not None and hasattr(st_win, "code_box"):
                st_win.code_box.append(f'\n// Модель из Pedmirvijma (Точка 0: [ip {int(round(px0))} an {int(round(pz0))} K {int(round(py0))}]):\nPed {tag_new} [ip {int(round(px0))} an {int(round(pz0))} K {int(round(py0))}] ip 120 an 120 K 120 zogl\nPektin {tag_new} "{fbx_fp}"')
                st_win.save_all()
            self.update()

        if getattr(self, "_vijma_win", None) is not None:
            try:
                self._vijma_win.close()
            except Exception:
                pass
        self._vijma_win = PekapVijma3D(on_export_insert=_on_fbx_in_world)
        self._vijma_win.setWindowTitle(f"PEKAP VIJMA 3D — Точка 0: [ip {int(round(ox))} | an {int(round(oz))} | K {int(round(oy))}]")
        self._vijma_win.show()

    def _exec_3d_line(self, cl, is_rep_spawn=False):
        if not cl: return
        m_pg3 = re.match(r"^(?:Dip\s+)?(?:Chel\s+)?pereGrand(?:\s+(\S+))?(?:\s+(?:S|Bomkl)\s+([+-]?[0-9.]+))?\s*$", cl, re.I)
        if m_pg3:
            tg_pg = (m_pg3.group(1) or "").strip().lower()
            throw_s = float(m_pg3.group(2)) if m_pg3.group(2) else 0.0
            for ob_pg in self.objs:
                if ob_pg.get("_kropid_to") or ob_pg.get("_pekati_cfg"):
                    if not tg_pg or ob_pg["tag"].lower() == tg_pg or ob_pg["kind"].lower() == tg_pg:
                        ob_pg.pop("_kropid_to", None)
                        ob_pg.pop("_pekati_cfg", None)
                        ob_pg.pop("_grand_held_flag", None)
                        ob_pg["solid"] = ob_pg.get("_orig_solid", True)
                        if throw_s > 0.0:
                            yaw_t = self.cam_yaw if getattr(self, "cam_dist", 240.0) < 42.0 else (self.chel.get("yaw", 0.0) if self.chel else self.cam_yaw)
                            cp_t = self.math.cos(self.cam_pitch) if getattr(self, "cam_dist", 240.0) < 42.0 else 0.92
                            sp_t = self.math.sin(self.cam_pitch) if getattr(self, "cam_dist", 240.0) < 42.0 else 0.28
                            ob_pg["vx"] = -self.math.sin(yaw_t) * cp_t * throw_s
                            ob_pg["vy"] = max(3.5, sp_t * throw_s)
                            ob_pg["vz"] = self.math.cos(yaw_t) * cp_t * throw_s
                            ob_pg["_in_throw"] = True
                            if ob_pg.get("jbou", 0.0) <= 0.0:
                                ob_pg["jbou"] = 0.45
            return
        m_kr_g3 = re.match(r"^(?:Dip\s+)?Kropid\s+(\S+)\s+chel(?:_\d+)?\s+Grand(?:\s+(\[[^\]]+\]))?\s*$", cl, re.I)
        if m_kr_g3:
            tg_k3 = m_kr_g3.group(1).strip().lower()
            off_k3 = self._parse_3d_xyz(m_kr_g3.group(2), 0.0, -35.0, 185.0) if m_kr_g3.group(2) else (0.0, -35.0, 185.0)
            for ob_k3 in self._find_3d_objs(tg_k3):
                ob_k3["_orig_solid"] = ob_k3.get("solid", True)
                ob_k3["_kropid_to"] = "chel_grand"
                ob_k3["_grand_held_flag"] = True
                ob_k3["_grand_off"] = off_k3
            return
        m_pk3_follow = re.match(r"^(?:(?:Dip|Pektin|Ped)\s+)?(\S+)\s+pekati\s+(?:(zogl|nezogl)\s+)?(.+)$", cl, re.I)
        if m_pk3_follow:
            src_pk3 = m_pk3_follow.group(1).strip().lower()
            is_rz = (m_pk3_follow.group(2) or "").lower() == "zogl"
            rest_pk3 = m_pk3_follow.group(3).strip()
            m_sp_pk3 = re.search(r"\bBomkl\s+([0-9.]+)", rest_pk3, re.I)
            spd_pk3 = float(m_sp_pk3.group(1)) if m_sp_pk3 else 6.5
            clean_tgt = re.sub(r"\bBomkl\s+[0-9.]+", "", rest_pk3, flags=re.I).strip()
            has_off = "[" in clean_tgt
            off_pk3 = self._parse_3d_xyz(clean_tgt, 0.0, 0.0, 0.0) if has_off else (0.0, 0.0, 0.0)
            tgt_name3 = re.sub(r"\[[^\]]*\]", "", clean_tgt).strip().lower()
            mode_pk3 = "chel_blog" if "chel" in tgt_name3 and "blog" in tgt_name3 else ("chel_grand" if "grand" in tgt_name3 else ("point" if not tgt_name3 and has_off else "obj"))
            for ob_p3 in self._find_3d_objs(src_pk3):
                ob_p3["_orig_solid"] = ob_p3.get("solid", True)
                ob_p3["_pekati_cfg"] = {
                    "mode": mode_pk3,
                    "target": tgt_name3,
                    "speed": spd_pk3,
                    "offset": off_pk3,
                    "has_custom_off": has_off,
                    "rigid_zogl": is_rz,
                }
            return
        m_go_rm3 = re.match(r"^(?:Dip\s+)?Psianuna(?:\s+(zogl|nezogl))?\s*\(\s*([^)]+?)\s*\)$", cl, re.I)
        if m_go_rm3:
            is_comb = ((m_go_rm3.group(1) or "").lower() == "zogl")
            self.enter_3d_room(m_go_rm3.group(2), combined=is_comb)
            return
        m_dt_spin3 = re.match(r"^(?:Dip\s+)?(\S+)\s+\[\s*(?:(ip|an|k)\s+)?dt\s+(-?[0-9.]+)\s*->\s*(-?[0-9.]+)\s*\](?:\s+Bomkl\s+([0-9.]+))?\s*$", cl, re.I)
        if m_dt_spin3 and not cl.lower().startswith("ped "):
            t_sp3 = m_dt_spin3.group(1).strip().lower()
            ax_sp3 = (m_dt_spin3.group(2) or "an").lower()
            a0_sp3 = float(m_dt_spin3.group(3))
            a1_sp3 = float(m_dt_spin3.group(4))
            spd_sp3 = float(m_dt_spin3.group(5)) if m_dt_spin3.group(5) else float(self.vars.get("Bomkl", 6.0))
            for ob_s3 in self._find_3d_objs(t_sp3):
                ob_s3["_dt_spin_cfg"] = {"axis": ax_sp3, "a0": a0_sp3, "a1": a1_sp3, "spd": spd_sp3}
                if ax_sp3 == "ip": ob_s3["rx"] = a0_sp3
                elif ax_sp3 == "k": ob_s3["rz"] = a0_sp3
                else: ob_s3["ry"] = a0_sp3
            return
        m_ako3 = re.match(r"^(?:Dip\s+)?Ako(?:\s+(\S+))?\s*$", cl, re.I)
        if m_ako3:
            t_ako = (m_ako3.group(1) or "").strip().lower()
            if t_ako.startswith("kovirnez"):
                cutters = [o for o in self._find_3d_objs(t_ako) if o["kind"] == "kovirnez" and not o.get("_ako_applied", False)]
                tgt_wall = ""
            else:
                cutters = [o for o in self.objs if o["kind"] == "kovirnez" and not o.get("_ako_applied", False)]
                tgt_wall = t_ako
            for kc in cutters:
                self._apply_kovirnez_3d(kc, tgt_wall or kc.get("_kovirnez_target", ""))
                kc["show_box"] = False
                kc["_ako_applied"] = True
            self.update()
            return
        m_tp_obj3 = re.match(r"^(?:Dip\s+)?(\S+)\s+(\[[^\]]+\])\s*$", cl, re.I)
        if m_tp_obj3 and not cl.lower().startswith(("ped ", "pska ", "blog")):
            t_tp3 = m_tp_obj3.group(1).strip().lower()
            for ob_tp in self._find_3d_objs(t_tp3):
                nx_t, ny_t, nz_t = self._parse_3d_xyz(m_tp_obj3.group(2), ob_tp["x"], ob_tp["y"], ob_tp["z"])
                ob_tp["x"], ob_tp["y"], ob_tp["z"] = nx_t, ny_t, nz_t
                ob_tp["vx"] = ob_tp["vy"] = ob_tp["vz"] = 0.0
            self.update()
            return
        m_vij3 = re.match(r"^(?:Dip\s+)?Pedmirvijma(?:\s+(\S+))?(?:\s+(\[[^\]]+\]))?\s*$", cl, re.I)
        if m_vij3:
            self._vijma_pick_mode = True
            t_v3 = (m_vij3.group(1) or "").strip().lower()
            br_v3 = m_vij3.group(2) or ""
            orig_pt = None
            if br_v3:
                orig_pt = self._parse_3d_xyz(br_v3, 0.0, 20.0, 0.0)
            elif t_v3:
                f_obs = self._find_3d_objs(t_v3)
                if f_obs:
                    fo = f_obs[0]
                    orig_pt = (float(fo["x"]), float(fo["y"]) + float(fo["h"]), float(fo["z"]))
            QTimer.singleShot(80, lambda pt=orig_pt: self._open_vijma_at_origin(pt))
            return
        # Стыковка слоёв и заготовок:
        #   +  -> чётко к центрам (90°, шар в шар)
        #   N  -> между шариками (в ямки / в шахматном порядке)
        #   -  -> отталкивание друг от друга
        m_mac_dock = re.search(r"^(?:Dip\s+)?(?:(Re)\s+)?(?:Vamz\s+)?(_[^_/\s]+_)(?:/(\d+))?\s*~>\s*(_[^_/\s]+_)(?:/(\d+))?\s*([+-]|[Nn])?\s*<~(.*)$", cl.strip(), re.I)
        if m_mac_dock:
            if m_mac_dock.group(1):
                self._macro_dock_rule = None
            else:
                in_sign = (m_mac_dock.group(6) or "").upper()
                tail_md = m_mac_dock.group(7) or ""
                m_smd = re.search(r"\bS\s+([0-9.]+)", tail_md, re.I)
                m_rmd = re.search(r"\bM\s*([0-9.]+)[CСcс]", tail_md, re.I)
                pol_kind = "+" if (in_sign == "+" or "+" in tail_md) else ("-" if (in_sign == "-" or "-" in tail_md) else "N")
                self._macro_dock_rule = {
                    "m1": m_mac_dock.group(2).strip().lower(),
                    "i1": int(m_mac_dock.group(3)) if m_mac_dock.group(3) else None,
                    "m2": m_mac_dock.group(4).strip().lower(),
                    "i2": int(m_mac_dock.group(5)) if m_mac_dock.group(5) else None,
                    "strength": float(m_smd.group(1)) if m_smd else 14.0,
                    "repel_dist": float(m_rmd.group(1)) if m_rmd else 180.0,
                    "polarity": pol_kind,
                    "cross_plus": (pol_kind in ("+", "N")),
                    "nest_between": (pol_kind == "N"),
                    "settled": False,
                }
            return
        # Магнитная сборка шаров (nezogl -> внутрь 1-к-1; zogl -> облепляют снаружи гроздью; bisete / sfera):
        if "~>" in cl and "<~" in cl and "zogl" not in cl.lower() and "kropid" not in cl.lower() and "jbou" not in cl.lower():
            is_re_m = bool(re.search(r"\bRe\b", cl, re.I))
            if is_re_m:
                for _o_rel in self.objs:
                    _o_rel.pop("_morph_target_obj", None)
                    _o_rel.pop("_morph_surface_mode", None)
                    _o_rel.pop("_morph_offset", None)
                    _o_rel.pop("_morph_locked", None)
                self._morph_rule = None
                self._active_door_portal = None
                return
            m_arr_m = re.search(r"^(?:(?:Vamz|Dip)\s+)?(\S+)\s*(?:sPektr\s*:?\s*(#[0-9A-Fa-f]{3,8})\s*)?~>\s*([^\s+<~-]+)(?:\s*[+-])?\s*<~(.*)$", cl, re.I)
            if m_arr_m:
                src_t = m_arr_m.group(1).strip().lower()
                src_c = (m_arr_m.group(2) or "").strip().lower()
                dst_t = m_arr_m.group(3).strip().lower()
                tail_m = m_arr_m.group(4) or ""
                m_s_v = re.search(r"\bS\s+([0-9.]+)", tail_m, re.I)
                m_dur_v = re.search(r"\(\s*([0-9]+(?:[.,][0-9]+)?)\s*\)", tail_m)
                m_b_v = re.search(r"\bBomkl\s+([0-9.]+)", tail_m, re.I)
                m_r_v = re.search(r"\bbisete\s+M\s*([0-9.]+)[CСcс]", tail_m, re.I) or re.search(r"\bM\s*([0-9.]+)[CСcс]", tail_m, re.I)
                dur_morph = float(m_dur_v.group(1).replace(",", ".")) if m_dur_v else 0.0
                spd_m = float(m_s_v.group(1)) if m_s_v else 15.0
                if m_b_v:
                    spd_m = max(spd_m, float(m_b_v.group(1)) * 2.5)
                shape_mode = "eiffel" if re.search(r"\beiffel\b", tail_m, re.I) else ("bisete" if re.search(r"\bbisete\b", tail_m, re.I) else ("sfera" if re.search(r"\bsfera\b", tail_m, re.I) else ""))
                rad_shape = float(m_r_v.group(1)) if m_r_v else 75.0
                m_ctx = getattr(self, "_cur_macro_ctx", None)

                movers = [
                    o for o in self.objs
                    if (o["tag"].lower() == src_t or o["kind"].lower() == src_t)
                    and (not src_c or str(o.get("color", "")).strip().lower() == src_c)
                    and float(o.get("alpha", 1.0)) > 0.05
                    and (not m_ctx or (o.get("_macro_name") == m_ctx[0] and o.get("_macro_inst") == m_ctx[1]))
                ]
                anchors = [
                    o for o in self.objs
                    if (o["tag"].lower() == dst_t or o["kind"].lower() == dst_t)
                    and o not in movers
                    and (not m_ctx or (o.get("_macro_name") == m_ctx[0] and o.get("_macro_inst") == m_ctx[1]))
                ]
                if not anchors or not movers:
                    return
                if hasattr(self, "_dipole_magnet_rules") and self._dipole_magnet_rules:
                    self._dipole_magnet_rules = [
                        r for r in self._dipole_magnet_rules
                        if r.get("target") not in (src_t, dst_t, src_t.split("/")[0], dst_t.split("/")[0])
                    ]
                if shape_mode in ("bisete", "sfera"):
                    core_a = anchors[0]
                    n_mv = len(movers)
                    for idx_mv, mv in enumerate(movers):
                        if shape_mode == "bisete":
                            ang = (2.0 * self.math.pi * idx_mv) / max(1, n_mv)
                            ox_m, oy_m, oz_m = self.math.cos(ang) * rad_shape, 0.0, self.math.sin(ang) * rad_shape
                        else:
                            phi = self.math.pi * (3.0 - self.math.sqrt(5.0))
                            y_u = 1.0 - (idx_mv / float(max(1, n_mv - 1))) * 2.0 if n_mv > 1 else 0.0
                            r_xy = self.math.sqrt(max(0.0, 1.0 - y_u * y_u))
                            th = phi * idx_mv
                            ox_m, oy_m, oz_m = self.math.cos(th) * r_xy * rad_shape, y_u * rad_shape, self.math.sin(th) * r_xy * rad_shape
                        mv["_morph_target_obj"] = core_a
                        mv["_morph_offset"] = (ox_m, oy_m, oz_m)
                        mv["_morph_surface_mode"] = False
                        mv["_morph_locked"] = False
                        mv["_morph_speed"] = spd_m
                        mv["vx"] = mv["vy"] = mv["vz"] = 0.0
                elif shape_mode == "eiffel":
                    core_a = anchors[0]
                    n_mv = len(movers)
                    # Строим точный 3D-силуэт Эйфелевой башни из N шаров (4 опоры -> арка -> 1-й и 2-й ярус -> шпиль)
                    pts_eiffel = []
                    # 1. Четыре изогнутые опоры (ноги) от основания до 1-го яруса (высота 0 .. 110)
                    legs_n = max(1, int(n_mv * 0.44))
                    per_leg = max(2, legs_n // 4)
                    for lx_s, lz_s in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                        for i_l in range(per_leg):
                            t_l = i_l / float(max(1, per_leg - 1))
                            spread = 76.0 * ((1.0 - t_l) ** 1.35) + 28.0
                            pts_eiffel.append((lx_s * spread, t_l * 110.0, lz_s * spread))
                    # 2. Первая смотровая площадка + декоративная арка (высота 110)
                    ring1_n = max(8, int(n_mv * 0.16))
                    side1 = max(2, ring1_n // 4)
                    for i_r in range(side1):
                        u = -30.0 + (60.0 * i_r) / max(1, side1 - 1)
                        pts_eiffel.extend([(u, 110.0, -30.0), (30.0, 110.0, u), (-u, 110.0, 30.0), (-30.0, 110.0, -u)])
                    # 3. Средняя сужающаяся секция (высота 120 .. 220)
                    mid_n = max(8, int(n_mv * 0.20))
                    per_mid = max(2, mid_n // 4)
                    for lx_s, lz_s in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                        for i_m in range(per_mid):
                            t_m = (i_m + 1) / float(per_mid)
                            sp_m = 28.0 * (1.0 - t_m * 0.52)
                            pts_eiffel.append((lx_s * sp_m, 110.0 + t_m * 110.0, lz_s * sp_m))
                    # 4. Вторая смотровая площадка (высота 220)
                    for lx_s, lz_s in ((-14.0, -14.0), (14.0, -14.0), (14.0, 14.0), (-14.0, 14.0), (0.0, -14.0), (14.0, 0.0), (0.0, 14.0), (-14.0, 0.0)):
                        pts_eiffel.append((lx_s, 220.0, lz_s))
                    # 5. Верхняя сужающаяся башня и шпиль-антенна (высота 230 .. 390)
                    rem_n = max(4, n_mv - len(pts_eiffel))
                    for i_top in range(rem_n):
                        t_tp = i_top / float(max(1, rem_n - 1))
                        y_tp = 230.0 + t_tp * 165.0
                        if t_tp < 0.65:
                            ang_tp = i_top * (self.math.pi * 0.5)
                            r_tp = max(2.0, 11.0 * (1.0 - t_tp * 1.3))
                            pts_eiffel.append((self.math.cos(ang_tp) * r_tp, y_tp, self.math.sin(ang_tp) * r_tp))
                        else:
                            pts_eiffel.append((0.0, y_tp, 0.0))
                    for idx_mv, mv in enumerate(movers):
                        ox_m, oy_m, oz_m = pts_eiffel[idx_mv % len(pts_eiffel)]
                        mv["_morph_target_obj"] = core_a
                        mv["_morph_offset"] = (ox_m, oy_m, oz_m)
                        mv["_morph_surface_mode"] = False
                        mv["_morph_locked"] = False
                        mv["_morph_speed"] = spd_m
                        mv["vx"] = mv["vy"] = mv["vz"] = 0.0
                else:
                    any_solid_anchor = any(bool(a.get("solid", True)) and a["kind"] != "bis" and float(a.get("alpha", 1.0)) > 0.05 for a in anchors)
                    if any_solid_anchor:
                        movers_sorted = sorted(movers, key=lambda o: (round(o["z"], 1), round(o["x"], 1), round(o["y"], 1)))
                        anchors_sorted = sorted(anchors, key=lambda o: (round(o["z"], 1), round(o["x"], 1), round(o["y"], 1)))
                        use_1to1 = (len(movers_sorted) == len(anchors_sorted) and len(anchors_sorted) > 1)
                        for idx_m1, mv in enumerate(movers_sorted):
                            if use_1to1:
                                best_a = anchors_sorted[idx_m1]
                            else:
                                best_a = min(anchors_sorted, key=lambda a: (a["x"] - mv["x"])**2 + (a["y"] - mv["y"])**2 + (a["z"] - mv["z"])**2)
                            mv["_morph_target_obj"] = best_a
                            mv["_morph_offset"] = (0.0, 0.0, 0.0)
                            mv["_morph_surface_mode"] = True
                            mv["_morph_locked"] = False
                            mv["_morph_speed"] = spd_m
                            if dur_morph > 0.0:
                                mv["_morph_dur"] = dur_morph
                                mv["_morph_t0"] = time.monotonic()
                                mv["_morph_start_xyz"] = (mv["x"], mv["y"], mv["z"])
                            else:
                                mv.pop("_morph_dur", None)
                            mv["vx"] = mv["vy"] = mv["vz"] = 0.0
                    else:
                        free_anchors = list(anchors)
                        for mv in movers:
                            if not free_anchors: break
                            best_a = min(free_anchors, key=lambda a: (a["x"] - mv["x"])**2 + (a["y"] - mv["y"])**2 + (a["z"] - mv["z"])**2)
                            free_anchors.remove(best_a)
                            mv["_morph_target_obj"] = best_a
                            mv["_morph_offset"] = (0.0, 0.0, 0.0)
                            mv["_morph_surface_mode"] = False
                            mv["_morph_locked"] = False
                            mv["_morph_speed"] = spd_m
                            if dur_morph > 0.0:
                                mv["_morph_dur"] = dur_morph
                                mv["_morph_t0"] = time.monotonic()
                                mv["_morph_start_xyz"] = (mv["x"], mv["y"], mv["z"])
                            else:
                                mv.pop("_morph_dur", None)
                            mv["vx"] = mv["vy"] = mv["vz"] = 0.0
                m_door_ps = re.search(r"\bPsianuna(?:\s+(zogl|nezogl))?\s*\(\s*([^)]+?)\s*\)", tail_m, re.I)
                if m_door_ps and anchors:
                    # Вычисляем центр и габариты дверного проёма по маячкам anchors (или по первому маячку)
                    ax_min = min(a["x"] for a in anchors); ax_max = max(a["x"] for a in anchors)
                    ay_min = min(a["y"] for a in anchors); ay_max = max(a["y"] for a in anchors)
                    az_min = min(a["z"] for a in anchors); az_max = max(a["z"] for a in anchors)
                    dcx = (ax_min + ax_max) * 0.5
                    dcy = ay_min
                    dcz = (az_min + az_max) * 0.5
                    door_w = max(84.0, (ax_max - ax_min) if (ax_max - ax_min) > 20.0 else 96.0)
                    door_h = max(125.0, (ay_max - ay_min) if (ay_max - ay_min) > 30.0 else 135.0)
                    # Равномерно распределяем ВСЕ шары (6, 8, 12...) по П-образному контуру двери (левый косяк -> верх -> правый косяк)
                    n_b_door = len(movers)
                    core_anc = anchors[0]
                    for idx_b, mv in enumerate(movers):
                        u_t = idx_b / float(max(1, n_b_door - 1)) if n_b_door > 1 else 0.5
                        if u_t < 0.36:
                            # Левая стойка снизу вверх
                            lt = u_t / 0.36
                            px_d = dcx - door_w * 0.5
                            py_d = dcy + lt * door_h
                        elif u_t <= 0.64:
                            # Верхняя перекладина слева направо
                            tt = (u_t - 0.36) / 0.28
                            px_d = dcx - door_w * 0.5 + tt * door_w
                            py_d = dcy + door_h
                        else:
                            # Правая стойка сверху вниз
                            rt = (u_t - 0.64) / 0.36
                            px_d = dcx + door_w * 0.5
                            py_d = dcy + (1.0 - rt) * door_h
                        mv["_morph_target_obj"] = core_anc
                        mv["_morph_offset"] = (px_d - core_anc["x"], py_d - core_anc["y"], dcz - core_anc["z"])
                        mv["_morph_surface_mode"] = False
                        mv["_morph_locked"] = False
                        mv["_morph_speed"] = spd_m
                        mv["_portal_door_ball"] = True
                        if dur_morph > 0.0:
                            mv["_morph_dur"] = dur_morph
                            mv["_morph_t0"] = time.monotonic()
                            mv["_morph_start_xyz"] = (mv["x"], mv["y"], mv["z"])

                    # Создаём невидимый проход-портал строго внутри собранной двери из шаров!
                    rm_target = m_door_ps.group(2).strip()
                    rm_comb = ((m_door_ps.group(1) or "").lower() == "zogl")
                    self._active_door_portal = {
                        "x": dcx, "y": dcy, "z": dcz,
                        "w": max(48.0, door_w - 22.0), "h": door_h, "d": 42.0,
                        "room": rm_target, "combined": rm_comb, "triggered": False
                    }
                self._morph_rule = True
                return
        # Настоящая физика дипольного магнита:
        #   Vamz bis ~> jbou + <~ S 16  -> притяжение друг к дружке
        #   Vamz bis ~> jbou <~ S 16    -> цепочки / шарниры (между)
        #   Vamz bis ~> jbou - <~ S 16  -> отталкивание друг от друга
        m_dip_cmd = re.match(r"^(?:Dip\s+)?(?:(Re)\s+)?(?:Vamz\s+)?(?:(\S+)\s+)?(?:sPektr\s*:?\s*(#[0-9A-Fa-f]{3,8})\s+)?~>\s*jbou(?:\s*([+-]))?\s*<[~\-]([^,]*)$", cl, re.I)
        if m_dip_cmd:
            if m_dip_cmd.group(1):
                self._dipole_magnet_rules = []
                self._dipole_bonds = []
            else:
                if not hasattr(self, "_dipole_magnet_rules") or self._dipole_magnet_rules is None:
                    self._dipole_magnet_rules = []
                tgt_new = (m_dip_cmd.group(2) or "bis").strip().lower()
                self._dipole_magnet_rules = [r for r in self._dipole_magnet_rules if r.get("target") != tgt_new]
                pole_mode = m_dip_cmd.group(4) or "chain"
                tail_d = m_dip_cmd.group(5) or ""
                m_sd = re.search(r"\bS\s+([0-9.]+)", tail_d, re.I)
                m_md = re.search(r"\bM\s*([0-9.]+)[CСcс]", tail_d, re.I)
                self._dipole_magnet_rules.append({
                    "target": tgt_new,
                    "color": (m_dip_cmd.group(3) or "").strip().lower(),
                    "mode": pole_mode,
                    "strength": float(m_sd.group(1)) if m_sd else 12.0,
                    "radius": float(m_md.group(1)) if m_md else 0.0,
                    "ortho_snap": bool(re.search(r"\bzogl\b", tail_d, re.I)),
                })
            return
        # Режим Неокуба: Vamz bis [sPektr #HEX] ~> Kropid <~ [S сила] (и отмена: Re Vamz ...)
        m_neo_cmd = re.match(r"^(?:Dip\s+)?(?:(Re)\s+)?(?:Vamz\s+)?(?:(\S+)\s+)?(?:sPektr\s*:?\s*(#[0-9A-Fa-f]{3,8})\s+)?~>\s*Kropid\s*<~(?:\s+S\s+([0-9.]+))?\s*$", cl, re.I)
        if m_neo_cmd:
            if m_neo_cmd.group(1):
                self._neocube_rule = None
                self._neocube_bonds = []
            else:
                self._neocube_rule = {
                    "target": (m_neo_cmd.group(2) or "bis").strip().lower(),
                    "color": (m_neo_cmd.group(3) or "").strip().lower(),
                    "strength": float(m_neo_cmd.group(4)) if m_neo_cmd.group(4) else 18.0,
                }
                if not hasattr(self, "_neocube_bonds"):
                    self._neocube_bonds = []
            return
        # Адресное притяжение по цвету (с Re впереди и без слова all):
        # Примеры: Vamz sPektr #FF1234 ~> zogl <~ S 25   |   Vamz bis sPektr #FF1234 ~> zogl <~   |   Re Vamz sPektr #FF1234 ~> zogl <~
        m_vmz_mag = re.match(r"^(?:Dip\s+)?(?:(Re)\s+)?(?:Vamz\s+)?(?:(\S+)\s+)?sPektr\s*:?\s*(#[0-9A-Fa-f]{3,8})\s*~>\s*zogl\s*<~(?:\s+S\s+([0-9.]+))?\s*$", cl, re.I)
        if m_vmz_mag:
            if m_vmz_mag.group(1):
                self._target_magnet_rule = None
            else:
                self._target_magnet_rule = {
                    "target": (m_vmz_mag.group(2) or "").strip().lower(),
                    "color": m_vmz_mag.group(3).strip().lower(),
                    "strength": float(m_vmz_mag.group(4)) if m_vmz_mag.group(4) else 10.0,
                }
            return
        m_sp_master3 = re.search(r"^(?:(?:Dip|Pektin|Vamz)\s+)?(\S+)\s+.*?sPektr\s*:?\s*(#[0-9A-Fa-f]{3,8})\b", cl, re.I)
        if m_sp_master3 and not cl.lower().startswith(("ped ", "pska ")):
            t_cs = m_sp_master3.group(1).strip().lower()
            c_cs = m_sp_master3.group(2).strip()
            if t_cs in ("pedmir", "pedmirgitik", "pedmirpromt", "pedmirpromt", "dekped", "pedmirvijma", "pedmirbotik", "botik", "pachka", "plonik", "ii", "cherknut", "all"):
                self.bg_color = c_cs
            else:
                self.vamz_col[t_cs] = c_cs
                self.vamz_tex.pop(t_cs, None)
                for ob in self._find_3d_objs(t_cs):
                    ob["color"] = c_cs
                    ob["tex_path"] = ""
            return
        m_cs_top = re.match(r"^(?:(?:Pektin|Dip|Vamz)\s+)?(\S+)\s*~>\s*(\S+)\s+.*?(?:krippped|kripped)\s*:?\s*(?:\"([^\"]+)\"|'([^']+)'|(\S+))(?:\s+(\d+(?:\.\d+)?)\s*%)?\s*$", cl, re.I)
        if m_cs_top:
            a_t = m_cs_top.group(1).strip().lower()
            b_t = m_cs_top.group(2).strip().lower()
            sp_t = _resolve_pekap_photo((m_cs_top.group(3) or m_cs_top.group(4) or m_cs_top.group(5) or "").strip())
            vm_t = (float(m_cs_top.group(6)) / 100.0) if m_cs_top.group(6) else 1.0
            if not hasattr(self, "collision_sounds"): self.collision_sounds = []
            self.collision_sounds.append((a_t, b_t, sp_t, vm_t))
            self.setWindowTitle(f"PEKAP 3D — ЗВУК: {a_t} ~> {b_t} ({int(vm_t*100)}%)")
            return
        # 1) Настройка дистанции nemig и смещения относительно цели: Blog = nemig -15 [ip -100 an 20 K 10]
        m_blog_wh = re.match(r"^(?:(?:Pektin|Dip|Vamz)\s+)?(Blog(?:/\d+)?)(?:\s+nemig)?\s+prepek\s*\(\s*([^)]+)\s*\)$", cl, re.I)
        if m_blog_wh and any(k in m_blog_wh.group(2).lower() for k in ("колес", "колёс", "wheel", "scroll")):
            self._blog_wheel_zoom = True
            return
        m_nemig = re.match(r"^(Blog(?:/\d+)?)\s*=\s*nemig(?:\s*([+-]?\s*[0-9.]+))?(.*)$", cl, re.I)
        if m_nemig:
            btag = m_nemig.group(1).lower()
            n_val = float(m_nemig.group(2).replace(" ", "")) if m_nemig.group(2) else 0.0
            rest_nm = m_nemig.group(3) or ""
            b_ob = self.blogs.setdefault(btag, {"tag": btag, "x": self.cam_x, "y": self.cam_y, "z": self.cam_z, "yaw": self.cam_yaw, "pitch": self.cam_pitch, "target": None, "nemig": 0.0, "offset": (0.0, 0.0, 0.0), "solid": False, "show_body": True})
            b_ob["nemig"] = n_val
            if "[" in rest_nm:
                ox, oy, oz = self._parse_3d_xyz(rest_nm, 0.0, 0.0, 0.0)
                b_ob["offset"] = (ox, oy, oz)
            if self.active_blog is b_ob:
                self.cam_dist = max(0.0, min(900.0, 240.0 - n_val * 10.0))
            return

        # 2) Привязка камеры Blog к персонажу/объекту: Kropid Blog Chel (или Kropid Blog/1 Chel [ip X an Y K Z])
        m_krop_blog = re.match(r"^(?:(?:Kropid|Pektin)\s+(?:(?:zogl|nezogl)\s+)?(Blog(?:/\d+)?)|(Blog(?:/\d+)?)\s+(?:(?:zogl|nezogl)\s+)?(?:Kropid|Pektin))\s+(\S+)(?:\s+Grand)?(.*)$", cl, re.I)
        if m_krop_blog:
            btag = (m_krop_blog.group(1) or m_krop_blog.group(2)).lower()
            tgt_nm = m_krop_blog.group(3).lower()
            rest_kb = m_krop_blog.group(4) or ""
            b_ob = self.blogs.setdefault(btag, {"tag": btag, "x": self.cam_x, "y": self.cam_y, "z": self.cam_z, "yaw": self.cam_yaw, "pitch": self.cam_pitch, "target": None, "nemig": 0.0, "offset": (0.0, 0.0, 0.0), "solid": False, "show_body": True})
            b_ob["target"] = tgt_nm
            m_after_ch = re.search(r"\bchel\b(.*)$", cl, re.I)
            tail_ch = m_after_ch.group(1).lower() if m_after_ch else ""
            if "zogl" in tail_ch and "nezogl" not in tail_ch:
                b_ob["show_body"] = True
            elif "nezogl" in tail_ch:
                b_ob["show_body"] = False
            before_ch = cl[:m_after_ch.start()].lower() if m_after_ch else cl.lower()
            if re.search(r"\bzogl\b", before_ch) and not re.search(r"\bnezogl\b", before_ch):
                b_ob["solid"] = True
            elif re.search(r"\bnezogl\b", before_ch):
                b_ob["solid"] = False
            if "[" in rest_kb:
                ox, oy, oz = self._parse_3d_xyz(rest_kb, 0.0, 0.0, 0.0)
                b_ob["offset"] = (ox, oy, oz)
            self.active_blog = b_ob
            self.cam_dist = max(0.0, min(900.0, 240.0 - float(b_ob.get("nemig", 0.0)) * 10.0))
            if tgt_nm == "chel" and self.chel is not None:
                self.follow_chel = True
            return

        m_blog_follow_soft = re.match(r"^(?:Dip\s+)?(Blog(?:/\d+)?)\s*->\s*(\S+)(?:\s+Bomkl\s+([0-9.]+))?\s*$", cl, re.I)
        if m_blog_follow_soft:
            btag_f = m_blog_follow_soft.group(1).lower()
            tgt_f = m_blog_follow_soft.group(2).strip().lower()
            spd_f = float(m_blog_follow_soft.group(3)) if m_blog_follow_soft.group(3) else 4.5
            b_ob = self.blogs.setdefault(btag_f, {"tag": btag_f, "x": self.cam_x, "y": self.cam_y, "z": self.cam_z, "yaw": self.cam_yaw, "pitch": self.cam_pitch, "target": None, "mode": "soft_follow", "nemig": 0.0, "offset": (0.0, 0.0, 0.0), "solid": False, "show_body": True})
            b_ob["mode"] = "soft_follow"
            b_ob["target"] = tgt_f
            b_ob["follow_lag"] = max(0.02, min(0.35, spd_f * 0.018))
            b_ob.pop("_follow_off", None)
            self.active_blog = b_ob
            self.follow_chel = False
            return

        m_ped_blog = re.match(r"^Ped\s+(Blog(?:/\d+)?)(.*)$", cl, re.I)
        if m_ped_blog:
            btag = m_ped_blog.group(1).lower()
            rest_pb = m_ped_blog.group(2) or ""
            bx, by, bz = self._parse_3d_xyz(rest_pb, 0.0, 160.0, -360.0)
            m_dt_y = re.search(r"(?:^|\s)an(?:\s+[0-9.]+)?\s+dt\s+(-?[0-9.]+)(?!\s*->)", rest_pb, re.I)
            m_dt_p = re.search(r"(?:^|\s)ip(?:\s+[0-9.]+)?\s+dt\s+(-?[0-9.]+)(?!\s*->)", rest_pb, re.I)
            byaw = self.math.radians(float(m_dt_y.group(1))) if m_dt_y else 0.0
            bpitch = self.math.radians(float(m_dt_p.group(1))) if m_dt_p else -0.18
            has_zogl = bool(re.search(r"\bzogl\b", rest_pb, re.I) and not re.search(r"\bnezogl\b", rest_pb, re.I))
            has_nezogl = bool(re.search(r"\bnezogl\b", rest_pb, re.I))
            b_mode = "free" if has_nezogl else ("turret" if has_zogl else "locked")
            yaw_lim = None
            pitch_lim = None
            m_dt_rng = re.search(r"\[\s*(?:(ip|an|k)\s+)?dt\s+(-?[0-9.]+)\s*->\s*(-?[0-9.]+)\s*\]", rest_pb, re.I)
            if m_dt_rng:
                ax_lim = (m_dt_rng.group(1) or "all").lower()
                a0_r, a1_r = self.math.radians(float(m_dt_rng.group(2))), self.math.radians(float(m_dt_rng.group(3)))
                if ax_lim == "all":
                    yaw_lim = (byaw + min(a0_r, a1_r), byaw + max(a0_r, a1_r))
                    pitch_lim = (bpitch + min(a0_r, a1_r), bpitch + max(a0_r, a1_r))
                elif ax_lim == "ip":
                    pitch_lim = (bpitch + min(a0_r, a1_r), bpitch + max(a0_r, a1_r))
                    yaw_lim = (byaw, byaw)
                elif ax_lim == "an":
                    yaw_lim = (byaw + min(a0_r, a1_r), byaw + max(a0_r, a1_r))
                    pitch_lim = (bpitch, bpitch)
                elif ax_lim == "k":
                    yaw_lim = (byaw, byaw)
                    pitch_lim = (bpitch, bpitch)
            m_bjb = re.search(r"\bjbou\s+([0-9]+(?:\.[0-9]+)?)", rest_pb, re.I)
            b_jbou = float(m_bjb.group(1)) if m_bjb else 0.0
            b_ob = self.blogs.setdefault(btag, {"tag": btag, "target": None, "nemig": 0.0, "offset": (0.0, 0.0, 0.0), "solid": False, "show_body": True})
            b_ob.update({
                "x": bx, "y": by, "z": bz, "yaw": byaw, "pitch": bpitch,
                "mode": b_mode, "solid": has_zogl, "yaw_lim": yaw_lim, "pitch_lim": pitch_lim,
                "jbou": b_jbou, "vy": 0.0, "_global_blog": (not bool(getattr(self, "current_room_3d", "")))
            })
            self.active_blog = b_ob
            self.cam_x, self.cam_y, self.cam_z = bx, by, bz
            self.cam_yaw, self.cam_pitch = byaw, bpitch
            self.follow_chel = (b_ob.get("target") == "chel" and self.chel is not None)
            return

        m_sw_blog = re.match(r"^(?:Dip|Vamz)\s+(Blog(?:/\d+)?)$", cl, re.I)
        if m_sw_blog:
            btag = m_sw_blog.group(1).lower()
            if btag in self.blogs:
                b_ob = self.blogs[btag]
                self.active_blog = b_ob
                self.cam_dist = max(0.0, min(900.0, 240.0 - float(b_ob.get("nemig", 0.0)) * 10.0))
                if b_ob.get("target") == "chel" and b_ob.get("mode") != "soft_follow" and self.chel is not None:
                    self.follow_chel = True
                else:
                    self.follow_chel = False
                    self.cam_x, self.cam_y, self.cam_z = float(b_ob["x"]), float(b_ob["y"]), float(b_ob["z"])
                    self.cam_yaw, self.cam_pitch = float(b_ob["yaw"]), float(b_ob["pitch"])
                self.update()
            return

        # 5) Плавная 3D-анимация Hamal для объектов (pekstand/6 Dip Hamal (...) или Dip Hamal (pekstand/6 ...)) и камеры Blog
        m_ham_any3 = re.search(r"^(?:(?!Dip\b)(\S+)\s+)?(?:Dip\s+)?Hamal\s*\(\s*(.+?)\s*\(\s*([0-9.]+)\s*\)\s*\)$", cl, re.I)
        if m_ham_any3:
            pre_tgt = (m_ham_any3.group(1) or "").strip().lower()
            inner_b = m_ham_any3.group(2).strip()
            dur_h3 = max(0.05, float(m_ham_any3.group(3)))
            if pre_tgt:
                tgt_h3 = pre_tgt
                params_h3 = inner_b
            else:
                parts_in = inner_b.split(None, 1)
                tgt_h3 = parts_in[0].strip().lower() if parts_in else ""
                params_h3 = parts_in[1].strip() if len(parts_in) > 1 else ""
            if tgt_h3.startswith("blog"):
                tx, ty, tz = self._parse_3d_xyz(params_h3, self.cam_x, self.cam_y, self.cam_z)
                b_ob = self.blogs.get(tgt_h3)
                sx0, sy0, sz0 = (b_ob["x"], b_ob["y"], b_ob["z"]) if b_ob else (self.cam_x, self.cam_y, self.cam_z)
                self.hamal_anims.append({"kind": "blog_move", "tag": tgt_h3, "t0": time.monotonic(), "dur": dur_h3, "x0": sx0, "y0": sy0, "z0": sz0, "x1": tx, "y1": ty, "z1": tz})
                return
            for ob_h3 in self._find_3d_objs(tgt_h3):
                x1, y1, z1 = self._parse_3d_xyz(params_h3, ob_h3["x"], ob_h3["y"], ob_h3["z"])
                p_no_br = re.sub(r"\[[^\]]*\]", "", params_h3)
                m_ip3 = re.search(r"(?:^|\s)ip\s+([0-9.]+)", p_no_br, re.I)
                m_an3 = re.search(r"(?:^|\s)an\s+([0-9.]+)", p_no_br, re.I)
                m_k3 = re.search(r"(?:^|\s)K\s+([0-9.]+)", p_no_br, re.I)
                m_dt3 = re.search(r"(?:^|\s)dt\s+(-?[0-9.]+)", p_no_br, re.I)
                m_al3 = re.search(r"(?:^|\s)Speklo\s+([0-9.]+)%?", p_no_br, re.I)
                w1 = float(m_ip3.group(1)) if m_ip3 else ob_h3["w"]
                d1 = float(m_an3.group(1)) if m_an3 else ob_h3["d"]
                h1 = float(m_k3.group(1)) if m_k3 else ob_h3["h"]
                ry1 = float(m_dt3.group(1)) if m_dt3 else float(ob_h3.get("ry", 0.0))
                already_same = next((
                    ha for ha in self.hamal_anims
                    if ha.get("obj") is ob_h3
                    and abs(ha.get("x1", 0.0) - x1) < 0.5
                    and abs(ha.get("y1", 0.0) - y1) < 0.5
                    and abs(ha.get("z1", 0.0) - z1) < 0.5
                ), None)
                if already_same is not None:
                    continue
                self.hamal_anims = [ha for ha in self.hamal_anims if ha.get("obj") is not ob_h3]
                self.hamal_anims.append({
                    "kind": "obj3d", "obj": ob_h3, "t0": time.monotonic(), "dur": dur_h3,
                    "x0": ob_h3["x"], "x1": x1, "y0": ob_h3["y"], "y1": y1, "z0": ob_h3["z"], "z1": z1,
                    "w0": ob_h3["w"], "w1": w1, "h0": ob_h3["h"], "h1": h1, "d0": ob_h3["d"], "d1": d1,
                    "ry0": float(ob_h3.get("ry", 0.0)), "ry1": ry1,
                    "al0": float(ob_h3.get("alpha", 1.0)),
                    "al1": (max(0.0, min(1.0, float(m_al3.group(1)) / 100.0)) if m_al3 else float(ob_h3.get("alpha", 1.0)))
                })
            return
        m_prz_req = re.match(r"^(?:Pektin\s+)?chel(?:_\d+)?\s+Bomkl\s*(?:>=|>|=)?\s*([0-9.]+)\s+Prizem\s+S\s*$", cl, re.I)
        if m_prz_req:
            self._prizem_min_bomkl = float(m_prz_req.group(1))
            return
        m_pk3 = re.match(r"^(?:Pektin\s+)?(chel(?:_\d+)?)(?:\s+(.*))?$", cl, re.I)
        if m_pk3:
            _wk_m = m_pk3.group(1).lower()
            for _m_ud_in in re.finditer(r"\b(perdia|vpekrid)(?:\s+(?:Bomkl\s+)?([0-9.]+))?\s+prepek\s*\(\s*(W|S|Up|Down)\s*\)", cl, re.I):
                _du = 1.0 if _m_ud_in.group(1).lower() == "perdia" else -1.0
                _su = float(_m_ud_in.group(2)) if _m_ud_in.group(2) else float(self.vars.get("Bomkl", 6.0))
                _ku2 = _m_ud_in.group(3).strip().lower()
                if not hasattr(self, "_ud_binds_25d"): self._ud_binds_25d = {}
                self._ud_binds_25d.setdefault(_wk_m, {})[_ku2] = (_du, _su)
                self._has_25d_depth = True
        if m_pk3 and ("prepek" in (m_pk3.group(2) or "").lower() or "defolt" in (m_pk3.group(2) or "").lower() or "bomkl" in (m_pk3.group(2) or "").lower()):
            if not hasattr(self, "_chel_3d_binds"):
                self._chel_3d_binds = {}
            rest_pk3 = m_pk3.group(2) or ""
            m_bmk_pk = re.search(r"(?:^|\s)Bomkl\s+([0-9.]+)", rest_pk3, re.I)
            bmk_val = float(m_bmk_pk.group(1)) if m_bmk_pk else None
            if bmk_val is not None:
                self.vars["Bomkl"] = bmk_val
            m_s_pk = re.search(r"(?:^|\s)S\s+([0-9.]+)", rest_pk3, re.I)
            if m_s_pk and self.chel is not None:
                self.chel["push_s"] = float(m_s_pk.group(1))
            if re.search(r"\bperdia(?:\s+Bomkl\s+[0-9.]+)?\s+prepek\s*\(\s*defolt\s*\)", rest_pk3, re.I):
                lst_p = self._chel_3d_binds.setdefault("perdia_list", [])
                sp_d = bmk_val if bmk_val is not None else float(self.vars.get("Bomkl", 5.0))
                for dk in ("w", "s", "a", "d"):
                    lst_p[:] = [x for x in lst_p if x[0] != dk]
                    lst_p.append((dk, sp_d))
            for mb3 in re.finditer(r"\b(perdia|vpekrid|prisel|pekjump)(?:\s+([+-]?[0-9.]+))?\s+prepek\s*\(\s*([^)]+)\s*\)", rest_pk3, re.I):
                act3 = mb3.group(1).lower()
                val3 = float(mb3.group(2)) if mb3.group(2) else 1.0
                key3 = mb3.group(3).strip().lower()
                if act3 == "perdia" and key3 != "defolt":
                    lst_p = self._chel_3d_binds.setdefault("perdia_list", [])
                    if not any(x[0] == key3 for x in lst_p):
                        lst_p.append((key3, val3))
                else:
                    self._chel_3d_binds[act3] = (key3, val3)
            return
        m_mir = re.match(r"^PedmirGitik(?:\s+(?:\[\s*ip\s+(\d+)\s+an\s+(\d+)\s*\]|(\d+)\s+(\d+)))?$", cl, re.I)
        if m_mir:
            w_m = m_mir.group(1) or m_mir.group(3)
            h_m = m_mir.group(2) or m_mir.group(4)
            if w_m and h_m:
                scr = QApplication.primaryScreen().availableGeometry() if QApplication.primaryScreen() else None
                rw = min(int(w_m), scr.width()) if scr else int(w_m)
                rh = min(int(h_m), scr.height()) if scr else int(h_m)
                self.resize(rw, rh)
            return
        m_jmp3 = re.match(r"^(?:(?:Dip|Pektin)\s+)?(\S+\s+)?pekjump(?:\s+([0-9.]+))?(?:\s+bomkl\s+([0-9.]+))?\s*$", cl, re.I)
        if m_jmp3:
            who_j3 = (m_jmp3.group(1) or "chel").strip().lower()
            jmp_v = float(m_jmp3.group(2)) if m_jmp3.group(2) else 2.5
            bmk_j3 = float(m_jmp3.group(3)) if m_jmp3.group(3) else 5.0
            spd_mul_j = max(0.25, bmk_j3 / 5.0)
            vy_imp = (2.0 * 0.35 * max(8.0, jmp_v * 10.0)) ** 0.5 * (spd_mul_j ** 0.45)
            if who_j3.startswith("chel"):
                if self.chel is not None:
                    self.chel["vy"] = 10.5 * (max(0.4, jmp_v) ** 0.5)
                    self.chel["_grounded"] = False
            else:
                for ob_j3 in self._find_3d_objs(who_j3):
                    ob_j3["y"] = float(ob_j3["y"]) + 3.0
                    ob_j3["vy"] = vy_imp
                    ob_j3["_jump_spd_mul"] = spd_mul_j
                    ob_j3["_in_throw"] = True
            return
        m_s_obj_any = re.match(r"^(?:(?:Vamz|Dip|Pektin)\s+)?(\S+)\s+S\s+([0-9.]+)$", cl, re.I)
        if m_s_obj_any:
            t_so = m_s_obj_any.group(1).strip().lower()
            v_so = float(m_s_obj_any.group(2))
            if t_so.startswith("chel"):
                if self.chel is not None:
                    self.chel["push_s"] = v_so
            else:
                for ob_s in self._find_3d_objs(t_so):
                    ob_s["s_val"] = v_so
            return
        m_bmk_any = re.match(r"^(?:(?:Vamz|Dip)\s+)?(?:chel(?:_\d+)?\s+)?Bomkl\s+([0-9.]+)$", cl, re.I)
        if m_bmk_any:
            self.vars["Bomkl"] = float(m_bmk_any.group(1))
            return
        m_rs_bind3 = re.match(r'^(?:Pektin|Ped)\s+(?:redstof|ridstof)(?:\s+koja)?\s+"([^"]+)"(?:\s+kapa\s+"([^"]+)")?(?:\s+token\s+"([^"]+)")?$', cl, re.I)
        if m_rs_bind3:
            self._redstof_cfg = {"on_url": m_rs_bind3.group(1).strip(), "off_url": (m_rs_bind3.group(2) or m_rs_bind3.group(1)).strip(), "token": (m_rs_bind3.group(3) or "").strip()}
            return
        m_rs_act3 = re.match(r"^(?:Dip\s+)?(?:redstof|ridstof)(?:\s+(koja|kapa))?(?:\s+sPektr\s+(#[0-9A-Fa-f]{3,8}))?$", cl, re.I)
        if m_rs_act3:
            mode_r3 = (m_rs_act3.group(1) or "").lower()
            col_r3 = (m_rs_act3.group(2) or "").strip()
            st_r3 = True if col_r3 else ((not getattr(self, "_redstof_on", False)) if not mode_r3 else (mode_r3 == "koja"))
            self._redstof_on = st_r3
            _send_pekap_redstof_signal(getattr(self, "_redstof_cfg", None), st_r3, col_r3)
            return
        m_vmz = re.match(r"^Vamz\s+(\S+)\s+sPektr\s*:?\s*(#[0-9A-Fa-f]{3,8})$", cl, re.I)
        if m_vmz:
            t_v = m_vmz.group(1).lower()
            if t_v in ("pedmir", "pedmirgitik", "all"): self.bg_color = m_vmz.group(2)
            else:
                self.vamz_col[t_v] = m_vmz.group(2)
                for ob in self._find_3d_objs(t_v): ob["color"] = m_vmz.group(2)
            return
        if cl.lower().startswith("pid "):
            t_del = cl.split()[1].strip().lower()
            if t_del == "print":
                self.hud_prints.clear()
                self.update()
                return
            if t_del.startswith("kojacha"):
                if hasattr(self, "hud_buttons"):
                    if "/" in t_del:
                        self.hud_buttons = [b for b in self.hud_buttons if b["tag"] != t_del]
                    else:
                        self.hud_buttons.clear()
                self.update()
                return
            for ob in self._find_3d_objs(t_del):
                if ob is self.chel: self.chel = None
                self.objs.remove(ob)
            return
        m_tex_set = re.match(r"^(?:(?:Dip|Pektin|Vamz)\s+)?(\S+)\s+(?:kripek|kriped)\s*:?\s*(?:\"([^\"]+)\"|'([^']+)'|(\S+))$", cl, re.I)
        if m_tex_set:
            t_tx = m_tex_set.group(1).strip().lower()
            p_tx = _resolve_pekap_photo((m_tex_set.group(2) or m_tex_set.group(3) or m_tex_set.group(4) or "").strip())
            self.vamz_tex[t_tx] = p_tx
            for ob in self._find_3d_objs(t_tx):
                ob["tex_path"] = p_tx
            return
        m_col_set = re.match(r"^(?:(?:Dip|Pektin|Vamz)\s+)?(\S+)\s+sPektr\s*:?\s*(#[0-9A-Fa-f]{3,8})$", cl, re.I)
        if m_col_set:
            t_cs = m_col_set.group(1).strip().lower()
            c_cs = m_col_set.group(2).strip()
            self.vamz_col[t_cs] = c_cs
            self.vamz_tex.pop(t_cs, None)
            for ob in self._find_3d_objs(t_cs):
                ob["color"] = c_cs
                ob["tex_path"] = ""
            return
        m_krw3 = re.match(r"^(?:Dip\s+)?(\S+)\s+krowa\s+([0-9.]+)\s*%\s*$", cl, re.I)
        if m_krw3:
            al_k3 = max(0.0, min(1.0, float(m_krw3.group(2)) / 100.0))
            for ob_k3 in self._find_3d_objs(m_krw3.group(1)):
                ob_k3["shadow_on"] = (al_k3 > 0.005)
            self.update()
            return
        m_spk_set = re.match(r"^(?:(?:Dip|Pektin|Vamz)\s+)?(\S+)\s+Speklo\s+([0-9.]+)\s*%\s*$", cl, re.I)
        if m_spk_set:
            al_v = max(0.0, min(1.0, float(m_spk_set.group(2)) / 100.0))
            for ob_sp in self._find_3d_objs(m_spk_set.group(1)):
                ob_sp["alpha"] = al_v
            self.update()
            return
        # Групповой поворот всей лестницы Chelandgo единым маршем вокруг её первой ступеньки!
        m_rot_st = re.match(r"^(?:Dip\s+)?(Chelandgo(?:/\d+)?)\s+(?:an\s+)?dt\s+(-?[0-9.]+)\s*$", cl, re.I)
        if m_rot_st:
            st_steps = self._find_3d_objs(m_rot_st.group(1))
            if st_steps:
                new_ry = float(m_rot_st.group(2))
                old_ry = float(st_steps[0].get("ry", 0.0))
                d_rad = self.math.radians(new_ry - old_ry)
                cd_r, sd_r = self.math.cos(d_rad), self.math.sin(d_rad)
                ox0, oz0 = float(st_steps[0]["x"]), float(st_steps[0]["z"])
                for s_ob in st_steps:
                    dx_s = float(s_ob["x"]) - ox0
                    dz_s = float(s_ob["z"]) - oz0
                    s_ob["x"] = ox0 + dx_s * cd_r - dz_s * sd_r
                    s_ob["z"] = oz0 + dx_s * sd_r + dz_s * cd_r
                    s_ob["ry"] = new_ry
            return
        # Универсальные команды Pachka и II Cherknut (работают во всех Pedmir: 2D, 3D и Botik!)
        # Короткий синтаксис Pachka/1 + Cherknut во всех Pedmir (2D и 3D)
        if not hasattr(self, "pachka_map"):
            self.pachka_map = {}
        # Фоновый запрос к ИИ для именованных реакций _Взяли_ в Ped/Dip print
        if cl.lower().startswith(("ped print ", "dip print ")) and "_" in cl:
            after_pr = cl.split(None, 2)[2].strip()
            m_tag_u = re.match(r'^"?(_[^_]+_)"?(.*)$', after_pr)
            if m_tag_u and m_tag_u.group(1).lower() in getattr(self, "macros", {}):
                mac_key = m_tag_u.group(1).lower()
                tail_pr = m_tag_u.group(2).strip()
                if not hasattr(self, "_ii_active_locks"):
                    self._ii_active_locks = set()
                if mac_key in self._ii_active_locks:
                    return
                self._ii_active_locks.add(mac_key)
                mac_body = self.macros[mac_key]
                m_ip_h = re.search(r"\bip\s+(-?[0-9.]+)", tail_pr, re.I)
                m_an_h = re.search(r"\ban\s+(-?[0-9.]+)", tail_pr, re.I)
                ox_s = float(m_ip_h.group(1)) if m_ip_h else 40.0
                oz_s = float(m_an_h.group(1)) if m_an_h else 120.0
                m_ii_m = re.match(r'^(?:(?:Dip|Ped)\s+)?(?:Cherknut\s+II|II\s+(?:Cherknut|print))\s+"([^"]*)"$', mac_body, re.I)
                if m_ii_m:
                    prompt_m = m_ii_m.group(1) + " (Ответь живо от первого лица в 2-3 предложениях)."
                    import threading
                    def _bg_ii_speak(mk=mac_key, px=ox_s, py=oz_s):
                        try:
                            import sys as _sb
                            if r'D:\PEKAP' not in _sb.path: _sb.path.insert(0, r'D:\PEKAP')
                            from pekap_ii import ask_pekap_ii
                            ans_m = ask_pekap_ii(prompt_m).replace('"', "'").replace("\n", " ").strip()
                            sents = [s.strip() for s in re.split(r'(?<=[.!?…])\s+', ans_m) if s.strip()]
                            if not sents:
                                sents = [ans_m]
                            t_base = time.monotonic()
                            step_sec = 3.2
                            self.hud_prints = [{"text": sents[0], "x": px, "y": py, "color": "#f8fafc", "until": t_base + step_sec + 0.2}]
                            for idx_s, sent_s in enumerate(sents[1:], start=1):
                                self.timeline.append([t_base + idx_s * step_sec, f'Ped print "{sent_s}" [ip {int(px)} an {int(py)}]'])
                            self.timeline.append([t_base + len(sents) * step_sec + 1.0, 'Pid print'])
                        finally:
                            time.sleep(8.0)
                            self._ii_active_locks.discard(mk)
                    threading.Thread(target=_bg_ii_speak, daemon=True).start()
                    return

        # 1. Вызов именованной реакции _Название_ напрямую как команды (например: pska -Chel ~> Chel_1- top top _Толчек в спину_)
        if re.match(r"^_[^_]+_$", cl) and cl.lower() in getattr(self, "macros", {}):
            self.schedule_3d_line(self.macros[cl.lower()])
            return

        # 2. Команда: Dip Cherknut II Ped print "тема/фраза" [ip 100 an 100 K 100]
        m_ii_ped_pr = re.match(r'^(?:Dip\s+)?(?:Cherknut\s+II|II\s+Cherknut)\s+(Ped\s+print\s+)"([^"]*)"(.*)$', cl, re.I)
        if m_ii_ped_pr:
            import sys as _sys_ip
            if r'D:\PEKAP' not in _sys_ip.path: _sys_ip.path.insert(0, r'D:\PEKAP')
            from pekap_ii import ask_pekap_ii
            topic_s = m_ii_ped_pr.group(2).strip()
            tail_xyz = m_ii_ped_pr.group(3).strip()
            ans_ip = ask_pekap_ii(f"Скажи короткую живую реплику персонажа в игре по смыслу: {topic_s}").replace('"', "'")
            cmd_ready = f'{m_ii_ped_pr.group(1)}"{ans_ip}" {tail_xyz}'.strip()
            if hasattr(self, "schedule_3d_line"):
                self.schedule_3d_line(cmd_ready)
            return
        # Именованные реакции _Имя_ = ... и пересылка сообщений в Botik из 2D/3D-игры
        if not hasattr(self, "macros"):
            self.macros = {}
        m_mac_c = re.match(r"^(_[^_]+_)\s*=\s*(.+)$", cl)
        if m_mac_c:
            self.macros[m_mac_c.group(1).strip().lower()] = m_mac_c.group(2).strip()
            return
        m_bot_from_game = re.match(r'^(?:Dip\s+)?Botik\s+(?:print|Cherknut)\s+(.+)$', cl, re.I)
        if m_bot_from_game:
            raw_bg = m_bot_from_game.group(1).strip()
            if len(raw_bg) >= 2 and raw_bg[0] == '"' and raw_bg[-1] == '"':
                raw_bg = raw_bg[1:-1]
            if raw_bg.lower() in self.macros:
                raw_bg = self.macros[raw_bg.lower()]
            m_ii_bg = re.match(r'^(?:(?:Dip|Ped)\s+)?(?:Cherknut\s+II|II\s+(?:Cherknut|print))\s+(.+)$', raw_bg, re.I)
            if m_ii_bg:
                import sys as _sys_bg
                if r'D:\PEKAP' not in _sys_bg.path: _sys_bg.path.insert(0, r'D:\PEKAP')
                from pekap_ii import ask_pekap_ii
                q_bg = m_ii_bg.group(1).strip().strip('"')
                ans_bg = ask_pekap_ii(q_bg)
            else:
                ans_bg = raw_bg
            for _vk, _vv in self.vars.items():
                ans_bg = ans_bg.replace("{" + _vk + "}", str(_vv))
            # Сохраняем в общий канал D:\PEKAPotik_bridge.txt, если запущен PedmirBotik
            os.makedirs(r"D:\PEKAP", exist_ok=True)
            open(r"D:\PEKAP\botik_bridge.txt", "w", encoding="utf-8").write(ans_bg)
            return
        m_var_ii = re.match(r'^([A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*(?:/\d+)?)\s*=\s*(?:(?:Dip|Ped)\s+)?(?:Cherknut\s+II|II\s+(?:Cherknut|print))\s+(.+)$', cl, re.I)
        if m_var_ii:
            import sys as _sys_ii3
            if r'D:\PEKAP' not in _sys_ii3.path: _sys_ii3.path.insert(0, r'D:\PEKAP')
            from pekap_ii import ask_pekap_ii
            vn_c = m_var_ii.group(1).strip()
            q_c = m_var_ii.group(2).strip()
            if len(q_c) >= 2 and q_c[0] == '"' and q_c[-1] == '"':
                q_c = q_c[1:-1]
            for _vk, _vv in self.vars.items():
                q_c = q_c.replace("{" + _vk + "}", str(_vv))
            self.vars[vn_c] = ask_pekap_ii(q_c)
            return
        m_pk_c_id = re.match(r'^Ped\s+(Pachka(?:/\d+)?)\s+"([^"]+)"(?:\s+(?:print|Cherknut)\s+"([^"]*)")?$', cl, re.I)
        if m_pk_c_id:
            tp_c = m_pk_c_id.group(1).lower()
            fp_c = m_pk_c_id.group(2)
            tw_c = m_pk_c_id.group(3) or ""
            for _vk, _vv in self.vars.items():
                fp_c = fp_c.replace("{" + _vk + "}", str(_vv))
                tw_c = tw_c.replace("{" + _vk + "}", str(_vv))
            os.makedirs(os.path.dirname(os.path.abspath(fp_c)), exist_ok=True)
            self.pachka_map[tp_c] = fp_c
            self.pachka_map["last"] = fp_c
            open(fp_c, "w", encoding="utf-8").write(tw_c + ("\n" if tw_c else ""))
            return
        m_pk_c_sh = re.match(r'^(?:Dip\s+)?(?:(Pachka(?:/\d+)?)\s+)?(?:print|Cherknut)\s+"([^"]*)"$', cl, re.I)
        if m_pk_c_sh:
            tp_c = (m_pk_c_sh.group(1) or "last").lower()
            fp_c = self.pachka_map.get(tp_c) or self.pachka_map.get("last")
            if fp_c:
                ta_c = m_pk_c_sh.group(2)
                for _vk, _vv in self.vars.items():
                    ta_c = re.sub(rf"(?<![A-Za-zА-Яа-я0-9_/]){re.escape(_vk)}(?![A-Za-zА-Яа-я0-9_/])", lambda _m, _v=str(_vv): _v, ta_c.replace("[" + _vk + "]", str(_vv)).replace("{" + _vk + "}", str(_vv)))
                with open(fp_c, "a", encoding="utf-8") as _fc:
                    _fc.write(ta_c + "\n")
            return
        m_pk_c_del = re.match(r'^Pid\s+(Pachka(?:/\d+)?)$', cl, re.I)
        if m_pk_c_del:
            fp_c = self.pachka_map.get(m_pk_c_del.group(1).lower())
            if fp_c and os.path.exists(fp_c):
                os.remove(fp_c)
            return
        m_pk3_load1 = re.match(r'^([A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*(?:/\d+)?)\s*=\s*Pachka\s+("[^"]+"|_[^_]+_)$', cl, re.I)
        if m_pk3_load1:
            _pekap_pachka_kv(m_pk3_load1.group(2), "load_one", m_pk3_load1.group(1), self.vars, getattr(self, "macros", {}))
            return
        m_pk3_load_all = re.match(r'^(?:Pektin|Ped)\s+Pachka\s+("[^"]+"|_[^_]+_)$', cl, re.I)
        if m_pk3_load_all:
            _pekap_pachka_kv(m_pk3_load_all.group(1), "load_all", "", self.vars, getattr(self, "macros", {}))
            return
        m_pk3_save_var = re.match(r'^(?:Dip\s+)?Pachka\s+("[^"]+"|_[^_]+_)\s+([A-Za-z\u0410-\u042f\u0430-\u044f_][A-Za-z\u0410-\u042f\u0430-\u044f0-9_]*(?:/\d+)?)$', cl, re.I)
        if m_pk3_save_var:
            _pekap_pachka_kv(m_pk3_save_var.group(1), "save", m_pk3_save_var.group(2), self.vars, getattr(self, "macros", {}))
            return
        m_pk3_cr = re.match(r'^Ped\s+Pachka\s+"([^"]+)"(?:\s+(?:print|Cherknut)\s+"([^"]*)")?$', cl, re.I)
        if m_pk3_cr:
            fp_3 = m_pk3_cr.group(1)
            tw_3 = m_pk3_cr.group(2) or ""
            for _vk, _vv in self.vars.items():
                fp_3 = fp_3.replace("{" + _vk + "}", str(_vv))
                tw_3 = tw_3.replace("{" + _vk + "}", str(_vv))
            os.makedirs(os.path.dirname(os.path.abspath(fp_3)), exist_ok=True)
            open(fp_3, "w", encoding="utf-8").write(tw_3 + ("\n" if tw_3 else ""))
            return
        m_pk3_wr = re.match(r'^(?:Dip\s+)?Pachka\s+"([^"]+)"\s+(?:print|Cherknut)\s+"([^"]*)"$', cl, re.I)
        if m_pk3_wr:
            fp_3 = m_pk3_wr.group(1)
            ta_3 = m_pk3_wr.group(2)
            for _vk, _vv in self.vars.items():
                fp_3 = fp_3.replace("{" + _vk + "}", str(_vv))
                ta_3 = ta_3.replace("{" + _vk + "}", str(_vv))
            os.makedirs(os.path.dirname(os.path.abspath(fp_3)), exist_ok=True)
            with open(fp_3, "a", encoding="utf-8") as _f3:
                _f3.write(ta_3 + "\n")
            return
        m_pk3_del = re.match(r'^Pid\s+Pachka\s+"([^"]+)"$', cl, re.I)
        if m_pk3_del:
            fp_3 = m_pk3_del.group(1)
            for _vk, _vv in self.vars.items():
                fp_3 = fp_3.replace("{" + _vk + "}", str(_vv))
            if os.path.exists(fp_3):
                os.remove(fp_3)
            return
        m_ii_g = re.match(r'^(?:Dip\s+)?II\s+(?:print|Cherknut)\s+"([^"]*)"(?:\s*->\s*([A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*(?:/\d+)?))?$', cl, re.I)
        if m_ii_g:
            import sys as _sys_ii
            if r'D:\PEKAP' not in _sys_ii.path: _sys_ii.path.insert(0, r'D:\PEKAP')
            from pekap_ii import ask_pekap_ii
            q_g = m_ii_g.group(1)
            for _vk, _vv in self.vars.items():
                q_g = re.sub(rf"(?<![A-Za-zА-Яа-я0-9_/]){re.escape(_vk)}(?![A-Za-zА-Яа-я0-9_/])", lambda _m, _v=str(_vv): _v, q_g.replace("[" + _vk + "]", str(_vv)).replace("{" + _vk + "}", str(_vv)))
            v_g = (m_ii_g.group(2) or "otvet").strip()
            self.vars[v_g] = ask_pekap_ii(q_g)
            return
        m_rot_set = re.match(r"^(?:Dip\s+)?(\S+)\s+(.*\bdt\s+-?[0-9.]+.*)$", cl, re.I)
        if m_rot_set and not cl.lower().startswith(("ped ", "pska ")):
            r_str = m_rot_set.group(2)
            for ob in self._find_3d_objs(m_rot_set.group(1)):
                for m_dt in re.finditer(r"(?:^|\s)dt\s+(-?[0-9.]+)", r_str, re.I):
                    val_dt = float(m_dt.group(1))
                    before_dt = r_str[:m_dt.start()].lower()
                    if re.search(r"(?:^|\s)k(?:\s|$)", before_dt): ob["rz"] = val_dt
                    elif re.search(r"(?:^|\s)an(?:\s|$)", before_dt): ob["ry"] = val_dt
                    elif re.search(r"(?:^|\s)ip(?:\s|$)", before_dt): ob["rx"] = val_dt
                    else: ob["ry"] = val_dt
            return
        m_hp3 = re.match(r"^Ped\s+ChelHP\s+H([0-9.]+)P(.*)$", cl, re.I)
        if m_hp3:
            self.vars["hp"] = float(m_hp3.group(1))
            self.hud_prints.append({"text": f"HP: {int(self.vars['hp'])}%", "x": 20.0, "y": 40.0, "color": "#4ade80"})
            return
        m_tb3 = re.match(r"^Ped\s+TikBis\s+([0-9.]+)(-?)(.*)$", cl, re.I)
        if m_tb3:
            self.hud_prints.append({"text": f"ТАЙМЕР: {m_tb3.group(1)} сек", "x": 20.0, "y": 70.0, "color": "#38bdf8"})
            return
        m_koj3 = re.match(r"^(?:Ped\s+)?(Kojacha(?:/\d+)?)\s+(?:\x22([^\x22]*)\x22|\x27([^\x27]*)\x27|(\S+))(.*)$", cl, re.I)
        if m_koj3:
            k_tag3 = m_koj3.group(1).strip().lower()
            k_txt3 = (m_koj3.group(2) if m_koj3.group(2) is not None else (m_koj3.group(3) if m_koj3.group(3) is not None else (m_koj3.group(4) or ""))).strip()
            k_rest3 = m_koj3.group(5) or ""
            m_xy3 = re.search(r"\[\s*(-?[0-9.]+)\s+(-?[0-9.]+)\s*\]", k_rest3)
            m_kpr_c3 = re.search(r"\bprint\s+sPektr\s*:?\s*(#[0-9A-Fa-f]{3,8})", k_rest3, re.I)
            k_no_pr3 = re.sub(r"\bprint\s+sPektr\s*:?\s*#[0-9A-Fa-f]{3,8}", "", k_rest3, flags=re.I)
            m_col3 = re.search(r"(?:^|\s)sPektr\s*:?\s*(#[0-9A-Fa-f]{3,8})(?:\s+(#[0-9A-Fa-f]{3,8}))?", k_no_pr3, re.I)
            if not hasattr(self, "hud_buttons"):
                self.hud_buttons = []
            self.hud_buttons = [b for b in self.hud_buttons if b["tag"] != k_tag3 and b["text"].lower() != k_txt3.lower()]
            self.hud_buttons.append({
                "tag": k_tag3,
                "text": k_txt3,
                "x": float(m_xy3.group(1)) if m_xy3 else 420.0,
                "y": float(m_xy3.group(2)) if m_xy3 else 120.0,
                "w": max(160.0, len(k_txt3) * 11.0 + 44.0),
                "h": 42.0,
                "bg": m_col3.group(1) if m_col3 else "#2563eb",
                "fg": (m_kpr_c3.group(1) if m_kpr_c3 else (m_col3.group(2) if (m_col3 and m_col3.group(2)) else "#ffffff")),
            })
            return
        m_pr = re.match(r'^(?:Ped\s+)?print\s+"([^"]*)"(.*)$', cl, re.I)
        if m_pr:
            txt_p = m_pr.group(1)
            rest_p = m_pr.group(2) or ""
            m_xy = re.search(r"\[\s*(?:ip\s+)?(-?[0-9.]+)\s+(?:an\s+)?(-?[0-9.]+)(?:\s+K\s+-?[0-9.]+)?\s*\]", rest_p, re.I)
            m_col = re.search(r"(?:^|\s)sPektr\s*:?\s*(#[0-9A-Fa-f]{3,8})", rest_p, re.I)
            m_dp3 = re.search(r"(?:^|\s)Dipant\s+([0-9.]+)", rest_p, re.I)
            sc_p3 = float(m_dp3.group(1)) if m_dp3 else 1.0
            self.hud_prints = [{"text": txt_p, "x": float(m_xy.group(1)) if m_xy else 20.0, "y": float(m_xy.group(2)) if m_xy else 60.0, "color": m_col.group(1) if m_col else "#ffffff", "scale": sc_p3, "until": time.monotonic() + 8.0}]
            _ps_p, _ps_v = getattr(self, "_print_sound_cfg", (r"D:\PEKAP\PEKAP_Sounds\print_blip.wav", 0.50))
            _play_pekap_sound_pooled(_ps_p, _ps_v)
            return
        # === КОМАНДЫ НЕ-ФИЗИКИ ===
        # 1. Цветовой магнетизм: Vamz sPektr zogl (или Re для отключения)
        if re.match(r"^(?:Vamz|Dip)\s+sPektr\s+zogl$", cl, re.I):
            self._color_magnet_on = True
            return
        if re.match(r"^(?:Vamz|Dip)\s+sPektr\s+zogl\s+Re$", cl, re.I):
            self._color_magnet_on = False
            return

        # 2. Переселение сознания: Dip Chel Kropid pekstand/5 (и возврат обратно: Dip Chel Kropid Re)
        m_poss = re.match(r"^(?:Dip\s+)?Chel\s+Kropid\s+(\S+)$", cl, re.I)
        if m_poss:
            pt = m_poss.group(1).strip().lower()
            if pt == "re":
                self._possessed_tag = ""
                if self.chel is not None: self.follow_chel = True
            else:
                self._possessed_tag = pt
                self.follow_chel = False
            return

        # 3. Личная гравитация по осям: Dip pekstand/5 jbou [K +] или [ip -] или [an +]
        m_grav_ax = re.match(r"^(?:Dip\s+)?(\S+)\s+jbou\s*\[\s*(ip|an|k)\s*([+-])\s*\]$", cl, re.I)
        if m_grav_ax:
            gt = m_grav_ax.group(1).strip().lower()
            ax_n = m_grav_ax.group(2).lower()
            sgn = 0.45 if m_grav_ax.group(3) == "+" else -0.45
            g_vec = (sgn if ax_n == "ip" else 0.0, sgn if ax_n == "k" else 0.0, sgn if ax_n == "an" else 0.0)
            for ob_ga in self._find_3d_objs(gt):
                ob_ga["_grav_axis"] = g_vec
                if ob_ga.get("jbou", 0.0) <= 0.0: ob_ga["jbou"] = 0.3
            return
        m_pole_set = re.match(r"^(?:Dip\s+)?(\S+)\s+jbou\s*([+-])\s*$", cl, re.I)
        if m_pole_set:
            pt_o = m_pole_set.group(1).strip().lower()
            pol_s = 1 if m_pole_set.group(2) == "+" else -1
            for ob_p in self._find_3d_objs(pt_o):
                ob_p["_mag_mono_pole"] = pol_s
            return
        m_djb3 = re.match(r"^(?:Dip\s+)?(\S+)\s+jbou\s+(.+)$", cl, re.I)
        if m_djb3 and not cl.lower().startswith("ped "):
            t_jb3 = m_djb3.group(1).strip().lower()
            raw_jb3 = m_djb3.group(2).strip()
            for ob_j in self._find_3d_objs(t_jb3):
                m_br_j = re.search(r"\[([^\]]+)\]", raw_jb3)
                if m_br_j:
                    in_j = m_br_j.group(1)
                    tx_j, ty_j, tz_j = ob_j["x"], ob_j["y"], ob_j["z"]
                    if any(k in in_j.lower() for k in ("ip", "an", "k")):
                        mx_j = re.search(r"(?:^|\s)ip\s+(-?[0-9.]+)", in_j, re.I)
                        man_j = re.search(r"(?:^|\s)an\s+(-?[0-9.]+)", in_j, re.I)
                        mk_j = re.search(r"(?:^|\s)k\s+(-?[0-9.]+)", in_j, re.I)
                        if mx_j: tx_j = float(mx_j.group(1))
                        if mk_j: ty_j = float(mk_j.group(1))
                        if man_j: tz_j = float(man_j.group(1))
                    else:
                        nums_j = re.findall(r"-?[0-9.]+", in_j)
                        if len(nums_j) >= 1: tx_j = float(nums_j[0])
                        if len(nums_j) >= 2: ty_j = float(nums_j[1])
                        if len(nums_j) >= 3: tz_j = float(nums_j[2])
                    ob_j["jbou"] = max(0.75, float(ob_j.get("jbou", 0.85)))
                    ob_j["jbou_cap_y"] = None
                    g3 = 0.35
                    peak_y = max(ty_j + 95.0, ob_j["y"] + 95.0)
                    vy_n = (2.0 * g3 * max(16.0, peak_y - ob_j["y"])) ** 0.5 + g3 * 0.5
                    t_up = (vy_n - g3 * 0.5) / g3
                    t_down = (2.0 * max(1.0, peak_y - ty_j) / g3) ** 0.5
                    t_air = max(16.0, t_up + t_down)
                    ob_j["_at_rest"] = False
                    ob_j["vy"] = vy_n
                    ob_j["vx"] = (tx_j - ob_j["x"]) / t_air
                    ob_j["vz"] = (tz_j - ob_j["z"]) / t_air
                    ob_j["_jbou_land_target"] = (tx_j, ty_j, tz_j)
                else:
                    m_s_in_jb = re.search(r"\bS\s+([0-9.]+)", raw_jb3, re.I)
                    if m_s_in_jb:
                        ob_j["s_val"] = float(m_s_in_jb.group(1))
                    m_num_jb = re.match(r"^([0-9]+(?:\.[0-9]+)?)", raw_jb3.strip())
                    if m_num_jb:
                        ob_j["jbou"] = float(m_num_jb.group(1))
            return

        m_pct_only3 = re.match(r"^(?:(?:Dip|Pektin|Vamz)\s+)?((?:lusjura|raoba)(?:/\d+)?)\s+(\d+(?:\.\d+)?)\s*%$", cl, re.I)
        if m_pct_only3:
            t_l3 = m_pct_only3.group(1).lower()
            br_l3 = float(m_pct_only3.group(2)) / 100.0
            for ob in self._find_3d_objs(t_l3):
                ob["brightness"] = br_l3
            return
        # Новый 3D-объект: подъездная лестница Chelandgo (поддерживает Lovilof для каждой ступеньки и поворот an dt)
        m_stair3 = re.match(r"^Ped\s+(Chelandgo)(?:/(\d+))?(.*)$", cl, re.I)
        if m_stair3:
            st_num = m_stair3.group(2)
            st_tag = f"chelandgo/{st_num}" if st_num else "chelandgo"
            raw_rest = getattr(self, "_last_raw_3d_ln", cl)
            m_raw_st = re.search(r"\bChelandgo(?:/\d+)?(.*)$", raw_rest, re.I)
            rest_st = m_raw_st.group(1) if m_raw_st else (m_stair3.group(3) or "")

            m_cnt_front = re.match(r"^\s*(\d+)\b(.*)$", rest_st, re.I)
            if m_cnt_front:
                n_steps = max(1, min(120, int(m_cnt_front.group(1))))
                rest_body = m_cnt_front.group(2).strip()
            else:
                m_cnt_st = re.search(r"(?:\bReped\s+|\]\s+|\s+)(\d+)\s*$", rest_st, re.I)
                n_steps = max(1, min(120, int(m_cnt_st.group(1)))) if m_cnt_st else 10
                rest_body = rest_st[:m_cnt_st.start()].strip() if m_cnt_st else rest_st.strip()

            m_pos_br = re.search(r"^\s*(?:(?:zogl|nezogl)\s+)?(\[[^\]]+\])", rest_body, re.I)
            if m_pos_br:
                pos_eval = self._eval_lovilof_3d(m_pos_br.group(1))
                sx0, sy0, sz0 = self._parse_3d_xyz(pos_eval, 0.0, 20.0, 0.0)
                params_tpl = rest_body[m_pos_br.end():].strip()
            else:
                sx0, sy0, sz0 = 0.0, 20.0, 0.0
                params_tpl = rest_body

            is_solid_st = ("nezogl" not in rest_body.lower())
            m_ry_st = re.search(r"(?:^|\s)(?:an\s+)?dt\s+(-?[0-9.]+)", params_tpl, re.I)
            yaw_deg_st = float(m_ry_st.group(1)) if m_ry_st else 0.0
            yaw_rad_st = self.math.radians(yaw_deg_st)
            fx_st = -self.math.sin(yaw_rad_st)
            fz_st = self.math.cos(yaw_rad_st)

            m_tex_st = re.search(r"(?:^|\s)(?:kripek|kriped)\s*:?\s*\"([^\"]+)\"", params_tpl, re.I)
            tex_st = _resolve_pekap_photo(m_tex_st.group(1).strip()) if m_tex_st else (self.vamz_tex.get(st_tag) or self.vamz_tex.get("chelandgo", ""))

            cur_x_st, cur_y_st, cur_z_st = sx0, sy0, sz0
            for step_i in range(n_steps):
                step_str = self._eval_lovilof_3d(params_tpl)
                m_ip_s = re.search(r"(?:^|\s)ip\s+([0-9.]+)", step_str, re.I)
                m_an_s = re.search(r"(?:^|\s)an\s+([0-9.]+)(?!\s*dt)", step_str, re.I)
                m_k_s = re.search(r"(?:^|\s)K\s+([0-9.]+)(?!\s*dt)", step_str, re.I)
                m_col_s = re.search(r"(?:^|\s)sPektr\s*:?\s*\[?\s*(#[0-9A-Fa-f]{3,8})\s*\]?", step_str, re.I)
                m_spk_s = re.search(r"(?:^|\s)Speklo\s+([0-9.]+)%?", step_str, re.I)

                sw_i = float(m_ip_s.group(1)) if m_ip_s else 140.0
                sd_i = float(m_an_s.group(1)) if m_an_s else 34.0
                sh_i = float(m_k_s.group(1)) if m_k_s else 18.0
                col_i = m_col_s.group(1) if m_col_s else (self.vamz_col.get(st_tag) or self.vamz_col.get("chelandgo", "#64748b"))
                al_i = max(0.0, min(1.0, float(m_spk_s.group(1)) / 100.0)) if m_spk_s else 1.0

                self.objs.append({
                    "kind": "pekstand", "tag": st_tag,
                    "x": cur_x_st, "y": cur_y_st, "z": cur_z_st,
                    "w": sw_i, "h": sh_i, "d": sd_i,
                    "color": col_i, "tex_path": tex_st, "alpha": al_i,
                    "rx": 0.0, "ry": yaw_deg_st, "rz": 0.0,
                    "solid": is_solid_st, "keep_solid": False,
                    "brightness": 1.0, "light_radius": 0.0,
                    "vx": 0.0, "vy": 0.0, "vz": 0.0,
                    "jbou": 0.0, "jbou_cap_y": None, "walk_phase": 0.0, "yaw": 0.0
                })
                cur_x_st += fx_st * sd_i
                cur_z_st += fz_st * sd_i
                cur_y_st += sh_i
            return
        m_ped_cnt = re.match(r"^Ped\s+((?:bis|pekstand|pekbatch)(?:/\d+)?)\s+(\d+)\b(.*)$", cl, re.I)
        if m_ped_cnt:
            obj_head = m_ped_cnt.group(1)
            cnt_n = max(1, min(500, int(m_ped_cnt.group(2))))
            raw_full = getattr(self, "_last_raw_3d_ln", cl)
            m_raw_tail = re.search(rf"\b{re.escape(obj_head)}\s+{cnt_n}\b(.*)$", raw_full, re.I)
            tail_tpl = m_raw_tail.group(1) if m_raw_tail else m_ped_cnt.group(3)
            m_bis_grid = re.search(r"\bBisete\s+(\d+)\s+(\d+)\s+(\d+)(?:\s+M\s*([0-9.]+)[CСcс])?", tail_tpl, re.I)
            m_bis_r = None if m_bis_grid else re.search(r"\bBisete\s+M\s*([0-9.]+)[CСcс]", tail_tpl, re.I)
            bis_rad = float(m_bis_r.group(1)) if m_bis_r else 0.0
            m_ve_spin = re.search(r"\bve\s+(-?[0-9.]+)\s*->\s*(-?[0-9.]+)", tail_tpl, re.I)
            m_bmk_sp = re.search(r"\bBomkl\s+([0-9.]+)", tail_tpl, re.I)
            spin_spd = float(m_bmk_sp.group(1)) if m_bmk_sp else 4.0
            cx_b, cy_b, cz_b = self._parse_3d_xyz(self._eval_lovilof_3d(tail_tpl), 0.0, 30.0, 0.0) if (bis_rad > 0 or m_bis_grid) else (0.0, 30.0, 0.0)
            for idx_i in range(cnt_n):
                def _seq_lov(m_l, idx_cur=idx_i):
                    inn = m_l.group(1).strip()
                    def _pk_seq(tok):
                        if "^" in tok:
                            pts = [v.strip() for v in tok.split("^") if v.strip()]
                            return pts[idx_cur % len(pts)] if pts else "0"
                        if "->" in tok:
                            a, b = [float(v.strip()) for v in tok.split("->", 1)]
                            return str(int(round(random.uniform(min(a, b), max(a, b)))))
                        return tok
                    inn_c = re.sub(r"\s*->\s*", "->", re.sub(r"\s*\^\s*", "^", inn))
                    return " ".join(_pk_seq(t) for t in re.split(r" +", inn_c) if t)
                def _seq_bare(m_b, idx_cur=idx_i):
                    pts = [v.strip() for v in m_b.group(1).split("^") if v.strip()]
                    return pts[idx_cur % len(pts)] if pts else "0"
                line_i = re.sub(r"Lovilof\s*\[\s*([^\]]+?)\s*\]", _seq_lov, f"Ped {obj_head}{tail_tpl}", flags=re.I)
                line_i = re.sub(r"Lovilof\s+(-?[0-9.]+(?:\s*\^\s*-?[0-9.]+)+)", _seq_bare, line_i, flags=re.I)
                line_i = self._eval_lovilof_3d(line_i)
                self._exec_3d_line(line_i, is_rep_spawn=True)
                if m_bis_grid and self.objs:
                    ob_new = self.objs[-1]
                    gx_n = max(1, int(m_bis_grid.group(1)))
                    gy_n = max(1, int(m_bis_grid.group(2)))
                    gz_n = max(1, int(m_bis_grid.group(3)))
                    step_g = float(m_bis_grid.group(4)) if m_bis_grid.group(4) else max(float(ob_new["w"]) * 1.4, 8.0)
                    ix_g = idx_i % gx_n
                    iy_g = (idx_i // gx_n) % gy_n
                    iz_g = (idx_i // (gx_n * gy_n)) % gz_n
                    ob_new["x"] = cx_b + (ix_g - (gx_n - 1) * 0.5) * step_g
                    ob_new["y"] = cy_b + iy_g * step_g
                    ob_new["z"] = cz_b + (iz_g - (gz_n - 1) * 0.5) * step_g
                    ob_new["vx"] = ob_new["vy"] = ob_new["vz"] = 0.0
                elif bis_rad > 0 and self.objs:
                    ob_new = self.objs[-1]
                    ang_i = (2.0 * self.math.pi * idx_i) / max(1, cnt_n)
                    ob_new["x"] = cx_b + self.math.cos(ang_i) * bis_rad
                    ob_new["y"] = max(12.0, cy_b)
                    ob_new["z"] = cz_b + self.math.sin(ang_i) * bis_rad
                    ob_new["vx"] = ob_new["vy"] = ob_new["vz"] = 0.0
                    if m_ve_spin:
                        ob_new["_bisete_orbit"] = {
                            "cx": cx_b, "cy": max(12.0, cy_b), "cz": cz_b,
                            "rad": bis_rad, "ang": ang_i,
                            "a0": self.math.radians(float(m_ve_spin.group(1))),
                            "a1": self.math.radians(float(m_ve_spin.group(2))),
                            "spd": spin_spd, "anchor": None
                        }
            return
        m_ped = re.match(r"^Ped\s+(pekstand|pekbatch|bis|chel|lusjura|raoba|kovirnez)(?:/(\d+))?(.*)$", cl, re.I)
        if m_ped:
            kind = m_ped.group(1).lower()
            num_s = m_ped.group(2)
            tag = f"{kind}/{num_s}" if num_s else kind
            rest = m_ped.group(3) or ""
            x, y, z = self._parse_3d_xyz(rest, 0.0, (0.0 if kind == "chel" else 20.0), 0.0)
            if is_rep_spawn and kind == "bis":
                if getattr(self, "_cur_macro_ctx", None):
                    _m_seq = getattr(self, "_macro_sym_idx", 0)
                    self._macro_sym_idx = _m_seq + 1
                    _ang_sym = (2.0 * self.math.pi * _m_seq) / 6.0
                    x += self.math.cos(_ang_sym) * 6.0
                    z += self.math.sin(_ang_sym) * 6.0
                else:
                    _bmk_sp = float(re.search(r"(?:^|\s)Bomkl\s+([0-9.]+)", rest, re.I).group(1)) if re.search(r"(?:^|\s)Bomkl\s+([0-9.]+)", rest, re.I) else 1.0
                    _j_rng = 5.0 * max(1.0, _bmk_sp * 0.45)
                    x += random.uniform(-_j_rng, _j_rng)
                    z += random.uniform(-_j_rng, _j_rng)
            rest_no_xyz = re.sub(r"\[[^\]]*\]", "", rest)
            m_ip = re.search(r"(?:^|\s)ip\s+([0-9.]+)", rest_no_xyz, re.I)
            m_an = re.search(r"(?:^|\s)an\s+([0-9.]+)", rest_no_xyz, re.I)
            m_k = re.search(r"(?:^|\s)K\s+([0-9.]+)", rest_no_xyz, re.I)
            m_dip = re.search(r"(?:^|\s)dipant\s+([0-9.]+)", rest_no_xyz, re.I)
            sc = float(m_dip.group(1)) if m_dip else 1.0
            def_sz3 = 280.0 if kind == "lusjura" else (85.0 if kind == "raoba" else (42.0 if kind == "chel" else (44.0 if kind == "bis" else 140.0)))
            raw_w3 = (float(m_ip.group(1)) if m_ip else def_sz3) * sc
            w = 26.0 if kind in ("lusjura", "raoba") else raw_w3
            raw_d3 = (float(m_an.group(1)) if m_an else def_sz3) * sc
            d = 26.0 if kind in ("lusjura", "raoba") else raw_d3
            raw_h3 = (float(m_k.group(1)) if m_k else (88.0 if kind == "chel" else (120.0 if kind == "kovirnez" else (def_sz3 if kind in ("bis", "lusjura", "raoba") else 30.0)))) * sc
            h = 26.0 if kind in ("lusjura", "raoba") else raw_h3
            m_tex_p = re.search(r"(?:^|\s)(?:kripek|kriped)\s*:?\s*(?:\"([^\"]+)\"|'([^']+)'|(\S+))", rest, re.I)
            tex_p = _resolve_pekap_photo((m_tex_p.group(1) or m_tex_p.group(2) or m_tex_p.group(3) or "").strip()) if m_tex_p else (self.vamz_tex.get(tag) or self.vamz_tex.get(kind, ""))
            m_col = re.search(r"(?:^|\s)sPektr\s*:?\s*(#[0-9A-Fa-f]{3,8})", rest, re.I)
            def_c3 = "#ef4444" if kind == "kovirnez" else ("#fff3b0" if kind == "raoba" else ("#ffdd88" if kind == "lusjura" else ("#f8fafc" if kind == "chel" else ("#cbd5e1" if kind == "bis" else "#94a3b8"))))
            col = m_col.group(1) if m_col else (self.vamz_col.get(tag) or self.vamz_col.get(kind, def_c3))
            m_br_p = re.search(r"(?:^|\s|sPektr\s+)(\d+(?:\.\d+)?)\s*%", rest_no_xyz, re.I)
            br_val = (float(m_br_p.group(1)) / 100.0) if m_br_p else 1.0
            m_spk = re.search(r"(?:^|\s)Speklo\s+([0-9.]+)%?", rest, re.I)
            alpha = max(0.0, min(1.0, float(m_spk.group(1)) / 100.0)) if m_spk else 1.0
            m_jb_br = re.search(r"(?:^|\s)jbou\s*\[([^\]]+)\]", rest, re.I)
            m_jb = re.search(r"(?:^|\s)jbou\s+([0-9]+(?:\.[0-9]+)?)", rest, re.I)
            jbou = float(m_jb.group(1)) if m_jb else (1.0 if m_jb_br else 0.0)
            jbou_cap_y = None
            if m_jb_br:
                m_an_j = re.search(r"(?:^|\s)k\s+(-?[0-9.]+)", m_jb_br.group(1), re.I)
                if m_an_j: jbou_cap_y = float(m_an_j.group(1))
                else:
                    nums_j = re.findall(r"-?[0-9.]+", m_jb_br.group(1))
                    jbou_cap_y = float(nums_j[1]) if len(nums_j) >= 2 else (float(nums_j[0]) if nums_j else None)
                m_ip_j = re.search(r"(?:^|\s)ip\s+(-?[0-9.]+)", m_jb_br.group(1), re.I)
                if m_ip_j:
                    jbou_cap_y = None
            rx_d, ry_d, rz_d = 0.0, 0.0, 0.0
            for m_dt in re.finditer(r"(?:^|\s)dt\s+(-?[0-9.]+)", rest_no_xyz, re.I):
                val_dt = float(m_dt.group(1))
                before_dt = rest_no_xyz[:m_dt.start()].lower()
                has_ip = bool(re.search(r"(?:^|\s)ip(?:\s|$)", before_dt))
                has_an = bool(re.search(r"(?:^|\s)an(?:\s|$)", before_dt))
                has_k = bool(re.search(r"(?:^|\s)k(?:\s|$)", before_dt))
                if has_k:
                    rz_d = val_dt
                elif has_an:
                    ry_d = val_dt
                elif has_ip:
                    rx_d = val_dt
                else:
                    ry_d = val_dt
            obj = {
                "kind": kind, "tag": tag, "x": x, "y": y, "z": z,
                "w": w, "h": h, "d": d, "color": col, "tex_path": tex_p, "alpha": alpha,
                "rx": rx_d, "ry": ry_d, "rz": rz_d,
                "solid": (False if kind in ("lusjura", "raoba", "kovirnez") else ("nezogl" not in rest.lower())), "show_box": (kind == "kovirnez" and ("nezogl" not in rest.lower())), "keep_solid": ("zogl" in rest.lower() and "nezogl" not in rest.lower()), "brightness": br_val, "light_radius": max(raw_w3, raw_d3, raw_h3), "vx": 0.0, "vy": 0.0, "vz": 0.0,
                "shadow_on": (not bool(re.search(r"\bkrowa\s+0+(?:\.0+)?\s*%", rest, re.I))),
                "jbou": jbou, "jbou_cap_y": jbou_cap_y, "s_val": (float(re.search(r"(?:^|\s)S\s+([0-9.]+)", rest_no_xyz, re.I).group(1)) if re.search(r"(?:^|\s)S\s+([0-9.]+)", rest_no_xyz, re.I) else 1.0), "bomkl": float(re.search(r"(?:^|\s)Bomkl\s+([0-9.]+)", rest_no_xyz, re.I).group(1)) if re.search(r"(?:^|\s)Bomkl\s+([0-9.]+)", rest_no_xyz, re.I) else 1.0, "walk_phase": 0.0, "yaw": 0.0
            }
            m_ped_dts = re.search(r"\[\s*(?:(ip|an|k)\s+)?dt\s+(-?[0-9.]+)\s*->\s*(-?[0-9.]+)\s*\]", rest, re.I)
            if m_ped_dts:
                ax_ps = (m_ped_dts.group(1) or "an").lower()
                a0_ps = float(m_ped_dts.group(2))
                a1_ps = float(m_ped_dts.group(3))
                obj["_dt_spin_cfg"] = {"axis": ax_ps, "a0": a0_ps, "a1": a1_ps, "spd": float(obj.get("bomkl", 6.0))}
                if ax_ps == "ip": obj["rx"] = a0_ps
                elif ax_ps == "k": obj["rz"] = a0_ps
                else: obj["ry"] = a0_ps
            self.objs.append(obj)
            if kind == "kovirnez":
                m_krop_ch = re.search(r"\bKropid\s+(chel(?:_\d+)?)\b", rest, re.I)
                if m_krop_ch:
                    obj["invisible"] = True
                    obj["solid"] = False
                    self._pending_kovirnez_head_cut = float(obj["y"])
                    if self.chel is not None:
                        self.chel["_kovirnez_head_cut_y"] = float(obj["y"])
                else:
                    obj["solid"] = False
                    m_kv_shp = re.match(r"^\s*(pekbatch|bis)\b", rest, re.I)
                    obj["_kovirnez_shape"] = m_kv_shp.group(1).lower() if m_kv_shp else "box"
                    rest_after_shp = rest[m_kv_shp.end():] if m_kv_shp else rest
                    m_kv_tgt = re.search(r"\b(pekstand(?:/\d+)?|pekbatch(?:/\d+)?)\b", rest_after_shp, re.I)
                    obj["_kovirnez_target"] = m_kv_tgt.group(1) if m_kv_tgt else ""
            if kind == "chel":
                self.chel = obj
                m_s_c = re.search(r"(?:^|\s)S\s+([0-9.]+)", rest_no_xyz, re.I)
                obj["push_s"] = float(m_s_c.group(1)) if m_s_c else 20.0
                if getattr(self, "_pending_kovirnez_head_cut", None) is not None:
                    obj["_kovirnez_head_cut_y"] = self._pending_kovirnez_head_cut
                m_b_c = re.search(r"(?:^|\s)Bomkl\s+([0-9.]+)", rest_no_xyz, re.I)
                if m_b_c: self.vars["Bomkl"] = float(m_b_c.group(1))

    def wheelEvent(self, e):
        if getattr(self, "_blog_wheel_zoom", False):
            dy = e.angleDelta().y()
            if dy != 0:
                self.cam_dist = max(0.0, min(900.0, self.cam_dist - (dy / 120.0) * 28.0))
                self.update()
        e.accept()

    def keyPressEvent(self, e):
        if e.key() == Qt.Key_F1 or e.nativeScanCode() == 59:
            self._lock_mouse(not self.cursor_locked); self.update(); return
        if e.key() == Qt.Key_F2 or e.nativeScanCode() == 60:
            if self.active_blog is not None:
                self._last_active_blog = self.active_blog
            self.active_blog = None
            if self.chel is not None:
                self.follow_chel = not self.follow_chel
                if self.follow_chel and getattr(self, "_last_active_blog", None) is not None:
                    self.active_blog = self._last_active_blog
                if not self.follow_chel:
                    fx_out = -self.math.sin(self.cam_yaw)
                    fz_out = self.math.cos(self.cam_yaw)
                    self.cam_x = float(self.chel["x"]) - fx_out * 180.0
                    self.cam_y = float(self.chel["y"]) + float(self.chel["h"]) + 75.0
                    self.cam_z = float(self.chel["z"]) - fz_out * 180.0
                    self.cam_pitch = -0.25
            else:
                self.follow_chel = False
            self.update()
            return
        if e.key() == Qt.Key_Escape:
            self._lock_mouse(False); self.close(); return
        self.keys.add(e.key())
        self.scan_keys.add(e.nativeScanCode())
        if not e.isAutoRepeat():
            kn3 = _pekap_key_name(e.key()).lower()
            if e.nativeScanCode() == 33 or e.key() in (Qt.Key_F, 1040, 1072): kn3 = "f"
            elif e.nativeScanCode() == 18 or e.key() in (Qt.Key_E, 1059, 1091): kn3 = "e"
            elif e.nativeScanCode() == 19 or e.key() in (Qt.Key_R, 1050, 1082): kn3 = "r"
            if kn3:
                if e.type() == e.Type.KeyPress and (e.key() == Qt.Key_E or e.nativeScanCode() == 18) and getattr(self, "hud_buttons", None):
                    b_act = self.hud_buttons[0]
                    for ev_c, act_c in list(self.event_hooks):
                        ev_l = ev_c.strip().lower()
                        if ev_l in (f'kojacha "{b_act["text"].lower()}"', f"kojacha {b_act['text'].lower()}", b_act["tag"]):
                            self.schedule_3d_line(act_c)

                # Если предмет сейчас в руке/перед камерой и есть dimple prepek(E) -> на 2-е нажатие ТОЛЬКО отпускаем (pereGrand)!
                is_holding_now = any(
                    o_h.get("_kropid_to") == "chel_grand" or (o_h.get("_pekati_cfg") and o_h["_pekati_cfg"].get("mode") == "chel_blog")
                    for o_h in self.objs
                )
                dimple_hooks = [act_c for ev_c, act_c in self.event_hooks if ev_c.strip().lower() == f"dimple prepek({kn3})"]
                if is_holding_now and dimple_hooks:
                    for act_d in dimple_hooks:
                        self.schedule_3d_line(act_d)

                # 1-е нажатие E: проверяем обычные prepek(E) и направленные prepek(E) ~> объект M...K
                for ev_c, act_c in list(self.event_hooks):
                    ev_l = ev_c.strip().lower()
                    if ev_l == f"prepek({kn3})":
                        self.schedule_3d_line(act_c)
                        continue
                    if ev_l in (f"popit prepek({kn3})", f"dimple prepek({kn3})"):
                        if not hasattr(self, "_pd_step_3d"):
                            self._pd_step_3d = {}
                        t_key_simple = f"simple_{kn3}"
                        step_s = self._pd_step_3d.get(t_key_simple, 0)
                        if ev_l.startswith("popit") and step_s == 0:
                            self._pending_pd_flip = (t_key_simple, 1)
                            self.schedule_3d_line(act_c)
                        elif ev_l.startswith("dimple") and step_s == 1:
                            self.schedule_3d_line(act_c)
                        continue
                    m_near_k = re.match(rf"^(?:(popit|dimple)\s+)?(?:(chel|blog)(?:_\d+)?\s+)?prepek\({re.escape(kn3)}\)\s*~>\s*(\S+)(?:\s+(\[[^\]]+\]))?(?:\s+M([0-9.]+)[CСcс])?(?:\s+S\s*(>=|<=|>|<|==|=)?\s*([0-9.]+))?$", ev_c.strip(), re.I)
                    if m_near_k:
                        mode_pd = (m_near_k.group(1) or "").strip().lower()
                        if not hasattr(self, "_pd_step_3d"):
                            self._pd_step_3d = {}
                        t_key_pd = f"{kn3}_{m_near_k.group(3).strip().lower()}"
                        step_pd = self._pd_step_3d.get(t_key_pd, 0)
                        if mode_pd == "popit" and step_pd != 0:
                            continue
                        if mode_pd == "dimple" and step_pd != 1:
                            continue
                        actor_k = (m_near_k.group(2) or "chel").strip().lower()
                        tgt_nk = m_near_k.group(3).strip().lower()
                        req_br_k = m_near_k.group(4) or ""
                        raw_m = m_near_k.group(5)
                        req_op_k = m_near_k.group(6) or ">="
                        req_s_k = float(m_near_k.group(7)) if m_near_k.group(7) else None
                        rad_nk = (float(raw_m) + 35.0) if raw_m else (280.0 if actor_k == "blog" else 140.0)
                        if actor_k == "blog":
                            cp_b = self.math.cos(self.cam_pitch)
                            dx_r = -self.math.sin(self.cam_yaw) * cp_b
                            dy_r = self.math.sin(self.cam_pitch)
                            dz_r = self.math.cos(self.cam_yaw) * cp_b
                            ox_r, oy_r, oz_r = float(self.cam_x), float(self.cam_y), float(self.cam_z)
                            hit_b = False
                            for ob_nk in self._find_3d_objs(tgt_nk):
                                min_x, max_x = ob_nk["x"] - ob_nk["w"] * 0.5, ob_nk["x"] + ob_nk["w"] * 0.5
                                min_y, max_y = ob_nk["y"], ob_nk["y"] + ob_nk["h"]
                                min_z, max_z = ob_nk["z"] - ob_nk["d"] * 0.5, ob_nk["z"] + ob_nk["d"] * 0.5
                                tmin, tmax = 0.0, rad_nk
                                ok_r = True
                                for o_v, d_v, b0, b1 in ((ox_r, dx_r, min_x, max_x), (oy_r, dy_r, min_y, max_y), (oz_r, dz_r, min_z, max_z)):
                                    if abs(d_v) < 1e-6:
                                        if o_v < b0 or o_v > b1: ok_r = False; break
                                    else:
                                        t1, t2 = (b0 - o_v) / d_v, (b1 - o_v) / d_v
                                        if t1 > t2: t1, t2 = t2, t1
                                        tmin, tmax = max(tmin, t1), min(tmax, t2)
                                        if tmin > tmax: ok_r = False; break
                                if ok_r and tmin <= rad_nk:
                                    hit_b = True; break
                            if hit_b:
                                self.schedule_3d_line(act_c)
                        elif self.chel is not None:
                            first_hit_ob = self._raycast_aim_3d(rad_nk, tgt_nk)
                            if first_hit_ob is None or not (first_hit_ob["tag"].lower() == tgt_nk or first_hit_ob["kind"].lower() == tgt_nk):
                                continue
                            ob_nk = first_hit_ob
                            if req_br_k:
                                m_ky_chk = re.search(r"\bk\s+(-?[0-9.]+)", req_br_k, re.I)
                                if m_ky_chk and abs(float(ob_nk["y"]) - float(m_ky_chk.group(1))) > 4.0:
                                    continue
                            if req_s_k is not None:
                                tot_on_btn = self._sum_force_on_target(ob_nk)
                                if not self._check_force_expr(tot_on_btn, req_op_k, req_s_k):
                                    continue
                            if mode_pd == "popit":
                                self._pending_pd_flip = (t_key_pd, 1)
                            self.schedule_3d_line(act_c)
    def tick(self):
        if not self.isVisible():
            self.timeline.clear(); _stop_all_pekap_sounds(); self.timer.stop(); return
        _now_dt = time.monotonic()
        if len(self.objs) > 1500:
            # Аварийный предохранитель: не даём лавине объектов забить память и GPU!
            keep_core = [o for o in self.objs if o["kind"] in ("chel", "pekstand", "pekbatch", "lusjura", "raoba", "kovirnez")][:250]
            keep_balls = [o for o in self.objs if o["kind"] == "bis"][:950]
            self.objs[:] = keep_core + keep_balls
            self.timeline.clear()
            self.setWindowTitle("PEKAP 3D — [ЗАЩИТА FPS: остановлена лавина объектов > 1500!]")
        if getattr(self, "_slow_frames_cnt", 0) >= 5:
            self._slow_frames_cnt = 0
            self.timeline.clear()
            self.hamal_anims.clear()
            self._morph_rule = None
            for _ob_s in self.objs:
                _ob_s.pop("_morph_target_obj", None)
                _ob_s["vx"] = _ob_s["vy"] = _ob_s["vz"] = 0.0
            self.setWindowTitle("PEKAP 3D — [ЗАЩИТА FPS: цикл сброшен для защиты системы!]")
        for ha3 in list(self.hamal_anims):
            pr3 = min(1.0, max(0.0, (_now_dt - ha3["t0"]) / ha3["dur"]))
            if ha3["kind"] == "obj3d":
                ob3 = ha3["obj"]
                ox_old, oy_old, oz_old = ob3["x"], ob3["y"], ob3["z"]
                ob3["x"] = ha3["x0"] + (ha3["x1"] - ha3["x0"]) * pr3
                ob3["y"] = ha3["y0"] + (ha3["y1"] - ha3["y0"]) * pr3
                ob3["z"] = ha3["z0"] + (ha3["z1"] - ha3["z0"]) * pr3
                ob3["w"] = ha3["w0"] + (ha3["w1"] - ha3["w0"]) * pr3
                ob3["h"] = ha3["h0"] + (ha3["h1"] - ha3["h0"]) * pr3
                ob3["d"] = ha3["d0"] + (ha3["d1"] - ha3["d0"]) * pr3
                ob3["ry"] = ha3["ry0"] + (ha3["ry1"] - ha3["ry0"]) * pr3
                if "al1" in ha3:
                    ob3["alpha"] = ha3["al0"] + (ha3["al1"] - ha3["al0"]) * pr3
                dx_m3, dy_m3, dz_m3 = ob3["x"] - ox_old, ob3["y"] - oy_old, ob3["z"] - oz_old
                if abs(dx_m3) > 1e-4 or abs(dy_m3) > 1e-4 or abs(dz_m3) > 1e-4:
                    for _ch_b in self.objs:
                        if _ch_b.get("_morph_target_obj") is ob3:
                            _ch_b["x"] += dx_m3
                            _ch_b["y"] = max(0.0, _ch_b["y"] + dy_m3)
                            _ch_b["z"] += dz_m3
                            if _ch_b.get("_spin_locked_pos") is not None:
                                _ch_b["_spin_locked_pos"] = (_ch_b["x"], _ch_b["y"], _ch_b["z"])
                            _jb_c = float(_ch_b.get("jbou", 0.0))
                            if _jb_c > 0.001 and abs(dy_m3) > 0.05:
                                _ch_b["vy"] = float(_ch_b.get("vy", 0.0)) - dy_m3 * min(0.65, _jb_c * 0.55)
                if self.chel is not None:
                    is_krop_here = (self.chel.get("_kropid_to") in (ob3["tag"].lower(), ob3["kind"].lower()))
                    top_old = oy_old + ha3["h0"]
                    on_surf = ob3["solid"] and ob3["kind"] in ("pekstand", "pekbatch") and abs(self.chel["y"] - top_old) <= 8.0 and abs(self.chel["x"] - ox_old) <= ob3["w"] * 0.55 and abs(self.chel["z"] - oz_old) <= ob3["d"] * 0.55
                    if is_krop_here or on_surf:
                        dx_h = ob3["x"] - ox_old
                        dz_h = ob3["z"] - oz_old
                        self.chel["x"] = ob3["x"] if is_krop_here else (self.chel["x"] + dx_h)
                        self.chel["y"] = (ob3["y"] + ob3["h"]) if is_krop_here else (self.chel["y"] + (ob3["y"] - oy_old))
                        self.chel["z"] = ob3["z"] if is_krop_here else (self.chel["z"] + dz_h)
                        if abs(dx_h) > 0.02 or abs(dz_h) > 0.02:
                            self.chel["yaw"] = self.math.atan2(dx_h, dz_h)
            elif ha3["kind"] == "blog_move":
                self.cam_x = ha3["x0"] + (ha3["x1"] - ha3["x0"]) * pr3
                self.cam_y = ha3["y0"] + (ha3["y1"] - ha3["y0"]) * pr3
                self.cam_z = ha3["z0"] + (ha3["z1"] - ha3["z0"]) * pr3
            if pr3 >= 1.0:
                self.hamal_anims.remove(ha3)
        if len(self.timeline) > 250:
            self.timeline = self.timeline[-250:]
        due_3d = [it for it in self.timeline if _now_dt >= it[0]]
        if due_3d:
            self.timeline = [it for it in self.timeline if _now_dt < it[0]]
            for _, cmd_3d in due_3d:
                self.schedule_3d_line(cmd_3d)
        math = self.math
        fwd_x = -math.sin(self.cam_yaw)
        fwd_z = self.math.cos(self.cam_yaw)
        right_x = -math.cos(self.cam_yaw)
        right_z = -math.sin(self.cam_yaw)

        move_f = 0.0; move_r = 0.0; move_u = 0.0
        if (Qt.Key_W in self.keys or Qt.Key_Up in self.keys or 17 in self.scan_keys): move_f += 1.0
        if (Qt.Key_S in self.keys or Qt.Key_Down in self.keys or 31 in self.scan_keys): move_f -= 1.0
        if (Qt.Key_D in self.keys or Qt.Key_Right in self.keys or 32 in self.scan_keys): move_r += 1.0
        if (Qt.Key_A in self.keys or Qt.Key_Left in self.keys or 30 in self.scan_keys): move_r -= 1.0
        if (Qt.Key_Space in self.keys or 57 in self.scan_keys): move_u += 1.0
        if (Qt.Key_Shift in self.keys or Qt.Key_Control in self.keys or 42 in self.scan_keys or 29 in self.scan_keys): move_u -= 1.0

        spd = self.cam_speed * (1.8 if (Qt.Key_Alt in self.keys) else 1.0)

        if self.follow_chel and self.chel is not None:
            ch = self.chel
            binds3 = getattr(self, "_chel_3d_binds", {})
            sc_names = {17: "w", 31: "s", 30: "a", 32: "d", 57: "space", 42: "shift", 29: "ctrl", 18: "e", 33: "f", 19: "r"}
            held_3d = {sc_names[s] for s in self.scan_keys if s in sc_names}
            for hk3 in self.keys:
                kn_h3 = _pekap_key_name(hk3).lower()
                if kn_h3 == " ": kn_h3 = "space"
                if kn_h3: held_3d.add(kn_h3)
            def _act_pressed(act_nm):
                it_b = binds3.get(act_nm)
                return bool(it_b and it_b[0] in held_3d)

            cf = 0.0
            cr = 0.0
            backpedal = _act_pressed("vpekrid")
            if backpedal:
                cf -= 1.0

            vpek_key = binds3.get("vpekrid", ("", 0))[0]
            for idx_p, (pk_key, pk_val) in enumerate(binds3.get("perdia_list", [])):
                if pk_key in held_3d:
                    if pk_key in ("w", "up"):
                        cf += 1.0
                    elif pk_key in ("s", "down"):
                        if not (backpedal and pk_key == vpek_key):
                            cf -= 1.0
                    elif pk_key in ("a", "left"):
                        cr -= 1.0
                    elif pk_key in ("d", "right"):
                        cr += 1.0
                    else:
                        if idx_p == 0: cf += 1.0
                        elif idx_p == 1: cf -= 1.0
                        elif idx_p == 2: cr -= 1.0
                        else: cr += 1.0

            ch["_backpedal"] = bool(backpedal)
            bmk_3d = float(self.vars.get("Bomkl", 5.0))
            spd_mul = (0.76 if backpedal else 0.85) * (bmk_3d / 5.0)
            ln_in = self.math.hypot(cf, cr)
            if ln_in > 1.0:
                cf /= ln_in
                cr /= ln_in

            dx = (fwd_x * cf + right_x * cr) * spd * spd_mul
            dz = (fwd_z * cf + right_z * cr) * spd * spd_mul

            def _smooth_yaw(cur_y, tgt_y, rate=0.42):
                diff_y = (tgt_y - cur_y + self.math.pi) % (2.0 * self.math.pi) - self.math.pi
                return cur_y + diff_y * rate

            if backpedal:
                if abs(dx) > 0.01 or abs(dz) > 0.01:
                    ch["yaw"] = _smooth_yaw(ch.get("yaw", 0.0), math.atan2(-dx, -dz), 0.42)
                    ch["walk_phase"] -= 0.24 * max(0.45, bmk_3d / 5.0)
                else:
                    ch["yaw"] = _smooth_yaw(ch.get("yaw", 0.0), math.atan2(fwd_x, fwd_z), 0.42)
            else:
                if abs(dx) > 0.01 or abs(dz) > 0.01:
                    ch["walk_phase"] += 0.24 * max(0.45, bmk_3d / 5.0)
                    ch["yaw"] = _smooth_yaw(ch.get("yaw", 0.0), math.atan2(dx, dz), 0.42)
            if getattr(self, "cam_dist", 240.0) < 42.0:
                ch["yaw"] = math.atan2(fwd_x, fwd_z)
            ch["_body_yaw"] = ch.get("yaw", 0.0)
            is_crouch = _act_pressed("prisel")
            ch["_crouching"] = is_crouch
            cur_ct = float(ch.get("_crouch_t", 0.0))
            ch["_crouch_t"] = cur_ct + ((1.0 if is_crouch else 0.0) - cur_ct) * 0.25
            base_h = ch.setdefault("_base_h", ch["h"])
            ch["h"] = base_h * (1.0 - 0.36 * ch["_crouch_t"])
            if is_crouch:
                dx *= 0.55
                dz *= 0.55

            if _act_pressed("pekjump") and ch.get("_grounded", False) and not is_crouch:
                jmp_mul = max(0.6, float(binds3["pekjump"][1]))
                ch["vy"] = 10.5 * (jmp_mul ** 0.5)
                ch["_grounded"] = False
            ch["vy"] -= 0.55
            ch["_grounded"] = self._move_with_3d_collisions(ch, dx, ch["vy"], dz)
            # Отслеживаем падение и удар приземления (Prizem S) для разрушения блоков при высокой скорости Bomkl!
            prev_vy_c = float(ch.get("_prev_vy_3d", 0.0))
            was_gnd_c = bool(ch.get("_was_grounded_3d", True))
            now_gnd_c = bool(ch.get("_grounded", False))
            if not was_gnd_c and now_gnd_c and prev_vy_c < -1.0:
                fall_force = abs(prev_vy_c) * (max(1.0, bmk_3d) / 5.0)
                min_bmk_req = float(getattr(self, "_prizem_min_bomkl", 0.0))
                if bmk_3d >= min_bmk_req:
                    ch["_last_prizem_s"] = fall_force
                    ch["_prizem_s_until"] = _now_dt + 0.35
                else:
                    ch["_last_prizem_s"] = 0.0
            ch["_prev_vy_3d"] = float(ch.get("vy", 0.0))
            ch["_was_grounded_3d"] = now_gnd_c

        if not self.follow_chel:
                    move_f = (1.0 if (Qt.Key_W in self.keys or 17 in self.scan_keys) else 0.0) - (1.0 if (Qt.Key_S in self.keys or 31 in self.scan_keys) else 0.0)
                    move_r = (1.0 if (Qt.Key_D in self.keys or 32 in self.scan_keys) else 0.0) - (1.0 if (Qt.Key_A in self.keys or 30 in self.scan_keys) else 0.0)
                    ab_t = self.active_blog
                    b_mode_t = ab_t.get("mode", "locked" if (ab_t is not None and ab_t.get("target") is None) else "free") if ab_t is not None else "free"
                    if ab_t is not None and float(ab_t.get("jbou", 0.0)) > 0.0:
                        jb_cam = float(ab_t["jbou"])
                        ab_t["vy"] = float(ab_t.get("vy", 0.0)) - 0.45
                        ab_t["y"] = float(ab_t["y"]) + ab_t["vy"]
                        if ab_t["y"] <= 18.0:
                            ab_t["y"] = 18.0
                            ab_t["vy"] = (abs(ab_t["vy"]) * jb_cam) if abs(ab_t["vy"]) * jb_cam > 2.2 else 0.0
                    if ab_t is not None and b_mode_t == "soft_follow":
                        t_obs_sf = self._find_3d_objs(ab_t.get("target", "chel"))
                        if t_obs_sf:
                            to_sf = t_obs_sf[0]
                            if "_follow_off" not in ab_t:
                                ab_t["_follow_off"] = (float(ab_t["x"]) - float(to_sf["x"]), float(ab_t["y"]) - float(to_sf["y"]), float(ab_t["z"]) - float(to_sf["z"]))
                            ox_sf, oy_sf, oz_sf = ab_t["_follow_off"]
                            lag_k = float(ab_t.get("follow_lag", 0.08))
                            ab_t["x"] += ((float(to_sf["x"]) + ox_sf) - float(ab_t["x"])) * lag_k
                            if float(ab_t.get("jbou", 0.0)) <= 0.0:
                                ab_t["y"] += ((float(to_sf["y"]) + oy_sf) - float(ab_t["y"])) * lag_k
                            ab_t["z"] += ((float(to_sf["z"]) + oz_sf) - float(ab_t["z"])) * lag_k
                        self.cam_x, self.cam_y, self.cam_z = float(ab_t["x"]), float(ab_t["y"]), float(ab_t["z"])
                        self.cam_yaw, self.cam_pitch = float(ab_t["yaw"]), float(ab_t["pitch"])
                    elif ab_t is not None and b_mode_t in ("locked", "turret"):
                        self.cam_x, self.cam_y, self.cam_z = float(ab_t["x"]), float(ab_t["y"]), float(ab_t["z"])
                        if b_mode_t == "locked":
                            self.cam_yaw, self.cam_pitch = float(ab_t["yaw"]), float(ab_t["pitch"])
                    else:
                        cp = self.math.cos(self.cam_pitch); sp = self.math.sin(self.cam_pitch)
                        self.cam_x += (fwd_x * cp * move_f + right_x * move_r) * spd
                        self.cam_z += (fwd_z * cp * move_f + right_z * move_r) * spd
                        self.cam_y += (sp * move_f + move_u) * spd
                    if self.chel is not None and b_mode_t in ("locked", "soft_follow"):
                        ch = self.chel
                        bmk_st = float(self.vars.get("Bomkl", 5.0))
                        dx_s = (fwd_x * move_f + right_x * move_r) * spd * 0.85 * (bmk_st / 5.0)
                        dz_s = (fwd_z * move_f + right_z * move_r) * spd * 0.85 * (bmk_st / 5.0)
                        if abs(dx_s) > 0.01 or abs(dz_s) > 0.01:
                            ch["walk_phase"] += 0.24 * max(0.45, bmk_st / 5.0)
                            ch["yaw"] = math.atan2(dx_s, dz_s)
                            ch["_body_yaw"] = ch["yaw"]
                        if (Qt.Key_Space in self.keys or 57 in self.scan_keys) and ch.get("_grounded", False):
                            ch["vy"] = 10.5
                            ch["_grounded"] = False
                        ch["vy"] -= 0.55
                        ch["_grounded"] = self._move_with_3d_collisions(ch, dx_s, ch["vy"], dz_s)


        # === ЗАКОНЫ НЕ-ФИЗИКИ PEKAP (Квантовый взгляд, Переселение сознания, Личная гравитация, Цветовой магнетизм) ===
        # 1. Личная гравитация по осям (jbou [K +], jbou [ip -], jbou [an +])
        for ob_g in self.objs:
            gv = ob_g.get("_grav_axis")
            if gv and not ob_g.get("_kropid_to") and not ob_g.get("_pekati_cfg"):
                gx_a, gy_a, gz_a = gv
                ob_g["vx"] = max(-22.0, min(22.0, float(ob_g.get("vx", 0.0)) + gx_a))
                ob_g["vy"] = max(-22.0, min(22.0, float(ob_g.get("vy", 0.0)) + gy_a))
                ob_g["vz"] = max(-22.0, min(22.0, float(ob_g.get("vz", 0.0)) + gz_a))
                if ob_g is not self.chel:
                    self._move_with_3d_collisions(ob_g, ob_g["vx"], ob_g["vy"], ob_g["vz"])

        # 2. Цветовой магнетизм (Vamz sPektr zogl — одинаковые цвета притягиваются, разные отталкиваются!)
        if getattr(self, "_color_magnet_on", False):
            mag_objs = [o for o in self.objs if o["kind"] in ("pekstand", "pekbatch", "bis") and float(o.get("jbou", 0.0)) > 0.0 and not o.get("_kropid_to")]
            for i_m in range(len(mag_objs)):
                for j_m in range(i_m + 1, len(mag_objs)):
                    oa, ob = mag_objs[i_m], mag_objs[j_m]
                    dx_m, dy_m, dz_m = ob["x"] - oa["x"], ob["y"] - oa["y"], ob["z"] - oa["z"]
                    dist_m = self.math.hypot(dx_m, dy_m, dz_m)
                    if 12.0 < dist_m < 650.0:
                        same_c = (str(oa.get("color", "")).lower() == str(ob.get("color", "")).lower())
                        f_mag = (1.4 if same_c else -1.1) * (1.0 - dist_m / 650.0)
                        nx_m, ny_m, nz_m = dx_m / dist_m, dy_m / dist_m, dz_m / dist_m
                        oa["vx"] += nx_m * f_mag; oa["vy"] += ny_m * f_mag * 0.5; oa["vz"] += nz_m * f_mag
                        ob["vx"] -= nx_m * f_mag; ob["vy"] -= ny_m * f_mag * 0.5; ob["vz"] -= nz_m * f_mag

        # 3. Переселение сознания (Dip Chel Kropid объект -> камера и WASD управляют выбранным объектом!)
        poss_tag = getattr(self, "_possessed_tag", "")
        if poss_tag:
            p_list = self._find_3d_objs(poss_tag)
            if p_list:
                po = p_list[0]
                bmk_p = float(self.vars.get("Bomkl", 5.0)) * 1.4
                move_f_p = (1.0 if (Qt.Key_W in self.keys or 17 in self.scan_keys) else 0.0) - (1.0 if (Qt.Key_S in self.keys or 31 in self.scan_keys) else 0.0)
                move_r_p = (1.0 if (Qt.Key_D in self.keys or 32 in self.scan_keys) else 0.0) - (1.0 if (Qt.Key_A in self.keys or 30 in self.scan_keys) else 0.0)
                dx_p = (fwd_x * move_f_p + right_x * move_r_p) * bmk_p
                dz_p = (fwd_z * move_f_p + right_z * move_r_p) * bmk_p
                if (Qt.Key_Space in self.keys or 57 in self.scan_keys) and abs(float(po.get("vy", 0.0))) < 0.2:
                    po["vy"] = 11.5
                po["vy"] = float(po.get("vy", 0.0)) - 0.5
                self._move_with_3d_collisions(po, dx_p, po["vy"], dz_p)
                po["ry"] = math.degrees(self.cam_yaw)
                self.cam_x = po["x"] - fwd_x * self.cam_dist
                self.cam_y = po["y"] + po["h"] + 65.0 - self.math.sin(self.cam_pitch) * self.cam_dist
                self.cam_z = po["z"] - fwd_z * self.cam_dist
        # === ВРАЩЕНИЕ ОБЪЕКТА ПО DT (Dip bis/1 [dt 1 -> 361] Bomkl 8) ВМЕСТЕ С ПРИМАГНИЧЕННЫМИ ШАРАМИ ===
        for ob_rt in self.objs:
            dsc = ob_rt.get("_dt_spin_cfg")
            if not dsc:
                continue
            span_d = dsc["a1"] - dsc["a0"]
            d_deg = float(dsc["spd"]) * 0.65 * (1.0 if span_d >= 0 else -1.0)
            ax_rt = dsc.get("axis", "an")
            rot_key = "rx" if ax_rt == "ip" else ("rz" if ax_rt == "k" else "ry")
            ob_rt[rot_key] = float(ob_rt.get(rot_key, 0.0)) + d_deg
            if abs(span_d) < 355.0:
                rel_d = (ob_rt[rot_key] - dsc["a0"]) % 360.0
                if rel_d > abs(span_d):
                    dsc["spd"] = -float(dsc["spd"])
            rad_step = self.math.radians(d_deg)
            cs_r, sn_r = self.math.cos(rad_step), self.math.sin(rad_step)
            cx_r, cz_r = ob_rt["x"], ob_rt["z"]
            for ch_r in self.objs:
                if ch_r.get("_morph_target_obj") is ob_rt:
                    rx_c = ch_r["x"] - cx_r
                    rz_c = ch_r["z"] - cz_r
                    nx_c = cx_r + rx_c * cs_r - rz_c * sn_r
                    nz_c = cz_r + rx_c * sn_r + rz_c * cs_r
                    ch_r["x"] = nx_c
                    ch_r["z"] = nz_c
                    ch_r["_spin_locked_pos"] = (nx_c, ch_r["y"], nz_c)
                    if "_morph_offset" in ch_r:
                        ox_c, oy_c, oz_c = ch_r["_morph_offset"]
                        ch_r["_morph_offset"] = (ox_c * cs_r - oz_c * sn_r, oy_c, ox_c * sn_r + oz_c * cs_r)

        for _o_pf0 in self.objs:
            if "_prev_frame_xyz" not in _o_pf0:
                _o_pf0["_prev_frame_xyz"] = (_o_pf0["x"], _o_pf0["y"], _o_pf0["z"])
        # === МАГНИТНАЯ СБОРКА КАРТИНЫ ПО МАЯЧКАМ (nezogl -> внутрь; zogl -> снаружи гроздью; jbou > 0 -> с размахом) ===
        if getattr(self, "_morph_rule", False):
            # Многоуровневая сцепка: запоминаем старые координаты всех якорей до сдвига
            _anc_before = {id(o): (o["x"], o["y"], o["z"]) for o in self.objs}
            surf_movers = []
            for mv in self.objs:
                anc = mv.get("_morph_target_obj")
                if anc is None:
                    continue
                prev_axyz = anc.get("_prev_frame_xyz")
                if prev_axyz is not None:
                    adx_f = anc["x"] - prev_axyz[0]
                    ady_f = anc["y"] - prev_axyz[1]
                    adz_f = anc["z"] - prev_axyz[2]
                    if abs(adx_f) > 1e-4 or abs(ady_f) > 1e-4 or abs(adz_f) > 1e-4:
                        mv["x"] += adx_f
                        mv["y"] = max(12.0, mv["y"] + ady_f)
                        mv["z"] += adz_f
                spd_m = float(mv.get("_morph_speed", 15.0))
                jb_m = float(mv.get("jbou", 0.0))
                surf_mode = bool(mv.get("_morph_surface_mode", False))
                ox_m, oy_m, oz_m = mv.get("_morph_offset", (0.0, 0.0, 0.0))
                tx_m = anc["x"] + ox_m
                ty_m = max(12.0, anc["y"] + oy_m)
                tz_m = anc["z"] + oz_m
                dx_m = tx_m - mv["x"]
                dy_m = ty_m - mv["y"]
                dz_m = tz_m - mv["z"]
                dist_m = self.math.hypot(dx_m, dy_m, dz_m)

                if surf_mode:
                    if mv.get("_spin_locked_pos") is not None:
                        mv["x"], mv["y"], mv["z"] = mv["_spin_locked_pos"]
                        mv["vx"] = mv["vy"] = mv["vz"] = 0.0
                        continue
                    surf_movers.append(mv)
                    stop_r = (mv["w"] + anc["w"]) * 0.5
                    if dist_m > 1e-4:
                        nx_s, ny_s, nz_s = dx_m / dist_m, dy_m / dist_m, dz_m / dist_m
                        err_r = dist_m - stop_r
                        if jb_m <= 0.001:
                            step_k = min(0.55, max(0.08, spd_m * 0.022))
                            mv["x"] += nx_s * err_r * step_k
                            mv["y"] = max(0.0, mv["y"] + ny_s * err_r * step_k)
                            mv["z"] += nz_s * err_r * step_k
                            mv["vx"] = mv["vy"] = mv["vz"] = 0.0
                        else:
                            stiff = min(0.055, max(0.012, spd_m * 0.0022))
                            damp = max(0.84, min(0.955, 0.85 + min(0.8, jb_m) * 0.12))
                            mv["vx"] = (float(mv["vx"]) + nx_s * err_r * stiff) * damp
                            mv["vy"] = (float(mv["vy"]) + ny_s * err_r * stiff) * damp
                            mv["vz"] = (float(mv["vz"]) + nz_s * err_r * stiff) * damp
                            mv["x"] += mv["vx"]
                            mv["y"] = max(0.0, mv["y"] + mv["vy"])
                            mv["z"] += mv["vz"]
                        d_after = self.math.hypot(anc["x"] - mv["x"], anc["y"] - mv["y"], anc["z"] - mv["z"])
                        if 1e-4 < d_after < stop_r:
                            push_o = stop_r - d_after
                            mv["x"] -= ((anc["x"] - mv["x"]) / d_after) * push_o
                            mv["y"] = max(0.0, mv["y"] - ((anc["y"] - mv["y"]) / d_after) * push_o)
                            mv["z"] -= ((anc["z"] - mv["z"]) / d_after) * push_o
                else:
                    if mv.get("_morph_dur"):
                        pr_m = min(1.0, max(0.0, (_now_dt - mv["_morph_t0"]) / max(0.05, float(mv["_morph_dur"]))))
                        sx_m, sy_m, sz_m = mv.get("_morph_start_xyz", (mv["x"], mv["y"], mv["z"]))
                        if jb_m > 0.01:
                            # Упругий размах (overshoot) + закручивание в спиральный вихрь пропорционально jbou!
                            swirl_env = self.math.sin(self.math.pi * pr_m) * ((1.0 - pr_m) ** 0.75)
                            swirl_ang = pr_m * (3.2 + jb_m * 3.5) * self.math.pi + (id(mv) % 17) * 0.37
                            swirl_r = (65.0 + jb_m * 115.0) * swirl_env
                            bounce_over = 1.0 + (jb_m * 0.48) * self.math.sin(pr_m * self.math.pi * 2.5) * ((1.0 - pr_m) ** 1.35)
                            ease_m = (pr_m * pr_m * (3.0 - 2.0 * pr_m)) * bounce_over
                            bx_p = sx_m + (tx_m - sx_m) * ease_m
                            by_p = sy_m + (ty_m - sy_m) * ease_m + swirl_r * 0.35
                            bz_p = sz_m + (tz_m - sz_m) * ease_m
                            mv["x"] = bx_p + self.math.cos(swirl_ang) * swirl_r
                            mv["y"] = max(10.0, by_p)
                            mv["z"] = bz_p + self.math.sin(swirl_ang) * swirl_r
                        else:
                            ease_m = pr_m * pr_m * (3.0 - 2.0 * pr_m)
                            mv["x"] = sx_m + (tx_m - sx_m) * ease_m
                            mv["y"] = sy_m + (ty_m - sy_m) * ease_m
                            mv["z"] = sz_m + (tz_m - sz_m) * ease_m
                        mv["vx"] = mv["vy"] = mv["vz"] = 0.0
                        if pr_m >= 1.0:
                            mv["x"], mv["y"], mv["z"] = tx_m, ty_m, tz_m
                            mv["_morph_locked"] = True
                            mv.pop("_morph_dur", None)
                    elif jb_m <= 0.001:
                        if dist_m <= max(2.0, spd_m * 0.45):
                            mv["x"], mv["y"], mv["z"] = tx_m, ty_m, tz_m
                            mv["vx"] = mv["vy"] = mv["vz"] = 0.0
                        else:
                            step_k = min(0.55, max(0.08, spd_m * 0.022))
                            mv["x"] += dx_m * step_k
                            mv["y"] += dy_m * step_k
                            mv["z"] += dz_m * step_k
                            mv["vx"] = mv["vy"] = mv["vz"] = 0.0
                    elif mv.get("_morph_locked", False):
                        mv["x"], mv["y"], mv["z"] = tx_m, ty_m, tz_m
                        mv["vx"] = mv["vy"] = mv["vz"] = 0.0
                    else:
                        v_tot = self.math.hypot(float(mv["vx"]), float(mv["vy"]), float(mv["vz"]))
                        if dist_m < 4.5 and v_tot < 1.8:
                            mv["_morph_locked"] = True
                            mv["x"], mv["y"], mv["z"] = tx_m, ty_m, tz_m
                            mv["vx"] = mv["vy"] = mv["vz"] = 0.0
                        else:
                            stiff = min(0.055, max(0.012, spd_m * 0.0022))
                            damp = max(0.84, min(0.955, 0.85 + min(0.8, jb_m) * 0.12))
                            mv["vx"] = (float(mv["vx"]) + dx_m * stiff) * damp
                            mv["vy"] = (float(mv["vy"]) + dy_m * stiff) * damp
                            mv["vz"] = (float(mv["vz"]) + dz_m * stiff) * damp
                            mv["x"] += mv["vx"]
                            mv["y"] = max(0.0, mv["y"] + mv["vy"])
                            mv["z"] += mv["vz"]

            # Передаём сдвиг родительского шара (например bis/3 -> bis/1) всем прицепленным к нему шарам (bis/4)!
            for _pass_tr in range(3):
                for _ch_m in surf_movers:
                    _p_anc = _ch_m.get("_morph_target_obj")
                    if _p_anc is not None and id(_p_anc) in _anc_before:
                        _bx0, _by0, _bz0 = _anc_before[id(_p_anc)]
                        _ddx, _ddy, _ddz = _p_anc["x"] - _bx0, _p_anc["y"] - _by0, _p_anc["z"] - _bz0
                        if abs(_ddx) > 1e-4 or abs(_ddy) > 1e-4 or abs(_ddz) > 1e-4:
                            _ch_m["x"] += _ddx
                            _ch_m["y"] = max(0.0, _ch_m["y"] + _ddy)
                            _ch_m["z"] += _ddz
                _anc_before = {id(o): (o["x"], o["y"], o["z"]) for o in self.objs}
            if len(surf_movers) > 1:
                for _ in range(6):
                    for i_s in range(len(surf_movers)):
                        for j_s in range(i_s + 1, len(surf_movers)):
                            sa, sb = surf_movers[i_s], surf_movers[j_s]
                            min_d = (sa["w"] + sb["w"]) * 0.5
                            dx_s, dy_s, dz_s = sb["x"] - sa["x"], sb["y"] - sa["y"], sb["z"] - sa["z"]
                            ds = self.math.hypot(dx_s, dy_s, dz_s)
                            if 1e-4 < ds < min_d:
                                ov = (min_d - ds) * 0.45
                                nx_p, ny_p, nz_p = dx_s / ds, dy_s / ds, dz_s / ds
                                if abs(sb["y"] - sa["y"]) < 6.0:
                                    ny_p = 0.0
                                    hor_l = self.math.hypot(nx_p, nz_p) or 1.0
                                    nx_p /= hor_l; nz_p /= hor_l
                                w_a = 0.50
                                w_b = 0.50
                                sa["vx"] = sa["vy"] = sa["vz"] = 0.0
                                sb["vx"] = sb["vy"] = sb["vz"] = 0.0
                                sa["x"] -= nx_p * ov * w_a; sa["y"] = max(0.0, sa["y"] - ny_p * ov * w_a); sa["z"] -= nz_p * ov * w_a
                                sb["x"] += nx_p * ov * w_b; sb["y"] = max(0.0, sb["y"] + ny_p * ov * w_b); sb["z"] += nz_p * ov * w_b
        # === ЧИСТАЯ СТЫКОВКА ЗАГОТОВОК ЛЮБЫХ РАЗМЕРОВ (+ к центрам | N ровно на полшара в ямку | - отталкивание) ===
        md_r = getattr(self, "_macro_dock_rule", None)
        if md_r:
            m1_n, m2_n, md_str = md_r["m1"], md_r["m2"], float(md_r["strength"])
            g1_objs = [o for o in self.objs if o.get("_macro_name") == m1_n]
            g2_objs = [o for o in self.objs if o.get("_macro_name") == m2_n]
            insts1 = sorted({o.get("_macro_inst") for o in g1_objs})
            insts2 = sorted({o.get("_macro_inst") for o in g2_objs})
            i1_sel = md_r.get("i1") if md_r.get("i1") is not None else (insts1[0] if insts1 else None)
            i2_sel = md_r.get("i2") if md_r.get("i2") is not None else (insts1[1] if (m1_n == m2_n and len(insts1) >= 2) else (insts2[0] if insts2 else None))
            if i1_sel is not None and i2_sel is not None:
                a_grp = [o for o in g1_objs if o.get("_macro_inst") == i1_sel]
                b_grp = [o for o in g2_objs if o.get("_macro_inst") == i2_sel]
            else:
                a_grp = b_grp = []
            if a_grp and b_grp:
                # Держим оба слоя вне падающей гравитации, чтобы физика не разваливала их!
                for _og in (a_grp + b_grp):
                    _og["vx"] = _og["vy"] = _og["vz"] = 0.0
                    if _og.get("_morph_target_obj") is None:
                        _og["_morph_target_obj"] = _og
                        _og["_morph_offset"] = (0.0, 0.0, 0.0)
                        _og["_morph_surface_mode"] = False
                        _og["_morph_locked"] = True
                if not md_r.get("settled", False):
                    a_poles = [o for o in a_grp if o["tag"].lower() == "bis/4"]
                    b_poles = [o for o in b_grp if o["tag"].lower() == "bis/4"]
                    src_a_g = a_poles if (a_poles and b_poles) else a_grp
                    src_b_g = b_poles if (a_poles and b_poles) else b_grp

                    # Геометрические центры обоих рядов (работает для любого количества и любого размера шариков!)
                    ax_c = (min(o["x"] for o in src_a_g) + max(o["x"] for o in src_a_g)) * 0.5
                    ay_c = (min(o["y"] for o in src_a_g) + max(o["y"] for o in src_a_g)) * 0.5
                    az_c = (min(o["z"] for o in src_a_g) + max(o["z"] for o in src_a_g)) * 0.5
                    bx_c = (min(o["x"] for o in src_b_g) + max(o["x"] for o in src_b_g)) * 0.5
                    by_c = (min(o["y"] for o in src_b_g) + max(o["y"] for o in src_b_g)) * 0.5
                    bz_c = (min(o["z"] for o in src_b_g) + max(o["z"] for o in src_b_g)) * 0.5

                    dx, dy, dz = bx_c - ax_c, by_c - ay_c, bz_c - az_c
                    adx, ady, adz = abs(dx), abs(dy), abs(dz)
                    avg_r = (sum(o["w"] for o in src_a_g) / len(src_a_g) + sum(o["w"] for o in src_b_g) / len(src_b_g)) * 0.25

                    min_gap = min(
                        self.math.hypot(ob["x"] - oa["x"], ob["y"] - oa["y"], ob["z"] - oa["z"]) - (oa["w"] + ob["w"]) * 0.5
                        for oa in src_a_g for ob in src_b_g
                    )
                    if md_r.get("polarity") == "-":
                        rep_lim = float(md_r.get("repel_dist", 180.0))
                        if min_gap >= rep_lim:
                            md_r["settled"] = True
                        else:
                            step_r = min(rep_lim - min_gap, max(0.5, md_str * 0.35))
                            if adx >= ady and adx >= adz:
                                rx_s, ry_s, rz_s = (step_r if dx >= 0 else -step_r), 0.0, 0.0
                            elif adz >= adx and adz >= ady:
                                rx_s, ry_s, rz_s = 0.0, 0.0, (step_r if dz >= 0 else -step_r)
                            else:
                                rx_s, ry_s, rz_s = 0.0, (step_r if dy >= 0 else -step_r), 0.0
                            for o_mv in b_grp:
                                o_mv["x"] += rx_s; o_mv["y"] = max(12.0, o_mv["y"] + ry_s); o_mv["z"] += rz_s
                                o_mv["_morph_target_obj"] = o_mv
                    else:
                        # Для "N" (между): если у обоих рядов одинаковая чётность (оба нечётные или оба чётные) -> сдвигаем ровно на 1 радиус (полшара),
                        # если один чётный (4), а другой нечётный (3) -> их центры УЖЕ смещены на полшара (сдвиг = 0)!
                        same_parity = ((len(src_a_g) % 2) == (len(src_b_g) % 2))
                        nest_off = (avg_r if same_parity else 0.0) if md_r.get("nest_between", False) else (0.0 if same_parity else avg_r)
                        if adx >= ady and adx >= adz:
                            al_x, al_y, al_z = 0.0, ay_c - by_c, (az_c + nest_off) - bz_c
                        elif adz >= adx and adz >= ady:
                            al_x, al_y, al_z = (ax_c + nest_off) - bx_c, ay_c - by_c, 0.0
                        else:
                            al_x, al_y, al_z = (ax_c + nest_off) - bx_c, 0.0, az_c - bz_c

                        pred_gap = min(
                            self.math.hypot((ob["x"] + al_x) - oa["x"], (ob["y"] + al_y) - oa["y"], (ob["z"] + al_z) - oa["z"]) - (oa["w"] + ob["w"]) * 0.5
                            for oa in src_a_g for ob in src_b_g
                        )
                        # Глубина посадки в ямку пропорциональна радиусу шаров (работает для любого диаметра!)
                        target_gap = 0.05
                        fwd_rem = pred_gap - target_gap
                        if adx >= ady and adx >= adz:
                            fw_x, fw_y, fw_z = (-fwd_rem if dx >= 0 else fwd_rem), 0.0, 0.0
                        elif adz >= adx and adz >= ady:
                            fw_x, fw_y, fw_z = 0.0, 0.0, (-fwd_rem if dz >= 0 else fwd_rem)
                        else:
                            fw_x, fw_y, fw_z = 0.0, (-fwd_rem if dy >= 0 else fwd_rem), 0.0

                        tot_x, tot_y, tot_z = al_x + fw_x, al_y + fw_y, al_z + fw_z
                        tot_d = self.math.hypot(tot_x, tot_y, tot_z)
                        if tot_d <= 0.25:
                            for o_mv in b_grp:
                                o_mv["x"] += tot_x; o_mv["y"] = max(12.0, o_mv["y"] + tot_y); o_mv["z"] += tot_z
                                o_mv["_morph_target_obj"] = o_mv
                            md_r["settled"] = True
                        else:
                            step_px = min(tot_d, max(0.4, md_str * 0.35))
                            rat = step_px / tot_d
                            for o_mv in b_grp:
                                o_mv["x"] += tot_x * rat; o_mv["y"] = max(12.0, o_mv["y"] + tot_y * rat); o_mv["z"] += tot_z * rat
                                o_mv["_morph_target_obj"] = o_mv

        # === ДИПОЛЬНАЯ ФИЗИКА НЕОКУБА (+ притяжение | chain шарнир | - жёсткое отталкивание близких шаров на силу S) ===
        for dip_r in list(getattr(self, "_dipole_magnet_rules", []) or []):
            dt_tag = dip_r["target"]
            dt_col = dip_r["color"]
            dt_mode = dip_r.get("mode", "chain")
            dt_str = float(dip_r["strength"])
            dt_rad = float(dip_r.get("radius", 0.0))
            if not hasattr(self, "_dipole_bonds"):
                self._dipole_bonds = []
            if dt_mode == "-":
                self._dipole_bonds.clear()
            m_objs = [
                o for o in self.objs
                if (o.get("_mag_mono_pole") is not None)
                or ((not dt_tag or o["kind"].lower() == dt_tag or o["tag"].lower().split("/")[0] == dt_tag or o["tag"].lower() == dt_tag)
                    and (not dt_col or str(o.get("color", "")).strip().lower() == dt_col))
            ]
            nearest_for = {}
            if dt_mode == "+":
                for o_src in m_objs:
                    best_n, best_d2 = None, 1e18
                    for o_dst in m_objs:
                        if o_dst is o_src: continue
                        d2_n = (o_dst["x"] - o_src["x"])**2 + (o_dst["y"] - o_src["y"])**2 + (o_dst["z"] - o_src["z"])**2
                        if d2_n < best_d2:
                            best_d2, best_n = d2_n, o_dst
                    if best_n is not None:
                        nearest_for[id(o_src)] = id(best_n)

            bonded_set = {(id(a), id(b)) for a, b, _ in self._dipole_bonds} | {(id(b), id(a)) for a, b, _ in self._dipole_bonds}
            for i_d in range(len(m_objs)):
                for j_d in range(i_d + 1, len(m_objs)):
                    oa, ob = m_objs[i_d], m_objs[j_d]
                    if dt_mode == "+" and nearest_for.get(id(oa)) != id(ob) and nearest_for.get(id(ob)) != id(oa):
                        continue
                    dx = ob["x"] - oa["x"]
                    dy = (ob["y"] + ob["h"] * 0.5) - (oa["y"] + oa["h"] * 0.5)
                    dz = ob["z"] - oa["z"]
                    dist = self.math.hypot(dx, dy, dz)
                    if dist < 1e-4:
                        ux, uy, uz = 0.707, 0.15, 0.707
                        dist = 0.01
                    else:
                        ux, uy, uz = dx / dist, dy / dist, dz / dist

                    min_touch = (oa["w"] + ob["w"]) * 0.5
                    pa_mono = oa.get("_mag_mono_pole")
                    pb_mono = ob.get("_mag_mono_pole")
                    if pa_mono is not None and pb_mono is not None:
                        sign_f = -1.0 if (pa_mono * pb_mono) > 0 else 1.0
                    elif dt_mode == "-":
                        sign_f = -1.0
                    else:
                        sign_f = 1.0

                    # Жёсткое отталкивание при сближении на силу S (режим "-" или одноимённые полюса)
                    if sign_f < 0.0:
                        repel_zone = dt_rad if dt_rad > 0.0 else (min_touch * 2.6)
                        if dist <= repel_zone:
                            closeness = max(0.25, 1.0 - (dist / max(1.0, repel_zone)))
                            kick = max(0.65, dt_str * 0.42) * closeness
                            a_pin = bool(oa.get("_kropid_to") or oa.get("_pekati_cfg"))
                            b_pin = bool(ob.get("_kropid_to") or ob.get("_pekati_cfg"))
                            if not a_pin:
                                oa.pop("_morph_target_obj", None)
                                oa["vx"] = max(-24.0, min(24.0, float(oa.get("vx", 0.0)) - ux * kick))
                                oa["vy"] = max(0.0, min(18.0, float(oa.get("vy", 0.0)) + abs(uy) * kick * 0.35 + (kick * 0.18 if dist < min_touch * 1.15 else 0.0)))
                                oa["vz"] = max(-24.0, min(24.0, float(oa.get("vz", 0.0)) - uz * kick))
                            if not b_pin:
                                ob.pop("_morph_target_obj", None)
                                ob["vx"] = max(-24.0, min(24.0, float(ob.get("vx", 0.0)) + ux * kick))
                                ob["vy"] = max(0.0, min(18.0, float(ob.get("vy", 0.0)) + abs(uy) * kick * 0.35 + (kick * 0.18 if dist < min_touch * 1.15 else 0.0)))
                                ob["vz"] = max(-24.0, min(24.0, float(ob.get("vz", 0.0)) + uz * kick))
                        continue

                    if dt_rad > 0.0 and dist > dt_rad:
                        continue
                    falloff = ((1.0 - dist / dt_rad) ** 1.35) if dt_rad > 0.0 else 1.0
                    f_base = min(0.85, max(0.32, dt_str * 0.065) * max(0.25, falloff))

                    if dist <= min_touch * 1.12:
                        oa["vx"] *= 0.35; oa["vy"] *= 0.45; oa["vz"] *= 0.35
                        ob["vx"] *= 0.35; ob["vy"] *= 0.45; ob["vz"] *= 0.35
                        if dt_mode == "chain" and (id(oa), id(ob)) not in bonded_set:
                            deg_a = sum(1 for x, y, _ in self._dipole_bonds if x is oa or y is oa)
                            deg_b = sum(1 for x, y, _ in self._dipole_bonds if x is ob or y is ob)
                            if deg_a < 4 and deg_b < 4:
                                self._dipole_bonds.append((oa, ob, min_touch))
                                bonded_set.add((id(oa), id(ob)))
                                bonded_set.add((id(ob), id(oa)))
                    else:
                        a_pin = bool(oa.get("_kropid_to") or oa.get("_pekati_cfg") or (oa["kind"] in ("pekstand", "pekbatch") and float(oa.get("jbou", 0.0)) <= 0.0))
                        b_pin = bool(ob.get("_kropid_to") or ob.get("_pekati_cfg") or (ob["kind"] in ("pekstand", "pekbatch") and float(ob.get("jbou", 0.0)) <= 0.0))
                        if not a_pin:
                            oa["vx"] = float(oa.get("vx", 0.0)) + ux * f_base
                            oa["vy"] = float(oa.get("vy", 0.0)) + uy * f_base * 0.7
                            oa["vz"] = float(oa.get("vz", 0.0)) + uz * f_base
                        if not b_pin:
                            ob["vx"] = float(ob.get("vx", 0.0)) - ux * f_base
                            ob["vy"] = float(ob.get("vy", 0.0)) - uy * f_base * 0.7
                            ob["vz"] = float(ob.get("vz", 0.0)) - uz * f_base

            # Удерживаем шарнирные связи Неокуба (до 4 связей на шар для 3D-решётки)
            for _ in range(3):
                for oa, ob, rest_d in self._dipole_bonds:
                    if oa not in self.objs or ob not in self.objs: continue
                    dx_b = ob["x"] - oa["x"]
                    dy_b = (ob["y"] + ob["h"] * 0.5) - (oa["y"] + oa["h"] * 0.5)
                    dz_b = ob["z"] - oa["z"]
                    d_now = self.math.hypot(dx_b, dy_b, dz_b)
                    if d_now > 1e-4 and abs(d_now - rest_d) > 0.25:
                        diff_b = (d_now - rest_d) / d_now * 0.42
                        oa["x"] += dx_b * diff_b; oa["y"] = max(0.0, oa["y"] + dy_b * diff_b); oa["z"] += dz_b * diff_b
                        ob["x"] -= dx_b * diff_b; ob["y"] = max(0.0, ob["y"] - dy_b * diff_b); ob["z"] -= dz_b * diff_b

        # Адресное притяжение по правилу Vamz <объект> sPektr #HEX ~> zogl <~ S <сила>
        tm_rule = getattr(self, "_target_magnet_rule", None)
        if tm_rule:
            t_tag = tm_rule["target"]
            t_col = tm_rule["color"]
            t_str = float(tm_rule["strength"])
            m_list = [
                o for o in self.objs
                if not o.get("_kropid_to") and not o.get("_pekati_cfg")
                and str(o.get("color", "")).strip().lower() == t_col
                and (not t_tag or o["tag"].lower() == t_tag or o["kind"].lower() == t_tag)
            ]
            for i_m in range(len(m_list)):
                for j_m in range(i_m + 1, len(m_list)):
                    oa, ob = m_list[i_m], m_list[j_m]
                    dx_m, dy_m, dz_m = ob["x"] - oa["x"], ob["y"] - oa["y"], ob["z"] - oa["z"]
                    dist_m = self.math.hypot(dx_m, dy_m, dz_m)
                    min_sep = (oa["w"] + ob["w"]) * 0.48
                    if min_sep < dist_m < 1400.0:
                        f_mag = (t_str * 0.14) * (1.0 - dist_m / 1400.0)
                        nx_m, ny_m, nz_m = dx_m / dist_m, dy_m / dist_m, dz_m / dist_m
                        oa["vx"] += nx_m * f_mag; oa["vy"] += ny_m * f_mag * 0.45; oa["vz"] += nz_m * f_mag
                        ob["vx"] -= nx_m * f_mag; ob["vy"] -= ny_m * f_mag * 0.45; ob["vz"] -= nz_m * f_mag
        for _o_pf in self.objs:
            _o_pf["_prev_frame_xyz"] = (_o_pf["x"], _o_pf["y"], _o_pf["z"])
        self._step_balls_physics_fast()
        # Физика динамических кубов/бочек (pekstand / pekbatch с jbou > 0) и синхронизация предметов в руке (Kropid ... Chel Grand / _kropid_to)
        for ob_dyn in self.objs:
            if ob_dyn["kind"] in ("pekstand", "pekbatch") and float(ob_dyn.get("jbou", 0.0)) <= 0.0 and not ob_dyn.get("_in_throw", False):
                ob_dyn["vx"] = ob_dyn["vy"] = ob_dyn["vz"] = 0.0
            elif ob_dyn["kind"] in ("pekstand", "pekbatch") and (float(ob_dyn.get("jbou", 0.0)) > 0.0 or ob_dyn.get("_in_throw", False)) and not ob_dyn.get("_kropid_to") and not ob_dyn.get("_pekati_cfg"):
                j_mul = float(ob_dyn.get("_jump_spd_mul", 1.0))
                ob_dyn["vy"] = max(-45.0, min(250.0, float(ob_dyn.get("vy", 0.0)) - 0.35 * j_mul))
                on_gnd_d = self._move_with_3d_collisions(ob_dyn, float(ob_dyn.get("vx", 0.0)) * j_mul, ob_dyn["vy"] * (j_mul ** 0.55), float(ob_dyn.get("vz", 0.0)) * j_mul)
                if on_gnd_d:
                    ob_dyn.pop("_jump_spd_mul", None)
                if on_gnd_d: ob_dyn.pop("_ballistic_flight", None)
                fric_d = 0.86 if on_gnd_d else (1.0 if ob_dyn.get("_ballistic_flight") else 0.985)
                ob_dyn["vx"] = float(ob_dyn.get("vx", 0.0)) * fric_d
                ob_dyn["vz"] = float(ob_dyn.get("vz", 0.0)) * fric_d
                if abs(ob_dyn["vx"]) < 0.04 and abs(ob_dyn["vz"]) < 0.04 and abs(ob_dyn["vy"]) < 0.05:
                    ob_dyn["vx"] = ob_dyn["vz"] = 0.0
                    ob_dyn.pop("_in_throw", None)
                if ob_dyn["y"] < 0.0:
                    ob_dyn["y"] = 20.5
                    ob_dyn["vy"] = 0.0

        # Синхронное следование pekati: повторяет шаг и прыжок цели (Chel / Chel blog / Chel Grand / объект / точка)
        for ob_pk in self.objs:
            pk_cfg = ob_pk.get("_pekati_cfg")
            if not pk_cfg: continue
            mode_pk = pk_cfg.get("mode", "obj")
            spd_pk = float(pk_cfg.get("speed", 6.5))
            ox_p, oy_p, oz_p = pk_cfg.get("offset", (0.0, 0.0, 0.0))
            tx_p = ob_pk["x"]; ty_p = ob_pk["y"]; tz_p = ob_pk["z"]
            tgt_yaw_p = None
            lead_dx = lead_dy = lead_dz = 0.0

            if mode_pk == "point":
                tx_p, ty_p, tz_p = ox_p, oy_p, oz_p
            elif mode_pk == "chel_blog" and self.chel is not None:
                ch_p = self.chel
                is_fpv_p = (getattr(self, "cam_dist", 240.0) < 42.0)
                yaw_p = self.cam_yaw
                pitch_p = self.cam_pitch if is_fpv_p else (self.cam_pitch * 0.75)
                fx_p, fz_p = -math.sin(yaw_p), self.math.cos(yaw_p)
                rx_p, rz_p = -math.cos(yaw_p), -math.sin(yaw_p)
                cp_p, sp_p = self.math.cos(pitch_p), self.math.sin(pitch_p)
                bx_p = self.cam_x if is_fpv_p else ch_p["x"]
                by_p = self.cam_y if is_fpv_p else (ch_p["y"] + ch_p["h"] * 0.75)
                bz_p = self.cam_z if is_fpv_p else ch_p["z"]
                for _h_list in (getattr(self, "key_hooks", []), getattr(self, "key_press_hooks", []), getattr(self, "event_hooks", [])):
                    for _h_item in _h_list:
                        _act_s = _h_item[1] if isinstance(_h_item, (tuple, list)) and len(_h_item) >= 2 else ""
                        if "grand" in _act_s.lower() and "[" in _act_s and ob_pk["tag"].lower() in _act_s.lower():
                            _br_s = _act_s[_act_s.find("["):_act_s.find("]")+1]
                            ox_p, oy_p, oz_p = self._parse_3d_xyz(_br_s, 0.0, -35.0, 185.0)
                            ob_pk["_grand_off"] = (ox_p, oy_p, oz_p)
                            break
                tx_p = bx_p + rx_p * ox_p + fx_p * cp_p * oz_p
                ty_p = max(0.0, by_p + oy_p + sp_p * oz_p)
                tz_p = bz_p + rz_p * ox_p + fz_p * cp_p * oz_p
                dx_cb = (tx_p - ob_pk["x"]) * 0.24
                dy_cb = (ty_p - ob_pk["y"]) * 0.24
                dz_cb = (tz_p - ob_pk["z"]) * 0.24
                ob_pk["solid"] = ob_pk.get("_orig_solid", True)
                self._move_with_3d_collisions(ob_pk, dx_cb, 0.0, 0.0)
                self._move_with_3d_collisions(ob_pk, 0.0, 0.0, dz_cb)
                self._move_with_3d_collisions(ob_pk, 0.0, dy_cb, 0.0)
                # Опускаем до самой поверхности пола без зазора и не даём провалиться сквозь пол
                for pl_f in self.objs:
                    if pl_f is not ob_pk and pl_f.get("solid", True) and pl_f["kind"] in ("pekstand", "pekbatch"):
                        top_f = float(pl_f["y"]) + float(pl_f["h"])
                        if (abs(ob_pk["x"] - pl_f["x"]) <= (ob_pk["w"] + pl_f["w"]) * 0.5 and
                            abs(ob_pk["z"] - pl_f["z"]) <= (ob_pk["d"] + pl_f["d"]) * 0.5 and
                            ob_pk["y"] < top_f and ob_pk["y"] >= float(pl_f["y"]) - 5.0):
                            ob_pk["y"] = top_f
                cur_ry_cb = float(ob_pk.get("ry", 0.0))
                diff_ry_cb = (math.degrees(yaw_p) - cur_ry_cb + 180.0) % 360.0 - 180.0
                ob_pk["ry"] = cur_ry_cb + diff_ry_cb * 0.38
                ob_pk["vx"] = ob_pk["vy"] = ob_pk["vz"] = 0.0
                ob_pk["_skip_grand_tick"] = True
                continue
            elif mode_pk == "chel_grand" and self.chel is not None:
                ch_p = self.chel
                yaw_p = self.cam_yaw if getattr(self, "cam_dist", 240.0) < 42.0 else ch_p.get("yaw", 0.0)
                fx_p, fz_p = -math.sin(yaw_p), self.math.cos(yaw_p)
                rx_p, rz_p = -math.cos(yaw_p), -math.sin(yaw_p)
                tx_p = ch_p["x"] + rx_p * ox_p + fx_p * oz_p
                ty_p = ch_p["y"] + ch_p["h"] * 0.55 + oy_p
                tz_p = ch_p["z"] + rz_p * ox_p + fz_p * oz_p
                tgt_yaw_p = math.degrees(yaw_p)
            else:
                t_list_p = self._find_3d_objs(pk_cfg.get("target", "chel"))
                if not t_list_p: continue
                t_ob = t_list_p[0]
                if t_ob is ob_pk: continue
                prev_pos = pk_cfg.get("_prev_t_pos")
                if prev_pos is not None:
                    lead_dx = t_ob["x"] - prev_pos[0]
                    lead_dy = t_ob["y"] - prev_pos[1]
                    lead_dz = t_ob["z"] - prev_pos[2]
                pk_cfg["_prev_t_pos"] = (t_ob["x"], t_ob["y"], t_ob["z"])

                if pk_cfg.get("has_custom_off", False):
                    tx_p = t_ob["x"] + ox_p
                    ty_p = (t_ob["y"] + oy_p) if abs(oy_p) > 0.1 else ob_pk["y"]
                    tz_p = t_ob["z"] + oz_p
                else:
                    init_rel = pk_cfg.get("_init_rel_off")
                    if init_rel is None:
                        init_rel = (ob_pk["x"] - t_ob["x"], ob_pk["y"] - t_ob["y"], ob_pk["z"] - t_ob["z"])
                        pk_cfg["_init_rel_off"] = init_rel
                    tx_p = t_ob["x"] + init_rel[0]
                    ty_p = (t_ob["y"] + init_rel[1]) if pk_cfg.get("allow_jump", True) else ob_pk["y"]
                    tz_p = t_ob["z"] + init_rel[2]

            blend_k = min(0.32, max(0.14, spd_pk * 0.032))
            vx_p = lead_dx + (tx_p - (ob_pk["x"] + lead_dx)) * blend_k
            vy_p = (lead_dy + (ty_p - (ob_pk["y"] + lead_dy)) * blend_k) if (mode_pk in ("chel_blog", "chel_grand", "point") or pk_cfg.get("allow_jump", True)) else 0.0
            vz_p = lead_dz + (tz_p - (ob_pk["z"] + lead_dz)) * blend_k

            if abs(vx_p) > 0.02 or abs(vy_p) > 0.02 or abs(vz_p) > 0.02:
                if ob_pk.get("solid", True) and ob_pk["kind"] in ("pekstand", "pekbatch", "bis", "chel"):
                    ox_prev, oy_prev, oz_prev = ob_pk["x"], ob_pk["y"], ob_pk["z"]
                    if abs(vx_p) > 1e-4:
                        self._move_with_3d_collisions(ob_pk, vx_p, 0.0, 0.0)
                    if abs(vz_p) > 1e-4:
                        self._move_with_3d_collisions(ob_pk, 0.0, 0.0, vz_p)
                    if self.math.hypot(ob_pk["x"] - ox_prev, ob_pk["z"] - oz_prev) > 45.0:
                        ob_pk["x"], ob_pk["z"] = ox_prev, oz_prev
                    if (mode_pk in ("chel_blog", "chel_grand", "point") or pk_cfg.get("allow_jump", True)) and abs(vy_p) > 1e-4:
                        self._move_with_3d_collisions(ob_pk, 0.0, vy_p, 0.0)
                    else:
                        ob_pk["vy"] = max(-12.0, float(ob_pk.get("vy", 0.0)) - 0.35)
                        self._move_with_3d_collisions(ob_pk, 0.0, ob_pk["vy"], 0.0)
                    if ob_pk["y"] < 0.0:
                        ob_pk["y"] = 20.5
                        ob_pk["vy"] = 0.0
                    # Если задано "pekati zogl Chel" — упор блока в стену или потолок жёстко останавливает самого Chel!
                    if pk_cfg.get("rigid_zogl") and self.chel is not None:
                        rem_x = (ox_prev + vx_p) - ob_pk["x"]
                        rem_z = (oz_prev + vz_p) - ob_pk["z"]
                        if abs(rem_x) > 0.15 and abs(vx_p) > 0.05:
                            self.chel["x"] -= rem_x
                        if abs(rem_z) > 0.15 and abs(vz_p) > 0.05:
                            self.chel["z"] -= rem_z
                        if abs(vy_p) > 0.05 and ((oy_prev + vy_p) - ob_pk["y"]) > 0.25 and vy_p > 0:
                            self.chel["y"] -= ((oy_prev + vy_p) - ob_pk["y"])
                            self.chel["vy"] = min(0.0, float(self.chel.get("vy", 0.0)))
                        pk_cfg["_prev_t_pos"] = (self.chel["x"], self.chel["y"], self.chel["z"])
                else:
                    ob_pk["x"] += vx_p
                    ob_pk["y"] += vy_p
                    ob_pk["z"] += vz_p
                ob_pk["vx"] = vx_p; ob_pk["vy"] = vy_p; ob_pk["vz"] = vz_p
            else:
                ob_pk["vx"] = ob_pk["vy"] = ob_pk["vz"] = 0.0
            if tgt_yaw_p is not None:
                cur_ry = float(ob_pk.get("ry", 0.0))
                diff_ry = (tgt_yaw_p - cur_ry + 180.0) % 360.0 - 180.0
                ob_pk["ry"] = cur_ry + diff_ry * 0.25

        for ob_kr in self.objs:
            if ob_kr.pop("_skip_grand_tick", False): continue
            kt = ob_kr.get("_kropid_to")
            if not kt: continue
            if kt == "chel_grand" and self.chel is not None:
                ch_g = self.chel
                is_fpv_g = (getattr(self, "cam_dist", 240.0) < 42.0)
                yaw_g = self.cam_yaw if is_fpv_g else ch_g.get("yaw", 0.0)
                pitch_g = self.cam_pitch if is_fpv_g else 0.0
                fx_g, fz_g = -math.sin(yaw_g), self.math.cos(yaw_g)
                rx_g, rz_g = -math.cos(yaw_g), -math.sin(yaw_g)
                cp_g, sp_g = self.math.cos(pitch_g), self.math.sin(pitch_g)
                ox_g, oy_g, oz_g = ob_kr.get("_grand_off", (0.0, -35.0, 185.0))
                for _h_list in (getattr(self, "key_hooks", []), getattr(self, "key_press_hooks", []), getattr(self, "event_hooks", [])):
                    for _h_item in _h_list:
                        _act_s = _h_item[1] if isinstance(_h_item, (tuple, list)) and len(_h_item) >= 2 else ""
                        if "grand" in _act_s.lower() and "[" in _act_s and ob_kr["tag"].lower() in _act_s.lower():
                            _br_s = _act_s[_act_s.find("["):_act_s.find("]")+1]
                            ox_g, oy_g, oz_g = self._parse_3d_xyz(_br_s, 0.0, -35.0, 185.0)
                            ob_kr["_grand_off"] = (ox_g, oy_g, oz_g)
                            break
                base_x_g = self.cam_x if is_fpv_g else ch_g["x"]
                base_y_g = self.cam_y if is_fpv_g else (ch_g["y"] + ch_g["h"] * 0.62)
                base_z_g = self.cam_z if is_fpv_g else ch_g["z"]
                tx_g = base_x_g + rx_g * ox_g + fx_g * cp_g * oz_g
                ty_g = max(0.0, base_y_g + oy_g + sp_g * oz_g)
                tz_g = base_z_g + rz_g * ox_g + fz_g * cp_g * oz_g
                # Плавная физическая тяга к точке перед взглядом с проверкой стен, пола и коллизии с самим Chel!
                dx_g = (tx_g - ob_kr["x"]) * 0.35
                dy_g = (ty_g - ob_kr["y"]) * 0.35
                dz_g = (tz_g - ob_kr["z"]) * 0.35
                ob_kr["solid"] = ob_kr.get("_orig_solid", True)
                self._move_with_3d_collisions(ob_kr, dx_g, dy_g, dz_g)
                # Не даём кубу войти внутрь самого Chel (игрок для куба тоже zogl!)
                min_sep_x = max(18.0, ch_g["w"] * 0.25) + ob_kr["w"] * 0.5
                min_sep_z = max(18.0, ch_g["d"] * 0.25) + ob_kr["d"] * 0.5
                if (ob_kr["y"] + ob_kr["h"] > ch_g["y"] + 4.0) and (ob_kr["y"] < ch_g["y"] + ch_g["h"] - 4.0):
                    ov_gx = min_sep_x - abs(ob_kr["x"] - ch_g["x"])
                    ov_gz = min_sep_z - abs(ob_kr["z"] - ch_g["z"])
                    if ov_gx > 0 and ov_gz > 0:
                        if ov_gx < ov_gz:
                            ob_kr["x"] += (-ov_gx if ob_kr["x"] < ch_g["x"] else ov_gx)
                        else:
                            ob_kr["z"] += (-ov_gz if ob_kr["z"] < ch_g["z"] else ov_gz)
                ob_kr["ry"] = math.degrees(yaw_g)
                ob_kr["vx"] = ob_kr["vy"] = ob_kr["vz"] = 0.0
            else:
                parents_k = self._find_3d_objs(kt)
                if parents_k:
                    pr_o = parents_k[0]
                    ox_k, oy_k, oz_k = ob_kr.get("_kropid_off", (0.0, pr_o["h"], 0.0))
                    ob_kr["x"] = pr_o["x"] + ox_k
                    ob_kr["y"] = pr_o["y"] + oy_k
                    ob_kr["z"] = pr_o["z"] + oz_k
                    ob_kr["vx"] = ob_kr["vy"] = ob_kr["vz"] = 0.0



        if not hasattr(self, "_cd_3d"): self._cd_3d = {}
        # Универсальный обработчик составных условий pska -Условие1 Условие2 ...- в 3D (выполняются ВСЕ условия одновременно!)
        for ev_c, act_c in list(self.event_hooks):
            ev_s = ev_c.strip()
            if "~>" not in ev_s and "[" not in ev_s and re.match(r"^chel(?:_\d+)?\b", ev_s, re.I) and self.chel is not None:
                tokens_cond = re.findall(r"Bomkl\s*(?:>=|>|<=|<|=|==)\s*[0-9.]+|Prizem\s+S\s*(?:>=|>|<=|<|=|==)\s*[0-9.]+|pekjump|perdia|vpekrid|prisel|dipma", ev_s, re.I)
                if tokens_cond:
                    all_ok = True
                    for tc in tokens_cond:
                        tcl = tc.lower().strip()
                        if tcl == "pekjump":
                            if self.chel.get("_grounded", True) and float(self.chel.get("vy", 0.0)) <= 0.5:
                                all_ok = False; break
                        elif tcl == "perdia":
                            if abs(float(self.chel.get("walk_phase", 0.0)) - float(self.chel.get("_prev_wp_pska", 0.0))) < 1e-4 or self.chel.get("_backpedal", False):
                                all_ok = False; break
                        elif tcl == "vpekrid":
                            if not self.chel.get("_backpedal", False):
                                all_ok = False; break
                        elif tcl == "prisel":
                            if not self.chel.get("_crouching", False):
                                all_ok = False; break
                        elif tcl == "dipma":
                            if (not self.chel.get("_grounded", True)) or abs(float(self.chel.get("walk_phase", 0.0)) - float(self.chel.get("_prev_wp_pska", 0.0))) > 1e-4:
                                all_ok = False; break
                        elif tcl.startswith("bomkl"):
                            mb_m = re.match(r"^bomkl\s*(>=|>|<=|<|=|==)\s*([0-9.]+)$", tcl)
                            if mb_m:
                                cb = float(self.vars.get("Bomkl", 5.0)); rb = float(mb_m.group(2)); opb = mb_m.group(1)
                                okb = (cb >= rb) if opb == ">=" else ((cb > rb) if opb == ">" else ((cb <= rb) if opb == "<=" else ((cb < rb) if opb == "<" else abs(cb - rb) < 0.01)))
                                if not okb: all_ok = False; break
                        elif tcl.startswith("prizem"):
                            mp_m = re.match(r"^prizem\s+s\s*(>=|>|<=|<|=|==)\s*([0-9.]+)$", tcl)
                            if mp_m:
                                cs = float(self.chel.get("_last_prizem_s", 0.0)) if _now_dt <= float(self.chel.get("_prizem_s_until", 0.0)) else 0.0
                                ts = float(mp_m.group(2)); opp = mp_m.group(1)
                                okp = (cs > ts) if opp == ">" else ((cs >= ts) if opp == ">=" else abs(cs - ts) < 0.5)
                                if not okp: all_ok = False; break
                    cd_mc = ("__mcond3__", ev_c, act_c)
                    if all_ok and not self._cd_3d.get(cd_mc, False):
                        self._cd_3d[cd_mc] = True
                        if act_c.strip().lower() in ("chel prizem s", "prizem s"):
                            self._prizem_min_bomkl = float(self.vars.get("Bomkl", 0.0))
                        else:
                            self.schedule_3d_line(act_c)
                    elif not all_ok and self._cd_3d.get(cd_mc, False):
                        self._cd_3d[cd_mc] = False
                        for ev_el, act_el_true, act_el in list(getattr(self, "else_hooks_3d", [])):
                            if ev_el == ev_c and act_el_true == act_c:
                                _act_fix = act_el.strip()
                                if re.match(r"^(?:jbou|sPektr|Speklo|pekjump|pekati|Kropid)\b", _act_fix, re.I):
                                    _m_subj = re.match(r"^(?:Dip\s+)?(\S+)\s+", act_el_true.strip(), re.I)
                                    if _m_subj:
                                        _act_fix = f"{_m_subj.group(1)} {_act_fix}"
                                self.schedule_3d_line(_act_fix)
                    continue
            # 4. Квантовый взгляд: pska -Blog ~> объект- top top Действие_1 varysh Действие_2
            m_gaze = re.match(r"^Blog(?:_\d+)?\s*~>\s*(\S+)$", ev_c.strip(), re.I)
            if m_gaze:
                gt_obj = m_gaze.group(1).strip().lower()
                cp_g = self.math.cos(self.cam_pitch)
                dx_g = -math.sin(self.cam_yaw) * cp_g
                dy_g = self.math.sin(self.cam_pitch)
                dz_g = self.math.cos(self.cam_yaw) * cp_g
                seen_now = False
                for ob_gz in self._find_3d_objs(gt_obj):
                    vx_o, vy_o, vz_o = ob_gz["x"] - self.cam_x, (ob_gz["y"] + ob_gz["h"]*0.5) - self.cam_y, ob_gz["z"] - self.cam_z
                    d_o = self.math.hypot(vx_o, vy_o, vz_o) or 1.0
                    dot_v = (vx_o * dx_g + vy_o * dy_g + vz_o * dz_g) / d_o
                    if dot_v > 0.72 and d_o < 2400.0:
                        seen_now = True; break
                cd_gz = ("__gaze__", ev_c, act_c)
                if seen_now and not self._cd_3d.get(cd_gz, False):
                    self._cd_3d[cd_gz] = True
                    self.schedule_3d_line(act_c)
                elif not seen_now and self._cd_3d.get(cd_gz, False):
                    self._cd_3d[cd_gz] = False
                    for ev_el, act_el_t, act_el_f in list(getattr(self, "else_hooks_3d", [])):
                        if ev_el == ev_c and act_el_t == act_c:
                            self.schedule_3d_line(act_el_f)
                continue
            m_pr_cond = re.match(r'^print\s+"([^"]*)"$', ev_c.strip(), re.I)
            if m_pr_cond:
                want_txt = m_pr_cond.group(1).strip().lower()
                now_pc = time.monotonic()
                has_pr_now = any(
                    isinstance(hp, dict) and now_pc < hp.get("until", now_pc + 1.0) and want_txt == str(hp.get("text", "")).strip().lower()
                    for hp in getattr(self, "hud_prints", [])
                )
                cd_pc = ("__pr_cond__", ev_c, act_c)
                if has_pr_now and not self._cd_3d.get(cd_pc, False):
                    self._cd_3d[cd_pc] = True
                    self.schedule_3d_line(act_c)
                elif not has_pr_now and self._cd_3d.get(cd_pc, False):
                    self._cd_3d[cd_pc] = False
                continue
            m_dist_nm = re.match(r"^(\S+)\s+M([0-9.]+)[CСcс]\s+nemig\s+(\S+)$", ev_s, re.I)
            if m_dist_nm:
                rad_nm = float(m_dist_nm.group(2))
                objs_a = self._find_3d_objs(m_dist_nm.group(1))
                objs_b = self._find_3d_objs(m_dist_nm.group(3))
                hit_nm = False
                for oa_n in objs_a:
                    for ob_n in objs_b:
                        if oa_n is ob_n: continue
                        surf_pad = (float(oa_n["w"]) + float(ob_n["w"])) * 0.25
                        if self.math.hypot(oa_n["x"] - ob_n["x"], 0.0, oa_n["z"] - ob_n["z"]) <= (rad_nm + surf_pad):
                            hit_nm = True; break
                    if hit_nm: break
                cd_nm = ("__dist_nm__", ev_c, act_c)
                if hit_nm and not self._cd_3d.get(cd_nm, False):
                    self._cd_3d[cd_nm] = True
                    self.schedule_3d_line(act_c)
                elif not hit_nm and self._cd_3d.get(cd_nm, False):
                    self._cd_3d[cd_nm] = False
                    for ev_el, act_el_t, act_el_f in list(getattr(self, "else_hooks_3d", [])):
                        if ev_el == ev_c and act_el_t == act_c:
                            self.schedule_3d_line(act_el_f)
                continue
            m_ev_xyz3 = re.match(r"^(\S+)\s+\[([^\]]+)\]$", ev_c.strip(), re.I)
            if m_ev_xyz3 and "~>" not in ev_c:
                t_nm3 = m_ev_xyz3.group(1).strip().lower()
                in_c3 = m_ev_xyz3.group(2)
                tx3 = ty3 = tz3 = None
                op_x = op_y = op_z = "="
                if any(k in in_c3.lower() for k in ("ip", "an", "k")):
                    mx_rng = re.search(r"(?:^|\s)ip\s+(-?[0-9.]+)\s*->\s*(-?[0-9.]+)", in_c3, re.I)
                    man_rng = re.search(r"(?:^|\s)an\s+(-?[0-9.]+)\s*->\s*(-?[0-9.]+)", in_c3, re.I)
                    mk_rng = re.search(r"(?:^|\s)k\s+(-?[0-9.]+)\s*->\s*(-?[0-9.]+)", in_c3, re.I)
                    if mx_rng:
                        op_x = "range"; tx3 = (min(float(mx_rng.group(1)), float(mx_rng.group(2))), max(float(mx_rng.group(1)), float(mx_rng.group(2))))
                    else:
                        mx3 = re.search(r"(?:^|\s)ip\s*(>=|<=|>|<|==|=)?\s*(-?[0-9.]+)", in_c3, re.I)
                        if mx3: op_x = mx3.group(1) or "="; tx3 = float(mx3.group(2))
                    if mk_rng:
                        op_y = "range"; ty3 = (min(float(mk_rng.group(1)), float(mk_rng.group(2))), max(float(mk_rng.group(1)), float(mk_rng.group(2))))
                    else:
                        mk3 = re.search(r"(?:^|\s)k\s*(>=|<=|>|<|==|=)?\s*(-?[0-9.]+)", in_c3, re.I)
                        if mk3: op_y = mk3.group(1) or "="; ty3 = float(mk3.group(2))
                    if man_rng:
                        op_z = "range"; tz3 = (min(float(man_rng.group(1)), float(man_rng.group(2))), max(float(man_rng.group(1)), float(man_rng.group(2))))
                    else:
                        man3 = re.search(r"(?:^|\s)an\s*(>=|<=|>|<|==|=)?\s*(-?[0-9.]+)", in_c3, re.I)
                        if man3: op_z = man3.group(1) or "="; tz3 = float(man3.group(2))
                else:
                    nums3 = re.findall(r"-?[0-9.]+", in_c3)
                    if len(nums3) >= 1: tx3 = float(nums3[0])
                    if len(nums3) >= 2: ty3 = float(nums3[1])
                    if len(nums3) >= 3: tz3 = float(nums3[2])
                def _cmp_ax3(cur_v, tgt_v, op_s, tol, is_chel_only_y=False):
                    if tgt_v is None: return True
                    if op_s == "range": return tgt_v[0] <= cur_v <= tgt_v[1]
                    if op_s == ">": return cur_v > tgt_v
                    if op_s == ">=": return cur_v >= tgt_v
                    if op_s == "<": return cur_v < tgt_v
                    if op_s == "<=": return cur_v <= tgt_v
                    if is_chel_only_y: return abs(cur_v - tgt_v) <= 6.0
                    return abs(cur_v - tgt_v) <= tol
                in_z3 = False
                for ob3 in self._find_3d_objs(t_nm3):
                    ok_x = _cmp_ax3(ob3["x"], tx3, op_x, 2.5)
                    ok_y = _cmp_ax3(ob3["y"], ty3, op_y, 3.0, is_chel_only_y=(ob3["kind"] == "chel" and tx3 is None and tz3 is None))
                    ok_z = _cmp_ax3(ob3["z"], tz3, op_z, 2.5)
                    if ok_x and ok_y and ok_z:
                        in_z3 = True; break
                cd_k_xyz = (ev_c, act_c)
                if in_z3 and not self._cd_3d.get(cd_k_xyz, False):
                    self._cd_3d[cd_k_xyz] = True
                    self.schedule_3d_line(act_c)
                elif not in_z3 and self._cd_3d.get(cd_k_xyz, None) is not False:
                    self._cd_3d[cd_k_xyz] = False
                    for ev_el, act_el_true, act_el in list(getattr(self, "else_hooks_3d", [])):
                        if ev_el == ev_c and act_el_true == act_c:
                            if act_el.strip().lower().startswith("pid print"):
                                self.hud_prints.clear()
                            else:
                                self.schedule_3d_line(act_el)
                continue
            m_grand_c = re.match(r"^(?:(popit|dimple)\s+)?(\S+)\s*~>\s*chel(?:_\d+)?\s+grand$", ev_c.strip(), re.I)
            if m_grand_c:
                mode_gr = (m_grand_c.group(1) or "").strip().lower()
                t_gr = m_grand_c.group(2).strip().lower()
                is_held_gr = any(
                    (o_g["tag"].lower() == t_gr or o_g["kind"].lower() == t_gr) and
                    (o_g.get("_grand_held_flag") or o_g.get("_kropid_to") in ("chel", "chel_grand") or (o_g.get("_pekati_cfg") and o_g["_pekati_cfg"].get("mode") in ("chel_blog", "chel_grand")))
                    for o_g in self.objs
                )
                if not hasattr(self, "_grand_step_3d"): self._grand_step_3d = {}
                if not hasattr(self, "_grand_dimple_idx"): self._grand_dimple_idx = {}
                if not hasattr(self, "_grand_hold_lock"): self._grand_hold_lock = {}
                st_gr = self._grand_step_3d.get(t_gr, 0)
                _gl_key = (t_gr, act_c)
                if is_held_gr:
                    if not self._grand_hold_lock.get(_gl_key, False):
                        if mode_gr == "popit" and st_gr == 0:
                            self._grand_hold_lock[_gl_key] = True
                            self._grand_step_3d[t_gr] = 1
                            self._grand_dimple_idx[t_gr] = 0
                            self.schedule_3d_line(act_c)
                        elif mode_gr == "dimple" and st_gr >= 1:
                            dimple_hooks = [(i_h, a_h) for i_h, (e_h, a_h) in enumerate(self.event_hooks) if re.match(rf"^dimple\s+{re.escape(t_gr)}\s*~>\s*chel(?:_\d+)?\s+grand$", e_h.strip(), re.I)]
                            cur_di = self._grand_dimple_idx.get(t_gr, 0)
                            if dimple_hooks:
                                target_idx, target_act = dimple_hooks[cur_di % len(dimple_hooks)]
                                if act_c == target_act:
                                    self._grand_hold_lock[_gl_key] = True
                                    self._grand_dimple_idx[t_gr] = cur_di + 1
                                    self.schedule_3d_line(act_c)
                        elif not mode_gr:
                            self._grand_hold_lock[_gl_key] = True
                            self.schedule_3d_line(act_c)
                else:
                    self._grand_hold_lock[_gl_key] = False
                continue
            if "~>" in ev_c and "prepek(" not in ev_c.lower():
                ls, rs = [x.strip() for x in ev_c.split("~>", 1)]
                m_ls_s = re.match(r"^(?:(\S+)\s+)?S\s*(>=|<=|>|<|==|=)?\s*([0-9.]+)$", ls, re.I)
                m_rs_spk = re.search(r"\bSpeklo\s*(>=|<=|>|<|==|=)?\s*([0-9.]+)%?", rs, re.I)
                req_spk_op = (m_rs_spk.group(1) or ">=") if m_rs_spk else None
                req_spk_val = (float(m_rs_spk.group(2)) / 100.0) if m_rs_spk else None
                rs_no_spk = re.sub(r"\s*\bSpeklo\s*(?:>=|<=|>|<|==|=)?\s*[0-9.]+%?", "", rs, flags=re.I).strip()
                m_rs_s = re.match(r"^(\S+)(?:\s+S\s*(>=|<=|>|<|==|=)?\s*([0-9.]+))?$", rs_no_spk, re.I)
                rs_clean = m_rs_s.group(1) if m_rs_s else rs_no_spk
                if m_ls_s:
                    src_flt_s = (m_ls_s.group(1) or "").strip()
                    op_rs = m_ls_s.group(2) or ">="
                    val_rs = float(m_ls_s.group(3))
                else:
                    src_flt_s = ls
                    op_rs = (m_rs_s.group(2) or ">=") if (m_rs_s and m_rs_s.group(3)) else None
                    val_rs = float(m_rs_s.group(3)) if (m_rs_s and m_rs_s.group(3)) else None
                hit = False
                if val_rs is not None:
                    for sb in self._find_3d_objs(rs_clean):
                        tot_f = self._sum_force_on_target(sb, src_flt_s)
                        if self._check_force_expr(tot_f, op_rs, val_rs):
                            hit = True; break
                else:
                    src_list_t = self._find_3d_objs(ls)
                    dst_list_t = self._find_3d_objs(rs_clean)
                    morph_linked = [sa for sa in src_list_t if sa.get("_morph_target_obj") in dst_list_t]
                    if morph_linked:
                        hit = all(
                            sa.get("_morph_locked", False) or
                            self.math.hypot(sa["x"] - sa["_morph_target_obj"]["x"], sa["y"] - sa["_morph_target_obj"]["y"], sa["z"] - sa["_morph_target_obj"]["z"]) <= 5.5
                            for sa in morph_linked
                        )
                    else:
                        for sa in src_list_t:
                            for sb in dst_list_t:
                                if sa is sb: continue
                                if req_spk_val is not None:
                                    al_sb = float(sb.get("alpha", 1.0))
                                    if not self._check_force_expr(round(al_sb, 2), req_spk_op, round(req_spk_val, 2)):
                                        continue
                                if (abs(sa["x"] - sb["x"]) <= (sa["w"] + sb["w"]) * 0.50 and
                                    abs(sa["z"] - sb["z"]) <= (sa["d"] + sb["d"]) * 0.50 and
                                    sa["y"] + sa["h"] + 2.5 >= sb["y"] and sa["y"] - 2.5 <= sb["y"] + sb["h"]):
                                    hit = True; break
                            if hit: break
                cd_key = (ev_c, act_c)
                cd_ts_key = ("__ts__", ev_c, act_c)
                is_force_cond = (val_rs is not None)
                if hit and not self._cd_3d.get(cd_key, False) and (_now_dt - self._cd_3d.get(cd_ts_key, 0.0) >= 0.65):
                    self._cd_3d[cd_key] = True
                    self._cd_3d[cd_ts_key] = _now_dt
                    self.schedule_3d_line(act_c)
                elif not hit and not is_force_cond and self._cd_3d.get(cd_key, False) and (_now_dt - self._cd_3d.get(cd_ts_key, 0.0) >= 0.65):
                    self._cd_3d[cd_key] = False
                    for ev_el, act_el_true, act_el in list(getattr(self, "else_hooks_3d", [])):
                        if ev_el == ev_c and act_el_true == act_c:
                            self.schedule_3d_line(act_el)
        if self.chel is not None:
            cur_wp_s = float(self.chel.get("walk_phase", 0.0))
            prev_wp_s = float(self.chel.get("_prev_wp_pska", 0.0))
            if getattr(self, "_chel_step_sound", None) and self.chel.get("_grounded", False) and abs(cur_wp_s - prev_wp_s) > 1e-4:
                step_idx_now = int(abs(cur_wp_s) / self.math.pi)
                if step_idx_now != self.chel.get("_last_step_idx", -1):
                    self.chel["_last_step_idx"] = step_idx_now
                    sp_f, vm_f = self._chel_step_sound
                    _play_pekap_sound_pooled(sp_f, vm_f * (0.65 if self.chel.get("_crouching") else 1.0))
            self.chel["_prev_wp_pska"] = cur_wp_s
        _frame_dt = time.monotonic() - _now_dt
        if _frame_dt > 0.095:
            self._slow_frames_cnt = getattr(self, "_slow_frames_cnt", 0) + 1
        else:
            self._slow_frames_cnt = 0
        for cs_item in getattr(self, "collision_sounds", []):
            pa_c, pb_c, sp_c = cs_item[0], cs_item[1], cs_item[2]
            vm_c = cs_item[3] if len(cs_item) > 3 else 1.0
            if vm_c <= 0.0: continue
            hit_cs = False
            for sa_c in self._find_3d_objs(pa_c):
                for sb_c in self._find_3d_objs(pb_c):
                    if sa_c is sb_c: continue
                    if (abs(sa_c["x"] - sb_c["x"]) <= (sa_c["w"] + sb_c["w"]) * 0.52 and
                        abs(sa_c["z"] - sb_c["z"]) <= (sa_c["d"] + sb_c["d"]) * 0.52 and
                        sa_c["y"] + sa_c["h"] + 7.5 >= sb_c["y"] and sa_c["y"] - 7.5 <= sb_c["y"] + sb_c["h"]):
                        hit_cs = True; break
                if hit_cs: break
            cdk_s = ("__cs__", pa_c, pb_c, sp_c)
            if hit_cs and not self._cd_3d.get(cdk_s, False):
                self._cd_3d[cdk_s] = True
                if _now_dt - self._cd_3d.get(("__cs_ts__", sp_c), 0.0) >= 1.25:
                    self._cd_3d[("__cs_ts__", sp_c)] = _now_dt
                    _play_pekap_sound_pooled(sp_c, vm_c)
            elif not hit_cs and self._cd_3d.get(cdk_s, False):
                far_enough = True
                for sa_c in self._find_3d_objs(pa_c):
                    for sb_c in self._find_3d_objs(pb_c):
                        if sa_c is not sb_c and abs(sa_c["y"] - (sb_c["y"] + sb_c["h"])) < 14.0:
                            far_enough = False; break
                if far_enough:
                    self._cd_3d[cdk_s] = False
        self.update()

    def live_reload_3d(self, code):
        if not hasattr(self, "_grand_step_3d"):
            self._grand_step_3d = {}
        if not hasattr(self, "_grand_dimple_idx"):
            self._grand_dimple_idx = {}
        if not hasattr(self, "macros"):
            self.macros = {}
        code = self._extract_block_macros_3d(code)
        save_cam = (self.cam_x, self.cam_y, self.cam_z, self.cam_yaw, self.cam_pitch, self.cam_dist, self.follow_chel, self.cursor_locked)
        save_chel = None
        if getattr(self, "chel", None) is not None:
            save_chel = (self.chel["x"], self.chel["y"], self.chel["z"], self.chel.get("yaw", 0.0), self.chel.get("vy", 0.0))
        sel_tag = self.selected_3d_obj.get("tag", "") if getattr(self, "selected_3d_obj", None) in self.objs else ""
        self.objs.clear()
        self._xray_zones_3d = []
        self.timeline.clear()
        self.event_hooks.clear()
        self.else_hooks_3d = []
        self._cd_3d = {}
        self._blog_wheel_zoom = False
        self._dipole_magnet_rules = []
        self._dipole_bonds = []
        self._morph_rule = None
        self.hamal_anims.clear()
        self.hud_prints.clear()

        self.collision_sounds.clear()
        self.vamz_col.clear()
        self.vamz_tex.clear()
        self.selected_3d_obj = None
        self._parse_3d_code(code)
        _old_cx, _old_cy, _old_cz, _old_cyaw, _old_cpitch, _old_cdist, _old_fchel, self.cursor_locked = save_cam
        if self.active_blog is None:
            self.cam_x, self.cam_y, self.cam_z, self.cam_yaw, self.cam_pitch, self.cam_dist, self.follow_chel = _old_cx, _old_cy, _old_cz, _old_cyaw, _old_cpitch, _old_cdist, _old_fchel
        else:
            self.follow_chel = _old_fchel if not _old_fchel else (self.active_blog.get("target") == "chel" and self.chel is not None)
            self.cam_dist = max(0.0, min(900.0, 240.0 - float(self.active_blog.get("nemig", 0.0)) * 10.0))
            if not self.follow_chel:
                self.cam_x = float(self.active_blog.get("x", _old_cx))
                self.cam_y = float(self.active_blog.get("y", _old_cy))
                self.cam_z = float(self.active_blog.get("z", _old_cz))
                self.cam_yaw = float(self.active_blog.get("yaw", _old_cyaw))
                self.cam_pitch = float(self.active_blog.get("pitch", _old_cpitch))
        if getattr(self, "chel", None) is not None:
            for _ln_c in code.splitlines():
                if re.match(r"^Ped\s+Chel\b", _ln_c.strip(), re.I):
                    _m_sc = re.search(r"(?:^|\s)S\s+([0-9.]+)", _ln_c, re.I)
                    self.chel["push_s"] = float(_m_sc.group(1)) if _m_sc else 20.0
                    break
        if save_chel is not None and getattr(self, "chel", None) is not None:
            self.chel["x"], self.chel["y"], self.chel["z"], self.chel["yaw"], self.chel["vy"] = save_chel
        if sel_tag:
            self.selected_3d_obj = next((o for o in self.objs if o.get("tag", "") == sel_tag), None)
        self.repaint()

    def _clip_camera_ray_3d(self, tx, ty, tz, ex, ey, ez):
        dx, dy, dz = ex - tx, ey - ty, ez - tz
        dist = self.math.hypot(dx, dy, dz)
        if dist < 1e-3:
            return ex, ey, ez
        rd_x, rd_y, rd_z = dx / dist, dy / dist, dz / dist
        best_t = dist
        math = self.math
        for ob in self.objs:
            if not ob.get("solid", True) or ob.get("invisible", False) or ob["kind"] in ("chel", "bis", "lusjura", "raoba", "kovirnez"):
                continue
            pw, ph, pd = float(ob["w"]) * 0.5, float(ob["h"]) * 0.5, float(ob["d"]) * 0.5
            pcx, pcy, pcz = float(ob["x"]), float(ob["y"]) + ph, float(ob["z"])
            rx = math.radians(float(ob.get("rx", 0.0)))
            ry = math.radians(float(ob.get("ry", 0.0)))
            rz = math.radians(float(ob.get("rz", 0.0)))
            def _inv_r(vx, vy, vz):
                if abs(rz) > 1e-4:
                    cz, sz = self.math.cos(-rz), self.math.sin(-rz)
                    vx, vy = vx * cz - vy * sz, vx * sz + vy * cz
                if abs(ry) > 1e-4:
                    cy, sy = self.math.cos(-ry), self.math.sin(-ry)
                    vx, vz = vx * cy + vz * sy, -vx * sy + vz * cy
                if abs(rx) > 1e-4:
                    cx, sx = self.math.cos(-rx), self.math.sin(-rx)
                    vy, vz = vy * cx - vz * sx, vy * sx + vz * cx
                return (vx, vy, vz)
            ro_l = _inv_r(tx - pcx, ty - pcy, tz - pcz)
            rd_l = _inv_r(rd_x, rd_y, rd_z)
            bmin, bmax = (-pw, -ph, -pd), (pw, ph, pd)
            tmin, tmax = 0.0, best_t
            hit_b = True
            for i_ax in range(3):
                if abs(rd_l[i_ax]) < 1e-6:
                    if ro_l[i_ax] < bmin[i_ax] or ro_l[i_ax] > bmax[i_ax]:
                        hit_b = False; break
                else:
                    t1 = (bmin[i_ax] - ro_l[i_ax]) / rd_l[i_ax]
                    t2 = (bmax[i_ax] - ro_l[i_ax]) / rd_l[i_ax]
                    if t1 > t2: t1, t2 = t2, t1
                    tmin = max(tmin, t1)
                    tmax = min(tmax, t2)
                    if tmin > tmax:
                        hit_b = False; break
            if hit_b and 4.0 < tmin < best_t:
                best_t = tmin
        if best_t < dist:
            safe_t = max(16.0, best_t - 14.0)
            return tx + rd_x * safe_t, max(10.0, ty + rd_y * safe_t), tz + rd_z * safe_t
        return ex, ey, ez

    def _apply_kovirnez_3d(self, hole_ob, target_tag=""):
        hx, hy, hz = float(hole_ob["x"]), float(hole_ob["y"]), float(hole_ob["z"])
        hw, hh, hd = float(hole_ob["w"]) * 0.5, float(hole_ob["h"]), float(hole_ob["d"]) * 0.5
        t_flt = target_tag.strip().lower()
        keep_col = bool(hole_ob.get("keep_solid", False))
        new_objs = []
        changed = False
        for ob in self.objs:
            if ob is hole_ob or ob["kind"] not in ("pekstand", "pekbatch") or ob.get("invisible", False) or ob.get("visual_only", False):
                new_objs.append(ob)
                continue
            if t_flt and t_flt not in (ob.get("tag", "").lower(), ob.get("kind", "").lower()):
                new_objs.append(ob)
                continue
            ox, oy, oz = float(ob["x"]), float(ob["y"]), float(ob["z"])
            bw, bh, bd = float(ob["w"]) * 0.5, float(ob["h"]), float(ob["d"]) * 0.5
            ry_rad = self.math.radians(float(ob.get("ry", 0.0)))
            cos_r, sin_r = self.math.cos(-ry_rad), self.math.sin(-ry_rad)
            dx_h, dz_h = hx - ox, hz - oz
            lhx = dx_h * cos_r + dz_h * sin_r
            lhz = -dx_h * sin_r + dz_h * cos_r
            abs_c, abs_s = abs(self.math.cos(ry_rad)), abs(self.math.sin(ry_rad))
            lhw = hw * abs_c + hd * abs_s
            lhd = hw * abs_s + hd * abs_c

            bx0, bx1 = -bw, bw
            by0, by1 = oy, oy + bh
            bz0, bz1 = -bd, bd
            hx0, hx1 = lhx - lhw, lhx + lhw
            hy0, hy1 = hy, hy + hh
            hz0, hz1 = lhz - lhd, lhz + lhd

            ix0, ix1 = max(bx0, hx0), min(bx1, hx1)
            iy0, iy1 = max(by0, hy0), min(by1, hy1)
            iz0, iz1 = max(bz0, hz0), min(bz1, hz1)
            if ix1 <= ix0 + 0.5 or iy1 <= iy0 + 0.5 or iz1 <= iz0 + 0.5:
                new_objs.append(ob)
                continue
            changed = True
            if keep_col:
                orig_col = dict(ob)
                orig_col["invisible"] = True
                new_objs.append(orig_col)
            kv_shape = hole_ob.get("_kovirnez_shape", "box")
            pieces = [
                (bx0, ix0, by0, by1, bz0, bz1),
                (ix1, bx1, by0, by1, bz0, bz1),
                (ix0, ix1, by0, iy0, bz0, bz1),
                (ix0, ix1, iy1, by1, bz0, bz1),
                (ix0, ix1, iy0, iy1, bz0, iz0),
                (ix0, ix1, iy0, iy1, iz1, bz1),
            ]
            smooth_ring_objs = []
            if kv_shape == "pekbatch":
                # Ставим единый гладкий блок с круглым отверстием (64-гранный меш без торчащих углов!)
                ring_ob = dict(ob)
                ring_ob["x"] = ox + lhx * self.math.cos(ry_rad) + lhz * self.math.sin(ry_rad)
                ring_ob["z"] = oz - lhx * self.math.sin(ry_rad) + lhz * self.math.cos(ry_rad)
                ring_ob["y"] = iy0
                ring_ob["w"] = ix1 - ix0
                ring_ob["h"] = iy1 - iy0
                ring_ob["d"] = iz1 - iz0
                ring_ob["_round_hole"] = (float(lhw), float(lhd))
                if keep_col:
                    ring_ob["solid"] = False
                    ring_ob["visual_only"] = True
                smooth_ring_objs.append(ring_ob)
            elif kv_shape == "bis":
                nx_s, nz_s, ny_s = 14, 14, 7
                dx_c = (ix1 - ix0) / nx_s
                dz_c = (iz1 - iz0) / nz_s
                dy_c = (iy1 - iy0) / ny_s
                r_x, r_z, r_y = max(1.0, lhw), max(1.0, lhd), max(1.0, hh * 0.5)
                cy_h = hy + r_y
                for ix_i in range(nx_s):
                    cx0 = ix0 + ix_i * dx_c; cx1 = cx0 + dx_c; mx = (cx0 + cx1) * 0.5 - lhx
                    for iz_i in range(nz_s):
                        cz0 = iz0 + iz_i * dz_c; cz1 = cz0 + dz_c; mz = (cz0 + cz1) * 0.5 - lhz
                        for iy_i in range(ny_s):
                            cy0 = iy0 + iy_i * dy_c; cy1 = cy0 + dy_c; my = (cy0 + cy1) * 0.5 - cy_h
                            if (mx / r_x) ** 2 + (mz / r_z) ** 2 + (my / r_y) ** 2 >= 0.96:
                                pieces.append((cx0, cx1, cy0, cy1, cz0, cz1))
            cos_f, sin_f = self.math.cos(ry_rad), self.math.sin(ry_rad)
            for px0, px1, py0, py1, pz0, pz1 in pieces:
                if (px1 - px0) > 1.0 and (py1 - py0) > 1.0 and (pz1 - pz0) > 1.0:
                    lcx, lcz = (px0 + px1) * 0.5, (pz0 + pz1) * 0.5
                    cp_ob = dict(ob)
                    cp_ob["x"] = ox + lcx * cos_f + lcz * sin_f
                    cp_ob["w"] = px1 - px0
                    cp_ob["y"] = py0
                    cp_ob["h"] = py1 - py0
                    cp_ob["z"] = oz - lcx * sin_f + lcz * cos_f
                    cp_ob["d"] = pz1 - pz0
                    if keep_col:
                        cp_ob["solid"] = False
                        cp_ob["visual_only"] = True
                    new_objs.append(cp_ob)
            new_objs.extend(smooth_ring_objs)
        if changed:
            self.objs[:] = new_objs


    def _move_with_3d_collisions(self, ob, dx, dy, dz):
        math = self.math
        hw = max(14.0, min(22.0, ob["w"] * 0.24)) if ob["kind"] == "chel" else ob["w"] * 0.5
        hd = max(14.0, min(22.0, ob["d"] * 0.24)) if ob["kind"] == "chel" else ob["d"] * 0.5
        hh = ob["h"]

        def _rot_vec(vx, vy, vz, rx, ry, rz):
            cx, sx = self.math.cos(rx), self.math.sin(rx)
            vy, vz = vy * cx - vz * sx, vy * sx + vz * cx
            cy, sy = self.math.cos(ry), self.math.sin(ry)
            vx, vz = vx * cy + vz * sy, -vx * sy + vz * cy
            cz, sz = self.math.cos(rz), self.math.sin(rz)
            vx, vy = vx * cz - vy * sz, vx * sz + vy * cz
            return vx, vy, vz

        def _inv_rot_vec(vx, vy, vz, rx, ry, rz):
            cz, sz = self.math.cos(-rz), self.math.sin(-rz)
            vx, vy = vx * cz - vy * sz, vx * sz + vy * cz
            cy, sy = self.math.cos(-ry), self.math.sin(-ry)
            vx, vz = vx * cy + vz * sy, -vx * sy + vz * cy
            cx, sx = self.math.cos(-rx), self.math.sin(-rx)
            vy, vz = vy * cx - vz * sx, vy * sx + vz * cx
            return vx, vy, vz

        prev_x, prev_y, prev_z = ob["x"], ob["y"], ob["z"]
        ob["x"] += dx
        ob["y"] += dy
        ob["z"] += dz
        grounded = False

        if ob["y"] <= 0.0:
            ob["y"] = 0.0
            if ob["kind"] == "bis" and ob.get("jbou_cap_y") is not None:
                ob["vy"] = (2.0 * 0.35 * max(4.0, float(ob["jbou_cap_y"]) - ob["y"])) ** 0.5
            elif ob["kind"] in ("bis", "pekstand", "pekbatch") and float(ob.get("jbou", 0.0)) > 0.0 and abs(ob["vy"]) * float(ob["jbou"]) > 1.4:
                ob["vy"] = abs(ob["vy"]) * float(ob["jbou"])
            else:
                ob["vy"] = 0.0
                if float(ob.get("jbou", 0.0)) <= 0.0:
                    ob["vx"] = 0.0
                    ob["vz"] = 0.0
                    ob.pop("_in_throw", None)
                grounded = True

        for pl in self.objs:
            if pl is ob or not pl["solid"]: continue
            if ob["kind"] in ("pekstand", "pekbatch") and pl["kind"] == "chel":
                continue
            if ob["kind"] == "chel" and (pl.get("_kropid_to") == "chel_grand" or (pl.get("_pekati_cfg") and pl["_pekati_cfg"].get("mode") == "chel_blog")):
                continue
            if pl["kind"] == "bis":
                if ob["kind"] == "bis":
                    r1, r2 = ob["w"] * 0.5, pl["w"] * 0.5
                    dx_b = ob["x"] - pl["x"]
                    dy_b = (ob["y"] + r1) - (pl["y"] + r2)
                    dz_b = ob["z"] - pl["z"]
                    dist_b = self.math.hypot(dx_b, dy_b, dz_b)
                    min_b = r1 + r2
                    if dist_b < min_b:
                        if dist_b < 1e-4:
                            nx_b, ny_b, nz_b = 0.7, 0.2, 0.7
                            dist_b = 0.0
                        else:
                            nx_b, ny_b, nz_b = dx_b / dist_b, dy_b / dist_b, dz_b / dist_b
                        ov_b = min(3.5, (min_b - dist_b) * 0.32)
                        ob["x"] += nx_b * ov_b; ob["y"] = max(0.0, ob["y"] + ny_b * ov_b); ob["z"] += nz_b * ov_b
                        pl["x"] -= nx_b * ov_b; pl["y"] = max(0.0, pl["y"] - ny_b * ov_b); pl["z"] -= nz_b * ov_b
                        rvx, rvy, rvz = ob["vx"] - pl["vx"], ob["vy"] - pl["vy"], ob["vz"] - pl["vz"]
                        vn = rvx * nx_b + rvy * ny_b + rvz * nz_b
                        if vn < -0.4:
                            rest_b = min(0.55, max(float(ob.get("jbou", 0.5)), float(pl.get("jbou", 0.5))) * 0.65)
                            imp_b = max(-6.0, -(1.0 + rest_b) * vn * 0.45)
                            ob["vx"] += imp_b * nx_b; ob["vy"] += imp_b * ny_b; ob["vz"] += imp_b * nz_b
                            pl["vx"] -= imp_b * nx_b; pl["vy"] -= imp_b * ny_b; pl["vz"] -= imp_b * nz_b
                            ob["_at_rest"] = False; pl["_at_rest"] = False
                elif ob["kind"] == "chel":
                    r_sph = pl["w"] * 0.5
                    scx, scy, scz = pl["x"], pl["y"] + r_sph, pl["z"]
                    ccx, ccy, ccz = ob["x"], max(ob["y"], min(ob["y"] + hh, scy)), ob["z"]
                    ddx, ddy, ddz = ccx - scx, ccy - scy, ccz - scz
                    dist_s = self.math.hypot(ddx, ddy, ddz)
                    body_r = (hw + hd) * 0.45
                    min_r = r_sph + body_r
                    if dist_s < min_r and dist_s > 1e-4:
                        ov_s = min_r - dist_s
                        nx_s, ny_s, nz_s = ddx / dist_s, ddy / dist_s, ddz / dist_s
                        if ob["y"] >= scy + r_sph * 0.25 and ob["vy"] <= 0.5:
                            horiz_d2 = ddx * ddx + ddz * ddz
                            if horiz_d2 < (r_sph + body_r * 0.45) ** 2:
                                surf_h = self.math.sqrt(max(0.0, r_sph * r_sph - horiz_d2))
                                ob["y"] = scy + surf_h
                                ob["vy"] = 0.0
                                grounded = True
                        elif ny_s < -0.45 and ob["vy"] > 0:
                            ob["y"] = max(0.0, pl["y"] - hh - 1.0)
                            ob["vy"] = -1.2
                        else:
                            jb_b = float(pl.get("jbou", 0.0))
                            chel_s = float(ob.get("push_s", 20.0))
                            if jb_b > 0.0 and chel_s > 0.0 and pl.get("jbou_cap_y") is None:
                                ball_mass = max(0.25, (float(pl["w"]) / 44.0) ** 2)
                                s_factor = (chel_s / 10.0) / ball_mass
                                imp_v = max(0.6, min(28.0, max(1.8, self.math.hypot(dx, dz) * 1.2) * s_factor))
                                pl["vx"] = -nx_s * imp_v
                                pl["vz"] = -nz_s * imp_v
                                pl["vy"] = max(pl.get("vy", 0.0), min(12.0, 0.45 * s_factor * min(1.5, jb_b)))
                                pl["_at_rest"] = False
                                bx_before, bz_before = pl["x"], pl["z"]
                                pass
                                if abs(pl["x"] - bx_before) > 0.1 or abs(pl["z"] - bz_before) > 0.1:
                                    ob["x"] += nx_s * ov_s
                                    ob["z"] += nz_s * ov_s
                                else:
                                    ob["x"] += nx_s * ov_s * 0.35
                                    ob["z"] += nz_s * ov_s * 0.35
                            else:
                                ob["x"] += nx_s * ov_s
                                ob["z"] += nz_s * ov_s
                continue
            rx = math.radians(float(pl.get("rx", 0.0)))
            ry = math.radians(float(pl.get("ry", 0.0)))
            rz = math.radians(float(pl.get("rz", 0.0)))
            pw, ph, pd = pl["w"] * 0.5, pl["h"] * 0.5, pl["d"] * 0.5
            pcx, pcy, pcz = pl["x"], pl["y"] + ph, pl["z"]

            if abs(rx) < 1e-4 and abs(ry) < 1e-4 and abs(rz) < 1e-4 and pl["kind"] == "pekbatch":
                top_y = pl["y"] + pl["h"]
                rad_x, rad_z = max(1.0, pw), max(1.0, pd)
                dx_c = ob["x"] - pl["x"]
                dz_c = ob["z"] - pl["z"]
                norm_d = self.math.hypot(dx_c / (rad_x + hw), dz_c / (rad_z + hd))
                if norm_d < 1.0:
                    if dy <= 0 and prev_y >= top_y - 8.5 and ob["y"] <= top_y + 2.0:
                        ob["y"] = top_y
                        if ob["kind"] == "bis" and ob.get("_jbou_land_target") is not None:
                            ob.pop("_jbou_land_target", None)
                            ob["vx"] = ob["vy"] = ob["vz"] = 0.0
                            grounded = True
                            continue
                        if ob["kind"] == "bis" and ob.get("jbou_cap_y") is not None:
                            ob["vy"] = (2.0 * 0.35 * max(4.0, float(ob["jbou_cap_y"]) - ob["y"])) ** 0.5
                        elif ob["kind"] in ("bis", "pekstand", "pekbatch") and float(ob.get("jbou", 0.0)) > 0.0 and abs(ob["vy"]) * float(ob["jbou"]) > 1.4:
                            ob["vy"] = abs(ob["vy"]) * ob["jbou"]
                        else:
                            ob["vy"] = 0.0
                            grounded = True
                        continue
                    elif dy > 0 and (prev_y + hh) <= pl["y"] + 6.0 and (ob["y"] + hh) >= pl["y"]:
                        ob["y"] = pl["y"] - hh
                        ob["vy"] = -abs(ob["vy"]) * 0.5
                        continue
                    elif (ob["y"] + hh > pl["y"] + 4.0) and (ob["y"] < top_y - 9.5):
                        if norm_d < 1e-4:
                            dx_c, norm_d = 1.0, 1.0 / (rad_x + hw)
                        scale_out = 1.0 / norm_d
                        ob["x"] = pl["x"] + dx_c * scale_out
                        ob["z"] = pl["z"] + dz_c * scale_out
                        if ob["kind"] == "bis":
                            ob["vx"] = -ob["vx"] * ob.get("jbou", 0.3)
                            ob["vz"] = -ob["vz"] * ob.get("jbou", 0.3)
                continue
            if abs(rx) < 1e-4 and abs(ry) < 1e-4 and abs(rz) < 1e-4:
                # Обычный неповёрнутый блок
                if pl.get("_round_hole") is not None:
                    rhx, rhz = pl["_round_hole"]
                    if ((ob["x"] - pl["x"]) / max(1.0, rhx - hw * 0.4)) ** 2 + ((ob["z"] - pl["z"]) / max(1.0, rhz - hd * 0.4)) ** 2 < 1.0:
                        continue
                top_y = pl["y"] + pl["h"]
                if abs(ob["x"] - pl["x"]) < (hw + pw - 2.0) and abs(ob["z"] - pl["z"]) < (hd + pd - 2.0) and (ob["kind"] == "chel" or (abs(prev_x - pl["x"]) < (hw + pw - 1.0) and abs(prev_z - pl["z"]) < (hd + pd - 1.0))):
                    if dy <= 0 and prev_y >= top_y - (24.5 if ob["kind"] == "chel" else 14.0) and ob["y"] <= top_y + 2.0:
                        ob["y"] = top_y
                        if ob["kind"] == "bis" and ob.get("_jbou_land_target") is not None:
                            ob.pop("_jbou_land_target", None)
                            ob["vx"] = ob["vy"] = ob["vz"] = 0.0
                            grounded = True
                            continue
                        if ob["kind"] == "bis" and ob.get("jbou_cap_y") is not None:
                            ob["vy"] = (2.0 * 0.35 * max(4.0, float(ob["jbou_cap_y"]) - ob["y"])) ** 0.5
                        elif ob["kind"] in ("bis", "pekstand", "pekbatch") and float(ob.get("jbou", 0.0)) > 0.0 and abs(ob["vy"]) * float(ob["jbou"]) > 1.4:
                            ob["vy"] = abs(ob["vy"]) * ob["jbou"]
                        else:
                            ob["vy"] = 0.0
                            grounded = True
                        continue
                    elif dy > 0 and (prev_y + hh) <= pl["y"] + 6.0 and (ob["y"] + hh) >= pl["y"]:
                        ob["y"] = pl["y"] - hh
                        ob["vy"] = -abs(ob["vy"]) * 0.5
                        continue
                if (ob["y"] + hh > pl["y"] + 2.0) and (ob["y"] < top_y - 2.0):
                    ov_x = (hw + pw) - abs(ob["x"] - pl["x"])
                    ov_z = (hd + pd) - abs(ob["z"] - pl["z"])
                    if ov_x > 0 and ov_z > 0:
                        if ob["kind"] == "chel" and float(pl.get("jbou", 0.0)) <= 0.0 and (top_y - ob["y"]) <= 26.5 and ob["vy"] <= 0.5:
                            ob["y"] = top_y
                            ob["vy"] = 0.0
                            grounded = True
                            continue
                        jb_pl = float(pl.get("jbou", 0.0))
                        if ob["kind"] == "chel" and jb_pl > 0.0 and not pl.get("_kropid_to") and not pl.get("_pekati_cfg"):
                            chel_s = float(ob.get("push_s", 20.0))
                            # Учитываем объём/массу блока (100x100x100 = базовая масса 1.0; огромный блок тяжелее, маленький легче!)
                            block_mass = max(0.15, (float(pl["w"]) * float(pl["h"]) * float(pl["d"])) / 1000000.0)
                            eff_ratio = chel_s / block_mass
                            if chel_s <= 0.0:
                                step_push = 0.0
                            else:
                                step_push = min(abs(dx) + abs(dz), eff_ratio * 0.09)
                            slide_vel = 0.0 if eff_ratio <= 12.0 else min(8.0, (eff_ratio - 12.0) * 0.15)
                            hit_x_face = (abs(prev_x - pl["x"]) >= (hw + pw - 0.5))
                            hit_z_face = (abs(prev_z - pl["z"]) >= (hd + pd - 0.5))
                            if hit_x_face and not hit_z_face:
                                use_x = True
                            elif hit_z_face and not hit_x_face:
                                use_x = False
                            else:
                                use_x = (ov_x < ov_z)
                            if use_x:
                                dir_p = 1.0 if prev_x < pl["x"] else -1.0
                                pl["x"] += dir_p * step_push
                                pl["vx"] = dir_p * slide_vel
                                ob["x"] = pl["x"] - dir_p * (hw + pw + 0.05)
                            else:
                                dir_p = 1.0 if prev_z < pl["z"] else -1.0
                                pl["z"] += dir_p * step_push
                                pl["vz"] = dir_p * slide_vel
                                ob["z"] = pl["z"] - dir_p * (hd + pd + 0.05)
                        elif ov_x < ov_z:
                            ob["x"] += (-ov_x if ob["x"] < pl["x"] else ov_x)
                            ob["vx"] = -ob["vx"] * (float(ob.get("jbou", 0.0)) * 0.35) if float(ob.get("jbou", 0.0)) > 0.15 else 0.0
                            if ob["kind"] in ("pekstand", "pekbatch") and ob["vy"] > 0.0:
                                ob["vy"] *= 0.35
                        else:
                            ob["z"] += (-ov_z if ob["z"] < pl["z"] else ov_z)
                            ob["vz"] = -ob["vz"] * (float(ob.get("jbou", 0.0)) * 0.35) if float(ob.get("jbou", 0.0)) > 0.15 else 0.0
                            if ob["kind"] in ("pekstand", "pekbatch") and ob["vy"] > 0.0:
                                ob["vy"] *= 0.35
            else:
                # Повёрнутый блок (OBB): переводим центр объекта в локальные оси блока
                ocx, ocy, ocz = ob["x"], ob["y"] + hh * 0.5, ob["z"]
                lx, ly, lz = _inv_rot_vec(ocx - pcx, ocy - pcy, ocz - pcz, rx, ry, rz)
                r_hor = (hw + hd) * 0.5
                ex, ey, ez = pw + r_hor, ph + hh * 0.5, pd + r_hor
                if abs(lx) < ex and abs(ly) < ey and abs(lz) < ez:
                    px_pen = ex - abs(lx)
                    py_pen = ey - abs(ly)
                    pz_pen = ez - abs(lz)
                    min_p = min(px_pen, py_pen, pz_pen)
                    nlx = nly = nlz = 0.0
                    if min_p == py_pen:
                        nly = py_pen if ly >= 0 else -py_pen
                    elif min_p == px_pen:
                        nlx = px_pen if lx >= 0 else -px_pen
                    else:
                        nlz = pz_pen if lz >= 0 else -pz_pen
                    top_obb = pl["y"] + pl["h"]
                    if ob["kind"] == "chel" and abs(rx) < 1e-4 and abs(rz) < 1e-4 and 0.0 < (top_obb - ob["y"]) <= 26.5 and ob["vy"] <= 0.5:
                        ob["y"] = top_obb
                        ob["vy"] = 0.0
                        grounded = True
                        continue
                    wx_push, wy_push, wz_push = _rot_vec(nlx, nly, nlz, rx, ry, rz)
                    ob["x"] += wx_push
                    ob["y"] += wy_push
                    ob["z"] += wz_push
                    if wy_push > 0.15 and ob["vy"] <= 0:
                        if ob["kind"] == "bis" and ob.get("_jbou_land_target") is not None:
                            ob.pop("_jbou_land_target", None)
                            ob["vx"] = ob["vy"] = ob["vz"] = 0.0
                            grounded = True
                        elif ob["kind"] == "bis" and ob.get("jbou_cap_y") is not None:
                            ob["vy"] = (2.0 * 0.35 * max(4.0, float(ob["jbou_cap_y"]) - ob["y"])) ** 0.5
                        elif ob["kind"] in ("bis", "pekstand", "pekbatch") and float(ob.get("jbou", 0.0)) > 0.0 and abs(ob["vy"]) * float(ob["jbou"]) > 1.4:
                            ob["vy"] = abs(ob["vy"]) * ob["jbou"]
                        else:
                            ob["vy"] = 0.0
                            grounded = True
        if ob["kind"] == "bis":
            for pl in self.objs:
                if pl is ob or not pl["solid"] or pl["kind"] in ("bis", "chel"): continue
                rx = math.radians(float(pl.get("rx", 0.0)))
                ry = math.radians(float(pl.get("ry", 0.0)))
                rz = math.radians(float(pl.get("rz", 0.0)))
                pw, ph, pd = pl["w"] * 0.5, pl["h"] * 0.5, pl["d"] * 0.5
                pcx, pcy, pcz = pl["x"], pl["y"] + ph, pl["z"]
                ocx, ocy, ocz = ob["x"], ob["y"] + hh * 0.5, ob["z"]
                lx, ly, lz = _inv_rot_vec(ocx - pcx, ocy - pcy, ocz - pcz, rx, ry, rz)
                r_hor = (hw + hd) * 0.5
                ex, ey, ez = pw + r_hor, ph + hh * 0.5, pd + r_hor
                if abs(lx) < ex and abs(ly) < ey and abs(lz) < ez:
                    px_pen, py_pen, pz_pen = ex - abs(lx), ey - abs(ly), ez - abs(lz)
                    min_p = min(px_pen, py_pen, pz_pen)
                    nlx = nly = nlz = 0.0
                    if min_p == py_pen: nly = py_pen if ly >= 0 else -py_pen
                    elif min_p == px_pen: nlx = px_pen if lx >= 0 else -px_pen
                    else: nlz = pz_pen if lz >= 0 else -pz_pen
                    wx_p, wy_p, wz_p = _rot_vec(nlx, nly, nlz, rx, ry, rz)
                    ob["x"] += wx_p; ob["y"] += wy_p; ob["z"] += wz_p
                    if abs(wx_p) > 0.05: ob["vx"] = -ob["vx"] * 0.45
                    if abs(wz_p) > 0.05: ob["vz"] = -ob["vz"] * 0.45
                    if wy_p > 0.05 and ob["vy"] < 0: ob["vy"] = 0.0; grounded = True
        return grounded

    def mouseMoveEvent(self, e):
        self._free_mouse_pos = e.position()
        if getattr(self, "_mmb_drag_pos", None) is not None:
            dp = e.position() - self._mmb_drag_pos
            self._mmb_drag_pos = e.position()
            self.cam_yaw += dp.x() * 0.0045
            self.cam_pitch = max(-1.42, min(1.42, self.cam_pitch - dp.y() * 0.0045))
            self.update()
            return
        if not self.cursor_locked:
            if getattr(self, "_dragging_vijma_origin", False):
                if getattr(self, "_hovered_3d_obj", None) is not None:
                    ho = self._hovered_3d_obj
                    self._vijma_origin = (float(ho["x"]), float(ho["y"]) + float(ho["h"]), float(ho["z"]))
                elif getattr(self, "_last_hit_xyz", None) is not None:
                    self._vijma_origin = self._last_hit_xyz
                if getattr(self, "_vijma_win", None) is not None and getattr(self, "_vijma_origin", None) is not None:
                    ox, oy, oz = self._vijma_origin
                    self._vijma_win.setWindowTitle(f"PEKAP VIJMA 3D — Точка 0: [ip {int(round(ox))} | an {int(round(oz))} | K {int(round(oy))}]")
            self.update()
            return
        if getattr(self, "_ignore_warp_mv", False):
            self._ignore_warp_mv = False
            return
        from PySide6.QtGui import QCursor
        center = self.rect().center()
        pos = e.position().toPoint()
        dx = pos.x() - center.x()
        dy = pos.y() - center.y()
        if dx == 0 and dy == 0:
            return
        ab_m = getattr(self, "active_blog", None)
        b_md = ab_m.get("mode", "free") if (ab_m is not None and not self.follow_chel) else "free"
        if b_md not in ("locked", "soft_follow"):
            self.cam_yaw += dx * 0.0032
            self.cam_pitch = max(-1.48, min(1.48, self.cam_pitch - dy * 0.0032))
            if ab_m is not None and b_md == "turret":
                yl = ab_m.get("yaw_lim")
                pl = ab_m.get("pitch_lim")
                if yl is not None: self.cam_yaw = max(yl[0], min(yl[1], self.cam_yaw))
                if pl is not None: self.cam_pitch = max(pl[0], min(pl[1], self.cam_pitch))
                ab_m["yaw"] = self.cam_yaw
                ab_m["pitch"] = self.cam_pitch
        self._ignore_warp_mv = True
        QCursor.setPos(self.mapToGlobal(center))

    def mousePressEvent(self, e):
        self.setFocus()
        if e.button() == Qt.MiddleButton:
            self._mmb_drag_pos = e.position()
            e.accept()
            return
        if not self.cursor_locked and e.button() == Qt.LeftButton:
            hov = getattr(self, "_hovered_3d_obj", None)
            if hov is None and getattr(self, "_last_hit_tag", ""):
                hov = next((o for o in self.objs if o.get("tag", "") == self._last_hit_tag), None)
            self.selected_3d_obj = hov
            if hasattr(self, "_on_obj_picked_cb") and callable(self._on_obj_picked_cb):
                self._on_obj_picked_cb(hov.get("tag", "") if hov is not None else "")
            self.update()
            e.accept()
            return
        super().mousePressEvent(e)

    def keyReleaseEvent(self, e):
        self.keys.discard(e.key())
        self.scan_keys.discard(e.nativeScanCode())

    def _join_macro_lines(self, lines_list):
        res_s = ""
        for raw_x in lines_list:
            s = raw_x.strip()
            if not s or s.startswith("//"):
                continue
            if not res_s:
                res_s = s
            elif re.match(r"^(?:Ped|Pid|Dip|Pektin|Ako|Vamz|Kropid|pska|Seksha|_[^_]+_)\b", s, re.I) and not res_s.endswith(","):
                res_s += " ," + s
            else:
                res_s += " " + s
        return res_s

    def focusOutEvent(self, e):
        self.keys.clear()
        self.scan_keys.clear()
        super().focusOutEvent(e)

    def mouseReleaseEvent(self, e):
        if e.button() == Qt.LeftButton and getattr(self, "_dragging_vijma_origin", False):
            self._dragging_vijma_origin = False
            e.accept()
            return
        if e.button() == Qt.MiddleButton:
            self._mmb_drag_pos = None
            e.accept()
            return
        super().mouseReleaseEvent(e)

    def showEvent(self, e):
        super().showEvent(e)
        QTimer.singleShot(30, lambda: self._lock_mouse(self.parent() is None))

    def enterEvent(self, e):
        super().enterEvent(e)
        if self.cursor_locked:
            self._lock_mouse(True)

    def closeEvent(self, e):
        self.timeline.clear(); _stop_all_pekap_sounds(); self._lock_mouse(False); self.timer.stop(); e.accept()

    def _clamp_ball_to_walls(self, b_ob):
        math = self.math
        r_b = b_ob["w"] * 0.5
        hh_b = b_ob["h"]
        for pl in self.objs:
            if pl is b_ob or not pl["solid"] or pl["kind"] in ("bis", "chel"): continue
            rx = math.radians(float(pl.get("rx", 0.0)))
            ry = math.radians(float(pl.get("ry", 0.0)))
            rz = math.radians(float(pl.get("rz", 0.0)))
            pw, ph, pd = pl["w"] * 0.5, pl["h"] * 0.5, pl["d"] * 0.5
            pcx, pcy, pcz = pl["x"], pl["y"] + ph, pl["z"]
            ocx, ocy, ocz = b_ob["x"], b_ob["y"] + hh_b * 0.5, b_ob["z"]
            cz, sz = self.math.cos(-rz), self.math.sin(-rz)
            lx, ly, lz = ocx - pcx, ocy - pcy, ocz - pcz
            lx, ly = lx * cz - ly * sz, lx * sz + ly * cz
            cy, sy = self.math.cos(-ry), self.math.sin(-ry)
            lx, lz = lx * cy + lz * sy, -lx * sy + lz * cy
            cx, sx = self.math.cos(-rx), self.math.sin(-rx)
            ly, lz = ly * cx - lz * sx, ly * sx + lz * cx
            ex, ey, ez = pw + r_b, ph + hh_b * 0.5, pd + r_b
            if abs(lx) < ex and abs(ly) < ey and abs(lz) < ez:
                px_p, py_p, pz_p = ex - abs(lx), ey - abs(ly), ez - abs(lz)
                mp = min(px_p, py_p, pz_p)
                nlx = nly = nlz = 0.0
                if mp == py_p: nly = py_p if ly >= 0 else -py_p
                elif mp == px_p: nlx = px_p if lx >= 0 else -px_p
                else: nlz = pz_p if lz >= 0 else -pz_p
                ly, lz = ly * self.math.cos(rx) - lz * self.math.sin(rx), ly * self.math.sin(rx) + lz * self.math.cos(rx)
                nlx, nly, nlz = nlx, nly * self.math.cos(rx) - nlz * self.math.sin(rx), nly * self.math.sin(rx) + nlz * self.math.cos(rx)
                nlx, nlz = nlx * self.math.cos(ry) + nlz * self.math.sin(ry), -nlx * self.math.sin(ry) + nlz * self.math.cos(ry)
                nlx, nly = nlx * self.math.cos(rz) - nly * self.math.sin(rz), nlx * self.math.sin(rz) + nly * self.math.cos(rz)
                b_ob["x"] += nlx; b_ob["y"] = max(0.0, b_ob["y"] + nly); b_ob["z"] += nlz
                if abs(nlx) > 0.05: b_ob["vx"] = -b_ob["vx"] * 0.4
                if abs(nlz) > 0.05: b_ob["vz"] = -b_ob["vz"] * 0.4
                if nly > 0.05 and b_ob["vy"] < 0: b_ob["vy"] = 0.0

    def _trigger_3d_impact_sound(self, tag_a, tag_b, impact_spd):
        if impact_spd < 1.35 or not getattr(self, "collision_sounds", None):
            return
        ta = tag_a.lower()
        tb = tag_b.lower()
        now_s = time.monotonic()
        if not hasattr(self, "_snd_cd_3d"):
            self._snd_cd_3d = {}
        def _match_t(obj_t, pat_t):
            if pat_t in ("all", "*"): return True
            return (obj_t == pat_t) if "/" in pat_t else (obj_t.split("/")[0] == pat_t)
        for item in self.collision_sounds:
            pa, pb, snd_p = item[0], item[1], item[2]
            vol_mul = item[3] if len(item) > 3 else 1.0
            if vol_mul <= 0.0:
                continue
            if (_match_t(ta, pa) and _match_t(tb, pb)) or (_match_t(ta, pb) and _match_t(tb, pa)):
                cd_k = (pa, pb)
                if now_s - self._snd_cd_3d.get(cd_k, 0.0) >= 0.065:
                    self._snd_cd_3d[cd_k] = now_s
                    vol = max(0.02, min(1.0, (impact_spd / 8.0) * vol_mul))
                    _play_pekap_sound_pooled(snd_p, vol)

    def _step_balls_physics_fast(self):
        import math as _m_mod
        math = getattr(self, "math", _m_mod)
        balls = [o for o in self.objs if o["kind"] == "bis" and o.get("solid", True) and o.get("_morph_target_obj") is None]
        n_b = len(balls)
        if n_b == 0:
            return

        walls = [pl for pl in self.objs if pl["solid"] and pl["kind"] not in ("bis", "chel")]
        max_r = 12.0

        for b in balls:
            rb = float(b["w"]) * 0.5
            if rb > max_r: max_r = rb
            if not getattr(self, "_dipole_magnet_rules", None) and float(b.get("jbou", 0.0)) <= 0.0 and b.get("jbou_cap_y") is None and any(o.get("_morph_target_obj") is b for o in self.objs):
                b["vx"] = b["vy"] = b["vz"] = 0.0
                continue
            has_grav_b = (float(b.get("jbou", 0.0)) > 0.0 or b.get("jbou_cap_y") is not None or bool(b.get("jbou_neg_off")))
            if not has_grav_b and abs(float(b["vx"])) < 1e-4 and abs(float(b["vy"])) < 1e-4 and abs(float(b["vz"])) < 1e-4:
                continue
            vx = max(-10.0, min(10.0, float(b["vx"])))
            grav_s = min(1.65, 0.30 + max(0.0, float(b.get("s_val", 1.0))) * 0.075) if has_grav_b else 0.0
            vy = max(-26.0, min(28.0, float(b["vy"]) - grav_s))
            vz = max(-10.0, min(10.0, float(b["vz"])))
            b["x"] = float(b["x"]) + vx
            b["y"] = float(b["y"]) + vy
            b["z"] = float(b["z"]) + vz
            b["vx"], b["vy"], b["vz"] = vx, vy, vz
            if not b.get("_dt_spin_cfg"):
                r_roll = max(2.0, rb)
                if abs(vz) > 1e-4:
                    b["rx"] = (float(b.get("rx", 0.0)) + math.degrees(vz / r_roll)) % 360.0
                if abs(vx) > 1e-4:
                    b["rz"] = (float(b.get("rz", 0.0)) - math.degrees(vx / r_roll)) % 360.0
            if b["y"] <= 0.0:
                if abs(vy) > 0.65:
                    self._trigger_3d_impact_sound(b["tag"], "pedmir", abs(vy))
                b["y"] = 0.0
                cap_y = b.get("jbou_cap_y")
                jb = float(b.get("jbou", 0.0))
                if cap_y is not None:
                    b["vy"] = (2.0 * 0.35 * max(4.0, float(cap_y))) ** 0.5
                elif jb > 0.0 and abs(vy) * jb > 1.3:
                    b["vy"] = abs(vy) * jb
                else:
                    b["vy"] = 0.0
                    b["vx"] *= 0.82
                    b["vz"] *= 0.82
                    if abs(b["vx"]) < 0.08: b["vx"] = 0.0
                    if abs(b["vz"]) < 0.08: b["vz"] = 0.0

        # Быстрая пространственная сетка O(N) для 500+ шаров
        anchored_ids = {id(o.get("_morph_target_obj")) for o in self.objs if o.get("_morph_target_obj") is not None}
        cell_sz = max(22.0, max_r * 2.2)
        inv_c = 1.0 / cell_sz
        grid = {}
        for idx_i, b in enumerate(balls):
            rb = b["w"] * 0.5
            key = (int(math.floor(b["x"] * inv_c)), int(math.floor((b["y"] + rb) * inv_c)), int(math.floor(b["z"] * inv_c)))
            grid.setdefault(key, []).append(idx_i)

        offsets = ((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1),
                   (1,1,0),(-1,1,0),(1,-1,0),(-1,-1,0),(1,0,1),(-1,0,1),(1,0,-1),(-1,0,-1),
                   (0,1,1),(0,-1,1),(0,1,-1),(0,-1,-1),(1,1,1),(-1,1,1),(1,-1,1),(-1,-1,1),
                   (1,1,-1),(-1,1,-1),(1,-1,-1),(-1,-1,-1))
        for (gx, gy, gz), bucket in grid.items():
            for ox, oy, oz in offsets:
                nb = grid.get((gx + ox, gy + oy, gz + oz))
                if not nb: continue
                for i in bucket:
                    bi = balls[i]
                    ri = float(bi["w"]) * 0.5
                    xi, yi, zi = bi["x"], bi["y"] + ri, bi["z"]
                    for j in nb:
                        if j <= i: continue
                        bj = balls[j]
                        rj = float(bj["w"]) * 0.5
                        mr = ri + rj
                        dx = xi - bj["x"]
                        dy = yi - (bj["y"] + rj)
                        dz = zi - bj["z"]
                        d2 = dx * dx + dy * dy + dz * dz
                        if d2 < mr * mr:
                            if d2 < 1e-5:
                                nx, ny, nz, dist = 0.7, 0.1, 0.7, 0.0
                            else:
                                dist = d2 ** 0.5
                                inv_d = 1.0 / dist
                                nx, ny, nz = dx * inv_d, dy * inv_d, dz * inv_d
                            _bm_mul = max(1.0, max(float(bi.get("bomkl", 1.0)), float(bj.get("bomkl", 1.0))) * 0.35)
                            ov = min(14.0, (mr - dist) * 0.42 * _bm_mul)
                            i_anc = (id(bi) in anchored_ids)
                            j_anc = (id(bj) in anchored_ids)
                            if not i_anc:
                                bi["x"] += nx * ov; bi["y"] = max(0.0, bi["y"] + ny * ov); bi["z"] += nz * ov
                            if not j_anc:
                                bj["x"] -= nx * ov; bj["y"] = max(0.0, bj["y"] - ny * ov); bj["z"] -= nz * ov
                            xi, yi, zi = bi["x"], bi["y"] + ri, bi["z"]
                            rel_imp = self.math.hypot(bi["vx"] - bj["vx"], bi["vy"] - bj["vy"], bi["vz"] - bj["vz"])
                            if rel_imp > 0.75:
                                self._trigger_3d_impact_sound(bi["tag"], bj["tag"], rel_imp)
                            # Естественное скатывание верхнего шара с нижнего (чтобы шары не застывали пирамидкой в воздухе)
                            if abs(ny) > 0.22:
                                sx_sl, sz_sl = (nx, nz) if ny > 0 else (-nx, -nz)
                                h_sl = self.math.hypot(sx_sl, sz_sl)
                                if h_sl < 0.08:
                                    ang_sl = ((id(bi) + id(bj)) % 360) * 0.01745
                                    sx_sl, sz_sl = self.math.cos(ang_sl), self.math.sin(ang_sl)
                                else:
                                    sx_sl /= h_sl; sz_sl /= h_sl
                                top_b = bi if ny > 0 else bj
                                bot_b = bj if ny > 0 else bi
                                if id(top_b) not in anchored_ids:
                                    top_b["vx"] += sx_sl * 0.42
                                    top_b["vz"] += sz_sl * 0.42
                                if id(bot_b) not in anchored_ids:
                                    bot_b["vx"] -= sx_sl * 0.18
                                    bot_b["vz"] -= sz_sl * 0.18
                            bi["vx"] *= 0.92; bi["vz"] *= 0.92
                            bj["vx"] *= 0.92; bj["vz"] *= 0.92

        for _ in range(3):
            for pl in walls:
                rx = math.radians(float(pl.get("rx", 0.0)))
                ry = math.radians(float(pl.get("ry", 0.0)))
                rz = math.radians(float(pl.get("rz", 0.0)))
                pw, ph, pd = float(pl["w"]) * 0.5, float(pl["h"]) * 0.5, float(pl["d"]) * 0.5
                pcx, pcy, pcz = float(pl["x"]), float(pl["y"]) + ph, float(pl["z"])
                has_r = (abs(rx) > 1e-4 or abs(ry) > 1e-4 or abs(rz) > 1e-4)
                if has_r:
                    cz_n, sz_n = self.math.cos(-rz), self.math.sin(-rz)
                    cy_n, sy_n = self.math.cos(-ry), self.math.sin(-ry)
                    cx_n, sx_n = self.math.cos(-rx), self.math.sin(-rx)
                    cz_p, sz_p = self.math.cos(rz), self.math.sin(rz)
                    cy_p, sy_p = self.math.cos(ry), self.math.sin(ry)
                    cx_p, sx_p = self.math.cos(rx), self.math.sin(rx)
                for b in balls:
                    rb = float(b["w"]) * 0.5
                    lx = b["x"] - pcx
                    ly = (b["y"] + rb) - pcy
                    lz = b["z"] - pcz
                    if has_r:
                        lx, ly = lx * cz_n - ly * sz_n, lx * sz_n + ly * cz_n
                        lx, lz = lx * cy_n + lz * sy_n, -lx * sy_n + lz * cy_n
                        ly, lz = ly * cx_n - lz * sx_n, ly * sx_n + lz * cx_n
                    ex, ey, ez = pw + rb, ph + rb, pd + rb
                    if abs(lx) < ex and abs(ly) < ey and abs(lz) < ez:
                        px_p, py_p, pz_p = ex - abs(lx), ey - abs(ly), ez - abs(lz)
                        mp = min(px_p, py_p, pz_p)
                        nlx = nly = nlz = 0.0
                        if mp == py_p: nly = py_p if ly >= 0.0 else -py_p
                        elif mp == px_p: nlx = px_p if lx >= 0.0 else -px_p
                        else: nlz = pz_p if lz >= 0.0 else -pz_p
                        if has_r:
                            nly, nlz = nly * cx_p - nlz * sx_p, nly * sx_p + nlz * cx_p
                            nlx, nlz = nlx * cy_p + nlz * sy_p, -nlx * sy_p + nlz * cy_p
                            nlx, nly = nlx * cz_p - nly * sz_p, nlx * sz_p + nly * cz_p
                        b["x"] += nlx
                        b["y"] = max(0.0, b["y"] + nly)
                        b["z"] += nlz
                        if abs(nlx) > 0.05:
                            if abs(b["vx"]) > 1.2: self._trigger_3d_impact_sound(b["tag"], pl["tag"], abs(b["vx"]))
                            b["vx"] = -b["vx"] * 0.35
                        if abs(nlz) > 0.05:
                            if abs(b["vz"]) > 1.2: self._trigger_3d_impact_sound(b["tag"], pl["tag"], abs(b["vz"]))
                            b["vz"] = -b["vz"] * 0.35
                        if nly > 0.05 and b["vy"] < 0:
                            if abs(b["vy"]) > 0.55:
                                self._trigger_3d_impact_sound(b["tag"], pl["tag"], abs(b["vy"]))
                            cap_y = b.get("jbou_cap_y")
                            jb = float(b.get("jbou", 0.0))
                            if cap_y is not None:
                                b["vy"] = (2.0 * 0.35 * max(4.0, float(cap_y) - b["y"])) ** 0.5
                            elif jb > 0.0 and abs(b["vy"]) * jb > 1.3:
                                b["vy"] = abs(b["vy"]) * jb
                            else:
                                b["vy"] = 0.0
                                b["vx"] *= 0.90; b["vz"] *= 0.90
                            b.pop("_jbou_land_target", None)

    def _init_gpu_meshes(self, gl):
        import struct
        from PySide6.QtOpenGL import QOpenGLBuffer, QOpenGLShaderProgram, QOpenGLShader, QOpenGLFramebufferObject, QOpenGLFramebufferObjectFormat

        d_prog = QOpenGLShaderProgram(self)
        d_vs = """
        attribute vec3 aPos;
        attribute vec3 aNorm;
        uniform mat4 uLightMVP;
        uniform vec3 uObjPos;
        uniform vec3 uObjScale;
        uniform vec3 uObjRot;
        uniform float uIsBall;
        vec3 rot3(vec3 p, vec3 r) {
            float cx = cos(r.x), sx = sin(r.x);
            p = vec3(p.x, p.y * cx - p.z * sx, p.y * sx + p.z * cx);
            float cy = cos(r.y), sy = sin(r.y);
            p = vec3(p.x * cy + p.z * sy, p.y, -p.x * sy + p.z * cy);
            float cz = cos(r.z), sz = sin(r.z);
            p = vec3(p.x * cz - p.y * sz, p.x * sz + p.y * cz, p.z);
            return p;
        }
        void main() {
            float yPivot = (uIsBall > 0.5) ? 0.0 : 0.5;
            vec3 lp = (aPos - vec3(0.0, yPivot, 0.0)) * uObjScale;
            vec3 rp = rot3(lp, uObjRot) + vec3(0.0, yPivot * uObjScale.y, 0.0);
            vec3 wp = rp + uObjPos;
            gl_Position = uLightMVP * vec4(wp, 1.0);
        }
        """
        d_fs = """
        void main() {
            float z = gl_FragCoord.z;
            gl_FragColor = vec4(z, z * z, 0.0, 1.0);
        }
        """
        d_prog.addShaderFromSourceCode(QOpenGLShader.ShaderTypeBit.Vertex, d_vs)
        d_prog.addShaderFromSourceCode(QOpenGLShader.ShaderTypeBit.Fragment, d_fs)
        d_prog.link()
        self._depth_prog = d_prog

        fbo_fmt = QOpenGLFramebufferObjectFormat()
        fbo_fmt.setAttachment(QOpenGLFramebufferObject.Attachment.Depth)
        fbo_fmt.setInternalTextureFormat(0x8814)
        self._shadow_fbo = QOpenGLFramebufferObject(1024, 1024, fbo_fmt)

        prog = QOpenGLShaderProgram(self)
        vs = """
        attribute vec3 aPos;
        attribute vec3 aNorm;
        attribute vec3 aVertCol;
        attribute vec2 aUV;
        varying vec3 vNorm;
        varying vec3 vLocalNorm;
        varying vec3 vLocalPos;
        varying vec3 vWorldPos;
        varying vec3 vVertCol;
        varying vec2 vUV;
        varying vec4 vLightSpacePos;
        uniform mat4 uMVP;
        uniform mat4 uLightMVP;
        uniform vec3 uObjPos;
        uniform vec3 uObjScale;
        uniform vec3 uObjRot;
        uniform float uIsBall;
        uniform float uUseGpuSkin;
        uniform vec3 uBoneRot[7];
        uniform vec3 uBonePiv[7];
        vec3 rot3(vec3 p, vec3 r) {
            float cx = cos(r.x), sx = sin(r.x);
            p = vec3(p.x, p.y * cx - p.z * sx, p.y * sx + p.z * cx);
            float cy = cos(r.y), sy = sin(r.y);
            p = vec3(p.x * cy + p.z * sy, p.y, -p.x * sy + p.z * cy);
            float cz = cos(r.z), sz = sin(r.z);
            p = vec3(p.x * cz - p.y * sz, p.x * sz + p.y * cz, p.z);
            return p;
        }
        void main() {
            vec3 posSk = aPos;
            vec3 normSk = aNorm;
            vec2 realUV = aUV;
            if (uUseGpuSkin > 0.5) {
                int bid = int(floor((aUV.y + 0.5) / 10.0));
                realUV.y = aUV.y - float(bid) * 10.0;
                if (bid >= 1 && bid <= 6) {
                    vec3 piv = uBonePiv[bid];
                    vec3 brot = uBoneRot[bid];
                    posSk = rot3(posSk - piv, brot) + piv;
                    normSk = rot3(normSk, brot);
                }
            }
            float yPivot = (uIsBall > 0.5) ? 0.0 : 0.5;
            vec3 lp = (posSk - vec3(0.0, yPivot, 0.0)) * uObjScale;
            vec3 rp = rot3(lp, uObjRot) + vec3(0.0, yPivot * uObjScale.y, 0.0);
            vec3 wp = rp + uObjPos;
            gl_Position = uMVP * vec4(wp, 1.0);
            vNorm = rot3(normSk, uObjRot);
            vLocalNorm = normSk;
            vLocalPos = posSk;
            vWorldPos = wp;
            vVertCol = aVertCol;
            vUV = realUV;
            vLightSpacePos = uLightMVP * vec4(wp, 1.0);
        }
        """
        fs = """
        varying vec3 vNorm;
        varying vec3 vLocalNorm;
        varying vec3 vLocalPos;
        varying vec3 vWorldPos;
        varying vec3 vVertCol;
        varying vec2 vUV;
        varying vec4 vLightSpacePos;
        uniform vec3 uCamPos;
        uniform vec3 uObjScale;
        uniform vec4 uColor;
        uniform float uIsFloor;
        uniform float uIsBall;
        uniform float uUseTex;
        uniform float uUseVertCol;
        uniform float uUseUV;
        uniform sampler2D uTexMap;
        uniform sampler2D uShadowMap;
        uniform vec3 uSunDir;
        uniform vec3 uSunColor;
        uniform float uSunIntensity;
        uniform int uLightCount;
        uniform vec4 uLightPosRad[16];
        uniform vec4 uLightColInt[16];

        float calcShadowPCF(vec4 lightPos, vec3 N, vec3 L) {
            vec3 proj = lightPos.xyz / lightPos.w;
            proj = proj * 0.5 + 0.5;
            if (proj.z > 1.0 || proj.x < 0.0 || proj.x > 1.0 || proj.y < 0.0 || proj.y > 1.0) {
                return 0.0;
            }
            float bias = max(0.0028 * (1.0 - dot(N, L)), 0.0011);
            float shadow = 0.0;
            vec2 texelSize = vec2(1.0 / 1024.0);
            float ang = fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453) * 6.283185;
            float sa = sin(ang), ca = cos(ang);
            mat2 rotM = mat2(ca, -sa, sa, ca);
            vec2 poisson[16];
            poisson[0] = vec2(-0.94201624, -0.39906216); poisson[1] = vec2(0.94558609, -0.76890725);
            poisson[2] = vec2(-0.09418410, -0.92938870); poisson[3] = vec2(0.34495938, 0.29387760);
            poisson[4] = vec2(-0.91588581, 0.45771432); poisson[5] = vec2(-0.81544232, -0.87912464);
            poisson[6] = vec2(-0.38277543, 0.27676845); poisson[7] = vec2(0.97484398, 0.75648379);
            poisson[8] = vec2(0.44323325, -0.97511554); poisson[9] = vec2(0.53742981, -0.47373420);
            poisson[10] = vec2(-0.26496911, -0.41893023); poisson[11] = vec2(0.79197514, 0.19090188);
            poisson[12] = vec2(-0.24188840, 0.99706507); poisson[13] = vec2(-0.81409955, 0.91437590);
            poisson[14] = vec2(0.19984126, 0.78641367); poisson[15] = vec2(0.14383161, -0.14100790);
            for (int k = 0; k < 8; ++k) {
                vec2 off = (rotM * poisson[k]) * texelSize * 2.4;
                float pcfDepth = texture2D(uShadowMap, proj.xy + off).r;
                shadow += (proj.z - bias > pcfDepth) ? 1.0 : 0.0;
            }
            return shadow / 8.0;
        }

        void main() {
            vec3 N = normalize(vNorm);
            vec3 L = normalize(uSunDir);
            vec3 V = normalize(uCamPos - vWorldPos);
            vec3 H = normalize(L + V);
            float diff = max(dot(N, L), 0.0);
            float sh = calcShadowPCF(vLightSpacePos, N, L);
            float isMetal = (uUseTex > 0.5) ? 1.0 : 0.0;
            float rim = pow(1.0 - max(dot(N, V), 0.0), 3.0) * (0.14 + 0.22 * isMetal);
            float spec = pow(max(dot(N, H), 0.0), isMetal > 0.5 ? 72.0 : 40.0) * (isMetal > 0.5 ? 0.75 : 0.22) * (1.0 - sh * 0.7);
            vec3 refl = reflect(-V, N);
            float envRefl = smoothstep(-0.2, 0.85, refl.y) * 0.24 * isMetal;
            float hemi = 0.15 + 0.14 * N.y;
            float floorAO = smoothstep(0.0, 26.0, vWorldPos.y) * 0.28 + 0.72;
            vec3 base = (uUseVertCol > 0.5) ? vVertCol : uColor.rgb;

            if (uUseTex > 0.5) {
                if (uUseUV > 0.5) {
                    vec4 tx0 = texture2D(uTexMap, vUV); if (tx0.a < 0.25) discard; base = tx0.rgb;
                } else if (uIsBall > 0.5) {
                    vec3 ln = normalize(vLocalNorm);
                    vec3 blend = pow(abs(ln), vec3(4.0));
                    blend /= (blend.x + blend.y + blend.z + 0.0001);
                    vec3 tx = texture2D(uTexMap, ln.zy * 0.5 + 0.5).rgb;
                    vec3 ty = texture2D(uTexMap, ln.xz * 0.5 + 0.5).rgb;
                    vec3 tz = texture2D(uTexMap, ln.xy * 0.5 + 0.5).rgb;
                    base = tx * blend.x + ty * blend.y + tz * blend.z;
                } else {
                    vec3 an = abs(normalize(vLocalNorm));
                    vec2 uv;
                    float maxDim = max(uObjScale.x, max(uObjScale.y, uObjScale.z));
                    if (maxDim < 230.0) {
                        if (an.y > 0.7) uv = vLocalPos.xz + 0.5;
                        else if (an.x > 0.7) uv = vec2(vLocalPos.z + 0.5, 1.0 - vLocalPos.y);
                        else uv = vec2(vLocalPos.x + 0.5, 1.0 - vLocalPos.y);
                    } else {
                        if (an.y > 0.7) uv = vWorldPos.xz / 260.0;
                        else if (an.x > 0.7) uv = vec2(vWorldPos.z / 260.0, -vWorldPos.y / 260.0);
                        else uv = vec2(vWorldPos.x / 260.0, -vWorldPos.y / 260.0);
                    }
                    vec4 tx1 = texture2D(uTexMap, uv); if (tx1.a < 0.25) discard; base = tx1.rgb;
                }
            }
            float sunK = max(0.0, uSunIntensity);
            vec3 directLight = uSunColor * (diff * 0.62 * sunK * (1.0 - sh * 0.78));
            vec3 pointLights = vec3(0.0);
            vec3 pointSpecs = vec3(0.0);
            for (int li = 0; li < 16; ++li) {
                if (li >= uLightCount) break;
                vec3 lPos = uLightPosRad[li].xyz;
                float lRad = max(10.0, uLightPosRad[li].w);
                vec3 lVec = lPos - vWorldPos;
                float distL = length(lVec);
                if (distL < lRad) {
                    vec3 lDir = lVec / max(distL, 0.001);
                    vec3 hL = normalize(lDir + V);
                    float ndl = max(dot(N, lDir), 0.04);
                    float normD = distL / lRad;
                    float att = pow(max(0.0, 1.0 - normD * normD), 1.85);
                    float lInt = uLightColInt[li].a;
                    pointLights += uLightColInt[li].rgb * (lInt * ndl * att * 1.65);
                    float spL = pow(max(dot(N, hL), 0.0), 48.0) * 0.38 * att * lInt;
                    pointSpecs += uLightColInt[li].rgb * spL;
                }
            }
            float ambScale = clamp(0.65 * min(1.0, sunK), 0.0, 0.85);
            vec3 lit = (base * (hemi * ambScale + directLight + pointLights + envRefl * 0.18) + uSunColor * (spec * sunK + rim * 0.25) + pointSpecs) * floorAO;
            float distCam = length(uCamPos - vWorldPos);
            float fogF = clamp((distCam - 450.0) / 3400.0, 0.0, 0.42);
            vec3 fogCol = vec3(0.035, 0.055, 0.085);
            lit = mix(lit, fogCol, fogF);
            lit = (lit * (2.51 * lit + 0.03)) / (lit * (2.43 * lit + 0.59) + 0.14);
            gl_FragColor = vec4(clamp(lit, 0.0, 1.0), uColor.a);
        }
        """
        prog.addShaderFromSourceCode(QOpenGLShader.ShaderTypeBit.Vertex, vs)
        prog.addShaderFromSourceCode(QOpenGLShader.ShaderTypeBit.Fragment, fs)
        prog.link()
        self._ue_prog = prog

        box_v = []
        cv = [
            (-0.5, 0.0, -0.5), (0.5, 0.0, -0.5), (0.5, 0.0, 0.5), (-0.5, 0.0, 0.5),
            (-0.5, 1.0, -0.5), (0.5, 1.0, -0.5), (0.5, 1.0, 0.5), (-0.5, 1.0, 0.5),
        ]
        cfaces = [
            ((4, 7, 6, 5), (0.0, 1.0, 0.0)),
            ((0, 1, 2, 3), (0.0, -1.0, 0.0)),
            ((0, 4, 5, 1), (0.0, 0.0, -1.0)),
            ((2, 6, 7, 3), (0.0, 0.0, 1.0)),
            ((1, 5, 6, 2), (1.0, 0.0, 0.0)),
            ((3, 7, 4, 0), (-1.0, 0.0, 0.0)),
        ]
        for (i0, i1, i2, i3), nm in cfaces:
            for idx_v in (i0, i1, i2, i0, i2, i3):
                box_v.extend((*cv[idx_v], *nm))
        self._box_cnt = len(box_v) // 6
        buf_b = struct.pack(f"{len(box_v)}f", *box_v)
        self._vbo_box = QOpenGLBuffer(QOpenGLBuffer.Type.VertexBuffer)
        self._vbo_box.create(); self._vbo_box.bind(); self._vbo_box.allocate(buf_b, len(buf_b)); self._vbo_box.release()

        math = self.math
        cyl_v = []
        segs_c = 28
        for j in range(segs_c):
            a0 = 2.0 * self.math.pi * (j / segs_c)
            a1 = 2.0 * self.math.pi * ((j + 1) / segs_c)
            c0, s0 = 0.5 * self.math.cos(a0), 0.5 * self.math.sin(a0)
            c1, s1 = 0.5 * self.math.cos(a1), 0.5 * self.math.sin(a1)
            n0 = (self.math.cos(a0), 0.0, self.math.sin(a0))
            n1 = (self.math.cos(a1), 0.0, self.math.sin(a1))
            # Боковая стенка цилиндра
            cyl_v.extend((c0, 0.0, s0, *n0, c1, 0.0, s1, *n1, c1, 1.0, s1, *n1))
            cyl_v.extend((c0, 0.0, s0, *n0, c1, 1.0, s1, *n1, c0, 1.0, s0, *n0))
            # Верхняя крышка
            cyl_v.extend((0.0, 1.0, 0.0, 0.0, 1.0, 0.0, c1, 1.0, s1, 0.0, 1.0, 0.0, c0, 1.0, s0, 0.0, 1.0, 0.0))
            # Нижняя крышка
            cyl_v.extend((0.0, 0.0, 0.0, 0.0, -1.0, 0.0, c0, 0.0, s0, 0.0, -1.0, 0.0, c1, 0.0, s1, 0.0, -1.0, 0.0))
        self._cyl_cnt = len(cyl_v) // 6
        buf_c = struct.pack(f"{len(cyl_v)}f", *cyl_v)
        self._vbo_cyl = QOpenGLBuffer(QOpenGLBuffer.Type.VertexBuffer)
        self._vbo_cyl.create(); self._vbo_cyl.bind(); self._vbo_cyl.allocate(buf_c, len(buf_c)); self._vbo_cyl.release()

        sph_v = []
        math = self.math
        rings, segs = 9, 14
        for i in range(rings):
            t0 = self.math.pi * (i / rings - 0.5)
            t1 = self.math.pi * ((i + 1) / rings - 0.5)
            st0, ct0 = self.math.sin(t0), self.math.cos(t0)
            st1, ct1 = self.math.sin(t1), self.math.cos(t1)
            for j in range(segs):
                p0 = 2.0 * self.math.pi * (j / segs)
                p1 = 2.0 * self.math.pi * ((j + 1) / segs)
                sp0, cp0 = self.math.sin(p0), self.math.cos(p0)
                sp1, cp1 = self.math.sin(p1), self.math.cos(p1)
                n00 = (ct0 * cp0, st0, ct0 * sp0); n10 = (ct0 * cp1, st0, ct0 * sp1)
                n11 = (ct1 * cp1, st1, ct1 * sp1); n01 = (ct1 * cp0, st1, ct1 * sp0)
                for p_pt in (n00, n01, n11, n00, n11, n10):
                    sph_v.extend((*p_pt, *p_pt))
        self._sph_cnt = len(sph_v) // 6
        buf_s = struct.pack(f"{len(sph_v)}f", *sph_v)
        self._vbo_sph = QOpenGLBuffer(QOpenGLBuffer.Type.VertexBuffer)
        self._vbo_sph.create(); self._vbo_sph.bind(); self._vbo_sph.allocate(buf_s, len(buf_s)); self._vbo_sph.release()

        grd_v = []
        for g in range(-1500, 1501, 100):
            grd_v.extend((float(g), 0.0, -1500.0, 0.0, 1.0, 0.0, float(g), 0.0, 1500.0, 0.0, 1.0, 0.0))
            grd_v.extend((-1500.0, 0.0, float(g), 0.0, 1.0, 0.0, 1500.0, 0.0, float(g), 0.0, 1.0, 0.0))
        self._grd_cnt = len(grd_v) // 6
        buf_g = struct.pack(f"{len(grd_v)}f", *grd_v)
        self._vbo_grd = QOpenGLBuffer(QOpenGLBuffer.Type.VertexBuffer)
        self._vbo_grd.create(); self._vbo_grd.bind(); self._vbo_grd.allocate(buf_g, len(buf_g)); self._vbo_grd.release()

        # Гладкий 64-гранный меш квадратной плиты с круглым отверстием внутри (_vbo_ring)
        ring_v = []
        n_seg = 64
        for i in range(n_seg):
            a0 = 2.0 * self.math.pi * (i / n_seg)
            a1 = 2.0 * self.math.pi * ((i + 1) / n_seg)
            c0, s0 = self.math.cos(a0), self.math.sin(a0)
            c1, s1 = self.math.cos(a1), self.math.sin(a1)
            # Внутренний круг радиуса 0.5 и внешний квадрат [-0.5 .. 0.5]
            ix0_r, iz0_r = 0.5 * c0, 0.5 * s0
            ix1_r, iz1_r = 0.5 * c1, 0.5 * s1
            m0 = max(abs(c0), abs(s0), 1e-5)
            m1 = max(abs(c1), abs(s1), 1e-5)
            ox0_r, oz0_r = 0.5 * c0 / m0, 0.5 * s0 / m0
            ox1_r, oz1_r = 0.5 * c1 / m1, 0.5 * s1 / m1
            # Верхняя крышка (Y=1) и нижняя крышка (Y=0)
            for p_t in ((ix0_r, 1.0, iz0_r), (ox0_r, 1.0, oz0_r), (ox1_r, 1.0, oz1_r),
                        (ix0_r, 1.0, iz0_r), (ox1_r, 1.0, oz1_r), (ix1_r, 1.0, iz1_r)):
                ring_v.extend((*p_t, 0.0, 1.0, 0.0))
            for p_b in ((ix0_r, 0.0, iz0_r), (ox1_r, 0.0, oz1_r), (ox0_r, 0.0, oz0_r),
                        (ix0_r, 0.0, iz0_r), (ix1_r, 0.0, iz1_r), (ox1_r, 0.0, oz1_r)):
                ring_v.extend((*p_b, 0.0, -1.0, 0.0))
            # Внутренняя гладкая стенка колодца (нормаль внутрь к центру)
            in_n0 = (-c0, 0.0, -s0)
            in_n1 = (-c1, 0.0, -s1)
            ring_v.extend((ix0_r, 0.0, iz0_r, *in_n0, ix1_r, 0.0, iz1_r, *in_n1, ix1_r, 1.0, iz1_r, *in_n1))
            ring_v.extend((ix0_r, 0.0, iz0_r, *in_n0, ix1_r, 1.0, iz1_r, *in_n1, ix0_r, 1.0, iz0_r, *in_n0))
        self._ring_cnt = len(ring_v) // 6
        buf_r = struct.pack(f"{len(ring_v)}f", *ring_v)
        self._vbo_ring = QOpenGLBuffer(QOpenGLBuffer.Type.VertexBuffer)
        self._vbo_ring.create(); self._vbo_ring.bind(); self._vbo_ring.allocate(buf_r, len(buf_r)); self._vbo_ring.release()

    def _bind_3d_texture(self, gl, shader_prog, tex_path):
        if getattr(self, "_cur_bound_tex", None) == tex_path:
            return
        self._cur_bound_tex = tex_path
        loc_ut = shader_prog.uniformLocation("uUseTex")
        if loc_ut < 0:
            return
        if not tex_path or not os.path.exists(tex_path):
            gl.glActiveTexture(0x84C1)
            gl.glBindTexture(0x0DE1, 0)
            gl.glActiveTexture(0x84C0)
            gl.glUniform1f(loc_ut, 0.0)
            return
        from PySide6.QtOpenGL import QOpenGLTexture
        from PySide6.QtGui import QImage
        key = os.path.normpath(tex_path).lower()
        tex_obj = self._gl_tex_cache.get(key)
        if tex_obj is None:
            img = QImage(tex_path)
            if img.isNull():
                gl.glUniform1f(loc_ut, 0.0)
                return
            tex_obj = QOpenGLTexture(img, QOpenGLTexture.MipMapGeneration.DontGenerateMipMaps)
            tex_obj.setMinificationFilter(QOpenGLTexture.Filter.Linear)
            tex_obj.setMagnificationFilter(QOpenGLTexture.Filter.Linear)
            tex_obj.setWrapMode(QOpenGLTexture.WrapMode.Repeat)
            self._gl_tex_cache[key] = tex_obj
            self.setWindowTitle(f"PEKAP 3D — ТЕКСТУРА АКТИВНА: {os.path.basename(tex_path)}")
        tex_obj.bind(1)
        gl.glUniform1i(shader_prog.uniformLocation("uTexMap"), 1)
        gl.glUniform1f(loc_ut, 1.0)
        gl.glActiveTexture(0x84C0)

    def _render_scene_geometry(self, gl, shader_prog, is_shadow_pass=False):
        from PySide6.QtGui import QVector3D, QVector4D
        math = self.math
        p_loc = shader_prog.attributeLocation("aPos")
        n_loc = shader_prog.attributeLocation("aNorm")
        loc_pos = shader_prog.uniformLocation("uObjPos")
        loc_scl = shader_prog.uniformLocation("uObjScale")
        loc_rot = shader_prog.uniformLocation("uObjRot")
        loc_col = shader_prog.uniformLocation("uColor") if not is_shadow_pass else -1
        loc_flr = shader_prog.uniformLocation("uIsFloor") if not is_shadow_pass else -1

        self._vbo_box.bind()
        shader_prog.enableAttributeArray(p_loc); shader_prog.setAttributeBuffer(p_loc, 0x1406, 0, 3, 24)
        if n_loc >= 0:
            shader_prog.enableAttributeArray(n_loc); shader_prog.setAttributeBuffer(n_loc, 0x1406, 12, 3, 24)

        def draw_box(cx, y_bot, cz, w, h, d, col_hex, al=1.0, is_fl=False, rx=0.0, ry=0.0, rz=0.0):
            al_f = float(al)
            if al_f <= 0.01:
                return
            if not is_shadow_pass:
                if al_f < 0.995:
                    gl.glEnable(0x0BE2)
                    gl.glBlendFunc(0x0302, 0x0303)
                    gl.glDepthMask(False)
                else:
                    gl.glDisable(0x0BE2)
                    gl.glDepthMask(True)
            shader_prog.setUniformValue(loc_pos, QVector3D(float(cx), float(y_bot), float(cz)))
            shader_prog.setUniformValue(loc_scl, QVector3D(float(w), float(h), float(d)))
            shader_prog.setUniformValue(loc_rot, QVector3D(math.radians(rx), math.radians(ry), math.radians(rz)))
            if not is_shadow_pass:
                bc = QColor(col_hex)
                shader_prog.setUniformValue(loc_col, QVector4D(bc.redF(), bc.greenF(), bc.blueF(), al_f))
                gl.glUniform1f(loc_flr, 1.0 if is_fl else 0.0)
            gl.glDrawArrays(0x0004, 0, self._box_cnt)
            if not is_shadow_pass and al_f < 0.995:
                gl.glDepthMask(True)
                gl.glDisable(0x0BE2)

        for ob in sorted(self.objs, key=lambda o: 1 if float(o.get("alpha", 1.0)) < 0.995 else 0):
            if ob["kind"] in ("pekstand", "pekbatch") and ob.get("fbx_path") and not ob.get("invisible", False):
                fbx_m = _load_fbx_3d_mesh(ob["fbx_path"])
                if fbx_m is not None and "floats" in fbx_m:
                    import struct as _st_fbx2
                    if fbx_m.get("vbo") is None:
                        from PySide6.QtOpenGL import QOpenGLBuffer
                        buf_f = _st_fbx2.pack(f"{len(fbx_m['floats'])}f", *fbx_m["floats"])
                        vbo_f = QOpenGLBuffer(QOpenGLBuffer.Type.VertexBuffer)
                        vbo_f.create(); vbo_f.bind(); vbo_f.allocate(buf_f, len(buf_f)); vbo_f.release()
                        fbx_m["vbo"] = vbo_f
                    vbo_f = fbx_m["vbo"]
                    vbo_f.bind()
                    shader_prog.enableAttributeArray(p_loc); shader_prog.setAttributeBuffer(p_loc, 0x1406, 0, 3, 32)
                    if n_loc >= 0:
                        shader_prog.enableAttributeArray(n_loc); shader_prog.setAttributeBuffer(n_loc, 0x1406, 12, 3, 32)
                    loc_ub_f = shader_prog.uniformLocation("uIsBall")
                    if loc_ub_f >= 0: gl.glUniform1f(loc_ub_f, 1.0)
                    shader_prog.setUniformValue(loc_pos, QVector3D(float(ob["x"]), float(ob["y"]) + float(ob["h"]) * 0.5, float(ob["z"])))
                    shader_prog.setUniformValue(loc_scl, QVector3D(float(ob["w"]), float(ob["h"]), float(ob["d"])))
                    shader_prog.setUniformValue(loc_rot, QVector3D(math.radians(ob.get("rx", 0.0)), math.radians(ob.get("ry", 0.0)), math.radians(ob.get("rz", 0.0))))
                    if not is_shadow_pass:
                        self._bind_3d_texture(gl, shader_prog, ob.get("tex_path") or fbx_m.get("tex_path", ""))
                        bc_fb = QColor(ob["color"])
                        shader_prog.setUniformValue(loc_col, QVector4D(bc_fb.redF(), bc_fb.greenF(), bc_fb.blueF(), float(ob["alpha"])))
                        gl.glUniform1f(loc_flr, 0.0)
                    gl.glDrawArrays(0x0004, 0, fbx_m["count"])
                    if loc_ub_f >= 0: gl.glUniform1f(loc_ub_f, 0.0)
                    vbo_f.release()
                    continue
            if is_shadow_pass and (not ob.get("shadow_on", True) or ob.get("invisible", False) or float(ob.get("alpha", 1.0)) <= 0.01): continue
            if (ob["kind"] == "pekstand" and not ob.get("invisible", False)) or (ob["kind"] == "kovirnez" and ob.get("_kovirnez_shape", "box") == "box" and ob.get("show_box", False) and not is_shadow_pass):
                is_fl = (ob["w"] >= 160.0 and ob["d"] >= 160.0 and ob["h"] <= 60.0)
                if is_shadow_pass and is_fl:
                    continue
                if not is_shadow_pass:
                    self._bind_3d_texture(gl, shader_prog, ob.get("tex_path") or self.vamz_tex.get(ob["tag"].lower()) or self.vamz_tex.get(ob["kind"], ""))
                if ob.get("_round_hole") is not None and hasattr(self, "_vbo_ring"):
                    self._vbo_box.release()
                    self._vbo_ring.bind()
                    shader_prog.enableAttributeArray(p_loc); shader_prog.setAttributeBuffer(p_loc, 0x1406, 0, 3, 24)
                    if n_loc >= 0: shader_prog.enableAttributeArray(n_loc); shader_prog.setAttributeBuffer(n_loc, 0x1406, 12, 3, 24)
                    shader_prog.setUniformValue(loc_pos, QVector3D(float(ob["x"]), float(ob["y"]), float(ob["z"])))
                    shader_prog.setUniformValue(loc_scl, QVector3D(float(ob["w"]), float(ob["h"]), float(ob["d"])))
                    shader_prog.setUniformValue(loc_rot, QVector3D(math.radians(ob.get("rx", 0.0)), math.radians(ob.get("ry", 0.0)), math.radians(ob.get("rz", 0.0))))
                    if not is_shadow_pass:
                        bc = QColor(ob["color"])
                        shader_prog.setUniformValue(loc_col, QVector4D(bc.redF(), bc.greenF(), bc.blueF(), float(ob["alpha"])))
                        gl.glUniform1f(loc_flr, 1.0 if is_fl else 0.0)
                    gl.glDrawArrays(0x0004, 0, self._ring_cnt)
                    self._vbo_ring.release()
                    self._vbo_box.bind()
                    shader_prog.enableAttributeArray(p_loc); shader_prog.setAttributeBuffer(p_loc, 0x1406, 0, 3, 24)
                    if n_loc >= 0: shader_prog.enableAttributeArray(n_loc); shader_prog.setAttributeBuffer(n_loc, 0x1406, 12, 3, 24)
                else:
                    draw_box(ob["x"], ob["y"], ob["z"], ob["w"], ob["h"], ob["d"], ob["color"], ob["alpha"], is_fl, ob.get("rx", 0.0), ob.get("ry", 0.0), ob.get("rz", 0.0))
        self._vbo_box.release()

        if hasattr(self, "_vbo_cyl"):
            self._vbo_cyl.bind()
            shader_prog.enableAttributeArray(p_loc); shader_prog.setAttributeBuffer(p_loc, 0x1406, 0, 3, 24)
            if n_loc >= 0:
                shader_prog.enableAttributeArray(n_loc); shader_prog.setAttributeBuffer(n_loc, 0x1406, 12, 3, 24)
            for ob in sorted(self.objs, key=lambda o: 1 if float(o.get("alpha", 1.0)) < 0.995 else 0):
                if (ob["kind"] == "pekbatch" or (ob["kind"] == "kovirnez" and ob.get("_kovirnez_shape") == "pekbatch" and ob.get("show_box", False) and not is_shadow_pass)) and not ob.get("invisible", False) and float(ob.get("alpha", 1.0)) > 0.01 and (not is_shadow_pass or ob.get("shadow_on", True)):
                    if not is_shadow_pass:
                        self._bind_3d_texture(gl, shader_prog, ob.get("tex_path") or self.vamz_tex.get(ob["tag"].lower()) or self.vamz_tex.get(ob["kind"], ""))
                    shader_prog.setUniformValue(loc_pos, QVector3D(float(ob["x"]), float(ob["y"]), float(ob["z"])))
                    shader_prog.setUniformValue(loc_scl, QVector3D(float(ob["w"]), float(ob["h"]), float(ob["d"])))
                    shader_prog.setUniformValue(loc_rot, QVector3D(math.radians(ob.get("rx", 0.0)), math.radians(ob.get("ry", 0.0)), math.radians(ob.get("rz", 0.0))))
                    if not is_shadow_pass:
                        bc = QColor(ob["color"])
                        shader_prog.setUniformValue(loc_col, QVector4D(bc.redF(), bc.greenF(), bc.blueF(), float(ob["alpha"])))
                        gl.glUniform1f(loc_flr, 0.0)
                    gl.glDrawArrays(0x0004, 0, self._cyl_cnt)
            self._vbo_cyl.release()

        if not is_shadow_pass:
            self._bind_3d_texture(gl, shader_prog, "")

        shader_prog.setUniformValue(loc_rot, QVector3D(0.0, 0.0, 0.0))

        self._vbo_sph.bind()
        shader_prog.enableAttributeArray(p_loc); shader_prog.setAttributeBuffer(p_loc, 0x1406, 0, 3, 24)
        if n_loc >= 0:
            shader_prog.enableAttributeArray(n_loc); shader_prog.setAttributeBuffer(n_loc, 0x1406, 12, 3, 24)
        if not is_shadow_pass:
            gl.glUniform1f(loc_flr, 0.0)

        def draw_sph(cx, cy, cz, rad, col_hex, al=1.0):
            shader_prog.setUniformValue(loc_pos, QVector3D(float(cx), float(cy), float(cz)))
            shader_prog.setUniformValue(loc_scl, QVector3D(float(rad), float(rad), float(rad)))
            if not is_shadow_pass:
                bc = QColor(col_hex)
                shader_prog.setUniformValue(loc_col, QVector4D(bc.redF(), bc.greenF(), bc.blueF(), float(al)))
            gl.glDrawArrays(0x0004, 0, self._sph_cnt)

        loc_ub = shader_prog.uniformLocation("uIsBall")
        if loc_ub >= 0: gl.glUniform1f(loc_ub, 1.0)
        for ob in sorted(self.objs, key=lambda o: 1 if float(o.get("alpha", 1.0)) < 0.995 else 0):
            if ob["kind"] == "bis" or (ob["kind"] == "kovirnez" and ob.get("_kovirnez_shape") == "bis" and ob.get("show_box", False) and not is_shadow_pass):
                if is_shadow_pass and (not ob.get("shadow_on", True) or float(ob.get("alpha", 1.0)) <= 0.01 or (not ob.get("solid", True) and ob["w"] <= 14.0)):
                    continue
                al_b = float(ob.get("alpha", 1.0))
                if al_b <= 0.005:
                    continue
                if not is_shadow_pass:
                    if al_b < 0.995:
                        gl.glEnable(0x0BE2)
                        gl.glBlendFunc(0x0302, 0x0303)
                        gl.glDepthMask(False)
                    else:
                        gl.glDisable(0x0BE2)
                        gl.glDepthMask(True)
                    t_kb = ob["tag"].lower()
                    k_kb = ob["kind"].lower()
                    tex_b = ob.get("tex_path") or self.vamz_tex.get(t_kb) or self.vamz_tex.get(k_kb, "")
                    col_b = self.vamz_col.get(t_kb) or self.vamz_col.get(k_kb) or ob["color"]
                    qc_b = QColor(col_b)
                    shader_prog.setUniformValue(loc_col, QVector4D(qc_b.redF(), qc_b.greenF(), qc_b.blueF(), al_b))
                    self._bind_3d_texture(gl, shader_prog, tex_b)
                rx_b = float(ob["w"] * 0.5)
                ry_b = float(ob["h"] * 0.5)
                rz_b = float(ob["d"] * 0.5)
                shader_prog.setUniformValue(loc_pos, QVector3D(float(ob["x"]), float(ob["y"] + ry_b), float(ob["z"])))
                shader_prog.setUniformValue(loc_scl, QVector3D(rx_b, ry_b, rz_b))
                shader_prog.setUniformValue(loc_rot, QVector3D(math.radians(ob.get("rx", 0.0)), math.radians(ob.get("ry", 0.0)), math.radians(ob.get("rz", 0.0))))
                gl.glDrawArrays(0x0004, 0, self._sph_cnt)
                shader_prog.setUniformValue(loc_rot, QVector3D(0.0, 0.0, 0.0))
                if not is_shadow_pass and al_b < 0.995:
                    gl.glDepthMask(True)
                    gl.glDisable(0x0BE2)
        if not is_shadow_pass:
            self._bind_3d_texture(gl, shader_prog, "")
        if loc_ub >= 0: gl.glUniform1f(loc_ub, 0.0)

        for ob in self.objs:
            k = ob["kind"]
            if k == "bis":
                continue
            elif k == "chel":
                ab_fpv = getattr(self, "active_blog", None)
                fpv_active = (not is_shadow_pass and self.follow_chel and getattr(self, "cam_dist", 240.0) < 42.0)
                fpv_with_body = bool(fpv_active and (ab_fpv is None or ab_fpv.get("show_body", True)))
                if fpv_active and not fpv_with_body:
                    continue
                if ob.get("fbx_path") and not is_shadow_pass:
                    fbx_m = _load_fbx_3d_mesh(ob["fbx_path"])
                    if fbx_m is not None and "floats" in fbx_m:
                        import struct as _st_fbx
                        if fbx_m.get("vbo") is None:
                            from PySide6.QtOpenGL import QOpenGLBuffer
                            buf_f = _st_fbx.pack(f"{len(fbx_m['floats'])}f", *fbx_m["floats"])
                            vbo_f = QOpenGLBuffer(QOpenGLBuffer.Type.VertexBuffer)
                            vbo_f.create(); vbo_f.bind(); vbo_f.allocate(buf_f, len(buf_f)); vbo_f.release()
                            fbx_m["vbo"] = vbo_f
                            fbx_m["_byte_len"] = len(buf_f)
                        vbo_f = fbx_m["vbo"]
                        vbo_f.bind()
                        uv_loc = shader_prog.attributeLocation("aUV")
                        loc_uuv = shader_prog.uniformLocation("uUseUV")
                        shader_prog.enableAttributeArray(p_loc); shader_prog.setAttributeBuffer(p_loc, 0x1406, 0, 3, 32)
                        if n_loc >= 0:
                            shader_prog.enableAttributeArray(n_loc); shader_prog.setAttributeBuffer(n_loc, 0x1406, 12, 3, 32)
                        tex_f = ob.get("tex_path") or fbx_m.get("tex_path", "")
                        if uv_loc >= 0 and tex_f and not is_shadow_pass:
                            shader_prog.enableAttributeArray(uv_loc); shader_prog.setAttributeBuffer(uv_loc, 0x1406, 24, 2, 32)
                            if loc_uuv >= 0: gl.glUniform1f(loc_uuv, 1.0)
                            self._bind_3d_texture(gl, shader_prog, tex_f)
                        fbx_anims = ob.get("fbx_anims", {})
                        cur_act_f = "prisel" if ob.get("_crouching") else ("pekjump" if not ob.get("_grounded", True) else ("vpekrid" if ob.get("_backpedal") else ("perdia" if abs(float(ob.get("walk_phase", 0.0)) - float(ob.get("_last_wp", 0.0))) > 1e-4 else "dipma")))
                        ob["_last_wp"] = float(ob.get("walk_phase", 0.0))
                        anim_clip = fbx_anims.get(cur_act_f) or fbx_anims.get("dipma")
                        hip_dy, pitch_f, roll_f = 0.0, 0.0, 0.0
                        loc_ugs = shader_prog.uniformLocation("uUseGpuSkin")
                        if not is_shadow_pass and fbx_m.get("_last_cut_state") != fpv_with_body:
                            fbx_m["_last_cut_state"] = fpv_with_body
                            raw_sk = _apply_fbx_bone_skinning(fbx_m, None, math, cut_head=fpv_with_body)
                            if len(raw_sk) == fbx_m.get("_byte_len", -1):
                                vbo_f.allocate(raw_sk, len(raw_sk))
                        t_an = time.monotonic()
                        b_rots = [(0.0, 0.0, 0.0)] * 7
                        if anim_clip is not None:
                            raw_pose = _eval_fbx_anim_pose(anim_clip, t_an)
                            if ob.get("_blend_act") != cur_act_f:
                                ob["_blend_from"] = ob.get("_last_pose") or raw_pose
                                ob["_blend_act"] = cur_act_f
                                ob["_blend_t0"] = t_an
                            b_alpha = min(1.0, max(0.0, (t_an - ob.get("_blend_t0", t_an)) / 0.16))
                            pose_now = _blend_fbx_poses(ob.get("_blend_from"), raw_pose, b_alpha)
                            ob["_last_pose"] = pose_now
                            b_rots = _compute_real_fbx_bone_rots(anim_clip, pose_now, math)
                            htr = pose_now.get("Hips", {}).get("Lcl Translation")
                            if htr and cur_act_f == "pekjump":
                                hip_dy = max(0.0, min(26.0, (htr[1] - 85.0) * 0.25))
                            else:
                                hip_dy = abs(self.math.sin(b_rots[1][0])) * 3.0
                        if loc_ugs >= 0: gl.glUniform1f(loc_ugs, 0.0)
                        piv_list = fbx_m.get("pivots", [(0.0, 0.5, 0.0)] * 7)
                        for bi_u in range(7):
                            shader_prog.setUniformValue(shader_prog.uniformLocation(f"uBoneRot[{bi_u}]"), QVector3D(*b_rots[bi_u]))
                            shader_prog.setUniformValue(shader_prog.uniformLocation(f"uBonePiv[{bi_u}]"), QVector3D(*piv_list[bi_u]))
                        ob["_cur_hip_dy"] = hip_dy
                        shader_prog.setUniformValue(loc_pos, QVector3D(float(ob["x"]), float(ob["y"]) + hip_dy, float(ob["z"])))
                        shader_prog.setUniformValue(loc_scl, QVector3D(float(ob["h"]), float(ob["h"]), float(ob["h"])))
                        shader_prog.setUniformValue(loc_rot, QVector3D(pitch_f, float(ob.get("_body_yaw", ob.get("yaw", 0.0))), roll_f))
                        if not is_shadow_pass:
                            bc_f = QColor(ob.get("color", "#ffffff"))
                            shader_prog.setUniformValue(loc_col, QVector4D(bc_f.redF(), bc_f.greenF(), bc_f.blueF(), 1.0))
                            gl.glUniform1f(loc_flr, 0.0)
                        gl.glDrawArrays(0x0004, 0, fbx_m["count"])
                        if uv_loc >= 0 and tex_f and not is_shadow_pass:
                            shader_prog.disableAttributeArray(uv_loc)
                            if loc_uuv >= 0: gl.glUniform1f(loc_uuv, 0.0)
                            self._bind_3d_texture(gl, shader_prog, "")
                        vbo_f.release()
                        shader_prog.setUniformValue(loc_rot, QVector3D(0.0, 0.0, 0.0))
                        continue
                cx_m, cy_m, cz_m = ob["x"], ob["y"], ob["z"]
                ct = float(ob.get("_crouch_t", 0.0))
                full_h = ob.get("_base_h", ob["h"])
                h = full_h * (1.0 - 0.32 * ct)
                yaw_m = ob.get("yaw", 0.0)
                cy_r, sy_r = self.math.cos(yaw_m), self.math.sin(yaw_m)
                def rot_xz(lx, lz):
                    return (cx_m + lx * cy_r + lz * sy_r, cz_m - lx * sy_r + lz * cy_r)
                def seg_limb(p_top, p_bot, rad_l, col_l):
                    mx, my, mz = (p_top[0]+p_bot[0])*0.5, (p_top[1]+p_bot[1])*0.5, (p_top[2]+p_bot[2])*0.5
                    draw_sph(p_top[0], p_top[1], p_top[2], rad_l * 1.15, "#52525b", 1.0)
                    draw_sph(mx, my, mz, rad_l * 1.05, col_l, 1.0)
                    draw_sph(p_bot[0], p_bot[1], p_bot[2], rad_l * 1.0, "#27272a", 1.0)

                sw = self.math.sin(ob["walk_phase"]) * (full_h * 0.14) * (1.0 - 0.35 * ct)
                body_col = ob["color"] if ob["color"] not in ("#38bdf8", "#cbd5e1") else "#ffffff"
                accent_col = "#38bdf8"

                hip_spread = full_h * (0.095 + 0.03 * ct)
                for side_s, phase_s in ((-1.0, 1.0), (1.0, -1.0)):
                    hip_x, hip_z = rot_xz(side_s * hip_spread, 0.0)
                    knee_z = sw * phase_s * 0.65 + full_h * 0.12 * ct
                    foot_z = sw * phase_s
                    knee_x, knee_z_w = rot_xz(side_s * hip_spread, knee_z)
                    foot_x, foot_z_w = rot_xz(side_s * hip_spread, foot_z)
                    seg_limb((hip_x, cy_m + h * 0.42, hip_z), (knee_x, cy_m + h * 0.22, knee_z_w), full_h * 0.050, body_col)
                    seg_limb((knee_x, cy_m + h * 0.22, knee_z_w), (foot_x, cy_m + full_h * 0.035, foot_z_w), full_h * 0.044, body_col)
                    draw_sph(foot_x, cy_m + full_h * 0.03, foot_z_w, full_h * 0.048, "#18181b", 1.0)

                draw_sph(cx_m, cy_m + h * 0.44, cz_m, full_h * 0.115, "#27272a", 1.0)
                draw_sph(cx_m, cy_m + h * 0.56, cz_m, full_h * 0.135, body_col, 1.0)
                draw_sph(cx_m, cy_m + h * 0.66, cz_m, full_h * 0.145, body_col, 1.0)
                core_x, core_z = rot_xz(0.0, full_h * 0.125)
                draw_sph(core_x, cy_m + h * 0.63, core_z, full_h * 0.036, accent_col, 1.0)

                for side_s, phase_s in ((-1.0, -1.0), (1.0, 1.0)):
                    sh_x, sh_z = rot_xz(side_s * full_h * 0.18, 0.0)
                    el_x, el_z = rot_xz(side_s * full_h * 0.19, sw * phase_s * 0.55)
                    hd_x, hd_z = rot_xz(side_s * full_h * 0.18, sw * phase_s * 0.95)
                    seg_limb((sh_x, cy_m + h * 0.69, sh_z), (el_x, cy_m + h * 0.53, el_z), full_h * 0.044, body_col)
                    seg_limb((el_x, cy_m + h * 0.53, el_z), (hd_x, cy_m + h * 0.38, hd_z), full_h * 0.038, body_col)

                draw_sph(cx_m, cy_m + h * 0.77, cz_m, full_h * 0.045, "#52525b", 1.0)
                if not fpv_with_body:
                    head_cy = cy_m + h * 0.88
                    head_rad = full_h * 0.115
                    draw_sph(cx_m, head_cy, cz_m, head_rad, body_col, 1.0)
                    vis_x, vis_z = rot_xz(0.0, head_rad * 0.82)
                    draw_sph(vis_x, head_cy + head_rad * 0.08, vis_z, head_rad * 0.48, accent_col, 1.0)

        self._vbo_sph.release()
        shader_prog.disableAttributeArray(p_loc)
        if n_loc >= 0:
            shader_prog.disableAttributeArray(n_loc)

    def initializeGL(self):
        if hasattr(self, "_ue_prog"):
            delattr(self, "_ue_prog")
        self._gl_tex_cache = {}
        gl = self.context().functions()
        gl.glEnable(0x0B71)
        gl.glDepthFunc(0x0201)
        gl.glDepthMask(True)

    def resizeGL(self, w, h):
        gl = self.context().functions()
        dpr = float(self.devicePixelRatioF()) if hasattr(self, "devicePixelRatioF") else 1.0
        gl.glViewport(0, 0, max(1, int(w * dpr)), max(1, int(h * dpr)))

    def paintGL(self):
        from PySide6.QtGui import QMatrix4x4, QVector3D, QVector4D, QCursor
        gl = self.context().functions()
        dpr = float(self.devicePixelRatioF()) if hasattr(self, "devicePixelRatioF") else 1.0
        vw = max(1, int(self.width() * dpr))
        vh = max(1, int(self.height() * dpr))

        gl.glEnable(0x0B71)
        gl.glDepthFunc(0x0201)
        gl.glDepthMask(True)
        gl.glDisable(0x0B44)

        if not hasattr(self, "_ue_prog"):
            self._init_gpu_meshes(gl)

        math = self.math
        fx = -math.sin(self.cam_yaw) * self.math.cos(self.cam_pitch)
        fy = self.math.sin(self.cam_pitch)
        fz = self.math.cos(self.cam_yaw) * self.math.cos(self.cam_pitch)
        if self.follow_chel and self.chel is not None:
            ch = self.chel
            ab = getattr(self, "active_blog", None)
            ox, oy, oz = ab.get("offset", (0.0, 0.0, 0.0)) if ab else (0.0, 0.0, 0.0)
            dist_c = getattr(self, "cam_dist", 240.0)
            rx_c, rz_c = -math.cos(self.cam_yaw), -math.sin(self.cam_yaw)
            fx_c, fz_c = -math.sin(self.cam_yaw), self.math.cos(self.cam_yaw)
            tx = float(ch["x"] + rx_c * ox + fx_c * oz)
            is_fpv = (dist_c < 42.0)
            ty = float(ch["y"] + ch["h"] * (0.84 if is_fpv else 0.72) + oy)
            tz = float(ch["z"] + rz_c * ox + fz_c * oz)
            if is_fpv:
                fpv_fwd = 14.0 if (ab is None or ab.get("show_body", True)) else 6.0
                self.cam_x = tx + fx_c * fpv_fwd
                self.cam_y = max(12.0, ty)
                self.cam_z = tz + fz_c * fpv_fwd
                eye = QVector3D(self.cam_x, self.cam_y, self.cam_z)
                center = QVector3D(self.cam_x + fx * 100.0, self.cam_y + fy * 100.0, self.cam_z + fz * 100.0)
            else:
                ex_raw = tx - fx * dist_c
                ey_raw = max(12.0, ty - fy * dist_c)
                ez_raw = tz - fz * dist_c
                if ab is not None and ab.get("solid", False):
                    ex_raw, ey_raw, ez_raw = self._clip_camera_ray_3d(tx, ty, tz, ex_raw, ey_raw, ez_raw)
                self.cam_x, self.cam_y, self.cam_z = ex_raw, ey_raw, ez_raw
                eye = QVector3D(self.cam_x, self.cam_y, self.cam_z)
                center = QVector3D(tx, ty, tz)
        else:
            tx, ty, tz = float(self.cam_x), float(self.cam_y), float(self.cam_z)
            eye = QVector3D(tx, ty, tz)
            center = QVector3D(tx + fx, ty + fy, tz + fz)

        # ПРОХОД 1: Рендер карты теней Shadow Map 2048x2048 с точки зрения солнца (RTX 3060)
        light_mvp = QMatrix4x4()
        light_mvp.ortho(-2200.0, 2200.0, -2200.0, 2200.0, 50.0, 5500.0)
        raoba_ob = next((o for o in self.objs if o["kind"] == "raoba"), None)
        _fx_s = float(self.chel["x"]) if self.chel else float(self.cam_x)
        _fy_s = float(self.chel["y"]) if self.chel else float(self.cam_y)
        _fz_s = float(self.chel["z"]) if self.chel else float(self.cam_z)
        sun_focus = QVector3D(_fx_s, _fy_s, _fz_s)
        lus_shadow = next((o for o in sorted(self.objs, key=lambda x: float(x.get("brightness", 1.0)), reverse=True) if o["kind"] == "lusjura" and float(o.get("brightness", 1.0)) > 0.05), None)
        if raoba_ob is not None and (float(raoba_ob.get("brightness", 1.0)) > 0.05 or lus_shadow is None):
            s_dx, s_dy, s_dz = float(raoba_ob["x"]), max(40.0, float(raoba_ob["y"])), float(raoba_ob["z"])
            s_len = max(1.0, self.math.hypot(s_dx, s_dy, s_dz))
            sun_dir_v = QVector3D(s_dx / s_len, s_dy / s_len, s_dz / s_len)
            sun_eye = QVector3D(sun_focus.x() + sun_dir_v.x() * 1850.0, sun_focus.y() + sun_dir_v.y() * 1850.0, sun_focus.z() + sun_dir_v.z() * 1850.0)
            qc_sun = QColor(raoba_ob["color"])
            sun_col_v = QVector3D(qc_sun.redF(), qc_sun.greenF(), qc_sun.blueF())
            sun_int_v = float(raoba_ob.get("brightness", 1.0))
        elif lus_shadow is not None:
            s_dx = float(lus_shadow["x"]) - sun_focus.x()
            s_dy = max(180.0, float(lus_shadow["y"]) - sun_focus.y())
            s_dz = float(lus_shadow["z"]) - sun_focus.z()
            s_len = max(1.0, self.math.hypot(s_dx, s_dy, s_dz))
            sun_dir_v = QVector3D(s_dx / s_len, s_dy / s_len, s_dz / s_len)
            sun_eye = QVector3D(sun_focus.x() + sun_dir_v.x() * 1850.0, sun_focus.y() + sun_dir_v.y() * 1850.0, sun_focus.z() + sun_dir_v.z() * 1850.0)
            qc_sun = QColor(lus_shadow["color"])
            sun_col_v = QVector3D(qc_sun.redF(), qc_sun.greenF(), qc_sun.blueF())
            sun_int_v = float(raoba_ob.get("brightness", 0.0)) if raoba_ob is not None else 0.0
        else:
            sun_dir_v = QVector3D(0.52, 0.78, -0.35).normalized()
            sun_eye = QVector3D(sun_focus.x() + 520.0, sun_focus.y() + 780.0, sun_focus.z() - 350.0)
            sun_col_v = QVector3D(1.0, 0.99, 0.96)
            sun_int_v = 1.0
        light_mvp.lookAt(sun_eye, sun_focus, QVector3D(0.0, 1.0, 0.0))

        self._shadow_fbo.bind()
        gl.glViewport(0, 0, 1024, 1024)
        gl.glDepthMask(True)
        gl.glClearColor(1.0, 1.0, 1.0, 1.0)
        gl.glClearDepthf(1.0)
        gl.glClear(0x00004000 | 0x00000100)
        gl.glDisable(0x0BE2)
        d_prog = self._depth_prog
        d_prog.bind()
        d_prog.setUniformValue(d_prog.uniformLocation("uLightMVP"), light_mvp)
        self._render_scene_geometry(gl, d_prog, True)
        d_prog.release()
        self._shadow_fbo.release()

        # ПРОХОД 2: Основной рендер сцены с наложением мягких PCF-теней
        self.makeCurrent()
        gl.glViewport(0, 0, vw, vh)
        gl.glEnable(0x809D)
        gl.glEnable(0x0BE2)
        gl.glBlendFunc(0x0302, 0x0303)
        bg = QColor(self.bg_color)
        gl.glClearColor(bg.redF(), bg.greenF(), bg.blueF(), 1.0)
        gl.glClearDepthf(1.0)
        gl.glClear(0x00004000 | 0x00000100)

        mvp = QMatrix4x4()
        aspect = float(max(1, self.width())) / float(max(1, self.height()))
        mvp.perspective(65.0, aspect, 3.5, 6000.0)
        mvp.lookAt(eye, center, QVector3D(0.0, 1.0, 0.0))
        self._last_mvp = mvp
        prog = self._ue_prog
        prog.bind()
        prog.setUniformValue(prog.uniformLocation("uMVP"), mvp)
        prog.setUniformValue(prog.uniformLocation("uLightMVP"), light_mvp)
        prog.setUniformValue(prog.uniformLocation("uCamPos"), eye)
        prog.setUniformValue(prog.uniformLocation("uSunDir"), sun_dir_v)
        prog.setUniformValue(prog.uniformLocation("uSunColor"), sun_col_v)
        gl.glUniform1f(prog.uniformLocation("uSunIntensity"), float(sun_int_v))
        lus_list = [o for o in self.objs if o["kind"] == "lusjura"][:16]
        gl.glUniform1i(prog.uniformLocation("uLightCount"), len(lus_list))
        for li_i, lo in enumerate(lus_list):
            rad_l = float(lo.get("light_radius", max(float(lo["w"]), float(lo["h"]), float(lo["d"]))))
            qc_l = QColor(lo["color"])
            prog.setUniformValue(prog.uniformLocation(f"uLightPosRad[{li_i}]"), QVector4D(float(lo["x"]), float(lo["y"]), float(lo["z"]), rad_l))
            prog.setUniformValue(prog.uniformLocation(f"uLightColInt[{li_i}]"), QVector4D(qc_l.redF(), qc_l.greenF(), qc_l.blueF(), float(lo.get("brightness", 1.0))))

        gl.glActiveTexture(0x84C0)  # GL_TEXTURE0
        gl.glBindTexture(0x0DE1, self._shadow_fbo.texture())
        gl.glTexParameteri(0x0DE1, 0x2801, 0x2601)  # GL_LINEAR
        gl.glTexParameteri(0x0DE1, 0x2800, 0x2601)  # GL_LINEAR
        gl.glTexParameteri(0x0DE1, 0x2802, 0x812F)  # GL_CLAMP_TO_EDGE
        gl.glTexParameteri(0x0DE1, 0x2803, 0x812F)  # GL_CLAMP_TO_EDGE
        gl.glUniform1i(prog.uniformLocation("uShadowMap"), 0)

        # Сетка пола
        p_loc = prog.attributeLocation("aPos")
        n_loc = prog.attributeLocation("aNorm")
        self._vbo_grd.bind()
        prog.enableAttributeArray(p_loc); prog.setAttributeBuffer(p_loc, 0x1406, 0, 3, 24)
        prog.enableAttributeArray(n_loc); prog.setAttributeBuffer(n_loc, 0x1406, 12, 3, 24)
        prog.setUniformValue(prog.uniformLocation("uObjPos"), QVector3D(0.0, 0.0, 0.0))
        prog.setUniformValue(prog.uniformLocation("uObjScale"), QVector3D(1.0, 1.0, 1.0))
        prog.setUniformValue(prog.uniformLocation("uObjRot"), QVector3D(0.0, 0.0, 0.0))
        prog.setUniformValue(prog.uniformLocation("uColor"), QVector4D(1.0, 1.0, 1.0, 0.16))
        gl.glUniform1f(prog.uniformLocation("uIsFloor"), 0.0)
        gl.glActiveTexture(0x84C1)
        gl.glBindTexture(0x0DE1, 0)
        gl.glActiveTexture(0x84C0)
        gl.glUniform1f(prog.uniformLocation("uUseTex"), 0.0)
        gl.glDrawArrays(0x0001, 0, self._grd_cnt)
        prog.disableAttributeArray(p_loc); prog.disableAttributeArray(n_loc)
        self._vbo_grd.release()

        gl.glDisable(0x0BE2)
        self._cur_bound_tex = None
        self._render_scene_geometry(gl, prog, False)
        gl.glEnable(0x0BE2)

        gl.glBindTexture(0x0DE1, 0)
        prog.release()
        gl.glDisable(0x0B71)

        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)
        if raoba_ob is not None and float(raoba_ob.get("brightness", 1.0)) > 0.01:
            from PySide6.QtGui import QRadialGradient
            _sx_chk = eye.x() + sun_dir_v.x() * 3200.0
            _sy_chk = eye.y() + sun_dir_v.y() * 3200.0
            _sz_chk = eye.z() + sun_dir_v.z() * 3200.0
            _cx_hit, _cy_hit, _cz_hit = self._clip_camera_ray_3d(eye.x(), eye.y(), eye.z(), _sx_chk, _sy_chk, _sz_chk)
            _sun_blocked = (self.math.hypot(_cx_hit - _sx_chk, _cy_hit - _sy_chk, _cz_hit - _sz_chk) > 25.0)
            sun_far = QVector4D(_sx_chk, _sy_chk, _sz_chk, 1.0)
            v_sun = mvp.map(sun_far) if not _sun_blocked else QVector4D(0.0, 0.0, 0.0, -1.0)
            if v_sun.w() > 0.01:
                sx_sun = (v_sun.x() / v_sun.w() * 0.5 + 0.5) * self.width()
                sy_sun = (0.5 - v_sun.y() / v_sun.w() * 0.5) * self.height()
                br_s = min(2.0, float(raoba_ob.get("brightness", 1.0)))
                rad_px = max(90.0, float(raoba_ob.get("w", 85.0)) * 2.6)
                qc_sun_glow = QColor(raoba_ob.get("color") or "#ffe8a3")
                # Смешиваем цвет с тёплым солнечным оттенком, чтобы выглядело как мягкое естественное сияние
                r_g = min(255, int(qc_sun_glow.red() * 0.75 + 64))
                g_g = min(255, int(qc_sun_glow.green() * 0.75 + 56))
                b_g = min(255, int(qc_sun_glow.blue() * 0.70 + 36))
                grad = QRadialGradient(QPointF(sx_sun, sy_sun), rad_px)
                grad.setColorAt(0.0, QColor(255, 250, 230, int(min(135, 75 * br_s))))
                grad.setColorAt(0.28, QColor(r_g, g_g, b_g, int(min(90, 48 * br_s))))
                grad.setColorAt(0.65, QColor(r_g, g_g, b_g, int(min(36, 18 * br_s))))
                grad.setColorAt(1.0, QColor(r_g, g_g, b_g, 0))
                p.setPen(Qt.NoPen)
                p.setBrush(grad)
                p.drawEllipse(QPointF(sx_sun, sy_sun), rad_px, rad_px * 0.88)
        p.setPen(QPen(QColor("#ffffff"), 1.2))
        mode_s = "КАМЕРА: СВОБОДНЫЙ ПОЛЁТ (WASD + Space/Shift)" if not self.follow_chel else ("КАМЕРА: 1-Е ЛИЦО (Колёсико назад — 3-е лицо | F2 — полёт)" if getattr(self, "cam_dist", 240.0) < 42.0 else "КАМЕРА: 3-Е ЛИЦО ЗА CHEL (Колёсико вперёд — 1-е лицо | F2 — полёт)")
        cur_s = "Мышь: обзор 360° [F1 — показать курсор]" if self.cursor_locked else "Курсор свободен [F1 — вернуться в обзор]"
        sel_lbl = f"  |  ВЫБРАН: {self.selected_3d_obj['tag']}" if getattr(self, "selected_3d_obj", None) in self.objs else ""
        p.drawText(14, 24, f"PEKAP 3D GPU (PedmirGitik)  |  S={self.chel.get('push_s', 20.0) if self.chel else 20.0:g}  |  XYZ: [{int(self.cam_x)} {int(self.cam_y)} {int(self.cam_z)}]  |  {mode_s}  |  {cur_s}{sel_lbl}")

        if not self.cursor_locked:
            from PySide6.QtGui import QVector4D
            def _proj_lgt(wx, wy, wz):
                v4 = mvp.map(QVector4D(wx, wy, wz, 1.0))
                if v4.w() <= 0.01: return None
                return QPointF((v4.x() / v4.w() * 0.5 + 0.5) * self.width(), (0.5 - v4.y() / v4.w() * 0.5) * self.height())
            for lo_g in self.objs:
                if lo_g["kind"] in ("lusjura", "raoba"):
                    p_c = _proj_lgt(float(lo_g["x"]), float(lo_g["y"]), float(lo_g["z"]))
                    if p_c is not None:
                        lc_q = QColor(lo_g.get("color") or "#ffdd88")
                        br_pct = int(round(float(lo_g.get("brightness", 1.0)) * 100.0))
                        rad_w = float(lo_g.get("light_radius", 400.0))
                        # Проецируем край радиуса света на экран
                        p_edge = _proj_lgt(float(lo_g["x"]) + rad_w, float(lo_g["y"]), float(lo_g["z"]))
                        if p_edge is not None:
                            r_px = max(18.0, min(650.0, self.math.hypot(p_edge.x() - p_c.x(), p_edge.y() - p_c.y())))
                            p.setPen(QPen(QColor(lc_q.red(), lc_q.green(), lc_q.blue(), 130), 1.4, Qt.DashLine))
                            p.setBrush(Qt.NoBrush)
                            p.drawEllipse(p_c, r_px, r_px)
                        # Рисуем значок лампы/солнца в центре
                        p.setPen(QPen(QColor("#ffffff"), 2.0))
                        p.setBrush(QColor(lc_q.red(), lc_q.green(), lc_q.blue(), 220))
                        p.drawEllipse(p_c, 9.0, 9.0)
                        for ang_r in range(0, 360, 45):
                            ar = math.radians(ang_r)
                            p.drawLine(QPointF(p_c.x() + self.math.cos(ar)*12.0, p_c.y() + self.math.sin(ar)*12.0),
                                       QPointF(p_c.x() + self.math.cos(ar)*18.0, p_c.y() + self.math.sin(ar)*18.0))
                        lbl_l = f"{lo_g['tag']} ({br_pct}% | R={int(rad_w)})"
                        p.setPen(QPen(QColor("#ffffff"), 1.2))
                        p.drawText(int(p_c.x()) + 14, int(p_c.y()) + 4, lbl_l)

        if not self.cursor_locked:
            mp_f = QPointF(self.mapFromGlobal(QCursor.pos()))
            w_s, h_s = float(max(1, self.width())), float(max(1, self.height()))
            ndc_x = (2.0 * mp_f.x() / w_s) - 1.0
            ndc_y = 1.0 - (2.0 * mp_f.y() / h_s)
            inv_mvp, ok_inv = mvp.inverted()
            hit_xyz = None
            hit_tag = ""
            self._hovered_3d_obj = None
            if ok_inv:
                p_near = inv_mvp.map(QVector4D(ndc_x, ndc_y, -1.0, 1.0))
                p_far = inv_mvp.map(QVector4D(ndc_x, ndc_y, 1.0, 1.0))
                if abs(p_near.w()) > 1e-6 and abs(p_far.w()) > 1e-6:
                    ro = (p_near.x() / p_near.w(), p_near.y() / p_near.w(), p_near.z() / p_near.w())
                    rf = (p_far.x() / p_far.w(), p_far.y() / p_far.w(), p_far.z() / p_far.w())
                    rd_x, rd_y, rd_z = rf[0] - ro[0], rf[1] - ro[1], rf[2] - ro[2]
                    rd_l = self.math.hypot(rd_x, rd_y, rd_z) or 1.0
                    rd = (rd_x / rd_l, rd_y / rd_l, rd_z / rd_l)
                    best_t = 1e9
                    self._hovered_3d_obj = None
                    for ob_r in self.objs:
                        if ob_r.get("invisible", False): continue
                        pw_r, ph_r, pd_r = ob_r["w"] * 0.5, ob_r["h"] * 0.5, ob_r["d"] * 0.5
                        pcx_r, pcy_r, pcz_r = ob_r["x"], ob_r["y"] + ph_r, ob_r["z"]
                        rrx = math.radians(float(ob_r.get("rx", 0.0)))
                        rry = math.radians(float(ob_r.get("ry", 0.0)))
                        rrz = math.radians(float(ob_r.get("rz", 0.0)))
                        def _inv_r_ray(vx, vy, vz):
                            cz, sz = self.math.cos(-rrz), self.math.sin(-rrz)
                            vx, vy = vx * cz - vy * sz, vx * sz + vy * cz
                            cy, sy = self.math.cos(-rry), self.math.sin(-rry)
                            vx, vz = vx * cy + vz * sy, -vx * sy + vz * cy
                            cx, sx = self.math.cos(-rrx), self.math.sin(-rrx)
                            vy, vz = vy * cx - vz * sx, vy * sx + vz * cx
                            return (vx, vy, vz)
                        ro_l = _inv_r_ray(ro[0] - pcx_r, ro[1] - pcy_r, ro[2] - pcz_r)
                        rd_l = _inv_r_ray(rd[0], rd[1], rd[2])
                        bmin = (-pw_r, -ph_r, -pd_r)
                        bmax = (pw_r, ph_r, pd_r)
                        tmin, tmax = 0.0, 1e9
                        ok_box = True
                        for ax_i in range(3):
                            if abs(rd_l[ax_i]) < 1e-6:
                                if ro_l[ax_i] < bmin[ax_i] or ro_l[ax_i] > bmax[ax_i]:
                                    ok_box = False; break
                            else:
                                t1 = (bmin[ax_i] - ro_l[ax_i]) / rd_l[ax_i]
                                t2 = (bmax[ax_i] - ro_l[ax_i]) / rd_l[ax_i]
                                if t1 > t2: t1, t2 = t2, t1
                                tmin = max(tmin, t1)
                                tmax = min(tmax, t2)
                                if tmin > tmax:
                                    ok_box = False; break
                        if ok_box and 1.0 < tmin < best_t:
                            best_t = tmin
                            self._hovered_3d_obj = ob_r
                            hit_xyz = (ro[0] + rd[0] * tmin, ro[1] + rd[1] * tmin, ro[2] + rd[2] * tmin)
                            hit_tag = ob_r.get("tag", ""); self._hovered_3d_obj = ob_r; self._last_hit_tag = hit_tag; self._hovered_3d_obj = ob_r
                    if hit_xyz is None and abs(rd[1]) > 1e-5:
                        t_g = -ro[1] / rd[1]
                        if t_g > 1.0:
                            hit_xyz = (ro[0] + rd[0] * t_g, 0.0, ro[2] + rd[2] * t_g)
                            hit_tag = "Пол Y=0"
            self._last_hit_tag = hit_tag
            self._last_hit_xyz = hit_xyz
            if hit_xyz is not None:
                lbl_3d = f"[ip {int(round(hit_xyz[0]))} | an {int(round(hit_xyz[2]))} | K {int(round(hit_xyz[1]))}]"
                if hit_tag:
                    lbl_3d += f"  ({hit_tag})"
                f_3d = p.font()
                f_3d.setPointSize(11)
                f_3d.setBold(True)
                p.setFont(f_3d)
                fm_3 = p.fontMetrics()
                bw_3 = fm_3.horizontalAdvance(lbl_3d) + 14
                bh_3 = fm_3.height() + 6
                bx_3 = min(self.width() - bw_3 - 8, max(8, int(mp_f.x()) + 16))
                by_3 = max(34, min(self.height() - bh_3 - 8, int(mp_f.y()) - bh_3 - 6))
                p.setPen(QPen(QColor("#ffffff"), 1.5))
                p.setBrush(QColor(8, 8, 8, 235))
                p.drawRoundedRect(bx_3, by_3, bw_3, bh_3, 4, 4)
                p.drawText(bx_3 + 7, by_3 + fm_3.ascent() + 3, lbl_3d)

        sel_o = getattr(self, "selected_3d_obj", None)
        if sel_o is not None and sel_o in self.objs:
            from PySide6.QtGui import QVector4D
            ox_c = float(sel_o["x"])
            oy_c = float(sel_o["y"] + sel_o["h"] * 0.5)
            oz_c = float(sel_o["z"])
            axis_len = max(95.0, max(sel_o["w"], sel_o["h"], sel_o["d"]) * 0.85 + 55.0)
            def proj_3d(wx, wy, wz):
                v4 = mvp.map(QVector4D(wx, wy, wz, 1.0))
                if v4.w() <= 0.001: return None
                sx_p = (v4.x() / v4.w() * 0.5 + 0.5) * self.width()
                sy_p = (0.5 - v4.y() / v4.w() * 0.5) * self.height()
                return QPointF(sx_p, sy_p)
            p0 = proj_3d(ox_c, oy_c, oz_c)
            if p0 is not None:
                hx_b, hy_b, hz_b = sel_o["w"] * 0.5, sel_o["h"] * 0.5, sel_o["d"] * 0.5
                bx0, by0, bz0 = sel_o["x"], sel_o["y"] + hy_b, sel_o["z"]
                srx = math.radians(float(sel_o.get("rx", 0.0)))
                sry = math.radians(float(sel_o.get("ry", 0.0)))
                srz = math.radians(float(sel_o.get("rz", 0.0)))
                def _rot_pt_sel(lx, ly, lz):
                    cx, sx = self.math.cos(srx), self.math.sin(srx)
                    ly, lz = ly * cx - lz * sx, ly * sx + lz * cx
                    cy, sy = self.math.cos(sry), self.math.sin(sry)
                    lx, lz = lx * cy + lz * sy, -lx * sy + lz * cy
                    cz, sz = self.math.cos(srz), self.math.sin(srz)
                    lx, ly = lx * cz - ly * sz, lx * sz + ly * cz
                    return (bx0 + lx, by0 + ly, bz0 + lz)
                corners_w = [
                    _rot_pt_sel(-hx_b, -hy_b, -hz_b), _rot_pt_sel(hx_b, -hy_b, -hz_b),
                    _rot_pt_sel(hx_b, -hy_b, hz_b), _rot_pt_sel(-hx_b, -hy_b, hz_b),
                    _rot_pt_sel(-hx_b, hy_b, -hz_b), _rot_pt_sel(hx_b, hy_b, -hz_b),
                    _rot_pt_sel(hx_b, hy_b, hz_b), _rot_pt_sel(-hx_b, hy_b, hz_b),
                ]
                pts_2d = [proj_3d(*cw) for cw in corners_w]
                edges_b = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
                p.setPen(QPen(QColor("#facc15"), 2.2, Qt.SolidLine))
                for e0, e1 in edges_b:
                    if pts_2d[e0] is not None and pts_2d[e1] is not None:
                        p.drawLine(pts_2d[e0], pts_2d[e1])

                axes_spec = [
                    ((ox_c + axis_len, oy_c, oz_c), (ox_c - axis_len * 0.45, oy_c, oz_c), "#ef4444", f"ip: {int(round(sel_o['x']))}"),
                    ((ox_c, oy_c + axis_len, oz_c), (ox_c, oy_c - axis_len * 0.45, oz_c), "#22c55e", f"K: {int(round(sel_o['y']))}"),
                    ((ox_c, oy_c, oz_c + axis_len), (ox_c, oy_c, oz_c - axis_len * 0.45), "#38bdf8", f"an: {int(round(sel_o['z']))}"),
                ]
                f_ax = p.font()
                f_ax.setPointSize(10)
                f_ax.setBold(True)
                p.setFont(f_ax)
                for p_pos_w, p_neg_w, col_ax, lbl_ax in axes_spec:
                    p_pos = proj_3d(*p_pos_w)
                    p_neg = proj_3d(*p_neg_w)
                    if p_neg is not None:
                        p.setPen(QPen(QColor(col_ax), 1.4, Qt.DashLine))
                        p.drawLine(p0, p_neg)
                    if p_pos is not None:
                        p.setPen(QPen(QColor(col_ax), 2.8, Qt.SolidLine))
                        p.drawLine(p0, p_pos)
                        p.setBrush(QColor(col_ax))
                        p.drawEllipse(p_pos, 4.0, 4.0)
                        p.setBrush(QColor(10, 10, 10, 220))
                        p.setPen(QPen(QColor(col_ax), 1.2))
                        fm_a = p.fontMetrics()
                        tw_a = fm_a.horizontalAdvance(lbl_ax) + 10
                        th_a = fm_a.height() + 4
                        rx_a = int(p_pos.x()) + 7
                        ry_a = int(p_pos.y()) - th_a // 2
                        p.drawRoundedRect(rx_a, ry_a, tw_a, th_a, 3, 3)
                        p.drawText(rx_a + 5, ry_a + fm_a.ascent() + 2, lbl_ax)
                p.setBrush(QColor("#ffffff"))
                p.setPen(QPen(QColor("#000000"), 1.5))
                p.drawEllipse(p0, 4.5, 4.5)

        for hb_it in getattr(self, "hud_buttons", []):
            bx_h, by_h = float(hb_it["x"]), float(self.height() - hb_it["y"] - hb_it["h"])
            bw_h, bh_h = float(hb_it["w"]), float(hb_it["h"])
            r_btn = QRectF(bx_h, by_h, bw_h, bh_h)
            p.setPen(QPen(QColor("#ffffff"), 2.0))
            p.setBrush(QColor(hb_it["bg"]))
            p.drawRoundedRect(r_btn, 8, 8)
            p.setPen(QColor(hb_it["fg"]))
            f_kb = p.font()
            f_kb.setPointSize(11)
            f_kb.setBold(True)
            p.setFont(f_kb)
            p.drawText(r_btn, Qt.AlignCenter, f"[E] {hb_it['text']}")
        now_hp = time.monotonic()
        self.hud_prints = [h for h in self.hud_prints if isinstance(h, dict) and now_hp < h.get("until", now_hp + 1.0)]
        for hp_it in self.hud_prints:
            f_hp = p.font()
            f_hp.setPointSizeF(12.0 * float(hp_it.get("scale", 1.0)))
            f_hp.setBold(True)
            p.setFont(f_hp)
            w_win, h_win = max(300, self.width()), max(200, self.height())
            fm_h = p.fontMetrics()
            txt_s = str(hp_it.get("text", ""))
            txt_w_px = fm_h.horizontalAdvance(txt_s) + 16
            req_x = int(float(hp_it.get("x", 40)))
            if txt_w_px > w_win - req_x - 24:
                rx_h = max(24, (w_win - min(txt_w_px, w_win - 48)) // 2)
            else:
                rx_h = max(24, req_x)
            max_tw = max(260, w_win - rx_h - 24)
            need_h = fm_h.boundingRect(0, 0, max_tw, 2000, Qt.TextWordWrap, txt_s).height() + 12
            raw_y = int(h_win - float(hp_it.get("y", 100)))
            ry_h = max(24, min(raw_y, h_win - need_h - 16))
            p.setPen(QPen(QColor("#000000"), 2.0))
            p.drawText(rx_h + 1, ry_h + 1, max_tw, need_h + 20, Qt.TextWordWrap, txt_s)
            p.setPen(QPen(QColor(hp_it.get("color", "#f8fafc")), 1.5))
            p.drawText(rx_h, ry_h, max_tw, need_h + 20, Qt.TextWordWrap, txt_s)
        if getattr(self, "_vijma_pick_mode", False) and getattr(self, "_vijma_origin", None) is not None:
            from PySide6.QtGui import QVector4D
            vx0, vy0, vz0 = self._vijma_origin
            v4_o = mvp.map(QVector4D(vx0, vy0, vz0, 1.0))
            if v4_o.w() > 0.01:
                cx_o = (v4_o.x() / v4_o.w() * 0.5 + 0.5) * self.width()
                cy_o = (0.5 - v4_o.y() / v4_o.w() * 0.5) * self.height()
                p.setPen(QPen(QColor("#ef4444"), 2.4))
                p.setBrush(Qt.NoBrush)
                p.drawEllipse(QPointF(cx_o, cy_o), 14.0, 14.0)
                p.setPen(QPen(QColor("#ffffff"), 1.6, Qt.DashLine))
                p.drawLine(QPointF(cx_o - 22, cy_o), QPointF(cx_o + 22, cy_o))
                p.drawLine(QPointF(cx_o, cy_o - 22), QPointF(cx_o, cy_o + 22))
                p.drawText(int(cx_o) + 18, int(cy_o) - 8, f"ТОЧКА 0 (VIJMA): [ip {int(round(vx0))} an {int(round(vz0))} K {int(round(vy0))}]")
        if getattr(self, "cam_dist", 240.0) < 42.0 and self.chel is not None:
            cx_sc, cy_sc = self.width() // 2, self.height() // 2
            aimed_btn = False
            for ev_ch, _ in getattr(self, "event_hooks", []):
                m_ch = re.search(r"prepek\([^)]+\)\s*~>\s*(\S+)(?:\s+M([0-9.]+)[CСcс])?", ev_ch, re.I)
                if m_ch:
                    t_ch = m_ch.group(1).strip().lower()
                    d_ch = float(m_ch.group(2)) if m_ch.group(2) else 140.0
                    hit_ch = self._raycast_aim_3d(d_ch, t_ch)
                    if hit_ch is not None and (hit_ch["tag"].lower() == t_ch or hit_ch["kind"].lower() == t_ch):
                        aimed_btn = True
                        break
            if aimed_btn:
                p.setPen(QPen(QColor("#22c55e"), 2))
                p.setBrush(QColor("#22c55e"))
                p.drawEllipse(cx_sc - 4, cy_sc - 4, 8, 8)
            else:
                p.setPen(QPen(QColor(255, 255, 255, 190), 2))
                p.setBrush(QColor(255, 255, 255, 190))
                p.drawEllipse(cx_sc - 2, cy_sc - 2, 4, 4)
        p.end()

import base64 as _b64_mod
from PySide6.QtWidgets import QPlainTextEdit, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QApplication
ACTUAL_RULES = _b64_mod.b64decode('UGVkbWlyIHt3fSB7aH0gPSDRgdC+0LfQtNCw0YLRjCDQvtC60L3QviDRiNC40YDQuNC90L7QuSB7d30g0Lgg0LLRi9GB0L7RgtC+0Lkge2h9ClBlZCBjaGVsID0g0YHQvtC30LTQsNGC0Ywg0LjQs9GA0L7QutCwINCyIFsxNTAgMF0KUGVkIGNoZWwgW3t4fSB7eX1dID0g0YHQvtC30LTQsNGC0Ywg0LjQs9GA0L7QutCwINCyIFt7eH0ge3l9XQpQZWQgQ2hlbCB7bn0gPSDRgdC+0LfQtNCw0YLRjCB7bn0g0LjQs9GA0L7QutC+0LIKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dID0g0YHQvtC30LTQsNGC0Ywg0L/QvtC70L7RgdC60YMg0LfQtNC+0YDQvtCy0YzRjyDRgSB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINCyINC60L7QvtGA0LTQuNC90LDRgtCw0YUgW3t4fSB7eX1dClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnLiAqKtCS0L7Qt9Cy0YDQsNGCINC+0LHRi9GH0L3Ri9GFINGB0L/RgNCw0LnRgtC+0LIg0L/QvtGB0LvQtSAxLdCz0L4g0YPQtNCw0YDQsCDQv9C+0LTQsNGH0LggKNC/0YDQvtGB0YLQviDQv9C+INGD0YHQu9C+0LLQuNGOINC90LDQttCw0YLQuNGPIGBGYCAvIGBEcmFrYCwg0LrQvtCz0LTQsCDRgyDQvdC10LPQviDRgdGC0L7QuNGCINC/0L7QtNCw0YfQsCBgcmVhbF9zZXJ2ZV8xLnBuZ2ApOioqYGBgcGVrYXAgcHNrYSAtQ2hlbCBEcmFrIGtyaXBlayAiRDpcUEVLQVBcUEVLQVBfUmVhbF9DaGVsXHJlYWxfc2VydmVfMS5wbmciLSB0b3AgdG9wIENoZWwgRGlwbWEga3JpcGVrICJEOlxQRUtBKGJpcy8xIFs1ODAgMjkwXSBpcCAxNSBhbiAxNSAoMC41NSkpIGRpcGF1dCAoMC41KSBEaXAgSGFtYWwgKGJpcy8xIFs2NTAgMzczXSBpcCAxMCBhbiAxMCAoMC41NSkpIGRpcGF1dCAoMC41KSBiaXMvMSBQYXNsb3AgezN9IGRpcGF1dCAoMC41KSBEaXAgSGFtYWwgKGJpcy8xIFtpcCAyMDBdIGlwIDEwIGFuIDEwICgxKSkKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCBDaGVsSFAgPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IENoZWxIcCDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QID0g0YHQvtC30LTQsNGC0Ywg0L/QvtC70L7RgdC60YMg0LfQtNC+0YDQvtCy0YzRjyDRgSB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINCyINC60L7QvtGA0LTQuNC90LDRgtCw0YUgWzI1MCAxNTBdCkRpcCBDaGVsSFAgSHtocH1QID0g0LjQt9C80LXQvdC40YLRjCDQv9C+0LvQvtGB0LrRgyDQt9C00L7RgNC+0LLRjNGPINC90LAge2hwfSDQtdC00LjQvdC40YYKUGlkIHtuYW1lfSA9INGD0LTQsNC70LjRgtGMINC+0LHRitC10LrRgiB7bmFtZX0KcHJpbnQge3RleHR9ID0g0LLRi9Cy0LXRgdGC0Lgg0L3QsCDRjdC60YDQsNC9IHt0ZXh0fQpQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApwZWtudXR5ID0g0JTQtdC50YHRgtCy0LjQtTog0JLQvtGB0L/RgNC+0LjQt9Cy0LXRgdGC0Lgg0LfQstGD0LogKFNvdW5kKQpnbmF0eSA9INCU0LXQudGB0YLQstC40LU6INCU0LLQuNCz0LDRgtGMINC+0LHRitC10LrRgiAoTW92ZSkKcGlkID0g0JTQtdC50YHRgtCy0LjQtTog0KPQtNCw0LvQuNGC0Ywg0L7QsdGK0LXQutGCIChEZXN0cm95KQpwcmludCA9INCS0YvQstC10YHRgtC4INGC0LXQutGB0YIg0LIg0LrQvtC90YHQvtC70YwgKFByaW50KQpwZWtqdW1wID0g0JTQtdC50YHRgtCy0LjQtTog0J/RgNGL0LbQvtC6IC8g0JjQvNC/0YPQu9GM0YEgKEp1bXApCnBlZG1pciA9INCc0LjRgDog0KHQvtC30LTQsNGC0Ywg0LjQs9GA0L7QstC+0LUg0L7QutC90L4gKENyZWF0ZSBXaW5kb3cpCmNlaGNoYSA9INCf0YDQtdC00LzQtdGCOiDQr9Cx0LvQvtC60L4gKEFwcGxlKQpidWxpcGFjY2h1YSA9INCf0YDQtdC00LzQtdGCOiDQkdCw0L3QsNC9IChCYW5hbmEpCnR1cGVkID0g0J/RgNC10LTQvNC10YI6INCS0LjRiNC90Y8gKENoZXJyeSkKcGVrc3RhbmQgPSDQntCx0YrQtdC60YI6INCf0LvQsNGC0YTQvtGA0LzQsCAoUGxhdGZvcm0pCnBlZHZlcmEgPSDQn9GA0LXQtNC80LXRgjog0JPRgNGD0YjQsCAoUGVhcikKcGVkcmFkID0g0J/RgNC10LTQvNC10YI6INCS0LjQvdC+0LPRgNCw0LQgKEdyYXBlKQpnbGlta2EgPSDQn9GA0LXQtNC80LXRgjog0J/QtdGA0YHQuNC6IChQZWFjaCkKcG9uZWx0aWJ5YSA9INCf0YDQtdC00LzQtdGCOiDQk9C+0LvRg9Cx0LjQutCwIChCbHVlYmVycnkpCmxla3JvbCA9INCf0YDQtdC00LzQtdGCOiDQnNCw0L3Qs9C+IChNYW5nbykKRGInbCA9INCf0YDQtdC00LzQtdGCOiDQkNC/0LXQu9GM0YHQuNC9IChPcmFuZ2UpCmR1cmFrID0g0J/RgNC10LTQvNC10YI6INCa0L7QutC+0YEgKENvY29udXQpCmNoZWwgPSDQn9C10YDRgdC+0L3QsNC2OiDQmNCz0YDQvtC6IC8g0KHRgtC40LrQvNC10L0gKFBsYXllcikKdHVzYSA9INCi0YDRj9GB0LrQsCDQutCw0LzQtdGA0Ysg0LjQu9C4INC+0YLQtNC10LvRjNC90L7Qs9C+INC+0LHRitC10LrRgtCwL9GC0LXQutGB0YLQsCAoU2hha2UpCmxvZmEgPSDQmNCz0YDQsDog0J/RgNC40LHQsNCy0LjRgtGMINC+0YfQutC4IC8g0LfQtNC+0YDQvtCy0YzQtSAoQWRkIFN0YXQpClNla3NoYSA9INCU0LXQudGB0YLQstC40LU6INCW0LTQsNGC0YwgTiDRgdC10LrRg9C90LQgKFdhaXQpClBlZCA9INCU0LXQudGB0YLQstC40LU6INCh0L7Qt9C00LDRgtGMINC+0LHRitC10LrRgiAoU3Bhd24pCkRpcGF1dCA9INCU0LXQudGB0YLQstC40LU6INCf0LDRg9C30LAg0LIg0YbQtdC/0L7Rh9C60LUgKENoYWluIFBhdXNlKQpDaGVsSFAgPSDQmNC90YLQtdGA0YTQtdC50YE6INCf0L7Qu9C+0YHQutCwINC30LTQvtGA0L7QstGM0Y8gKEhQIEJhcikKQm9ta2wgPSDQodC60L7RgNC+0YHRgtGMINC00LLQuNC20LXQvdC40Y8gLyDRgtC10LzQvyAoU3BlZWQpClBla3RpayA9INCh0L7QsdGL0YLQuNC1OiDQn9GA0Lgg0L3QsNC20LDRgtC40Lgg0LrQu9Cw0LLQuNGI0LggKE9uIEtleSkKcHNrYSA9INCj0YHQu9C+0LLQuNC1OiDQldCh0JvQmCAoSWYpCnRvcHRvcCA9INCj0YHQu9C+0LLQuNC1OiDQotCeIChUaGVuKQp6b2dsID0g0KTQuNC30LjQutCwOiDQmtC+0LvQu9C40LfQuNGPINC/0YDQtdC00LzQtdGC0LAgKENvbGxpc2lvbikKbmV6b2dsID0g0KTQuNC30LjQutCwOiDQo9Cx0YDQsNGC0Ywg0LrQvtC70LvQuNC30LjRjiAoVW5jb2xsaWRlKQptdGEgPSDQnNC40YA6INCb0LjQvNC40YIg0L7QsdGK0LXQutGC0L7QsiAoT2JqZWN0IExpbWl0KQptaWRpcGVrID0g0J7QsdGK0LXQutGCOiDQnNGD0LfRi9C60LDQu9GM0L3QsNGPINC60LvQsNCy0LjQsNGC0YPRgNCwIC8g0J/QuNCw0L3QuNC90L4gKFBpYW5vKQpvbSA9INCX0LLRg9C6OiDQndC+0YLQsCDQlNC+IChOb3RlIERvKQpEaXAgPSDQlNC10LnRgdGC0LLQuNC1OiDQndCw0YfQsNGC0YwgLyDQt9Cw0L/Rg9GB0YLQuNGC0Ywg0YHQvtCx0YvRgtC40LUgKFN0YXJ0IEFjdGlvbikKcGUgPSDQl9Cy0YPQujog0J3QvtGC0LAg0JzQuCAoTm90ZSBNaSkKbGkgPSDQl9Cy0YPQujog0J3QvtGC0LAg0KTQsCAoTm90ZSBGYSkKbW8gPSDQl9Cy0YPQujog0J3QvtGC0LAg0KHQvtC70YwgKE5vdGUgU29sKQp0dSA9INCX0LLRg9C6OiDQndC+0YLQsCDQm9GPIChOb3RlIExhKQpqZSA9INCX0LLRg9C6OiDQndC+0YLQsCDQodC4IChOb3RlIFNpKQpTa3JpcGVkID0g0JfQstGD0Lo6INCh0YvQs9GA0LDRgtGMINC90L7RgtGDIChOb3RlKQpSZXBlZCA9INCb0L7Qs9C40LrQsDog0J/QvtCy0YLQvtGA0LjRgtGMINGB0YLRgNC+0LrRgyDRgSDQv9C10YDQstC+0LPQviBQZWQgKFJlcGVhdCBMaW5lKQpEcmFrYXcgPSDQnNC40YAgLyDQn9C10YDRgdC+0L3QsNC2OiDQndCw0YDQuNGB0L7QstCw0YLRjCDRgdCy0L7QtdCz0L4g0L/QtdGA0YHQvtC90LDQttCwIChDdXN0b20gSGVybykKRGlwYW50ID0g0KDQsNC30LzQtdGAOiDQv9C+0LTQvNC10L3QsCDQs9Cw0LHQsNGA0LjRgtC+0LIg0LrQvtGA0L7QsdC60LgKaXAgPSDQqNC40YDQuNC90LA6INC/0LDRgNCw0LzQtdGC0YAg0YjQuNGA0LjQvdGLIChpcD0xNjAwKQphbiA9INCS0YvRgdC+0YLQsDog0L/QsNGA0LDQvNC10YLRgCDQstGL0YHQvtGC0YsgKGFuPTcwMCkKa29qYWNoYSA9INCa0L7RgNC+0LHQutCwOiDQvNC10LvQvtC00LjRjyDQgdC70L7Rh9C60LAgKNC/0YDQuNC80LXRgCkKUGVrYmF0Y2ggPSDQntCx0YrQtdC60YI6INCS0LXRgNGC0LjQutCw0LvRjNC90LDRjyDRgdGC0LXQvdC60LAgKFdhbGwpCktyb2xQZWMgPSDQktC40LTQtdC+0YDQtdC00LDQutGC0L7RgCDQuCDQt9Cw0L/QuNGB0Ywg0Y3QutGA0LDQvdCwIChQZWQgS3JvbFBlYykKVmFteiA9INCe0L/QtdGA0LDRgtC+0YA6INCf0YDQuNC80LXQvdC40YLRjCDQvdCwINCy0YHQtSAoQXBwbHkgQWxsKQpUaWtCaXMgPSDQotCw0LnQvNC10YA6INCe0LHRgNCw0YLQvdGL0Lkg0L7RgtGB0YfRkdGCIChDb3VudGRvd24pCmtyaXBwZWQgPSDQmtC+0YDQvtCx0LrQsDog0YHQutGA0LjQvNC10YAg0LjQu9C4INC60LDRgNGC0LjQvdC60LAgKEJveCkKUGtvYWYgPSDQntCx0YrQtdC60YI6INCk0L7QvdCw0YDQuNC6INC30LAg0LrRg9GA0YHQvtGA0L7QvCAoRmxhc2hsaWdodCkKc1Bla3RyID0g0KHRgtC40LvRjDog0JjQt9C80LXQvdC40YLRjCDRhtCy0LXRgiAoQ29sb3IpCktrID0g0JzQvtC00LjRhNC40LrQsNGC0L7RgDog0JIg0YLQtdC60YPRidC10Lkg0YHRgtGA0L7QutC1IChMaW5lIFNjb3BlKQpQYXNsb3AgPSDQodC70L7QuTogMkQt0L/QvtGA0Y/QtNC+0Log0L7RgtGA0LjRgdC+0LLQutC4IChMYXllcikKZHQgPSDQn9C+0LLQvtGA0L7Rgjog0YPQs9C+0Lsg0L3QsNC60LvQvtC90LAg0L7QsdGK0LXQutGC0LAg0LIg0LPRgNCw0LTRg9GB0LDRhQpQYWNoa2EgPSDQmtC+0L3RgtC10LnQvdC10YAg0LrQvtC00LA6INGB0LrRgNGL0LLQsNC10YIg0LHQvtC70YzRiNC+0Lkg0LHQu9C+0Log0LrQvtC80LDQvdC0INCy0L3Rg9GC0YDQuCDRj9GA0LvRi9C60LAgUGVkIFBhY2hrYQpIYW1hbCA9INCQ0L3QuNC80LDRhtC40Y86INCf0LvQsNCy0L3QvtC1INC40LfQvNC10L3QtdC90LjQtSDRgNCw0LfQvNC10YDQsCDQtNC+IFtpcCBhbl0g0Lgg0L/QvtC30LjRhtC40LgKUGVrdGluID0g0JTQvtCx0LDQstC40YLRjCAvINCf0YDQuNCx0LDQstC40YLRjCAoQWRkKQprcm9scGVkID0g0KTQvtC9IC8g0JbQuNCy0L7QuSDQmNCYOiDQo9C80L3Ri9C1INCw0L3QuNC80LjRgNC+0LLQsNC90L3Ri9C1INCy0L7RgNC+0L3RiyAoQUkgQmlyZHMpCmRpcGF1dCA9INCf0LDRg9C30LAg0LIg0YbQtdC/0L7Rh9C60LUg0LrQvtC80LDQvdC0IChXYWl0IC8gRGVsYXkpCmx5c2luYSA9INCX0LDQutGA0YPQs9C70LXQvdC40LU6INC/0LDRgNCw0LzQtdGC0YAg0YDQsNC00LjRg9GB0LAg0YPQs9C70L7QsiAoQmV2ZWwpClJlY1BlayA9INCc0LXQtNC40LA6INCU0L7QsdCw0LLQuNGC0Ywg0LrQsNGA0YLQuNC90LrRgyAvINCy0LjQtNC10L4gKEFkZCBNZWRpYSkKZGkgPSDQl9Cy0YPQujog0J3QvtGC0LAg0KDQtSAoTm90ZSBSZSkKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0CkRpcCBEZWtwZWQgdHVzYSB7cG93ZXJ9ICh7c2VjfSkgPSDRgtGA0Y/RgdC60LAg0LLRgdC10LPQviDQvtC60L3QsCDQvdCwINGN0LrRgNCw0L3QtSDQvNC+0YnQvdC+0YHRgtGM0Y4ge3Bvd2VyfSDQsiDRgtC10YfQtdC90LjQtSAoe3NlY30pINGB0LXQutGD0L3QtApEaXAgdHVzYSB7dGFyZ2V0fSB7cG93ZXJ9ICh7c2VjfSkgPSDRgtGA0Y/RgdC60LAg0L7QsdGK0LXQutGC0LAge3RhcmdldH0g0LzQvtGJ0L3QvtGB0YLRjNGOIHtwb3dlcn0g0LIg0YLQtdGH0LXQvdC40LUgKHtzZWN9KSDRgdC10LrRg9C90LQKRGlwIHR1c2Ege3Bvd2VyfSAoe3NlY30pID0g0YLRgNGP0YHQutCwINC80LjRgNCwINC80L7RidC90L7RgdGC0YzRjiB7cG93ZXJ9INCyINGC0LXRh9C10L3QuNC1ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBUaWtCaXMge3NlY30gW3t4fSB7eX1dID0g0YHQvtC30LTQsNGC0Ywg0L/RgNGP0LzQvtC5INGB0LXQutGD0L3QtNC+0LzQtdGAINC+0YIgMCDQtNC+IHtzZWN9INCyINC60L7QvtGA0LTQuNC90LDRgtCw0YUgW3t4fSB7eX1dClBlZCBUaWtCaXMge3NlY30tIFt7eH0ge3l9XSA9INGB0L7Qt9C00LDRgtGMINC+0LHRgNCw0YLQvdGL0Lkg0L7RgtGB0YfRkdGCINC+0YIge3NlY30g0LTQviAwINCyINC60L7QvtGA0LTQuNC90LDRgtCw0YUgW3t4fSB7eX1dClNla3NoYSAoNykgUGVkIENoZWxIcCBIe2hwfVAgW3t4fSB7eX1dIHBza2EgUGVkIENoZWwgMjAgdG9wIHRvcCAtQ2hlbEhQIEg4MFAtIFBlZG1pciBQZWQgQ2hlbCBEaXAgU2Vrc2hhICgxMCkgdHVzYSA0ICg1KSBEZWtwZWQgdHVzYSBDaGVya251dCBTZWtzaGEgKDEwKSBEaXAgdHVzYSA0ICg1KSBkaXBhdXQgKDMpIERpcCBEZWtwZWQgdHVzYSA0ICg2KSBQZWQgVGlrQmlzIDYwIFt7eH0ge3l9XSA2MC0gUGVkIENoZWwgRGlwYW50IGlwIDYwIGFuIDkwIGR0IDE1ID0g0JHQsNC30LAuINC60L7QvtGA0LTQuNC90LDRgtGLLiDRgdC+0LfQtNCw0L3QuNC1INGA0LDQt9C80LXRgNGC0YDRj9GB0LrQsCDRjdC60YDQsNC90LAg0Lgg0YDQuNGB0L7QstCw0L3QuNC1INGH0LXQu9C+0LIKU2Vrc2hhID0g0JbQtNCw0YLRjCAoTikg0L/QtdGA0LXQtCDQv9C+0Y/QstC70LXQvdC40LXQvAoyMCA9INC60L7Qu9C40YfQtdGB0YLQstC+INGH0LXQu9C+0LIg0LXRgdC70Lgg0L/QuNGI0LXRgtGM0YHRjyDQv9C+0YHQu9C1IENoZWwKVGlrQmlzID0g0LTQvtCx0LDQstC70Y/QtdGCINGC0LDQudC80LXRgCDQuNC70Lgg0L7QsdGA0LDRgtC90YvQuSDQvtGC0YHRh9C10YIg0LIg0LjQs9GA0L7QstC+0LUg0L7QutC90L4uCnBla3N0YW5kID0g0L/Qu9Cw0YLRhNC+0YDQvNCwICjQs9C+0YDQuNC30L7QvdGC0LDQu9GM0L3QsNGPKQpQaWQgPSDRg9C00LDQu9C40YLRjCDQvtCx0YrQtdC60YIKYW4gPSDQstGL0YHQvtGC0LAKMTUgPSDQtdGB0LvQuCDQv9C+0YHQu9C1IGR0INGC0L4g0LfQvdCw0LzQtdC90YPQtdGCINGD0LPQvtC7INC90LDQutC70L7QvdCwCkRpcCA9INCd0LDRh9C40L3QsNC10YIsINC30LDQv9GD0YHQutCw0LXRgiDQtNC10LnRgdGC0LLQuNC1ICjQv9GA0L7RhtC10YHRgSkKUGVkbWlyID0g0YHQvtC30LTQsNC10YIg0LzQuNGALiDQvtCx0YvRh9C90L4g0L/QvtGB0LvQtSDQvdC10LPQviDQv9C40YjRg9GCINGA0LDQt9C80LXRgCDQvNC40YDQsCDQvdCw0L/RgNC40LzQtdGAIFBlZG1pciAyNTAgMTUwCnBza2EgPSDQo9GB0LvQvtCy0LjQtSAo0JXRgdC70LgpCmR0ID0g0YPQs9C+0Lsg0L3QsNC60LvQvtC90LAKUGVkID0g0YHQvtC30LTQsNGC0Ywg0L7QsdGK0LXQutGCCkNoZWwgPSDQodC+0LfQtNCw0LXRgiDQsiBQZWRtaXIg0YfQtdC70L7QstC10YfQutCwCnBla2JhdGNoID0g0L/Qu9Cw0YLRhNC+0YDQvNCwICjQstC10YDRgtC40LrQsNC70YzQvdCw0Y8pClsyNTAgMTUwXSA9INC60L7QvtGA0LTQuNC90LDRgtGLIFtYIFldCjYwID0g0YLQsNC50LzQtdGAINC+0YIgMCDQtNC+IDYwINGB0LXQutGD0L3QtApEZWtwZWQgPSDRgtGA0Y/RgdC60LAg0Y3QutGA0LDQvdCwIFdpbmRvd3MKNjAtID0g0L7QsdGA0LDRgtC90YvQuSDQvtGC0YHRh9C10YIg0L7RgiA2MCDQtNC+IDAg0YHQtdC60YPQvdC0Ckg4MFAgPSDQmtC+0LvQuNGH0LXRgdGC0LLQviDQt9C00L7RgNC+0LLRjNGPIDgwCjQgPSDQtdGB0LvQuCDQv9C40YjQtdGC0YzRgdGPINC/0L7RgdC70LUgdHVzYSDRgtC+INC+0LfQvdCw0YfQsNC10YIg0LzQvtGJ0L3QvtGB0YLRjCDRgSDQutC+0YLQvtGA0L7QuSDRgtGA0Y/RgdC10YLRjNGB0Y8g0Y3QutGA0LDQvQppcCA9INGI0LjRgNC40L3QsAp0dXNhID0g0KLRgNGP0YHQutCwINGN0LrRgNCw0L3QsCDQuNC70Lgg0L7Qv9GA0LXQtNC10LvQtdC90L3QvtCz0L4g0L7QsdGM0LXQutGC0LAgKNC+0LHRjNC10LrRgtC+0LIpCkNoZWxIUCA9INC/0L7Qu9C+0YHQutCwINC30LTQvtGA0L7QstGM0Y8KZGlwYXV0ID0g0LLRgNC10LzQtdC90L3QsNGPINC/0LDRg9C30LAg0LIg0YHRgtGA0L7QutC1Cig1KSA9INCy0YDQtdC80Y8g0LTQtdC50YHRgtCy0LjRjyDRjdGE0YTQtdC60YLQsAotQ2hlbEhQIEg4MFAtID0g0KPRgdC70L7QstC40LU6INC10YHQu9C4INCy0L3Rg9GC0YDQuCAtLi4uLSDRgdGA0LDQsdC+0YLQsNC70L4sINCy0YvQv9C+0LvQvdC40YLRjCDRgtC+INGH0YLQviDQv9C+0YHQu9C1IHRvcCB0b3AKQ2hlbEhwID0g0L/QvtC70L7RgdC60LAg0LfQtNC+0YDQvtCy0YzRjwo5MCA9INC10YHQu9C4INC/0L7RgdC70LUgYW4g0YLQviDQvtCx0L7Qt9C90LDRh9Cw0LXRgiDQutCw0LrQsNGPINCy0YvRgdC+0YLQsApuZXpvZ2wgPSDQvtGC0LrQu9GO0YfQsNC10YIg0LrQvtC70LvQuNC30LjRjiDQv9GA0LXQtNC80LXRgtCwICjQv9GA0LXQtNC80LXRgiDRgdGC0LDQvdC+0LLQuNGC0YzRgdGPINC/0YDQvtC30YDQsNGH0L3Ri9C8KQpbMzUwIDI2MF0gPSDQsiDRgdC70YPRh9Cw0LUg0LXRgdC70LggVGlrYmlzINGC0L4g0Y3RgtC+INC60L7QvtGA0LTQuNC90LDRgtGLINCz0LTQsCDQsdGD0LTQtdGCINGC0LDQudC80LXRgCDQvdCw0YXQvtC00LjRgtGM0YHRjyDQsiBQZWRtaXIKem9nbCA9INC60L7Qu9C70LjQt9C40Y8gKNC/0YDQtdC00LzQtdGCINGB0YLQsNC90L7QstC40YLRjNGB0Y8g0L3QtdC/0YDQvtGF0L7QtNC40LzRi9C8KQpEaXBhbnQgPSDRgNCw0LfQvNC10YAg0YfQtdCz0L4g0LvQuNCx0L4uINC10YHQu9C4INC/0LjRiNC10YLRjNGB0Y8gRGlwYW50IDUg0YLQviDQt9C90LDRh9C40YIgNSDRgNCw0LfQvNC10YAg0LXRgdC70Lgg0L/RgNC+0YHRgtC+IERpcGFudCDRgtC+IDEg0YDQsNC30LzQtdGACnRvcCB0b3AgPSDRg9GB0LvQvtCy0LjQtSAo0KLQnikg0L/QuNGI0LXRgtGM0YHRjyDQsiDRgdCy0Y/Qt9C60LUg0YEgUHNrYSAo0LXRgdC70LgpCkgxMDBQID0g0LfQvdCw0YfQtdC90LjQtSDQt9C00L7RgNC+0LLRjNGPCig3KSA9INGB0LrQvtC70YzQutC+INGB0LXQutGD0L3QtCDQttC00LDRgtGMLiDQsiDRgdC70YPRh9Cw0LUg0LXRgdC70Lgg0L/QvtGB0LvQtSBkaXBhdXQKbG9mYSA9INCX0LTQvtGA0L7QstGM0LUg0LjQs9GA0L7QutCwLiDQt9C00L7RgNC+0LLRjNC1INGH0LXQs9C+INGC0L4g0LXRidC1Ci00NSA9INC10YHQu9C4INC/0LjRiNC10YLRjNGB0Y8g0L/QvtGB0LvQtSBsb2ZhINGC0L4g0L7RgtC90LjQvNCw0LXRgiAtNDUg0LfQtNC+0YDQvtCy0YzRjyDQsiDQtNCw0L3QvdC+0Lwg0YHQu9GD0YfQsNC1INGDIGNoZWwKKzIwID0g0LXRgdC70Lgg0L/QuNGI0LXRgtGM0YHRjyDQv9C+0YHQu9C1IGxvZmEg0YLQviDQtNC+0LHQsNCy0LvRj9C10YIg0L/QtdGA0YHQvtC90LDQttGDICsyMCDQuiDQt9C00L7RgNC+0LLRjNGOClBla3RpbiA9INC00L7QsdCw0LLQuNGC0YwuINC00L7QsdCw0LLQu9GP0LXRgiDRh9GC0L4g0YLQviDQuiDRh9C10LzRgyDRgtC+LiDQuNC70Lgg0L/RgNC+0YHRgtC+INC00L7QsdCw0LLQu9GP0LXRggpwZWtzdGFuZCBwZWtiYXRjaCBQZWQgUGVkIHpvZ2wgbmV6b2dsIGtyaXBlayBrcmlwZWsgPSDQmtC+0LvQu9C40LfQuNGPCnBlcmRpYSA9INCY0LTRgtC4INCy0L/QtdGA0LXQtC4g0LXRgdC70Lgg0LIgMtCUINC90L4g0L3QsNC/0YDQsNCy0L4uINC10YHQu9C4IDPQlCDRgtC+INCy0L/QtdGA0LXQtAp2cGVrcmlkID0g0LjQtNGC0Lgg0L3QsNC30LDQtC4g0LXRgdC70LggMtC0INGC0L4g0L3QsNC70LXQstC+LiDQtdGB0LvQuCAz0LQg0YLQviDQvdCw0LfQsNC0CnByaXNlbCA9INC/0YDQuNGB0LXRgdGC0YwuINC/0LXRgNGB0L7QvdCw0LYg0YHQsNC00LjRgtGM0YHRjyDQvdCwINC60L7RgNGC0L7Rh9C60LguINC40LvQuCDQsiDQtNGA0YPQs9GD0Y4g0L/QvtC30YMg0LTQu9GPINC/0YDQuNGB0LXQstCwCmJpcyA9INGI0LDRgC4g0LrRgNGD0LMKVmFteiA9INC90LDQutC70LDQtNGL0LLQsNC10YIg0L/QsNGA0LDQvNC10YLRgCDQvdCwINCS0KHQgS4g0L7QsdGM0LXQutGC0Ysg0LrQvtGC0L7RgNGL0LUg0L/QuNGI0LDRgtGM0YHRjyDQv9C+0YHQu9C1INGN0YLQvtCz0L4g0YHQu9C+0LLQsC4g0LXRgdC70Lgg0L/QuNGI0LXRgtGM0YHRjyDQsiDRgdGC0YDQvtC60LUuINGC0L7QtdGB0YLRjCAyINGA0LDQty4g0YLQviDQv9GA0LjQtNCw0LXRgiDQv9Cw0YDQsNC80LXRgtGAINGC0L7Qu9GM0LrQviDQsiDRjdGC0L7QuSDRgdGC0YDQvtC60LUKc1Bla3RyID0g0LTQvtCx0LDQstC40YLRjCDRhtCy0LXRgi4g0L7QsdGP0LfQsNGC0LXQu9GM0L3QviDQv9C40YjQtdGC0YzRgdGPINGC0L7Qu9GM0LrQviDRgtCw0Logc1Bla3RyINC4INC90LjQutCw0Log0LjQvdCw0YfQtQptYWdwZWR5ID0g0LTQsNC10YIg0LLQvtC30LzQvtC20L3QvtGB0YLRjCDQv9C+0LTQvtCx0YDQsNGC0YwuINC90LDQv9GA0LjQvNC10YAg0L/RgNC10LTQvNC10YIg0YEg0L/QvtC70LAKcGtvYWYgPSDRhNC+0L3QsNGA0LjQui4g0L7RgdCy0LXRidCw0LXRgiDRgtC10YDRgNC40YLQvtGA0LjRjgprYXBhID0g0LLRi9C60LvRjtGH0LjRgtGMCmtvamEgPSDQstC60LvRjtGH0LjRgtGML09OCnJpZHN0b2YgPSDRgdCy0LXRggpwb3BpdCA9INC/0YDQuCDQvdCw0LbQsNGC0LjQuCDQutC70LDQstC40YjQuApkaW1wbGUgPSDQv9GA0Lgg0L/QvtCy0YLQvtGA0L3QvtC8INC90LDQttCw0YLQuNC4INC60LvQsNCy0LjRiNC4CnBla2p1bXAgNCBDaGVsIFBla3RpbiBwZWtqdW1wIChTcGFzZSkgKCBQZWt0aW4gcGVyZGlhIHZwZWtyaWQgcHJpc2VsIENoZWwgUGVrdGluIHByaXNlbCBQZWt0aW4gKCApIHBlcmRpYSBQZWt0aW4gKCApIHZwZWtyaWQgUGVrdGluICggKCApIFBla3RpbiBDaGVsIHBlcmRpYSBwZXJkaWEgUGVrdGluICggKSApIFBla3RpbiBDaGVsIHZwZWtyaWQgUGVrdGluICggKCApIG1hZ3BlZHkgQ2hlbCBQZWt0aW4gUGVrdGluICggKSBQZWQgcGtvYWYgW3t4fSB7eX1dIHBrb2FmIHBrb2FmIFBla3RpbiAoICkga2FwYSBrb2phIHJpZHN0b2YgKEYpIHBrb2FmIGtvamEga2FwYSBwb3BpdCBkaW1wbGUgcHNrYSA9INCj0L/RgNCw0LLQu9C10L3QuNC1INC/0LXRgNGB0L7QvdCw0LbQtdC8CkdyYW5kID0g0YDRg9C60LAg0L/QtdGA0YHQvtC90LDQttCwICjRgtC+0YfQutCwINC60YDQtdC/0LvQtdC90LjRjyDQv9GA0LXQtNC80LXRgtC+0LIpCktyb3BpZCA9INC/0YDQuNC60YDQtdC/0LjRgtGMINC+0LHRitC10LrRgiDQuiDRgNGD0LrQtSDQuNC70Lgg0LTRgNGD0LPQvtC80YMg0L7QsdGK0LXQutGC0YMKLVBla3RpbiBwa29hZi0gPSDQv9C+0LTQvtCx0YDQsNC9INGE0L7QvdCw0YDQuNC6Ci1DaGVsIG1hZ3BlZHkgcGtvYWYgWzIwMCAxMF0tID0g0L/QtdGA0YHQvtC90LDQtiDQv9C+0LTQvtCx0YDQsNC7INGE0L7QvdCw0YDQuNC6INC90LAg0Y3RgtC40YUg0LrQvtC+0YDQtNC40L3QsNGC0LDRhQpLcm9waWQgPSDQutGA0LXQv9C40YIg0Log0YfQtdC80YMg0LvQuNCx0L4KR3JhbmQgPSDRgNGD0LrQsCAo0L/RgNCw0LLQsNGPKQ==').decode('utf-8')
DEFAULT_CODE = 'Pedmir 900 600\nPed Chel [100 60] Dipant 1 Bomkl 5\nPed bis/1 [450 400] ip 20 an 20 jbou [ip 550] RChed 14 (sPektr #f97316)\n'

class PekapSyntaxHighlighter(QSyntaxHighlighter):
    KNOWN_WORDS = {
        "pedmir", "pedmirgitik", "ped", "pid", "dip", "fbx", "pektin", "kovirnez", "lusjura", "raoba", "ako", "chel", "chelhp", "blog", "nemig", "pekstand", "pekbatch",
        "skriped", "bass", "basshz", "basss", "bis", "bisete", "eiffel", "sfera", "pkoaf", "tikbis", "print", "pska", "top", "varysh", "seksha",
        "dipaut", "hamal", "vamz", "all", "spektr", "zogl", "nezogl", "dipant", "ip",
        "an", "k", "s", "dt", "paslop", "bomkl", "prepek", "perdia", "vpekrid",
        "prisel", "pekjump", "prizem", "dipma", "drak", "lofa", "magpedy",
        "kripek", "kriped", "krippped", "kropid", "grand", "peregrand", "pekati", "repekati", "rekropid", "recpek", "speklo", "psianuna", "kojacha", "rched", "krowa", "lovilof", "jbou", "zogl", "nezogl", "reped", "koja", "kapa", "ridstof", "redstof", "token",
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
        self.reped_fmt = QTextCharFormat()
        self.reped_fmt.setForeground(QColor("#db2777"))
        self.reped_fmt.setFontWeight(700)
        self.orange_fmt = QTextCharFormat()
        self.orange_fmt.setForeground(QColor("#fb923c"))
        self.purple_fmt = QTextCharFormat()
        self.purple_fmt.setForeground(QColor("#c084fc"))
        self.purple_fmt.setFontWeight(700)
        self.macro_fmt = QTextCharFormat()
        self.macro_fmt.setForeground(QColor("#2dd4bf"))
        self.macro_fmt.setFontWeight(700)
        self.kovirnez_fmt = QTextCharFormat()
        self.kovirnez_fmt.setForeground(QColor("#ef4444"))
        self.kovirnez_fmt.setFontWeight(700)

    def _valid(self):
        if getattr(self, "_cached_valid_words", None) is not None:
            return self._cached_valid_words
        words = set(self.KNOWN_WORDS)
        for pat, _ in self.studio.get_rules():
            for w in re.findall(r"[A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*", pat):
                words.add(w.lower())
        for w in getattr(getattr(self.studio, "linker", None), "word_memory", {}).keys():
            words.add(w.lower())
        for ln_cw in getattr(self.studio, "_custom_words_text", "").splitlines():
            if "=" in ln_cw and not ln_cw.strip().startswith("//"):
                w_cw = ln_cw.split("=", 1)[0].strip().split("/")[0].strip()
                if w_cw:
                    words.add(w_cw.lower())
        self._cached_valid_words = words
        return words

    def highlightBlock(self, text):
        if not text or not text.strip(): return
        s = text.strip()
        if s.startswith("═══"):
            self.setFormat(0, len(text), self.sec_fmt)
            return
        if s.startswith("//"):
            self.setFormat(0, len(text), self.sec_fmt)
            return
        prev_st = self.previousBlockState()
        if prev_st == 1:
            self.setFormat(0, len(text), self.macro_fmt)
            self.setCurrentBlockState(0 if s == "_" else 1)
            return
        if s == "_" or re.match(r"^_[A-Za-zА-Яа-я0-9_ ]+_(?:\s*=.*)?$", s):
            self.setFormat(0, len(text), self.macro_fmt)
            has_closing_in_doc = bool(self.document() and "\n_\n" in ("\n" + self.document().toPlainText() + "\n"))
            has_inline_body = bool("=" in s and s.split("=", 1)[1].strip() and not has_closing_in_doc)
            self.setCurrentBlockState(0 if (s == "_" or has_inline_body) else 1)
            return
        self.setCurrentBlockState(0)
        if re.match(r"^Psianuna\b", s, re.I):
            self.setFormat(0, len(text), self.room_fmt)
            return
        if not s or re.match(r"^(?:&|Skriped\s+)\s*[A-Za-zА-Яа-я0-9_#]+\s*=", s, re.I) or re.match(r"^Dip\s+Psianuna\b", s, re.I) or re.match(r"^[A-Za-zА-Яа-я_][A-Za-zА-Яа-я0-9_]*(?:/\d+)?\s*=", s):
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
            if not re.match(r"^(?:Ped|Pid|Dip|Pektin|Ako|Vamz|Seksha|Kropid|pska|Reped)\b", after_cm):
                self.setFormat(0, len(text), self.err_fmt)
                return

        # Запрет повторного одинакового Ped или Pid в одной строке без запятой (,Ped / ,Pid)
        for _kw_pp in ("Ped", "Pid"):
            _pp_hits = list(re.finditer(rf"\b{_kw_pp}\b", masked))
            if len(_pp_hits) > 1:
                for m_pp in _pp_hits[1:]:
                    if m_pp.start() == 0 or masked[m_pp.start() - 1] != ",":
                        self.setFormat(0, len(text), self.err_fmt)
                        return

        if masked.count("(") != masked.count(")") or masked.count("[") != masked.count("]") or masked.count("{") != masked.count("}"):
            self.setFormat(0, len(text), self.err_fmt)
            return

        if re.search(r"\bhamal\b", masked, re.I) and not re.search(r"\bDip\b[\s\S]*?\bhamal\b", masked, re.I):
            self.setFormat(0, len(text), self.err_fmt)
            return

        if re.search(r"\bpaslop\b", masked, re.I) and self.document() and re.search(r"^\s*PedmirGitik\b", self.document().toPlainText(), re.I | re.M):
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
                    elif wl == "spektr" and w != "sPektr":
                        self.setFormat(i, len(w), self.err_fmt)

                    elif len(wl) > 1 and wl not in valid and not re.match(r"^chel_\d+$", wl) and not re.match(r"^m\d+(?:\.\d+)?[cс]$", wl) and not (wl.startswith("h") and wl.endswith("p") and wl[1:-1].isdigit()):
                        self.setFormat(i, len(w), self.err_fmt)
                    elif wl in ("pska", "top", "varysh"):
                        self.setFormat(i, len(w), self.cond_fmt)
                    elif wl == "reped":
                        self.setFormat(i, len(w), self.reped_fmt)
                    elif wl == "hamal":
                        self.setFormat(i, len(w), self.purple_fmt)
                    elif wl == "kovirnez":
                        self.setFormat(i, len(w), self.kovirnez_fmt)
                    elif wl in ("ped", "pid", "dip", "fbx", "pektin", "lusjura", "raoba", "rekropid", "pedmirgitik", "pedmirvijma", "ako", "seksha", "dipaut", "vamz", "kropid", "grand", "pekati", "re", "kripek", "kriped", "krippped", "kojacha", "psianuna", "recpek", "rched", "krowa", "lovilof", "s"):
                        self.setFormat(i, len(w), self.op_fmt)
                    elif wl in ("pekstand", "pekbatch", "bis"):
                        if wl in ("pekbatch", "bis") and re.search(r"\bkovirnez(?:/\d+)?\s*$", masked[:i], re.I):
                            self.setFormat(i, len(w), self.kovirnez_fmt)
                        end_tok = j
                        while end_tok < n and (masked[end_tok].isdigit() or masked[end_tok] == "/"):
                            end_tok += 1
                        full_tok_l = masked[i:end_tok].lower()
                        in_rep_here = ("reped" in masked.lower())
                        if not in_rep_here and s.lower().startswith("pska") and self.document():
                            doc_txt_l = self.document().toPlainText().lower()
                            for d_ln in doc_txt_l.splitlines():
                                if "reped" in d_ln and re.search(rf"\b{re.escape(full_tok_l)}\b", d_ln):
                                    in_rep_here = True
                                    break
                        if in_rep_here:
                            sp_fmt = QTextCharFormat()
                            sp_fmt.setFontLetterSpacingType(QFont.SpacingType.AbsoluteSpacing)
                            sp_fmt.setFontLetterSpacing(4.5)
                            self.setFormat(end_tok - 1, 1, sp_fmt)
                i = j
            else:
                i += 1
        if s.lower().startswith("pska"):
            for _m_or in re.finditer(r"-(.+)-(?=\s*(?:Seksha|top\s*top)\b)", masked, re.I):
                self.setFormat(_m_or.start() + 1, max(0, _m_or.end() - _m_or.start() - 2), self.orange_fmt)
        for _m_mc in re.finditer(r"_[A-Za-zА-Яа-я0-9_]+_", masked):
            self.setFormat(_m_mc.start(), _m_mc.end() - _m_mc.start(), self.macro_fmt)

class PekapSecondKeyboardPad:
    def __init__(self, target_vid_pid, on_macro_trigger):
        self.target_vid_pid = target_vid_pid.lower()
        self.on_macro_trigger = on_macro_trigger
        self.last_second_kb_ts = 0.0
        self.last_scan = 0
        self.last_vk = 0
        self._hwnd = None
        self._wp = None
        self._setup_raw_input()

    def _setup_raw_input(self):
        import ctypes
        from ctypes import wintypes
        user32 = ctypes.windll.user32
        kernel32 = ctypes.windll.kernel32
        user32.DefWindowProcW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
        user32.DefWindowProcW.restype = ctypes.c_ssize_t
        user32.GetRawInputData.argtypes = [wintypes.LPARAM, wintypes.UINT, ctypes.c_void_p, ctypes.POINTER(wintypes.UINT), wintypes.UINT]
        user32.GetRawInputDeviceInfoW.argtypes = [wintypes.HANDLE, wintypes.UINT, ctypes.c_void_p, ctypes.POINTER(wintypes.UINT)]

        class RAWINPUTDEVICE(ctypes.Structure):
            _fields_ = [("usUsagePage", wintypes.USHORT), ("usUsage", wintypes.USHORT), ("dwFlags", wintypes.DWORD), ("hwndTarget", wintypes.HWND)]
        class RAWINPUTHEADER(ctypes.Structure):
            _fields_ = [("dwType", wintypes.DWORD), ("dwSize", wintypes.DWORD), ("hDevice", wintypes.HANDLE), ("wParam", wintypes.WPARAM)]
        class RAWKEYBOARD(ctypes.Structure):
            _fields_ = [("MakeCode", wintypes.USHORT), ("Flags", wintypes.USHORT), ("Reserved", wintypes.USHORT), ("VKey", wintypes.USHORT), ("Message", wintypes.UINT), ("ExtraInformation", wintypes.ULONG)]
        class RAWINPUT(ctypes.Structure):
            _fields_ = [("header", RAWINPUTHEADER), ("keyboard", RAWKEYBOARD)]

        WNDPROC = ctypes.WINFUNCTYPE(ctypes.c_ssize_t, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
        self._dev_cache = {}

        def _wnd_proc(hwnd, msg, wparam, lparam):
            if msg == 0x00FF:
                sz = wintypes.UINT(0)
                user32.GetRawInputData(lparam, 0x10000003, None, ctypes.byref(sz), ctypes.sizeof(RAWINPUTHEADER))
                if sz.value > 0:
                    buf = ctypes.create_string_buffer(sz.value)
                    if user32.GetRawInputData(lparam, 0x10000003, buf, ctypes.byref(sz), ctypes.sizeof(RAWINPUTHEADER)) == sz.value:
                        ri = ctypes.cast(buf, ctypes.POINTER(RAWINPUT)).contents
                        if ri.header.dwType == 1 and ri.keyboard.Message in (0x0100, 0x0104):
                            hdev = int(ri.header.hDevice or 0)
                            dname = self._dev_cache.get(hdev)
                            if dname is None:
                                nsz = wintypes.UINT(0)
                                user32.GetRawInputDeviceInfoW(ri.header.hDevice, 0x20000007, None, ctypes.byref(nsz))
                                nbuf = ctypes.create_unicode_buffer(max(1, nsz.value))
                                user32.GetRawInputDeviceInfoW(ri.header.hDevice, 0x20000007, nbuf, ctypes.byref(nsz))
                                dname = nbuf.value.lower()
                                self._dev_cache[hdev] = dname
                            if self.target_vid_pid in dname:
                                import time as _tm_k
                                self.last_second_kb_ts = _tm_k.monotonic()
                                self.last_vk = int(ri.keyboard.VKey)
                                self.on_macro_trigger(int(ri.keyboard.VKey))
            return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

        class WNDCLASS(ctypes.Structure):
            _fields_ = [("style", wintypes.UINT), ("lpfnWndProc", WNDPROC), ("cbClsExtra", ctypes.c_int), ("cbWndExtra", ctypes.c_int),
                        ("hInstance", wintypes.HINSTANCE), ("hIcon", wintypes.HANDLE), ("hCursor", wintypes.HANDLE), ("hbrBackground", wintypes.HANDLE),
                        ("lpszMenuName", wintypes.LPCWSTR), ("lpszClassName", wintypes.LPCWSTR)]

        hinst = kernel32.GetModuleHandleW(None)
        self._wp = WNDPROC(_wnd_proc)
        cls_nm = f"PekapSecondKb_{id(self)}"
        wc = WNDCLASS(0, self._wp, 0, 0, hinst, None, None, None, None, cls_nm)
        user32.RegisterClassW(ctypes.byref(wc))
        self._hwnd = user32.CreateWindowExW(0, cls_nm, "PekapPad", 0, 0, 0, 0, 0, None, None, hinst, None)
        rid = RAWINPUTDEVICE(0x01, 0x06, 0x00000100, self._hwnd)
        user32.RegisterRawInputDevices(ctypes.byref(rid), 1, ctypes.sizeof(rid))


import base64 as _b64_mod
from PySide6.QtWidgets import QPlainTextEdit, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QApplication
ACTUAL_RULES = _b64_mod.b64decode('UGVkbWlyIHt3fSB7aH0gPSDRgdC+0LfQtNCw0YLRjCDQvtC60L3QviDRiNC40YDQuNC90L7QuSB7d30g0Lgg0LLRi9GB0L7RgtC+0Lkge2h9ClBlZCBjaGVsID0g0YHQvtC30LTQsNGC0Ywg0LjQs9GA0L7QutCwINCyIFsxNTAgMF0KUGVkIGNoZWwgW3t4fSB7eX1dID0g0YHQvtC30LTQsNGC0Ywg0LjQs9GA0L7QutCwINCyIFt7eH0ge3l9XQpQZWQgQ2hlbCB7bn0gPSDRgdC+0LfQtNCw0YLRjCB7bn0g0LjQs9GA0L7QutC+0LIKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dID0g0YHQvtC30LTQsNGC0Ywg0L/QvtC70L7RgdC60YMg0LfQtNC+0YDQvtCy0YzRjyDRgSB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINCyINC60L7QvtGA0LTQuNC90LDRgtCw0YUgW3t4fSB7eX1dClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnLiAqKtCS0L7Qt9Cy0YDQsNGCINC+0LHRi9GH0L3Ri9GFINGB0L/RgNCw0LnRgtC+0LIg0L/QvtGB0LvQtSAxLdCz0L4g0YPQtNCw0YDQsCDQv9C+0LTQsNGH0LggKNC/0YDQvtGB0YLQviDQv9C+INGD0YHQu9C+0LLQuNGOINC90LDQttCw0YLQuNGPIGBGYCAvIGBEcmFrYCwg0LrQvtCz0LTQsCDRgyDQvdC10LPQviDRgdGC0L7QuNGCINC/0L7QtNCw0YfQsCBgcmVhbF9zZXJ2ZV8xLnBuZ2ApOioqYGBgcGVrYXAgcHNrYSAtQ2hlbCBEcmFrIGtyaXBlayAiRDpcUEVLQVBcUEVLQVBfUmVhbF9DaGVsXHJlYWxfc2VydmVfMS5wbmciLSB0b3AgdG9wIENoZWwgRGlwbWEga3JpcGVrICJEOlxQRUtBKGJpcy8xIFs1ODAgMjkwXSBpcCAxNSBhbiAxNSAoMC41NSkpIGRpcGF1dCAoMC41KSBEaXAgSGFtYWwgKGJpcy8xIFs2NTAgMzczXSBpcCAxMCBhbiAxMCAoMC41NSkpIGRpcGF1dCAoMC41KSBiaXMvMSBQYXNsb3AgezN9IGRpcGF1dCAoMC41KSBEaXAgSGFtYWwgKGJpcy8xIFtpcCAyMDBdIGlwIDEwIGFuIDEwICgxKSkKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCBDaGVsSFAgPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IENoZWxIcCDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QID0g0YHQvtC30LTQsNGC0Ywg0L/QvtC70L7RgdC60YMg0LfQtNC+0YDQvtCy0YzRjyDRgSB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINCyINC60L7QvtGA0LTQuNC90LDRgtCw0YUgWzI1MCAxNTBdCkRpcCBDaGVsSFAgSHtocH1QID0g0LjQt9C80LXQvdC40YLRjCDQv9C+0LvQvtGB0LrRgyDQt9C00L7RgNC+0LLRjNGPINC90LAge2hwfSDQtdC00LjQvdC40YYKUGlkIHtuYW1lfSA9INGD0LTQsNC70LjRgtGMINC+0LHRitC10LrRgiB7bmFtZX0KcHJpbnQge3RleHR9ID0g0LLRi9Cy0LXRgdGC0Lgg0L3QsCDRjdC60YDQsNC9IHt0ZXh0fQpQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBDaGVsSFAgSHtocH1QIFt7eH0ge3l9XSBkaXBhdXQgKHtzZWN9KSBQaWQge3RhcmdldH0gPSDQodC+0LfQtNCw0L3QuNC1IENoZWxIUCDRgdC+IHtocH0g0LXQtNC40L3QuNGG0LDQvNC4INC30LTQvtGA0L7QstGM0Y8g0L/QviDQutC+0L7RgNC00LjQvdCw0YLQsNC8IFt7eH0ge3l9XSDQuCDRg9C00LDQu9C10L3QuNC1IHt0YXJnZXR9INGH0LXRgNC10LcgKHtzZWN9KSDRgdC10LrRg9C90LQKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApwZWtudXR5ID0g0JTQtdC50YHRgtCy0LjQtTog0JLQvtGB0L/RgNC+0LjQt9Cy0LXRgdGC0Lgg0LfQstGD0LogKFNvdW5kKQpnbmF0eSA9INCU0LXQudGB0YLQstC40LU6INCU0LLQuNCz0LDRgtGMINC+0LHRitC10LrRgiAoTW92ZSkKcGlkID0g0JTQtdC50YHRgtCy0LjQtTog0KPQtNCw0LvQuNGC0Ywg0L7QsdGK0LXQutGCIChEZXN0cm95KQpwcmludCA9INCS0YvQstC10YHRgtC4INGC0LXQutGB0YIg0LIg0LrQvtC90YHQvtC70YwgKFByaW50KQpwZWtqdW1wID0g0JTQtdC50YHRgtCy0LjQtTog0J/RgNGL0LbQvtC6IC8g0JjQvNC/0YPQu9GM0YEgKEp1bXApCnBlZG1pciA9INCc0LjRgDog0KHQvtC30LTQsNGC0Ywg0LjQs9GA0L7QstC+0LUg0L7QutC90L4gKENyZWF0ZSBXaW5kb3cpCmNlaGNoYSA9INCf0YDQtdC00LzQtdGCOiDQr9Cx0LvQvtC60L4gKEFwcGxlKQpidWxpcGFjY2h1YSA9INCf0YDQtdC00LzQtdGCOiDQkdCw0L3QsNC9IChCYW5hbmEpCnR1cGVkID0g0J/RgNC10LTQvNC10YI6INCS0LjRiNC90Y8gKENoZXJyeSkKcGVrc3RhbmQgPSDQntCx0YrQtdC60YI6INCf0LvQsNGC0YTQvtGA0LzQsCAoUGxhdGZvcm0pCnBlZHZlcmEgPSDQn9GA0LXQtNC80LXRgjog0JPRgNGD0YjQsCAoUGVhcikKcGVkcmFkID0g0J/RgNC10LTQvNC10YI6INCS0LjQvdC+0LPRgNCw0LQgKEdyYXBlKQpnbGlta2EgPSDQn9GA0LXQtNC80LXRgjog0J/QtdGA0YHQuNC6IChQZWFjaCkKcG9uZWx0aWJ5YSA9INCf0YDQtdC00LzQtdGCOiDQk9C+0LvRg9Cx0LjQutCwIChCbHVlYmVycnkpCmxla3JvbCA9INCf0YDQtdC00LzQtdGCOiDQnNCw0L3Qs9C+IChNYW5nbykKRGInbCA9INCf0YDQtdC00LzQtdGCOiDQkNC/0LXQu9GM0YHQuNC9IChPcmFuZ2UpCmR1cmFrID0g0J/RgNC10LTQvNC10YI6INCa0L7QutC+0YEgKENvY29udXQpCmNoZWwgPSDQn9C10YDRgdC+0L3QsNC2OiDQmNCz0YDQvtC6IC8g0KHRgtC40LrQvNC10L0gKFBsYXllcikKdHVzYSA9INCi0YDRj9GB0LrQsCDQutCw0LzQtdGA0Ysg0LjQu9C4INC+0YLQtNC10LvRjNC90L7Qs9C+INC+0LHRitC10LrRgtCwL9GC0LXQutGB0YLQsCAoU2hha2UpCmxvZmEgPSDQmNCz0YDQsDog0J/RgNC40LHQsNCy0LjRgtGMINC+0YfQutC4IC8g0LfQtNC+0YDQvtCy0YzQtSAoQWRkIFN0YXQpClNla3NoYSA9INCU0LXQudGB0YLQstC40LU6INCW0LTQsNGC0YwgTiDRgdC10LrRg9C90LQgKFdhaXQpClBlZCA9INCU0LXQudGB0YLQstC40LU6INCh0L7Qt9C00LDRgtGMINC+0LHRitC10LrRgiAoU3Bhd24pCkRpcGF1dCA9INCU0LXQudGB0YLQstC40LU6INCf0LDRg9C30LAg0LIg0YbQtdC/0L7Rh9C60LUgKENoYWluIFBhdXNlKQpDaGVsSFAgPSDQmNC90YLQtdGA0YTQtdC50YE6INCf0L7Qu9C+0YHQutCwINC30LTQvtGA0L7QstGM0Y8gKEhQIEJhcikKQm9ta2wgPSDQodC60L7RgNC+0YHRgtGMINC00LLQuNC20LXQvdC40Y8gLyDRgtC10LzQvyAoU3BlZWQpClBla3RpayA9INCh0L7QsdGL0YLQuNC1OiDQn9GA0Lgg0L3QsNC20LDRgtC40Lgg0LrQu9Cw0LLQuNGI0LggKE9uIEtleSkKcHNrYSA9INCj0YHQu9C+0LLQuNC1OiDQldCh0JvQmCAoSWYpCnRvcHRvcCA9INCj0YHQu9C+0LLQuNC1OiDQotCeIChUaGVuKQp6b2dsID0g0KTQuNC30LjQutCwOiDQmtC+0LvQu9C40LfQuNGPINC/0YDQtdC00LzQtdGC0LAgKENvbGxpc2lvbikKbmV6b2dsID0g0KTQuNC30LjQutCwOiDQo9Cx0YDQsNGC0Ywg0LrQvtC70LvQuNC30LjRjiAoVW5jb2xsaWRlKQptdGEgPSDQnNC40YA6INCb0LjQvNC40YIg0L7QsdGK0LXQutGC0L7QsiAoT2JqZWN0IExpbWl0KQptaWRpcGVrID0g0J7QsdGK0LXQutGCOiDQnNGD0LfRi9C60LDQu9GM0L3QsNGPINC60LvQsNCy0LjQsNGC0YPRgNCwIC8g0J/QuNCw0L3QuNC90L4gKFBpYW5vKQpvbSA9INCX0LLRg9C6OiDQndC+0YLQsCDQlNC+IChOb3RlIERvKQpEaXAgPSDQlNC10LnRgdGC0LLQuNC1OiDQndCw0YfQsNGC0YwgLyDQt9Cw0L/Rg9GB0YLQuNGC0Ywg0YHQvtCx0YvRgtC40LUgKFN0YXJ0IEFjdGlvbikKcGUgPSDQl9Cy0YPQujog0J3QvtGC0LAg0JzQuCAoTm90ZSBNaSkKbGkgPSDQl9Cy0YPQujog0J3QvtGC0LAg0KTQsCAoTm90ZSBGYSkKbW8gPSDQl9Cy0YPQujog0J3QvtGC0LAg0KHQvtC70YwgKE5vdGUgU29sKQp0dSA9INCX0LLRg9C6OiDQndC+0YLQsCDQm9GPIChOb3RlIExhKQpqZSA9INCX0LLRg9C6OiDQndC+0YLQsCDQodC4IChOb3RlIFNpKQpTa3JpcGVkID0g0JfQstGD0Lo6INCh0YvQs9GA0LDRgtGMINC90L7RgtGDIChOb3RlKQpSZXBlZCA9INCb0L7Qs9C40LrQsDog0J/QvtCy0YLQvtGA0LjRgtGMINGB0YLRgNC+0LrRgyDRgSDQv9C10YDQstC+0LPQviBQZWQgKFJlcGVhdCBMaW5lKQpEcmFrYXcgPSDQnNC40YAgLyDQn9C10YDRgdC+0L3QsNC2OiDQndCw0YDQuNGB0L7QstCw0YLRjCDRgdCy0L7QtdCz0L4g0L/QtdGA0YHQvtC90LDQttCwIChDdXN0b20gSGVybykKRGlwYW50ID0g0KDQsNC30LzQtdGAOiDQv9C+0LTQvNC10L3QsCDQs9Cw0LHQsNGA0LjRgtC+0LIg0LrQvtGA0L7QsdC60LgKaXAgPSDQqNC40YDQuNC90LA6INC/0LDRgNCw0LzQtdGC0YAg0YjQuNGA0LjQvdGLIChpcD0xNjAwKQphbiA9INCS0YvRgdC+0YLQsDog0L/QsNGA0LDQvNC10YLRgCDQstGL0YHQvtGC0YsgKGFuPTcwMCkKa29qYWNoYSA9INCa0L7RgNC+0LHQutCwOiDQvNC10LvQvtC00LjRjyDQgdC70L7Rh9C60LAgKNC/0YDQuNC80LXRgCkKUGVrYmF0Y2ggPSDQntCx0YrQtdC60YI6INCS0LXRgNGC0LjQutCw0LvRjNC90LDRjyDRgdGC0LXQvdC60LAgKFdhbGwpCktyb2xQZWMgPSDQktC40LTQtdC+0YDQtdC00LDQutGC0L7RgCDQuCDQt9Cw0L/QuNGB0Ywg0Y3QutGA0LDQvdCwIChQZWQgS3JvbFBlYykKVmFteiA9INCe0L/QtdGA0LDRgtC+0YA6INCf0YDQuNC80LXQvdC40YLRjCDQvdCwINCy0YHQtSAoQXBwbHkgQWxsKQpUaWtCaXMgPSDQotCw0LnQvNC10YA6INCe0LHRgNCw0YLQvdGL0Lkg0L7RgtGB0YfRkdGCIChDb3VudGRvd24pCmtyaXBwZWQgPSDQmtC+0YDQvtCx0LrQsDog0YHQutGA0LjQvNC10YAg0LjQu9C4INC60LDRgNGC0LjQvdC60LAgKEJveCkKUGtvYWYgPSDQntCx0YrQtdC60YI6INCk0L7QvdCw0YDQuNC6INC30LAg0LrRg9GA0YHQvtGA0L7QvCAoRmxhc2hsaWdodCkKc1Bla3RyID0g0KHRgtC40LvRjDog0JjQt9C80LXQvdC40YLRjCDRhtCy0LXRgiAoQ29sb3IpCktrID0g0JzQvtC00LjRhNC40LrQsNGC0L7RgDog0JIg0YLQtdC60YPRidC10Lkg0YHRgtGA0L7QutC1IChMaW5lIFNjb3BlKQpQYXNsb3AgPSDQodC70L7QuTogMkQt0L/QvtGA0Y/QtNC+0Log0L7RgtGA0LjRgdC+0LLQutC4IChMYXllcikKZHQgPSDQn9C+0LLQvtGA0L7Rgjog0YPQs9C+0Lsg0L3QsNC60LvQvtC90LAg0L7QsdGK0LXQutGC0LAg0LIg0LPRgNCw0LTRg9GB0LDRhQpQYWNoa2EgPSDQmtC+0L3RgtC10LnQvdC10YAg0LrQvtC00LA6INGB0LrRgNGL0LLQsNC10YIg0LHQvtC70YzRiNC+0Lkg0LHQu9C+0Log0LrQvtC80LDQvdC0INCy0L3Rg9GC0YDQuCDRj9GA0LvRi9C60LAgUGVkIFBhY2hrYQpIYW1hbCA9INCQ0L3QuNC80LDRhtC40Y86INCf0LvQsNCy0L3QvtC1INC40LfQvNC10L3QtdC90LjQtSDRgNCw0LfQvNC10YDQsCDQtNC+IFtpcCBhbl0g0Lgg0L/QvtC30LjRhtC40LgKUGVrdGluID0g0JTQvtCx0LDQstC40YLRjCAvINCf0YDQuNCx0LDQstC40YLRjCAoQWRkKQprcm9scGVkID0g0KTQvtC9IC8g0JbQuNCy0L7QuSDQmNCYOiDQo9C80L3Ri9C1INCw0L3QuNC80LjRgNC+0LLQsNC90L3Ri9C1INCy0L7RgNC+0L3RiyAoQUkgQmlyZHMpCmRpcGF1dCA9INCf0LDRg9C30LAg0LIg0YbQtdC/0L7Rh9C60LUg0LrQvtC80LDQvdC0IChXYWl0IC8gRGVsYXkpCmx5c2luYSA9INCX0LDQutGA0YPQs9C70LXQvdC40LU6INC/0LDRgNCw0LzQtdGC0YAg0YDQsNC00LjRg9GB0LAg0YPQs9C70L7QsiAoQmV2ZWwpClJlY1BlayA9INCc0LXQtNC40LA6INCU0L7QsdCw0LLQuNGC0Ywg0LrQsNGA0YLQuNC90LrRgyAvINCy0LjQtNC10L4gKEFkZCBNZWRpYSkKZGkgPSDQl9Cy0YPQujog0J3QvtGC0LAg0KDQtSAoTm90ZSBSZSkKUGVkIENoZWxIUCBIe2hwfVAgW3t4fSB7eX1dIGRpcGF1dCAoe3NlY30pIFBpZCB7dGFyZ2V0fSA9INCh0L7Qt9C00LDQvdC40LUgQ2hlbEhQINGB0L4ge2hwfSDQtdC00LjQvdC40YbQsNC80Lgg0LfQtNC+0YDQvtCy0YzRjyDQv9C+INC60L7QvtGA0LTQuNC90LDRgtCw0LwgW3t4fSB7eX1dINC4INGD0LTQsNC70LXQvdC40LUge3RhcmdldH0g0YfQtdGA0LXQtyAoe3NlY30pINGB0LXQutGD0L3QtApQZWQgQ2hlbEhQIEh7aHB9UCBbe3h9IHt5fV0gZGlwYXV0ICh7c2VjfSkgUGlkIHt0YXJnZXR9ID0g0KHQvtC30LTQsNC90LjQtSBDaGVsSFAg0YHQviB7aHB9INC10LTQuNC90LjRhtCw0LzQuCDQt9C00L7RgNC+0LLRjNGPINC/0L4g0LrQvtC+0YDQtNC40L3QsNGC0LDQvCBbe3h9IHt5fV0g0Lgg0YPQtNCw0LvQtdC90LjQtSB7dGFyZ2V0fSDRh9C10YDQtdC3ICh7c2VjfSkg0YHQtdC60YPQvdC0CkRpcCBEZWtwZWQgdHVzYSB7cG93ZXJ9ICh7c2VjfSkgPSDRgtGA0Y/RgdC60LAg0LLRgdC10LPQviDQvtC60L3QsCDQvdCwINGN0LrRgNCw0L3QtSDQvNC+0YnQvdC+0YHRgtGM0Y4ge3Bvd2VyfSDQsiDRgtC10YfQtdC90LjQtSAoe3NlY30pINGB0LXQutGD0L3QtApEaXAgdHVzYSB7dGFyZ2V0fSB7cG93ZXJ9ICh7c2VjfSkgPSDRgtGA0Y/RgdC60LAg0L7QsdGK0LXQutGC0LAge3RhcmdldH0g0LzQvtGJ0L3QvtGB0YLRjNGOIHtwb3dlcn0g0LIg0YLQtdGH0LXQvdC40LUgKHtzZWN9KSDRgdC10LrRg9C90LQKRGlwIHR1c2Ege3Bvd2VyfSAoe3NlY30pID0g0YLRgNGP0YHQutCwINC80LjRgNCwINC80L7RidC90L7RgdGC0YzRjiB7cG93ZXJ9INCyINGC0LXRh9C10L3QuNC1ICh7c2VjfSkg0YHQtdC60YPQvdC0ClBlZCBUaWtCaXMge3NlY30gW3t4fSB7eX1dID0g0YHQvtC30LTQsNGC0Ywg0L/RgNGP0LzQvtC5INGB0LXQutGD0L3QtNC+0LzQtdGAINC+0YIgMCDQtNC+IHtzZWN9INCyINC60L7QvtGA0LTQuNC90LDRgtCw0YUgW3t4fSB7eX1dClBlZCBUaWtCaXMge3NlY30tIFt7eH0ge3l9XSA9INGB0L7Qt9C00LDRgtGMINC+0LHRgNCw0YLQvdGL0Lkg0L7RgtGB0YfRkdGCINC+0YIge3NlY30g0LTQviAwINCyINC60L7QvtGA0LTQuNC90LDRgtCw0YUgW3t4fSB7eX1dClNla3NoYSAoNykgUGVkIENoZWxIcCBIe2hwfVAgW3t4fSB7eX1dIHBza2EgUGVkIENoZWwgMjAgdG9wIHRvcCAtQ2hlbEhQIEg4MFAtIFBlZG1pciBQZWQgQ2hlbCBEaXAgU2Vrc2hhICgxMCkgdHVzYSA0ICg1KSBEZWtwZWQgdHVzYSBDaGVya251dCBTZWtzaGEgKDEwKSBEaXAgdHVzYSA0ICg1KSBkaXBhdXQgKDMpIERpcCBEZWtwZWQgdHVzYSA0ICg2KSBQZWQgVGlrQmlzIDYwIFt7eH0ge3l9XSA2MC0gUGVkIENoZWwgRGlwYW50IGlwIDYwIGFuIDkwIGR0IDE1ID0g0JHQsNC30LAuINC60L7QvtGA0LTQuNC90LDRgtGLLiDRgdC+0LfQtNCw0L3QuNC1INGA0LDQt9C80LXRgNGC0YDRj9GB0LrQsCDRjdC60YDQsNC90LAg0Lgg0YDQuNGB0L7QstCw0L3QuNC1INGH0LXQu9C+0LIKU2Vrc2hhID0g0JbQtNCw0YLRjCAoTikg0L/QtdGA0LXQtCDQv9C+0Y/QstC70LXQvdC40LXQvAoyMCA9INC60L7Qu9C40YfQtdGB0YLQstC+INGH0LXQu9C+0LIg0LXRgdC70Lgg0L/QuNGI0LXRgtGM0YHRjyDQv9C+0YHQu9C1IENoZWwKVGlrQmlzID0g0LTQvtCx0LDQstC70Y/QtdGCINGC0LDQudC80LXRgCDQuNC70Lgg0L7QsdGA0LDRgtC90YvQuSDQvtGC0YHRh9C10YIg0LIg0LjQs9GA0L7QstC+0LUg0L7QutC90L4uCnBla3N0YW5kID0g0L/Qu9Cw0YLRhNC+0YDQvNCwICjQs9C+0YDQuNC30L7QvdGC0LDQu9GM0L3QsNGPKQpQaWQgPSDRg9C00LDQu9C40YLRjCDQvtCx0YrQtdC60YIKYW4gPSDQstGL0YHQvtGC0LAKMTUgPSDQtdGB0LvQuCDQv9C+0YHQu9C1IGR0INGC0L4g0LfQvdCw0LzQtdC90YPQtdGCINGD0LPQvtC7INC90LDQutC70L7QvdCwCkRpcCA9INCd0LDRh9C40L3QsNC10YIsINC30LDQv9GD0YHQutCw0LXRgiDQtNC10LnRgdGC0LLQuNC1ICjQv9GA0L7RhtC10YHRgSkKUGVkbWlyID0g0YHQvtC30LTQsNC10YIg0LzQuNGALiDQvtCx0YvRh9C90L4g0L/QvtGB0LvQtSDQvdC10LPQviDQv9C40YjRg9GCINGA0LDQt9C80LXRgCDQvNC40YDQsCDQvdCw0L/RgNC40LzQtdGAIFBlZG1pciAyNTAgMTUwCnBza2EgPSDQo9GB0LvQvtCy0LjQtSAo0JXRgdC70LgpCmR0ID0g0YPQs9C+0Lsg0L3QsNC60LvQvtC90LAKUGVkID0g0YHQvtC30LTQsNGC0Ywg0L7QsdGK0LXQutGCCkNoZWwgPSDQodC+0LfQtNCw0LXRgiDQsiBQZWRtaXIg0YfQtdC70L7QstC10YfQutCwCnBla2JhdGNoID0g0L/Qu9Cw0YLRhNC+0YDQvNCwICjQstC10YDRgtC40LrQsNC70YzQvdCw0Y8pClsyNTAgMTUwXSA9INC60L7QvtGA0LTQuNC90LDRgtGLIFtYIFldCjYwID0g0YLQsNC50LzQtdGAINC+0YIgMCDQtNC+IDYwINGB0LXQutGD0L3QtApEZWtwZWQgPSDRgtGA0Y/RgdC60LAg0Y3QutGA0LDQvdCwIFdpbmRvd3MKNjAtID0g0L7QsdGA0LDRgtC90YvQuSDQvtGC0YHRh9C10YIg0L7RgiA2MCDQtNC+IDAg0YHQtdC60YPQvdC0Ckg4MFAgPSDQmtC+0LvQuNGH0LXRgdGC0LLQviDQt9C00L7RgNC+0LLRjNGPIDgwCjQgPSDQtdGB0LvQuCDQv9C40YjQtdGC0YzRgdGPINC/0L7RgdC70LUgdHVzYSDRgtC+INC+0LfQvdCw0YfQsNC10YIg0LzQvtGJ0L3QvtGB0YLRjCDRgSDQutC+0YLQvtGA0L7QuSDRgtGA0Y/RgdC10YLRjNGB0Y8g0Y3QutGA0LDQvQppcCA9INGI0LjRgNC40L3QsAp0dXNhID0g0KLRgNGP0YHQutCwINGN0LrRgNCw0L3QsCDQuNC70Lgg0L7Qv9GA0LXQtNC10LvQtdC90L3QvtCz0L4g0L7QsdGM0LXQutGC0LAgKNC+0LHRjNC10LrRgtC+0LIpCkNoZWxIUCA9INC/0L7Qu9C+0YHQutCwINC30LTQvtGA0L7QstGM0Y8KZGlwYXV0ID0g0LLRgNC10LzQtdC90L3QsNGPINC/0LDRg9C30LAg0LIg0YHRgtGA0L7QutC1Cig1KSA9INCy0YDQtdC80Y8g0LTQtdC50YHRgtCy0LjRjyDRjdGE0YTQtdC60YLQsAotQ2hlbEhQIEg4MFAtID0g0KPRgdC70L7QstC40LU6INC10YHQu9C4INCy0L3Rg9GC0YDQuCAtLi4uLSDRgdGA0LDQsdC+0YLQsNC70L4sINCy0YvQv9C+0LvQvdC40YLRjCDRgtC+INGH0YLQviDQv9C+0YHQu9C1IHRvcCB0b3AKQ2hlbEhwID0g0L/QvtC70L7RgdC60LAg0LfQtNC+0YDQvtCy0YzRjwo5MCA9INC10YHQu9C4INC/0L7RgdC70LUgYW4g0YLQviDQvtCx0L7Qt9C90LDRh9Cw0LXRgiDQutCw0LrQsNGPINCy0YvRgdC+0YLQsApuZXpvZ2wgPSDQvtGC0LrQu9GO0YfQsNC10YIg0LrQvtC70LvQuNC30LjRjiDQv9GA0LXQtNC80LXRgtCwICjQv9GA0LXQtNC80LXRgiDRgdGC0LDQvdC+0LLQuNGC0YzRgdGPINC/0YDQvtC30YDQsNGH0L3Ri9C8KQpbMzUwIDI2MF0gPSDQsiDRgdC70YPRh9Cw0LUg0LXRgdC70LggVGlrYmlzINGC0L4g0Y3RgtC+INC60L7QvtGA0LTQuNC90LDRgtGLINCz0LTQsCDQsdGD0LTQtdGCINGC0LDQudC80LXRgCDQvdCw0YXQvtC00LjRgtGM0YHRjyDQsiBQZWRtaXIKem9nbCA9INC60L7Qu9C70LjQt9C40Y8gKNC/0YDQtdC00LzQtdGCINGB0YLQsNC90L7QstC40YLRjNGB0Y8g0L3QtdC/0YDQvtGF0L7QtNC40LzRi9C8KQpEaXBhbnQgPSDRgNCw0LfQvNC10YAg0YfQtdCz0L4g0LvQuNCx0L4uINC10YHQu9C4INC/0LjRiNC10YLRjNGB0Y8gRGlwYW50IDUg0YLQviDQt9C90LDRh9C40YIgNSDRgNCw0LfQvNC10YAg0LXRgdC70Lgg0L/RgNC+0YHRgtC+IERpcGFudCDRgtC+IDEg0YDQsNC30LzQtdGACnRvcCB0b3AgPSDRg9GB0LvQvtCy0LjQtSAo0KLQnikg0L/QuNGI0LXRgtGM0YHRjyDQsiDRgdCy0Y/Qt9C60LUg0YEgUHNrYSAo0LXRgdC70LgpCkgxMDBQID0g0LfQvdCw0YfQtdC90LjQtSDQt9C00L7RgNC+0LLRjNGPCig3KSA9INGB0LrQvtC70YzQutC+INGB0LXQutGD0L3QtCDQttC00LDRgtGMLiDQsiDRgdC70YPRh9Cw0LUg0LXRgdC70Lgg0L/QvtGB0LvQtSBkaXBhdXQKbG9mYSA9INCX0LTQvtGA0L7QstGM0LUg0LjQs9GA0L7QutCwLiDQt9C00L7RgNC+0LLRjNC1INGH0LXQs9C+INGC0L4g0LXRidC1Ci00NSA9INC10YHQu9C4INC/0LjRiNC10YLRjNGB0Y8g0L/QvtGB0LvQtSBsb2ZhINGC0L4g0L7RgtC90LjQvNCw0LXRgiAtNDUg0LfQtNC+0YDQvtCy0YzRjyDQsiDQtNCw0L3QvdC+0Lwg0YHQu9GD0YfQsNC1INGDIGNoZWwKKzIwID0g0LXRgdC70Lgg0L/QuNGI0LXRgtGM0YHRjyDQv9C+0YHQu9C1IGxvZmEg0YLQviDQtNC+0LHQsNCy0LvRj9C10YIg0L/QtdGA0YHQvtC90LDQttGDICsyMCDQuiDQt9C00L7RgNC+0LLRjNGOClBla3RpbiA9INC00L7QsdCw0LLQuNGC0YwuINC00L7QsdCw0LLQu9GP0LXRgiDRh9GC0L4g0YLQviDQuiDRh9C10LzRgyDRgtC+LiDQuNC70Lgg0L/RgNC+0YHRgtC+INC00L7QsdCw0LLQu9GP0LXRggpwZWtzdGFuZCBwZWtiYXRjaCBQZWQgUGVkIHpvZ2wgbmV6b2dsIGtyaXBlayBrcmlwZWsgPSDQmtC+0LvQu9C40LfQuNGPCnBlcmRpYSA9INCY0LTRgtC4INCy0L/QtdGA0LXQtC4g0LXRgdC70Lgg0LIgMtCUINC90L4g0L3QsNC/0YDQsNCy0L4uINC10YHQu9C4IDPQlCDRgtC+INCy0L/QtdGA0LXQtAp2cGVrcmlkID0g0LjQtNGC0Lgg0L3QsNC30LDQtC4g0LXRgdC70LggMtC0INGC0L4g0L3QsNC70LXQstC+LiDQtdGB0LvQuCAz0LQg0YLQviDQvdCw0LfQsNC0CnByaXNlbCA9INC/0YDQuNGB0LXRgdGC0YwuINC/0LXRgNGB0L7QvdCw0LYg0YHQsNC00LjRgtGM0YHRjyDQvdCwINC60L7RgNGC0L7Rh9C60LguINC40LvQuCDQsiDQtNGA0YPQs9GD0Y4g0L/QvtC30YMg0LTQu9GPINC/0YDQuNGB0LXQstCwCmJpcyA9INGI0LDRgC4g0LrRgNGD0LMKVmFteiA9INC90LDQutC70LDQtNGL0LLQsNC10YIg0L/QsNGA0LDQvNC10YLRgCDQvdCwINCS0KHQgS4g0L7QsdGM0LXQutGC0Ysg0LrQvtGC0L7RgNGL0LUg0L/QuNGI0LDRgtGM0YHRjyDQv9C+0YHQu9C1INGN0YLQvtCz0L4g0YHQu9C+0LLQsC4g0LXRgdC70Lgg0L/QuNGI0LXRgtGM0YHRjyDQsiDRgdGC0YDQvtC60LUuINGC0L7QtdGB0YLRjCAyINGA0LDQty4g0YLQviDQv9GA0LjQtNCw0LXRgiDQv9Cw0YDQsNC80LXRgtGAINGC0L7Qu9GM0LrQviDQsiDRjdGC0L7QuSDRgdGC0YDQvtC60LUKc1Bla3RyID0g0LTQvtCx0LDQstC40YLRjCDRhtCy0LXRgi4g0L7QsdGP0LfQsNGC0LXQu9GM0L3QviDQv9C40YjQtdGC0YzRgdGPINGC0L7Qu9GM0LrQviDRgtCw0Logc1Bla3RyINC4INC90LjQutCw0Log0LjQvdCw0YfQtQptYWdwZWR5ID0g0LTQsNC10YIg0LLQvtC30LzQvtC20L3QvtGB0YLRjCDQv9C+0LTQvtCx0YDQsNGC0YwuINC90LDQv9GA0LjQvNC10YAg0L/RgNC10LTQvNC10YIg0YEg0L/QvtC70LAKcGtvYWYgPSDRhNC+0L3QsNGA0LjQui4g0L7RgdCy0LXRidCw0LXRgiDRgtC10YDRgNC40YLQvtGA0LjRjgprYXBhID0g0LLRi9C60LvRjtGH0LjRgtGMCmtvamEgPSDQstC60LvRjtGH0LjRgtGML09OCnJpZHN0b2YgPSDRgdCy0LXRggpwb3BpdCA9INC/0YDQuCDQvdCw0LbQsNGC0LjQuCDQutC70LDQstC40YjQuApkaW1wbGUgPSDQv9GA0Lgg0L/QvtCy0YLQvtGA0L3QvtC8INC90LDQttCw0YLQuNC4INC60LvQsNCy0LjRiNC4CnBla2p1bXAgNCBDaGVsIFBla3RpbiBwZWtqdW1wIChTcGFzZSkgKCBQZWt0aW4gcGVyZGlhIHZwZWtyaWQgcHJpc2VsIENoZWwgUGVrdGluIHByaXNlbCBQZWt0aW4gKCApIHBlcmRpYSBQZWt0aW4gKCApIHZwZWtyaWQgUGVrdGluICggKCApIFBla3RpbiBDaGVsIHBlcmRpYSBwZXJkaWEgUGVrdGluICggKSApIFBla3RpbiBDaGVsIHZwZWtyaWQgUGVrdGluICggKCApIG1hZ3BlZHkgQ2hlbCBQZWt0aW4gUGVrdGluICggKSBQZWQgcGtvYWYgW3t4fSB7eX1dIHBrb2FmIHBrb2FmIFBla3RpbiAoICkga2FwYSBrb2phIHJpZHN0b2YgKEYpIHBrb2FmIGtvamEga2FwYSBwb3BpdCBkaW1wbGUgcHNrYSA9INCj0L/RgNCw0LLQu9C10L3QuNC1INC/0LXRgNGB0L7QvdCw0LbQtdC8CkdyYW5kID0g0YDRg9C60LAg0L/QtdGA0YHQvtC90LDQttCwICjRgtC+0YfQutCwINC60YDQtdC/0LvQtdC90LjRjyDQv9GA0LXQtNC80LXRgtC+0LIpCktyb3BpZCA9INC/0YDQuNC60YDQtdC/0LjRgtGMINC+0LHRitC10LrRgiDQuiDRgNGD0LrQtSDQuNC70Lgg0LTRgNGD0LPQvtC80YMg0L7QsdGK0LXQutGC0YMKLVBla3RpbiBwa29hZi0gPSDQv9C+0LTQvtCx0YDQsNC9INGE0L7QvdCw0YDQuNC6Ci1DaGVsIG1hZ3BlZHkgcGtvYWYgWzIwMCAxMF0tID0g0L/QtdGA0YHQvtC90LDQtiDQv9C+0LTQvtCx0YDQsNC7INGE0L7QvdCw0YDQuNC6INC90LAg0Y3RgtC40YUg0LrQvtC+0YDQtNC40L3QsNGC0LDRhQpLcm9waWQgPSDQutGA0LXQv9C40YIg0Log0YfQtdC80YMg0LvQuNCx0L4KR3JhbmQgPSDRgNGD0LrQsCAo0L/RgNCw0LLQsNGPKQpQZWt0aW4gbG9mYSArMjAgLTQ1IFZhbXogcGVrc3RhbmQgc1Bla3RyICNGRkE1MDAgcGVrc3RhbmQgem9nbCBWYW16IEJvbWtsIEJvbWtsIENoZWwgNSBIYW1hbCBIYW1hbCBDaGVsIEJvbWtsIDUgKENoZWwgQm9ta2wgMTUgKDUpKSBQZWtiYXRjaCBEaXBhbnQgaXAgMTAwIGFuIDIwMCBIYW1hbCBQZWQgKFBla2JhdGNoIERpcGFudCAyIGlwIDIwMCBhbiAzMDAgKDEwKSkgcHNrYSAtcGVyZGlhIFBla3RpbihEKS0gQ2hlbCBbe3h9IHt5fV0gQm9ta2wgNSBIYW1hbCAoQ2hlbCBCb21rbCAxNSAoMikgKSB0b3AgdG9wIEdyb3cgR3Jvdy8xID0gMCBwc2thIC1iaXMvMSBbMTQwMCA0OV0tIEdyb3cvMSA9IEdyb3cvMSArIDEgZGlwYXV0ICgwLjEpIFBpZCBwcmludCBkaXBhdXQgKDAuMSkgUGVkIHByaW50ICJHcm93LzE6R3Jvdy8yIiBbe3h9IHt5fV0gRGlwYW50IDE1IFBhc2xvcCB7NH0gZGlwYXV0ICgwLjUpIFBlZCBiaXMvMSB6b2dsIFt7eH0ge3l9XSBEaXBhbnQgaXAgMjUgYW4gMjUgUGFzbG9wIHsyfSB0b3AgdG9wIHBza2EgLUNoZWwgcGVyZGlhIERyYWsgfj4gYmlzLzEtIERpcCBiaXMvMSBwZXJkaWEgQm9ta2wgNSB0b3AgdG9wIH4+IGpib3UgW3t4fSB7eX1dIFZhbXogcHJpbnQgRGlwYW50IDQgc1Bla3RyICNGRjAwMDAgU3Bla2xvIEhhbWFsIChSZWNwZWsgWzY1MCAzNzNdIFNwZWtsbyAxMDAlICgyKSApIFBzaWFudW5hIChNZW51KSBwc2thIC1Lb2phY2hhICLQmNCT0KDQkNCi0KwiLSBEaXAgUHNpYW51bmEgKNCX0LDQs9GA0YPQt9C60LApIHRvcCB0b3AgS29qYWNoYSBrcm93YSBSQ2hlZCBSQ2hlZCBTcGVrbG8gNTAlIFJDaGVkIDE1IExvdmlsb2YgcHNrYSAtcGVrc3RhbmQvMSB+PiBiaXMvMS0gYmlzLzEgamJvdSBMb3ZpbG9mIFt7eH0ge3l9XSB0b3AgdG9wIDEgMiBeIExvdmlsb2YgPSDQpNC40LfQuNC60LAuINCd0LDRh9Cw0LvQviDQv9C+0LvQvtC20LXQvdC+CnBza2EgLXBlcmRpYSBQZWt0aW4oRCkga29qYS0gc2Vrc2hhICgyKSB2YW16IGNoZWwgQm9ta2wgMTUgdmFyeXNoIHZhbXogY2hlbCBCb21rbCA1IHRvcCB0b3AgcHNrYSAtcGVyZGlhIFBla3RpbihEKSBrb2phLSBIYW1hbCAodmFteiBjaGVsIEJvbWtsIDE1ICgyKSApIHZhcnlzaCB2YW16IGNoZWwgQm9ta2wgNSB0b3AgdG9wIEJvbWtsIDUgUGVrdGluIENoZWwgbWFncGVkeSBQZWt0aW4oTE1CKSBwZWtzdGFuZC80IHBza2EgLVBla3RpbihMTUIpIHBla3N0YW5kLzQtIFBpZCBwZWtzdGFuZC80IHBza2EgLVBla3RpbihMTUIpIHBla3N0YW5kLzQtIERpcG1hIGtyaXBlayB0b3AgdG9wIHRvcCB0b3AgcHNrYSAtUGVrdGluKExNQikgcGVrc3RhbmQvNC0gcGVyZGlhIGtyaXBlayBwc2thIC1QZWt0aW4oTE1CKSBwZWtzdGFuZC80LSB2cGVrcmlkIHRvcCB0b3AgdG9wIHRvcCA9INCU0L7QsdCw0LLQu9C10L3QuNC1INC4INGD0YHQu9C+0LLQuNGP').decode('utf-8')
DEFAULT_CODE = 'Pedmir 900 600\nPed Chel [100 60] Dipant 1 Bomkl 5\nPed bis/1 [450 400] ip 20 an 20 jbou [ip 550] RChed 14 (sPektr #f97316)\n'

class PekapCloudWindow(QWidget):
    linker = None
    def __init__(self):
        super().__init__()
        self.setWindowTitle('PEKAP')
        self.resize(760, 500)
        self.setStyleSheet('background:#000000;color:#ffffff;font-family:Consolas;')
        lay = QVBoxLayout(self)
        top = QHBoxLayout()
        b_run = QPushButton('▶ ЗАПУСТИТЬ МИР')
        b_run.setStyleSheet('background:#ffffff;color:#000000;font-weight:bold;font-size:13px;padding:7px 14px;border:none;')
        b_dict = QPushButton('СЛОВА И СОЗВЕЗДИЯ')
        b_dict.setStyleSheet('background:#111111;color:#ffffff;font-size:13px;padding:7px 12px;border:1px solid #ffffff;')
        b_clr = QPushButton('Очистить')
        b_clr.setStyleSheet('background:#111111;color:#ffffff;font-size:13px;padding:7px 10px;border:1px solid #ffffff;')
        b_run.clicked.connect(self.run_world)
        b_dict.clicked.connect(self.open_dict)
        b_clr.clicked.connect(lambda: self.code_txt.clear())
        top.addWidget(b_run); top.addWidget(b_dict); top.addStretch(); top.addWidget(b_clr)
        lay.addLayout(top)
        self.code_txt = QPlainTextEdit()
        self.code_txt.setStyleSheet('background:#080808;color:#ffffff;font-size:14px;border:1px solid #333333;padding:8px;')
        self.hl = PekapSyntaxHighlighter(self.code_txt.document(), self)
        self.code_txt.setPlainText(DEFAULT_CODE.strip())
        lay.addWidget(self.code_txt)
        self.worlds = []
        self.dict_win = None
    def get_rules(self):
        return [[x.strip() for x in l.split('=', 1)] for l in ACTUAL_RULES.splitlines() if '=' in l]
    def run_world(self):
        w = PekapWorld(self.code_txt.toPlainText(), self.get_rules())
        w.show()
        self.worlds.append(w)
    def open_dict(self):
        self.dict_win = QWidget()
        self.dict_win.setWindowTitle('PEKAP — СЛОВА И СОЗВЕЗДИЯ')
        self.dict_win.resize(680, 460)
        self.dict_win.setStyleSheet('background:#000000;color:#ffffff;font-family:Consolas;')
        dl = QVBoxLayout(self.dict_win)
        dt = QPlainTextEdit(); dt.setReadOnly(True)
        dt.setStyleSheet('background:#080808;color:#ffffff;font-size:12px;border:1px solid #333333;padding:8px;')
        dt.setPlainText(ACTUAL_RULES)
        dl.addWidget(dt)
        self.dict_win.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = PekapCloudWindow()
    win.show()
    sys.exit(app.exec())
