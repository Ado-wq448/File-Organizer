import shutil
import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
from datetime import datetime, timedelta
import threading

# ═══════════════════════════════════════════
#              قاموس اللغات
# ═══════════════════════════════════════════
LANGUAGES = {
    "العربية": {
        "flag": "🇸🇦",
        "app_title":       "📁 منظم الملفات",
        "header_title":    "📁 منظم الملفات التلقائي",
        "header_sub":      "رتّب ملفاتك — وارجع عنها بضغطة واحدة",
        "btn_choose":      "📂  اختر مجلداً",
        "no_folder":       "لم يتم اختيار مجلد بعد",
        "btn_preview":     "🔍  معاينة",
        "btn_organize":    "🚀  رتّب الآن!",
        "btn_undo":        "↩️  تراجع",
        "btn_settings":    "⚙️  الإعدادات",
        "tab_main":        "🏠 الرئيسية",
        "tab_search":      "🔍 بحث",
        "sched_title":     "🕐 الجدولة التلقائية",
        "sched_every":     "كل",
        "sched_hours":     "ساعة يرتب تلقائياً",
        "btn_start":       "▶  تشغيل",
        "btn_stop":        "⏹  إيقاف",
        "status_label":    "الحالة:",
        "status_on":       "🟢 يعمل",
        "status_off":      "⚫ متوقف",
        "next_run":        "التشغيل القادم:",
        "log_title":       "سجل العمليات",
        "warn_no_folder":  "اختر مجلداً أول! 📂",
        "warn_hours":      "أدخل عدد ساعات صحيح (مثلاً 1 أو 0.5)",
        "confirm_org":     "بترتب الملفات في:\n{folder}\n\nتكمل؟",
        "confirm_undo":    "بترجع كل ملف لمكانه الأصلي؟\n\nتكمل؟",
        "confirm_title":   "تأكيد",
        "undo_title":      "تراجع",
        "done_title":      "🎉 خلصنا!",
        "done_msg":        "تم ترتيب {count} ملف بنجاح!",
        "undo_done_title": "↩️ تم التراجع",
        "undo_done_msg":   "رجعنا {count} ملف لمكانه!",
        "no_undo":         "لا يوجد سجل تراجع لهذا المجلد",
        "log_preview":     "🔍 معاينة — {count} ملف سيُرتَّب",
        "log_organized":   "✅ تم ترتيب {count} ملف!",
        "log_undo":        "↩️ تم التراجع — {count} ملف رُدَّ",
        "log_auto":        "🕐 تلقائي ({time}) — رُتِّب {count} ملف",
        "log_moved":       "✅ {name}  ←  {cat}",
        "log_restored":    "↩️ {name}  →  {parent}/",
        "log_missing":     "⚠️ {name} مو موجود، تجاوزنا",
        "log_summary":     "{label} — {count} ملف",
        "log_sim":         "🔍 محاكاة",
        "log_done":        "🎉 تم",
        "log_undo_sum":    "↩️ تم الرجوع — {count} ملف رُدَّ لمكانه",
        "settings_title":  "⚙️ الإعدادات",
        "lang_label":      "اللغة / Language",
        "btn_save":        "💾  حفظ",
        "btn_cancel":      "إلغاء",
        "next_run_none":   "—",
        "search_placeholder": "اكتب اسم الملف...",
        "btn_search":      "🔍  ابحث",
        "search_in":       "البحث في المجلدات الفرعية أيضاً",
        "search_results":  "النتائج",
        "search_found":    "✅ وُجد {count} ملف",
        "search_none":     "❌ لا توجد نتائج",
        "search_no_folder":"اختر مجلداً أولاً من التبويب الرئيسي!",
        "open_location":   "📂 فتح المجلد",
        "col_name":        "اسم الملف",
        "col_size":        "الحجم",
        "col_path":        "المسار",
    },
    "English": {
        "flag": "🇬🇧",
        "app_title":       "📁 File Organizer",
        "header_title":    "📁 Auto File Organizer",
        "header_sub":      "Sort your files — undo with one click",
        "btn_choose":      "📂  Choose Folder",
        "no_folder":       "No folder selected yet",
        "btn_preview":     "🔍  Preview",
        "btn_organize":    "🚀  Organize Now!",
        "btn_undo":        "↩️  Undo",
        "btn_settings":    "⚙️  Settings",
        "tab_main":        "🏠 Main",
        "tab_search":      "🔍 Search",
        "sched_title":     "🕐 Auto Scheduler",
        "sched_every":     "Every",
        "sched_hours":     "hour(s) organize automatically",
        "btn_start":       "▶  Start",
        "btn_stop":        "⏹  Stop",
        "status_label":    "Status:",
        "status_on":       "🟢 Running",
        "status_off":      "⚫ Stopped",
        "next_run":        "Next run:",
        "log_title":       "Operation Log",
        "warn_no_folder":  "Please choose a folder first! 📂",
        "warn_hours":      "Enter a valid number of hours (e.g. 1 or 0.5)",
        "confirm_org":     "Organize files in:\n{folder}\n\nContinue?",
        "confirm_undo":    "Return all files to their original location?\n\nContinue?",
        "confirm_title":   "Confirm",
        "undo_title":      "Undo",
        "done_title":      "🎉 Done!",
        "done_msg":        "{count} files organized successfully!",
        "undo_done_title": "↩️ Undo Complete",
        "undo_done_msg":   "{count} files returned to original location!",
        "no_undo":         "No undo log found for this folder",
        "log_preview":     "🔍 Preview — {count} files will be sorted",
        "log_organized":   "✅ Organized {count} files!",
        "log_undo":        "↩️ Undo complete — {count} files restored",
        "log_auto":        "🕐 Auto ({time}) — organized {count} files",
        "log_moved":       "✅ {name}  →  {cat}",
        "log_restored":    "↩️ {name}  →  {parent}/",
        "log_missing":     "⚠️ {name} not found, skipped",
        "log_summary":     "{label} — {count} files",
        "log_sim":         "🔍 Preview",
        "log_done":        "🎉 Done",
        "log_undo_sum":    "↩️ Undo complete — {count} files restored",
        "settings_title":  "⚙️ Settings",
        "lang_label":      "Language / اللغة",
        "btn_save":        "💾  Save",
        "btn_cancel":      "Cancel",
        "next_run_none":   "—",
        "search_placeholder": "Type file name...",
        "btn_search":      "🔍  Search",
        "search_in":       "Search in subfolders too",
        "search_results":  "Results",
        "search_found":    "✅ Found {count} file(s)",
        "search_none":     "❌ No results found",
        "search_no_folder":"Choose a folder first from the Main tab!",
        "open_location":   "📂 Open Location",
        "col_name":        "File Name",
        "col_size":        "Size",
        "col_path":        "Path",
    },
    "Français": {
        "flag": "🇫🇷",
        "app_title":       "📁 Organisateur",
        "header_title":    "📁 Organisateur de Fichiers",
        "header_sub":      "Triez vos fichiers — annulez en un clic",
        "btn_choose":      "📂  Choisir un dossier",
        "no_folder":       "Aucun dossier sélectionné",
        "btn_preview":     "🔍  Aperçu",
        "btn_organize":    "🚀  Organiser!",
        "btn_undo":        "↩️  Annuler",
        "btn_settings":    "⚙️  Paramètres",
        "tab_main":        "🏠 Accueil",
        "tab_search":      "🔍 Recherche",
        "sched_title":     "🕐 Planification automatique",
        "sched_every":     "Toutes les",
        "sched_hours":     "heure(s) organiser automatiquement",
        "btn_start":       "▶  Démarrer",
        "btn_stop":        "⏹  Arrêter",
        "status_label":    "Statut:",
        "status_on":       "🟢 En cours",
        "status_off":      "⚫ Arrêté",
        "next_run":        "Prochain:",
        "log_title":       "Journal des opérations",
        "warn_no_folder":  "Choisissez d'abord un dossier! 📂",
        "warn_hours":      "Entrez un nombre d'heures valide (ex: 1 ou 0.5)",
        "confirm_org":     "Organiser les fichiers dans:\n{folder}\n\nContinuer?",
        "confirm_undo":    "Remettre tous les fichiers à leur emplacement d'origine?\n\nContinuer?",
        "confirm_title":   "Confirmation",
        "undo_title":      "Annuler",
        "done_title":      "🎉 Terminé!",
        "done_msg":        "{count} fichiers organisés avec succès!",
        "undo_done_title": "↩️ Annulation terminée",
        "undo_done_msg":   "{count} fichiers restaurés!",
        "no_undo":         "Aucun journal d'annulation trouvé",
        "log_preview":     "🔍 Aperçu — {count} fichiers seront triés",
        "log_organized":   "✅ {count} fichiers organisés!",
        "log_undo":        "↩️ Annulation — {count} fichiers restaurés",
        "log_auto":        "🕐 Auto ({time}) — {count} fichiers organisés",
        "log_moved":       "✅ {name}  →  {cat}",
        "log_restored":    "↩️ {name}  →  {parent}/",
        "log_missing":     "⚠️ {name} introuvable, ignoré",
        "log_summary":     "{label} — {count} fichiers",
        "log_sim":         "🔍 Aperçu",
        "log_done":        "🎉 Fait",
        "log_undo_sum":    "↩️ Annulation — {count} fichiers restaurés",
        "settings_title":  "⚙️ Paramètres",
        "lang_label":      "Langue / Language",
        "btn_save":        "💾  Enregistrer",
        "btn_cancel":      "Annuler",
        "next_run_none":   "—",
        "search_placeholder": "Tapez le nom du fichier...",
        "btn_search":      "🔍  Rechercher",
        "search_in":       "Rechercher dans les sous-dossiers aussi",
        "search_results":  "Résultats",
        "search_found":    "✅ {count} fichier(s) trouvé(s)",
        "search_none":     "❌ Aucun résultat",
        "search_no_folder":"Choisissez d'abord un dossier dans l'onglet principal!",
        "open_location":   "📂 Ouvrir le dossier",
        "col_name":        "Nom du fichier",
        "col_size":        "Taille",
        "col_path":        "Chemin",
    },
    "中文": {
        "flag": "🇨🇳",
        "app_title":       "📁 文件整理器",
        "header_title":    "📁 自动文件整理器",
        "header_sub":      "一键整理文件 — 随时撤销",
        "btn_choose":      "📂  选择文件夹",
        "no_folder":       "尚未选择文件夹",
        "btn_preview":     "🔍  预览",
        "btn_organize":    "🚀  立即整理!",
        "btn_undo":        "↩️  撤销",
        "btn_settings":    "⚙️  设置",
        "tab_main":        "🏠 主页",
        "tab_search":      "🔍 搜索",
        "sched_title":     "🕐 自动计划",
        "sched_every":     "每隔",
        "sched_hours":     "小时自动整理",
        "btn_start":       "▶  启动",
        "btn_stop":        "⏹  停止",
        "status_label":    "状态:",
        "status_on":       "🟢 运行中",
        "status_off":      "⚫ 已停止",
        "next_run":        "下次运行:",
        "log_title":       "操作日志",
        "warn_no_folder":  "请先选择一个文件夹! 📂",
        "warn_hours":      "请输入有效的小时数 (例如 1 或 0.5)",
        "confirm_org":     "整理以下文件夹中的文件:\n{folder}\n\n继续?",
        "confirm_undo":    "将所有文件恢复到原始位置?\n\n继续?",
        "confirm_title":   "确认",
        "undo_title":      "撤销",
        "done_title":      "🎉 完成!",
        "done_msg":        "成功整理了 {count} 个文件!",
        "undo_done_title": "↩️ 撤销完成",
        "undo_done_msg":   "{count} 个文件已恢复!",
        "no_undo":         "未找到撤销日志",
        "log_preview":     "🔍 预览 — {count} 个文件将被整理",
        "log_organized":   "✅ 整理了 {count} 个文件!",
        "log_undo":        "↩️ 撤销完成 — {count} 个文件已恢复",
        "log_auto":        "🕐 自动 ({time}) — 整理了 {count} 个文件",
        "log_moved":       "✅ {name}  →  {cat}",
        "log_restored":    "↩️ {name}  →  {parent}/",
        "log_missing":     "⚠️ {name} 未找到，已跳过",
        "log_summary":     "{label} — {count} 个文件",
        "log_sim":         "🔍 预览",
        "log_done":        "🎉 完成",
        "log_undo_sum":    "↩️ 撤销完成 — {count} 个文件已恢复",
        "settings_title":  "⚙️ 设置",
        "lang_label":      "语言 / Language",
        "btn_save":        "💾  保存",
        "btn_cancel":      "取消",
        "next_run_none":   "—",
        "search_placeholder": "输入文件名...",
        "btn_search":      "🔍  搜索",
        "search_in":       "同时搜索子文件夹",
        "search_results":  "结果",
        "search_found":    "✅ 找到 {count} 个文件",
        "search_none":     "❌ 未找到结果",
        "search_no_folder":"请先在主页选择文件夹！",
        "open_location":   "📂 打开位置",
        "col_name":        "文件名",
        "col_size":        "大小",
        "col_path":        "路径",
    },
}

FILE_TYPES = {
    "📸 صور":      [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico", ".tiff"],
    "🎬 فيديو":    [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".m4v"],
    "🎵 موسيقى":   [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a", ".wma"],
    "📄 مستندات":  [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".odt"],
    "💻 برامج":    [".exe", ".msi", ".dmg", ".pkg", ".deb", ".apk", ".iso"],
    "🗜️ ضغط":     [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "💾 كود":      [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".ts", ".json", ".xml"],
    "🖼️ تصميم":   [".psd", ".ai", ".xd", ".figma", ".sketch", ".indd"],
}

UNDO_FILE = "undo_log.json"
log_lines = []


def get_category(ext):
    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category
    return "📦 أخرى"


def fmt_size(size_bytes):
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 ** 2:
        return f"{size_bytes/1024:.1f} KB"
    elif size_bytes < 1024 ** 3:
        return f"{size_bytes/1024**2:.1f} MB"
    return f"{size_bytes/1024**3:.1f} GB"


def organize_files(folder_path, dry_run=False, T=None):
    log_lines.clear()
    moves = []
    files = [f for f in Path(folder_path).iterdir()
             if f.is_file() and f.name != UNDO_FILE]
    for file in files:
        category = get_category(file.suffix.lower())
        dest_dir  = Path(folder_path) / category
        dest_file = dest_dir / file.name
        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            if dest_file.exists():
                ts = datetime.now().strftime("%H%M%S")
                dest_file = dest_dir / f"{file.stem}_{ts}{file.suffix}"
            shutil.move(str(file), str(dest_file))
            moves.append({"from": str(file), "to": str(dest_file)})
        if T:
            log_lines.append(T["log_moved"].format(name=file.name, cat=category))
        else:
            log_lines.append(f"✅ {file.name}  ←  {category}")
    if not dry_run and moves:
        undo_path = Path(folder_path) / UNDO_FILE
        with open(undo_path, "w", encoding="utf-8") as f:
            json.dump(moves, f, ensure_ascii=False, indent=2)
    if T:
        label = T["log_sim"] if dry_run else T["log_done"]
        log_lines.append("")
        log_lines.append(T["log_summary"].format(label=label, count=len(files)))
    return len(files)


def undo_organize(folder_path, T=None):
    log_lines.clear()
    undo_path = Path(folder_path) / UNDO_FILE
    no_undo_msg = T["no_undo"] if T else "لا يوجد سجل تراجع"
    if not undo_path.exists():
        return 0, no_undo_msg
    with open(undo_path, "r", encoding="utf-8") as f:
        moves = json.load(f)
    restored = 0
    for entry in reversed(moves):
        src = Path(entry["to"])
        dst = Path(entry["from"])
        if src.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
            if T:
                log_lines.append(T["log_restored"].format(name=src.name, parent=dst.parent.name))
            restored += 1
        else:
            if T:
                log_lines.append(T["log_missing"].format(name=src.name))
    for category in list(FILE_TYPES.keys()) + ["📦 أخرى"]:
        cat_dir = Path(folder_path) / category
        if cat_dir.exists() and not any(cat_dir.iterdir()):
            cat_dir.rmdir()
    undo_path.unlink(missing_ok=True)
    if T:
        log_lines.append("")
        log_lines.append(T["log_undo_sum"].format(count=restored))
    return restored, None


def search_files(folder_path, query, recursive=True):
    """ابحث عن ملفات تحتوي على query في اسمها"""
    results = []
    root = Path(folder_path)
    pattern = f"*{query}*" if query else "*"
    iterator = root.rglob(pattern) if recursive else root.glob(pattern)
    for f in iterator:
        if f.is_file() and f.name != UNDO_FILE:
            results.append(f)
    return results


# ═══════════════════════════════════════════
#           واجهة المستخدم
# ═══════════════════════════════════════════
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.current_lang = "العربية"
        self.T = LANGUAGES[self.current_lang]
        self.geometry("680x660")
        self.resizable(False, False)
        self.configure(bg="#1e1e2e")
        self.selected_folder = tk.StringVar(value=self.T["no_folder"])
        self.scheduler_running = False
        self.scheduler_thread  = None
        self.scheduler_stop    = threading.Event()
        self.interval_var      = tk.StringVar(value="1")
        self.next_run_var      = tk.StringVar(value=self.T["next_run_none"])
        self.search_var        = tk.StringVar()
        self.recursive_var     = tk.BooleanVar(value=True)
        self.build_ui()
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    # ───────── Header ─────────
    def build_ui(self):
        T = self.T
        self.header_frame = tk.Frame(self, bg="#313244", pady=12)
        self.header_frame.pack(fill="x")
        self.lbl_header_title = tk.Label(self.header_frame, text=T["header_title"],
                 font=("Segoe UI", 15, "bold"), bg="#313244", fg="#cdd6f4")
        self.lbl_header_title.pack()
        self.lbl_header_sub = tk.Label(self.header_frame, text=T["header_sub"],
                 font=("Segoe UI", 9), bg="#313244", fg="#a6adc8")
        self.lbl_header_sub.pack()

        # ───── Notebook (تبويبات) ─────
        style = ttk.Style(self)
        style.theme_use("default")
        style.configure("Dark.TNotebook", background="#1e1e2e", borderwidth=0)
        style.configure("Dark.TNotebook.Tab", background="#313244", foreground="#a6adc8",
                        font=("Segoe UI", 10), padding=[14, 6])
        style.map("Dark.TNotebook.Tab",
                  background=[("selected", "#1e1e2e")],
                  foreground=[("selected", "#cdd6f4")])

        self.notebook = ttk.Notebook(self, style="Dark.TNotebook")
        self.notebook.pack(fill="both", expand=True, padx=0, pady=0)

        self.tab_main   = tk.Frame(self.notebook, bg="#1e1e2e")
        self.tab_search = tk.Frame(self.notebook, bg="#1e1e2e")
        self.notebook.add(self.tab_main,   text=T["tab_main"])
        self.notebook.add(self.tab_search, text=T["tab_search"])

        self._build_main_tab()
        self._build_search_tab()
        self.title(T["app_title"])

    # ───────── تبويب الرئيسية ─────────
    def _build_main_tab(self):
        T = self.T
        p = self.tab_main

        # اختيار المجلد
        folder_frame = tk.Frame(p, bg="#1e1e2e", pady=12)
        folder_frame.pack(fill="x", padx=24)
        self.btn_choose = tk.Button(folder_frame, text=T["btn_choose"],
                  font=("Segoe UI", 10, "bold"), bg="#89b4fa", fg="#1e1e2e",
                  relief="flat", padx=12, pady=7, cursor="hand2",
                  command=self.choose_folder)
        self.btn_choose.pack(side="left")
        self.lbl_folder = tk.Label(folder_frame, textvariable=self.selected_folder,
                 font=("Segoe UI", 9), bg="#1e1e2e", fg="#a6adc8",
                 wraplength=390, justify="left")
        self.lbl_folder.pack(side="left", padx=12)

        # أزرار
        btn_frame = tk.Frame(p, bg="#1e1e2e")
        btn_frame.pack(pady=2)
        self.btn_preview = tk.Button(btn_frame, text=T["btn_preview"],
                  font=("Segoe UI", 10), bg="#45475a", fg="#cdd6f4",
                  relief="flat", padx=11, pady=8, cursor="hand2", command=self.preview)
        self.btn_preview.pack(side="left", padx=3)
        self.btn_organize = tk.Button(btn_frame, text=T["btn_organize"],
                  font=("Segoe UI", 10, "bold"), bg="#a6e3a1", fg="#1e1e2e",
                  relief="flat", padx=11, pady=8, cursor="hand2", command=self.run_organizer)
        self.btn_organize.pack(side="left", padx=3)
        self.btn_undo = tk.Button(btn_frame, text=T["btn_undo"],
                  font=("Segoe UI", 10, "bold"), bg="#f38ba8", fg="#1e1e2e",
                  relief="flat", padx=11, pady=8, cursor="hand2", command=self.run_undo)
        self.btn_undo.pack(side="left", padx=3)
        self.btn_settings_btn = tk.Button(btn_frame, text=T["btn_settings"],
                  font=("Segoe UI", 10), bg="#cba6f7", fg="#1e1e2e",
                  relief="flat", padx=11, pady=8, cursor="hand2", command=self.open_settings)
        self.btn_settings_btn.pack(side="left", padx=3)

        # الجدولة
        sched_outer = tk.Frame(p, bg="#1e1e2e")
        sched_outer.pack(fill="x", padx=24, pady=(10, 0))
        self.lbl_sched_title = tk.Label(sched_outer, text=T["sched_title"],
                 font=("Segoe UI", 10, "bold"), bg="#1e1e2e", fg="#cba6f7")
        self.lbl_sched_title.pack(anchor="w")
        sched_box = tk.Frame(sched_outer, bg="#313244", pady=10, padx=14)
        sched_box.pack(fill="x", pady=(4, 0))
        row1 = tk.Frame(sched_box, bg="#313244")
        row1.pack(fill="x")
        self.lbl_every = tk.Label(row1, text=T["sched_every"],
                 font=("Segoe UI", 10), bg="#313244", fg="#cdd6f4")
        self.lbl_every.pack(side="left")
        tk.Entry(row1, textvariable=self.interval_var, width=4,
                 font=("Segoe UI", 11, "bold"), bg="#45475a", fg="#cdd6f4",
                 relief="flat", insertbackground="#cdd6f4", justify="center").pack(side="left", padx=6)
        self.lbl_hours = tk.Label(row1, text=T["sched_hours"],
                 font=("Segoe UI", 10), bg="#313244", fg="#cdd6f4")
        self.lbl_hours.pack(side="left")
        self.scheduler_btn = tk.Button(row1, text=T["btn_start"],
                  font=("Segoe UI", 10, "bold"), bg="#a6e3a1", fg="#1e1e2e",
                  relief="flat", padx=12, pady=5, cursor="hand2", command=self.toggle_scheduler)
        self.scheduler_btn.pack(side="right")
        row2 = tk.Frame(sched_box, bg="#313244")
        row2.pack(fill="x", pady=(8, 0))
        self.lbl_status_label = tk.Label(row2, text=T["status_label"],
                 font=("Segoe UI", 9), bg="#313244", fg="#6c7086")
        self.lbl_status_label.pack(side="left")
        self.status_dot = tk.Label(row2, text=T["status_off"],
                 font=("Segoe UI", 9), bg="#313244", fg="#6c7086")
        self.status_dot.pack(side="left", padx=6)
        self.lbl_next_label = tk.Label(row2, text=f"  |  {T['next_run']}",
                 font=("Segoe UI", 9), bg="#313244", fg="#6c7086")
        self.lbl_next_label.pack(side="left")
        tk.Label(row2, textvariable=self.next_run_var,
                 font=("Segoe UI", 9, "bold"), bg="#313244", fg="#f9e2af").pack(side="left", padx=4)

        # سجل
        self.lbl_log_title = tk.Label(p, text=T["log_title"],
                 font=("Segoe UI", 9, "bold"), bg="#1e1e2e", fg="#6c7086")
        self.lbl_log_title.pack(anchor="w", padx=24, pady=(10, 2))
        log_frame = tk.Frame(p, bg="#1e1e2e")
        log_frame.pack(fill="both", expand=True, padx=24, pady=(0, 14))
        scrollbar = tk.Scrollbar(log_frame)
        scrollbar.pack(side="right", fill="y")
        self.log_box = tk.Text(log_frame, font=("Consolas", 9),
                               bg="#181825", fg="#cdd6f4", relief="flat",
                               bd=0, padx=10, pady=8,
                               yscrollcommand=scrollbar.set, state="disabled")
        self.log_box.pack(fill="both", expand=True)
        scrollbar.config(command=self.log_box.yview)

    # ───────── تبويب البحث ─────────
    def _build_search_tab(self):
        T = self.T
        p = self.tab_search

        # حقل البحث
        search_top = tk.Frame(p, bg="#1e1e2e", pady=16)
        search_top.pack(fill="x", padx=24)

        self.search_entry = tk.Entry(search_top, textvariable=self.search_var,
                  font=("Segoe UI", 11), bg="#313244", fg="#cdd6f4",
                  relief="flat", insertbackground="#cdd6f4", bd=0)
        self.search_entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 8))
        self.search_entry.bind("<Return>", lambda e: self.do_search())

        self.btn_search = tk.Button(search_top, text=T["btn_search"],
                  font=("Segoe UI", 10, "bold"), bg="#89b4fa", fg="#1e1e2e",
                  relief="flat", padx=14, pady=7, cursor="hand2",
                  command=self.do_search)
        self.btn_search.pack(side="left")

        # خيار البحث في المجلدات الفرعية
        sub_frame = tk.Frame(p, bg="#1e1e2e")
        sub_frame.pack(fill="x", padx=24)
        self.chk_recursive = tk.Checkbutton(sub_frame, text=T["search_in"],
                  variable=self.recursive_var,
                  font=("Segoe UI", 9), bg="#1e1e2e", fg="#a6adc8",
                  selectcolor="#313244", activebackground="#1e1e2e",
                  activeforeground="#cdd6f4", cursor="hand2")
        self.chk_recursive.pack(side="left")

        # عداد النتائج + زر فتح المجلد
        res_header = tk.Frame(p, bg="#1e1e2e")
        res_header.pack(fill="x", padx=24, pady=(10, 2))
        self.lbl_results_count = tk.Label(res_header, text="",
                 font=("Segoe UI", 9, "bold"), bg="#1e1e2e", fg="#6c7086")
        self.lbl_results_count.pack(side="left")
        self.btn_open_loc = tk.Button(res_header, text=T["open_location"],
                  font=("Segoe UI", 9), bg="#45475a", fg="#cdd6f4",
                  relief="flat", padx=10, pady=4, cursor="hand2",
                  command=self.open_selected_location, state="disabled")
        self.btn_open_loc.pack(side="right")

        # جدول النتائج
        tree_frame = tk.Frame(p, bg="#1e1e2e")
        tree_frame.pack(fill="both", expand=True, padx=24, pady=(0, 14))

        style = ttk.Style()
        style.configure("Dark.Treeview",
                        background="#181825", foreground="#cdd6f4",
                        fieldbackground="#181825", rowheight=26,
                        font=("Segoe UI", 9))
        style.configure("Dark.Treeview.Heading",
                        background="#313244", foreground="#a6adc8",
                        font=("Segoe UI", 9, "bold"), relief="flat")
        style.map("Dark.Treeview", background=[("selected", "#45475a")])

        cols = ("name", "size", "path")
        self.tree = ttk.Treeview(tree_frame, columns=cols, show="headings",
                                 style="Dark.Treeview")
        self.tree.heading("name", text=T["col_name"])
        self.tree.heading("size", text=T["col_size"])
        self.tree.heading("path", text=T["col_path"])
        self.tree.column("name", width=180, minwidth=120)
        self.tree.column("size", width=80,  minwidth=60, anchor="center")
        self.tree.column("path", width=340, minwidth=200)

        vsb = ttk.Scrollbar(tree_frame, orient="vertical",   command=self.tree.yview)
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        tree_frame.rowconfigure(0, weight=1)
        tree_frame.columnconfigure(0, weight=1)

        self.tree.bind("<<TreeviewSelect>>", self._on_tree_select)
        self.tree.bind("<Double-1>", lambda e: self.open_selected_location())

        # تخزين مسارات النتائج
        self._result_paths = {}

    # ───────── منطق البحث ─────────
    def do_search(self):
        T = self.T
        folder = self.selected_folder.get()
        if folder in [LANGUAGES[l]["no_folder"] for l in LANGUAGES]:
            messagebox.showwarning("!", T["search_no_folder"])
            return

        query = self.search_var.get().strip()
        recursive = self.recursive_var.get()

        # مسح النتائج القديمة
        for row in self.tree.get_children():
            self.tree.delete(row)
        self._result_paths.clear()
        self.btn_open_loc.config(state="disabled")

        results = search_files(folder, query, recursive)

        if not results:
            self.lbl_results_count.config(text=T["search_none"], fg="#f38ba8")
            return

        self.lbl_results_count.config(
            text=T["search_found"].format(count=len(results)), fg="#a6e3a1")

        for f in results:
            size = fmt_size(f.stat().st_size)
            rel  = str(f.parent.relative_to(folder)) if str(f.parent) != folder else "."
            iid  = self.tree.insert("", "end", values=(f.name, size, rel))
            self._result_paths[iid] = f

    def _on_tree_select(self, event):
        sel = self.tree.selection()
        self.btn_open_loc.config(state="normal" if sel else "disabled")

    def open_selected_location(self):
        sel = self.tree.selection()
        if not sel:
            return
        f = self._result_paths.get(sel[0])
        if f and f.parent.exists():
            os.startfile(str(f.parent))   # Windows فقط

    # ───────── تحديث النصوص ─────────
    def apply_language(self):
        T = self.T
        self.title(T["app_title"])
        self.lbl_header_title.config(text=T["header_title"])
        self.lbl_header_sub.config(text=T["header_sub"])
        self.btn_choose.config(text=T["btn_choose"])
        self.btn_preview.config(text=T["btn_preview"])
        self.btn_organize.config(text=T["btn_organize"])
        self.btn_undo.config(text=T["btn_undo"])
        self.btn_settings_btn.config(text=T["btn_settings"])
        self.lbl_sched_title.config(text=T["sched_title"])
        self.lbl_every.config(text=T["sched_every"])
        self.lbl_hours.config(text=T["sched_hours"])
        self.lbl_status_label.config(text=T["status_label"])
        self.lbl_next_label.config(text=f"  |  {T['next_run']}")
        self.lbl_log_title.config(text=T["log_title"])
        self.scheduler_btn.config(
            text=T["btn_stop"] if self.scheduler_running else T["btn_start"])
        self.status_dot.config(
            text=T["status_on"] if self.scheduler_running else T["status_off"],
            fg="#a6e3a1" if self.scheduler_running else "#6c7086")
        self.btn_search.config(text=T["btn_search"])
        self.chk_recursive.config(text=T["search_in"])
        self.btn_open_loc.config(text=T["open_location"])
        self.tree.heading("name", text=T["col_name"])
        self.tree.heading("size", text=T["col_size"])
        self.tree.heading("path", text=T["col_path"])
        self.notebook.tab(0, text=T["tab_main"])
        self.notebook.tab(1, text=T["tab_search"])
        if self.selected_folder.get() in [LANGUAGES[l]["no_folder"] for l in LANGUAGES]:
            self.selected_folder.set(T["no_folder"])

    # ───────── الإعدادات ─────────
    def open_settings(self):
        T = self.T
        win = tk.Toplevel(self)
        win.title(T["settings_title"])
        win.geometry("340x200")
        win.resizable(False, False)
        win.configure(bg="#1e1e2e")
        win.grab_set()
        tk.Label(win, text=T["settings_title"], font=("Segoe UI", 13, "bold"),
                 bg="#1e1e2e", fg="#cdd6f4").pack(pady=(18, 6))
        tk.Label(win, text=T["lang_label"], font=("Segoe UI", 10),
                 bg="#1e1e2e", fg="#a6adc8").pack()
        lang_var = tk.StringVar(value=self.current_lang)
        lang_frame = tk.Frame(win, bg="#1e1e2e")
        lang_frame.pack(pady=10)
        for lang, data in LANGUAGES.items():
            tk.Radiobutton(lang_frame, text=f"{data['flag']} {lang}",
                           variable=lang_var, value=lang,
                           font=("Segoe UI", 10), bg="#1e1e2e", fg="#cdd6f4",
                           selectcolor="#313244", activebackground="#1e1e2e",
                           activeforeground="#cdd6f4", cursor="hand2").pack(side="left", padx=6)
        btns = tk.Frame(win, bg="#1e1e2e")
        btns.pack(pady=6)
        def save():
            self.current_lang = lang_var.get()
            self.T = LANGUAGES[self.current_lang]
            self.apply_language()
            win.destroy()
        tk.Button(btns, text=T["btn_save"], font=("Segoe UI", 10, "bold"),
                  bg="#a6e3a1", fg="#1e1e2e", relief="flat", padx=14, pady=6,
                  cursor="hand2", command=save).pack(side="left", padx=6)
        tk.Button(btns, text=T["btn_cancel"], font=("Segoe UI", 10),
                  bg="#45475a", fg="#cdd6f4", relief="flat", padx=14, pady=6,
                  cursor="hand2", command=win.destroy).pack(side="left", padx=6)

    # ───────── وظائف أساسية ─────────
    def choose_folder(self):
        folder = filedialog.askdirectory(title=self.T["btn_choose"])
        if folder:
            self.selected_folder.set(folder)

    def get_folder(self):
        folder = self.selected_folder.get()
        if folder in [LANGUAGES[l]["no_folder"] for l in LANGUAGES]:
            messagebox.showwarning("!", self.T["warn_no_folder"])
            return None
        return folder

    def preview(self):
        folder = self.get_folder()
        if not folder:
            return
        count = organize_files(folder, dry_run=True, T=self.T)
        self.show_log(self.T["log_preview"].format(count=count) + "\n")

    def run_organizer(self):
        folder = self.get_folder()
        if not folder:
            return
        if not messagebox.askyesno(self.T["confirm_title"],
                                   self.T["confirm_org"].format(folder=folder)):
            return
        count = organize_files(folder, dry_run=False, T=self.T)
        self.show_log(self.T["log_organized"].format(count=count) + "\n")
        messagebox.showinfo(self.T["done_title"], self.T["done_msg"].format(count=count))

    def run_undo(self):
        folder = self.get_folder()
        if not folder:
            return
        if not messagebox.askyesno(self.T["undo_title"], self.T["confirm_undo"]):
            return
        restored, err = undo_organize(folder, T=self.T)
        if err:
            messagebox.showwarning("!", err)
            self.show_log(f"⚠️ {err}\n")
        else:
            self.show_log(self.T["log_undo"].format(count=restored) + "\n")
            messagebox.showinfo(self.T["undo_done_title"],
                                self.T["undo_done_msg"].format(count=restored))

    # ───────── الجدولة ─────────
    def toggle_scheduler(self):
        if self.scheduler_running:
            self.stop_scheduler()
        else:
            self.start_scheduler()

    def start_scheduler(self):
        folder = self.get_folder()
        if not folder:
            return
        try:
            hours = float(self.interval_var.get())
            if hours <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("!", self.T["warn_hours"])
            return
        self.scheduler_running = True
        self.scheduler_stop.clear()
        self.scheduler_btn.config(text=self.T["btn_stop"], bg="#f38ba8", fg="#1e1e2e")
        self.status_dot.config(text=self.T["status_on"], fg="#a6e3a1")
        interval_sec = int(hours * 3600)
        self.scheduler_thread = threading.Thread(
            target=self._scheduler_loop, args=(folder, interval_sec), daemon=True)
        self.scheduler_thread.start()
        self._update_next_run(interval_sec)

    def stop_scheduler(self):
        self.scheduler_running = False
        self.scheduler_stop.set()
        self.scheduler_btn.config(text=self.T["btn_start"], bg="#a6e3a1", fg="#1e1e2e")
        self.status_dot.config(text=self.T["status_off"], fg="#6c7086")
        self.next_run_var.set(self.T["next_run_none"])

    def _scheduler_loop(self, folder, interval_sec):
        while not self.scheduler_stop.wait(timeout=interval_sec):
            if self.scheduler_stop.is_set():
                break
            count = organize_files(folder, dry_run=False, T=self.T)
            now = datetime.now().strftime("%H:%M:%S")
            self.after(0, self._on_auto_organize, count, now, interval_sec)

    def _on_auto_organize(self, count, timestamp, interval_sec):
        self.show_log(self.T["log_auto"].format(time=timestamp, count=count) + "\n")
        self._update_next_run(interval_sec)

    def _update_next_run(self, interval_sec):
        next_time = datetime.now() + timedelta(seconds=interval_sec)
        self.next_run_var.set(next_time.strftime("%H:%M:%S"))

    def show_log(self, header=""):
        self.log_box.config(state="normal")
        self.log_box.delete("1.0", "end")
        self.log_box.insert("end", header)
        for line in log_lines:
            self.log_box.insert("end", line + "\n")
        self.log_box.config(state="disabled")
        self.log_box.see("end")

    def on_close(self):
        self.stop_scheduler()
        self.destroy()


if __name__ == "__main__":
    App().mainloop()