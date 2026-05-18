# ============================================================
# VoxCore — Desktop Application
# ============================================================
# Required installations:
#   pip install customtkinter
#   pip install pyperclip
#
# Run:
#   python main.py
# ============================================================

import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk
import pyperclip
import sys

# Pillow используется для рисования сглаженных «мультяшных» флагов.
# Если не установлен — флаги падают обратно на canvas-вариант.
try:
    from PIL import Image, ImageDraw, ImageFilter, ImageTk
    _HAS_PIL = True
except Exception:
    _HAS_PIL = False
import os
import json
import platform
from datetime import datetime
from pathlib import Path

# ── Theme ────────────────────────────────────────────────────
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ── Color palette ────────────────────────────────────────────
COLORS = {
    "dark": {
        "bg":          "#0f1117",
        "sidebar":     "#161b27",
        "card":        "#1c2333",
        "card2":       "#232b3e",
        "border":      "#2d3748",
        "accent":      "#4f8ef7",
        "accent2":     "#7c3aed",
        "accent3":     "#10b981",
        "text":        "#e2e8f0",
        "text_dim":    "#94a3b8",
        "text_muted":  "#475569",
        "keyword":     "#f472b6",
        "string":      "#a3e635",
        "comment":     "#64748b",
        "number":      "#fb923c",
        "func":        "#60a5fa",
        "builtin":     "#c084fc",
        "operator":    "#f9fafb",
        "code_bg":     "#0d1117",
        "tag_bg":      "#1e3a5f",
        "tag_text":    "#93c5fd",
        "fav_active":  "#fbbf24",
        "fav_idle":    "#334155",
        "hover":       "#263148",
        "selected":    "#1e3a5f",
        "divider":     "#1e2d40",
        "success":     "#10b981",
        "warning":     "#f59e0b",
    },
    "light": {
        "bg":          "#f0f4f8",
        "sidebar":     "#dde3ed",
        "card":        "#ffffff",
        "card2":       "#f1f5f9",
        "border":      "#cbd5e1",
        "accent":      "#2563eb",
        "accent2":     "#7c3aed",
        "accent3":     "#059669",
        "text":        "#0f172a",
        "text_dim":    "#475569",
        "text_muted":  "#94a3b8",
        "keyword":     "#db2777",
        "string":      "#16a34a",
        "comment":     "#94a3b8",
        "number":      "#ea580c",
        "func":        "#2563eb",
        "builtin":     "#7c3aed",
        "operator":    "#1e293b",
        "code_bg":     "#f8fafc",
        "tag_bg":      "#dbeafe",
        "tag_text":    "#1d4ed8",
        "fav_active":  "#d97706",
        "fav_idle":    "#cbd5e1",
        "hover":       "#e2e8f0",
        "selected":    "#bfdbfe",
        "divider":     "#e2e8f0",
        "success":     "#059669",
        "warning":     "#d97706",
    },
    "motion_blur": {
        "bg":          "#06080f",
        "sidebar":     "#0a0d1a",
        "card":        "#10172a",
        "card2":       "#172033",
        "border":      "#1f2a44",
        "accent":      "#00e5ff",
        "accent2":     "#ff2bd6",
        "accent3":     "#7cffb2",
        "text":        "#e6f0ff",
        "text_dim":    "#9bb1d6",
        "text_muted":  "#5f7299",
        "keyword":     "#ff5fa8",
        "string":      "#9aff7a",
        "comment":     "#56708f",
        "number":      "#ffb86c",
        "func":        "#7cd0ff",
        "builtin":     "#c499ff",
        "operator":    "#f5f9ff",
        "code_bg":     "#070a14",
        "tag_bg":      "#1a2746",
        "tag_text":    "#74e8ff",
        "fav_active":  "#ffd166",
        "fav_idle":    "#2c3a59",
        "hover":       "#1a2440",
        "selected":    "#1d2a4a",
        "divider":     "#1a2440",
        "success":     "#7cffb2",
        "warning":     "#ffb86c",
        "blur1":       "#0e3a5c",
        "blur2":       "#3a0e4f",
        "glow":        "#00e5ff",
    },
    "aqua": {
        # Лазурный океан, прохладные тона
        "bg":          "#0a1f2e",
        "sidebar":     "#0f2a3d",
        "card":        "#143851",
        "card2":       "#1a4663",
        "border":      "#1e5577",
        "accent":      "#22d3ee",
        "accent2":     "#06b6d4",
        "accent3":     "#67e8f9",
        "text":        "#e0f7fa",
        "text_dim":    "#9ec5d6",
        "text_muted":  "#5d8499",
        "keyword":     "#67e8f9",
        "string":      "#86efac",
        "comment":     "#5d8499",
        "number":      "#fcd34d",
        "func":        "#a5f3fc",
        "builtin":     "#c7d2fe",
        "operator":    "#f0f9ff",
        "code_bg":     "#081826",
        "tag_bg":      "#0e4a6b",
        "tag_text":    "#a5f3fc",
        "fav_active":  "#fcd34d",
        "fav_idle":    "#2c4d65",
        "hover":       "#1c4661",
        "selected":    "#155e75",
        "divider":     "#1c4661",
        "success":     "#34d399",
        "warning":     "#fbbf24",
    },
    "sand": {
        # Тёплый песок, бежево-золотая палитра
        "bg":          "#fdf6ec",
        "sidebar":     "#f4ead8",
        "card":        "#fffaf0",
        "card2":       "#f8efdc",
        "border":      "#e8d9b7",
        "accent":      "#c9742b",
        "accent2":     "#a85d1f",
        "accent3":     "#d97706",
        "text":        "#3d2914",
        "text_dim":    "#7a5c3a",
        "text_muted":  "#a8916a",
        "keyword":     "#b91c1c",
        "string":      "#65a30d",
        "comment":     "#a8916a",
        "number":      "#c2410c",
        "func":        "#92400e",
        "builtin":     "#7c2d12",
        "operator":    "#3d2914",
        "code_bg":     "#fcf4e2",
        "tag_bg":      "#f3e3c2",
        "tag_text":    "#92400e",
        "fav_active":  "#d97706",
        "fav_idle":    "#d4c5a0",
        "hover":       "#efe1c2",
        "selected":    "#f5e1b8",
        "divider":     "#ebdcb8",
        "success":     "#65a30d",
        "warning":     "#d97706",
    },
    "sunset": {
        # Закат: персиково-розово-фиолетовый
        "bg":          "#1a0b22",
        "sidebar":     "#27122e",
        "card":        "#321a3c",
        "card2":       "#41244b",
        "border":      "#5a325f",
        "accent":      "#f97316",
        "accent2":     "#ec4899",
        "accent3":     "#fbbf24",
        "text":        "#fef3e2",
        "text_dim":    "#e2b9c2",
        "text_muted":  "#9c6c83",
        "keyword":     "#f472b6",
        "string":      "#fcd34d",
        "comment":     "#9c6c83",
        "number":      "#fb923c",
        "func":        "#fbbf24",
        "builtin":     "#c084fc",
        "operator":    "#fef3e2",
        "code_bg":     "#13081a",
        "tag_bg":      "#4a1e54",
        "tag_text":    "#fbcfe8",
        "fav_active":  "#fbbf24",
        "fav_idle":    "#553a5e",
        "hover":       "#3d1f48",
        "selected":    "#5b2466",
        "divider":     "#3d1f48",
        "success":     "#a3e635",
        "warning":     "#fb923c",
    },
    "forest": {
        # Хвойный лес: глубокая зелень + охра
        "bg":          "#0c1a14",
        "sidebar":     "#13261d",
        "card":        "#1a3327",
        "card2":       "#244234",
        "border":      "#2c5440",
        "accent":      "#84cc16",
        "accent2":     "#22c55e",
        "accent3":     "#fbbf24",
        "text":        "#e7f5ec",
        "text_dim":    "#9bbfa6",
        "text_muted":  "#5d8270",
        "keyword":     "#a3e635",
        "string":      "#fde68a",
        "comment":     "#5d8270",
        "number":      "#fb923c",
        "func":        "#bef264",
        "builtin":     "#fcd34d",
        "operator":    "#e7f5ec",
        "code_bg":     "#08130d",
        "tag_bg":      "#1d402c",
        "tag_text":    "#bef264",
        "fav_active":  "#fbbf24",
        "fav_idle":    "#2c5440",
        "hover":       "#234a36",
        "selected":    "#2d5a3f",
        "divider":     "#234a36",
        "success":     "#84cc16",
        "warning":     "#fbbf24",
    },
    "codex": {
        # OpenAI Codex style: почти-чёрный фон, мягкие серо-зелёные акценты,
        # минимум контраста — спокойный «студийный» вид.
        "bg":          "#0a0a0a",
        "sidebar":     "#0f0f10",
        "card":        "#141416",
        "card2":       "#1a1a1c",
        "border":      "#26262a",
        "accent":      "#10a37f",   # Codex green
        "accent2":     "#19c37d",
        "accent3":     "#5eead4",
        "text":        "#ececec",
        "text_dim":    "#a3a3a8",
        "text_muted":  "#6b6b70",
        "keyword":     "#c599ff",
        "string":      "#a3e635",
        "comment":     "#6b6b70",
        "number":      "#f9b572",
        "func":        "#7dd3fc",
        "builtin":     "#fda4af",
        "operator":    "#ececec",
        "code_bg":     "#0d0d0e",
        "tag_bg":      "#1a2a26",
        "tag_text":    "#5eead4",
        "fav_active":  "#fbbf24",
        "fav_idle":    "#3a3a3e",
        "hover":       "#1f1f22",
        "selected":    "#1a2a26",
        "divider":     "#1f1f22",
        "success":     "#10a37f",
        "warning":     "#f59e0b",
    },
}

CURRENT_THEME = "dark"

# ── Settings ─────────────────────────────────────────────────
SETTINGS_FILE = Path.home() / ".voxcore_settings.json"
# Файл настроек прежней версии — для одноразовой миграции.
LEGACY_SETTINGS_FILE = Path.home() / ".pycheatsheet_settings.json"

DEFAULT_SETTINGS = {
    "theme":            "dark",         # "dark" | "light" | "motion_blur"
    "language":         "ru",           # "ru" | "en"
    "prog_lang":        "python",       # "python" | "js" | "ts" | "cpp" | "java" | "go" | "rust"
    "led_strips":       True,           # legacy: False == led_position "off"
    "led_position":     "both",         # "off" | "left" | "right" | "both" | "top" | "bottom" | "all"
    "led_color_mode":   "rainbow",      # "rainbow" | "solid" | "accent" | "2026"
    "decorations":      True,           # фоновые «блобы»-декорации
    "led_color":        "#00e5ff",      # used when led_color_mode == "solid"
    "led_width":        8,              # 4..14
    "opacity":          1.0,            # 0.6 .. 1.0
    "code_font_size":   11,             # 9 .. 18
    "code_font_family": "Consolas",     # имя моноширинного шрифта
    "ui_font_family":   "Segoe UI",     # имя интерфейсного шрифта
    "anim_speed":       1.0,            # 0.4 .. 2.0  (множитель)
    "auto_copy":        False,          # копировать код по клику
    "show_line_no":     False,          # номера строк в коде
    "favorites":        [],             # [section_title, ...]
    "recent":           [],             # последние просмотренные [title, ...]
}


def load_settings() -> dict:
    """Загружает настройки из JSON (или возвращает значения по умолчанию).

    При отсутствии нового файла, но наличии старого ``.pycheatsheet_settings.json``
    выполняет одноразовую миграцию (читает значения, новый файл будет создан
    при первой записи через ``save_settings``).
    """
    s = dict(DEFAULT_SETTINGS)
    try:
        target = SETTINGS_FILE if SETTINGS_FILE.exists() else (
            LEGACY_SETTINGS_FILE if LEGACY_SETTINGS_FILE.exists() else None
        )
        if target is not None:
            with open(target, "r", encoding="utf-8") as f:
                s.update(json.load(f))
    except Exception:
        pass
    return s


def save_settings(settings: dict) -> None:
    """Сохраняет настройки в JSON (тихо игнорирует ошибки)."""
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=2, ensure_ascii=False)
    except Exception:
        pass


SETTINGS = load_settings()

# ── Fonts registry ───────────────────────────────────────────
# Списки шрифтов, доступных в выпадашке. Сначала идут «безопасные»
# (есть в большинстве систем), потом популярные программистские.
# При выборе мы не проверяем доступность жёстко — Tk сам подставит
# fallback, если шрифта нет в системе.

CODE_FONTS = [
    "Consolas",
    "Cascadia Code",
    "Cascadia Mono",
    "JetBrains Mono",
    "Fira Code",
    "Source Code Pro",
    "Courier New",
    "Lucida Console",
    "Menlo",
    "Monaco",
    "DejaVu Sans Mono",
    "Liberation Mono",
    "Roboto Mono",
    "Hack",
    "Inconsolata",
]

UI_FONTS = [
    "Segoe UI",
    "Arial",
    "Tahoma",
    "Verdana",
    "Calibri",
    "Helvetica",
    "Roboto",
    "Inter",
    "SF Pro Display",
    "Open Sans",
    "Noto Sans",
    "Ubuntu",
    "Cantarell",
    "Source Sans Pro",
    "Times New Roman",
    "Georgia",
]


def code_font(size: int = 11, weight: str = "normal") -> tuple:
    """Возвращает кортеж (family, size, weight) для tk.Text и подобных."""
    family = SETTINGS.get("code_font_family", "Consolas")
    return (family, int(size), weight)


def ui_font(size: int = 12, weight: str = "normal"):
    """Возвращает CTkFont для интерфейсных надписей."""
    family = SETTINGS.get("ui_font_family", "Segoe UI")
    try:
        return ctk.CTkFont(family=family, size=int(size), weight=weight)
    except Exception:
        return ctk.CTkFont(size=int(size), weight=weight)


def code_ctk_font(size: int = 11, weight: str = "normal"):
    """CTkFont версия code_font (для CTkLabel/CTkButton с моноширинным)."""
    family = SETTINGS.get("code_font_family", "Consolas")
    try:
        return ctk.CTkFont(family=family, size=int(size), weight=weight)
    except Exception:
        return ctk.CTkFont(size=int(size), weight=weight)
CURRENT_THEME = SETTINGS.get("theme", "dark")
if CURRENT_THEME not in COLORS:
    CURRENT_THEME = "dark"


# Светлые темы — те, у кого фон явно светлый.
LIGHT_THEMES = {"light", "sand"}


def _ctk_mode_for_theme(name: str) -> str:
    return "light" if name in LIGHT_THEMES else "dark"


def c(key):
    palette = COLORS[CURRENT_THEME]
    if key in palette:
        return palette[key]
    # graceful fallback for theme-specific keys (e.g. blur1, glow)
    return COLORS["dark"].get(key, palette.get("accent", "#4f8ef7"))


# ── i18n ─────────────────────────────────────────────────────
TRANSLATIONS = {
    "ru": {
        "app_subtitle":         "Python 3.10 – 3.13",
        "search_placeholder":   "🔍  Поиск...",
        "theme_to_light":       "🎨 Тема",
        "theme_to_motion":      "🎨 Тема",
        "theme_to_dark":        "🎨 Тема",
        "settings":             "⚙ Настройки",
        "about":                "ℹ",
        "tab_favorites":        "★ Избранное",
        "tab_recent":           "🕘 Недавние",
        "tab_videos":           "🎬 Видео",
        "tab_quiz":             "🧠 Тест",
        # Splash (language picker)
        "splash_title":         "Выберите язык программирования",
        "splash_subtitle":      "12 языков с разделами кода, видео и тестами трёх уровней сложности.",
        "splash_hint":          "Кликните на плитку или нажмите Esc чтобы выйти.",
        "splash_skip":          "Продолжить →",
        "splash_available":     "ДОСТУПНО",
        "splash_soon":          "СКОРО",
        "change_prog_lang":     "Сменить язык программирования",
        "sections_count":       "{n} разделов",
        "found_count":          "Найдено: {n}",
        "search_title":         'Поиск: "{q}"',
        "nothing_found":        "Ничего не найдено 🔍",
        "fav_empty":            "Пока нет избранного.\nНажмите ☆ на любом блоке.",
        "recent_empty":         "Здесь будут показаны разделы,\nкоторые вы недавно открывали.",
        "copy":                 "⎘ Copy",
        "loading":              "загрузка…",
        # Settings window
        "settings_title":       "Настройки",
        "settings_header":      "⚙  Настройки",
        "settings_subtitle":    "Персонализация внешнего вида и поведения приложения.",
        "section_theme":        "🎨  Тема оформления",
        "theme_dark":           "🌙 Тёмная",
        "theme_light":          "☀ Светлая",
        "theme_motion":         "🌫 Motion Blur",
        "theme_aqua":           "🌊 Aqua",
        "theme_sand":           "🏜 Sand",
        "theme_sunset":         "🌅 Sunset",
        "theme_forest":         "🌲 Forest",
        "theme_codex":          "🤖 Codex",
        "theme_hint":           "Motion Blur — анимированные переходы. Aqua / Sand / Sunset / Forest — цветные палитры. Codex — минимализм в стиле OpenAI.",
        "section_lang":         "🌐  Язык интерфейса",
        "lang_ru":              "Русский",
        "lang_en":              "English",
        "lang_fr":              "Français",
        "section_leds":         "💡  LED по краям окна",
        "leds_toggle":          "Включить LED-подсветку",
        "leds_hint":            "Плавная неоновая подсветка по краям окна.",
        "leds_position":        "Расположение",
        "leds_position_off":    "Выключено",
        "leds_position_left":   "Слева",
        "leds_position_right":  "Справа",
        "leds_position_both":   "По бокам",
        "leds_position_top":    "Сверху",
        "leds_position_bottom": "Снизу",
        "leds_position_all":    "Со всех сторон",
        "leds_color_mode":      "Цветовой режим",
        "leds_mode_rainbow":    "🌈 Радуга",
        "leds_mode_solid":      "🎨 Один цвет",
        "leds_mode_accent":     "✨ Акцент темы",
        "leds_mode_2026":       "🛸 2026 (cyber)",
        "leds_pick_color":      "Выбрать цвет",
        "leds_width":           "Толщина LED",
        # Sections (tabs)
        "tab_basics":           "🐍 Основы",
        "tab_flow":             "🔀 Управление потоком",
        "tab_functions":        "🧩 Функции",
        "tab_data":             "📦 Структуры данных",
        "tab_oop":              "🏛 ООП",
        "tab_files":            "📁 Файлы",
        "tab_exceptions":       "⚠ Исключения",
        "tab_modules":          "📚 Модули и пакеты",
        "tab_stdlib":           "🛠 Стандартная библиотека",
        "tab_libs":             "🌟 Популярные библиотеки",
        "tab_async":            "⚡ Asyncio",
        "tab_concurrency":      "🧵 Многопоточность",
        "tab_snippets":         "✨ Сниппеты",
        "tab_best":             "🏆 Best Practices",
        "section_opacity":      "🪟  Прозрачность окна",
        "section_font":         "🔤  Размер шрифта кода",
        "section_code_family":  "💻  Шрифт кода",
        "section_ui_family":    "🅰  Шрифт интерфейса",
        "section_anim":         "🎞  Скорость анимаций",
        "section_behavior":     "⚡  Поведение",
        "auto_copy":            "Авто-копирование кода по клику",
        "show_line_no":         "Показывать номера строк",
        "decorations_toggle":   "Декоративный фон (плавающие глобулы)",
        "btn_reset":            "Сбросить",
        "btn_cancel":           "Отмена",
        "btn_apply":            "Применить",
        # About
        "about_title":          "О программе",
        "about_app":            "🎙 VoxCore",
        "about_subtitle":       "Интерактивный справочник по языкам программирования",
        "about_version":        "Версия",
        "about_python":         "Python",
        "about_platform":       "Платформа",
        "about_theme":          "Тема",
        "about_hotkeys":        "Горячие клавиши:",
        "hk_settings":          "  Ctrl+,  — Настройки",
        "hk_search":            "  Ctrl+F  — Поиск",
        "hk_export":            "  Ctrl+E  — Экспорт вкладки в Markdown",
        "hk_about":             "  F1      — Это окно",
        "btn_close":            "Закрыть",
        # Export / dialogs
        "export_title":         "Сохранить как Markdown",
        "export_done":          "Сохранено:\n{path}",
        "export_empty":         "Текущая вкладка пуста.",
        "export_failed":        "Не удалось сохранить:\n{err}",
        "export_caption":       "Экспорт",
        # Videos tab
        "videos_title":         "Полезные видео",
        "videos_subtitle":      "Подборка видео по разделам Python.",
        "video_open":           "▶ Открыть в браузере",
        "video_duration":       "Длит.",
        "video_level_beginner": "Новичок",
        "video_level_inter":    "Средний",
        "video_level_advanced": "Продвинутый",
        # Quiz tab
        "quiz_title":           "Тест по Python",
        "quiz_subtitle":        "Проверьте свои знания. Выберите уровень и поехали.",
        "quiz_pick_level":      "Выберите уровень сложности:",
        "quiz_easy":            "🟢 Лёгкий",
        "quiz_medium":          "🟡 Средний",
        "quiz_hard":            "🔴 Сложный",
        "quiz_easy_desc":       "Базовый синтаксис, типы, простые операции.",
        "quiz_medium_desc":     "Функции, ООП, коллекции, исключения.",
        "quiz_hard_desc":       "Продвинутые темы: декораторы, asyncio, GIL, метаклассы.",
        "quiz_q":               "Вопрос {n} из {total}",
        "quiz_score":           "Счёт: {score} / {total}",
        "quiz_correct":         "✓ Верно!",
        "quiz_wrong":           "✗ Неверно. Правильный ответ: {answer}",
        "quiz_next":             "Следующий →",
        "quiz_finish":           "Завершить",
        "quiz_result":           "Результат",
        "quiz_result_msg":       "Вы ответили правильно на {score} из {total}.",
        "quiz_again":            "Пройти ещё раз",
        "quiz_back":             "← К выбору уровня",
        "quiz_grade_perfect":    "🏆 Идеально! Вы знаете Python отлично.",
        "quiz_grade_great":      "💪 Отличный результат, продолжайте в том же духе!",
        "quiz_grade_ok":         "👍 Неплохо, но есть к чему стремиться.",
        "quiz_grade_low":        "📚 Стоит ещё раз пройтись по разделам.",
    },
    "en": {
        "app_subtitle":         "Python 3.10 – 3.13",
        "search_placeholder":   "🔍  Search...",
        "theme_to_light":       "🎨 Theme",
        "theme_to_motion":      "🎨 Theme",
        "theme_to_dark":        "🎨 Theme",
        "settings":             "⚙ Settings",
        "about":                "ℹ",
        "tab_favorites":        "★ Favorites",
        "tab_recent":           "🕘 Recent",
        "tab_videos":           "🎬 Videos",
        "tab_quiz":             "🧠 Quiz",
        # Splash (language picker)
        "splash_title":         "Choose your programming language",
        "splash_subtitle":      "12 languages with code sections, videos and tests at three difficulty levels.",
        "splash_hint":          "Click any tile or press Esc to quit.",
        "splash_skip":          "Continue →",
        "splash_available":     "AVAILABLE",
        "splash_soon":          "SOON",
        "change_prog_lang":     "Change programming language",
        "sections_count":       "{n} sections",
        "found_count":          "Found: {n}",
        "search_title":         'Search: "{q}"',
        "nothing_found":        "Nothing found 🔍",
        "fav_empty":            "No favorites yet.\nClick ☆ on any block.",
        "recent_empty":         "Sections you've recently opened\nwill appear here.",
        "copy":                 "⎘ Copy",
        "loading":              "loading…",
        # Settings window
        "settings_title":       "Settings",
        "settings_header":      "⚙  Settings",
        "settings_subtitle":    "Customize the appearance and behavior of the app.",
        "section_theme":        "🎨  Theme",
        "theme_dark":           "🌙 Dark",
        "theme_light":          "☀ Light",
        "theme_motion":         "🌫 Motion Blur",
        "theme_aqua":           "🌊 Aqua",
        "theme_sand":           "🏜 Sand",
        "theme_sunset":         "🌅 Sunset",
        "theme_forest":         "🌲 Forest",
        "theme_codex":          "🤖 Codex",
        "theme_hint":           "Motion Blur — animated transitions. Aqua / Sand / Sunset / Forest — colorful palettes. Codex — OpenAI-style minimal look.",
        "section_lang":         "🌐  Interface language",
        "lang_ru":              "Russian",
        "lang_en":              "English",
        "lang_fr":              "French",
        "section_leds":         "💡  Side LED",
        "leds_toggle":          "Enable LED glow",
        "leds_hint":            "Smooth neon glow along window edges.",
        "leds_position":        "Position",
        "leds_position_off":    "Off",
        "leds_position_left":   "Left",
        "leds_position_right":  "Right",
        "leds_position_both":   "Both sides",
        "leds_position_top":    "Top",
        "leds_position_bottom": "Bottom",
        "leds_position_all":    "All edges",
        "leds_color_mode":      "Color mode",
        "leds_mode_rainbow":    "🌈 Rainbow",
        "leds_mode_solid":      "🎨 Single color",
        "leds_mode_accent":     "✨ Theme accent",
        "leds_mode_2026":       "🛸 2026 (cyber)",
        "leds_pick_color":      "Pick color",
        "leds_width":           "LED thickness",
        # Sections (tabs)
        "tab_basics":           "🐍 Basics",
        "tab_flow":             "🔀 Control flow",
        "tab_functions":        "🧩 Functions",
        "tab_data":             "📦 Data structures",
        "tab_oop":              "🏛 OOP",
        "tab_files":            "📁 Files",
        "tab_exceptions":       "⚠ Exceptions",
        "tab_modules":          "📚 Modules & packages",
        "tab_stdlib":           "🛠 Standard library",
        "tab_libs":             "🌟 Popular libraries",
        "tab_async":            "⚡ Asyncio",
        "tab_concurrency":      "🧵 Concurrency",
        "tab_snippets":         "✨ Snippets",
        "tab_best":             "🏆 Best Practices",
        "section_opacity":      "🪟  Window opacity",
        "section_font":         "🔤  Code font size",
        "section_code_family":  "💻  Code font",
        "section_ui_family":    "🅰  UI font",
        "section_anim":         "🎞  Animation speed",
        "section_behavior":     "⚡  Behavior",
        "auto_copy":            "Auto-copy code on click",
        "show_line_no":         "Show line numbers",
        "decorations_toggle":   "Decorative background (floating globs)",
        "btn_reset":            "Reset",
        "btn_cancel":           "Cancel",
        "btn_apply":            "Apply",
        # About
        "about_title":          "About",
        "about_app":            "🎙 VoxCore",
        "about_subtitle":       "Interactive cheat sheet for programming languages",
        "about_version":        "Version",
        "about_python":         "Python",
        "about_platform":       "Platform",
        "about_theme":          "Theme",
        "about_hotkeys":        "Hotkeys:",
        "hk_settings":          "  Ctrl+,  — Settings",
        "hk_search":            "  Ctrl+F  — Search",
        "hk_export":            "  Ctrl+E  — Export tab to Markdown",
        "hk_about":             "  F1      — This window",
        "btn_close":            "Close",
        # Export / dialogs
        "export_title":         "Save as Markdown",
        "export_done":          "Saved:\n{path}",
        "export_empty":         "Current tab is empty.",
        "export_failed":        "Failed to save:\n{err}",
        "export_caption":       "Export",
        # Videos tab
        "videos_title":         "Useful videos",
        "videos_subtitle":      "Hand-picked videos for each Python topic.",
        "video_open":           "▶ Open in browser",
        "video_duration":       "Length",
        "video_level_beginner": "Beginner",
        "video_level_inter":    "Intermediate",
        "video_level_advanced": "Advanced",
        # Quiz tab
        "quiz_title":           "Python quiz",
        "quiz_subtitle":        "Test your knowledge. Pick a difficulty and go.",
        "quiz_pick_level":      "Choose a difficulty:",
        "quiz_easy":            "🟢 Easy",
        "quiz_medium":          "🟡 Medium",
        "quiz_hard":            "🔴 Hard",
        "quiz_easy_desc":       "Basic syntax, types, simple operations.",
        "quiz_medium_desc":     "Functions, OOP, collections, exceptions.",
        "quiz_hard_desc":       "Advanced topics: decorators, asyncio, GIL, metaclasses.",
        "quiz_q":               "Question {n} of {total}",
        "quiz_score":           "Score: {score} / {total}",
        "quiz_correct":         "✓ Correct!",
        "quiz_wrong":           "✗ Wrong. Right answer: {answer}",
        "quiz_next":            "Next →",
        "quiz_finish":          "Finish",
        "quiz_result":          "Result",
        "quiz_result_msg":      "You answered {score} of {total} correctly.",
        "quiz_again":           "Try again",
        "quiz_back":            "← Back to levels",
        "quiz_grade_perfect":   "🏆 Perfect! You really know Python.",
        "quiz_grade_great":     "💪 Great job, keep it going!",
        "quiz_grade_ok":        "👍 Not bad, room to grow.",
        "quiz_grade_low":       "📚 Worth revisiting the sections.",
    },
    "fr": {
        "app_subtitle":         "Python 3.10 – 3.13",
        "search_placeholder":   "🔍  Rechercher...",
        "theme_to_light":       "🎨 Thème",
        "theme_to_motion":      "🎨 Thème",
        "theme_to_dark":        "🎨 Thème",
        "settings":             "⚙ Paramètres",
        "about":                "ℹ",
        "tab_favorites":        "★ Favoris",
        "tab_recent":           "🕘 Récents",
        "tab_videos":           "🎬 Vidéos",
        "tab_quiz":             "🧠 Quiz",
        # Splash (language picker)
        "splash_title":         "Choisissez votre langage de programmation",
        "splash_subtitle":      "12 langages avec sections de code, vidéos et tests à trois niveaux.",
        "splash_hint":          "Cliquez sur une tuile ou appuyez sur Esc pour quitter.",
        "splash_skip":          "Continuer →",
        "splash_available":     "DISPONIBLE",
        "splash_soon":          "BIENTÔT",
        "change_prog_lang":     "Changer de langage",
        "sections_count":       "{n} sections",
        "found_count":          "Trouvé : {n}",
        "search_title":         'Recherche : "{q}"',
        "nothing_found":        "Aucun résultat 🔍",
        "fav_empty":            "Aucun favori pour le moment.\nCliquez sur ☆ sur un bloc.",
        "recent_empty":         "Les sections ouvertes récemment\napparaîtront ici.",
        "copy":                 "⎘ Copier",
        "loading":              "chargement…",
        # Settings window
        "settings_title":       "Paramètres",
        "settings_header":      "⚙  Paramètres",
        "settings_subtitle":    "Personnalisez l'apparence et le comportement de l'application.",
        "section_theme":        "🎨  Thème",
        "theme_dark":           "🌙 Sombre",
        "theme_light":          "☀ Clair",
        "theme_motion":         "🌫 Motion Blur",
        "theme_aqua":           "🌊 Aqua",
        "theme_sand":           "🏜 Sand",
        "theme_sunset":         "🌅 Sunset",
        "theme_forest":         "🌲 Forest",
        "theme_codex":          "🤖 Codex",
        "theme_hint":           "Motion Blur — transitions animées. Aqua / Sand / Sunset / Forest — palettes colorées. Codex — minimaliste façon OpenAI.",
        "section_lang":         "🌐  Langue de l'interface",
        "lang_ru":              "Russe",
        "lang_en":              "Anglais",
        "lang_fr":              "Français",
        "section_leds":         "💡  LED sur les bords",
        "leds_toggle":          "Activer les LED",
        "leds_hint":            "Lueur néon douce le long des bords de la fenêtre.",
        "leds_position":        "Position",
        "leds_position_off":    "Désactivé",
        "leds_position_left":   "Gauche",
        "leds_position_right":  "Droite",
        "leds_position_both":   "Les deux côtés",
        "leds_position_top":    "Haut",
        "leds_position_bottom": "Bas",
        "leds_position_all":    "Tous les bords",
        "leds_color_mode":      "Mode de couleur",
        "leds_mode_rainbow":    "🌈 Arc-en-ciel",
        "leds_mode_solid":      "🎨 Couleur unie",
        "leds_mode_accent":     "✨ Accent du thème",
        "leds_mode_2026":       "🛸 2026 (cyber)",
        "leds_pick_color":      "Choisir une couleur",
        "leds_width":           "Épaisseur LED",
        # Sections (tabs)
        "tab_basics":           "🐍 Bases",
        "tab_flow":             "🔀 Contrôle de flux",
        "tab_functions":        "🧩 Fonctions",
        "tab_data":             "📦 Structures de données",
        "tab_oop":              "🏛 POO",
        "tab_files":            "📁 Fichiers",
        "tab_exceptions":       "⚠ Exceptions",
        "tab_modules":          "📚 Modules et paquets",
        "tab_stdlib":           "🛠 Bibliothèque standard",
        "tab_libs":             "🌟 Bibliothèques populaires",
        "tab_async":            "⚡ Asyncio",
        "tab_concurrency":      "🧵 Concurrence",
        "tab_snippets":         "✨ Astuces",
        "tab_best":             "🏆 Bonnes pratiques",
        "section_opacity":      "🪟  Opacité de la fenêtre",
        "section_font":         "🔤  Taille de police du code",
        "section_code_family":  "💻  Police du code",
        "section_ui_family":    "🅰  Police de l'interface",
        "section_anim":         "🎞  Vitesse des animations",
        "section_behavior":     "⚡  Comportement",
        "auto_copy":            "Copier le code au clic",
        "show_line_no":         "Afficher les numéros de ligne",
        "decorations_toggle":   "Décor de fond (globules flottants)",
        "btn_reset":            "Réinitialiser",
        "btn_cancel":           "Annuler",
        "btn_apply":            "Appliquer",
        # About
        "about_title":          "À propos",
        "about_app":            "🎙 VoxCore",
        "about_subtitle":       "Aide-mémoire interactif des langages de programmation",
        "about_version":        "Version",
        "about_python":         "Python",
        "about_platform":       "Plateforme",
        "about_theme":          "Thème",
        "about_hotkeys":        "Raccourcis :",
        "hk_settings":          "  Ctrl+,  — Paramètres",
        "hk_search":            "  Ctrl+F  — Rechercher",
        "hk_export":            "  Ctrl+E  — Exporter l'onglet en Markdown",
        "hk_about":             "  F1      — Cette fenêtre",
        "btn_close":            "Fermer",
        # Export / dialogs
        "export_title":         "Enregistrer en Markdown",
        "export_done":          "Enregistré :\n{path}",
        "export_empty":         "L'onglet courant est vide.",
        "export_failed":        "Impossible d'enregistrer :\n{err}",
        "export_caption":       "Export",
        # Videos tab
        "videos_title":         "Vidéos utiles",
        "videos_subtitle":      "Sélection de vidéos pour chaque thème Python.",
        "video_open":           "▶ Ouvrir dans le navigateur",
        "video_duration":       "Durée",
        "video_level_beginner": "Débutant",
        "video_level_inter":    "Intermédiaire",
        "video_level_advanced": "Avancé",
        # Quiz tab
        "quiz_title":           "Quiz Python",
        "quiz_subtitle":        "Testez vos connaissances. Choisissez un niveau et c'est parti.",
        "quiz_pick_level":      "Choisissez la difficulté :",
        "quiz_easy":            "🟢 Facile",
        "quiz_medium":          "🟡 Moyen",
        "quiz_hard":            "🔴 Difficile",
        "quiz_easy_desc":       "Syntaxe de base, types, opérations simples.",
        "quiz_medium_desc":     "Fonctions, POO, collections, exceptions.",
        "quiz_hard_desc":       "Sujets avancés : décorateurs, asyncio, GIL, métaclasses.",
        "quiz_q":               "Question {n} sur {total}",
        "quiz_score":           "Score : {score} / {total}",
        "quiz_correct":         "✓ Bonne réponse !",
        "quiz_wrong":           "✗ Faux. Bonne réponse : {answer}",
        "quiz_next":            "Suivant →",
        "quiz_finish":          "Terminer",
        "quiz_result":          "Résultat",
        "quiz_result_msg":      "Vous avez répondu correctement à {score} sur {total}.",
        "quiz_again":           "Recommencer",
        "quiz_back":            "← Retour aux niveaux",
        "quiz_grade_perfect":   "🏆 Parfait ! Vous maîtrisez Python.",
        "quiz_grade_great":     "💪 Excellent, continuez comme ça !",
        "quiz_grade_ok":        "👍 Pas mal, à perfectionner.",
        "quiz_grade_low":       "📚 Une relecture des sections s'impose.",
    },
}


def t(key: str, **kwargs) -> str:
    """Возвращает локализованную строку. Падает на ru, потом на сам key."""
    lang = SETTINGS.get("language", "ru")
    table = TRANSLATIONS.get(lang) or TRANSLATIONS["ru"]
    s = table.get(key) or TRANSLATIONS["ru"].get(key, key)
    if kwargs:
        try: return s.format(**kwargs)
        except Exception: return s
    return s


# Маппинг исходных (русских) имён вкладок в SECTIONS на ключи переводов.
# Позволяет локализовать названия табов без правки контента.
_TAB_KEYS = {
    "Основы":                   "tab_basics",
    "Управление потоком":       "tab_flow",
    "Функции":                  "tab_functions",
    "Структуры данных":         "tab_data",
    "ООП":                      "tab_oop",
    "Файлы":                    "tab_files",
    "Исключения":               "tab_exceptions",
    "Модули и пакеты":          "tab_modules",
    "Стандартная библиотека":   "tab_stdlib",
    "Популярные библиотеки":    "tab_libs",
    "Asyncio":                  "tab_async",
    "Многопоточность":          "tab_concurrency",
    "Сниппеты":                 "tab_snippets",
    "Best Practices":           "tab_best",
}


def tab_label(raw_name: str) -> str:
    """Локализованное имя вкладки из «сырого» (русского) ключа SECTIONS."""
    key = _TAB_KEYS.get(raw_name)
    if key is None:
        return raw_name
    return t(key)


# ── Section content overrides for non-default languages ──────
# Структура: SECTION_OVERRIDES[lang][russian_title] = {"title": ..., "description": ..., "code": ..., "tags": [...]}
# Если ключа нет — используется оригинальная (русская) секция.
SECTION_OVERRIDES: dict = {"en": {}, "fr": {}}

# ── English translations for sections ───────────────────────
# Заголовки уже на английском, поэтому в основном переводим
# описание и комментарии в коде. Имена идентификаторов (cases,
# переменные на латинице) сохраняем как есть.

SECTION_OVERRIDES["en"]["Variables & Data Types"] = {
    "description": (
        "Python is a dynamically typed language. The type of a variable is "
        "inferred from the assigned value. Built-in types include int, "
        "float, str, bool, None and bytes."
    ),
    "code": '''\
# ── Integers ──────────────────────────────────
x = 42
big = 1_000_000          # underscores improve readability
binary = 0b1010          # 10 in binary
hexa = 0xFF              # 255 in hexadecimal

# ── Floats ────────────────────────────────────
pi = 3.14159
sci = 1.5e-3             # 0.0015

# ── Strings ───────────────────────────────────
name = "Alice"
multi = """A string
spanning multiple lines"""
raw = r"C:\\Users\\path"  # raw string, \\ is not escaped

# ── Booleans ──────────────────────────────────
is_active = True
is_empty  = False

# ── None ──────────────────────────────────────
result = None            # absence of value

# ── Type checks ───────────────────────────────
print(type(x))           # <class 'int'>
print(isinstance(x, int))# True

# ── Type conversion ───────────────────────────
s = str(42)              # "42"
n = int("10")            # 10
f = float("3.14")        # 3.14
b = bool(0)              # False  (0, "", [], {} → False)

# ── Type annotations (Python 3.5+) ────────────
age: int = 25
greeting: str = "Hello"
''',
}

SECTION_OVERRIDES["en"]["Operators"] = {
    "description": (
        "Python supports arithmetic, comparison, logical and bitwise "
        "operators, plus membership and identity operators."
    ),
    "code": '''\
# ── Arithmetic ────────────────────────────────
print(7 + 3)     # 10
print(7 - 3)     # 4
print(7 * 3)     # 21
print(7 / 3)     # 2.333... (always float)
print(7 // 3)    # 2  (integer division)
print(7 % 3)     # 1  (remainder)
print(2 ** 10)   # 1024 (exponent)

# ── Assignment ────────────────────────────────
x = 10
x += 5    # x = 15
x -= 3    # x = 12
x *= 2    # x = 24
x //= 5   # x = 4
x **= 3   # x = 64

# ── Comparison ────────────────────────────────
print(5 == 5)    # True
print(5 != 4)    # True
print(5 > 3)     # True
print(5 <= 5)    # True

# ── Logical ───────────────────────────────────
print(True and False)  # False
print(True or  False)  # True
print(not True)        # False

# Comparison chains
x = 5
print(1 < x < 10)      # True

# ── Membership ────────────────────────────────
print(3 in [1, 2, 3])          # True
print("py" in "python")        # True

# ── Identity ──────────────────────────────────
a = [1, 2]
b = a
print(a is b)   # True  (same object)
print(a is not [1, 2])  # True (different objects)

# ── Bitwise ───────────────────────────────────
print(0b1010 & 0b1100)  # 8  (AND)
print(0b1010 | 0b1100)  # 14 (OR)
print(0b1010 ^ 0b1100)  # 6  (XOR)
print(~0b1010)           # -11
print(1 << 3)            # 8  (left shift)
print(8 >> 2)            # 2  (right shift)

# ── Walrus operator := (Python 3.8+) ─────────
if (n := len("hello")) > 3:
    print(f"Long string: {n} chars")
''',
}

SECTION_OVERRIDES["en"]["Input / Output & f-strings"] = {
    "description": (
        "print() writes to stdout, input() reads a line from the user. "
        "f-strings (Python 3.6+) are the most modern and fastest way to "
        "format text."
    ),
    "code": '''\
# ── print ─────────────────────────────────────
print("Hello, World!")
print("a", "b", "c", sep=" | ")   # a | b | c
print("Line 1", end="")
print(" — continues")              # no newline

# ── input ─────────────────────────────────────
# name = input("Name: ")
# age  = int(input("Age: "))

# ── f-strings (Python 3.6+) ───────────────────
name = "Alice"
age  = 30
print(f"Hi, {name}! You are {age}.")

# Expressions inside an f-string
print(f"2 ** 10 = {2 ** 10}")
print(f"PI ≈ {3.14159:.2f}")       # number formatting

# Alignment and width
print(f"{'left':<10}|{'center':^10}|{'right':>10}")

# Thousands separator
big = 1_234_567
print(f"{big:,}")                  # 1,234,567

# Debug form (Python 3.8+)
x = 42
print(f"{x = }")                   # x = 42

# Nested expressions
items = [1, 2, 3]
print(f"Sum: {sum(items)}")

# ── str.format() ──────────────────────────────
print("Hello, {}! Age: {}".format("Bob", 25))
print("{name} is {age}".format(name="Eve", age=20))

# ── % formatting (legacy) ─────────────────────
print("Pi = %.4f" % 3.14159)

# ── repr vs str ───────────────────────────────
print(repr("hello\n"))   # 'hello\\n' — escaped form
print(str("hello\n"))    # hello  (+ newline)
''',
}


def loc_section(sec: dict) -> dict:
    """Возвращает локализованную версию секции под текущий язык.

    Не модифицирует исходник: если перевод найден, отдаём «слитую»
    копию с заменёнными полями. Для языков без полного перевода
    кода (например, fr) поля смешиваются с en-переводом, чтобы
    в коде не оставалось русских комментариев.
    """
    lang = SETTINGS.get("language", "ru")
    title = sec.get("title")

    if lang == "ru":
        return sec

    # начнём с английского как базы (особенно важно для fr — там
    # код уже на латинице с английскими комментариями)
    base = sec
    en_patch = SECTION_OVERRIDES.get("en", {}).get(title)
    if en_patch:
        base = dict(sec)
        base.update(en_patch)

    if lang == "en":
        return base

    # Накладываем перевод текущего языка (если есть)
    patch = SECTION_OVERRIDES.get(lang, {}).get(title)
    if not patch:
        return base
    merged = dict(base)
    merged.update(patch)
    return merged


# ── Curated videos ──────────────────────────────────────────
# Подборка YouTube-видео по темам Python. URL — публичные ролики
# официальных образовательных каналов (Corey Schafer, mCoding,
# ArjanCodes, freeCodeCamp, Real Python).
VIDEOS = [
    {
        "topic":    "tab_basics",
        "title":    {"ru": "Python для начинающих — основы",
                     "en": "Python for beginners — basics",
                     "fr": "Python pour débutants — bases"},
        "channel":  "freeCodeCamp",
        "duration": "4h 26m",
        "level":    "beginner",
        "url":      "https://www.youtube.com/watch?v=rfscVS0vtbw",
    },
    {
        "topic":    "tab_basics",
        "title":    {"ru": "Переменные и f-строки",
                     "en": "Variables and f-strings",
                     "fr": "Variables et f-strings"},
        "channel":  "Corey Schafer",
        "duration": "23m",
        "level":    "beginner",
        "url":      "https://www.youtube.com/watch?v=nGIg40xs9e4",
    },
    {
        "topic":    "tab_flow",
        "title":    {"ru": "if / else и циклы",
                     "en": "if / else and loops",
                     "fr": "if / else et boucles"},
        "channel":  "Corey Schafer",
        "duration": "32m",
        "level":    "beginner",
        "url":      "https://www.youtube.com/watch?v=DZwmZ8Usvnk",
    },
    {
        "topic":    "tab_flow",
        "title":    {"ru": "match-case (Python 3.10)",
                     "en": "match-case (Python 3.10)",
                     "fr": "match-case (Python 3.10)"},
        "channel":  "mCoding",
        "duration": "13m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=ASRqxdGstAQ",
    },
    {
        "topic":    "tab_functions",
        "title":    {"ru": "Функции, *args и **kwargs",
                     "en": "Functions, *args and **kwargs",
                     "fr": "Fonctions, *args et **kwargs"},
        "channel":  "Corey Schafer",
        "duration": "31m",
        "level":    "beginner",
        "url":      "https://www.youtube.com/watch?v=9wd50TKv_OQ",
    },
    {
        "topic":    "tab_functions",
        "title":    {"ru": "Декораторы — глубокое погружение",
                     "en": "Decorators — deep dive",
                     "fr": "Décorateurs — plongée profonde"},
        "channel":  "Corey Schafer",
        "duration": "29m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=FsAPt_9Bf3U",
    },
    {
        "topic":    "tab_data",
        "title":    {"ru": "Списки, кортежи, множества",
                     "en": "Lists, tuples, sets",
                     "fr": "Listes, tuples, ensembles"},
        "channel":  "Corey Schafer",
        "duration": "31m",
        "level":    "beginner",
        "url":      "https://www.youtube.com/watch?v=W8KRzm-HUcc",
    },
    {
        "topic":    "tab_data",
        "title":    {"ru": "Comprehensions",
                     "en": "Comprehensions",
                     "fr": "Comprehensions"},
        "channel":  "Corey Schafer",
        "duration": "21m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=3dt4OGnU5sM",
    },
    {
        "topic":    "tab_oop",
        "title":    {"ru": "Классы — введение в ООП",
                     "en": "Classes — intro to OOP",
                     "fr": "Classes — intro à la POO"},
        "channel":  "Corey Schafer",
        "duration": "15m",
        "level":    "beginner",
        "url":      "https://www.youtube.com/watch?v=ZDa-Z5JzLYM",
    },
    {
        "topic":    "tab_oop",
        "title":    {"ru": "Магические (dunder) методы",
                     "en": "Magic (dunder) methods",
                     "fr": "Méthodes magiques (dunder)"},
        "channel":  "Corey Schafer",
        "duration": "21m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=3ohzBxoFHAY",
    },
    {
        "topic":    "tab_oop",
        "title":    {"ru": "Dataclasses",
                     "en": "Dataclasses",
                     "fr": "Dataclasses"},
        "channel":  "ArjanCodes",
        "duration": "20m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=vBH6GRJ1REM",
    },
    {
        "topic":    "tab_files",
        "title":    {"ru": "Чтение и запись файлов",
                     "en": "Reading and writing files",
                     "fr": "Lire et écrire des fichiers"},
        "channel":  "Corey Schafer",
        "duration": "32m",
        "level":    "beginner",
        "url":      "https://www.youtube.com/watch?v=Uh2ebFW8OYM",
    },
    {
        "topic":    "tab_files",
        "title":    {"ru": "pathlib — современная работа с путями",
                     "en": "pathlib — modern paths",
                     "fr": "pathlib — chemins modernes"},
        "channel":  "Real Python",
        "duration": "12m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=UcKkmwirGRg",
    },
    {
        "topic":    "tab_exceptions",
        "title":    {"ru": "Исключения: try / except",
                     "en": "Exceptions: try / except",
                     "fr": "Exceptions : try / except"},
        "channel":  "Corey Schafer",
        "duration": "17m",
        "level":    "beginner",
        "url":      "https://www.youtube.com/watch?v=NIWwJbo-9_8",
    },
    {
        "topic":    "tab_modules",
        "title":    {"ru": "Модули и пакеты",
                     "en": "Modules and packages",
                     "fr": "Modules et paquets"},
        "channel":  "Corey Schafer",
        "duration": "20m",
        "level":    "beginner",
        "url":      "https://www.youtube.com/watch?v=CqvZ3vGoGs0",
    },
    {
        "topic":    "tab_stdlib",
        "title":    {"ru": "itertools и functools",
                     "en": "itertools and functools",
                     "fr": "itertools et functools"},
        "channel":  "mCoding",
        "duration": "15m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=Qew3CzD5ESY",
    },
    {
        "topic":    "tab_stdlib",
        "title":    {"ru": "Регулярные выражения",
                     "en": "Regular expressions",
                     "fr": "Expressions régulières"},
        "channel":  "Corey Schafer",
        "duration": "52m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=K8L6KVGG-7o",
    },
    {
        "topic":    "tab_libs",
        "title":    {"ru": "requests — работа с HTTP",
                     "en": "requests — HTTP basics",
                     "fr": "requests — bases HTTP"},
        "channel":  "Corey Schafer",
        "duration": "20m",
        "level":    "beginner",
        "url":      "https://www.youtube.com/watch?v=tb8gHvYlCFs",
    },
    {
        "topic":    "tab_libs",
        "title":    {"ru": "pandas за час",
                     "en": "pandas in an hour",
                     "fr": "pandas en une heure"},
        "channel":  "Keith Galli",
        "duration": "1h 26m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=vmEHCJofslg",
    },
    {
        "topic":    "tab_libs",
        "title":    {"ru": "NumPy за час",
                     "en": "NumPy in an hour",
                     "fr": "NumPy en une heure"},
        "channel":  "Keith Galli",
        "duration": "58m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=GB9ByFAIAH4",
    },
    {
        "topic":    "tab_async",
        "title":    {"ru": "asyncio — основы",
                     "en": "asyncio — basics",
                     "fr": "asyncio — bases"},
        "channel":  "ArjanCodes",
        "duration": "30m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=t5Bo1Je9EmE",
    },
    {
        "topic":    "tab_async",
        "title":    {"ru": "async / await изнутри",
                     "en": "async / await internals",
                     "fr": "async / await en profondeur"},
        "channel":  "mCoding",
        "duration": "16m",
        "level":    "advanced",
        "url":      "https://www.youtube.com/watch?v=R6eOe1SWYQk",
    },
    {
        "topic":    "tab_concurrency",
        "title":    {"ru": "GIL — что это и зачем",
                     "en": "GIL — what and why",
                     "fr": "GIL — qu'est-ce et pourquoi"},
        "channel":  "mCoding",
        "duration": "10m",
        "level":    "advanced",
        "url":      "https://www.youtube.com/watch?v=XVcRQ6T9RHo",
    },
    {
        "topic":    "tab_concurrency",
        "title":    {"ru": "threading vs multiprocessing",
                     "en": "threading vs multiprocessing",
                     "fr": "threading vs multiprocessing"},
        "channel":  "ArjanCodes",
        "duration": "23m",
        "level":    "advanced",
        "url":      "https://www.youtube.com/watch?v=AZnGRKFUU0c",
    },
    {
        "topic":    "tab_best",
        "title":    {"ru": "Чистый код на Python",
                     "en": "Clean code in Python",
                     "fr": "Code propre en Python"},
        "channel":  "ArjanCodes",
        "duration": "32m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=8bZh5LMaSmE",
    },
    {
        "topic":    "tab_best",
        "title":    {"ru": "pytest за 60 минут",
                     "en": "pytest in 60 minutes",
                     "fr": "pytest en 60 minutes"},
        "channel":  "ArjanCodes",
        "duration": "60m",
        "level":    "intermediate",
        "url":      "https://www.youtube.com/watch?v=cHYq1MRoyI0",
    },
    {
        "topic":    "tab_snippets",
        "title":    {"ru": "10 крутых трюков Python",
                     "en": "10 cool Python tricks",
                     "fr": "10 astuces Python sympas"},
        "channel":  "Indently",
        "duration": "11m",
        "level":    "beginner",
        "url":      "https://www.youtube.com/watch?v=zM9bxOixeNE",
    },
]


# ── Quiz questions ──────────────────────────────────────────
# Три уровня сложности, ~10 вопросов на уровень.
# Каждый вопрос: question, options[4], answer (индекс).
# Текст вопросов подаётся через мультиязычный dict.

def _qm(ru: str, en: str, fr: str) -> dict:
    return {"ru": ru, "en": en, "fr": fr}


QUIZ = {
    "easy": [
        {
            "q": _qm(
                "Какой результат у выражения `7 // 2` ?",
                "What does `7 // 2` evaluate to?",
                "Que vaut `7 // 2` ?",
            ),
            "options": ["3", "3.5", "4", "0"],
            "answer": 0,
        },
        {
            "q": _qm(
                "Какой тип у значения `True` ?",
                "What type is the value `True`?",
                "Quel est le type de `True` ?",
            ),
            "options": ["int", "bool", "str", "NoneType"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что выведет `print(\"py\" * 3)` ?",
                "What does `print(\"py\" * 3)` print?",
                "Que produit `print(\"py\" * 3)` ?",
            ),
            "options": ["py3", "pypypy", "TypeError", "py py py"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Как получить длину списка `lst` ?",
                "How do you get the length of list `lst`?",
                "Comment obtenir la taille d'une liste `lst` ?",
            ),
            "options": ["lst.size", "size(lst)", "len(lst)", "lst.length()"],
            "answer": 2,
        },
        {
            "q": _qm(
                "Что вернёт `bool([])` ?",
                "What does `bool([])` return?",
                "Que retourne `bool([])` ?",
            ),
            "options": ["True", "False", "None", "Ошибка"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Какой оператор используется для возведения в степень?",
                "Which operator is used for exponentiation?",
                "Quel opérateur sert à l'exponentiation ?",
            ),
            "options": ["^", "**", "//", "%%"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Какой из этих типов изменяемый (mutable)?",
                "Which of these types is mutable?",
                "Lequel de ces types est mutable ?",
            ),
            "options": ["tuple", "str", "list", "frozenset"],
            "answer": 2,
        },
        {
            "q": _qm(
                "Что выведет `print(type(3.14))` ?",
                "What does `print(type(3.14))` print?",
                "Que produit `print(type(3.14))` ?",
            ),
            "options": ["<class 'int'>", "<class 'float'>",
                       "<class 'double'>", "<class 'number'>"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Как корректно начать комментарий в Python?",
                "How do you start a comment in Python?",
                "Comment commencer un commentaire en Python ?",
            ),
            "options": ["//", "/*", "#", "--"],
            "answer": 2,
        },
        {
            "q": _qm(
                "Какой результат `len(\"hello\")` ?",
                "What is `len(\"hello\")` ?",
                "Que vaut `len(\"hello\")` ?",
            ),
            "options": ["4", "5", "6", "Ошибка"],
            "answer": 1,
        },
    ],
    "medium": [
        {
            "q": _qm(
                "Что выведет `print([x*2 for x in range(3)])` ?",
                "What does `print([x*2 for x in range(3)])` print?",
                "Que produit `print([x*2 for x in range(3)])` ?",
            ),
            "options": ["[0, 1, 2]", "[0, 2, 4]", "[2, 4, 6]", "[1, 2, 3]"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Какой из методов добавляет элемент в конец списка?",
                "Which method appends an item to the end of a list?",
                "Quelle méthode ajoute un élément à la fin d'une liste ?",
            ),
            "options": ["push", "append", "add", "insert"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что делает оператор `is` ?",
                "What does the `is` operator do?",
                "Que fait l'opérateur `is` ?",
            ),
            "options": [
                "Сравнивает значения",
                "Сравнивает идентичность объектов",
                "Проверяет наличие в коллекции",
                "Это синоним ==",
            ],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что произойдёт при `d[\"k\"]`, если ключ \"k\" отсутствует?",
                "What happens with `d[\"k\"]` when key \"k\" is missing?",
                "Que se passe-t-il avec `d[\"k\"]` si la clé \"k\" est absente ?",
            ),
            "options": ["Вернёт None", "KeyError", "ValueError", "Создаст ключ"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что такое `*args` в сигнатуре функции?",
                "What is `*args` in a function signature?",
                "Que désigne `*args` dans une signature de fonction ?",
            ),
            "options": [
                "Указатель на аргумент",
                "Кортеж из позиционных аргументов",
                "Словарь аргументов",
                "Глобальная переменная",
            ],
            "answer": 1,
        },
        {
            "q": _qm(
                "Какой метод преобразует строку в верхний регистр?",
                "Which method converts a string to uppercase?",
                "Quelle méthode met une chaîne en majuscules ?",
            ),
            "options": [".upper()", ".uppercase()", ".to_upper()", ".caps()"],
            "answer": 0,
        },
        {
            "q": _qm(
                "Что такое генератор?",
                "What is a generator?",
                "Qu'est-ce qu'un générateur ?",
            ),
            "options": [
                "Список чисел",
                "Функция, возвращающая итератор через yield",
                "Класс с методом __next__",
                "Словарь с ленивыми значениями",
            ],
            "answer": 1,
        },
        {
            "q": _qm(
                "Какой из вариантов корректно создаёт пустой словарь?",
                "Which correctly creates an empty dict?",
                "Quelle option crée un dict vide correctement ?",
            ),
            "options": ["{}", "[]", "()", "set()"],
            "answer": 0,
        },
        {
            "q": _qm(
                "Что вернёт `sorted([3,1,2])` ?",
                "What does `sorted([3,1,2])` return?",
                "Que retourne `sorted([3,1,2])` ?",
            ),
            "options": ["[3,1,2]", "[1,2,3]", "[2,1,3]", "None"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что напишет `try/except/finally` блок?",
                "What does `finally` do in try/except?",
                "Que fait `finally` dans try/except ?",
            ),
            "options": [
                "Выполняется при ошибке",
                "Выполняется при отсутствии ошибки",
                "Выполняется ВСЕГДА",
                "Запрещает повторный вызов",
            ],
            "answer": 2,
        },
    ],
    "hard": [
        {
            "q": _qm(
                "Что выведет:\n```\ndef f(x=[]):\n    x.append(1)\n    return x\nprint(f()); print(f())\n```",
                "What does this print?\n```\ndef f(x=[]):\n    x.append(1)\n    return x\nprint(f()); print(f())\n```",
                "Que produit ce code ?\n```\ndef f(x=[]):\n    x.append(1)\n    return x\nprint(f()); print(f())\n```",
            ),
            "options": ["[1] [1]", "[1] [1, 1]", "Ошибка", "[] [1]"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что такое GIL?",
                "What is the GIL?",
                "Qu'est-ce que le GIL ?",
            ),
            "options": [
                "Сборщик мусора",
                "Global Interpreter Lock — блокировка байткода в CPython",
                "Графическая библиотека",
                "Интерфейс командной строки",
            ],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что делает `@staticmethod` ?",
                "What does `@staticmethod` do?",
                "Que fait `@staticmethod` ?",
            ),
            "options": [
                "Делает метод приватным",
                "Метод не получает self/cls",
                "Делает класс синглтоном",
                "Запрещает наследование",
            ],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что выведет `print(0.1 + 0.2 == 0.3)` ?",
                "What does `print(0.1 + 0.2 == 0.3)` print?",
                "Que produit `print(0.1 + 0.2 == 0.3)` ?",
            ),
            "options": ["True", "False", "Ошибка", "0.3"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что произойдёт с `await` вне `async def` ?",
                "What happens with `await` outside `async def`?",
                "Que se passe-t-il avec `await` hors `async def` ?",
            ),
            "options": [
                "Просто выполнится",
                "SyntaxError",
                "Игнорируется",
                "Возвращает None",
            ],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что делает `yield from` ?",
                "What does `yield from` do?",
                "Que fait `yield from` ?",
            ),
            "options": [
                "Делегирует генерацию в другой итерируемый объект",
                "Завершает генератор",
                "Выводит из функции",
                "Создаёт корутину",
            ],
            "answer": 0,
        },
        {
            "q": _qm(
                "Что делает метод `__slots__` в классе?",
                "What does `__slots__` do in a class?",
                "À quoi sert `__slots__` dans une classe ?",
            ),
            "options": [
                "Создаёт приватные атрибуты",
                "Ограничивает атрибуты и экономит память",
                "Запрещает наследование",
                "Делает класс immutable",
            ],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что выведет:\n```\nx = [1,2,3]\ny = x\ny.append(4)\nprint(x)\n```",
                "What does this print?\n```\nx = [1,2,3]\ny = x\ny.append(4)\nprint(x)\n```",
                "Que produit :\n```\nx = [1,2,3]\ny = x\ny.append(4)\nprint(x)\n```",
            ),
            "options": ["[1,2,3]", "[1,2,3,4]", "[4,1,2,3]", "Ошибка"],
            "answer": 1,
        },
        {
            "q": _qm(
                "Что такое метакласс?",
                "What is a metaclass?",
                "Qu'est-ce qu'une métaclasse ?",
            ),
            "options": [
                "Абстрактный класс",
                "Класс, чьи экземпляры — другие классы",
                "Класс с одним методом",
                "Базовый класс object",
            ],
            "answer": 1,
        },
        {
            "q": _qm(
                "Какова сложность операции `dict[key]` в среднем случае?",
                "Average-case time complexity of `dict[key]` ?",
                "Complexité moyenne de `dict[key]` ?",
            ),
            "options": ["O(n)", "O(log n)", "O(1)", "O(n log n)"],
            "answer": 2,
        },
    ],
}


def quiz_text(qd: dict) -> str:
    """Возвращает текст вопроса под текущий язык, с fallback на ru."""
    lang = SETTINGS.get("language", "ru")
    return qd.get(lang) or qd.get("ru") or ""


def video_title(v: dict) -> str:
    lang = SETTINGS.get("language", "ru")
    titles = v.get("title", {})
    return titles.get(lang) or titles.get("ru") or ""


# ── Multi-language content registry ──────────────────────────
# Для каждого языка программирования: список вкладок, видео,
# вопросов квиза. Заполняется ниже после определения PYTHON-данных
# (SECTIONS/VIDEOS/QUIZ) и блоков для других языков.

LANGUAGES_DATA: dict = {}


def current_sections():
    pl = SETTINGS.get("prog_lang", "python")
    data = LANGUAGES_DATA.get(pl)
    if data and "sections" in data:
        return data["sections"]
    return SECTIONS  # fallback на Python


def current_videos():
    pl = SETTINGS.get("prog_lang", "python")
    data = LANGUAGES_DATA.get(pl)
    if data and "videos" in data:
        return data["videos"]
    return VIDEOS


def current_quiz():
    pl = SETTINGS.get("prog_lang", "python")
    data = LANGUAGES_DATA.get(pl)
    if data and "quiz" in data:
        return data["quiz"]
    return QUIZ



# ── Syntax highlight helpers ──────────────────────────────────
import re

PYTHON_KEYWORDS = {
    "False", "None", "True", "and", "as", "assert", "async", "await",
    "break", "class", "continue", "def", "del", "elif", "else", "except",
    "finally", "for", "from", "global", "if", "import", "in", "is",
    "lambda", "nonlocal", "not", "or", "pass", "raise", "return",
    "try", "while", "with", "yield", "match", "case",
}

PYTHON_BUILTINS = {
    "print", "input", "len", "range", "type", "int", "str", "float",
    "list", "dict", "set", "tuple", "bool", "enumerate", "zip", "map",
    "filter", "sorted", "reversed", "sum", "min", "max", "abs", "round",
    "open", "super", "isinstance", "issubclass", "hasattr", "getattr",
    "setattr", "delattr", "callable", "property", "staticmethod",
    "classmethod", "vars", "dir", "id", "repr", "format", "iter", "next",
    "any", "all", "bytes", "bytearray", "complex", "frozenset", "object",
    "Exception", "ValueError", "TypeError", "KeyError", "IndexError",
    "AttributeError", "OSError", "IOError", "StopIteration",
}

TOKEN_PATTERNS = [
    ("comment",  r"#[^\n]*"),
    ("string",   r'"""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\''),
    ("number",   r"\b\d+\.?\d*\b"),
    ("keyword",  r"\b(" + "|".join(sorted(PYTHON_KEYWORDS, key=len, reverse=True)) + r")\b"),
    ("builtin",  r"\b(" + "|".join(sorted(PYTHON_BUILTINS, key=len, reverse=True)) + r")\b"),
    ("func",     r"\b([a-zA-Z_]\w*)\s*(?=\()"),
    ("decorator",r"@[a-zA-Z_][\w.]*"),
    ("operator", r"[+\-*/%=<>!&|^~@]+|\."),
]
TOKEN_RE = re.compile(
    "|".join(f"(?P<{name}>{pat})" for name, pat in TOKEN_PATTERNS),
    re.MULTILINE,
)


# ── Multi-language syntax highlighting ──────────────────────
# Описываем ключевые слова и шаблоны для разных языков.
# Регулярки строятся динамически в _build_language_re().

LANG_KEYWORDS = {
    "js": {  # JavaScript
        "keywords": {
            "break", "case", "catch", "class", "const", "continue", "debugger",
            "default", "delete", "do", "else", "export", "extends", "false",
            "finally", "for", "function", "if", "import", "in", "instanceof",
            "let", "new", "null", "of", "return", "super", "switch", "this",
            "throw", "true", "try", "typeof", "undefined", "var", "void",
            "while", "with", "yield", "async", "await", "static",
        },
        "builtins": {
            "console", "document", "window", "Math", "JSON", "Array", "Object",
            "String", "Number", "Boolean", "Promise", "Map", "Set", "Date",
            "Error", "RegExp", "Symbol", "parseInt", "parseFloat", "isNaN",
            "isFinite",
        },
        "comment": r"//[^\n]*|/\*[\s\S]*?\*/",
        "string":  r'`(?:[^`\\]|\\.)*`|"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'',
    },
    "ts": {
        "keywords": {
            "break", "case", "catch", "class", "const", "continue", "debugger",
            "default", "delete", "do", "else", "export", "extends", "false",
            "finally", "for", "function", "if", "import", "in", "instanceof",
            "interface", "let", "new", "null", "of", "return", "super",
            "switch", "this", "throw", "true", "try", "typeof", "undefined",
            "var", "void", "while", "with", "yield", "async", "await",
            "static", "readonly", "public", "private", "protected", "type",
            "enum", "namespace", "implements", "as",
        },
        "builtins": {
            "console", "Math", "JSON", "Array", "Object", "String", "Number",
            "Boolean", "Promise", "Map", "Set", "Date", "Error", "Record",
            "Partial", "Required", "Readonly", "Pick", "Omit",
        },
        "comment": r"//[^\n]*|/\*[\s\S]*?\*/",
        "string":  r'`(?:[^`\\]|\\.)*`|"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'',
    },
    "cpp": {
        "keywords": {
            "alignas", "alignof", "auto", "bool", "break", "case", "catch",
            "char", "class", "const", "constexpr", "continue", "decltype",
            "default", "delete", "do", "double", "else", "enum", "explicit",
            "export", "extern", "false", "float", "for", "friend", "goto",
            "if", "inline", "int", "long", "mutable", "namespace", "new",
            "noexcept", "nullptr", "operator", "private", "protected",
            "public", "register", "return", "short", "signed", "sizeof",
            "static", "static_cast", "struct", "switch", "template", "this",
            "throw", "true", "try", "typedef", "typename", "union", "unsigned",
            "using", "virtual", "void", "volatile", "while", "override",
            "final", "concept", "requires",
        },
        "builtins": {
            "std", "cout", "cin", "cerr", "endl", "string", "vector", "map",
            "set", "list", "queue", "stack", "array", "pair", "size_t",
            "shared_ptr", "unique_ptr", "make_shared", "make_unique",
            "iostream", "fstream", "sstream",
        },
        "comment": r"//[^\n]*|/\*[\s\S]*?\*/",
        "string":  r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'',
    },
    "java": {
        "keywords": {
            "abstract", "assert", "boolean", "break", "byte", "case", "catch",
            "char", "class", "const", "continue", "default", "do", "double",
            "else", "enum", "extends", "final", "finally", "float", "for",
            "goto", "if", "implements", "import", "instanceof", "int",
            "interface", "long", "native", "new", "null", "package", "private",
            "protected", "public", "return", "short", "static", "strictfp",
            "super", "switch", "synchronized", "this", "throw", "throws",
            "transient", "try", "void", "volatile", "while", "true", "false",
            "var", "yield", "record", "sealed", "permits",
        },
        "builtins": {
            "System", "out", "err", "in", "String", "Integer", "Double",
            "Boolean", "Object", "List", "ArrayList", "Map", "HashMap",
            "Set", "HashSet", "Optional", "Stream", "Math",
        },
        "comment": r"//[^\n]*|/\*[\s\S]*?\*/",
        "string":  r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'',
    },
    "go": {
        "keywords": {
            "break", "case", "chan", "const", "continue", "default", "defer",
            "else", "fallthrough", "for", "func", "go", "goto", "if", "import",
            "interface", "map", "package", "range", "return", "select",
            "struct", "switch", "type", "var", "true", "false", "nil",
        },
        "builtins": {
            "fmt", "Println", "Printf", "Sprintf", "make", "new", "len",
            "cap", "append", "copy", "delete", "panic", "recover", "string",
            "int", "int32", "int64", "float32", "float64", "bool", "byte",
            "rune", "error",
        },
        "comment": r"//[^\n]*|/\*[\s\S]*?\*/",
        "string":  r'`(?:[^`])*`|"(?:[^"\\]|\\.)*"',
    },
    "rust": {
        "keywords": {
            "as", "break", "const", "continue", "crate", "else", "enum",
            "extern", "false", "fn", "for", "if", "impl", "in", "let", "loop",
            "match", "mod", "move", "mut", "pub", "ref", "return", "self",
            "Self", "static", "struct", "super", "trait", "true", "type",
            "unsafe", "use", "where", "while", "async", "await", "dyn",
        },
        "builtins": {
            "println", "print", "eprintln", "vec", "format", "Vec", "String",
            "Option", "Result", "Some", "None", "Ok", "Err", "Box", "Rc",
            "Arc", "HashMap", "HashSet", "i32", "i64", "u32", "u64", "f32",
            "f64", "bool", "char", "str", "usize", "isize",
        },
        "comment": r"//[^\n]*|/\*[\s\S]*?\*/",
        "string":  r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'',
    },
    "c": {
        "keywords": {
            "auto", "break", "case", "char", "const", "continue", "default",
            "do", "double", "else", "enum", "extern", "float", "for", "goto",
            "if", "inline", "int", "long", "register", "restrict", "return",
            "short", "signed", "sizeof", "static", "struct", "switch",
            "typedef", "union", "unsigned", "void", "volatile", "while",
            "_Bool", "_Complex", "_Imaginary",
        },
        "builtins": {
            "printf", "scanf", "fprintf", "fscanf", "sprintf", "puts",
            "fputs", "gets", "fgets", "malloc", "calloc", "realloc", "free",
            "memcpy", "memset", "strlen", "strcpy", "strncpy", "strcmp",
            "FILE", "stdin", "stdout", "stderr", "NULL", "size_t", "ssize_t",
            "uint8_t", "uint16_t", "uint32_t", "uint64_t",
            "int8_t", "int16_t", "int32_t", "int64_t",
        },
        "comment": r"//[^\n]*|/\*[\s\S]*?\*/",
        "string":  r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'',
    },
    "ruby": {
        "keywords": {
            "BEGIN", "END", "alias", "and", "begin", "break", "case", "class",
            "def", "defined?", "do", "else", "elsif", "end", "ensure", "false",
            "for", "if", "in", "module", "next", "nil", "not", "or", "redo",
            "rescue", "retry", "return", "self", "super", "then", "true",
            "undef", "unless", "until", "when", "while", "yield", "lambda",
            "proc", "attr_accessor", "attr_reader", "attr_writer", "require",
            "require_relative", "include", "extend",
        },
        "builtins": {
            "puts", "print", "p", "pp", "gets", "raise", "loop", "Array",
            "Hash", "String", "Integer", "Float", "Symbol", "Range", "Proc",
            "Object", "Class", "Module", "Comparable", "Enumerable",
            "StandardError", "RuntimeError", "ArgumentError", "TypeError",
        },
        "comment": r"#[^\n]*|=begin[\s\S]*?=end",
        "string":  r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'',
    },
    "swift": {
        "keywords": {
            "associatedtype", "class", "deinit", "enum", "extension", "fileprivate",
            "func", "import", "init", "inout", "internal", "let", "open",
            "operator", "private", "protocol", "public", "rethrows", "static",
            "struct", "subscript", "typealias", "var", "break", "case",
            "continue", "default", "defer", "do", "else", "fallthrough", "for",
            "guard", "if", "in", "repeat", "return", "switch", "where", "while",
            "as", "Any", "catch", "false", "is", "nil", "super", "self", "Self",
            "throw", "throws", "true", "try", "async", "await", "actor", "some",
            "any", "lazy", "weak", "unowned", "final", "override", "convenience",
            "required", "mutating", "nonmutating", "indirect",
        },
        "builtins": {
            "print", "Int", "Double", "Float", "String", "Bool", "Character",
            "Array", "Dictionary", "Set", "Optional", "Range", "ClosedRange",
            "Result", "Error", "Sequence", "Collection", "Hashable",
            "Equatable", "Codable", "Decodable", "Encodable", "Identifiable",
        },
        "comment": r"//[^\n]*|/\*[\s\S]*?\*/",
        "string":  r'"""[\s\S]*?"""|"(?:[^"\\]|\\.)*"',
    },
    "kotlin": {
        "keywords": {
            "as", "break", "class", "continue", "do", "else", "false", "for",
            "fun", "if", "in", "interface", "is", "null", "object", "package",
            "return", "super", "this", "throw", "true", "try", "typealias",
            "typeof", "val", "var", "when", "while", "by", "catch", "constructor",
            "delegate", "dynamic", "field", "file", "finally", "get", "import",
            "init", "param", "property", "receiver", "set", "setparam", "where",
            "abstract", "actual", "annotation", "companion", "const",
            "crossinline", "data", "enum", "expect", "external", "final",
            "infix", "inline", "inner", "internal", "lateinit", "noinline",
            "open", "operator", "out", "override", "private", "protected",
            "public", "reified", "sealed", "suspend", "tailrec", "vararg",
        },
        "builtins": {
            "println", "print", "Int", "Long", "Float", "Double", "String",
            "Boolean", "Char", "Byte", "Short", "Any", "Unit", "Nothing",
            "List", "MutableList", "Map", "MutableMap", "Set", "MutableSet",
            "Array", "Pair", "Triple", "listOf", "mutableListOf", "mapOf",
            "mutableMapOf", "setOf", "arrayOf", "let", "run", "with", "apply",
            "also",
        },
        "comment": r"//[^\n]*|/\*[\s\S]*?\*/",
        "string":  r'"""[\s\S]*?"""|"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'',
    },
    "php": {
        "keywords": {
            "abstract", "and", "array", "as", "break", "callable", "case",
            "catch", "class", "clone", "const", "continue", "declare", "default",
            "do", "echo", "else", "elseif", "empty", "enddeclare", "endfor",
            "endforeach", "endif", "endswitch", "endwhile", "extends", "final",
            "finally", "fn", "for", "foreach", "function", "global", "goto",
            "if", "implements", "include", "include_once", "instanceof",
            "insteadof", "interface", "isset", "list", "match", "namespace",
            "new", "or", "print", "private", "protected", "public", "readonly",
            "require", "require_once", "return", "static", "switch", "throw",
            "trait", "try", "unset", "use", "var", "while", "xor", "yield",
            "true", "false", "null", "self", "parent",
        },
        "builtins": {
            "echo", "print_r", "var_dump", "isset", "count", "array_map",
            "array_filter", "array_reduce", "array_merge", "array_keys",
            "array_values", "in_array", "implode", "explode", "strlen",
            "str_replace", "preg_match", "preg_replace", "json_encode",
            "json_decode", "file_get_contents", "file_put_contents",
            "fopen", "fclose", "fread", "fwrite",
        },
        "comment": r"//[^\n]*|#[^\n]*|/\*[\s\S]*?\*/",
        "string":  r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'',
    },
}


def _build_language_re(rules: dict) -> re.Pattern:
    keywords = rules["keywords"]
    builtins = rules["builtins"]
    parts = [
        ("comment",  rules["comment"]),
        ("string",   rules["string"]),
        ("number",   r"\b\d+\.?\d*\b"),
        ("keyword",  r"\b(?:" + "|".join(sorted(keywords, key=len, reverse=True)) + r")\b"),
        ("builtin",  r"\b(?:" + "|".join(sorted(builtins, key=len, reverse=True)) + r")\b"),
        ("func",     r"\b([a-zA-Z_]\w*)\s*(?=\()"),
        ("operator", r"[+\-*/%=<>!&|^~]+|\.|::|->"),
    ]
    return re.compile(
        "|".join(f"(?P<{name}>{pat})" for name, pat in parts),
        re.MULTILINE,
    )


_LANG_TOKEN_RE_CACHE: dict[str, re.Pattern] = {}


def get_lang_re(lang_id: str) -> re.Pattern:
    if lang_id == "python":
        return TOKEN_RE
    if lang_id not in _LANG_TOKEN_RE_CACHE:
        rules = LANG_KEYWORDS.get(lang_id)
        if rules is None:
            return TOKEN_RE
        _LANG_TOKEN_RE_CACHE[lang_id] = _build_language_re(rules)
    return _LANG_TOKEN_RE_CACHE[lang_id]


def apply_syntax_highlight(widget, code, theme_colors):
    """Применяет подсветку синтаксиса для текущего языка программирования.

    Оптимизация: вставляем весь текст одним вызовом, затем размечаем
    диапазоны через ``tag_add`` — это в десятки раз быстрее, чем
    вставлять каждый токен отдельно (минимум вызовов в Tcl).
    """
    widget.configure(state="normal")
    widget.delete("1.0", "end")
    for tag in widget.tag_names():
        if tag != "sel":
            widget.tag_delete(tag)

    tag_color_map = {
        "comment":   theme_colors["comment"],
        "string":    theme_colors["string"],
        "number":    theme_colors["number"],
        "keyword":   theme_colors["keyword"],
        "builtin":   theme_colors["builtin"],
        "func":      theme_colors["func"],
        "decorator": theme_colors["accent2"],
        "operator":  theme_colors["operator"],
    }
    for tag_name, fg in tag_color_map.items():
        widget.tag_configure(tag_name, foreground=fg)

    widget.insert("1.0", code)

    line_starts = [0]
    for i, ch in enumerate(code):
        if ch == "\n":
            line_starts.append(i + 1)

    def index_of(offset):
        lo, hi = 0, len(line_starts) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if line_starts[mid] <= offset:
                lo = mid
            else:
                hi = mid - 1
        return f"{lo + 1}.{offset - line_starts[lo]}"

    # Берём регулярку под текущий язык программирования
    prog_lang = SETTINGS.get("prog_lang", "python")
    token_re = get_lang_re(prog_lang)

    for m in token_re.finditer(code):
        token_type = m.lastgroup
        if token_type is None:
            continue
        widget.tag_add(token_type, index_of(m.start()), index_of(m.end()))

    widget.configure(state="disabled")


# ── Cheat-sheet content ───────────────────────────────────────

SECTIONS = [
    # ── 1. Основы ──────────────────────────────────────────────
    {
        "tab": "Основы",
        "title": "Variables & Data Types",
        "tags": ["variables", "types", "int", "str", "float", "bool", "none"],
        "description": (
            "Python — язык с динамической типизацией. "
            "Тип переменной определяется автоматически при присваивании. "
            "Основные встроенные типы: int, float, str, bool, None, bytes."
        ),
        "code": '''\
# ── Целые числа ───────────────────────────────
x = 42
big = 1_000_000          # нижнее подчёркивание для читаемости
binary = 0b1010          # 10 в двоичной системе
hexa = 0xFF              # 255 в шестнадцатеричной

# ── Вещественные числа ────────────────────────
pi = 3.14159
sci = 1.5e-3             # 0.0015

# ── Строки ────────────────────────────────────
name = "Alice"
multi = """Строка
на несколько строк"""
raw = r"C:\\Users\\path"  # сырая строка, \\ не экранируется

# ── Логические ────────────────────────────────
is_active = True
is_empty  = False

# ── None ──────────────────────────────────────
result = None            # отсутствие значения

# ── Проверка типа ─────────────────────────────
print(type(x))           # <class 'int'>
print(isinstance(x, int))# True

# ── Приведение типов ──────────────────────────
s = str(42)              # "42"
n = int("10")            # 10
f = float("3.14")        # 3.14
b = bool(0)              # False  (0, "", [], {} → False)

# ── Аннотации типов (Python 3.5+) ────────────
age: int = 25
greeting: str = "Hello"
''',
    },
    {
        "tab": "Основы",
        "title": "Operators",
        "tags": ["operators", "arithmetic", "comparison", "logical", "bitwise"],
        "description": (
            "Python поддерживает арифметические, сравнительные, логические, "
            "побитовые операторы, а также операторы принадлежности и тождественности."
        ),
        "code": '''\
# ── Арифметические ────────────────────────────
print(7 + 3)     # 10
print(7 - 3)     # 4
print(7 * 3)     # 21
print(7 / 3)     # 2.333... (всегда float)
print(7 // 3)    # 2  (целочисленное деление)
print(7 % 3)     # 1  (остаток)
print(2 ** 10)   # 1024 (возведение в степень)

# ── Присваивание ──────────────────────────────
x = 10
x += 5    # x = 15
x -= 3    # x = 12
x *= 2    # x = 24
x //= 5   # x = 4
x **= 3   # x = 64

# ── Сравнение ─────────────────────────────────
print(5 == 5)    # True
print(5 != 4)    # True
print(5 > 3)     # True
print(5 <= 5)    # True

# ── Логические ────────────────────────────────
print(True and False)  # False
print(True or  False)  # True
print(not True)        # False

# Цепочки сравнений
x = 5
print(1 < x < 10)      # True

# ── Принадлежность ────────────────────────────
print(3 in [1, 2, 3])          # True
print("py" in "python")        # True

# ── Тождественность ───────────────────────────
a = [1, 2]
b = a
print(a is b)   # True  (один объект)
print(a is not [1, 2])  # True (разные объекты)

# ── Побитовые ─────────────────────────────────
print(0b1010 & 0b1100)  # 8  (AND)
print(0b1010 | 0b1100)  # 14 (OR)
print(0b1010 ^ 0b1100)  # 6  (XOR)
print(~0b1010)           # -11
print(1 << 3)            # 8  (сдвиг влево)
print(8 >> 2)            # 2  (сдвиг вправо)

# ── Walrus operator := (Python 3.8+) ─────────
if (n := len("hello")) > 3:
    print(f"Длинная строка: {n} символов")
''',
    },
    {
        "tab": "Основы",
        "title": "Input / Output & f-strings",
        "tags": ["print", "input", "fstring", "format", "output"],
        "description": (
            "print() выводит данные, input() читает строку с консоли. "
            "f-строки (f-strings, Python 3.6+) — самый современный и быстрый способ форматирования."
        ),
        "code": '''\
# ── print ─────────────────────────────────────
print("Hello, World!")
print("a", "b", "c", sep=" | ")   # a | b | c
print("Line 1", end="")
print(" — продолжение")            # без переноса

# ── input ─────────────────────────────────────
# name = input("Введите имя: ")
# age  = int(input("Возраст: "))

# ── f-strings (Python 3.6+) ───────────────────
name = "Alice"
age  = 30
print(f"Привет, {name}! Тебе {age} лет.")

# Выражения внутри f-строки
print(f"2 ** 10 = {2 ** 10}")
print(f"PI ≈ {3.14159:.2f}")       # форматирование числа

# Выравнивание и ширина
print(f"{'left':<10}|{'center':^10}|{'right':>10}")

# Разделитель тысяч
big = 1_234_567
print(f"{big:,}")                  # 1,234,567

# Отладка (Python 3.8+)
x = 42
print(f"{x = }")                   # x = 42

# Вложенные выражения
items = [1, 2, 3]
print(f"Сумма: {sum(items)}")

# ── str.format() ──────────────────────────────
print("Hello, {}! Age: {}".format("Bob", 25))
print("{name} is {age}".format(name="Eve", age=20))

# ── % форматирование (старый стиль) ───────────
print("Pi = %.4f" % 3.14159)

# ── repr vs str ───────────────────────────────
print(repr("hello\n"))   # 'hello\\n'  — строка с экранированием
print(str("hello\n"))    # hello  (+ перенос строки)
''',
    },
    # ── 2. Управление потоком ──────────────────────────────────
    {
        "tab": "Управление потоком",
        "title": "Conditions (if / elif / else / match)",
        "tags": ["if", "elif", "else", "match", "case", "ternary", "conditions"],
        "description": (
            "Ветвление позволяет выполнять разные блоки кода в зависимости от условий. "
            "match-case (Python 3.10+) — структурное сопоставление с образцом."
        ),
        "code": '''\
# ── if / elif / else ──────────────────────────
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Оценка: {grade}")     # B

# ── Тернарный оператор ────────────────────────
age = 20
status = "adult" if age >= 18 else "minor"

# ── Вложенные условия ─────────────────────────
x, y = 5, 10
if x > 0:
    if y > 0:
        print("Оба положительные")

# ── Проверка None / falsy ─────────────────────
value = None
if value is None:
    print("Значение не задано")

items = []
if not items:
    print("Список пуст")

# ── match-case (Python 3.10+) ─────────────────
command = "quit"

match command:
    case "quit" | "exit":
        print("Выход")
    case "help":
        print("Справка")
    case str(cmd) if cmd.startswith("/"):
        print(f"Команда: {cmd}")
    case _:
        print("Неизвестно")

# ── Сопоставление структур ────────────────────
point = (1, 0)

match point:
    case (0, 0):
        print("Начало координат")
    case (x, 0):
        print(f"На оси X: {x}")
    case (0, y):
        print(f"На оси Y: {y}")
    case (x, y):
        print(f"Точка ({x}, {y})")
''',
    },
    {
        "tab": "Управление потоком",
        "title": "Loops (for / while / comprehensions)",
        "tags": ["for", "while", "loop", "comprehension", "break", "continue", "enumerate"],
        "description": (
            "Циклы for перебирают итерируемые объекты. "
            "Циклы while работают, пока условие истинно. "
            "List/dict/set comprehensions — лаконичный способ создания коллекций."
        ),
        "code": '''\
# ── for ───────────────────────────────────────
for i in range(5):           # 0 1 2 3 4
    print(i, end=" ")

for i in range(2, 10, 2):   # 2 4 6 8
    print(i, end=" ")

# ── Перебор коллекций ─────────────────────────
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# enumerate — индекс + значение
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")

# zip — параллельный перебор
names  = ["Alice", "Bob"]
scores = [95, 87]
for name, score in zip(names, scores):
    print(f"{name}: {score}")

# ── while ─────────────────────────────────────
count = 0
while count < 5:
    count += 1
print(f"count = {count}")

# ── break / continue / else ───────────────────
for n in range(10):
    if n == 3:
        continue        # пропустить итерацию
    if n == 7:
        break           # выйти из цикла
else:
    print("Цикл завершился нормально")  # не выполнится (был break)

# ── List comprehension ────────────────────────
squares = [x**2 for x in range(10)]
evens   = [x for x in range(20) if x % 2 == 0]
flat    = [x for row in [[1,2],[3,4]] for x in row]  # [[1,2],[3,4]] → [1,2,3,4]

# ── Dict comprehension ────────────────────────
word_len = {word: len(word) for word in ["hi", "hello", "hey"]}

# ── Set comprehension ─────────────────────────
unique_mod = {x % 5 for x in range(20)}

# ── Generator expression ──────────────────────
total = sum(x**2 for x in range(100))   # ленивые вычисления
''',
    },
    # ── 3. Функции ────────────────────────────────────────────
    {
        "tab": "Функции",
        "title": "Functions & Lambda",
        "tags": ["def", "function", "lambda", "return", "default", "keyword"],
        "description": (
            "Функции — основной способ разбить код на переиспользуемые блоки. "
            "lambda создаёт анонимные однострочные функции."
        ),
        "code": '''\
# ── Базовая функция ───────────────────────────
def greet(name):
    """Приветствует пользователя."""
    return f"Hello, {name}!"

print(greet("Alice"))

# ── Аргументы по умолчанию ────────────────────
def power(base, exp=2):
    return base ** exp

print(power(3))       # 9
print(power(2, 10))   # 1024

# ── Именованные аргументы ─────────────────────
def rect_area(width, height):
    return width * height

print(rect_area(height=5, width=3))  # порядок не важен

# ── Аннотации типов ───────────────────────────
def add(a: int, b: int) -> int:
    return a + b

# ── Несколько возвращаемых значений ───────────
def min_max(lst):
    return min(lst), max(lst)

lo, hi = min_max([3, 1, 4, 1, 5])

# ── lambda ────────────────────────────────────
square = lambda x: x ** 2
print(square(5))       # 25

# Часто используется с sorted/map/filter
nums = [3, 1, 4, 1, 5]
print(sorted(nums, key=lambda x: -x))   # убывание

pairs = [(1, "b"), (3, "a"), (2, "c")]
print(sorted(pairs, key=lambda p: p[1]))  # по второму элементу

# ── Функции как объекты ───────────────────────
def apply(func, value):
    return func(value)

print(apply(str.upper, "hello"))   # HELLO
print(apply(lambda x: x*2, 21))   # 42
''',
    },
    {
        "tab": "Функции",
        "title": "*args & **kwargs",
        "tags": ["args", "kwargs", "variadic", "unpack", "splat"],
        "description": (
            "*args собирает позиционные аргументы в кортеж. "
            "**kwargs собирает именованные аргументы в словарь. "
            "Оба позволяют писать функции с переменным числом параметров."
        ),
        "code": '''\
# ── *args ─────────────────────────────────────
def total(*args):
    """Принимает любое количество чисел."""
    return sum(args)

print(total(1, 2, 3))       # 6
print(total(10, 20))        # 30

# ── **kwargs ──────────────────────────────────
def show_info(**kwargs):
    for key, val in kwargs.items():
        print(f"  {key}: {val}")

show_info(name="Alice", age=30, city="Paris")

# ── Комбинация ────────────────────────────────
def mixed(pos, *args, keyword=None, **kwargs):
    print(f"pos={pos}, args={args}, keyword={keyword}, kwargs={kwargs}")

mixed(1, 2, 3, keyword="hi", extra=True)
# pos=1, args=(2, 3), keyword=hi, kwargs={'extra': True}

# ── Распаковка при вызове ─────────────────────
def add(a, b, c):
    return a + b + c

nums = [1, 2, 3]
print(add(*nums))           # 6

opts = {"a": 10, "b": 20, "c": 30}
print(add(**opts))          # 60

# ── Передача *args дальше ─────────────────────
def wrapper(*args, **kwargs):
    print("До вызова")
    result = add(*args, **kwargs)
    print("После вызова")
    return result

# ── Positional-only и keyword-only (PEP 570) ─
def strict(pos_only, /, normal, *, kw_only):
    return pos_only + normal + kw_only

# strict(1, 2, kw_only=3)  →  6
''',
    },
    {
        "tab": "Функции",
        "title": "Decorators",
        "tags": ["decorator", "wrapper", "functools", "wraps", "@"],
        "description": (
            "Декоратор — функция, которая принимает функцию и возвращает новую функцию. "
            "Позволяет добавлять поведение без изменения оригинального кода."
        ),
        "code": '''\
from functools import wraps
import time

# ── Простой декоратор ─────────────────────────
def my_decorator(func):
    @wraps(func)           # сохраняет __name__, __doc__
    def wrapper(*args, **kwargs):
        print(f"Вызов {func.__name__}")
        result = func(*args, **kwargs)
        print("Завершено")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    """Говорит привет."""
    print(f"Hello, {name}!")

say_hello("Bob")

# ── Декоратор с параметром ────────────────────
def repeat(n):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(n):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def wave():
    print("👋")

wave()   # напечатает 👋 три раза

# ── Таймер выполнения ─────────────────────────
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} выполнено за {elapsed:.4f}с")
        return result
    return wrapper

@timer
def slow_sum(n):
    return sum(range(n))

slow_sum(1_000_000)

# ── Стек декораторов ──────────────────────────
@timer
@repeat(2)
def greet(name):
    print(f"Hi, {name}")

# greet("Alice")  # повторит 2 раза и покажет время

# ── Декоратор класса ──────────────────────────
def singleton(cls):
    instances = {}
    @wraps(cls)
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance

@singleton
class Config:
    pass
''',
    },
    {
        "tab": "Функции",
        "title": "Scope (LEGB)",
        "tags": ["scope", "legb", "global", "nonlocal", "closure"],
        "description": (
            "Python ищет имена по правилу LEGB: "
            "Local → Enclosing → Global → Built-in. "
            "Замыкания (closures) позволяют внутренней функции «запомнить» внешнюю область."
        ),
        "code": '''\
# ── LEGB Rule ─────────────────────────────────
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)    # local

    inner()
    print(x)        # enclosing

outer()
print(x)            # global

# ── global ────────────────────────────────────
counter = 0

def increment():
    global counter
    counter += 1

increment()
increment()
print(counter)      # 2

# ── nonlocal ──────────────────────────────────
def make_counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

c = make_counter()
print(c())   # 1
print(c())   # 2
print(c())   # 3

# ── Замыкание (closure) ───────────────────────
def multiplier(factor):
    def multiply(x):
        return x * factor    # factor из enclosing
    return multiply

double = multiplier(2)
triple = multiplier(3)

print(double(5))    # 10
print(triple(5))    # 15
print(double.__closure__[0].cell_contents)  # 2

# ── Built-in scope ────────────────────────────
# len, print, range и т.д. — встроенные имена
# Их можно перекрыть (но не стоит!)
# len = lambda x: "oops"  ← плохая практика
''',
    },
    # ── 4. Структуры данных ───────────────────────────────────
    {
        "tab": "Структуры данных",
        "title": "List",
        "tags": ["list", "append", "slice", "sort", "pop", "insert"],
        "description": (
            "list — упорядоченная, изменяемая последовательность. "
            "Поддерживает индексацию, срезы, добавление/удаление элементов."
        ),
        "code": '''\
# ── Создание ──────────────────────────────────
nums   = [1, 2, 3, 4, 5]
mixed  = [1, "two", 3.0, True]
nested = [[1, 2], [3, 4]]
empty  = []

# ── Индексация и срезы ────────────────────────
print(nums[0])      # 1
print(nums[-1])     # 5
print(nums[1:3])    # [2, 3]
print(nums[::2])    # [1, 3, 5]  (каждый второй)
print(nums[::-1])   # [5, 4, 3, 2, 1]  (реверс)

# ── Изменение ─────────────────────────────────
nums.append(6)          # [1, 2, 3, 4, 5, 6]
nums.insert(0, 0)       # [0, 1, 2, ...]
nums.extend([7, 8])     # добавить несколько
nums[1] = 99            # изменить по индексу

# ── Удаление ──────────────────────────────────
nums.pop()              # удалить последний
nums.pop(0)             # удалить по индексу
nums.remove(99)         # удалить первое вхождение
del nums[2]             # удалить по индексу

# ── Поиск / проверка ──────────────────────────
print(3 in nums)
print(nums.index(3))    # позиция
print(nums.count(1))    # количество вхождений

# ── Сортировка ────────────────────────────────
nums.sort()                          # на месте
nums.sort(reverse=True)
s = sorted(nums)                     # новый список
s = sorted(nums, key=lambda x: -x)  # по ключу

# ── Объединение / копирование ─────────────────
a = [1, 2]
b = [3, 4]
c = a + b                # [1, 2, 3, 4]
rep = a * 3              # [1, 2, 1, 2, 1, 2]
copy = a.copy()          # поверхностная копия
copy = a[:]              # то же самое

# ── Полезные функции ──────────────────────────
print(len(nums))
print(sum(nums))
print(min(nums), max(nums))
print(list(reversed(nums)))
print(list(enumerate(nums)))
''',
    },
    {
        "tab": "Структуры данных",
        "title": "Tuple",
        "tags": ["tuple", "immutable", "unpack", "namedtuple"],
        "description": (
            "tuple — неизменяемая упорядоченная последовательность. "
            "Используется для фиксированных наборов данных, распаковки, ключей словаря."
        ),
        "code": '''\
# ── Создание ──────────────────────────────────
point  = (3, 4)
single = (42,)          # ВАЖНО: запятая нужна!
empty  = ()
coords = 1, 2, 3        # без скобок тоже кортеж

# ── Распаковка ────────────────────────────────
x, y = point
a, b, c = coords
first, *rest = (1, 2, 3, 4)   # rest = [2, 3, 4]

# ── Обмен переменных ──────────────────────────
x, y = y, x             # без временной переменной

# ── Методы ────────────────────────────────────
t = (1, 2, 2, 3)
print(t.count(2))       # 2
print(t.index(3))       # 3
print(len(t))           # 4

# ── namedtuple ────────────────────────────────
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y)         # 3 4
print(p[0])             # 3  (работает как обычный кортеж)

# Расширенный namedtuple (Python 3.6+)
from typing import NamedTuple

class Color(NamedTuple):
    red:   int
    green: int
    blue:  int
    alpha: float = 1.0

red = Color(255, 0, 0)
print(red)              # Color(red=255, green=0, blue=0, alpha=1.0)

# ── Зачем кортеж вместо списка? ───────────────
# 1. Неизменяемость — защита данных
# 2. Быстрее списка для чтения
# 3. Может быть ключом словаря:
locations = {(0, 0): "origin", (1, 0): "east"}
''',
    },
    {
        "tab": "Структуры данных",
        "title": "Set",
        "tags": ["set", "union", "intersection", "frozenset", "unique"],
        "description": (
            "set — неупорядоченное множество уникальных элементов. "
            "Операции объединения, пересечения, разности работают за O(1)–O(n)."
        ),
        "code": '''\
# ── Создание ──────────────────────────────────
s = {1, 2, 3}
s = set([1, 2, 2, 3])   # {1, 2, 3} — дубли убраны
empty = set()           # не {} — это dict!

# ── Добавление / удаление ─────────────────────
s.add(4)
s.update([5, 6])        # добавить несколько
s.remove(1)             # KeyError если нет
s.discard(99)           # нет ошибки если нет
popped = s.pop()        # случайный элемент

# ── Проверка принадлежности — O(1) ───────────
print(3 in s)           # True

# ── Теоретико-множественные операции ─────────
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)            # {1,2,3,4,5,6}  объединение
print(a & b)            # {3,4}          пересечение
print(a - b)            # {1,2}          разность
print(a ^ b)            # {1,2,5,6}      симметричная разность

# Проверка подмножества
print({1,2} <= {1,2,3})  # True (подмножество)
print({1,2} <  {1,2,3})  # True (строгое подмножество)

# ── frozenset — неизменяемое множество ────────
fs = frozenset([1, 2, 3])
# fs.add(4)  → AttributeError
# Можно использовать как ключ словаря

# ── Практический пример ───────────────────────
words = ["apple", "banana", "apple", "cherry", "banana"]
unique = set(words)                     # убрать дубли
common = set("abcde") & set("cdefg")   # {'c', 'd', 'e'}
''',
    },
    {
        "tab": "Структуры данных",
        "title": "Dictionary",
        "tags": ["dict", "keys", "values", "items", "get", "update"],
        "description": (
            "dict — хэш-таблица: пары ключ-значение. "
            "Начиная с Python 3.7 гарантирует порядок вставки. "
            "Поиск по ключу — O(1)."
        ),
        "code": '''\
# ── Создание ──────────────────────────────────
person = {"name": "Alice", "age": 30, "city": "Paris"}
empty  = {}
d = dict(name="Bob", age=25)
d = dict.fromkeys(["a","b","c"], 0)     # {"a":0,"b":0,"c":0}

# ── Доступ ────────────────────────────────────
print(person["name"])            # Alice  (KeyError если нет)
print(person.get("age"))         # 30
print(person.get("phone", "N/A"))# N/A — значение по умолчанию

# ── Изменение ─────────────────────────────────
person["age"] = 31               # обновить
person["email"] = "a@x.com"      # добавить
person.update({"age": 32, "lang": "ru"})
person.setdefault("city", "NYC") # добавить только если нет

# ── Удаление ──────────────────────────────────
del person["email"]
age = person.pop("age")          # вернуть и удалить
last = person.popitem()          # последняя пара (Python 3.7+)
person.clear()                   # очистить

# ── Перебор ───────────────────────────────────
d = {"a": 1, "b": 2, "c": 3}
for key in d:                    # перебор ключей
    print(key)
for key, val in d.items():       # ключ-значение
    print(f"{key}: {val}")
for val in d.values():           # только значения
    print(val)

# ── Dict comprehension ────────────────────────
squares = {x: x**2 for x in range(6)}
filtered = {k: v for k, v in d.items() if v > 1}

# ── Объединение словарей (Python 3.9+) ────────
a = {"x": 1, "y": 2}
b = {"y": 99, "z": 3}
merged = a | b          # {"x":1, "y":99, "z":3}
a |= b                  # обновление на месте

# ── Вложенные словари ─────────────────────────
users = {
    "alice": {"age": 30, "role": "admin"},
    "bob":   {"age": 25, "role": "user"},
}
print(users["alice"]["role"])    # admin
''',
    },
    {
        "tab": "Структуры данных",
        "title": "Collections (deque, Counter, defaultdict…)",
        "tags": ["collections", "deque", "counter", "defaultdict", "ordereddict", "chainmap"],
        "description": (
            "Модуль collections предоставляет специализированные контейнеры "
            "для конкретных задач: очереди, подсчёт, словари с дефолтом и т.д."
        ),
        "code": '''\
from collections import (
    deque, Counter, defaultdict,
    OrderedDict, ChainMap, namedtuple
)

# ── deque — двусторонняя очередь ──────────────
dq = deque([1, 2, 3])
dq.appendleft(0)    # [0, 1, 2, 3]
dq.append(4)        # [0, 1, 2, 3, 4]
dq.popleft()        # 0  O(1)!
dq.rotate(2)        # сдвиг вправо на 2

# Фиксированная длина (кольцевой буфер)
last5 = deque(maxlen=5)
for i in range(10):
    last5.append(i)
print(last5)         # deque([5, 6, 7, 8, 9])

# ── Counter — счётчик ─────────────────────────
text = "abracadabra"
cnt = Counter(text)
print(cnt)           # Counter({'a': 5, 'b': 2, ...})
print(cnt.most_common(3))    # топ-3

words = "one two three one two one".split()
wc = Counter(words)
print(wc["one"])     # 3

# Арифметика счётчиков
c1 = Counter(a=3, b=1)
c2 = Counter(a=1, b=2)
print(c1 + c2)       # Counter({'a': 4, 'b': 3})
print(c1 - c2)       # Counter({'a': 2})

# ── defaultdict ───────────────────────────────
dd = defaultdict(list)
for char in "hello world":
    dd[char].append(1)      # нет KeyError!

dd_int = defaultdict(int)
for word in "the cat sat on the mat".split():
    dd_int[word] += 1

# ── OrderedDict (Python 3.7+: dict уже ordered) ─
od = OrderedDict([("a", 1), ("b", 2)])
od.move_to_end("a")         # переместить в конец
od.move_to_end("b", last=False)  # в начало

# ── ChainMap ──────────────────────────────────
defaults = {"theme": "dark", "lang": "en"}
user_cfg  = {"lang": "ru"}
cfg = ChainMap(user_cfg, defaults)
print(cfg["theme"])  # dark (из defaults)
print(cfg["lang"])   # ru   (из user_cfg)
''',
    },
    # ── 5. OOP ───────────────────────────────────────────────
    {
        "tab": "ООП",
        "title": "Classes & Objects",
        "tags": ["class", "object", "init", "self", "method", "attribute"],
        "description": (
            "Класс — шаблон для создания объектов. "
            "__init__ — конструктор, self — ссылка на экземпляр. "
            "Методы — функции внутри класса."
        ),
        "code": '''\
class Animal:
    # Атрибут класса (общий для всех экземпляров)
    kingdom = "Animalia"

    def __init__(self, name: str, sound: str):
        # Атрибуты экземпляра
        self.name  = name
        self.sound = sound
        self._age  = 0          # "приватный" атрибут

    def speak(self) -> str:
        return f"{self.name} says {self.sound}!"

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Возраст не может быть отрицательным")
        self._age = value

    @classmethod
    def from_dict(cls, data: dict):
        """Альтернативный конструктор."""
        return cls(data["name"], data["sound"])

    @staticmethod
    def is_alive():
        """Не зависит от экземпляра."""
        return True

    def __repr__(self):
        return f"Animal(name={self.name!r}, sound={self.sound!r})"


# ── Использование ─────────────────────────────
dog = Animal("Rex", "Woof")
print(dog.speak())        # Rex says Woof!
dog.age = 5
print(dog.age)            # 5

cat = Animal.from_dict({"name": "Kitty", "sound": "Meow"})
print(Animal.kingdom)     # Animalia
print(Animal.is_alive())  # True
print(repr(dog))
''',
    },
    {
        "tab": "ООП",
        "title": "Inheritance, Polymorphism, Encapsulation",
        "tags": ["inheritance", "super", "polymorphism", "encapsulation", "abstract"],
        "description": (
            "Наследование — переиспользование кода через иерархию классов. "
            "Полиморфизм — единый интерфейс для разных типов. "
            "Инкапсуляция — сокрытие деталей реализации."
        ),
        "code": '''\
from abc import ABC, abstractmethod

# ── Абстрактный базовый класс ─────────────────
class Shape(ABC):
    def __init__(self, color="black"):
        self.color = color

    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def perimeter(self) -> float: ...

    def describe(self):
        return (f"{self.__class__.__name__}: "
                f"area={self.area():.2f}, "
                f"perimeter={self.perimeter():.2f}")


# ── Конкретные классы ─────────────────────────
import math

class Circle(Shape):
    def __init__(self, radius, color="red"):
        super().__init__(color)
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, w, h, color="blue"):
        super().__init__(color)
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h

    def perimeter(self):
        return 2 * (self.w + self.h)


# ── Полиморфизм ───────────────────────────────
shapes = [Circle(5), Rectangle(4, 6), Circle(3)]
for s in shapes:
    print(s.describe())    # разные объекты, одинаковый интерфейс

# ── Проверка иерархии ─────────────────────────
print(isinstance(Circle(1), Shape))     # True
print(issubclass(Circle, Shape))        # True

# ── Множественное наследование ────────────────
class Flyable:
    def fly(self):
        return "I can fly!"

class Duck(Animal if False else object, Flyable):
    def quack(self):
        return "Quack!"

# MRO (Method Resolution Order)
print(Duck.__mro__)

# ── Инкапсуляция: name mangling ───────────────
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance    # name-mangling: _BankAccount__balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

acc = BankAccount(100)
# print(acc.__balance)  → AttributeError
print(acc.get_balance())   # 100
''',
    },
    {
        "tab": "ООП",
        "title": "Dunder Methods",
        "tags": ["dunder", "magic", "repr", "str", "len", "eq", "lt", "iter", "context manager"],
        "description": (
            "Dunder (double-underscore) методы позволяют переопределять "
            "поведение операторов и встроенных функций для пользовательских классов."
        ),
        "code": '''\
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    # Строковое представление
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __str__(self):
        return f"({self.x}, {self.y})"

    # Арифметика
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):    # scalar * vector
        return self.__mul__(scalar)

    # Сравнение
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __lt__(self, other):
        return abs(self) < abs(other)

    # Длина (модуль вектора)
    def __abs__(self):
        return (self.x**2 + self.y**2) ** 0.5

    def __len__(self):
        return 2    # количество компонент

    # Итерация
    def __iter__(self):
        yield self.x
        yield self.y

    # Хэш (нужен для использования в set/dict)
    def __hash__(self):
        return hash((self.x, self.y))

    # Контекстный менеджер
    def __enter__(self):
        print(f"Начало работы с {self}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Завершение")
        return False  # не подавлять исключения


v1 = Vector(1, 2)
v2 = Vector(3, 4)

print(v1 + v2)        # (4, 6)
print(v1 * 3)         # (3, 6)
print(3 * v1)         # (3, 6)
print(abs(v2))        # 5.0
print(list(v1))       # [1, 2]
print(v1 == Vector(1, 2))  # True

with v1 as v:
    print(f"Работаем с {v}")
''',
    },
    {
        "tab": "ООП",
        "title": "Dataclasses",
        "tags": ["dataclass", "field", "frozen", "post_init", "slots"],
        "description": (
            "@dataclass автоматически генерирует __init__, __repr__, __eq__ и другие методы. "
            "Идеально для классов-хранилищ данных. Доступно с Python 3.7."
        ),
        "code": '''\
from dataclasses import dataclass, field, KW_ONLY
from typing import ClassVar

@dataclass
class Point:
    x: float
    y: float
    z: float = 0.0      # с дефолтным значением

    def distance(self) -> float:
        return (self.x**2 + self.y**2 + self.z**2) ** 0.5


p = Point(1.0, 2.0)
print(p)                    # Point(x=1.0, y=2.0, z=0.0)
print(p.distance())

# ── order=True — добавляет <, <=, >, >= ───────
@dataclass(order=True)
class Version:
    major: int
    minor: int
    patch: int = 0

v1 = Version(1, 2, 3)
v2 = Version(2, 0)
print(v1 < v2)              # True

# ── frozen=True — неизменяемый (hashable) ─────
@dataclass(frozen=True)
class Color:
    r: int
    g: int
    b: int

red = Color(255, 0, 0)
# red.r = 0  → FrozenInstanceError
colors = {red, Color(0, 255, 0)}   # можно в set

# ── field() — тонкая настройка ────────────────
@dataclass
class Config:
    name: str
    tags: list  = field(default_factory=list)   # изменяемый дефолт
    _id:  int   = field(default=0, repr=False)  # скрыть из repr
    MAX: ClassVar[int] = 100                     # атрибут класса

    def __post_init__(self):
        self.name = self.name.strip()            # обработка после init


cfg = Config("  myapp  ", tags=["prod", "v2"])
print(cfg)   # Config(name='myapp', tags=['prod', 'v2'])

# ── slots=True (Python 3.10+) — быстрее, меньше памяти
@dataclass(slots=True)
class Pixel:
    x: int
    y: int
    color: str = "black"
''',
    },
    # ── 6. Файлы ─────────────────────────────────────────────
    {
        "tab": "Файлы",
        "title": "File I/O",
        "tags": ["open", "read", "write", "with", "file", "io"],
        "description": (
            "Работа с файлами через встроенную функцию open(). "
            "Контекстный менеджер with гарантирует закрытие файла."
        ),
        "code": '''\
# ── Запись ────────────────────────────────────
with open("example.txt", "w", encoding="utf-8") as f:
    f.write("Первая строка\\n")
    f.write("Вторая строка\\n")
    f.writelines(["Третья\\n", "Четвёртая\\n"])

# ── Чтение всего файла ────────────────────────
with open("example.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

# ── Чтение построчно ──────────────────────────
with open("example.txt") as f:
    for line in f:
        print(line.strip())

# ── readlines() ───────────────────────────────
with open("example.txt") as f:
    lines = f.readlines()    # список строк

# ── Добавление в конец ────────────────────────
with open("example.txt", "a") as f:
    f.write("Пятая строка\\n")

# ── Бинарный режим ────────────────────────────
with open("image.png", "rb") as f:
    data = f.read()          # bytes

# ── Позиция в файле ───────────────────────────
with open("example.txt") as f:
    f.seek(10)               # перейти к байту 10
    chunk = f.read(20)       # прочитать 20 байт
    pos = f.tell()           # текущая позиция

# ── Режимы открытия ───────────────────────────
# "r"   — чтение (по умолчанию)
# "w"   — запись (создать/перезаписать)
# "a"   — добавление в конец
# "x"   — создать новый (ошибка если существует)
# "rb"  — бинарное чтение
# "r+"  — чтение и запись

# ── StringIO — файл в памяти ──────────────────
from io import StringIO
buf = StringIO()
buf.write("данные")
buf.seek(0)
print(buf.read())
''',
    },
    {
        "tab": "Файлы",
        "title": "JSON / CSV / Pickle",
        "tags": ["json", "csv", "pickle", "serialize", "deserialize"],
        "description": (
            "JSON — стандарт для обмена данными. "
            "CSV — табличные данные. "
            "Pickle — сериализация любых Python-объектов (только внутри Python)."
        ),
        "code": '''\
import json, csv, pickle

# ── JSON ──────────────────────────────────────
data = {"name": "Alice", "age": 30, "tags": ["py", "dev"]}

# Записать в файл
with open("data.json", "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Прочитать из файла
with open("data.json") as f:
    loaded = json.load(f)

# Строка ↔ объект
s = json.dumps(data)     # → str
d = json.loads(s)        # → dict

# Кастомная сериализация
import datetime
class DateEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime.date):
            return obj.isoformat()
        return super().default(obj)

json.dumps({"date": datetime.date.today()}, cls=DateEncoder)

# ── CSV ───────────────────────────────────────
rows = [
    ["Name",  "Age", "City"],
    ["Alice",  30,   "Paris"],
    ["Bob",    25,   "NYC"],
]

# Запись
with open("people.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

# Чтение
with open("people.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["Name"], row["City"])

# ── Pickle ────────────────────────────────────
obj = {"complex": [1, 2, 3], "nested": {"a": True}}

with open("data.pkl", "wb") as f:
    pickle.dump(obj, f)

with open("data.pkl", "rb") as f:
    restored = pickle.load(f)

# bytes ↔ object
b = pickle.dumps(obj)
o = pickle.loads(b)

# ⚠ Никогда не загружайте pickle из ненадёжных источников!
''',
    },
    {
        "tab": "Файлы",
        "title": "pathlib",
        "tags": ["pathlib", "path", "glob", "mkdir", "exists", "os.path"],
        "description": (
            "pathlib.Path — объектно-ориентированный способ работы с путями файловой системы. "
            "Рекомендуется вместо os.path начиная с Python 3.4+."
        ),
        "code": '''\
from pathlib import Path

# ── Создание путей ────────────────────────────
p = Path("/home/user/documents")
p = Path.home() / "documents" / "file.txt"   # оператор /
p = Path("relative/path/file.txt")

# ── Атрибуты ──────────────────────────────────
print(p.name)       # file.txt
print(p.stem)       # file
print(p.suffix)     # .txt
print(p.parent)     # relative/path
print(p.parts)      # ('relative', 'path', 'file.txt')

# ── Проверки ──────────────────────────────────
print(p.exists())
print(p.is_file())
print(p.is_dir())

# ── Чтение / запись ───────────────────────────
text_file = Path("example.txt")
text_file.write_text("Hello, pathlib!", encoding="utf-8")
content = text_file.read_text(encoding="utf-8")
data = text_file.read_bytes()

# ── Создание директорий ───────────────────────
new_dir = Path("output/data/2024")
new_dir.mkdir(parents=True, exist_ok=True)

# ── Поиск файлов (glob) ───────────────────────
src = Path(".")
for py_file in src.glob("**/*.py"):   # рекурсивно
    print(py_file)

for txt in src.glob("*.txt"):
    print(txt)

# ── Итерация по директории ────────────────────
for item in Path(".").iterdir():
    if item.is_file():
        print(f"  {item.name} ({item.stat().st_size}B)")

# ── Переименование / удаление ─────────────────
p2 = text_file.rename("renamed.txt")
p2.unlink()   # удалить файл

# ── Работа с расширением ──────────────────────
p = Path("document.txt")
print(p.with_suffix(".pdf"))   # document.pdf
print(p.with_name("new.txt"))  # new.txt
''',
    },
    # ── 7. Исключения ────────────────────────────────────────
    {
        "tab": "Исключения",
        "title": "try / except / finally / else",
        "tags": ["try", "except", "finally", "else", "raise", "exception"],
        "description": (
            "Исключения позволяют обрабатывать ошибки без завершения программы. "
            "else выполняется если исключений не было. finally — всегда."
        ),
        "code": '''\
# ── Базовая структура ─────────────────────────
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Ошибка деления: {e}")
except (TypeError, ValueError) as e:
    print(f"Тип или значение: {e}")
except Exception as e:
    print(f"Неизвестная ошибка: {e}")
else:
    print("Всё прошло успешно!")   # если нет исключений
finally:
    print("Этот блок всегда выполняется")

# ── Иерархия исключений ───────────────────────
# BaseException
# ├── SystemExit, KeyboardInterrupt
# └── Exception
#     ├── ValueError, TypeError
#     ├── ArithmeticError (ZeroDivisionError...)
#     ├── LookupError (IndexError, KeyError)
#     ├── OSError (FileNotFoundError, PermissionError...)
#     └── RuntimeError, NotImplementedError...

# ── raise ─────────────────────────────────────
def divide(a, b):
    if b == 0:
        raise ValueError("Делитель не может быть нулём")
    return a / b

# Повторный подъём исключения
try:
    x = int("abc")
except ValueError:
    print("Поймали, но пробрасываем дальше")
    raise

# raise from — цепочка исключений
try:
    open("missing.txt")
except FileNotFoundError as e:
    raise RuntimeError("Конфиг не найден") from e

# ── Подавление исключений ─────────────────────
from contextlib import suppress

with suppress(FileNotFoundError):
    Path("maybe_exists.txt").unlink()   # не упадёт

# ── Реальный пример ───────────────────────────
def safe_int(s: str, default: int = 0) -> int:
    try:
        return int(s)
    except (ValueError, TypeError):
        return default

print(safe_int("42"))     # 42
print(safe_int("abc"))    # 0
print(safe_int(None, -1)) # -1
''',
    },
    {
        "tab": "Исключения",
        "title": "Custom Exceptions",
        "tags": ["custom", "exception", "class", "hierarchy"],
        "description": (
            "Собственные исключения улучшают читаемость и позволяют "
            "точечно обрабатывать ошибки вашего приложения."
        ),
        "code": '''\
# ── Простое кастомное исключение ──────────────
class AppError(Exception):
    """Базовый класс ошибок приложения."""
    pass

class ValidationError(AppError):
    """Ошибка валидации данных."""
    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message
        super().__init__(f"Поле '{field}': {message}")

class NotFoundError(AppError):
    """Ресурс не найден."""
    def __init__(self, resource: str, id_: int):
        self.resource = resource
        self.id = id_
        super().__init__(f"{resource} с id={id_} не найден")

# ── Использование ─────────────────────────────
def validate_age(age: int):
    if age < 0:
        raise ValidationError("age", "не может быть отрицательным")
    if age > 150:
        raise ValidationError("age", "слишком большое значение")
    return age

def get_user(user_id: int):
    users = {1: "Alice", 2: "Bob"}
    if user_id not in users:
        raise NotFoundError("User", user_id)
    return users[user_id]

# ── Обработка ─────────────────────────────────
try:
    validate_age(-5)
except ValidationError as e:
    print(f"Валидация: {e.field} — {e.message}")

try:
    user = get_user(99)
except NotFoundError as e:
    print(f"Не найдено: {e}")
except AppError as e:
    print(f"Ошибка приложения: {e}")

# ── Исключение с контекстом ───────────────────
class ConfigError(AppError):
    """Ошибка конфигурации."""
    def __init__(self, key, reason="отсутствует"):
        self.key = key
        super().__init__(f"CONFIG[{key!r}] {reason}")

    @classmethod
    def missing(cls, key):
        return cls(key, "отсутствует")

    @classmethod
    def invalid(cls, key, value):
        return cls(key, f"некорректное значение: {value!r}")

raise ConfigError.missing("DATABASE_URL")
''',
    },
    # ── 8. Модули ────────────────────────────────────────────
    {
        "tab": "Модули и пакеты",
        "title": "Imports, __init__.py, requirements.txt",
        "tags": ["import", "from", "as", "package", "__init__", "requirements", "__all__"],
        "description": (
            "Модуль — файл .py. Пакет — директория с __init__.py. "
            "requirements.txt — список зависимостей проекта."
        ),
        "code": '''\
# ── Виды импортов ─────────────────────────────
import os                        # весь модуль
import os.path                   # подмодуль
from os import getcwd, listdir   # конкретные имена
from os.path import join as pjoin  # с псевдонимом
from typing import Optional, List, Union

# ── Относительный импорт (внутри пакета) ─────
# from . import utils
# from .models import User
# from ..config import settings

# ── __all__ — публичный API ───────────────────
# В mymodule.py:
__all__ = ["PublicClass", "public_func"]

# ── Структура пакета ──────────────────────────
# myapp/
# ├── __init__.py        ← делает директорию пакетом
# ├── main.py
# ├── models/
# │   ├── __init__.py
# │   └── user.py
# └── utils/
#     ├── __init__.py
#     └── helpers.py

# ── __init__.py (пример) ─────────────────────
# from .user import User
# from .product import Product
# __version__ = "1.0.0"

# ── requirements.txt ─────────────────────────
# requests==2.31.0
# pandas>=2.0,<3.0
# numpy~=1.24        # ~= 1.24.* (совместимый)
# fastapi
#
# Команды:
# pip install -r requirements.txt
# pip freeze > requirements.txt

# ── pyproject.toml (современный стандарт) ─────
# [project]
# name = "myapp"
# version = "1.0.0"
# dependencies = ["requests>=2.28", "click"]
#
# [project.optional-dependencies]
# dev = ["pytest", "black", "mypy"]

# ── Динамический импорт ───────────────────────
import importlib
module = importlib.import_module("json")
data = module.loads('{"key": "value"}')

# ── Проверка существования модуля ────────────
import importlib.util
spec = importlib.util.find_spec("numpy")
numpy_available = spec is not None
''',
    },
    # ── 9. Стандартная библиотека ─────────────────────────────
    {
        "tab": "Стандартная библиотека",
        "title": "os / sys / platform",
        "tags": ["os", "sys", "platform", "environ", "argv", "path"],
        "description": (
            "os — операции ОС: файлы, директории, переменные окружения. "
            "sys — информация о Python-интерпретаторе. "
            "platform — информация о системе."
        ),
        "code": '''\
import os, sys, platform

# ── os ────────────────────────────────────────
print(os.getcwd())              # текущая директория
os.chdir("/tmp")                # сменить директорию

# Переменные окружения
home = os.environ.get("HOME", "/home/default")
os.environ["MY_VAR"] = "value"

# Файловые операции
os.makedirs("a/b/c", exist_ok=True)
os.remove("file.txt")           # удалить файл
os.rename("old.txt", "new.txt")
os.listdir(".")                 # список файлов

# os.path
print(os.path.join("dir", "file.txt"))  # dir/file.txt
print(os.path.exists("/etc/passwd"))
print(os.path.abspath("relative"))
print(os.path.expanduser("~/docs"))     # ~/docs → /home/user/docs
print(os.path.splitext("file.tar.gz"))  # ('file.tar', '.gz')

# Информация о файле
stat = os.stat("main.py")
print(stat.st_size)             # размер в байтах

# Выполнение команды
exit_code = os.system("echo hello")
output = os.popen("ls -la").read()

# ── sys ───────────────────────────────────────
print(sys.version)              # '3.12.0 (main, ...)'
print(sys.platform)             # 'linux', 'win32', 'darwin'
print(sys.argv)                 # ['script.py', 'arg1', ...]
print(sys.path)                 # пути поиска модулей
sys.path.insert(0, "/my/libs") # добавить путь

sys.exit(0)    # выйти с кодом 0 (успех)

# Потоки ввода-вывода
sys.stdout.write("без переноса")
sys.stderr.write("сообщение об ошибке\\n")

# ── platform ──────────────────────────────────
print(platform.system())        # Linux / Windows / Darwin
print(platform.node())          # имя хоста
print(platform.python_version())# '3.12.0'
print(platform.architecture()) # ('64bit', 'ELF')
''',
    },
    {
        "tab": "Стандартная библиотека",
        "title": "datetime / time",
        "tags": ["datetime", "date", "time", "timedelta", "strftime", "strptime"],
        "description": (
            "Модуль datetime для работы с датами и временем. "
            "timedelta для арифметики дат. "
            "strftime/strptime для форматирования."
        ),
        "code": '''\
from datetime import datetime, date, time, timedelta
import time as t

# ── date ──────────────────────────────────────
today = date.today()
d = date(2024, 12, 31)
print(d.year, d.month, d.day)   # 2024 12 31
print(d.weekday())               # 0=Пн … 6=Вс
print(d.strftime("%d.%m.%Y"))   # 31.12.2024

# ── datetime ──────────────────────────────────
now = datetime.now()
utc = datetime.utcnow()
dt  = datetime(2024, 6, 15, 10, 30, 0)

print(dt.strftime("%Y-%m-%d %H:%M:%S"))
parsed = datetime.strptime("15.06.2024", "%d.%m.%Y")

# ── timedelta — арифметика ────────────────────
tomorrow  = today + timedelta(days=1)
last_week = today - timedelta(weeks=1)
diff = datetime(2025, 1, 1) - datetime.now()
print(f"До нового года: {diff.days} дней")

# ── time (для замеров) ────────────────────────
start = t.time()
t.sleep(0.1)
elapsed = t.time() - start
print(f"Прошло: {elapsed:.3f}с")

# Точный таймер
start = t.perf_counter()
# ... код ...
end = t.perf_counter()

# ── Временные зоны (Python 3.9+) ─────────────
from zoneinfo import ZoneInfo
moscow = datetime.now(tz=ZoneInfo("Europe/Moscow"))
paris  = datetime.now(tz=ZoneInfo("Europe/Paris"))
print(moscow.strftime("%H:%M %Z"))

# ── ISO формат ────────────────────────────────
iso = datetime.now().isoformat()          # '2024-01-15T10:30:00.123456'
dt  = datetime.fromisoformat(iso)

# ── Форматирование ────────────────────────────
# %Y год, %m месяц, %d день
# %H час (00-23), %M минуты, %S секунды
# %A день недели, %B месяц (название)
# %f микросекунды
''',
    },
    {
        "tab": "Стандартная библиотека",
        "title": "itertools / functools",
        "tags": ["itertools", "functools", "chain", "product", "groupby", "lru_cache", "partial"],
        "description": (
            "itertools — инструменты для работы с итераторами. "
            "functools — инструменты высшего порядка: кэширование, каррирование, свёртка."
        ),
        "code": '''\
import itertools as it
import functools as ft

# ── itertools ─────────────────────────────────
# chain — соединить итерируемые
print(list(it.chain([1,2], [3,4], [5])))  # [1,2,3,4,5]

# product — декартово произведение
for x, y in it.product("AB", [1, 2]):
    print(x, y)       # A1 A2 B1 B2

# combinations и permutations
combos = list(it.combinations([1,2,3], 2))    # [(1,2),(1,3),(2,3)]
perms  = list(it.permutations([1,2,3], 2))    # [(1,2),(1,3),...]

# groupby — группировка (нужна сортировка!)
data = sorted(["apple","banana","avocado","blueberry"], key=lambda s: s[0])
for letter, group in it.groupby(data, key=lambda s: s[0]):
    print(letter, list(group))

# islice — срез итератора
first5 = list(it.islice(it.count(10), 5))  # [10,11,12,13,14]

# cycle и repeat
# it.cycle([1,2,3])  → 1,2,3,1,2,3,...
# it.repeat(42, 3)   → 42,42,42

# accumulate
print(list(it.accumulate([1,2,3,4], lambda a,b: a*b)))  # [1,2,6,24]

# ── functools ─────────────────────────────────
# lru_cache — кэширование результатов
@ft.lru_cache(maxsize=None)
def fib(n):
    if n < 2: return n
    return fib(n-1) + fib(n-2)

print(fib(50))   # быстро, несмотря на рекурсию

# cache (Python 3.9+, аналог lru_cache без maxsize)
@ft.cache
def factorial(n):
    return 1 if n <= 1 else n * factorial(n-1)

# partial — фиксировать часть аргументов
def power(base, exp): return base ** exp
square = ft.partial(power, exp=2)
cube   = ft.partial(power, exp=3)
print(square(5))   # 25
print(cube(3))     # 27

# reduce — свёртка
product = ft.reduce(lambda a, b: a * b, [1,2,3,4,5])  # 120

# total_ordering — доопределить операторы сравнения
from functools import total_ordering

@total_ordering
class Item:
    def __init__(self, val): self.val = val
    def __eq__(self, other): return self.val == other.val
    def __lt__(self, other): return self.val < other.val
    # остальные >, >=, <= генерируются автоматически
''',
    },
    {
        "tab": "Стандартная библиотека",
        "title": "random / math / statistics",
        "tags": ["random", "math", "statistics", "randint", "choice", "shuffle"],
        "description": (
            "random — псевдослучайные числа. "
            "math — математические функции. "
            "statistics — базовая статистика."
        ),
        "code": '''\
import random, math, statistics

# ── random ────────────────────────────────────
random.seed(42)                  # воспроизводимость

print(random.random())           # [0.0, 1.0)
print(random.uniform(1, 10))     # вещественное [1, 10]
print(random.randint(1, 6))      # целое [1, 6]
print(random.randrange(0, 100, 5))  # с шагом

lst = [1, 2, 3, 4, 5]
print(random.choice(lst))        # случайный элемент
print(random.choices(lst, k=3))  # 3 элемента (с повторами)
print(random.sample(lst, k=3))   # 3 уникальных

random.shuffle(lst)              # перемешать на месте

# Нормальное распределение
print(random.gauss(mu=0, sigma=1))
print(random.normalvariate(mu=0, sigma=1))

# Безопасный random (для криптографии)
import secrets
token = secrets.token_hex(16)    # 32-символьный hex
pin   = secrets.randbelow(10000) # PIN < 10000

# ── math ──────────────────────────────────────
print(math.pi)                   # 3.14159...
print(math.e)                    # 2.71828...
print(math.tau)                  # 2π = 6.28318...

print(math.sqrt(16))             # 4.0
print(math.floor(3.7))           # 3
print(math.ceil(3.2))            # 4
print(math.fabs(-5.3))           # 5.3
print(math.log(100, 10))         # 2.0
print(math.log2(8))              # 3.0
print(math.sin(math.pi / 2))    # 1.0
print(math.factorial(10))        # 3628800
print(math.gcd(48, 18))         # 6
print(math.lcm(4, 6))           # 12  (Python 3.9+)
print(math.isclose(0.1+0.2, 0.3, rel_tol=1e-9))  # True
print(math.inf, math.nan)

# ── statistics ────────────────────────────────
data = [4, 8, 2, 7, 5, 1, 9, 3, 6]
print(statistics.mean(data))     # среднее
print(statistics.median(data))   # медиана
print(statistics.mode([1,2,2,3]))# мода
print(statistics.stdev(data))    # СКО
print(statistics.variance(data)) # дисперсия
''',
    },
    {
        "tab": "Стандартная библиотека",
        "title": "re (регулярные выражения)",
        "tags": ["re", "regex", "match", "search", "findall", "sub", "compile"],
        "description": (
            "Модуль re предоставляет поддержку регулярных выражений. "
            "Используется для поиска, извлечения и замены текстовых паттернов."
        ),
        "code": '''\
import re

text = "Alice написала 3 письма и 12 открыток в 2024 году."

# ── Основные функции ──────────────────────────
m = re.search(r"\\d+", text)          # первое совпадение
if m:
    print(m.group())    # '3'
    print(m.start(), m.end())  # позиции

matches = re.findall(r"\\d+", text)    # все совпадения
print(matches)          # ['3', '12', '2024']

new = re.sub(r"\\d+", "N", text)       # замена
print(new)              # Alice написала N писем и N открыток в N году.

# ── Группы ────────────────────────────────────
date_pat = re.compile(r"(\\d{4})-(\\d{2})-(\\d{2})")
m = date_pat.search("Дата: 2024-12-31")
if m:
    print(m.group(1), m.group(2), m.group(3))  # 2024 12 31

# Именованные группы
pat = re.compile(r"(?P<year>\\d{4})-(?P<month>\\d{2})-(?P<day>\\d{2})")
m = pat.search("2024-06-15")
print(m.group("year"))   # 2024

# ── Флаги ─────────────────────────────────────
re.findall(r"alice", text, re.IGNORECASE)   # регистронезависимо
re.findall(r"^\\d+", text, re.MULTILINE)    # ^ для каждой строки

# ── split ─────────────────────────────────────
parts = re.split(r"[;,\\s]+", "one, two;three four")
print(parts)   # ['one', 'two', 'three', 'four']

# ── Распространённые паттерны ─────────────────
EMAIL    = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}"
URL      = r"https?://[^\\s]+"
PHONE    = r"\\+?[\\d\\s()-]{7,15}"
IP       = r"\\b(?:\\d{1,3}\\.){3}\\d{1,3}\\b"
HEX_COL  = r"#(?:[0-9a-fA-F]{3}){1,2}\\b"

emails = re.findall(EMAIL, "Пишите: user@example.com или admin@test.ru")
print(emails)
''',
    },
    {
        "tab": "Стандартная библиотека",
        "title": "threading / multiprocessing",
        "tags": ["threading", "multiprocessing", "thread", "process", "gil", "pool", "lock"],
        "description": (
            "threading — потоки для I/O-bound задач (сеть, диск). "
            "multiprocessing — процессы для CPU-bound задач (обходит GIL). "
            "concurrent.futures предоставляет удобный высокоуровневый API."
        ),
        "code": '''\
import threading
import multiprocessing
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import time

# ── threading ─────────────────────────────────
def worker(name, delay):
    time.sleep(delay)
    print(f"Thread {name} готов")

threads = []
for i in range(3):
    t = threading.Thread(target=worker, args=(i, 0.1 * i))
    threads.append(t)
    t.start()

for t in threads:
    t.join()   # ждём завершения

# ── Lock — синхронизация ──────────────────────
counter = 0
lock = threading.Lock()

def increment():
    global counter
    with lock:
        counter += 1

# ── ThreadPoolExecutor ────────────────────────
def fetch(url):
    time.sleep(0.1)         # имитация HTTP-запроса
    return f"data from {url}"

urls = ["http://a.com", "http://b.com", "http://c.com"]

with ThreadPoolExecutor(max_workers=3) as executor:
    results = list(executor.map(fetch, urls))

print(results)

# ── multiprocessing ───────────────────────────
def cpu_task(n):
    return sum(i * i for i in range(n))

if __name__ == "__main__":   # ВАЖНО для Windows/macOS
    with ProcessPoolExecutor(max_workers=4) as ex:
        results = list(ex.map(cpu_task, [10**6]*4))
    print(results)

# Pool с аргументами
with multiprocessing.Pool(4) as pool:
    res = pool.starmap(pow, [(2,10), (3,8), (4,6)])
    print(res)   # [1024, 6561, 4096]

# ── Queue — очередь между потоками ───────────
q = queue.Queue()

def producer():
    for i in range(5):
        q.put(i)

def consumer():
    while True:
        item = q.get()
        if item is None: break
        print(f"Обработан: {item}")
        q.task_done()
''',
    },
    # ── 10. Популярные библиотеки ─────────────────────────────
    {
        "tab": "Популярные библиотеки",
        "title": "requests",
        "tags": ["requests", "http", "get", "post", "api", "json", "session"],
        "description": (
            "requests — самая популярная библиотека для HTTP-запросов. "
            "pip install requests"
        ),
        "code": '''\
import requests

# ── GET запрос ────────────────────────────────
r = requests.get("https://api.github.com/users/python")
print(r.status_code)        # 200
print(r.headers["content-type"])
data = r.json()             # автопарсинг JSON
print(data["name"])

# ── Параметры ─────────────────────────────────
r = requests.get(
    "https://api.example.com/search",
    params={"q": "python", "limit": 10}
)
print(r.url)   # https://api.example.com/search?q=python&limit=10

# ── POST с JSON ───────────────────────────────
payload = {"username": "alice", "password": "secret"}
r = requests.post(
    "https://api.example.com/login",
    json=payload,          # автоматически Content-Type: application/json
    timeout=10
)
token = r.json()["token"]

# ── Заголовки и авторизация ───────────────────
headers = {"Authorization": f"Bearer {token}"}
r = requests.get("https://api.example.com/me", headers=headers)

# ── Обработка ошибок ──────────────────────────
try:
    r = requests.get("https://example.com", timeout=5)
    r.raise_for_status()   # HTTPError если 4xx/5xx
    print(r.text)
except requests.Timeout:
    print("Таймаут!")
except requests.HTTPError as e:
    print(f"HTTP ошибка: {e.response.status_code}")
except requests.ConnectionError:
    print("Нет соединения")

# ── Session — переиспользование ───────────────
with requests.Session() as s:
    s.headers.update({"User-Agent": "MyApp/1.0"})
    s.auth = ("user", "pass")
    r1 = s.get("https://api.example.com/users")
    r2 = s.get("https://api.example.com/posts")

# ── Загрузка файла ────────────────────────────
r = requests.get("https://example.com/file.pdf", stream=True)
with open("file.pdf", "wb") as f:
    for chunk in r.iter_content(chunk_size=8192):
        f.write(chunk)

# ── Отправка формы ────────────────────────────
files = {"file": open("photo.jpg", "rb")}
r = requests.post("https://api.example.com/upload", files=files)
''',
    },
    {
        "tab": "Популярные библиотеки",
        "title": "pandas (основы)",
        "tags": ["pandas", "dataframe", "series", "csv", "groupby", "merge"],
        "description": (
            "pandas — библиотека для анализа и обработки табличных данных. "
            "pip install pandas"
        ),
        "code": '''\
import pandas as pd

# ── Series ────────────────────────────────────
s = pd.Series([10, 20, 30, 40], index=["a","b","c","d"])
print(s["b"])           # 20
print(s[s > 15])        # фильтрация

# ── DataFrame ─────────────────────────────────
df = pd.DataFrame({
    "name":  ["Alice", "Bob", "Charlie", "Diana"],
    "age":   [30, 25, 35, 28],
    "score": [85, 92, 78, 95],
    "city":  ["Paris", "NYC", "London", "Paris"],
})

# ── Просмотр ──────────────────────────────────
print(df.head(2))
print(df.info())
print(df.describe())

# ── Выбор данных ──────────────────────────────
print(df["name"])              # колонка
print(df[["name", "score"]])   # несколько колонок
print(df.loc[0])               # строка по метке
print(df.iloc[1:3])            # строки по номеру
print(df.at[0, "name"])        # одна ячейка

# ── Фильтрация ────────────────────────────────
young = df[df["age"] < 30]
paris = df[df["city"] == "Paris"]
top   = df[(df["score"] > 80) & (df["age"] < 32)]

# ── Изменение ─────────────────────────────────
df["bonus"] = df["score"] * 0.1
df["grade"] = df["score"].apply(lambda x: "A" if x>=90 else "B")
df.rename(columns={"score": "points"}, inplace=True)
df.drop(columns=["bonus"], inplace=True)

# ── Группировка ───────────────────────────────
city_stats = df.groupby("city")["points"].agg(["mean", "max", "count"])
print(city_stats)

# ── Сортировка ────────────────────────────────
df_sorted = df.sort_values("points", ascending=False)

# ── Пропущенные значения ──────────────────────
df2 = df.copy()
df2.loc[0, "age"] = None
print(df2.isnull().sum())
df2.fillna(df2["age"].mean(), inplace=True)
df2.dropna(inplace=True)

# ── I/O ───────────────────────────────────────
df.to_csv("out.csv", index=False)
df.to_json("out.json", orient="records")
df2 = pd.read_csv("out.csv")
df3 = pd.read_excel("file.xlsx")
''',
    },
    {
        "tab": "Популярные библиотеки",
        "title": "numpy (основы)",
        "tags": ["numpy", "array", "ndarray", "broadcasting", "linspace", "reshape"],
        "description": (
            "NumPy — основа научных вычислений в Python. "
            "Эффективные многомерные массивы и математические операции. "
            "pip install numpy"
        ),
        "code": '''\
import numpy as np

# ── Создание массивов ─────────────────────────
a = np.array([1, 2, 3, 4, 5])
b = np.array([[1, 2, 3], [4, 5, 6]])    # 2D
c = np.zeros((3, 4))                    # нули
d = np.ones((2, 2))                     # единицы
e = np.eye(3)                           # единичная матрица
f = np.arange(0, 10, 2)                # [0 2 4 6 8]
g = np.linspace(0, 1, 5)               # 5 чисел от 0 до 1
h = np.random.rand(3, 3)               # случайные [0, 1)

# ── Атрибуты ──────────────────────────────────
print(b.shape)    # (2, 3)
print(b.dtype)    # int64
print(b.ndim)     # 2
print(b.size)     # 6

# ── Индексация и срезы ────────────────────────
print(b[0, 1])        # 2
print(b[:, 1])        # [2, 5]  — вся колонка
print(b[0, :])        # [1, 2, 3] — первая строка
print(b[b > 3])       # [4, 5, 6] — булева маска

# ── Изменение формы ───────────────────────────
c = np.arange(12).reshape(3, 4)
d = c.flatten()                  # → 1D
e = c.T                          # транспонирование

# ── Математика (поэлементная) ─────────────────
x = np.array([1, 2, 3])
print(x * 2)       # [2, 4, 6]
print(x ** 2)      # [1, 4, 9]
print(np.sqrt(x))  # [1., 1.41, 1.73]
print(np.sin(x))
print(np.exp(x))

# ── Broadcasting ──────────────────────────────
a = np.array([[1,2,3],[4,5,6]])  # shape (2,3)
b = np.array([10, 20, 30])      # shape (3,)
print(a + b)   # [[11,22,33],[14,25,36]]

# ── Агрегации ─────────────────────────────────
m = np.array([[1,2],[3,4]])
print(m.sum())          # 10
print(m.sum(axis=0))    # [4, 6] — по столбцам
print(m.sum(axis=1))    # [3, 7] — по строкам
print(m.mean(), m.std(), m.max())

# ── Линейная алгебра ──────────────────────────
A = np.array([[1,2],[3,4]])
B = np.array([[5,6],[7,8]])
print(A @ B)            # матричное умножение
print(np.linalg.det(A)) # определитель
print(np.linalg.inv(A)) # обратная матрица
vals, vecs = np.linalg.eig(A)   # собственные значения
''',
    },
    # ── 11. Asyncio ───────────────────────────────────────────
    {
        "tab": "Asyncio",
        "title": "asyncio — основы асинхронного программирования",
        "tags": ["async", "await", "asyncio", "coroutine", "task", "gather", "aiohttp"],
        "description": (
            "asyncio позволяет выполнять I/O-операции без блокировки потока. "
            "async def создаёт корутину, await ждёт её результата."
        ),
        "code": '''\
import asyncio
import time

# ── Базовая корутина ──────────────────────────
async def greet(name, delay):
    await asyncio.sleep(delay)  # не блокирует цикл событий
    print(f"Hello, {name}!")
    return f"done-{name}"

# Запуск
asyncio.run(greet("Alice", 1))

# ── Параллельное выполнение (gather) ──────────
async def main():
    start = time.perf_counter()
    # Запустить все ОДНОВРЕМЕННО
    results = await asyncio.gather(
        greet("Alice", 1),
        greet("Bob",   2),
        greet("Eve",   0.5),
    )
    elapsed = time.perf_counter() - start
    print(f"Готово за {elapsed:.2f}с")  # ≈ 2с, а не 3.5с
    return results

asyncio.run(main())

# ── Tasks ─────────────────────────────────────
async def main_with_tasks():
    task1 = asyncio.create_task(greet("Alice", 1))
    task2 = asyncio.create_task(greet("Bob", 0.5))

    # Делаем что-то пока задачи работают
    print("Задачи запущены!")

    # Ждём результатов
    r1 = await task1
    r2 = await task2
    return r1, r2

# ── Таймаут ───────────────────────────────────
async def slow_op():
    await asyncio.sleep(10)
    return "готово"

async def with_timeout():
    try:
        result = await asyncio.wait_for(slow_op(), timeout=2.0)
    except asyncio.TimeoutError:
        print("Превышен таймаут!")

# ── Асинхронный генератор ─────────────────────
async def async_range(n):
    for i in range(n):
        await asyncio.sleep(0.01)
        yield i

async def use_async_gen():
    async for value in async_range(5):
        print(value)

# ── Асинхронный контекстный менеджер ─────────
class AsyncDB:
    async def __aenter__(self):
        print("Открыто соединение")
        return self

    async def __aexit__(self, *args):
        print("Закрыто соединение")

    async def query(self, sql):
        await asyncio.sleep(0.1)
        return f"result of {sql!r}"

async def use_db():
    async with AsyncDB() as db:
        res = await db.query("SELECT 1")
        print(res)

# ── aiohttp (pip install aiohttp) ─────────────
# async def fetch_url(session, url):
#     async with session.get(url) as response:
#         return await response.text()
#
# async def fetch_many(urls):
#     async with aiohttp.ClientSession() as session:
#         tasks = [fetch_url(session, url) for url in urls]
#         return await asyncio.gather(*tasks)
''',
    },
    # ── 12. Сниппеты ─────────────────────────────────────────
    {
        "tab": "Сниппеты",
        "title": "One-liners & полезные трюки",
        "tags": ["oneliner", "trick", "swap", "unpack", "walrus", "zip", "dict"],
        "description": (
            "Практичные однострочники и приёмы, которые делают код "
            "компактнее и читабельнее."
        ),
        "code": '''\
# ── Обмен переменных ──────────────────────────
a, b = 1, 2
a, b = b, a

# ── Flatten вложенного списка ─────────────────
nested = [[1,2,3],[4,5],[6]]
flat = [x for sub in nested for x in sub]
# или
from itertools import chain
flat = list(chain.from_iterable(nested))

# ── Уникальные элементы с сохранением порядка ─
lst = [3,1,4,1,5,9,2,6,5,3]
unique = list(dict.fromkeys(lst))   # [3,1,4,5,9,2,6]

# ── Группировка по ключу ──────────────────────
words = ["hi", "hello", "hey", "bye", "be"]
by_first = {}
for w in words:
    by_first.setdefault(w[0], []).append(w)
# {'h': ['hi', 'hello', 'hey'], 'b': ['bye', 'be']}

# ── Инвертировать словарь ─────────────────────
d = {"a": 1, "b": 2, "c": 3}
inv = {v: k for k, v in d.items()}

# ── Merge двух списков в словарь ─────────────
keys   = ["a", "b", "c"]
values = [1, 2, 3]
d = dict(zip(keys, values))

# ── Транспонировать матрицу ───────────────────
matrix = [[1,2,3],[4,5,6],[7,8,9]]
transposed = list(zip(*matrix))

# ── Все подсписки (sliding window) ────────────
def windows(lst, n):
    return [lst[i:i+n] for i in range(len(lst)-n+1)]

print(windows([1,2,3,4,5], 3))  # [[1,2,3],[2,3,4],[3,4,5]]

# ── Найти дубликаты ───────────────────────────
lst = [1,2,3,2,4,3]
dups = [x for x in lst if lst.count(x) > 1]
# Эффективно:
from collections import Counter
dups2 = [k for k,v in Counter(lst).items() if v > 1]

# ── Безопасный доступ к вложенным dict ────────
d = {"user": {"address": {"city": "Paris"}}}
city = d.get("user", {}).get("address", {}).get("city", "N/A")

# ── Chunk list ────────────────────────────────
def chunks(lst, n):
    return [lst[i:i+n] for i in range(0, len(lst), n)]

print(chunks([1,2,3,4,5,6,7], 3))  # [[1,2,3],[4,5,6],[7]]

# ── Сортировка по нескольким критериям ────────
people = [("Alice",30), ("Bob",25), ("Eve",30)]
people.sort(key=lambda p: (p[1], p[0]))  # по возрасту, потом по имени

# ── Кэшированное свойство (Python 3.8+) ───────
from functools import cached_property
class Circle:
    def __init__(self, r): self.r = r
    @cached_property
    def area(self): return 3.14159 * self.r**2  # вычислится один раз
''',
    },
    {
        "tab": "Сниппеты",
        "title": "Паттерны проектирования",
        "tags": ["pattern", "singleton", "factory", "observer", "context manager", "design"],
        "description": (
            "Реализации популярных паттернов проектирования на Python: "
            "Singleton, Factory, Observer, Context Manager."
        ),
        "code": '''\
# ── Singleton ─────────────────────────────────
class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

s1 = Singleton()
s2 = Singleton()
print(s1 is s2)   # True

# ── Borg (альтернатива singleton) ─────────────
class Borg:
    _shared = {}
    def __init__(self):
        self.__dict__ = self._shared

# ── Factory ───────────────────────────────────
class Animal: pass
class Dog(Animal):
    def speak(self): return "Woof!"
class Cat(Animal):
    def speak(self): return "Meow!"

class AnimalFactory:
    _registry = {"dog": Dog, "cat": Cat}

    @classmethod
    def create(cls, animal_type: str) -> Animal:
        klass = cls._registry.get(animal_type)
        if klass is None:
            raise ValueError(f"Unknown: {animal_type}")
        return klass()

dog = AnimalFactory.create("dog")
print(dog.speak())  # Woof!

# ── Observer ──────────────────────────────────
class Event:
    def __init__(self):
        self._handlers = []

    def subscribe(self, handler):
        self._handlers.append(handler)
        return self

    def unsubscribe(self, handler):
        self._handlers.remove(handler)

    def fire(self, *args, **kwargs):
        for h in self._handlers:
            h(*args, **kwargs)

    __iadd__ = subscribe
    __isub__ = unsubscribe
    __call__ = fire

on_login = Event()
on_login += lambda user: print(f"Logged in: {user}")
on_login("Alice")

# ── Context Manager через класс ───────────────
class Timer:
    def __enter__(self):
        import time
        self.start = time.perf_counter()
        return self

    def __exit__(self, *args):
        import time
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {self.elapsed:.4f}s")

with Timer() as t:
    sum(range(10**6))

# ── Context Manager через генератор ───────────
from contextlib import contextmanager

@contextmanager
def managed_resource(name):
    print(f"Открываем {name}")
    try:
        yield name
    finally:
        print(f"Закрываем {name}")

with managed_resource("DB") as r:
    print(f"Используем {r}")
''',
    },
    # ── 13. Best practices ────────────────────────────────────
    {
        "tab": "Best Practices",
        "title": "Советы и лучшие практики",
        "tags": ["best practices", "pep8", "typing", "docstring", "clean code"],
        "description": (
            "Принципы написания чистого, поддерживаемого Python-кода: "
            "PEP 8, типизация, документирование, тестирование."
        ),
        "code": '''\
# ════════════════════════════════════════════
# 1. Именование
# ════════════════════════════════════════════
snake_case_variable = 1
CONSTANT_VALUE = 42
ClassName = True
_private = True
__very_private = True

# ════════════════════════════════════════════
# 2. Аннотации типов (type hints)
# ════════════════════════════════════════════
from typing import Optional, Union, Sequence
from collections.abc import Iterable

def process(
    items: list[int],
    factor: float = 1.0,
    label: Optional[str] = None,
) -> dict[str, float]:
    ...

# Python 3.10+ — Union через |
def parse(s: str | bytes) -> dict: ...

# ════════════════════════════════════════════
# 3. Docstrings (Google-стиль)
# ════════════════════════════════════════════
def calculate_bmi(weight: float, height: float) -> float:
    """Рассчитывает индекс массы тела.

    Args:
        weight: Вес в килограммах.
        height: Рост в метрах.

    Returns:
        ИМТ как вещественное число.

    Raises:
        ValueError: Если height <= 0.

    Example:
        >>> calculate_bmi(70, 1.75)
        22.86
    """
    if height <= 0:
        raise ValueError("Рост должен быть положительным")
    return weight / height ** 2

# ════════════════════════════════════════════
# 4. Избегайте ловушек
# ════════════════════════════════════════════

# ❌ Изменяемый дефолтный аргумент
def bad_append(item, lst=[]):   # lst разделяется между вызовами!
    lst.append(item)
    return lst

# ✅ Правильно
def good_append(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst

# ❌ Сравнение через ==
if x == None: ...

# ✅ Сравнение через is
if x is None: ...

# ❌ Перехват всех исключений
try:
    do_something()
except:   # перехватывает даже SystemExit!
    pass

# ✅ Конкретные исключения
try:
    do_something()
except ValueError as e:
    handle(e)

# ════════════════════════════════════════════
# 5. Pythonic-стиль
# ════════════════════════════════════════════

# Используйте enumerate вместо range(len())
for i, item in enumerate(items):
    ...

# Используйте zip для параллельного перебора
for name, age in zip(names, ages):
    ...

# Используйте any/all
if any(x > 0 for x in nums):
    print("Есть положительные")

# EAFP вместо LBYL
# LBYL (Look Before You Leap):
if "key" in d:
    value = d["key"]

# EAFP (Easier to Ask Forgiveness than Permission):
try:
    value = d["key"]
except KeyError:
    value = default
# или просто:
value = d.get("key", default)
''',
    },
    {
        "tab": "Best Practices",
        "title": "Тестирование (pytest)",
        "tags": ["pytest", "test", "fixture", "mock", "assert", "unittest"],
        "description": (
            "pytest — самый популярный фреймворк для тестирования Python. "
            "pip install pytest pytest-cov"
        ),
        "code": '''\
# ── Базовые тесты ─────────────────────────────
# test_math.py

def add(a, b):
    return a + b

def test_add():
    assert add(1, 2) == 3
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_add_strings():
    assert add("hello", " world") == "hello world"

# ── Параметризация ────────────────────────────
import pytest

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, 1, 0),
    (100, 200, 300),
])
def test_add_parametrized(a, b, expected):
    assert add(a, b) == expected

# ── Тест исключений ───────────────────────────
def divide(a, b):
    if b == 0:
        raise ValueError("Нельзя делить на ноль")
    return a / b

def test_divide_by_zero():
    with pytest.raises(ValueError, match="Нельзя делить на ноль"):
        divide(10, 0)

# ── Fixtures ──────────────────────────────────
@pytest.fixture
def sample_user():
    return {"name": "Alice", "age": 30, "email": "alice@ex.com"}

def test_user_age(sample_user):
    assert sample_user["age"] >= 18

# Fixture с областью видимости
@pytest.fixture(scope="module")
def database():
    db = connect_to_db()
    yield db
    db.close()

# ── Mock ──────────────────────────────────────
from unittest.mock import Mock, patch

def send_email(to, subject, body):
    # В реальности отправляет email
    ...

def test_send_email():
    with patch("mymodule.send_email") as mock_send:
        send_email("a@b.com", "Hi", "Hello!")
        mock_send.assert_called_once_with("a@b.com", "Hi", "Hello!")

# Mock объект
api = Mock()
api.get_user.return_value = {"id": 1, "name": "Bob"}
user = api.get_user(1)
assert user["name"] == "Bob"

# ── Запуск ────────────────────────────────────
# pytest                      # все тесты
# pytest test_math.py         # один файл
# pytest -v                   # подробный вывод
# pytest -k "add"             # только тесты с "add"
# pytest --cov=mymodule       # покрытие кода
''',
    },
]


# ── Application ──────────────────────────────────────────────

class FlagIcon(ctk.CTkLabel):
    """Мультяшный 3D-флаг страны.

    Использует Pillow для качественного антиалиасинга:
        • скруглённые углы (без жёстких чёрных рамок);
        • мягкий блик в верхней половине (имитация ткани/глянца);
        • лёгкое внутреннее затенение по нижнему краю;
        • суперсэмплинг 3x для гладкости, потом downscale Lanczos.

    Если Pillow недоступен — fallback на простой плоский canvas.

    Поддерживаемые country-коды:
        * страны — ``ru``, ``fr``, ``en`` (Union Jack), ``us``, ``de``, ``it``,
          ``es``, ``ja``, ``ca``;
        * языки UI — те же коды (``ru``/``en``/``fr``).
    """

    # Палитры для триколоров (полосы сверху вниз, RGB).
    _TRICOLOR_H = {  # горизонтальные полосы
        "ru": [(255, 255, 255), (0,  51, 160), (213, 43, 30)],
        "de": [(  0,   0,   0), (220,   0, 28), (255, 206, 0)],
        "it_h": [(  0, 146,  70), (245, 245, 245), (206, 43, 55)],  # not used
    }
    _TRICOLOR_V = {  # вертикальные полосы
        "fr": [(  0,  85, 164), (245, 245, 245), (239,  65,  53)],
        "it": [(  0, 146,  70), (245, 245, 245), (206,  43,  55)],
    }

    def __init__(self, master, country: str = "ru",
                 width: int = 44, height: int = 28, **kwargs):
        # ВАЖНО: используем уникальные имена атрибутов, потому что
        # CTkLabel внутри себя присваивает self._width / self._w_ и
        # может конфликтовать. Префикс _flag_ — наш.
        self._flag_w = int(width)
        self._flag_h = int(height)
        self._country = country
        self._image_ref = None
        super().__init__(master, text="",
                         width=self._flag_w, height=self._flag_h,
                         fg_color="transparent", **kwargs)
        self._render()

    def set_country(self, country: str):
        if country == self._country:
            return
        self._country = country
        self._render()

    # ── render ─────────────────────────────────

    def _render(self):
        if not _HAS_PIL:
            # Запасной вариант — простой плоский цвет страны
            try:
                self.configure(text=self._country.upper(),
                               text_color="white",
                               fg_color="#444")
            except Exception: pass
            return

        scale = 3   # supersampling
        W = self._flag_w * scale
        H = self._flag_h * scale

        # 1) Создаём базовое RGBA-изображение
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        body = self._paint_body(W, H)

        # 2) Маска со скруглёнными углами
        mask = Image.new("L", (W, H), 0)
        radius = int(min(W, H) * 0.18)
        ImageDraw.Draw(mask).rounded_rectangle(
            [(0, 0), (W - 1, H - 1)], radius=radius, fill=255,
        )

        # 3) Блик: светлый полуовал в верхней половине
        gloss = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(gloss)
        gd.ellipse(
            [(-W // 4, -H), (W + W // 4, int(H * 0.55))],
            fill=(255, 255, 255, 70),
        )

        # 4) Лёгкая нижняя тень
        shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shade)
        sd.rectangle(
            [(0, int(H * 0.6)), (W, H)],
            fill=(0, 0, 0, 40),
        )
        shade = shade.filter(ImageFilter.GaussianBlur(radius=H * 0.05))

        # 5) Композим: тело + блик + тень → потом обрежем по маске
        composed = Image.alpha_composite(body, shade)
        composed = Image.alpha_composite(composed, gloss)

        # 6) Применяем маску скруглённого прямоугольника
        out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        out.paste(composed, (0, 0), mask)

        # 7) Тонкое внутреннее свечение (вместо чёрной рамки)
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gld = ImageDraw.Draw(glow)
        gld.rounded_rectangle(
            [(0, 0), (W - 1, H - 1)],
            radius=radius, outline=(255, 255, 255, 60), width=max(1, scale),
        )
        out = Image.alpha_composite(out, glow)

        # 8) Даунскейл с Lanczos
        out = out.resize((self._flag_w, self._flag_h), Image.LANCZOS)

        # 9) Делаем CTkImage (с поддержкой HighDPI) и применяем как иконку.
        # Если CTkImage недоступен — fallback на PhotoImage.
        try:
            self._image_ref = ctk.CTkImage(
                light_image=out, dark_image=out,
                size=(self._flag_w, self._flag_h),
            )
        except Exception:
            self._image_ref = ImageTk.PhotoImage(out)
        try:
            self.configure(image=self._image_ref, text="")
        except Exception:
            pass

    # ── body painting per country ──────────────

    def _paint_body(self, W: int, H: int) -> "Image.Image":
        country = self._country
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)

        if country in self._TRICOLOR_H:
            self._paint_horizontal_tricolor(d, W, H,
                                            self._TRICOLOR_H[country])
            return img
        if country in self._TRICOLOR_V:
            self._paint_vertical_tricolor(d, W, H,
                                          self._TRICOLOR_V[country])
            return img
        if country == "en":
            self._paint_uk(d, W, H)
            return img
        if country == "us":
            self._paint_us(d, W, H)
            return img
        if country == "ja":
            self._paint_japan(d, W, H)
            return img
        if country == "ca":
            self._paint_canada(d, W, H)
            return img
        # fallback
        d.rectangle([(0, 0), (W, H)], fill=(80, 95, 130, 255))
        return img

    def _paint_horizontal_tricolor(self, d, W, H, colors):
        n = len(colors)
        band = H / n
        for i, (r, g, b) in enumerate(colors):
            y0 = int(i * band)
            y1 = int((i + 1) * band)
            d.rectangle([(0, y0), (W, y1)], fill=(r, g, b, 255))

    def _paint_vertical_tricolor(self, d, W, H, colors):
        n = len(colors)
        band = W / n
        for i, (r, g, b) in enumerate(colors):
            x0 = int(i * band)
            x1 = int((i + 1) * band)
            d.rectangle([(x0, 0), (x1, H)], fill=(r, g, b, 255))

    def _paint_uk(self, d, W, H):
        # Синий фон
        BLUE  = (1, 33, 105, 255)
        WHITE = (255, 255, 255, 255)
        RED   = (200, 16, 46, 255)
        d.rectangle([(0, 0), (W, H)], fill=BLUE)

        # Диагонали (Андреевский крест) — белые широкие, потом красные
        diag_w_white = max(2, int(min(W, H) * 0.18))
        diag_w_red   = max(1, int(diag_w_white * 0.55))
        d.line([(0, 0), (W, H)], fill=WHITE, width=diag_w_white)
        d.line([(W, 0), (0, H)], fill=WHITE, width=diag_w_white)
        d.line([(0, 0), (W, H)], fill=RED,   width=diag_w_red)
        d.line([(W, 0), (0, H)], fill=RED,   width=diag_w_red)

        # Крест Святого Георгия — белый широкий, красный поверх
        cross_w_white = max(3, int(min(W, H) * 0.28))
        cross_w_red   = max(2, int(cross_w_white * 0.6))
        cx, cy = W // 2, H // 2
        d.rectangle([(cx - cross_w_white // 2, 0),
                     (cx + cross_w_white // 2, H)], fill=WHITE)
        d.rectangle([(0, cy - cross_w_white // 2),
                     (W, cy + cross_w_white // 2)], fill=WHITE)
        d.rectangle([(cx - cross_w_red // 2, 0),
                     (cx + cross_w_red // 2, H)], fill=RED)
        d.rectangle([(0, cy - cross_w_red // 2),
                     (W, cy + cross_w_red // 2)], fill=RED)

    def _paint_us(self, d, W, H):
        RED   = (191, 13, 62, 255)
        WHITE = (255, 255, 255, 255)
        BLUE  = ( 0,  40, 104, 255)
        # 13 полос
        for i in range(13):
            y0 = int(i * H / 13)
            y1 = int((i + 1) * H / 13)
            d.rectangle([(0, y0), (W, y1)],
                        fill=RED if i % 2 == 0 else WHITE)
        # синий кантон
        cw, ch = int(W * 0.4), int(H * 7 / 13)
        d.rectangle([(0, 0), (cw, ch)], fill=BLUE)
        # схематичные звёзды (точки 5x4)
        for r in range(5):
            for col in range(4):
                px = int(cw * (col + 1) / 5)
                py = int(ch * (r + 1) / 6)
                rr = max(1, int(min(W, H) * 0.025))
                d.ellipse([(px - rr, py - rr), (px + rr, py + rr)],
                          fill=WHITE)

    def _paint_japan(self, d, W, H):
        d.rectangle([(0, 0), (W, H)], fill=(255, 255, 255, 255))
        cx, cy = W // 2, H // 2
        r = int(min(W, H) * 0.32)
        d.ellipse([(cx - r, cy - r), (cx + r, cy + r)],
                  fill=(188, 0, 45, 255))

    def _paint_canada(self, d, W, H):
        RED   = (211, 47, 47, 255)
        WHITE = (255, 255, 255, 255)
        # боковые красные полосы по 1/4
        d.rectangle([(0, 0), (W // 4, H)], fill=RED)
        d.rectangle([(W * 3 // 4, 0), (W, H)], fill=RED)
        d.rectangle([(W // 4, 0), (W * 3 // 4, H)], fill=WHITE)
        # стилизованный «лист» — простая шестиугольная форма
        cx, cy = W // 2, H // 2
        size = int(min(W, H) * 0.32)
        leaf = [
            (cx,            cy - size),
            (cx + size//2,  cy - size//5),
            (cx + size,     cy),
            (cx + size//2,  cy + size//5),
            (cx + size//4,  cy + size),
            (cx,            cy + size//2),
            (cx - size//4,  cy + size),
            (cx - size//2,  cy + size//5),
            (cx - size,     cy),
            (cx - size//2,  cy - size//5),
        ]
        d.polygon(leaf, fill=RED)


class BackdropCanvas(tk.Canvas):
    """Декоративный фоновый слой с мягкими «блобами» в цветах темы.

    Рисует через Pillow несколько размытых эллипсов в палитре темы,
    они медленно дрейфуют. Создаёт ощущение современного «ambient»-фона
    без перегружения. Если Pillow недоступен — фон просто заливается ``c("bg")``.
    """

    BLOB_COUNT = 5

    def __init__(self, master, **kwargs):
        super().__init__(
            master,
            highlightthickness=0, bd=0,
            bg=c("bg"),
            **kwargs,
        )
        self._destroyed = False
        self._after_id = None
        self._photo_ref = None
        self._image_id = None
        self._phase = 0.0
        self._last_size = (0, 0)
        # Случайно выбранные смещения и скорости для каждого блоба
        import random
        rng = random.Random(42)
        self._blobs = []
        for i in range(self.BLOB_COUNT):
            self._blobs.append({
                "ox": rng.uniform(0.0, 1.0),
                "oy": rng.uniform(0.0, 1.0),
                "speed": rng.uniform(0.4, 1.2),
                "phase": rng.uniform(0.0, 6.28),
                "radius": rng.uniform(0.18, 0.32),
            })
        self.bind("<Configure>", self._on_resize, add="+")
        self.bind("<Destroy>", self._on_destroy, add="+")
        # стартуем после первого Configure
        self.after(80, self._tick)

    def _on_destroy(self, _e=None):
        self._destroyed = True
        if self._after_id is not None:
            try: self.after_cancel(self._after_id)
            except Exception: pass

    def _on_resize(self, _e=None):
        # ничего, _tick сам подхватит новый размер
        pass

    def _tick(self):
        if self._destroyed or not self.winfo_exists():
            return
        try:
            speed = max(0.4, min(2.0, float(SETTINGS.get("anim_speed", 1.0))))
            self._phase += 0.015 * speed
            self._render()
            interval = max(80, int(120 / speed))
            self._after_id = self.after(interval, self._tick)
        except Exception:
            pass

    def _render(self):
        try:
            w = max(1, self.winfo_width())
            h = max(1, self.winfo_height())
        except Exception:
            return
        if not _HAS_PIL:
            return

        # На очень маленьком canvas не тратимся
        if w < 80 or h < 80:
            return

        # Рендерим в уменьшенном разрешении (быстрее)
        scale = 4
        sw, sh = max(8, w // scale), max(8, h // scale)
        from math import sin, cos

        bg_rgb = self._hex_to_rgb(c("bg"))
        img = Image.new("RGB", (sw, sh), bg_rgb)
        draw = ImageDraw.Draw(img, "RGBA")

        # Цвета блобов — производные от темы
        palette = [
            self._hex_to_rgb(c("accent")),
            self._hex_to_rgb(c("accent2")),
            self._hex_to_rgb(c("accent3")),
        ]

        for i, b in enumerate(self._blobs):
            # дрейф по «восьмёрке»
            ph = self._phase * b["speed"] + b["phase"]
            cx = int(sw * (b["ox"] + 0.18 * sin(ph)))
            cy = int(sh * (b["oy"] + 0.18 * cos(ph * 1.2)))
            r = int(min(sw, sh) * b["radius"])
            color = palette[i % len(palette)]
            # Полупрозрачный овал
            draw.ellipse(
                [(cx - r, cy - r), (cx + r, cy + r)],
                fill=(color[0], color[1], color[2], 70),
            )

        # Сильное размытие → получится именно «глобула»
        img = img.filter(ImageFilter.GaussianBlur(radius=sw / 16))
        img = img.resize((w, h), Image.BILINEAR)

        # Лёгкая виньетка снизу вверх для глубины
        # (не обязательно — закомментировано)

        self._photo_ref = ImageTk.PhotoImage(img)
        if self._image_id is None:
            self._image_id = self.create_image(0, 0, anchor="nw",
                                               image=self._photo_ref)
        else:
            try:
                self.itemconfigure(self._image_id, image=self._photo_ref)
            except Exception:
                self._image_id = self.create_image(
                    0, 0, anchor="nw", image=self._photo_ref)
        self._last_size = (w, h)

    @staticmethod
    def _hex_to_rgb(s: str):
        s = s.lstrip("#")
        if len(s) == 3:
            s = "".join(ch * 2 for ch in s)
        try:
            return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)
        except Exception:
            return (15, 17, 23)


class LedStrip(tk.Canvas):
    """Гладкая «LED»-лента вдоль края окна.

    Под капотом — стопка коротких прямоугольников, образующих градиент.
    На старте создаётся минимальный набор (по 4 px на «пиксель» → ~200 шт.
    на FullHD-высоту), что в разы быстрее, чем рисовать 1px-линиями
    каждый раз. Цвета пересчитываются ~14 раз в секунду — глазу хватает.
    """

    LINE_STEP_PX = 4   # шаг между «LED-точками» по основной оси
    REFRESH_MS   = 70  # базовый период обновления цвета

    def __init__(self, master, orient: str = "vertical", thickness: int = 8, **kwargs):
        self._orient = orient        # "vertical" | "horizontal"
        self._thickness = thickness
        size_kwarg = ({"width": thickness} if orient == "vertical"
                      else {"height": thickness})
        super().__init__(
            master,
            highlightthickness=0,
            bd=0,
            bg=c("bg"),
            **size_kwarg,
            **kwargs,
        )
        self._phase = 0.0
        self._after_id = None
        self._destroyed = False
        # Кэш ID прямоугольников. Создаём отложенно — на первом тике,
        # когда canvas уже получил реальный размер.
        self._cells: list[int] = []
        self._last_size = (0, 0)
        self.bind("<Configure>", self._on_resize, add="+")
        self.bind("<Destroy>",   self._on_destroy, add="+")
        # Старт через 250мс, чтобы не блокировать первый показ окна.
        self._after_id = self.after(250, self._tick)

    # ── lifecycle ───────────────────────────────

    def _on_destroy(self, _event=None):
        self._destroyed = True
        if self._after_id is not None:
            try: self.after_cancel(self._after_id)
            except Exception: pass

    def _on_resize(self, _event=None):
        # При ресайзе пересоберём ячейки на следующем тике
        self._cells.clear()
        self.delete("all")
        self._last_size = (0, 0)

    # ── rendering ───────────────────────────────

    def _ensure_cells(self, length: int):
        """Создаёт ячейки-прямоугольники вдоль главной оси (один раз на ресайз)."""
        n = max(1, length // self.LINE_STEP_PX + 1)
        if len(self._cells) == n:
            return
        self.delete("all")
        self._cells.clear()
        try:
            w = self.winfo_width()
            h = self.winfo_height()
        except Exception:
            return
        step = self.LINE_STEP_PX
        if self._orient == "vertical":
            for i in range(n):
                y0 = i * step
                y1 = y0 + step + 1   # +1 чтобы перекрывать стыки
                rid = self.create_rectangle(
                    0, y0, w, y1,
                    fill="#000", outline="",
                )
                self._cells.append(rid)
        else:
            for i in range(n):
                x0 = i * step
                x1 = x0 + step + 1
                rid = self.create_rectangle(
                    x0, 0, x1, h,
                    fill="#000", outline="",
                )
                self._cells.append(rid)

    def _tick(self):
        if self._destroyed or not self.winfo_exists():
            return
        try:
            w = max(1, self.winfo_width())
            h = max(1, self.winfo_height())
            length = h if self._orient == "vertical" else w

            if (w, h) != self._last_size:
                self._last_size = (w, h)
                self._ensure_cells(length)

            speed = max(0.4, min(2.0, float(SETTINGS.get("anim_speed", 1.0))))
            self._phase = (self._phase + 0.0055 * speed) % 1.0

            mode  = SETTINGS.get("led_color_mode", "rainbow")
            base  = SETTINGS.get("led_color", "#00e5ff")
            theme_palette = COLORS[CURRENT_THEME]

            n = len(self._cells)
            if n == 0:
                self._after_id = self.after(self.REFRESH_MS, self._tick)
                return

            inv = 1.0 / max(1, n - 1)
            for i, rid in enumerate(self._cells):
                u = i * inv
                color = self._color_at(u, mode, base, theme_palette)
                try:
                    self.itemconfigure(rid, fill=color)
                except Exception:
                    pass

            interval = max(40, int(self.REFRESH_MS / speed))
            self._after_id = self.after(interval, self._tick)
        except Exception:
            # на сбое — просто выйти из цикла, не ронять приложение
            pass

    # ── color generators ────────────────────────

    def _color_at(self, u: float, mode: str, base: str, theme_palette: dict) -> str:
        ph = self._phase
        if mode == "solid":
            # лёгкая «волна» интенсивности по линии
            v = 0.55 + 0.45 * self._wave(u + ph)
            return self._scale_hex(base, v)
        if mode == "accent":
            # переход между accent ↔ accent2
            mix = 0.5 + 0.5 * self._wave(u * 1.5 + ph)
            color = self._mix_hex(theme_palette["accent"], theme_palette["accent2"], mix)
            v = 0.55 + 0.45 * self._wave(u * 2.5 + ph * 1.7)
            return self._scale_hex(color, v)
        if mode == "2026":
            # cyber-2026: три накладывающиеся волны разных цветов,
            # как «голограмма» — циан / маджента / лайм
            r1 = (0xff, 0x2b, 0xd6)   # magenta
            r2 = (0x00, 0xe5, 0xff)   # cyan
            r3 = (0x9a, 0xff, 0x7a)   # lime
            w1 = max(0.0, self._wave(u * 1.2 + ph * 1.0))
            w2 = max(0.0, self._wave(u * 1.8 + ph * 1.3 + 0.33))
            w3 = max(0.0, self._wave(u * 2.4 + ph * 0.7 + 0.66))
            total = w1 + w2 + w3 + 1e-6
            r = (r1[0] * w1 + r2[0] * w2 + r3[0] * w3) / total
            g = (r1[1] * w1 + r2[1] * w2 + r3[1] * w3) / total
            b = (r1[2] * w1 + r2[2] * w2 + r3[2] * w3) / total
            v = 0.5 + 0.5 * max(w1, w2, w3)
            return f"#{int(r*v):02x}{int(g*v):02x}{int(b*v):02x}"
        # rainbow (default)
        hue = (u + ph) % 1.0
        v = 0.6 + 0.4 * self._wave(u * 1.5 + ph * 2.0)
        return self._hsv_hex(hue, 0.85, v)

    @staticmethod
    def _wave(x: float) -> float:
        # дешёвая «синусоида» через треугольник + сглаживание
        x = x - int(x)
        return 1.0 - abs(2.0 * x - 1.0)

    # ── helpers ─────────────────────────────────

    @staticmethod
    def _hsv_hex(h: float, s: float, v: float) -> str:
        i = int(h * 6.0)
        f = h * 6.0 - i
        p = v * (1.0 - s)
        q = v * (1.0 - s * f)
        u = v * (1.0 - s * (1.0 - f))
        i %= 6
        if   i == 0: r, g, b = v, u, p
        elif i == 1: r, g, b = q, v, p
        elif i == 2: r, g, b = p, v, u
        elif i == 3: r, g, b = p, q, v
        elif i == 4: r, g, b = u, p, v
        else:        r, g, b = v, p, q
        return f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"

    @staticmethod
    def _hex_to_rgb(s: str) -> tuple[int, int, int]:
        s = s.lstrip("#")
        if len(s) == 3:
            s = "".join(ch * 2 for ch in s)
        try:
            return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)
        except Exception:
            return (0, 229, 255)

    @classmethod
    def _scale_hex(cls, hexcolor: str, v: float) -> str:
        r, g, b = cls._hex_to_rgb(hexcolor)
        v = max(0.0, min(1.0, v))
        return f"#{int(r*v):02x}{int(g*v):02x}{int(b*v):02x}"

    @classmethod
    def _mix_hex(cls, a: str, b: str, t_: float) -> str:
        ar, ag, ab = cls._hex_to_rgb(a)
        br, bg, bb = cls._hex_to_rgb(b)
        t_ = max(0.0, min(1.0, t_))
        r = int(ar + (br - ar) * t_)
        g = int(ag + (bg - ag) * t_)
        b = int(ab + (bb - ab) * t_)
        return f"#{r:02x}{g:02x}{b:02x}"


class CodeBlock(ctk.CTkFrame):
    """Блок с кодом: заголовок + подсветка + кнопка копирования."""

    def __init__(self, master, title, code, description="", tags=None,
                 fav_key: str | None = None, category: str | None = None,
                 **kwargs):
        super().__init__(master, **kwargs)
        self.title = title
        self.code = code
        # fav_key — стабильный (оригинальный) ключ для избранного.
        # Если не передан, используем title (для обратной совместимости).
        self._fav_key = fav_key or title
        self._is_favorite = self._fav_key in SETTINGS.get("favorites", [])
        # Codex-тема — карточки с большим радиусом и без рамки
        codex_style = (CURRENT_THEME == "codex")
        self.configure(
            fg_color=c("card"),
            corner_radius=16 if codex_style else 12,
            border_width=0 if codex_style else 1,
            border_color=c("border"),
        )

        # Header
        hdr = ctk.CTkFrame(self, fg_color="transparent")
        hdr.pack(fill="x", padx=16, pady=(14, 0))

        # Title + tags row
        left = ctk.CTkFrame(hdr, fg_color="transparent")
        left.pack(side="left", fill="x", expand=True)

        # Категорийный чип (если категория указана). Подсвечивается
        # цветом акцента текущей темы — сразу видно, к какому разделу
        # принадлежит блок.
        if category:
            chip_row = ctk.CTkFrame(left, fg_color="transparent")
            chip_row.pack(side="top", anchor="w", pady=(0, 4))
            ctk.CTkLabel(
                chip_row, text=category.upper(),
                font=ctk.CTkFont(size=9, weight="bold"),
                text_color="white",
                fg_color=c("accent"),
                corner_radius=8,
                padx=10, pady=2,
            ).pack(side="left")

        self.title_label = ctk.CTkLabel(
            left, text=title,
            font=ctk.CTkFont(family="Consolas", size=14, weight="bold"),
            text_color=c("text"), anchor="w",
        )
        self.title_label.pack(side="top", anchor="w")

        if tags:
            tag_row = ctk.CTkFrame(left, fg_color="transparent")
            tag_row.pack(side="top", anchor="w", pady=(3, 0))
            for tag in (tags or [])[:6]:
                lbl = ctk.CTkLabel(
                    tag_row, text=f"#{tag}",
                    font=ctk.CTkFont(size=10),
                    text_color=c("tag_text"),
                    fg_color=c("tag_bg"),
                    corner_radius=4,
                )
                lbl.pack(side="left", padx=(0, 4))

        # Buttons
        btn_row = ctk.CTkFrame(hdr, fg_color="transparent")
        btn_row.pack(side="right")

        self.fav_btn = ctk.CTkButton(
            btn_row, text="★" if self._is_favorite else "☆", width=32, height=28,
            fg_color="transparent",
            hover_color=c("hover"),
            text_color=c("fav_active") if self._is_favorite else c("fav_idle"),
            font=ctk.CTkFont(size=15),
            corner_radius=6,
            command=self._toggle_fav,
        )
        self.fav_btn.pack(side="left", padx=(0, 4))

        copy_btn = ctk.CTkButton(
            btn_row, text=t("copy"), width=68, height=28,
            fg_color=c("accent"),
            hover_color="#3b7de8",
            text_color="white",
            font=ctk.CTkFont(size=11, weight="bold"),
            corner_radius=6,
            command=self._copy,
        )
        copy_btn.pack(side="left")

        # Description
        if description:
            desc = ctk.CTkLabel(
                self, text=description,
                font=ctk.CTkFont(size=11),
                text_color=c("text_dim"),
                wraplength=800,
                justify="left",
                anchor="w",
            )
            desc.pack(fill="x", padx=16, pady=(8, 0), anchor="w")

        # Separator
        sep = ctk.CTkFrame(self, fg_color=c("divider"), height=1)
        sep.pack(fill="x", padx=16, pady=(10, 0))

        # Code area
        code_frame = ctk.CTkFrame(self, fg_color=c("code_bg"), corner_radius=8)
        code_frame.pack(fill="both", expand=True, padx=16, pady=(8, 14))

        font_size = int(SETTINGS.get("code_font_size", 11))
        self.text_widget = tk.Text(
            code_frame,
            font=code_font(font_size),
            bg=c("code_bg"),
            fg=c("text"),
            insertbackground=c("accent"),
            selectbackground=c("selected"),
            selectforeground=c("text"),
            bd=0,
            highlightthickness=0,
            padx=12,
            pady=10,
            wrap="none",
            state="disabled",
            cursor="arrow",
        )
        # Scrollbars
        vsb = tk.Scrollbar(code_frame, orient="vertical",
                           command=self.text_widget.yview)
        hsb = tk.Scrollbar(code_frame, orient="horizontal",
                           command=self.text_widget.xview)
        self.text_widget.configure(yscrollcommand=vsb.set,
                                   xscrollcommand=hsb.set)

        vsb.pack(side="right", fill="y")
        hsb.pack(side="bottom", fill="x")
        self.text_widget.pack(fill="both", expand=True)

        # Calculate height
        lines = code.count("\n") + 1
        display_lines = min(max(lines, 4), 35)
        self.text_widget.configure(height=display_lines)

        display_code = code
        if SETTINGS.get("show_line_no", False):
            digits = max(2, len(str(lines)))
            numbered = []
            for i, ln in enumerate(code.split("\n"), 1):
                numbered.append(f"{i:>{digits}} │ {ln}")
            display_code = "\n".join(numbered)

        apply_syntax_highlight(self.text_widget, display_code, COLORS[CURRENT_THEME])

        if SETTINGS.get("auto_copy", False):
            self.text_widget.configure(cursor="hand2")
            self.text_widget.bind("<Button-1>", lambda _e: self._copy())

        # Hover-эффект: подсветка рамки карточки в цвет акцента темы.
        def _on_enter(_e=None):
            try: self.configure(border_color=c("accent"))
            except Exception: pass
        def _on_leave(_e=None):
            try: self.configure(border_color=c("border"))
            except Exception: pass
        self.bind("<Enter>", _on_enter, add="+")
        self.bind("<Leave>", _on_leave, add="+")

    def _copy(self):
        try:
            pyperclip.copy(self.code)
        except Exception:
            self.clipboard_clear()
            self.clipboard_append(self.code)

    def _toggle_fav(self):
        self._is_favorite = not self._is_favorite
        favs = list(SETTINGS.get("favorites", []))
        key = self._fav_key
        if self._is_favorite:
            self.fav_btn.configure(text="★", text_color=c("fav_active"))
            if key not in favs:
                favs.append(key)
        else:
            self.fav_btn.configure(text="☆", text_color=c("fav_idle"))
            if key in favs:
                favs.remove(key)
        SETTINGS["favorites"] = favs
        save_settings(SETTINGS)
        # уведомить приложение об обновлении (если оно слушает)
        try:
            self.event_generate("<<FavoritesChanged>>")
        except Exception:
            pass


class ScrollableTabContent(ctk.CTkScrollableFrame):
    """Контейнер с ленивой отрисовкой блоков кода.

    На вкладку часто попадает 5–10 блоков с подсветкой. Если строить их все
    разом при заходе на вкладку, UI замирает на сотни миллисекунд.
    Здесь мы:
      * создаём для каждой секции лёгкий плейсхолдер фиксированной высоты;
      * подменяем его на полноценный ``CodeBlock`` только когда он
        попадает (или почти попадает) в видимую область;
      * пробрасываем прокрутку колесом мыши из вложенных ``tk.Text`` сюда,
        чтобы скролл не «застревал» при курсоре над кодом.
    """

    # приблизительная высота кодового блока в пикселях
    _PLACEHOLDER_HEIGHT = 220
    _PREFETCH_PX = 400   # сколько пикселей вокруг viewport дополнительно строим

    def __init__(self, master, sections, **kwargs):
        super().__init__(master, **kwargs)
        self.configure(fg_color="transparent")

        # Для каждого слота храним пару (плейсхолдер_или_блок, локализ_секция, оригин_секция).
        # Локализация применяется к отображению, а оригинальные title идут в избранное и в "недавние".
        self._sections = list(sections)                          # оригиналы
        self._sections_loc = [loc_section(s) for s in sections]  # локализованные
        self._slots: list[tuple[ctk.CTkFrame, dict]] = []
        # Какие индексы уже превращены в полноценные CodeBlock
        self._materialized: set[int] = set()
        self._render_after_id = None
        self._destroyed = False

        self.bind("<Destroy>", self._on_destroy, add="+")

        for orig, sec in zip(self._sections, self._sections_loc):
            placeholder = ctk.CTkFrame(
                self,
                fg_color=c("card"),
                corner_radius=12,
                border_width=1,
                border_color=c("border"),
                height=self._PLACEHOLDER_HEIGHT,
            )
            placeholder.pack_propagate(False)
            placeholder.pack(fill="x", pady=(0, 14), padx=2)

            # Лёгкий заголовок, чтобы пользователю не казалось, что пусто
            ctk.CTkLabel(
                placeholder,
                text=sec.get("title", ""),
                font=ctk.CTkFont(family="Consolas", size=14, weight="bold"),
                text_color=c("text"),
                anchor="w",
            ).pack(anchor="w", padx=16, pady=(14, 0))
            ctk.CTkLabel(
                placeholder,
                text=t("loading"),
                font=ctk.CTkFont(size=11),
                text_color=c("text_muted"),
                anchor="w",
            ).pack(anchor="w", padx=16, pady=(6, 14))

            # В слоте храним и локализованную секцию (для рендера),
            # и оригинальную (для избранного / поиска).
            self._slots.append((placeholder, sec, orig))

        # Колесо мыши: прокидываем скролл вверх, чтобы оно работало даже
        # когда курсор над дочерним tk.Text внутри блока.
        self._bind_wheel_to_self_and_children(self)

        # Первая отрисовка после того, как Tk посчитает геометрию
        self.after(20, self._schedule_render)
        # Реакция на скролл и ресайз
        self._canvas = self._parent_canvas  # CTkScrollableFrame's internal canvas
        self._canvas.bind("<Configure>", lambda _e: self._schedule_render(), add="+")
        self.bind("<Configure>", lambda _e: self._schedule_render(), add="+")
        # Когда CTk прокручивает свой canvas, дёргаем render через polling

    # ── lifecycle ───────────────────────────────

    def _on_destroy(self, _event=None):
        self._destroyed = True
        if self._render_after_id is not None:
            try: self.after_cancel(self._render_after_id)
            except Exception: pass

    # ── wheel scroll forwarding ─────────────────

    def _bind_wheel_to_self_and_children(self, widget):
        """Настраивает прокрутку колесом мыши для всего поддерева."""
        widget.bind("<MouseWheel>", self._on_mousewheel, add="+")
        widget.bind("<Button-4>",   self._on_mousewheel_linux_up,   add="+")
        widget.bind("<Button-5>",   self._on_mousewheel_linux_down, add="+")

    def _on_mousewheel(self, event):
        # Windows / macOS: event.delta = ±120 за «щелчок» колеса
        try:
            self._parent_canvas.yview_scroll(int(-event.delta / 120), "units")
        except Exception:
            pass
        self._schedule_render()
        return "break"

    def _on_mousewheel_linux_up(self, _event):
        try:
            self._parent_canvas.yview_scroll(-3, "units")
        except Exception:
            pass
        self._schedule_render()
        return "break"

    def _on_mousewheel_linux_down(self, _event):
        try:
            self._parent_canvas.yview_scroll(3, "units")
        except Exception:
            pass
        self._schedule_render()
        return "break"

    # ── lazy render ─────────────────────────────

    def _schedule_render(self):
        """Дебаунс: не вызываем _render чаще одного раза в ~30 мс."""
        if self._destroyed:
            return
        if self._render_after_id is not None:
            try: self.after_cancel(self._render_after_id)
            except Exception: pass
        self._render_after_id = self.after(30, self._render_visible)

    def _render_visible(self):
        self._render_after_id = None
        if self._destroyed:
            return
        try:
            canvas = self._parent_canvas
            view_top = canvas.canvasy(0)
            view_bot = view_top + canvas.winfo_height()
        except Exception:
            return

        margin = self._PREFETCH_PX
        view_top -= margin
        view_bot += margin

        for idx, slot in enumerate(self._slots):
            placeholder = slot[0]
            if idx in self._materialized:
                continue
            try:
                top = placeholder.winfo_y()
                bot = top + placeholder.winfo_height()
            except Exception:
                continue
            if bot < view_top or top > view_bot:
                continue
            # внутри окна → строим реальный блок
            self._materialize(idx)

    def _materialize(self, idx: int):
        placeholder, sec, orig = self._slots[idx]
        if idx in self._materialized:
            return
        self._materialized.add(idx)

        # Локализованная категория (по полю "tab" исходной секции)
        cat_raw = orig.get("tab") or sec.get("tab") or ""
        category = tab_label(cat_raw) if cat_raw else None
        # Срежем ведущий emoji + пробел из локализованной метки,
        # чтобы чип выглядел чище: «🐍 Основы» → «Основы».
        if category:
            parts = category.split(" ", 1)
            if len(parts) == 2 and any(ord(ch) > 0x2000 for ch in parts[0]):
                category = parts[1]

        block = CodeBlock(
            self,
            title=sec["title"],
            code=sec["code"],
            description=sec.get("description", ""),
            tags=sec.get("tags", []),
            fav_key=orig["title"],   # стабильный ключ избранного
            category=category,       # категорийный чип (локализованный)
            fg_color=c("card"),
        )
        # Заменяем плейсхолдер на блок, сохраняя порядок
        block.pack(in_=self, fill="x", pady=(0, 14), padx=2,
                   before=placeholder)
        try: placeholder.destroy()
        except Exception: pass
        self._slots[idx] = (block, sec, orig)

        # Прокидываем колесо мыши из tk.Text внутри блока на этот контейнер
        self._bind_wheel_to_self_and_children(block)
        try:
            self._bind_wheel_to_self_and_children(block.text_widget)
        except Exception:
            pass


# ── Programming language splash ─────────────────────────────

PROG_LANGUAGES = [
    {"id": "python", "name": "Python",     "icon": "🐍",
     "color": "#3776ab", "tag": "available"},
    {"id": "js",     "name": "JavaScript", "icon": "🟨",
     "color": "#f7df1e", "tag": "available"},
    {"id": "ts",     "name": "TypeScript", "icon": "🔷",
     "color": "#3178c6", "tag": "available"},
    {"id": "cpp",    "name": "C++",        "icon": "🟦",
     "color": "#00599c", "tag": "available"},
    {"id": "java",   "name": "Java",       "icon": "☕",
     "color": "#ed8b00", "tag": "available"},
    {"id": "go",     "name": "Go",         "icon": "🐹",
     "color": "#00add8", "tag": "available"},
    {"id": "rust",   "name": "Rust",       "icon": "🦀",
     "color": "#dea584", "tag": "available"},
    {"id": "c",      "name": "C",          "icon": "🅒",
     "color": "#a8b9cc", "tag": "available"},
    {"id": "ruby",   "name": "Ruby",       "icon": "💎",
     "color": "#cc342d", "tag": "available"},
    {"id": "swift",  "name": "Swift",      "icon": "🦅",
     "color": "#fa7343", "tag": "available"},
    {"id": "kotlin", "name": "Kotlin",     "icon": "🟪",
     "color": "#7f52ff", "tag": "available"},
    {"id": "php",    "name": "PHP",        "icon": "🐘",
     "color": "#777bb4", "tag": "available"},
]


class LangSplash(ctk.CTk):
    """Стартовое окно выбора языка программирования с fade-in.

    Является самостоятельным root-окном Tk: пользователь видит его
    первым, а основное приложение создаётся уже после закрытия сплеша.
    """

    def __init__(self, on_pick):
        super().__init__()
        self._on_pick = on_pick
        self._destroyed = False
        self.title("Choose language")
        self.configure(fg_color=c("bg"))
        W, H = 880, 580
        self.geometry(f"{W}x{H}")
        try:
            sw = self.winfo_screenwidth()
            sh = self.winfo_screenheight()
            self.geometry(f"{W}x{H}+{(sw-W)//2}+{(sh-H)//2}")
        except Exception:
            pass

        try:
            self.attributes("-alpha", 0.0)
        except Exception:
            pass

        self._build()
        self.protocol("WM_DELETE_WINDOW", self._cancel)
        self.bind("<Escape>", lambda _e: self._cancel())

        self.update_idletasks()
        self.lift()
        self.focus_force()
        self._fade_in()

    def _fade_in(self, step: int = 0, total: int = 14):
        if self._destroyed:
            return
        try:
            alpha = (step + 1) / total
            self.attributes("-alpha", min(1.0, alpha))
        except Exception:
            pass
        if step + 1 < total:
            self.after(20, lambda: self._fade_in(step + 1, total))

    def _cancel(self):
        self._destroyed = True
        try: self.destroy()
        except Exception: pass

    def _pick(self, lang: dict):
        if lang.get("tag") != "available":
            self._shake()
            return
        self._destroyed = True
        try: self.destroy()
        except Exception: pass
        try: self._on_pick(lang["id"])
        except Exception: pass

    def _shake(self, n: int = 0):
        if n >= 6:
            return
        try:
            x = self.winfo_x()
            y = self.winfo_y()
            dx = 8 if n % 2 == 0 else -8
            self.geometry(f"+{x + dx}+{y}")
        except Exception:
            return
        self.after(40, lambda: self._shake(n + 1))

    def _build(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=40, pady=(34, 4))

        # Левая часть заголовка — title + subtitle
        title_box = ctk.CTkFrame(header, fg_color="transparent")
        title_box.pack(side="left", fill="x", expand=True)

        ctk.CTkLabel(
            title_box,
            text=t("splash_title"),
            font=ctk.CTkFont(family="Consolas", size=28, weight="bold"),
            text_color=c("accent"),
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_box,
            text=t("splash_subtitle"),
            font=ctk.CTkFont(size=13),
            text_color=c("text_dim"),
        ).pack(anchor="w", pady=(4, 0))

        # Правая часть — переключатель языка интерфейса (3D-флаги) +
        # выбор шрифта кода и интерфейса.
        right_box = ctk.CTkFrame(header, fg_color="transparent")
        right_box.pack(side="right", anchor="ne")

        lang_box = ctk.CTkFrame(right_box, fg_color="transparent")
        lang_box.pack(anchor="e")
        self._splash_lang_cards: dict[str, ctk.CTkFrame] = {}
        for code_id in ("ru", "en", "fr"):
            card = self._make_splash_lang_card(lang_box, code_id)
            card.pack(side="left", padx=(0, 6))
            self._splash_lang_cards[code_id] = card
        self._update_splash_lang_cards()

        # Селекторы шрифтов
        font_box = ctk.CTkFrame(right_box, fg_color="transparent")
        font_box.pack(anchor="e", pady=(8, 0))

        self._splash_code_font_var = tk.StringVar(
            value=SETTINGS.get("code_font_family", "Consolas"))
        self._splash_ui_font_var = tk.StringVar(
            value=SETTINGS.get("ui_font_family", "Segoe UI"))

        ctk.CTkLabel(
            font_box, text=t("section_code_family"),
            font=ctk.CTkFont(size=10),
            text_color=c("text_dim"),
        ).pack(anchor="e")
        ctk.CTkOptionMenu(
            font_box,
            values=CODE_FONTS,
            variable=self._splash_code_font_var,
            command=self._on_splash_code_font,
            width=180, height=26,
            fg_color=c("card2"),
            button_color=c("accent"),
            button_hover_color=c("accent2"),
            text_color=c("text"),
            dropdown_fg_color=c("card2"),
            dropdown_text_color=c("text"),
            dropdown_hover_color=c("hover"),
            font=ctk.CTkFont(family=self._splash_code_font_var.get(), size=11),
        ).pack(anchor="e", pady=(2, 4))

        ctk.CTkLabel(
            font_box, text=t("section_ui_family"),
            font=ctk.CTkFont(size=10),
            text_color=c("text_dim"),
        ).pack(anchor="e")
        ctk.CTkOptionMenu(
            font_box,
            values=UI_FONTS,
            variable=self._splash_ui_font_var,
            command=self._on_splash_ui_font,
            width=180, height=26,
            fg_color=c("card2"),
            button_color=c("accent"),
            button_hover_color=c("accent2"),
            text_color=c("text"),
            dropdown_fg_color=c("card2"),
            dropdown_text_color=c("text"),
            dropdown_hover_color=c("hover"),
            font=ctk.CTkFont(family=self._splash_ui_font_var.get(), size=11),
        ).pack(anchor="e", pady=(2, 0))

        # Декоративная тонкая полоса между заголовком и сеткой плиток
        if SETTINGS.get("decorations", True) and _HAS_PIL:
            BackdropCanvas(self, height=4).pack(
                fill="x", padx=30, pady=(14, 0))

        grid_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        grid_frame.pack(fill="both", expand=True, padx=30, pady=(20, 14))

        cols = 4
        for col in range(cols):
            grid_frame.grid_columnconfigure(col, weight=1, uniform="lang")

        for i, lang in enumerate(PROG_LANGUAGES):
            row, col = divmod(i, cols)
            tile = self._make_tile(grid_frame, lang)
            tile.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")

        footer = ctk.CTkFrame(self, fg_color="transparent")
        footer.pack(fill="x", padx=40, pady=(0, 24))

        ctk.CTkLabel(
            footer, text=t("splash_hint"),
            font=ctk.CTkFont(size=11),
            text_color=c("text_muted"),
        ).pack(side="left")

        ctk.CTkButton(
            footer, text=t("splash_skip"),
            fg_color=c("card2"), hover_color=c("hover"),
            text_color=c("text_dim"),
            font=ctk.CTkFont(size=11),
            corner_radius=8,
            command=lambda: self._pick({"id": "python", "tag": "available"}),
        ).pack(side="right")

    def _make_splash_lang_card(self, parent, code_id: str) -> ctk.CTkFrame:
        """Маленькая кликабельная карточка с 3D-флагом для смены языка UI."""
        card = ctk.CTkFrame(
            parent,
            fg_color=c("card"),
            corner_radius=8,
            border_width=2,
            border_color=c("border"),
            width=58, height=46,
        )
        card.pack_propagate(False)

        flag = FlagIcon(card, country=code_id, width=42, height=22)
        flag.pack(pady=(6, 2))

        ctk.CTkLabel(
            card, text=code_id.upper(),
            font=ctk.CTkFont(size=10, weight="bold"),
            text_color=c("text_dim"),
        ).pack()

        def on_click(_e=None, cid=code_id):
            self._set_splash_lang(cid)

        for w in (card, flag, *flag.winfo_children()):
            try:
                w.bind("<Button-1>", on_click, add="+")
                w.configure(cursor="hand2")
            except Exception: pass
        # Также повесим на label
        for child in card.winfo_children():
            child.bind("<Button-1>", on_click, add="+")
            try: child.configure(cursor="hand2")
            except Exception: pass

        return card

    def _update_splash_lang_cards(self):
        current = SETTINGS.get("language", "ru")
        for cid, card in getattr(self, "_splash_lang_cards", {}).items():
            try:
                if cid == current:
                    card.configure(
                        fg_color=c("selected"),
                        border_color=c("accent"),
                    )
                else:
                    card.configure(
                        fg_color=c("card"),
                        border_color=c("border"),
                    )
            except Exception: pass

    def _set_splash_lang(self, code_id: str):
        """Меняет язык интерфейса и пересобирает сплеш."""
        if code_id == SETTINGS.get("language"):
            return
        SETTINGS["language"] = code_id
        save_settings(SETTINGS)
        # Пересобираем содержимое окна, чтобы текст обновился сразу
        for w in self.winfo_children():
            try: w.destroy()
            except Exception: pass
        self._build()

    def _on_splash_code_font(self, family: str):
        """Применить выбранный шрифт кода и сохранить."""
        if not family or family == SETTINGS.get("code_font_family"):
            return
        SETTINGS["code_font_family"] = family
        save_settings(SETTINGS)
        # Перерисовываем сплеш — заголовок (Consolas) сразу обновится
        for w in self.winfo_children():
            try: w.destroy()
            except Exception: pass
        self._build()

    def _on_splash_ui_font(self, family: str):
        """Применить выбранный шрифт интерфейса и сохранить."""
        if not family or family == SETTINGS.get("ui_font_family"):
            return
        SETTINGS["ui_font_family"] = family
        save_settings(SETTINGS)
        for w in self.winfo_children():
            try: w.destroy()
            except Exception: pass
        self._build()

    def _make_tile(self, parent, lang: dict) -> ctk.CTkFrame:
        is_avail = (lang.get("tag") == "available")
        accent_color = lang["color"]

        tile = ctk.CTkFrame(
            parent,
            fg_color=c("card"),
            corner_radius=14,
            border_width=2,
            border_color=c("border"),
            height=130, width=160,
        )
        tile.grid_propagate(False)

        ctk.CTkLabel(
            tile, text=lang["icon"],
            font=ctk.CTkFont(size=44),
            text_color=c("text"),
        ).pack(pady=(18, 4))

        ctk.CTkLabel(
            tile, text=lang["name"],
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=c("text"),
        ).pack()

        if is_avail:
            badge_text = t("splash_available")
            badge_color = c("success")
        else:
            badge_text = t("splash_soon")
            badge_color = c("text_muted")

        ctk.CTkLabel(
            tile, text=badge_text,
            font=ctk.CTkFont(size=10, weight="bold"),
            text_color=badge_color,
        ).pack(pady=(2, 0))

        # Hover-эффект: рамка цвета языка + лёгкая подложка
        def on_enter(_e=None, t_=tile, ac=accent_color):
            try:
                t_.configure(border_color=ac, fg_color=c("hover"))
            except Exception: pass

        def on_leave(_e=None, t_=tile):
            try:
                t_.configure(border_color=c("border"), fg_color=c("card"))
            except Exception: pass

        def bind_recursive(w):
            w.bind("<Enter>", on_enter, add="+")
            w.bind("<Leave>", on_leave, add="+")
            w.bind("<Button-1>", lambda _e, l=lang: self._pick(l), add="+")
            try: w.configure(cursor="hand2")
            except Exception: pass
            for child in w.winfo_children():
                bind_recursive(child)

        bind_recursive(tile)
        return tile


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("🎙 VoxCore")
        self.geometry("1280x820")
        self.minsize(900, 600)
        # Покажем пустое окно сразу, чтобы пользователь видел приложение
        # ещё до того, как мы построим сайдбар и контент.
        try:
            self.configure(fg_color=c("bg"))
            self.update_idletasks()
        except Exception:
            pass
        self._current_tab = None
        self._search_var = tk.StringVar()
        self._search_var.trace_add("write", self._on_search_change)
        self._search_after_id = None
        self._anim_jobs = []
        self._apply_opacity()
        # Apply CTk appearance based on theme
        ctk.set_appearance_mode(_ctk_mode_for_theme(CURRENT_THEME))
        # Применяем выбранный пользователем шрифт интерфейса (фолбэк на default)
        self._apply_ui_font()
        self._build_ui()
        self.bind_all("<<FavoritesChanged>>",
                      lambda _e: self.after(0, self._refresh_virtual_tabs))
        # Hotkeys
        self.bind_all("<Control-comma>",  lambda _e: self._open_settings())
        self.bind_all("<Control-f>",      lambda _e: self._focus_search())
        self.bind_all("<Control-k>",      lambda _e: self._focus_search())
        self.bind_all("<Control-e>",      lambda _e: self._export_current_tab())
        self.bind_all("<F1>",             lambda _e: self._show_about())
        # Откладываем первичный рендер вкладки до показа окна — так
        # пользователь сразу видит каркас, а тяжёлый контент дорисовывается.
        self.after(30, lambda: self._select_tab(list(self._tabs.keys())[0]))

    def _apply_opacity(self):
        try:
            self.attributes("-alpha", float(SETTINGS.get("opacity", 1.0)))
        except Exception:
            pass

    def _apply_ui_font(self):
        """Меняет дефолтные именованные шрифты Tk на выбранный пользователем."""
        try:
            family = SETTINGS.get("ui_font_family", "Segoe UI")
            from tkinter import font as tkfont
            for name in ("TkDefaultFont", "TkTextFont", "TkMenuFont",
                         "TkHeadingFont", "TkCaptionFont", "TkSmallCaptionFont",
                         "TkIconFont", "TkTooltipFont"):
                try:
                    tkfont.nametofont(name).configure(family=family)
                except Exception:
                    pass
        except Exception:
            pass

    # ── UI construction ──────────────────────────

    def _build_ui(self):
        # Сетка:
        #   row 0  — верхняя LED (необязательная)
        #   row 1  — основной ряд: [left LED | sidebar | main | right LED]
        #   row 2  — статус-бар
        #   row 3  — нижняя LED (необязательная)
        # Колонка 2 — растягиваемая (main).
        self.grid_columnconfigure(2, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Resolve effective LED position
        pos = self._effective_led_position()
        thickness = max(4, min(14, int(SETTINGS.get("led_width", 8))))

        self._leds: list[LedStrip] = []

        # Top
        if pos in ("top", "all"):
            top = LedStrip(self, orient="horizontal", thickness=thickness)
            top.grid(row=0, column=0, columnspan=4, sticky="ew")
            self._leds.append(top)

        # Left
        if pos in ("left", "both", "all"):
            left = LedStrip(self, orient="vertical", thickness=thickness)
            left.grid(row=1, column=0, rowspan=2, sticky="ns")
            self._leds.append(left)

        # Right
        if pos in ("right", "both", "all"):
            right = LedStrip(self, orient="vertical", thickness=thickness)
            right.grid(row=1, column=3, rowspan=2, sticky="ns")
            self._leds.append(right)

        # Bottom
        if pos in ("bottom", "all"):
            bot = LedStrip(self, orient="horizontal", thickness=thickness)
            bot.grid(row=3, column=0, columnspan=4, sticky="ew")
            self._leds.append(bot)

        self._build_sidebar()
        self._build_main()
        self._build_statusbar()

    def _effective_led_position(self) -> str:
        """Вычисляет фактическое положение LED с учётом legacy ``led_strips``."""
        # Codex-тема — намеренно минималистичная: LED по умолчанию off
        if CURRENT_THEME == "codex":
            return "off"
        if not SETTINGS.get("led_strips", True):
            return "off"
        return SETTINGS.get("led_position", "both") or "off"

    @staticmethod
    def _decorations_enabled() -> bool:
        """Декоративный backdrop. В Codex-теме всегда отключён."""
        if CURRENT_THEME == "codex":
            return False
        return bool(SETTINGS.get("decorations", True)) and _HAS_PIL

    def _build_sidebar(self):
        sidebar = ctk.CTkFrame(
            self, width=220, fg_color=c("sidebar"), corner_radius=0,
        )
        sidebar.grid(row=1, column=1, sticky="nsew")
        sidebar.grid_propagate(False)
        sidebar.grid_rowconfigure(3, weight=1)

        # Logo
        logo = ctk.CTkLabel(
            sidebar,
            text="🎙 VoxCore",
            font=ctk.CTkFont(family="Consolas", size=16, weight="bold"),
            text_color=c("accent"),
        )
        logo.grid(row=0, column=0, padx=16, pady=(20, 4), sticky="w")

        ver = ctk.CTkLabel(
            sidebar, text=t("app_subtitle"),
            font=ctk.CTkFont(size=10),
            text_color=c("text_muted"),
        )
        ver.grid(row=1, column=0, padx=16, pady=(0, 12), sticky="w")

        # Search — в Codex-теме pill-форма с большим radius
        is_codex = (CURRENT_THEME == "codex")
        search_placeholder = t("search_placeholder")
        if is_codex:
            # Очищаем emoji-иконку, оставляем чистый текст в стиле Codex
            search_placeholder = (
                "Search a section…   ⌘K" if SETTINGS.get("language") == "en"
                else "Поиск раздела…   Ctrl+K" if SETTINGS.get("language") == "ru"
                else "Rechercher une section…   ⌘K"
            )
        search = ctk.CTkEntry(
            sidebar,
            placeholder_text=search_placeholder,
            textvariable=self._search_var,
            fg_color=c("card2"),
            border_color=c("border"),
            text_color=c("text"),
            placeholder_text_color=c("text_muted"),
            font=ctk.CTkFont(size=12),
            height=38 if is_codex else 34,
            corner_radius=18 if is_codex else 8,
        )
        search.grid(row=2, column=0, padx=12, pady=(0, 10), sticky="ew")
        sidebar.grid_columnconfigure(0, weight=1)

        # Nav list
        nav_scroll = ctk.CTkScrollableFrame(
            sidebar, fg_color="transparent",
        )
        nav_scroll.grid(row=3, column=0, sticky="nsew", padx=0, pady=0)
        nav_scroll.grid_columnconfigure(0, weight=1)
        self._nav_scroll = nav_scroll

        # Theme toggle + Settings + About
        bottom = ctk.CTkFrame(sidebar, fg_color="transparent")
        bottom.grid(row=4, column=0, sticky="ew", padx=12, pady=12)

        # Кнопка возврата к выбору языка программирования.
        # Показывает иконку текущего языка для понимания контекста.
        current_pl = SETTINGS.get("prog_lang", "python")
        pl_meta = next((p for p in PROG_LANGUAGES if p["id"] == current_pl), None)
        pl_icon = pl_meta["icon"] if pl_meta else "🌐"
        ctk.CTkButton(
            bottom,
            text=f"{pl_icon}  {t('change_prog_lang')}",
            fg_color=c("card2"),
            hover_color=c("hover"),
            text_color=c("text_dim"),
            font=ctk.CTkFont(size=11),
            height=30, corner_radius=8,
            command=self._open_lang_picker,
        ).pack(fill="x", pady=(0, 6))

        theme_label = t("theme_to_light")  # подпись одинаковая для всех тем

        self._theme_btn = ctk.CTkButton(
            bottom, text=theme_label,
            fg_color=c("card2"),
            hover_color=c("hover"),
            text_color=c("text_dim"),
            font=ctk.CTkFont(size=11),
            height=30, corner_radius=8,
            command=self._toggle_theme,
        )
        self._theme_btn.pack(fill="x", pady=(0, 6))

        row = ctk.CTkFrame(bottom, fg_color="transparent")
        row.pack(fill="x")
        ctk.CTkButton(
            row, text=t("settings"),
            fg_color=c("card2"),
            hover_color=c("hover"),
            text_color=c("text_dim"),
            font=ctk.CTkFont(size=11),
            height=28, corner_radius=8,
            command=self._open_settings,
        ).pack(side="left", fill="x", expand=True, padx=(0, 3))
        ctk.CTkButton(
            row, text=t("about"),
            width=34,
            fg_color=c("card2"),
            hover_color=c("hover"),
            text_color=c("text_dim"),
            font=ctk.CTkFont(size=11),
            height=28, corner_radius=8,
            command=self._show_about,
        ).pack(side="left")

        self._build_nav()

    def _build_nav(self):
        # Clear
        for w in self._nav_scroll.winfo_children():
            w.destroy()

        # Group sections by tab
        self._tabs = {}
        for sec in current_sections():
            tab = sec["tab"]
            if tab not in self._tabs:
                self._tabs[tab] = []
            self._tabs[tab].append(sec)

        # Virtual tabs (resolved at render time)
        VIRTUAL_TABS = [
            t("tab_favorites"),
            t("tab_recent"),
            t("tab_videos"),
            t("tab_quiz"),
        ]
        # сохраним их ключи для последующих сравнений в _resolve_sections
        self._fav_tab_key    = VIRTUAL_TABS[0]
        self._recent_tab_key = VIRTUAL_TABS[1]
        self._videos_tab_key = VIRTUAL_TABS[2]
        self._quiz_tab_key   = VIRTUAL_TABS[3]
        for vt in VIRTUAL_TABS:
            self._tabs.setdefault(vt, [])

        self._nav_buttons = {}
        for tab_name in self._tabs:
            btn = ctk.CTkButton(
                self._nav_scroll,
                text=tab_label(tab_name),
                anchor="w",
                fg_color="transparent",
                hover_color=c("hover"),
                text_color=c("text_dim"),
                font=ctk.CTkFont(size=12),
                height=34,
                corner_radius=8,
                command=lambda tn=tab_name: self._select_tab(tn),
            )
            btn.grid(sticky="ew", padx=6, pady=2)
            self._nav_scroll.grid_columnconfigure(0, weight=1)
            self._nav_buttons[tab_name] = btn

            # Hover: меняем цвет текста на accent, чтобы текст
            # подсвечивался цветом темы. При уходе курсора — возвращаем
            # исходный (или selected, если это активная вкладка).
            def _on_enter(_e=None, b=btn, name=tab_name):
                try:
                    if self._current_tab != name:
                        b.configure(text_color=c("accent"))
                except Exception: pass
            def _on_leave(_e=None, b=btn, name=tab_name):
                try:
                    if self._current_tab != name:
                        b.configure(text_color=c("text_dim"))
                except Exception: pass
            btn.bind("<Enter>", _on_enter, add="+")
            btn.bind("<Leave>", _on_leave, add="+")

    def _build_main(self):
        main = ctk.CTkFrame(self, fg_color=c("bg"), corner_radius=0)
        main.grid(row=1, column=2, sticky="nsew")
        main.grid_rowconfigure(2, weight=1)
        main.grid_columnconfigure(0, weight=1)

        # Декоративная фоновая полоса сверху (если включено)
        if self._decorations_enabled():
            self._main_backdrop = BackdropCanvas(main, height=70)
            self._main_backdrop.grid(row=0, column=0, sticky="ew")
        else:
            self._main_backdrop = None

        # Header bar
        hdr = ctk.CTkFrame(main, height=50, fg_color=c("sidebar"), corner_radius=0)
        hdr.grid(row=1, column=0, sticky="ew")
        hdr.grid_propagate(False)
        hdr.grid_columnconfigure(0, weight=1)

        self._tab_title = ctk.CTkLabel(
            hdr, text="",
            font=ctk.CTkFont(family="Consolas", size=15, weight="bold"),
            text_color=c("text"),
        )
        self._tab_title.grid(row=0, column=0, padx=20, sticky="w")

        self._section_count = ctk.CTkLabel(
            hdr, text="",
            font=ctk.CTkFont(size=11),
            text_color=c("text_muted"),
        )
        self._section_count.grid(row=0, column=1, padx=20, sticky="e")

        # Content area
        self._content_frame = ctk.CTkFrame(main, fg_color="transparent")
        self._content_frame.grid(row=2, column=0, sticky="nsew")
        self._content_frame.grid_rowconfigure(0, weight=1)
        self._content_frame.grid_columnconfigure(0, weight=1)

    def _build_statusbar(self):
        import platform as _pl
        status = ctk.CTkFrame(self, height=26, fg_color=c("sidebar"), corner_radius=0)
        status.grid(row=2, column=1, columnspan=2, sticky="ew")

        pyver = f"Python {sys.version.split()[0]}"
        plat = _pl.system()
        today = datetime.now().strftime("%d.%m.%Y")

        # В Codex-теме слева от текста — зелёный «marker bar» вместо точек.
        if CURRENT_THEME == "codex":
            ctk.CTkLabel(
                status, text="▌",
                font=ctk.CTkFont(size=12, weight="bold"),
                text_color=c("accent"),
            ).pack(side="left", padx=(8, 4))
            info = f"{pyver}  ·  {plat}  ·  ready"
        else:
            info = f"  {pyver}  •  {plat}  •  {today}  •  Tested on 3.10–3.13"

        ctk.CTkLabel(
            status, text=info,
            font=ctk.CTkFont(size=10),
            text_color=c("text_muted"),
        ).pack(side="left", padx=8)

        sections_total = len(current_sections())
        ctk.CTkLabel(
            status, text=t("sections_count", n=sections_total) + "  ",
            font=ctk.CTkFont(size=10),
            text_color=c("text_muted"),
        ).pack(side="right")

    # ── Navigation ───────────────────────────────

    def _select_tab(self, tab_name):
        # Highlight button
        for name, btn in self._nav_buttons.items():
            if name == tab_name:
                btn.configure(
                    fg_color=c("selected"),
                    text_color=c("accent"),
                    font=ctk.CTkFont(size=12, weight="bold"),
                )
            else:
                btn.configure(
                    fg_color="transparent",
                    text_color=c("text_dim"),
                    font=ctk.CTkFont(size=12),
                )

        prev_tab = self._current_tab
        self._current_tab = tab_name
        self._search_var.set("")
        if CURRENT_THEME == "motion_blur" and prev_tab is not None and prev_tab != tab_name:
            self._motion_blur_transition(lambda: self._render_tab(tab_name))
        else:
            self._render_tab(tab_name)

    def _resolve_sections(self, tab_name):
        """Возвращает список секций для обычной или виртуальной вкладки."""
        if tab_name == getattr(self, "_fav_tab_key", t("tab_favorites")):
            favs = SETTINGS.get("favorites", [])
            return [s for s in current_sections() if s["title"] in favs]
        if tab_name == getattr(self, "_recent_tab_key", t("tab_recent")):
            recent = SETTINGS.get("recent", [])
            by_title = {s["title"]: s for s in current_sections()}
            return [by_title[t_] for t_ in recent if t_ in by_title]
        # видео и квиз — собственный рендер, секции не нужны
        if tab_name in (
            getattr(self, "_videos_tab_key", None),
            getattr(self, "_quiz_tab_key", None),
        ):
            return []
        return self._tabs.get(tab_name, [])

    def _render_tab(self, tab_name, sections=None):
        # Cancel pending animation jobs
        for job in self._anim_jobs:
            try: self.after_cancel(job)
            except Exception: pass
        self._anim_jobs.clear()

        # Clear content
        for w in self._content_frame.winfo_children():
            w.destroy()

        # Виртуальные вкладки с собственным UI (видео / квиз)
        if tab_name == getattr(self, "_videos_tab_key", None):
            self._tab_title.configure(text=tab_label(tab_name))
            self._section_count.configure(text="")
            self._render_videos()
            return
        if tab_name == getattr(self, "_quiz_tab_key", None):
            self._tab_title.configure(text=tab_label(tab_name))
            self._section_count.configure(text="")
            self._render_quiz()
            return

        secs = sections if sections is not None else self._resolve_sections(tab_name)
        self._tab_title.configure(text=tab_label(tab_name))
        self._section_count.configure(text=t("sections_count", n=len(secs)))

        # Track recent (only normal section views)
        virtual_keys = (
            getattr(self, "_fav_tab_key", t("tab_favorites")),
            getattr(self, "_recent_tab_key", t("tab_recent")),
            getattr(self, "_videos_tab_key", t("tab_videos")),
            getattr(self, "_quiz_tab_key", t("tab_quiz")),
        )
        if sections is None and tab_name not in virtual_keys:
            recent = list(SETTINGS.get("recent", []))
            for s in secs:
                title_ = s["title"]
                if title_ in recent:
                    recent.remove(title_)
                recent.insert(0, title_)
            SETTINGS["recent"] = recent[:30]
            save_settings(SETTINGS)

        if not secs:
            empty_msg = t("nothing_found")
            if tab_name == getattr(self, "_fav_tab_key", t("tab_favorites")):
                empty_msg = t("fav_empty")
            elif tab_name == getattr(self, "_recent_tab_key", t("tab_recent")):
                empty_msg = t("recent_empty")
            empty = ctk.CTkLabel(
                self._content_frame,
                text=empty_msg,
                font=ctk.CTkFont(size=15),
                text_color=c("text_muted"),
                justify="center",
            )
            empty.pack(expand=True)
            return

        scroll = ScrollableTabContent(
            self._content_frame, sections=secs,
            fg_color="transparent",
        )
        scroll.grid(row=0, column=0, sticky="nsew",
                    padx=(16, 4), pady=(12, 4))

        if CURRENT_THEME == "motion_blur":
            self._motion_blur_appear(scroll)

    # ── Videos tab ───────────────────────────────

    def _render_videos(self):
        wrap = ctk.CTkScrollableFrame(self._content_frame, fg_color="transparent")
        wrap.grid(row=0, column=0, sticky="nsew", padx=(16, 4), pady=(12, 4))

        # Заголовок
        ctk.CTkLabel(
            wrap, text=t("videos_title"),
            font=ctk.CTkFont(family="Consolas", size=18, weight="bold"),
            text_color=c("accent"),
        ).pack(anchor="w", pady=(0, 4))
        ctk.CTkLabel(
            wrap, text=t("videos_subtitle"),
            font=ctk.CTkFont(size=11),
            text_color=c("text_dim"),
        ).pack(anchor="w", pady=(0, 14))

        # Группируем по теме
        by_topic: dict[str, list[dict]] = {}
        for v in current_videos():
            by_topic.setdefault(v["topic"], []).append(v)

        # Порядок групп — по порядку самих вкладок в SECTIONS
        ordered_keys = []
        for raw_tab in self._tabs.keys():
            key = _TAB_KEYS.get(raw_tab)
            if key and key in by_topic and key not in ordered_keys:
                ordered_keys.append(key)
        for key in by_topic:
            if key not in ordered_keys:
                ordered_keys.append(key)

        for topic_key in ordered_keys:
            ctk.CTkLabel(
                wrap, text=t(topic_key),
                font=ctk.CTkFont(family="Consolas", size=14, weight="bold"),
                text_color=c("text"),
            ).pack(anchor="w", pady=(10, 6))

            for v in by_topic[topic_key]:
                self._make_video_card(wrap, v).pack(fill="x", pady=(0, 8))

    def _make_video_card(self, parent, v: dict) -> ctk.CTkFrame:
        card = ctk.CTkFrame(
            parent,
            fg_color=c("card"),
            corner_radius=10,
            border_width=1,
            border_color=c("border"),
        )

        # Левая часть: иконка-плеер
        left = ctk.CTkFrame(card, fg_color="transparent", width=80, height=60)
        left.pack(side="left", padx=12, pady=10)
        left.pack_propagate(False)

        play = ctk.CTkLabel(
            left, text="▶",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=c("accent"),
            fg_color=c("card2"),
            corner_radius=8,
        )
        play.pack(fill="both", expand=True)

        # Центр: текст
        mid = ctk.CTkFrame(card, fg_color="transparent")
        mid.pack(side="left", fill="both", expand=True, padx=(0, 8), pady=10)
        ctk.CTkLabel(
            mid, text=video_title(v),
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color=c("text"), anchor="w", justify="left",
        ).pack(anchor="w", fill="x")

        level_key = {
            "beginner":     "video_level_beginner",
            "intermediate": "video_level_inter",
            "advanced":     "video_level_advanced",
        }.get(v.get("level", "beginner"), "video_level_beginner")
        meta = (
            f"{v.get('channel', '')}  •  "
            f"{t('video_duration')}: {v.get('duration', '?')}  •  "
            f"{t(level_key)}"
        )
        ctk.CTkLabel(
            mid, text=meta,
            font=ctk.CTkFont(size=10),
            text_color=c("text_dim"),
            anchor="w",
        ).pack(anchor="w", fill="x", pady=(2, 0))

        # Правая часть: кнопка открытия
        url = v.get("url", "")
        ctk.CTkButton(
            card, text=t("video_open"),
            fg_color=c("accent"), hover_color=c("accent2"),
            text_color="white",
            font=ctk.CTkFont(size=11, weight="bold"),
            height=30, corner_radius=6,
            command=lambda u=url: self._open_url(u),
        ).pack(side="right", padx=12, pady=10)

        # Hover: рамка карточки и play-иконка засветятся в цвет акцента.
        def _on_enter(_e=None):
            try:
                card.configure(border_color=c("accent"))
                play.configure(fg_color=c("hover"))
            except Exception: pass
        def _on_leave(_e=None):
            try:
                card.configure(border_color=c("border"))
                play.configure(fg_color=c("card2"))
            except Exception: pass
        card.bind("<Enter>", _on_enter, add="+")
        card.bind("<Leave>", _on_leave, add="+")

        return card

    @staticmethod
    def _open_url(url: str):
        try:
            import webbrowser
            webbrowser.open(url)
        except Exception:
            pass

    # ── Quiz tab ─────────────────────────────────

    def _render_quiz(self, level: str | None = None,
                    state: dict | None = None):
        """Рендерит экран квиза.

        ``level`` — один из 'easy' / 'medium' / 'hard'. Если None,
        показываем экран выбора уровня. ``state`` — текущее состояние
        прохождения (вопрос, счёт), если есть.
        """
        for w in self._content_frame.winfo_children():
            w.destroy()

        if level is None:
            self._render_quiz_pick()
            return

        if state is None:
            state = {
                "level":   level,
                "qs":      list(current_quiz().get(level, [])),
                "idx":     0,
                "score":   0,
                "answered": False,
            }
        # если кончились — экран результата
        if state["idx"] >= len(state["qs"]):
            self._render_quiz_result(state)
            return

        wrap = ctk.CTkFrame(self._content_frame, fg_color="transparent")
        wrap.grid(row=0, column=0, sticky="nsew", padx=24, pady=18)

        # Заголовок
        ctk.CTkLabel(
            wrap, text=t("quiz_title"),
            font=ctk.CTkFont(family="Consolas", size=18, weight="bold"),
            text_color=c("accent"),
        ).pack(anchor="w")

        info_row = ctk.CTkFrame(wrap, fg_color="transparent")
        info_row.pack(fill="x", pady=(2, 12))
        ctk.CTkLabel(
            info_row,
            text=t("quiz_q", n=state["idx"] + 1, total=len(state["qs"])),
            font=ctk.CTkFont(size=11),
            text_color=c("text_dim"),
        ).pack(side="left")
        ctk.CTkLabel(
            info_row,
            text=t("quiz_score", score=state["score"], total=len(state["qs"])),
            font=ctk.CTkFont(size=11),
            text_color=c("text_dim"),
        ).pack(side="right")

        # Вопрос
        qd = state["qs"][state["idx"]]
        q_card = ctk.CTkFrame(
            wrap, fg_color=c("card"),
            corner_radius=12,
            border_width=1, border_color=c("border"),
        )
        q_card.pack(fill="x", pady=(0, 14))
        ctk.CTkLabel(
            q_card, text=quiz_text(qd["q"]),
            font=ctk.CTkFont(family="Consolas", size=13),
            text_color=c("text"),
            justify="left",
            wraplength=720,
        ).pack(anchor="w", padx=18, pady=14)

        # Варианты ответов
        opts_frame = ctk.CTkFrame(wrap, fg_color="transparent")
        opts_frame.pack(fill="x")
        state["_buttons"] = []
        for i, opt in enumerate(qd["options"]):
            b = ctk.CTkButton(
                opts_frame, text=f"  {chr(ord('A')+i)}.  {opt}",
                anchor="w",
                fg_color=c("card2"),
                hover_color=c("hover"),
                text_color=c("text"),
                font=ctk.CTkFont(size=12),
                height=44, corner_radius=8,
                command=lambda i=i: self._quiz_pick_option(state, i),
            )
            b.pack(fill="x", pady=4)
            state["_buttons"].append(b)

        # Нижняя панель
        btn_row = ctk.CTkFrame(wrap, fg_color="transparent")
        btn_row.pack(fill="x", pady=(14, 0))
        ctk.CTkButton(
            btn_row, text=t("quiz_back"),
            fg_color=c("card2"), hover_color=c("hover"),
            text_color=c("text_dim"),
            command=lambda: self._render_quiz(),
        ).pack(side="left")

        state["_feedback"] = ctk.CTkLabel(
            btn_row, text="",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=c("text_dim"),
        )
        state["_feedback"].pack(side="left", padx=14)

        state["_next"] = ctk.CTkButton(
            btn_row,
            text=t("quiz_next") if state["idx"] < len(state["qs"]) - 1
            else t("quiz_finish"),
            fg_color=c("accent"), hover_color=c("accent2"),
            text_color="white",
            font=ctk.CTkFont(size=12, weight="bold"),
            command=lambda: self._quiz_next(state),
            state="disabled",
        )
        state["_next"].pack(side="right")

    def _render_quiz_pick(self):
        wrap = ctk.CTkFrame(self._content_frame, fg_color="transparent")
        wrap.grid(row=0, column=0, sticky="nsew", padx=24, pady=24)

        ctk.CTkLabel(
            wrap, text=t("quiz_title"),
            font=ctk.CTkFont(family="Consolas", size=22, weight="bold"),
            text_color=c("accent"),
        ).pack(anchor="w")
        ctk.CTkLabel(
            wrap, text=t("quiz_subtitle"),
            font=ctk.CTkFont(size=12),
            text_color=c("text_dim"),
        ).pack(anchor="w", pady=(2, 18))

        ctk.CTkLabel(
            wrap, text=t("quiz_pick_level"),
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color=c("text"),
        ).pack(anchor="w", pady=(0, 10))

        levels = [
            ("easy",   t("quiz_easy"),   t("quiz_easy_desc"),   c("success")),
            ("medium", t("quiz_medium"), t("quiz_medium_desc"), c("warning")),
            ("hard",   t("quiz_hard"),   t("quiz_hard_desc"),   "#ef4444"),
        ]
        for key, title_, desc, accent in levels:
            self._make_quiz_level_card(wrap, key, title_, desc, accent)\
                .pack(fill="x", pady=6)

    def _make_quiz_level_card(self, parent, level: str, title_: str,
                              desc: str, accent: str) -> ctk.CTkFrame:
        card = ctk.CTkFrame(
            parent,
            fg_color=c("card"),
            corner_radius=12,
            border_width=2,
            border_color=accent,
        )

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="x", padx=18, pady=14)

        ctk.CTkLabel(
            inner, text=title_,
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color=accent, anchor="w",
        ).pack(anchor="w")
        ctk.CTkLabel(
            inner, text=desc,
            font=ctk.CTkFont(size=11),
            text_color=c("text_dim"),
            anchor="w",
        ).pack(anchor="w", pady=(2, 8))

        ctk.CTkButton(
            inner, text="▶",
            width=44, height=32,
            fg_color=accent, hover_color=c("accent2"),
            text_color="white",
            font=ctk.CTkFont(size=14, weight="bold"),
            corner_radius=8,
            command=lambda lvl=level: self._render_quiz(lvl),
        ).pack(anchor="e")
        return card

    def _quiz_pick_option(self, state: dict, idx: int):
        if state.get("answered"):
            return
        state["answered"] = True
        qd = state["qs"][state["idx"]]
        correct = qd["answer"]

        # подсветим кнопки
        for i, btn in enumerate(state["_buttons"]):
            try:
                if i == correct:
                    btn.configure(fg_color=c("success"), text_color="white")
                elif i == idx:
                    btn.configure(fg_color="#ef4444", text_color="white")
                btn.configure(state="disabled")
            except Exception:
                pass

        if idx == correct:
            state["score"] += 1
            state["_feedback"].configure(
                text=t("quiz_correct"), text_color=c("success"))
        else:
            state["_feedback"].configure(
                text=t("quiz_wrong",
                       answer=qd["options"][correct]),
                text_color="#ef4444")

        state["_next"].configure(state="normal")

    def _quiz_next(self, state: dict):
        state["idx"] += 1
        state["answered"] = False
        self._render_quiz(state["level"], state=state)

    def _render_quiz_result(self, state: dict):
        wrap = ctk.CTkFrame(self._content_frame, fg_color="transparent")
        wrap.grid(row=0, column=0, sticky="nsew", padx=24, pady=24)

        ctk.CTkLabel(
            wrap, text=t("quiz_result"),
            font=ctk.CTkFont(family="Consolas", size=22, weight="bold"),
            text_color=c("accent"),
        ).pack(anchor="w", pady=(0, 12))

        total = len(state["qs"])
        score = state["score"]
        pct = score / total if total else 0

        # Большой счёт
        score_card = ctk.CTkFrame(
            wrap, fg_color=c("card"),
            corner_radius=14,
            border_width=1, border_color=c("border"),
        )
        score_card.pack(fill="x", pady=(0, 16))

        ctk.CTkLabel(
            score_card, text=f"{score} / {total}",
            font=ctk.CTkFont(family="Consolas", size=44, weight="bold"),
            text_color=c("accent"),
        ).pack(pady=(20, 4))

        ctk.CTkLabel(
            score_card,
            text=t("quiz_result_msg", score=score, total=total),
            font=ctk.CTkFont(size=13),
            text_color=c("text_dim"),
        ).pack(pady=(0, 6))

        # Оценка
        if pct >= 0.95:
            grade_msg, grade_color = t("quiz_grade_perfect"), c("success")
        elif pct >= 0.7:
            grade_msg, grade_color = t("quiz_grade_great"), c("accent")
        elif pct >= 0.4:
            grade_msg, grade_color = t("quiz_grade_ok"), c("warning")
        else:
            grade_msg, grade_color = t("quiz_grade_low"), "#ef4444"

        ctk.CTkLabel(
            score_card, text=grade_msg,
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=grade_color,
        ).pack(pady=(0, 22))

        # Кнопки
        btn_row = ctk.CTkFrame(wrap, fg_color="transparent")
        btn_row.pack(fill="x")
        ctk.CTkButton(
            btn_row, text=t("quiz_back"),
            fg_color=c("card2"), hover_color=c("hover"),
            text_color=c("text_dim"),
            command=lambda: self._render_quiz(),
        ).pack(side="left")
        ctk.CTkButton(
            btn_row, text=t("quiz_again"),
            fg_color=c("accent"), hover_color=c("accent2"),
            text_color="white",
            font=ctk.CTkFont(size=12, weight="bold"),
            command=lambda lvl=state["level"]: self._render_quiz(lvl),
        ).pack(side="right")

    # ── Motion-blur transition ───────────────────

    def _motion_blur_transition(self, on_done):
        """Короткая «размытая» вспышка перед сменой содержимого."""
        speed = max(0.4, min(2.0, float(SETTINGS.get("anim_speed", 1.0))))
        step_ms = int(28 / speed)

        overlay = tk.Frame(self._content_frame,
                           bg=c("blur1"), bd=0, highlightthickness=0)
        overlay.place(relx=0, rely=0, relwidth=1, relheight=1)
        ghosts = []
        for i, key in enumerate(("blur1", "blur2", "glow")):
            g = tk.Frame(overlay, bg=c(key), bd=0, highlightthickness=0)
            g.place(relx=0.0 + i * 0.04, rely=0.0,
                    relwidth=1.0, relheight=1.0)
            ghosts.append(g)

        steps = 8

        def step(i=0):
            if i >= steps:
                try: overlay.destroy()
                except Exception: pass
                on_done()
                return
            for j, g in enumerate(ghosts):
                offset = (steps - i) * (0.012 + j * 0.008)
                try:
                    g.place_configure(relx=offset, relwidth=1.0 - offset)
                except Exception:
                    pass
            self._anim_jobs.append(self.after(step_ms, lambda: step(i + 1)))

        step()

    def _motion_blur_appear(self, widget):
        """Тонкая светящаяся полоска уезжает влево после смены контента."""
        speed = max(0.4, min(2.0, float(SETTINGS.get("anim_speed", 1.0))))
        step_ms = int(22 / speed)
        steps = 7

        bar = tk.Frame(self._content_frame,
                       bg=c("glow"), bd=0, highlightthickness=0)
        bar.place(relx=0, rely=0, relwidth=0.012, relheight=1.0)

        def step(i=0):
            if i >= steps:
                try: bar.destroy()
                except Exception: pass
                return
            try:
                bar.place_configure(relx=0.012 * (i + 1),
                                    relwidth=max(0.001, 0.012 * (steps - i) / steps))
            except Exception:
                pass
            self._anim_jobs.append(self.after(step_ms, lambda: step(i + 1)))

        step()

    # ── Search ───────────────────────────────────

    def _on_search_change(self, *_):
        """Дебаунс поиска: не пересчитываем после каждой клавиши."""
        if self._search_after_id is not None:
            try: self.after_cancel(self._search_after_id)
            except Exception: pass
        self._search_after_id = self.after(180, self._on_search)

    def _on_search(self, *_):
        self._search_after_id = None
        query = self._search_var.get().lower().strip()
        if not query:
            if self._current_tab:
                self._render_tab(self._current_tab)
            return

        results = []
        for sec in current_sections():
            in_title = query in sec["title"].lower()
            in_tags  = any(query in t.lower() for t in sec.get("tags", []))
            in_desc  = query in sec.get("description", "").lower()
            in_code  = query in sec["code"].lower()
            if in_title or in_tags or in_desc or in_code:
                results.append(sec)

        # Show search results across all tabs
        for w in self._content_frame.winfo_children():
            w.destroy()

        self._tab_title.configure(text=t("search_title", q=query))
        self._section_count.configure(text=t("found_count", n=len(results)))

        if not results:
            ctk.CTkLabel(
                self._content_frame,
                text=t("nothing_found"),
                font=ctk.CTkFont(size=16),
                text_color=c("text_muted"),
            ).pack(expand=True)
            return

        scroll = ScrollableTabContent(
            self._content_frame, sections=results,
            fg_color="transparent",
        )
        scroll.grid(row=0, column=0, sticky="nsew",
                    padx=(16, 4), pady=(12, 4))

    # ── Theme ────────────────────────────────────

    def _toggle_theme(self):
        global CURRENT_THEME
        order = ["dark", "light", "motion_blur",
                 "aqua", "sand", "sunset", "forest", "codex"]
        try:
            idx = order.index(CURRENT_THEME)
        except ValueError:
            idx = 0
        # делегируем общую логику в apply_theme, чтобы корректно
        # пересоздавать StringVar поиска
        self.apply_theme(order[(idx + 1) % len(order)])

    def apply_theme(self, theme_name):
        global CURRENT_THEME
        if theme_name not in COLORS:
            return
        CURRENT_THEME = theme_name
        SETTINGS["theme"] = CURRENT_THEME
        save_settings(SETTINGS)
        ctk.set_appearance_mode(_ctk_mode_for_theme(CURRENT_THEME))
        # Применяем актуальный шрифт интерфейса (если пользователь
        # сменил его в настройках одновременно с темой).
        self._apply_ui_font()

        # Пересоздадим StringVar для поиска, иначе мёртвые CTkEntry
        # из старого UI продолжают слушать её и валятся в TclError.
        try:
            self._search_var = tk.StringVar()
            self._search_var.trace_add("write", self._on_search_change)
        except Exception:
            pass

        for w in self.winfo_children():
            w.destroy()
        self._build_ui()
        if self._tabs:
            self._select_tab(list(self._tabs.keys())[0])

    # ── Helpers / classic features ───────────────

    def _focus_search(self):
        try:
            for w in self.winfo_children():
                if self._focus_first_entry(w):
                    return
        except Exception:
            pass

    def _focus_first_entry(self, widget):
        for ch in widget.winfo_children():
            if isinstance(ch, ctk.CTkEntry):
                ch.focus_set()
                return True
            if self._focus_first_entry(ch):
                return True
        return False

    def _refresh_virtual_tabs(self):
        virtual_keys = (getattr(self, "_fav_tab_key", t("tab_favorites")),
                        getattr(self, "_recent_tab_key", t("tab_recent")))
        if self._current_tab in virtual_keys:
            self._render_tab(self._current_tab)

    def _export_current_tab(self):
        """Экспортирует текущий набор секций в Markdown."""
        if not self._current_tab:
            return
        secs = self._resolve_sections(self._current_tab)
        if not secs:
            messagebox.showinfo(t("export_caption"), t("export_empty"))
            return
        try:
            path = filedialog.asksaveasfilename(
                title=t("export_title"),
                defaultextension=".md",
                initialfile=f"{self._current_tab}.md",
                filetypes=[("Markdown", "*.md"), ("All files", "*.*")],
            )
        except Exception:
            path = None
        if not path:
            return

        lines = [f"# {self._current_tab}\n"]
        for s in secs:
            lines.append(f"## {s['title']}\n")
            if s.get("tags"):
                lines.append(" ".join(f"`#{tg}`" for tg in s["tags"]) + "\n")
            if s.get("description"):
                lines.append(s["description"] + "\n")
            lines.append("```python")
            lines.append(s["code"].rstrip("\n"))
            lines.append("```\n")
        try:
            Path(path).write_text("\n".join(lines), encoding="utf-8")
            messagebox.showinfo(t("export_caption"), t("export_done", path=path))
        except Exception as e:
            messagebox.showerror(t("export_caption"), t("export_failed", err=e))

    def _show_about(self):
        win = ctk.CTkToplevel(self)
        win.title(t("about_title"))
        win.geometry("420x320")
        try:
            win.transient(self)
            ax, ay = self.winfo_rootx(), self.winfo_rooty()
            aw = self.winfo_width()
            ah = self.winfo_height()
            win.geometry(f"420x320+{ax + aw // 2 - 210}+{ay + ah // 2 - 160}")
        except Exception:
            pass
        win.update_idletasks()
        win.deiconify()
        win.lift()
        try:
            win.attributes("-topmost", True)
            win.after(200, lambda: win.attributes("-topmost", False))
        except Exception:
            pass
        win.focus_force()
        try: win.grab_set()
        except Exception: pass
        win.bind("<Escape>", lambda _e: win.destroy())

        frm = ctk.CTkFrame(win, fg_color=c("bg"))
        frm.pack(fill="both", expand=True)

        ctk.CTkLabel(
            frm, text=t("about_app"),
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=c("accent"),
        ).pack(pady=(20, 4))

        ctk.CTkLabel(
            frm, text=t("about_subtitle"),
            font=ctk.CTkFont(size=12),
            text_color=c("text_dim"),
        ).pack()

        info = (
            f"\n{t('about_version')}: 1.2.0\n"
            f"{t('about_python')}: {sys.version.split()[0]}\n"
            f"{t('about_platform')}: {platform.system()}\n"
            f"{t('about_theme')}: {CURRENT_THEME}\n\n"
            f"{t('about_hotkeys')}\n"
            f"{t('hk_settings')}\n"
            f"{t('hk_search')}\n"
            f"{t('hk_export')}\n"
            f"{t('hk_about')}"
        )
        ctk.CTkLabel(
            frm, text=info, justify="left",
            font=ctk.CTkFont(family="Consolas", size=11),
            text_color=c("text"),
        ).pack(padx=24, pady=8, anchor="w")

        ctk.CTkButton(
            frm, text=t("btn_close"), width=120,
            fg_color=c("accent"), hover_color=c("accent2"),
            command=win.destroy,
        ).pack(pady=12)

    def _open_settings(self):
        # Сохраняем ссылку, чтобы окно не было собрано GC
        # и чтобы повторный клик не плодил окна.
        win = getattr(self, "_settings_win", None)
        if win is not None:
            try:
                if win.winfo_exists():
                    win.deiconify()
                    win.lift()
                    win.focus_force()
                    return
            except Exception:
                pass
        self._settings_win = SettingsWindow(self)

    def _open_lang_picker(self):
        """Возвращает на сплеш-экран выбора языка программирования.

        Закрывает текущее главное окно, показывает сплеш заново.
        После выбора создаётся свежий ``App`` с новыми данными.
        """
        # Запускаем сплеш в отложенном режиме, чтобы клик-обработчик
        # успел корректно завершиться до destroy().
        self.after(50, self._restart_via_splash)

    def _restart_via_splash(self):
        try:
            self.destroy()
        except Exception:
            pass
        # Закрываем все ещё живые Tk-окна, чтобы новый сплеш стал root
        try:
            import tkinter as _tk
            for w in list(_tk._default_root.children.values()) \
                    if _tk._default_root else []:
                try: w.destroy()
                except Exception: pass
        except Exception:
            pass

        picked = {"id": None}

        def _on_pick(lid):
            picked["id"] = lid
            SETTINGS["prog_lang"] = lid
            save_settings(SETTINGS)

        splash = LangSplash(on_pick=_on_pick)
        splash.mainloop()

        if picked["id"] is None:
            # Пользователь закрыл сплеш — выходим.
            sys.exit(0)

        new_app = App()
        new_app.mainloop()
        sys.exit(0)


# ── Settings window ──────────────────────────────────────────

class SettingsWindow(ctk.CTkToplevel):
    """Окно настроек приложения."""

    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.title(t("settings_title"))
        self.geometry("620x740")
        self.configure(fg_color=c("bg"))

        # ── Гарантируем, что окно реально показывается поверх главного.
        # На Windows CTkToplevel иногда оказывается за главным окном —
        # сначала позиционируем рядом с ним, потом поднимаем.
        try:
            self.transient(app)
            ax, ay = app.winfo_rootx(), app.winfo_rooty()
            aw = app.winfo_width()
            self.geometry(f"620x740+{ax + max(40, aw - 660)}+{ay + 60}")
        except Exception:
            pass

        # Поднять окно на передний план; на Windows нужны .lift() + focus_force()
        self.update_idletasks()
        self.deiconify()
        self.lift()
        try:
            self.attributes("-topmost", True)
            # снимем topmost через 200мс — иначе окно «прилипнет» поверх всего
            self.after(200, lambda: self._safe_set_topmost(False))
        except Exception:
            pass
        self.focus_force()
        # grab_set после показа, иначе на Windows бывает «невидимое» окно
        try:
            self.grab_set()
        except Exception:
            pass
        # Закрытие по Escape — удобно
        self.bind("<Escape>", lambda _e: self.destroy())

        self._theme_var     = tk.StringVar(value=SETTINGS.get("theme", "dark"))
        self._lang_var      = tk.StringVar(value=SETTINGS.get("language", "ru"))
        # Объединяем legacy флаг led_strips с новым led_position
        if not SETTINGS.get("led_strips", True):
            initial_pos = "off"
        else:
            initial_pos = SETTINGS.get("led_position", "both")
        self._led_pos_var   = tk.StringVar(value=initial_pos)
        self._led_mode_var  = tk.StringVar(value=SETTINGS.get("led_color_mode", "rainbow"))
        self._led_color_var = tk.StringVar(value=SETTINGS.get("led_color", "#00e5ff"))
        self._led_width_var = tk.IntVar(value=int(SETTINGS.get("led_width", 8)))
        self._opacity_var   = tk.DoubleVar(value=float(SETTINGS.get("opacity", 1.0)))
        self._font_var      = tk.IntVar(value=int(SETTINGS.get("code_font_size", 11)))
        self._code_family_var = tk.StringVar(
            value=SETTINGS.get("code_font_family", "Consolas"))
        self._ui_family_var = tk.StringVar(
            value=SETTINGS.get("ui_font_family", "Segoe UI"))
        self._anim_var    = tk.DoubleVar(value=float(SETTINGS.get("anim_speed", 1.0)))
        self._auto_var    = tk.BooleanVar(value=bool(SETTINGS.get("auto_copy", False)))
        self._lineno_var  = tk.BooleanVar(value=bool(SETTINGS.get("show_line_no", False)))
        self._decor_var   = tk.BooleanVar(value=bool(SETTINGS.get("decorations", True)))

        self._build()

    def _safe_set_topmost(self, flag: bool):
        try:
            if self.winfo_exists():
                self.attributes("-topmost", flag)
        except Exception:
            pass

    def _build(self):
        # Современная декоративная полоса сверху окна
        if SETTINGS.get("decorations", True) and _HAS_PIL:
            BackdropCanvas(self, height=70).pack(fill="x", side="top")

        # Заголовок-карточка с эмодзи и подзаголовком
        head_card = ctk.CTkFrame(
            self, fg_color=c("card"),
            corner_radius=16,
            border_width=1, border_color=c("border"),
        )
        head_card.pack(fill="x", padx=14, pady=(10, 0))

        ctk.CTkLabel(
            head_card, text=t("settings_header"),
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=c("accent"),
        ).pack(anchor="w", padx=20, pady=(14, 2))

        ctk.CTkLabel(
            head_card, text=t("settings_subtitle"),
            font=ctk.CTkFont(size=11),
            text_color=c("text_dim"),
        ).pack(anchor="w", padx=20, pady=(0, 14))

        wrap = ctk.CTkScrollableFrame(self, fg_color="transparent")
        wrap.pack(fill="both", expand=True, padx=18, pady=(10, 4))

        # ── Language (фланговые карточки с 3D-флагами) ────
        self._section(wrap, t("section_lang"))
        lang_row = ctk.CTkFrame(wrap, fg_color="transparent")
        lang_row.pack(fill="x", pady=(0, 14))
        self._lang_cards: dict[str, ctk.CTkFrame] = {}
        for value, label in [
            ("ru", t("lang_ru")),
            ("en", t("lang_en")),
            ("fr", t("lang_fr")),
        ]:
            card = self._make_lang_card(lang_row, value, label)
            card.pack(side="left", padx=(0, 10), pady=2)
            self._lang_cards[value] = card
        # подсветим текущий выбор
        self._update_lang_cards()

        # ── Theme ────────────────────────────────
        self._section(wrap, t("section_theme"))
        theme_grid = ctk.CTkFrame(wrap, fg_color="transparent")
        theme_grid.pack(fill="x", pady=(0, 4))
        themes = [
            ("dark",        t("theme_dark")),
            ("light",       t("theme_light")),
            ("motion_blur", t("theme_motion")),
            ("aqua",        t("theme_aqua")),
            ("sand",        t("theme_sand")),
            ("sunset",      t("theme_sunset")),
            ("forest",      t("theme_forest")),
            ("codex",       t("theme_codex")),
        ]
        # 4 в первом ряду, 3 во втором
        for col in range(4):
            theme_grid.grid_columnconfigure(col, weight=1, uniform="theme")
        for i, (value, label) in enumerate(themes):
            row, col = divmod(i, 4)
            ctk.CTkRadioButton(
                theme_grid, text=label, value=value,
                variable=self._theme_var,
                fg_color=c("accent"),
                hover_color=c("accent2"),
                text_color=c("text"),
                font=ctk.CTkFont(size=11),
            ).grid(row=row, column=col, sticky="w",
                   padx=(0, 8), pady=4)

        ctk.CTkLabel(
            wrap, text=t("theme_hint"),
            font=ctk.CTkFont(size=10),
            text_color=c("text_muted"),
        ).pack(anchor="w", pady=(0, 14))

        # ── LED strips ───────────────────────────
        self._section(wrap, t("section_leds"))
        ctk.CTkLabel(
            wrap, text=t("leds_hint"),
            font=ctk.CTkFont(size=10),
            text_color=c("text_muted"),
        ).pack(anchor="w", pady=(0, 6))

        # Position
        ctk.CTkLabel(
            wrap, text=t("leds_position") + ":",
            font=ctk.CTkFont(size=11), text_color=c("text_dim"),
        ).pack(anchor="w", pady=(4, 2))
        positions = [
            ("off",    t("leds_position_off")),
            ("left",   t("leds_position_left")),
            ("right",  t("leds_position_right")),
            ("both",   t("leds_position_both")),
            ("top",    t("leds_position_top")),
            ("bottom", t("leds_position_bottom")),
            ("all",    t("leds_position_all")),
        ]
        ctk.CTkOptionMenu(
            wrap,
            values=[lbl for _, lbl in positions],
            variable=tk.StringVar(value=dict(positions).get(
                self._led_pos_var.get(), positions[3][1])),
            command=lambda lbl: self._led_pos_var.set(
                next(k for k, v in positions if v == lbl)),
            fg_color=c("card2"),
            button_color=c("accent"),
            button_hover_color=c("accent2"),
            text_color=c("text"),
            dropdown_fg_color=c("card2"),
            dropdown_text_color=c("text"),
            dropdown_hover_color=c("hover"),
        ).pack(fill="x", pady=(0, 10))

        # Color mode
        ctk.CTkLabel(
            wrap, text=t("leds_color_mode") + ":",
            font=ctk.CTkFont(size=11), text_color=c("text_dim"),
        ).pack(anchor="w", pady=(2, 2))
        modes = [
            ("rainbow", t("leds_mode_rainbow")),
            ("solid",   t("leds_mode_solid")),
            ("accent",  t("leds_mode_accent")),
            ("2026",    t("leds_mode_2026")),
        ]
        mode_row = ctk.CTkFrame(wrap, fg_color="transparent")
        mode_row.pack(fill="x", pady=(0, 6))
        for value, label in modes:
            ctk.CTkRadioButton(
                mode_row, text=label, value=value,
                variable=self._led_mode_var,
                fg_color=c("accent"),
                hover_color=c("accent2"),
                text_color=c("text"),
                font=ctk.CTkFont(size=11),
            ).pack(side="left", padx=(0, 10), pady=2)

        # Color picker (только для режима solid)
        color_row = ctk.CTkFrame(wrap, fg_color="transparent")
        color_row.pack(fill="x", pady=(2, 10))
        self._color_swatch = tk.Frame(
            color_row, width=24, height=24,
            bg=self._led_color_var.get(),
            highlightthickness=1,
            highlightbackground=c("border"),
        )
        self._color_swatch.pack(side="left", padx=(0, 8))
        ctk.CTkButton(
            color_row, text=t("leds_pick_color"),
            fg_color=c("card2"), hover_color=c("hover"),
            text_color=c("text"),
            font=ctk.CTkFont(size=11),
            height=26, corner_radius=6,
            command=self._pick_led_color,
        ).pack(side="left")

        # Width
        self._led_width_label = ctk.CTkLabel(
            wrap, text=t("leds_width") + f": {self._led_width_var.get()} px",
            font=ctk.CTkFont(size=11), text_color=c("text_dim"),
        )
        self._led_width_label.pack(anchor="w", pady=(2, 0))
        ctk.CTkSlider(
            wrap, from_=4, to=14, number_of_steps=10,
            variable=self._led_width_var,
            command=lambda v: self._led_width_label.configure(
                text=t("leds_width") + f": {int(float(v))} px"),
            fg_color=c("card2"),
            progress_color=c("accent"),
            button_color=c("accent"),
            button_hover_color=c("accent2"),
        ).pack(fill="x", pady=(2, 14))

        # ── Opacity ──────────────────────────────
        self._section(wrap, t("section_opacity"))
        self._opacity_label = ctk.CTkLabel(
            wrap, text=self._fmt_pct(self._opacity_var.get()),
            font=ctk.CTkFont(size=11), text_color=c("text_dim"),
        )
        self._opacity_label.pack(anchor="w")
        ctk.CTkSlider(
            wrap, from_=0.6, to=1.0, number_of_steps=40,
            variable=self._opacity_var,
            command=lambda v: self._opacity_label.configure(text=self._fmt_pct(v)),
            fg_color=c("card2"),
            progress_color=c("accent"),
            button_color=c("accent"),
            button_hover_color=c("accent2"),
        ).pack(fill="x", pady=(2, 14))

        # ── Font size ────────────────────────────
        self._section(wrap, t("section_font"))
        self._font_label = ctk.CTkLabel(
            wrap, text=f"{self._font_var.get()} pt",
            font=ctk.CTkFont(size=11), text_color=c("text_dim"),
        )
        self._font_label.pack(anchor="w")
        ctk.CTkSlider(
            wrap, from_=9, to=18, number_of_steps=9,
            variable=self._font_var,
            command=lambda v: self._font_label.configure(text=f"{int(float(v))} pt"),
            fg_color=c("card2"),
            progress_color=c("accent"),
            button_color=c("accent"),
            button_hover_color=c("accent2"),
        ).pack(fill="x", pady=(2, 14))

        # ── Code font family ─────────────────────
        self._section(wrap, t("section_code_family"))
        ctk.CTkOptionMenu(
            wrap,
            values=CODE_FONTS,
            variable=self._code_family_var,
            fg_color=c("card2"),
            button_color=c("accent"),
            button_hover_color=c("accent2"),
            text_color=c("text"),
            dropdown_fg_color=c("card2"),
            dropdown_text_color=c("text"),
            dropdown_hover_color=c("hover"),
            font=ctk.CTkFont(family=self._code_family_var.get(), size=12),
        ).pack(fill="x", pady=(0, 14))

        # ── UI font family ───────────────────────
        self._section(wrap, t("section_ui_family"))
        ctk.CTkOptionMenu(
            wrap,
            values=UI_FONTS,
            variable=self._ui_family_var,
            fg_color=c("card2"),
            button_color=c("accent"),
            button_hover_color=c("accent2"),
            text_color=c("text"),
            dropdown_fg_color=c("card2"),
            dropdown_text_color=c("text"),
            dropdown_hover_color=c("hover"),
            font=ctk.CTkFont(family=self._ui_family_var.get(), size=12),
        ).pack(fill="x", pady=(0, 14))

        # ── Animation speed ──────────────────────
        self._section(wrap, t("section_anim"))
        self._anim_label = ctk.CTkLabel(
            wrap, text=f"x{self._anim_var.get():.1f}",
            font=ctk.CTkFont(size=11), text_color=c("text_dim"),
        )
        self._anim_label.pack(anchor="w")
        ctk.CTkSlider(
            wrap, from_=0.4, to=2.0, number_of_steps=16,
            variable=self._anim_var,
            command=lambda v: self._anim_label.configure(text=f"x{float(v):.1f}"),
            fg_color=c("card2"),
            progress_color=c("accent"),
            button_color=c("accent"),
            button_hover_color=c("accent2"),
        ).pack(fill="x", pady=(2, 14))

        # ── Behavior ─────────────────────────────
        self._section(wrap, t("section_behavior"))
        ctk.CTkSwitch(
            wrap, text=t("auto_copy"),
            variable=self._auto_var,
            progress_color=c("accent"),
            text_color=c("text"),
            font=ctk.CTkFont(size=12),
        ).pack(anchor="w", pady=4)
        ctk.CTkSwitch(
            wrap, text=t("show_line_no"),
            variable=self._lineno_var,
            progress_color=c("accent"),
            text_color=c("text"),
            font=ctk.CTkFont(size=12),
        ).pack(anchor="w", pady=4)
        ctk.CTkSwitch(
            wrap, text=t("decorations_toggle"),
            variable=self._decor_var,
            progress_color=c("accent"),
            text_color=c("text"),
            font=ctk.CTkFont(size=12),
        ).pack(anchor="w", pady=4)

        # ── Buttons ──────────────────────────────
        btn_row = ctk.CTkFrame(self, fg_color="transparent")
        btn_row.pack(fill="x", padx=18, pady=(0, 14))

        ctk.CTkButton(
            btn_row, text=t("btn_reset"),
            fg_color=c("card2"), hover_color=c("hover"),
            text_color=c("text_dim"),
            command=self._reset,
        ).pack(side="left")

        ctk.CTkButton(
            btn_row, text=t("btn_cancel"),
            fg_color=c("card2"), hover_color=c("hover"),
            text_color=c("text_dim"),
            command=self.destroy,
        ).pack(side="right", padx=(6, 0))

        ctk.CTkButton(
            btn_row, text=t("btn_apply"),
            fg_color=c("accent"), hover_color=c("accent2"),
            text_color="white",
            command=self._apply,
        ).pack(side="right")

    @staticmethod
    def _fmt_pct(v):
        return f"{int(round(float(v) * 100))} %"

    def _section(self, parent, title):
        # Современный заголовок секции: тонкая «капсула» с цветной полосой слева
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", pady=(8, 4))

        # Цветной маркер
        marker = ctk.CTkFrame(
            row, fg_color=c("accent"),
            width=4, height=18, corner_radius=2,
        )
        marker.pack(side="left", padx=(2, 10))

        ctk.CTkLabel(
            row, text=title,
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color=c("text"),
            anchor="w",
        ).pack(side="left", fill="x", expand=True)

    def _make_lang_card(self, parent, value: str, label: str) -> ctk.CTkFrame:
        """Кликабельная карточка языка: 3D-флаг + название."""
        is_selected = (self._lang_var.get() == value)
        card = ctk.CTkFrame(
            parent,
            fg_color=c("selected") if is_selected else c("card2"),
            corner_radius=10,
            border_width=2 if is_selected else 1,
            border_color=c("accent") if is_selected else c("border"),
            width=110, height=72,
        )
        card.pack_propagate(False)

        flag = FlagIcon(card, country=value, width=44, height=28)
        flag.pack(pady=(10, 4))

        lbl = ctk.CTkLabel(
            card, text=label,
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color=c("text"),
        )
        lbl.pack()

        # Делаем всю карточку кликабельной
        def on_click(_e=None, v=value):
            self._lang_var.set(v)
            self._update_lang_cards()

        for w in (card, flag, lbl):
            w.bind("<Button-1>", on_click)
            try: w.configure(cursor="hand2")
            except Exception: pass

        return card

    def _update_lang_cards(self):
        """Подсвечивает активную карточку, гасит остальные."""
        current = self._lang_var.get()
        for v, card in getattr(self, "_lang_cards", {}).items():
            try:
                if v == current:
                    card.configure(
                        fg_color=c("selected"),
                        border_color=c("accent"),
                        border_width=2,
                    )
                else:
                    card.configure(
                        fg_color=c("card2"),
                        border_color=c("border"),
                        border_width=1,
                    )
            except Exception:
                pass

    def _pick_led_color(self):
        from tkinter import colorchooser
        try:
            initial = self._led_color_var.get() or "#00e5ff"
            color = colorchooser.askcolor(
                color=initial, title=t("leds_pick_color"), parent=self,
            )
        except Exception:
            color = (None, None)
        # askcolor возвращает ((r,g,b), "#rrggbb") либо (None, None)
        hex_color = color[1] if color and color[1] else None
        if hex_color:
            self._led_color_var.set(hex_color)
            try:
                self._color_swatch.configure(bg=hex_color)
            except Exception:
                pass
            # Если текущий режим не "solid" — переключим на него,
            # иначе пользователь не увидит результат
            if self._led_mode_var.get() != "solid":
                self._led_mode_var.set("solid")

    def _reset(self):
        self._theme_var.set(DEFAULT_SETTINGS["theme"])
        self._lang_var.set(DEFAULT_SETTINGS["language"])
        self._led_pos_var.set(DEFAULT_SETTINGS["led_position"])
        self._led_mode_var.set(DEFAULT_SETTINGS["led_color_mode"])
        self._led_color_var.set(DEFAULT_SETTINGS["led_color"])
        self._led_width_var.set(DEFAULT_SETTINGS["led_width"])
        self._opacity_var.set(DEFAULT_SETTINGS["opacity"])
        self._font_var.set(DEFAULT_SETTINGS["code_font_size"])
        self._code_family_var.set(DEFAULT_SETTINGS["code_font_family"])
        self._ui_family_var.set(DEFAULT_SETTINGS["ui_font_family"])
        self._anim_var.set(DEFAULT_SETTINGS["anim_speed"])
        self._auto_var.set(DEFAULT_SETTINGS["auto_copy"])
        self._lineno_var.set(DEFAULT_SETTINGS["show_line_no"])
        self._decor_var.set(DEFAULT_SETTINGS["decorations"])
        try:
            self._color_swatch.configure(bg=self._led_color_var.get())
            self._led_width_label.configure(
                text=t("leds_width") + f": {self._led_width_var.get()} px")
        except Exception:
            pass
        self._opacity_label.configure(text=self._fmt_pct(self._opacity_var.get()))
        self._font_label.configure(text=f"{self._font_var.get()} pt")
        self._anim_label.configure(text=f"x{self._anim_var.get():.1f}")

    def _apply(self):
        new_theme = self._theme_var.get()
        led_pos   = self._led_pos_var.get()

        SETTINGS["language"]       = self._lang_var.get()
        SETTINGS["led_position"]   = led_pos
        SETTINGS["led_strips"]     = (led_pos != "off")  # legacy совместимость
        SETTINGS["led_color_mode"] = self._led_mode_var.get()
        SETTINGS["led_color"]      = self._led_color_var.get()
        SETTINGS["led_width"]      = int(self._led_width_var.get())
        SETTINGS["opacity"]        = round(float(self._opacity_var.get()), 2)
        SETTINGS["code_font_size"] = int(self._font_var.get())
        SETTINGS["code_font_family"] = self._code_family_var.get() or "Consolas"
        SETTINGS["ui_font_family"]   = self._ui_family_var.get()   or "Segoe UI"
        SETTINGS["anim_speed"]     = round(float(self._anim_var.get()), 2)
        SETTINGS["auto_copy"]      = bool(self._auto_var.get())
        SETTINGS["show_line_no"]   = bool(self._lineno_var.get())
        SETTINGS["decorations"]    = bool(self._decor_var.get())
        save_settings(SETTINGS)

        try:
            self.app.attributes("-alpha", SETTINGS["opacity"])
        except Exception:
            pass

        self.destroy()
        # apply_theme полностью пересобирает UI — это применит и язык,
        # и LED, и шрифт; названия вкладок тоже обновятся.
        self.app.apply_theme(new_theme)


# ── Entry point ──────────────────────────────────────────────
# (запуск приложения перенесён в самый конец файла, после всех
#  определений SECTION_OVERRIDES["en"], чтобы они успели зарегистрироваться)


SECTION_OVERRIDES["en"]["Conditions (if / elif / else / match)"] = {
    "description": (
        "Branching lets you run different code based on conditions. "
        "match-case (Python 3.10+) provides structural pattern matching."
    ),
    "code": '''\
# ── if / elif / else ──────────────────────────
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Grade: {grade}")     # B

# ── Ternary expression ────────────────────────
age = 20
status = "adult" if age >= 18 else "minor"

# ── Nested conditions ─────────────────────────
x, y = 5, 10
if x > 0:
    if y > 0:
        print("Both positive")

# ── Checking None / falsy ─────────────────────
value = None
if value is None:
    print("Value not set")

items = []
if not items:
    print("List is empty")

# ── match-case (Python 3.10+) ─────────────────
command = "quit"

match command:
    case "quit" | "exit":
        print("Bye")
    case "help":
        print("Help")
    case str(cmd) if cmd.startswith("/"):
        print(f"Command: {cmd}")
    case _:
        print("Unknown")

# ── Pattern-matching structures ───────────────
point = (1, 0)

match point:
    case (0, 0):
        print("Origin")
    case (x, 0):
        print(f"On X axis: {x}")
    case (0, y):
        print(f"On Y axis: {y}")
    case (x, y):
        print(f"Point ({x}, {y})")
''',
}

SECTION_OVERRIDES["en"]["Loops (for / while / comprehensions)"] = {
    "description": (
        "for loops iterate over iterables. while loops run while a "
        "condition is truthy. List/dict/set comprehensions are a concise "
        "way to build collections."
    ),
    "code": '''\
# ── for ───────────────────────────────────────
for i in range(5):           # 0 1 2 3 4
    print(i, end=" ")

for i in range(2, 10, 2):   # 2 4 6 8
    print(i, end=" ")

# ── Iterating collections ─────────────────────
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# enumerate — index + value
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")

# zip — parallel iteration
names  = ["Alice", "Bob"]
scores = [95, 87]
for name, score in zip(names, scores):
    print(f"{name}: {score}")

# ── while ─────────────────────────────────────
count = 0
while count < 5:
    count += 1
print(f"count = {count}")

# ── break / continue / else ───────────────────
for n in range(10):
    if n == 3:
        continue        # skip iteration
    if n == 7:
        break           # exit loop
else:
    print("Loop finished normally")  # not reached (break)

# ── List comprehension ────────────────────────
squares = [x**2 for x in range(10)]
evens   = [x for x in range(20) if x % 2 == 0]
flat    = [x for row in [[1,2],[3,4]] for x in row]  # → [1,2,3,4]

# ── Dict comprehension ────────────────────────
word_len = {word: len(word) for word in ["hi", "hello", "hey"]}

# ── Set comprehension ─────────────────────────
unique_mod = {x % 5 for x in range(20)}

# ── Generator expression ──────────────────────
total = sum(x**2 for x in range(100))   # lazy evaluation
''',
}

SECTION_OVERRIDES["en"]["Functions & Lambda"] = {
    "description": (
        "Functions are the main way to split code into reusable pieces. "
        "lambda creates an anonymous one-line function."
    ),
    "code": '''\
# ── Basic function ────────────────────────────
def greet(name):
    """Greets the user."""
    return f"Hello, {name}!"

print(greet("Alice"))

# ── Default arguments ─────────────────────────
def power(base, exp=2):
    return base ** exp

print(power(3))       # 9
print(power(2, 10))   # 1024

# ── Keyword arguments ─────────────────────────
def rect_area(width, height):
    return width * height

print(rect_area(height=5, width=3))  # order doesn't matter

# ── Type annotations ──────────────────────────
def add(a: int, b: int) -> int:
    return a + b

# ── Multiple return values ────────────────────
def min_max(lst):
    return min(lst), max(lst)

lo, hi = min_max([3, 1, 4, 1, 5])

# ── lambda ────────────────────────────────────
square = lambda x: x ** 2
print(square(5))       # 25

# Often used with sorted/map/filter
nums = [3, 1, 4, 1, 5]
print(sorted(nums, key=lambda x: -x))   # descending

pairs = [(1, "b"), (3, "a"), (2, "c")]
print(sorted(pairs, key=lambda p: p[1]))  # by 2nd item

# ── Functions as objects ──────────────────────
def apply(func, value):
    return func(value)

print(apply(str.upper, "hello"))   # HELLO
print(apply(lambda x: x*2, 21))   # 42
''',
}

SECTION_OVERRIDES["en"]["*args & **kwargs"] = {
    "description": (
        "*args collects positional arguments into a tuple. **kwargs "
        "collects keyword arguments into a dict. Both let you write "
        "functions that accept a variable number of parameters."
    ),
    "code": '''\
# ── *args ─────────────────────────────────────
def total(*args):
    """Accepts any number of numbers."""
    return sum(args)

print(total(1, 2, 3))       # 6
print(total(10, 20))        # 30

# ── **kwargs ──────────────────────────────────
def show_info(**kwargs):
    for key, val in kwargs.items():
        print(f"  {key}: {val}")

show_info(name="Alice", age=30, city="Paris")

# ── Combination ───────────────────────────────
def mixed(pos, *args, keyword=None, **kwargs):
    print(f"pos={pos}, args={args}, keyword={keyword}, kwargs={kwargs}")

mixed(1, 2, 3, keyword="hi", extra=True)
# pos=1, args=(2, 3), keyword=hi, kwargs={'extra': True}

# ── Unpacking on call ─────────────────────────
def add(a, b, c):
    return a + b + c

nums = [1, 2, 3]
print(add(*nums))           # 6

opts = {"a": 10, "b": 20, "c": 30}
print(add(**opts))          # 60

# ── Forwarding *args ──────────────────────────
def wrapper(*args, **kwargs):
    print("Before call")
    result = add(*args, **kwargs)
    print("After call")
    return result

# ── Positional-only and keyword-only (PEP 570)
def strict(pos_only, /, normal, *, kw_only):
    return pos_only + normal + kw_only

# strict(1, 2, kw_only=3)  →  6
''',
}

SECTION_OVERRIDES["en"]["Decorators"] = {
    "description": (
        "A decorator is a function that takes a function and returns a "
        "new one. It lets you add behavior without modifying the original."
    ),
    "code": '''\
from functools import wraps
import time

# ── Simple decorator ──────────────────────────
def my_decorator(func):
    @wraps(func)           # keeps __name__ and __doc__
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        print("Done")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    """Says hello."""
    print(f"Hello, {name}!")

say_hello("Bob")

# ── Decorator with parameters ─────────────────
def repeat(n):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(n):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def wave():
    print("👋")

wave()   # prints 👋 three times

# ── Execution timer ───────────────────────────
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timer
def slow_sum(n):
    return sum(range(n))

slow_sum(1_000_000)

# ── Stacked decorators ────────────────────────
@timer
@repeat(2)
def greet(name):
    print(f"Hi, {name}")

# greet("Alice")  # repeats 2 times and shows total time

# ── Class decorator ───────────────────────────
def singleton(cls):
    instances = {}
    @wraps(cls)
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance

@singleton
class Config:
    pass
''',
}

SECTION_OVERRIDES["en"]["Scope (LEGB)"] = {
    "description": (
        "Python looks up names with the LEGB rule: "
        "Local → Enclosing → Global → Built-in. "
        "Closures let an inner function remember its enclosing scope."
    ),
    "code": '''\
# ── LEGB Rule ─────────────────────────────────
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)    # local

    inner()
    print(x)        # enclosing

outer()
print(x)            # global

# ── global ────────────────────────────────────
counter = 0

def increment():
    global counter
    counter += 1

increment()
increment()
print(counter)      # 2

# ── nonlocal ──────────────────────────────────
def make_counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

c = make_counter()
print(c())   # 1
print(c())   # 2
print(c())   # 3

# ── Closure ───────────────────────────────────
def multiplier(factor):
    def multiply(x):
        return x * factor    # factor from enclosing
    return multiply

double = multiplier(2)
triple = multiplier(3)

print(double(5))    # 10
print(triple(5))    # 15
print(double.__closure__[0].cell_contents)  # 2

# ── Built-in scope ────────────────────────────
# len, print, range etc. are built-in names.
# You CAN shadow them (but please don't!):
# len = lambda x: "oops"  ← bad practice
''',
}


SECTION_OVERRIDES["en"]["List"] = {
    "description": (
        "list — an ordered, mutable sequence. Supports indexing, "
        "slicing and add/remove operations."
    ),
    "code": '''\
# ── Creation ──────────────────────────────────
nums   = [1, 2, 3, 4, 5]
mixed  = [1, "two", 3.0, True]
nested = [[1, 2], [3, 4]]
empty  = []

# ── Indexing and slicing ──────────────────────
print(nums[0])      # 1
print(nums[-1])     # 5
print(nums[1:3])    # [2, 3]
print(nums[::2])    # [1, 3, 5]   (every second)
print(nums[::-1])   # [5, 4, 3, 2, 1]   (reversed)

# ── Mutation ──────────────────────────────────
nums.append(6)          # [1, 2, 3, 4, 5, 6]
nums.insert(0, 0)       # [0, 1, 2, ...]
nums.extend([7, 8])     # add several
nums[1] = 99            # set by index

# ── Removal ───────────────────────────────────
nums.pop()              # remove last
nums.pop(0)             # remove by index
nums.remove(99)         # remove first occurrence
del nums[2]             # delete by index

# ── Search / membership ───────────────────────
print(3 in nums)
print(nums.index(3))    # position
print(nums.count(1))    # number of occurrences

# ── Sorting ───────────────────────────────────
nums.sort()                          # in place
nums.sort(reverse=True)
s = sorted(nums)                     # new list
s = sorted(nums, key=lambda x: -x)  # by key

# ── Concatenation / copying ───────────────────
a = [1, 2]
b = [3, 4]
c = a + b                # [1, 2, 3, 4]
rep = a * 3              # [1, 2, 1, 2, 1, 2]
copy = a.copy()          # shallow copy
copy = a[:]              # same thing

# ── Useful functions ──────────────────────────
print(len(nums))
print(sum(nums))
print(min(nums), max(nums))
print(list(reversed(nums)))
print(list(enumerate(nums)))
''',
}

SECTION_OVERRIDES["en"]["Tuple"] = {
    "description": (
        "tuple — an immutable, ordered sequence. Useful for fixed records, "
        "unpacking and as dict keys."
    ),
    "code": '''\
# ── Creation ──────────────────────────────────
point  = (3, 4)
single = (42,)          # NOTE: trailing comma is required!
empty  = ()
coords = 1, 2, 3        # parens optional

# ── Unpacking ─────────────────────────────────
x, y = point
a, b, c = coords
first, *rest = (1, 2, 3, 4)   # rest = [2, 3, 4]

# ── Variable swap ─────────────────────────────
x, y = y, x             # no temp variable needed

# ── Methods ───────────────────────────────────
tu = (1, 2, 2, 3)
print(tu.count(2))      # 2
print(tu.index(3))      # 3
print(len(tu))          # 4

# ── namedtuple ────────────────────────────────
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y)         # 3 4
print(p[0])             # 3   (still works as a tuple)

# Typed namedtuple (Python 3.6+)
from typing import NamedTuple

class Color(NamedTuple):
    red:   int
    green: int
    blue:  int
    alpha: float = 1.0

red = Color(255, 0, 0)
print(red)              # Color(red=255, green=0, blue=0, alpha=1.0)

# ── Why a tuple instead of a list? ────────────
# 1. Immutability — protects data
# 2. Faster than list for reads
# 3. Can be a dict key:
locations = {(0, 0): "origin", (1, 0): "east"}
''',
}

SECTION_OVERRIDES["en"]["Set"] = {
    "description": (
        "set — an unordered collection of unique elements. Union, "
        "intersection and difference are O(1)–O(n)."
    ),
    "code": '''\
# ── Creation ──────────────────────────────────
s = {1, 2, 3}
s = set([1, 2, 2, 3])   # {1, 2, 3} — duplicates removed
empty = set()           # not {} — that's a dict!

# ── Adding / removing ─────────────────────────
s.add(4)
s.update([5, 6])        # add several
s.remove(1)             # KeyError if missing
s.discard(99)           # no error if missing
popped = s.pop()        # arbitrary element

# ── Membership — O(1) ─────────────────────────
print(3 in s)           # True

# ── Set operations ────────────────────────────
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)            # {1,2,3,4,5,6}  union
print(a & b)            # {3,4}          intersection
print(a - b)            # {1,2}          difference
print(a ^ b)            # {1,2,5,6}      symmetric difference

# Subset checks
print({1,2} <= {1,2,3})  # True (subset)
print({1,2} <  {1,2,3})  # True (strict subset)

# ── frozenset — immutable set ─────────────────
fs = frozenset([1, 2, 3])
# fs.add(4)  → AttributeError
# Can be used as a dict key

# ── Practical example ─────────────────────────
words = ["apple", "banana", "apple", "cherry", "banana"]
unique = set(words)                     # remove duplicates
common = set("abcde") & set("cdefg")   # {'c', 'd', 'e'}
''',
}

SECTION_OVERRIDES["en"]["Dictionary"] = {
    "description": (
        "dict — a hash table of key/value pairs. Since Python 3.7 "
        "preserves insertion order. Lookup by key is O(1)."
    ),
    "code": '''\
# ── Creation ──────────────────────────────────
person = {"name": "Alice", "age": 30, "city": "Paris"}
empty  = {}
d = dict(name="Bob", age=25)
d = dict.fromkeys(["a","b","c"], 0)     # {"a":0,"b":0,"c":0}

# ── Access ────────────────────────────────────
print(person["name"])            # Alice  (KeyError if missing)
print(person.get("age"))         # 30
print(person.get("phone", "N/A"))# N/A — fallback value

# ── Mutation ──────────────────────────────────
person["age"] = 31               # update
person["email"] = "a@x.com"      # add
person.update({"age": 32, "lang": "en"})
person.setdefault("city", "NYC") # set only if missing

# ── Removal ───────────────────────────────────
del person["email"]
age = person.pop("age")          # return and remove
last = person.popitem()          # last pair (Python 3.7+)
person.clear()                   # remove all

# ── Iteration ─────────────────────────────────
d = {"a": 1, "b": 2, "c": 3}
for key in d:                    # iterate keys
    print(key)
for key, val in d.items():       # key + value
    print(f"{key}: {val}")
for val in d.values():           # values only
    print(val)

# ── Dict comprehension ────────────────────────
squares = {x: x**2 for x in range(6)}
filtered = {k: v for k, v in d.items() if v > 1}

# ── Merge dicts (Python 3.9+) ─────────────────
a = {"x": 1, "y": 2}
b = {"y": 99, "z": 3}
merged = a | b          # {"x":1, "y":99, "z":3}
a |= b                  # in-place update

# ── Nested dicts ──────────────────────────────
users = {
    "alice": {"age": 30, "role": "admin"},
    "bob":   {"age": 25, "role": "user"},
}
print(users["alice"]["role"])    # admin
''',
}

SECTION_OVERRIDES["en"]["Collections (deque, Counter, defaultdict…)"] = {
    "description": (
        "The collections module provides specialized containers for "
        "specific tasks: queues, counting, dicts with defaults, etc."
    ),
    "code": '''\
from collections import (
    deque, Counter, defaultdict,
    OrderedDict, ChainMap, namedtuple
)

# ── deque — double-ended queue ────────────────
dq = deque([1, 2, 3])
dq.appendleft(0)    # [0, 1, 2, 3]
dq.append(4)        # [0, 1, 2, 3, 4]
dq.popleft()        # 0  O(1)!
dq.rotate(2)        # rotate right by 2

# Fixed length (ring buffer)
last5 = deque(maxlen=5)
for i in range(10):
    last5.append(i)
print(last5)         # deque([5, 6, 7, 8, 9])

# ── Counter ───────────────────────────────────
text = "abracadabra"
cnt = Counter(text)
print(cnt)           # Counter({'a': 5, 'b': 2, ...})
print(cnt.most_common(3))    # top-3

words = "one two three one two one".split()
wc = Counter(words)
print(wc["one"])     # 3

# Counter arithmetic
c1 = Counter(a=3, b=1)
c2 = Counter(a=1, b=2)
print(c1 + c2)       # Counter({'a': 4, 'b': 3})
print(c1 - c2)       # Counter({'a': 2})

# ── defaultdict ───────────────────────────────
dd = defaultdict(list)
for char in "hello world":
    dd[char].append(1)      # no KeyError!

dd_int = defaultdict(int)
for word in "the cat sat on the mat".split():
    dd_int[word] += 1

# ── OrderedDict (since 3.7 dict is ordered) ──
od = OrderedDict([("a", 1), ("b", 2)])
od.move_to_end("a")              # to end
od.move_to_end("b", last=False)  # to start

# ── ChainMap ──────────────────────────────────
defaults = {"theme": "dark", "lang": "en"}
user_cfg  = {"lang": "en"}
cfg = ChainMap(user_cfg, defaults)
print(cfg["theme"])  # dark (from defaults)
print(cfg["lang"])   # en   (from user_cfg)
''',
}


SECTION_OVERRIDES["en"]["Classes & Objects"] = {
    "description": (
        "A class is a blueprint for objects. __init__ is the constructor, "
        "self refers to the instance. Methods are functions defined "
        "inside the class."
    ),
    "code": '''\
class Animal:
    # Class attribute (shared by all instances)
    kingdom = "Animalia"

    def __init__(self, name: str, sound: str):
        # Instance attributes
        self.name  = name
        self.sound = sound
        self._age  = 0          # "private" attribute

    def speak(self) -> str:
        return f"{self.name} says {self.sound}!"

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

    @classmethod
    def from_dict(cls, data: dict):
        """Alternative constructor."""
        return cls(data["name"], data["sound"])

    @staticmethod
    def is_alive():
        """Doesn't depend on the instance."""
        return True

    def __repr__(self):
        return f"Animal(name={self.name!r}, sound={self.sound!r})"


# ── Usage ─────────────────────────────────────
dog = Animal("Rex", "Woof")
print(dog.speak())        # Rex says Woof!
dog.age = 5
print(dog.age)            # 5

cat = Animal.from_dict({"name": "Kitty", "sound": "Meow"})
print(Animal.kingdom)     # Animalia
print(Animal.is_alive())  # True
print(repr(dog))
''',
}

SECTION_OVERRIDES["en"]["Inheritance, Polymorphism, Encapsulation"] = {
    "description": (
        "Inheritance reuses code through class hierarchies. Polymorphism "
        "exposes the same interface for different types. Encapsulation "
        "hides implementation details."
    ),
    "code": '''\
from abc import ABC, abstractmethod

# ── Abstract base class ───────────────────────
class Shape(ABC):
    def __init__(self, color="black"):
        self.color = color

    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def perimeter(self) -> float: ...

    def describe(self):
        return (f"{self.__class__.__name__}: "
                f"area={self.area():.2f}, "
                f"perimeter={self.perimeter():.2f}")


# ── Concrete classes ──────────────────────────
import math

class Circle(Shape):
    def __init__(self, radius, color="red"):
        super().__init__(color)
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, w, h, color="blue"):
        super().__init__(color)
        self.w, self.h = w, h

    def area(self):
        return self.w * self.h

    def perimeter(self):
        return 2 * (self.w + self.h)


# ── Polymorphism ──────────────────────────────
shapes = [Circle(5), Rectangle(4, 6), Circle(3)]
for s in shapes:
    print(s.describe())    # different objects, same interface

# ── Hierarchy checks ──────────────────────────
print(isinstance(Circle(1), Shape))     # True
print(issubclass(Circle, Shape))        # True

# ── Multiple inheritance ──────────────────────
class Flyable:
    def fly(self):
        return "I can fly!"

class Duck(Animal if False else object, Flyable):
    def quack(self):
        return "Quack!"

# MRO (Method Resolution Order)
print(Duck.__mro__)

# ── Encapsulation: name mangling ──────────────
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance    # name-mangling: _BankAccount__balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

acc = BankAccount(100)
# print(acc.__balance)  → AttributeError
print(acc.get_balance())   # 100
''',
}

SECTION_OVERRIDES["en"]["Dunder Methods"] = {
    "description": (
        "Dunder (double-underscore) methods let you override the "
        "behavior of operators and built-ins for your own classes."
    ),
    "code": '''\
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    # String representation
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __str__(self):
        return f"({self.x}, {self.y})"

    # Arithmetic
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):    # scalar * vector
        return self.__mul__(scalar)

    # Comparison
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __lt__(self, other):
        return abs(self) < abs(other)

    # Length (vector magnitude)
    def __abs__(self):
        return (self.x**2 + self.y**2) ** 0.5

    def __len__(self):
        return 2    # number of components

    # Iteration
    def __iter__(self):
        yield self.x
        yield self.y

    # Hash (needed to use in set/dict)
    def __hash__(self):
        return hash((self.x, self.y))

    # Context manager
    def __enter__(self):
        print(f"Entering {self}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Leaving")
        return False  # don't suppress exceptions


v1 = Vector(1, 2)
v2 = Vector(3, 4)

print(v1 + v2)        # (4, 6)
print(v1 * 3)         # (3, 6)
print(3 * v1)         # (3, 6)
print(abs(v2))        # 5.0
print(list(v1))       # [1, 2]
print(v1 == Vector(1, 2))  # True

with v1 as v:
    print(f"Working with {v}")
''',
}

SECTION_OVERRIDES["en"]["Dataclasses"] = {
    "description": (
        "@dataclass auto-generates __init__, __repr__, __eq__ and other "
        "methods. Perfect for plain data-holder classes. Available since "
        "Python 3.7."
    ),
    "code": '''\
from dataclasses import dataclass, field, KW_ONLY
from typing import ClassVar

@dataclass
class Point:
    x: float
    y: float
    z: float = 0.0      # default value

    def distance(self) -> float:
        return (self.x**2 + self.y**2 + self.z**2) ** 0.5


p = Point(1.0, 2.0)
print(p)                    # Point(x=1.0, y=2.0, z=0.0)
print(p.distance())

# ── order=True — adds <, <=, >, >= ────────────
@dataclass(order=True)
class Version:
    major: int
    minor: int
    patch: int = 0

v1 = Version(1, 2, 3)
v2 = Version(2, 0)
print(v1 < v2)              # True

# ── frozen=True — immutable (hashable) ────────
@dataclass(frozen=True)
class Color:
    r: int
    g: int
    b: int

red = Color(255, 0, 0)
# red.r = 0  → FrozenInstanceError
colors = {red, Color(0, 255, 0)}   # works in a set

# ── field() — fine tuning ─────────────────────
@dataclass
class Config:
    name: str
    tags: list  = field(default_factory=list)   # mutable default
    _id:  int   = field(default=0, repr=False)  # hide from repr
    MAX: ClassVar[int] = 100                     # class attribute

    def __post_init__(self):
        self.name = self.name.strip()            # post-init processing


cfg = Config("  myapp  ", tags=["prod", "v2"])
print(cfg)   # Config(name='myapp', tags=['prod', 'v2'])

# ── slots=True (Python 3.10+) — faster, leaner
@dataclass(slots=True)
class Pixel:
    x: int
    y: int
    color: str = "black"
''',
}

SECTION_OVERRIDES["en"]["File I/O"] = {
    "description": (
        "Working with files via the built-in open() function. "
        "The with-statement guarantees the file is closed."
    ),
    "code": '''\
# ── Writing ───────────────────────────────────
with open("example.txt", "w", encoding="utf-8") as f:
    f.write("First line\\n")
    f.write("Second line\\n")
    f.writelines(["Third\\n", "Fourth\\n"])

# ── Reading the whole file ────────────────────
with open("example.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

# ── Reading line by line ──────────────────────
with open("example.txt") as f:
    for line in f:
        print(line.strip())

# ── readlines() ───────────────────────────────
with open("example.txt") as f:
    lines = f.readlines()    # list of strings

# ── Appending ─────────────────────────────────
with open("example.txt", "a") as f:
    f.write("Fifth line\\n")

# ── Binary mode ───────────────────────────────
with open("image.png", "rb") as f:
    data = f.read()          # bytes

# ── File position ─────────────────────────────
with open("example.txt") as f:
    f.seek(10)               # jump to byte 10
    chunk = f.read(20)       # read 20 bytes
    pos = f.tell()           # current position

# ── Open modes ────────────────────────────────
# "r"   — read (default)
# "w"   — write (create / overwrite)
# "a"   — append at the end
# "x"   — create new (error if exists)
# "rb"  — binary read
# "r+"  — read and write

# ── StringIO — file in memory ─────────────────
from io import StringIO
buf = StringIO()
buf.write("data")
buf.seek(0)
print(buf.read())
''',
}

SECTION_OVERRIDES["en"]["JSON / CSV / Pickle"] = {
    "description": (
        "JSON — the standard for data exchange. CSV — tabular data. "
        "Pickle — serialize any Python object (Python-only)."
    ),
    "code": '''\
import json, csv, pickle

# ── JSON ──────────────────────────────────────
data = {"name": "Alice", "age": 30, "tags": ["py", "dev"]}

# Write to file
with open("data.json", "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Read from file
with open("data.json") as f:
    loaded = json.load(f)

# String ↔ object
s = json.dumps(data)     # → str
d = json.loads(s)        # → dict

# Custom encoder
import datetime
class DateEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime.date):
            return obj.isoformat()
        return super().default(obj)

json.dumps({"date": datetime.date.today()}, cls=DateEncoder)

# ── CSV ───────────────────────────────────────
rows = [
    ["Name",  "Age", "City"],
    ["Alice",  30,   "Paris"],
    ["Bob",    25,   "NYC"],
]

# Write
with open("people.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

# Read
with open("people.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["Name"], row["City"])

# ── Pickle ────────────────────────────────────
obj = {"complex": [1, 2, 3], "nested": {"a": True}}

with open("data.pkl", "wb") as f:
    pickle.dump(obj, f)

with open("data.pkl", "rb") as f:
    restored = pickle.load(f)

# bytes ↔ object
b = pickle.dumps(obj)
o = pickle.loads(b)

# ⚠ Never load pickle from untrusted sources!
''',
}

SECTION_OVERRIDES["en"]["pathlib"] = {
    "description": (
        "pathlib.Path — an object-oriented way to work with filesystem "
        "paths. Recommended over os.path since Python 3.4+."
    ),
    "code": '''\
from pathlib import Path

# ── Building paths ────────────────────────────
p = Path("/home/user/documents")
p = Path.home() / "documents" / "file.txt"   # / operator
p = Path("relative/path/file.txt")

# ── Attributes ────────────────────────────────
print(p.name)       # file.txt
print(p.stem)       # file
print(p.suffix)     # .txt
print(p.parent)     # relative/path
print(p.parts)      # ('relative', 'path', 'file.txt')

# ── Checks ────────────────────────────────────
print(p.exists())
print(p.is_file())
print(p.is_dir())

# ── Read / write ──────────────────────────────
text_file = Path("example.txt")
text_file.write_text("Hello, pathlib!", encoding="utf-8")
content = text_file.read_text(encoding="utf-8")
data = text_file.read_bytes()

# ── Make directories ──────────────────────────
new_dir = Path("output/data/2024")
new_dir.mkdir(parents=True, exist_ok=True)

# ── Glob ──────────────────────────────────────
src = Path(".")
for py_file in src.glob("**/*.py"):   # recursive
    print(py_file)

for txt in src.glob("*.txt"):
    print(txt)

# ── Iterate a directory ───────────────────────
for item in Path(".").iterdir():
    if item.is_file():
        print(f"  {item.name} ({item.stat().st_size}B)")

# ── Rename / remove ───────────────────────────
p2 = text_file.rename("renamed.txt")
p2.unlink()   # delete file

# ── Working with extensions ───────────────────
p = Path("document.txt")
print(p.with_suffix(".pdf"))   # document.pdf
print(p.with_name("new.txt"))  # new.txt
''',
}

SECTION_OVERRIDES["en"]["try / except / finally / else"] = {
    "description": (
        "Exceptions let you handle errors without crashing. else runs "
        "when no exception was raised, finally runs always."
    ),
    "code": '''\
# ── Basic structure ───────────────────────────
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Division error: {e}")
except (TypeError, ValueError) as e:
    print(f"Type or value: {e}")
except Exception as e:
    print(f"Unknown error: {e}")
else:
    print("All good!")            # only when no exception
finally:
    print("Always runs")

# ── Exception hierarchy ───────────────────────
# BaseException
# ├── SystemExit, KeyboardInterrupt
# └── Exception
#     ├── ValueError, TypeError
#     ├── ArithmeticError (ZeroDivisionError...)
#     ├── LookupError (IndexError, KeyError)
#     ├── OSError (FileNotFoundError, PermissionError...)
#     └── RuntimeError, NotImplementedError...

# ── raise ─────────────────────────────────────
def divide(a, b):
    if b == 0:
        raise ValueError("Divisor cannot be zero")
    return a / b

# Re-raising
try:
    x = int("abc")
except ValueError:
    print("Caught, re-raising")
    raise

# raise from — exception chaining
try:
    open("missing.txt")
except FileNotFoundError as e:
    raise RuntimeError("Config not found") from e

# ── Suppressing exceptions ────────────────────
from contextlib import suppress

with suppress(FileNotFoundError):
    Path("maybe_exists.txt").unlink()   # won't fail

# ── Real-world example ────────────────────────
def safe_int(s: str, default: int = 0) -> int:
    try:
        return int(s)
    except (ValueError, TypeError):
        return default

print(safe_int("42"))     # 42
print(safe_int("abc"))    # 0
print(safe_int(None, -1)) # -1
''',
}

SECTION_OVERRIDES["en"]["Custom Exceptions"] = {
    "description": (
        "Custom exceptions improve readability and let you handle "
        "application-specific errors precisely."
    ),
    "code": '''\
# ── Simple custom exception ───────────────────
class AppError(Exception):
    """Base class for app errors."""
    pass

class ValidationError(AppError):
    """Validation failure."""
    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message
        super().__init__(f"Field '{field}': {message}")

class NotFoundError(AppError):
    """Resource not found."""
    def __init__(self, resource: str, id_: int):
        self.resource = resource
        self.id = id_
        super().__init__(f"{resource} with id={id_} not found")

# ── Usage ─────────────────────────────────────
def validate_age(age: int):
    if age < 0:
        raise ValidationError("age", "cannot be negative")
    if age > 150:
        raise ValidationError("age", "too large")
    return age

def get_user(user_id: int):
    users = {1: "Alice", 2: "Bob"}
    if user_id not in users:
        raise NotFoundError("User", user_id)
    return users[user_id]

# ── Handling ──────────────────────────────────
try:
    validate_age(-5)
except ValidationError as e:
    print(f"Validation: {e.field} — {e.message}")

try:
    user = get_user(99)
except NotFoundError as e:
    print(f"Not found: {e}")
except AppError as e:
    print(f"App error: {e}")

# ── Exception with context ────────────────────
class ConfigError(AppError):
    """Configuration error."""
    def __init__(self, key, reason="missing"):
        self.key = key
        super().__init__(f"CONFIG[{key!r}] {reason}")

    @classmethod
    def missing(cls, key):
        return cls(key, "missing")

    @classmethod
    def invalid(cls, key, value):
        return cls(key, f"invalid value: {value!r}")

raise ConfigError.missing("DATABASE_URL")
''',
}

SECTION_OVERRIDES["en"]["Imports, __init__.py, requirements.txt"] = {
    "description": (
        "A module is a .py file. A package is a directory with __init__.py. "
        "requirements.txt lists project dependencies."
    ),
    "code": '''\
# ── Import styles ─────────────────────────────
import os                        # entire module
import os.path                   # submodule
from os import getcwd, listdir   # specific names
from os.path import join as pjoin  # alias
from typing import Optional, List, Union

# ── Relative imports (inside a package) ──────
# from . import utils
# from .models import User
# from ..config import settings

# ── __all__ — public API ──────────────────────
# In mymodule.py:
__all__ = ["PublicClass", "public_func"]

# ── Package layout ────────────────────────────
# myapp/
# ├── __init__.py        ← makes the dir a package
# ├── main.py
# ├── models/
# │   ├── __init__.py
# │   └── user.py
# └── utils/
#     ├── __init__.py
#     └── helpers.py

# ── __init__.py (example) ─────────────────────
# from .user import User
# from .product import Product
# __version__ = "1.0.0"

# ── requirements.txt ──────────────────────────
# requests==2.31.0
# pandas>=2.0,<3.0
# numpy~=1.24        # ~= 1.24.* (compatible)
# fastapi
#
# Commands:
# pip install -r requirements.txt
# pip freeze > requirements.txt

# ── pyproject.toml (modern standard) ──────────
# [project]
# name = "myapp"
# version = "1.0.0"
# dependencies = ["requests>=2.28", "click"]
#
# [project.optional-dependencies]
# dev = ["pytest", "black", "mypy"]

# ── Dynamic import ────────────────────────────
import importlib
module = importlib.import_module("json")
data = module.loads('{"key": "value"}')

# ── Check whether a module exists ─────────────
import importlib.util
spec = importlib.util.find_spec("numpy")
numpy_available = spec is not None
''',
}


SECTION_OVERRIDES["en"]["os / sys / platform"] = {
    "description": (
        "os — OS operations: files, directories, environment vars. "
        "sys — info about the Python interpreter. "
        "platform — info about the host system."
    ),
    "code": '''\
import os, sys, platform

# ── os ────────────────────────────────────────
print(os.getcwd())              # current directory
os.chdir("/tmp")                # change directory

# Environment
home = os.environ.get("HOME", "/home/default")
os.environ["MY_VAR"] = "value"

# File ops
os.makedirs("a/b/c", exist_ok=True)
os.remove("file.txt")           # delete a file
os.rename("old.txt", "new.txt")
os.listdir(".")                 # list of names

# os.path
print(os.path.join("dir", "file.txt"))  # dir/file.txt
print(os.path.exists("/etc/passwd"))
print(os.path.abspath("relative"))
print(os.path.expanduser("~/docs"))     # ~/docs → /home/user/docs
print(os.path.splitext("file.tar.gz"))  # ('file.tar', '.gz')

# File info
stat = os.stat("main.py")
print(stat.st_size)             # size in bytes

# Run a command
exit_code = os.system("echo hello")
output = os.popen("ls -la").read()

# ── sys ───────────────────────────────────────
print(sys.version)              # '3.12.0 (main, ...)'
print(sys.platform)             # 'linux', 'win32', 'darwin'
print(sys.argv)                 # ['script.py', 'arg1', ...]
print(sys.path)                 # module search paths
sys.path.insert(0, "/my/libs") # prepend a path

sys.exit(0)    # exit with code 0 (success)

# Standard streams
sys.stdout.write("no newline")
sys.stderr.write("an error message\\n")

# ── platform ──────────────────────────────────
print(platform.system())        # Linux / Windows / Darwin
print(platform.node())          # hostname
print(platform.python_version())# '3.12.0'
print(platform.architecture()) # ('64bit', 'ELF')
''',
}

SECTION_OVERRIDES["en"]["datetime / time"] = {
    "description": (
        "datetime — dates and times. timedelta — date arithmetic. "
        "strftime / strptime — formatting."
    ),
    "code": '''\
from datetime import datetime, date, time, timedelta
import time as t

# ── date ──────────────────────────────────────
today = date.today()
d = date(2024, 12, 31)
print(d.year, d.month, d.day)   # 2024 12 31
print(d.weekday())               # 0=Mon … 6=Sun
print(d.strftime("%d.%m.%Y"))   # 31.12.2024

# ── datetime ──────────────────────────────────
now = datetime.now()
utc = datetime.utcnow()
dt  = datetime(2024, 6, 15, 10, 30, 0)

print(dt.strftime("%Y-%m-%d %H:%M:%S"))
parsed = datetime.strptime("15.06.2024", "%d.%m.%Y")

# ── timedelta — date math ─────────────────────
tomorrow  = today + timedelta(days=1)
last_week = today - timedelta(weeks=1)
diff = datetime(2025, 1, 1) - datetime.now()
print(f"Days until New Year: {diff.days}")

# ── time (timing) ─────────────────────────────
start = t.time()
t.sleep(0.1)
elapsed = t.time() - start
print(f"Elapsed: {elapsed:.3f}s")

# Precise timer
start = t.perf_counter()
# ... code ...
end = t.perf_counter()

# ── Time zones (Python 3.9+) ──────────────────
from zoneinfo import ZoneInfo
moscow = datetime.now(tz=ZoneInfo("Europe/Moscow"))
paris  = datetime.now(tz=ZoneInfo("Europe/Paris"))
print(moscow.strftime("%H:%M %Z"))

# ── ISO format ────────────────────────────────
iso = datetime.now().isoformat()          # '2024-01-15T10:30:00.123456'
dt  = datetime.fromisoformat(iso)

# ── Format codes ──────────────────────────────
# %Y year, %m month, %d day
# %H hour (00-23), %M minute, %S second
# %A weekday name, %B month name
# %f microseconds
''',
}

SECTION_OVERRIDES["en"]["itertools / functools"] = {
    "description": (
        "itertools — tools for iterators. functools — higher-order "
        "tools: caching, currying, reduce."
    ),
    "code": '''\
import itertools as it
import functools as ft

# ── itertools ─────────────────────────────────
# chain — join iterables
print(list(it.chain([1,2], [3,4], [5])))  # [1,2,3,4,5]

# product — cartesian product
for x, y in it.product("AB", [1, 2]):
    print(x, y)       # A1 A2 B1 B2

# combinations and permutations
combos = list(it.combinations([1,2,3], 2))    # [(1,2),(1,3),(2,3)]
perms  = list(it.permutations([1,2,3], 2))    # [(1,2),(1,3),...]

# groupby — grouping (input must be sorted!)
data = sorted(["apple","banana","avocado","blueberry"], key=lambda s: s[0])
for letter, group in it.groupby(data, key=lambda s: s[0]):
    print(letter, list(group))

# islice — slice an iterator
first5 = list(it.islice(it.count(10), 5))  # [10,11,12,13,14]

# cycle and repeat
# it.cycle([1,2,3])  → 1,2,3,1,2,3,...
# it.repeat(42, 3)   → 42,42,42

# accumulate
print(list(it.accumulate([1,2,3,4], lambda a,b: a*b)))  # [1,2,6,24]

# ── functools ─────────────────────────────────
# lru_cache — memoize results
@ft.lru_cache(maxsize=None)
def fib(n):
    if n < 2: return n
    return fib(n-1) + fib(n-2)

print(fib(50))   # fast despite recursion

# cache (Python 3.9+, like lru_cache without maxsize)
@ft.cache
def factorial(n):
    return 1 if n <= 1 else n * factorial(n-1)

# partial — fix some arguments
def power(base, exp): return base ** exp
square = ft.partial(power, exp=2)
cube   = ft.partial(power, exp=3)
print(square(5))   # 25
print(cube(3))     # 27

# reduce — fold
product = ft.reduce(lambda a, b: a * b, [1,2,3,4,5])  # 120

# total_ordering — fill in comparison operators
from functools import total_ordering

@total_ordering
class Item:
    def __init__(self, val): self.val = val
    def __eq__(self, other): return self.val == other.val
    def __lt__(self, other): return self.val < other.val
    # >, >=, <= are generated automatically
''',
}

SECTION_OVERRIDES["en"]["random / math / statistics"] = {
    "description": (
        "random — pseudo-random numbers. math — math functions. "
        "statistics — basic statistics."
    ),
    "code": '''\
import random, math, statistics

# ── random ────────────────────────────────────
random.seed(42)                  # reproducible

print(random.random())           # [0.0, 1.0)
print(random.uniform(1, 10))     # float in [1, 10]
print(random.randint(1, 6))      # int in [1, 6]
print(random.randrange(0, 100, 5))  # with step

lst = [1, 2, 3, 4, 5]
print(random.choice(lst))        # one element
print(random.choices(lst, k=3))  # 3 with replacement
print(random.sample(lst, k=3))   # 3 unique

random.shuffle(lst)              # in-place shuffle

# Normal distribution
print(random.gauss(mu=0, sigma=1))
print(random.normalvariate(mu=0, sigma=1))

# Cryptographic random
import secrets
token = secrets.token_hex(16)    # 32-char hex
pin   = secrets.randbelow(10000) # PIN < 10000

# ── math ──────────────────────────────────────
print(math.pi)                   # 3.14159...
print(math.e)                    # 2.71828...
print(math.tau)                  # 2π = 6.28318...

print(math.sqrt(16))             # 4.0
print(math.floor(3.7))           # 3
print(math.ceil(3.2))            # 4
print(math.fabs(-5.3))           # 5.3
print(math.gcd(12, 18))          # 6
print(math.factorial(5))         # 120
print(math.log(100, 10))         # 2.0
print(math.sin(math.pi / 2))     # 1.0

# ── statistics ────────────────────────────────
data = [2, 4, 4, 4, 5, 5, 7, 9]
print(statistics.mean(data))      # 5.0
print(statistics.median(data))    # 4.5
print(statistics.mode(data))      # 4
print(statistics.stdev(data))     # 2.138...
print(statistics.variance(data))  # 4.571...
''',
}

SECTION_OVERRIDES["en"]["re (регулярные выражения)"] = {
    "title": "re (regular expressions)",
    "description": (
        "Regular expressions look for patterns in text. The re module "
        "supports full Perl-like syntax."
    ),
    "code": '''\
import re

# ── Searching ─────────────────────────────────
text = "Phone: +1-555-123-4567, email: bob@example.com"

# search — first match
m = re.search(r"\\+\\d-\\d{3}-\\d{3}-\\d{4}", text)
if m:
    print(m.group())     # +1-555-123-4567

# match — checks the start of the string
print(re.match(r"Phone", text))   # match

# findall — all matches as a list
emails = re.findall(r"[\\w.+-]+@[\\w.-]+", text)
print(emails)            # ['bob@example.com']

# finditer — iterator of Match objects
for m in re.finditer(r"\\d+", text):
    print(m.group(), m.span())

# ── Replacing ─────────────────────────────────
masked = re.sub(r"\\d", "*", text)
print(masked)

# Replace via callable
def shout(m): return m.group().upper()
result = re.sub(r"\\b\\w+\\b", shout, "hello world")
# HELLO WORLD

# ── Splitting ─────────────────────────────────
parts = re.split(r"[,\\s]+", "a, b,  c,d")
print(parts)             # ['a', 'b', 'c', 'd']

# ── Groups ────────────────────────────────────
m = re.match(r"(\\w+)\\s+(\\w+)", "John Smith")
if m:
    print(m.group(0))    # John Smith
    print(m.group(1))    # John
    print(m.group(2))    # Smith
    print(m.groups())    # ('John', 'Smith')

# Named groups
m = re.match(r"(?P<first>\\w+)\\s+(?P<last>\\w+)", "John Smith")
print(m.group("first"))  # John
print(m.groupdict())     # {'first': 'John', 'last': 'Smith'}

# ── Compilation ───────────────────────────────
pattern = re.compile(r"\\b[A-Z][a-z]+\\b")  # capitalized words
matches = pattern.findall("The Quick Brown Fox jumps")
# ['The', 'Quick', 'Brown', 'Fox']

# ── Flags ─────────────────────────────────────
re.search(r"hello", "HELLO", re.IGNORECASE)   # case-insensitive
re.search(r"^test", text, re.MULTILINE)       # ^ on each line
re.search(r"a.b", "a\\nb", re.DOTALL)         # . includes \\n
re.search(r"""
    \\d{3}     # area code
    -          # separator
    \\d{4}     # number
""", "555-1234", re.VERBOSE)

# ── Common patterns ───────────────────────────
# Email:    r"^[\\w.+-]+@[\\w-]+\\.[\\w.-]+$"
# URL:      r"https?://[\\w.-]+(?:/[\\w./?#&=-]*)?"
# Phone:    r"\\+?\\d[\\d\\s().-]{7,}"
# IPv4:     r"\\b(?:\\d{1,3}\\.){3}\\d{1,3}\\b"
# Date:     r"\\d{4}-\\d{2}-\\d{2}"
''',
}

SECTION_OVERRIDES["en"]["threading / multiprocessing"] = {
    "description": (
        "threading — for I/O-bound tasks (the GIL prevents real "
        "CPU parallelism). multiprocessing — for CPU-bound work, "
        "true parallelism via separate processes."
    ),
    "code": '''\
import threading
import time
from concurrent.futures import (
    ThreadPoolExecutor, ProcessPoolExecutor, as_completed
)

# ══════════════════════════════════════════
# 1. threading — for I/O (network, files)
# ══════════════════════════════════════════
def worker(name, delay):
    print(f"[{name}] start")
    time.sleep(delay)
    print(f"[{name}] done")

# ── Manual control ────────────────────────────
threads = []
for i in range(3):
    th = threading.Thread(target=worker, args=(i, 0.1 * i))
    threads.append(th)
    th.start()

for th in threads:
    th.join()    # wait for completion

# ── Subclassing Thread ────────────────────────
class MyThread(threading.Thread):
    def __init__(self, value):
        super().__init__()
        self.value = value
        self.result = None
    def run(self):
        self.result = self.value ** 2

t = MyThread(5)
t.start(); t.join()
print(t.result)   # 25

# ── Lock ──────────────────────────────────────
counter = 0
lock = threading.Lock()

def safe_inc():
    global counter
    for _ in range(10000):
        with lock:
            counter += 1

# ── Other primitives ──────────────────────────
# RLock, Semaphore, Event, Condition, Barrier

# ══════════════════════════════════════════
# 2. ThreadPoolExecutor — modern API
# ══════════════════════════════════════════
def fetch(url):
    time.sleep(0.1)
    return f"data from {url}"

urls = ["site1", "site2", "site3"]
with ThreadPoolExecutor(max_workers=3) as ex:
    # map — keeps order
    results = list(ex.map(fetch, urls))

    # submit — returns Future
    futures = [ex.submit(fetch, u) for u in urls]
    for fut in as_completed(futures):
        print(fut.result())

# ══════════════════════════════════════════
# 3. multiprocessing — for CPU-heavy code
# ══════════════════════════════════════════
def cpu_task(n):
    return sum(i * i for i in range(n))

if __name__ == "__main__":   # IMPORTANT on Windows/macOS
    with ProcessPoolExecutor(max_workers=4) as ex:
        results = list(ex.map(cpu_task, [10**6]*4))

# ── Queue between processes ───────────────────
from multiprocessing import Process, Queue

def producer(q):
    for i in range(5):
        q.put(i)
    q.put(None)   # done signal

def consumer(q):
    while True:
        item = q.get()
        if item is None:
            break
        print(f"processed {item}")

# if __name__ == "__main__":
#     q = Queue()
#     p1 = Process(target=producer, args=(q,))
#     p2 = Process(target=consumer, args=(q,))
#     p1.start(); p2.start()
#     p1.join(); p2.join()
''',
}

SECTION_OVERRIDES["en"]["requests"] = {
    "description": (
        "requests — the most popular HTTP client. "
        "pip install requests"
    ),
    "code": '''\
import requests

# ── GET ───────────────────────────────────────
r = requests.get("https://api.github.com/users/python")
print(r.status_code)        # 200
print(r.json())             # response as a dict
print(r.text)               # response as text
print(r.headers["Content-Type"])

# Query params
r = requests.get(
    "https://api.example.com/search",
    params={"q": "python", "limit": 10},
)
# https://api.example.com/search?q=python&limit=10

# ── POST ──────────────────────────────────────
# JSON body
r = requests.post(
    "https://api.example.com/users",
    json={"name": "Alice", "age": 30},
)

# Form data
r = requests.post(
    "https://example.com/login",
    data={"username": "bob", "password": "secret"},
)

# ── Headers / auth ────────────────────────────
headers = {
    "User-Agent": "MyApp/1.0",
    "Authorization": "Bearer TOKEN_HERE",
}
r = requests.get("https://api.example.com/data", headers=headers)

# Basic Auth
r = requests.get(url, auth=("user", "pass"))

# ── Timeout / errors ──────────────────────────
try:
    r = requests.get(url, timeout=5)   # seconds
    r.raise_for_status()                # raises on 4xx/5xx
except requests.Timeout:
    print("Timed out")
except requests.HTTPError as e:
    print(f"HTTP {e.response.status_code}")
except requests.ConnectionError:
    print("Connection failed")

# ── Session — connection reuse ────────────────
with requests.Session() as session:
    session.headers.update({"X-API-Key": "abc"})
    r1 = session.get(url1)
    r2 = session.get(url2)   # same TCP connection

# ── Streaming download ────────────────────────
r = requests.get("https://example.com/big.zip", stream=True)
with open("big.zip", "wb") as f:
    for chunk in r.iter_content(chunk_size=8192):
        f.write(chunk)

# ── Form upload ───────────────────────────────
files = {"file": open("photo.jpg", "rb")}
r = requests.post("https://api.example.com/upload", files=files)
''',
}


SECTION_OVERRIDES["en"]["pandas (основы)"] = {
    "title": "pandas (basics)",
    "description": (
        "pandas — a library for analysis and processing of tabular data. "
        "pip install pandas"
    ),
    "code": '''\
import pandas as pd

# ── Series ────────────────────────────────────
s = pd.Series([10, 20, 30, 40], index=["a","b","c","d"])
print(s["b"])           # 20
print(s[s > 15])        # filter

# ── DataFrame ─────────────────────────────────
df = pd.DataFrame({
    "name":  ["Alice", "Bob", "Charlie", "Diana"],
    "age":   [30, 25, 35, 28],
    "score": [85, 92, 78, 95],
    "city":  ["Paris", "NYC", "London", "Paris"],
})

# ── Inspecting ────────────────────────────────
print(df.head(2))
print(df.info())
print(df.describe())

# ── Selecting data ────────────────────────────
print(df["name"])              # column
print(df[["name", "score"]])   # several columns
print(df.loc[0])               # row by label
print(df.iloc[1:3])            # rows by position
print(df.at[0, "name"])        # single cell

# ── Filtering ─────────────────────────────────
young = df[df["age"] < 30]
paris = df[df["city"] == "Paris"]
top   = df[(df["score"] > 80) & (df["age"] < 32)]

# ── Mutation ──────────────────────────────────
df["bonus"] = df["score"] * 0.1
df["grade"] = df["score"].apply(lambda x: "A" if x>=90 else "B")
df.rename(columns={"score": "points"}, inplace=True)
df.drop(columns=["bonus"], inplace=True)

# ── Grouping ──────────────────────────────────
city_stats = df.groupby("city")["points"].agg(["mean", "max", "count"])
print(city_stats)

# ── Sorting ───────────────────────────────────
df_sorted = df.sort_values("points", ascending=False)

# ── Missing values ────────────────────────────
df2 = df.copy()
df2.loc[0, "age"] = None
print(df2.isnull().sum())
df2.fillna(df2["age"].mean(), inplace=True)
df2.dropna(inplace=True)

# ── I/O ───────────────────────────────────────
df.to_csv("out.csv", index=False)
df.to_json("out.json", orient="records")
df2 = pd.read_csv("out.csv")
df3 = pd.read_excel("file.xlsx")
''',
}

SECTION_OVERRIDES["en"]["numpy (основы)"] = {
    "title": "numpy (basics)",
    "description": (
        "NumPy — the foundation of scientific computing in Python. "
        "Efficient multidimensional arrays and math operations. "
        "pip install numpy"
    ),
    "code": '''\
import numpy as np

# ── Creating arrays ───────────────────────────
a = np.array([1, 2, 3, 4, 5])
b = np.array([[1, 2, 3], [4, 5, 6]])    # 2D
c = np.zeros((3, 4))                    # zeros
d = np.ones((2, 2))                     # ones
e = np.eye(3)                           # identity matrix
f = np.arange(0, 10, 2)                # [0 2 4 6 8]
g = np.linspace(0, 1, 5)               # 5 numbers from 0 to 1
h = np.random.rand(3, 3)               # random in [0, 1)

# ── Attributes ────────────────────────────────
print(b.shape)    # (2, 3)
print(b.dtype)    # int64
print(b.ndim)     # 2
print(b.size)     # 6

# ── Indexing and slicing ──────────────────────
print(b[0, 1])        # 2
print(b[:, 1])        # [2, 5]   — entire column
print(b[0, :])        # [1, 2, 3] — first row
print(b[b > 3])       # [4, 5, 6] — boolean mask

# ── Reshape ───────────────────────────────────
c = np.arange(12).reshape(3, 4)
d = c.flatten()                  # → 1D
e = c.T                          # transpose

# ── Math (element-wise) ───────────────────────
x = np.array([1, 2, 3])
print(x * 2)       # [2, 4, 6]
print(x ** 2)      # [1, 4, 9]
print(np.sqrt(x))  # [1., 1.41, 1.73]
print(np.sin(x))
print(np.exp(x))

# ── Broadcasting ──────────────────────────────
a = np.array([[1,2,3],[4,5,6]])  # shape (2,3)
b = np.array([10, 20, 30])      # shape (3,)
print(a + b)   # [[11,22,33],[14,25,36]]

# ── Aggregations ──────────────────────────────
m = np.array([[1,2],[3,4]])
print(m.sum())          # 10
print(m.sum(axis=0))    # [4, 6] — by columns
print(m.sum(axis=1))    # [3, 7] — by rows
print(m.mean(), m.std(), m.max())

# ── Linear algebra ────────────────────────────
A = np.array([[1,2],[3,4]])
B = np.array([[5,6],[7,8]])
print(A @ B)            # matrix multiplication
print(np.linalg.det(A)) # determinant
print(np.linalg.inv(A)) # inverse
vals, vecs = np.linalg.eig(A)   # eigen values
''',
}

SECTION_OVERRIDES["en"]["asyncio — основы асинхронного программирования"] = {
    "title": "asyncio — basics of async programming",
    "description": (
        "asyncio runs I/O without blocking the thread. async def declares "
        "a coroutine, await waits for its result."
    ),
    "code": '''\
import asyncio
import time

# ── Basic coroutine ───────────────────────────
async def greet(name, delay):
    await asyncio.sleep(delay)  # doesn't block the event loop
    print(f"Hello, {name}!")
    return f"done-{name}"

# Run
asyncio.run(greet("Alice", 1))

# ── Parallel execution (gather) ───────────────
async def main():
    start = time.perf_counter()
    # Run all CONCURRENTLY
    results = await asyncio.gather(
        greet("Alice", 1),
        greet("Bob",   2),
        greet("Eve",   0.5),
    )
    elapsed = time.perf_counter() - start
    print(f"Done in {elapsed:.2f}s")  # ≈ 2s, not 3.5s
    return results

asyncio.run(main())

# ── Tasks ─────────────────────────────────────
async def main_with_tasks():
    task1 = asyncio.create_task(greet("Alice", 1))
    task2 = asyncio.create_task(greet("Bob", 0.5))

    # Do something else while tasks run
    print("Tasks scheduled!")

    # Wait for results
    r1 = await task1
    r2 = await task2
    return r1, r2

# ── Timeout ───────────────────────────────────
async def slow_op():
    await asyncio.sleep(10)
    return "done"

async def with_timeout():
    try:
        result = await asyncio.wait_for(slow_op(), timeout=2.0)
    except asyncio.TimeoutError:
        print("Timed out!")

# ── Async generator ───────────────────────────
async def async_range(n):
    for i in range(n):
        await asyncio.sleep(0.01)
        yield i

async def use_async_gen():
    async for value in async_range(5):
        print(value)

# ── Async context manager ─────────────────────
class AsyncDB:
    async def __aenter__(self):
        print("Connection opened")
        return self

    async def __aexit__(self, *args):
        print("Connection closed")

    async def query(self, sql):
        await asyncio.sleep(0.1)
        return f"result of {sql!r}"

async def use_db():
    async with AsyncDB() as db:
        res = await db.query("SELECT 1")
        print(res)

# ── aiohttp (pip install aiohttp) ─────────────
# async def fetch_url(session, url):
#     async with session.get(url) as response:
#         return await response.text()
#
# async def fetch_many(urls):
#     async with aiohttp.ClientSession() as session:
#         tasks = [fetch_url(session, url) for url in urls]
#         return await asyncio.gather(*tasks)
''',
}

SECTION_OVERRIDES["en"]["One-liners & полезные трюки"] = {
    "title": "One-liners & handy tricks",
    "description": (
        "Practical one-liners and idioms that make code more compact "
        "and readable."
    ),
    "code": '''\
# ── Variable swap ─────────────────────────────
a, b = 1, 2
a, b = b, a

# ── Flatten a nested list ─────────────────────
nested = [[1,2,3],[4,5],[6]]
flat = [x for sub in nested for x in sub]
# or
from itertools import chain
flat = list(chain.from_iterable(nested))

# ── Unique items, preserving order ────────────
lst = [3,1,4,1,5,9,2,6,5,3]
unique = list(dict.fromkeys(lst))   # [3,1,4,5,9,2,6]

# ── Group by key ──────────────────────────────
words = ["hi", "hello", "hey", "bye", "be"]
by_first = {}
for w in words:
    by_first.setdefault(w[0], []).append(w)
# {'h': ['hi', 'hello', 'hey'], 'b': ['bye', 'be']}

# ── Invert a dict ─────────────────────────────
d = {"a": 1, "b": 2, "c": 3}
inv = {v: k for k, v in d.items()}

# ── Merge two lists into a dict ───────────────
keys   = ["a", "b", "c"]
values = [1, 2, 3]
d = dict(zip(keys, values))

# ── Transpose a matrix ────────────────────────
matrix = [[1,2,3],[4,5,6],[7,8,9]]
transposed = list(zip(*matrix))

# ── Sliding windows ───────────────────────────
def windows(lst, n):
    return [lst[i:i+n] for i in range(len(lst)-n+1)]

print(windows([1,2,3,4,5], 3))  # [[1,2,3],[2,3,4],[3,4,5]]

# ── Find duplicates ───────────────────────────
lst = [1,2,3,2,4,3]
dups = [x for x in lst if lst.count(x) > 1]
# Efficient:
from collections import Counter
dups2 = [k for k,v in Counter(lst).items() if v > 1]

# ── Safe nested-dict access ───────────────────
d = {"user": {"address": {"city": "Paris"}}}
city = d.get("user", {}).get("address", {}).get("city", "N/A")

# ── Chunk a list ──────────────────────────────
def chunks(lst, n):
    return [lst[i:i+n] for i in range(0, len(lst), n)]

print(chunks([1,2,3,4,5,6,7], 3))  # [[1,2,3],[4,5,6],[7]]

# ── Sort by multiple keys ─────────────────────
people = [("Alice",30), ("Bob",25), ("Eve",30)]
people.sort(key=lambda p: (p[1], p[0]))  # by age then name

# ── Cached property (Python 3.8+) ─────────────
from functools import cached_property
class Circle:
    def __init__(self, r): self.r = r
    @cached_property
    def area(self): return 3.14159 * self.r**2  # computed once
''',
}

SECTION_OVERRIDES["en"]["Паттерны проектирования"] = {
    "title": "Design Patterns",
    "description": (
        "Implementations of popular design patterns in Python: "
        "Singleton, Factory, Observer, Context Manager."
    ),
    "code": '''\
# ── Singleton ─────────────────────────────────
class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

s1 = Singleton()
s2 = Singleton()
print(s1 is s2)   # True

# ── Borg (singleton alternative) ──────────────
class Borg:
    _shared = {}
    def __init__(self):
        self.__dict__ = self._shared

# ── Factory ───────────────────────────────────
class Animal: pass
class Dog(Animal):
    def speak(self): return "Woof!"
class Cat(Animal):
    def speak(self): return "Meow!"

class AnimalFactory:
    _registry = {"dog": Dog, "cat": Cat}

    @classmethod
    def create(cls, animal_type: str) -> Animal:
        klass = cls._registry.get(animal_type)
        if klass is None:
            raise ValueError(f"Unknown: {animal_type}")
        return klass()

dog = AnimalFactory.create("dog")
print(dog.speak())  # Woof!

# ── Observer ──────────────────────────────────
class Event:
    def __init__(self):
        self._handlers = []

    def subscribe(self, handler):
        self._handlers.append(handler)
        return self

    def unsubscribe(self, handler):
        self._handlers.remove(handler)

    def fire(self, *args, **kwargs):
        for h in self._handlers:
            h(*args, **kwargs)

    __iadd__ = subscribe
    __isub__ = unsubscribe
    __call__ = fire

on_login = Event()
on_login += lambda user: print(f"Logged in: {user}")
on_login("Alice")

# ── Context Manager via class ─────────────────
class Timer:
    def __enter__(self):
        import time
        self.start = time.perf_counter()
        return self

    def __exit__(self, *args):
        import time
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {self.elapsed:.4f}s")

with Timer() as t:
    sum(range(10**6))

# ── Context Manager via generator ─────────────
from contextlib import contextmanager

@contextmanager
def managed_resource(name):
    print(f"Opening {name}")
    try:
        yield name
    finally:
        print(f"Closing {name}")

with managed_resource("DB") as r:
    print(f"Using {r}")
''',
}

SECTION_OVERRIDES["en"]["Советы и лучшие практики"] = {
    "title": "Tips & Best Practices",
    "description": (
        "Principles for writing clean, maintainable Python code: "
        "PEP 8, typing, documentation, testing."
    ),
    "code": '''\
# ════════════════════════════════════════════
# 1. Naming
# ════════════════════════════════════════════
snake_case_variable = 1
CONSTANT_VALUE = 42
ClassName = True
_private = True
__very_private = True

# ════════════════════════════════════════════
# 2. Type hints
# ════════════════════════════════════════════
from typing import Optional, Union, Sequence
from collections.abc import Iterable

def process(
    items: list[int],
    factor: float = 1.0,
    label: Optional[str] = None,
) -> dict[str, float]:
    ...

# Python 3.10+ — Union via |
def parse(s: str | bytes) -> dict: ...

# ════════════════════════════════════════════
# 3. Docstrings (Google style)
# ════════════════════════════════════════════
def calculate_bmi(weight: float, height: float) -> float:
    """Calculate Body Mass Index.

    Args:
        weight: Weight in kilograms.
        height: Height in meters.

    Returns:
        BMI as a float.

    Raises:
        ValueError: If height <= 0.

    Example:
        >>> calculate_bmi(70, 1.75)
        22.86
    """
    if height <= 0:
        raise ValueError("Height must be positive")
    return weight / height ** 2

# ════════════════════════════════════════════
# 4. Avoid common pitfalls
# ════════════════════════════════════════════

# ❌ Mutable default argument
def bad_append(item, lst=[]):   # lst is shared between calls!
    lst.append(item)
    return lst

# ✅ Correct
def good_append(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst

# ❌ Comparison via ==
if x == None: ...

# ✅ Comparison via is
if x is None: ...

# ❌ Catching everything
try:
    do_something()
except:   # catches even SystemExit!
    pass

# ✅ Specific exceptions
try:
    do_something()
except ValueError as e:
    handle(e)

# ════════════════════════════════════════════
# 5. Pythonic style
# ════════════════════════════════════════════

# Use enumerate instead of range(len())
for i, item in enumerate(items):
    ...

# Use zip for parallel iteration
for name, age in zip(names, ages):
    ...

# Use any/all
if any(x > 0 for x in nums):
    print("There are positives")

# EAFP rather than LBYL
# LBYL (Look Before You Leap):
if "key" in d:
    value = d["key"]

# EAFP (Easier to Ask Forgiveness than Permission):
try:
    value = d["key"]
except KeyError:
    value = default
# or simply:
value = d.get("key", default)
''',
}

SECTION_OVERRIDES["en"]["Тестирование (pytest)"] = {
    "title": "Testing (pytest)",
    "description": (
        "pytest — the most popular Python testing framework. "
        "pip install pytest pytest-cov"
    ),
    "code": '''\
# ── Basic tests ───────────────────────────────
# test_math.py

def add(a, b):
    return a + b

def test_add():
    assert add(1, 2) == 3
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_add_strings():
    assert add("hello", " world") == "hello world"

# ── Parametrize ───────────────────────────────
import pytest

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, 1, 0),
    (100, 200, 300),
])
def test_add_parametrized(a, b, expected):
    assert add(a, b) == expected

# ── Testing exceptions ────────────────────────
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)

# ── Fixtures ──────────────────────────────────
@pytest.fixture
def sample_user():
    return {"name": "Alice", "age": 30, "email": "alice@ex.com"}

def test_user_age(sample_user):
    assert sample_user["age"] >= 18

# Scoped fixture
@pytest.fixture(scope="module")
def database():
    db = connect_to_db()
    yield db
    db.close()

# ── Mock ──────────────────────────────────────
from unittest.mock import Mock, patch

def send_email(to, subject, body):
    # In real life this would actually send mail
    ...

def test_send_email():
    with patch("mymodule.send_email") as mock_send:
        send_email("a@b.com", "Hi", "Hello!")
        mock_send.assert_called_once_with("a@b.com", "Hi", "Hello!")

# Mock object
api = Mock()
api.get_user.return_value = {"id": 1, "name": "Bob"}
user = api.get_user(1)
assert user["name"] == "Bob"

# ── Running ───────────────────────────────────
# pytest                      # all tests
# pytest test_math.py         # one file
# pytest -v                   # verbose
# pytest -k "add"             # only tests with "add"
# pytest --cov=mymodule       # coverage
''',
}


# ── French translations (titles + descriptions only).
# Тело кода для FR берётся из EN-перевода через автоматический
# fallback в loc_section() — комментарии в коде остаются на английском.
_FR = SECTION_OVERRIDES["fr"]

_FR["Variables & Data Types"] = {
    "title": "Variables et types de données",
    "description": (
        "Python est un langage à typage dynamique. Le type d'une variable "
        "est déduit de la valeur affectée. Types intégrés : int, float, "
        "str, bool, None et bytes."
    ),
}
_FR["Operators"] = {
    "title": "Opérateurs",
    "description": (
        "Python prend en charge les opérateurs arithmétiques, de "
        "comparaison, logiques et bit à bit, ainsi que les opérateurs "
        "d'appartenance et d'identité."
    ),
}
_FR["Input / Output & f-strings"] = {
    "title": "Entrée / Sortie et f-strings",
    "description": (
        "print() écrit sur la sortie standard, input() lit une ligne. "
        "Les f-strings (Python 3.6+) sont la façon la plus moderne et "
        "rapide de formater du texte."
    ),
}
_FR["Conditions (if / elif / else / match)"] = {
    "title": "Conditions (if / elif / else / match)",
    "description": (
        "Le branchement permet d'exécuter du code selon des conditions. "
        "match-case (Python 3.10+) offre du filtrage par motif."
    ),
}
_FR["Loops (for / while / comprehensions)"] = {
    "title": "Boucles (for / while / compréhensions)",
    "description": (
        "Les boucles for itèrent sur des itérables. Les boucles while "
        "tournent tant qu'une condition est vraie. Les compréhensions "
        "construisent des collections de manière concise."
    ),
}
_FR["Functions & Lambda"] = {
    "title": "Fonctions et Lambda",
    "description": (
        "Les fonctions sont le moyen principal de découper le code en "
        "blocs réutilisables. lambda crée une fonction anonyme en une ligne."
    ),
}
_FR["*args & **kwargs"] = {
    "title": "*args et **kwargs",
    "description": (
        "*args collecte les arguments positionnels dans un tuple. "
        "**kwargs collecte les arguments nommés dans un dict. Tous deux "
        "permettent un nombre variable de paramètres."
    ),
}
_FR["Decorators"] = {
    "title": "Décorateurs",
    "description": (
        "Un décorateur est une fonction qui prend une fonction et en "
        "retourne une nouvelle. Il ajoute du comportement sans modifier "
        "le code original."
    ),
}
_FR["Scope (LEGB)"] = {
    "title": "Portée (LEGB)",
    "description": (
        "Python résout les noms selon la règle LEGB : "
        "Local → Englobante → Globale → Built-in. "
        "Les fermetures permettent à une fonction interne de retenir "
        "sa portée englobante."
    ),
}
_FR["List"] = {
    "title": "Listes",
    "description": (
        "list — séquence ordonnée et mutable. Supporte l'indexation, "
        "le slicing et l'ajout/suppression d'éléments."
    ),
}
_FR["Tuple"] = {
    "title": "Tuples",
    "description": (
        "tuple — séquence ordonnée et immuable. Utile pour les "
        "enregistrements fixes, le déballage et les clés de dict."
    ),
}
_FR["Set"] = {
    "title": "Ensembles",
    "description": (
        "set — collection non ordonnée d'éléments uniques. Union, "
        "intersection et différence en O(1)–O(n)."
    ),
}
_FR["Dictionary"] = {
    "title": "Dictionnaire",
    "description": (
        "dict — table de hachage de paires clé/valeur. Depuis Python 3.7 "
        "l'ordre d'insertion est préservé. Recherche par clé en O(1)."
    ),
}
_FR["Collections (deque, Counter, defaultdict…)"] = {
    "title": "Collections (deque, Counter, defaultdict…)",
    "description": (
        "Le module collections fournit des conteneurs spécialisés : "
        "files, comptage, dicts avec valeurs par défaut, etc."
    ),
}
_FR["Classes & Objects"] = {
    "title": "Classes et objets",
    "description": (
        "Une classe est un modèle d'objet. __init__ est le constructeur, "
        "self référence l'instance. Les méthodes sont des fonctions "
        "définies dans la classe."
    ),
}
_FR["Inheritance, Polymorphism, Encapsulation"] = {
    "title": "Héritage, polymorphisme, encapsulation",
    "description": (
        "L'héritage réutilise du code via une hiérarchie de classes. "
        "Le polymorphisme expose la même interface pour différents types. "
        "L'encapsulation cache les détails d'implémentation."
    ),
}
_FR["Dunder Methods"] = {
    "title": "Méthodes dunder",
    "description": (
        "Les méthodes dunder (double underscore) permettent de surcharger "
        "le comportement des opérateurs et des fonctions intégrées pour "
        "vos propres classes."
    ),
}
_FR["Dataclasses"] = {
    "title": "Dataclasses",
    "description": (
        "@dataclass génère automatiquement __init__, __repr__, __eq__ et "
        "d'autres méthodes. Idéal pour des classes-données simples. "
        "Disponible depuis Python 3.7."
    ),
}
_FR["File I/O"] = {
    "title": "Fichiers (E/S)",
    "description": (
        "Manipulation de fichiers via la fonction open(). "
        "Le bloc with garantit la fermeture du fichier."
    ),
}
_FR["JSON / CSV / Pickle"] = {
    "title": "JSON / CSV / Pickle",
    "description": (
        "JSON — standard d'échange de données. CSV — données tabulaires. "
        "Pickle — sérialisation de tout objet Python (Python uniquement)."
    ),
}
_FR["pathlib"] = {
    "title": "pathlib",
    "description": (
        "pathlib.Path — manière orientée objet de manipuler les chemins. "
        "Recommandée par rapport à os.path depuis Python 3.4+."
    ),
}
_FR["try / except / finally / else"] = {
    "title": "try / except / finally / else",
    "description": (
        "Les exceptions permettent de gérer les erreurs sans crasher. "
        "else s'exécute si aucune exception, finally s'exécute toujours."
    ),
}
_FR["Custom Exceptions"] = {
    "title": "Exceptions personnalisées",
    "description": (
        "Des exceptions personnalisées améliorent la lisibilité et "
        "permettent un traitement précis des erreurs spécifiques à "
        "l'application."
    ),
}
_FR["Imports, __init__.py, requirements.txt"] = {
    "title": "Imports, __init__.py, requirements.txt",
    "description": (
        "Un module est un fichier .py. Un paquet est un dossier avec "
        "__init__.py. requirements.txt liste les dépendances du projet."
    ),
}
_FR["os / sys / platform"] = {
    "title": "os / sys / platform",
    "description": (
        "os — opérations système : fichiers, dossiers, variables "
        "d'environnement. sys — informations sur l'interpréteur. "
        "platform — informations sur le système hôte."
    ),
}
_FR["datetime / time"] = {
    "title": "datetime / time",
    "description": (
        "datetime — dates et heures. timedelta — arithmétique de dates. "
        "strftime / strptime — formatage."
    ),
}
_FR["itertools / functools"] = {
    "title": "itertools / functools",
    "description": (
        "itertools — outils pour itérateurs. functools — outils d'ordre "
        "supérieur : cache, currying, reduce."
    ),
}
_FR["random / math / statistics"] = {
    "title": "random / math / statistics",
    "description": (
        "random — nombres pseudo-aléatoires. math — fonctions "
        "mathématiques. statistics — statistiques de base."
    ),
}
_FR["re (регулярные выражения)"] = {
    "title": "re (expressions régulières)",
    "description": (
        "Les expressions régulières recherchent des motifs dans du texte. "
        "Le module re supporte la syntaxe complète à la Perl."
    ),
}
_FR["threading / multiprocessing"] = {
    "title": "threading / multiprocessing",
    "description": (
        "threading — pour les tâches I/O (le GIL empêche le vrai "
        "parallélisme CPU). multiprocessing — pour les tâches CPU, vrai "
        "parallélisme via des processus séparés."
    ),
}
_FR["requests"] = {
    "title": "requests",
    "description": (
        "requests — le client HTTP le plus populaire. "
        "pip install requests"
    ),
}
_FR["pandas (основы)"] = {
    "title": "pandas (bases)",
    "description": (
        "pandas — bibliothèque d'analyse et de manipulation de données "
        "tabulaires. pip install pandas"
    ),
}
_FR["numpy (основы)"] = {
    "title": "numpy (bases)",
    "description": (
        "NumPy — la base du calcul scientifique en Python. Tableaux "
        "multidimensionnels et opérations mathématiques performantes. "
        "pip install numpy"
    ),
}
_FR["asyncio — основы асинхронного программирования"] = {
    "title": "asyncio — bases de la programmation asynchrone",
    "description": (
        "asyncio exécute des opérations I/O sans bloquer le thread. "
        "async def déclare une coroutine, await attend son résultat."
    ),
}
_FR["One-liners & полезные трюки"] = {
    "title": "One-liners et astuces utiles",
    "description": (
        "Astuces et idiomes pratiques pour rendre le code plus compact "
        "et lisible."
    ),
}
_FR["Паттерны проектирования"] = {
    "title": "Patrons de conception",
    "description": (
        "Implémentations des patrons de conception populaires en Python : "
        "Singleton, Factory, Observer, Context Manager."
    ),
}
_FR["Советы и лучшие практики"] = {
    "title": "Conseils et bonnes pratiques",
    "description": (
        "Principes pour écrire du code Python propre et maintenable : "
        "PEP 8, typage, documentation, tests."
    ),
}
_FR["Тестирование (pytest)"] = {
    "title": "Tests (pytest)",
    "description": (
        "pytest — le framework de tests Python le plus populaire. "
        "pip install pytest pytest-cov"
    ),
}


# ── Простой переводчик комментариев EN → FR для тел секций ───
# Таблица упорядочена так, чтобы более длинные совпадения шли раньше:
# это важно при последовательных str.replace, чтобы короткие фразы
# не «съедали» подстроки внутри длинных.
_EN_FR_PHRASES = [
    # Headers / часто встречающиеся метки (с русскими «╾» оригинал)
    ("Integers",                        "Entiers"),
    ("Floats",                          "Flottants"),
    ("Strings",                         "Chaînes"),
    ("Booleans",                        "Booléens"),
    ("Type checks",                     "Vérification du type"),
    ("Type conversion",                 "Conversion de type"),
    ("Type annotations (Python 3.5+)",  "Annotations de type (Python 3.5+)"),
    ("Type annotations",                "Annotations de type"),
    ("Type hints",                      "Annotations de type"),
    ("Arithmetic",                      "Arithmétique"),
    ("Comparison",                      "Comparaison"),
    ("Logical",                         "Logique"),
    ("Bitwise",                         "Opérateurs bit-à-bit"),
    ("Membership",                      "Appartenance"),
    ("Identity",                        "Identité"),
    ("Assignment",                      "Affectation"),
    ("Comparison chains",               "Chaînes de comparaison"),
    ("Walrus operator",                 "Opérateur walrus"),
    ("Default arguments",               "Arguments par défaut"),
    ("Keyword arguments",               "Arguments nommés"),
    ("Multiple return values",          "Plusieurs valeurs de retour"),
    ("Functions as objects",            "Fonctions comme objets"),
    ("Forwarding *args",                "Transmission de *args"),
    ("Unpacking on call",               "Déballage à l'appel"),
    ("Often used with sorted/map/filter", "Souvent utilisé avec sorted/map/filter"),
    ("Variable swap",                   "Échange de variables"),
    ("Nested conditions",               "Conditions imbriquées"),
    ("Nested dicts",                    "Dicts imbriqués"),
    ("Pattern-matching structures",     "Filtrage structurel"),
    ("match-case (Python 3.10+)",       "match-case (Python 3.10+)"),
    ("Ternary expression",              "Expression ternaire"),
    ("Iterating collections",           "Itération sur des collections"),
    ("List comprehension",              "Compréhension de liste"),
    ("Dict comprehension",              "Compréhension de dict"),
    ("Set comprehension",               "Compréhension d'ensemble"),
    ("Generator expression",            "Expression génératrice"),
    ("lazy evaluation",                 "évaluation paresseuse"),
    ("Basic function",                  "Fonction de base"),
    ("Greets the user",                 "Salue l'utilisateur"),
    ("Says hello",                      "Dit bonjour"),
    ("Simple decorator",                "Décorateur simple"),
    ("Decorator with parameters",       "Décorateur avec paramètres"),
    ("Execution timer",                 "Chronomètre d'exécution"),
    ("Stacked decorators",              "Décorateurs empilés"),
    ("Class decorator",                 "Décorateur de classe"),
    ("Closure",                         "Fermeture"),
    ("Built-in scope",                  "Portée built-in"),
    ("Creation",                        "Création"),
    ("Indexing and slicing",            "Indexation et slicing"),
    ("Mutation",                        "Modification"),
    ("Removal",                         "Suppression"),
    ("Search / membership",             "Recherche / appartenance"),
    ("Sorting",                         "Tri"),
    ("Concatenation / copying",         "Concaténation / copie"),
    ("Useful functions",                "Fonctions utiles"),
    ("Unpacking",                       "Déballage"),
    ("Methods",                         "Méthodes"),
    ("Membership — O(1)",               "Appartenance — O(1)"),
    ("Set operations",                  "Opérations ensemblistes"),
    ("Subset checks",                   "Vérifications de sous-ensemble"),
    ("Practical example",               "Exemple pratique"),
    ("Access",                          "Accès"),
    ("Iteration",                       "Itération"),
    ("Merge dicts (Python 3.9+)",       "Fusion de dicts (Python 3.9+)"),
    ("Class attribute (shared by all instances)",
        "Attribut de classe (partagé par toutes les instances)"),
    ("Instance attributes",             "Attributs d'instance"),
    ("\"private\" attribute",           "attribut « privé »"),
    ("Alternative constructor",         "Constructeur alternatif"),
    ("Doesn't depend on the instance",  "Ne dépend pas de l'instance"),
    ("Usage",                           "Utilisation"),
    ("Abstract base class",             "Classe de base abstraite"),
    ("Concrete classes",                "Classes concrètes"),
    ("Polymorphism",                    "Polymorphisme"),
    ("Hierarchy checks",                "Vérifications de hiérarchie"),
    ("Multiple inheritance",            "Héritage multiple"),
    ("Encapsulation: name mangling",    "Encapsulation : name mangling"),
    ("String representation",           "Représentation textuelle"),
    ("Length (vector magnitude)",       "Longueur (norme du vecteur)"),
    ("number of components",            "nombre de composantes"),
    ("Hash (needed to use in set/dict)", "Hash (requis pour set/dict)"),
    ("Context manager",                 "Gestionnaire de contexte"),
    ("don't suppress exceptions",       "ne supprime pas les exceptions"),
    ("default value",                   "valeur par défaut"),
    ("order=True",                      "order=True"),
    ("frozen=True",                     "frozen=True"),
    ("immutable (hashable)",            "immutable (hashable)"),
    ("works in a set",                  "fonctionne dans un set"),
    ("fine tuning",                     "réglage fin"),
    ("mutable default",                 "valeur mutable par défaut"),
    ("hide from repr",                  "masquer de repr"),
    ("class attribute",                 "attribut de classe"),
    ("post-init processing",            "traitement post-init"),
    ("faster, leaner",                  "plus rapide, plus léger"),
    ("Writing",                         "Écriture"),
    ("Reading the whole file",          "Lecture du fichier entier"),
    ("Reading line by line",            "Lecture ligne par ligne"),
    ("list of strings",                 "liste de chaînes"),
    ("Appending",                       "Ajout en fin"),
    ("Binary mode",                     "Mode binaire"),
    ("File position",                   "Position dans le fichier"),
    ("Open modes",                      "Modes d'ouverture"),
    ("read (default)",                  "lecture (par défaut)"),
    ("write (create / overwrite)",      "écriture (créer / écraser)"),
    ("append at the end",               "ajouter à la fin"),
    ("create new (error if exists)",    "créer (erreur si existe)"),
    ("binary read",                     "lecture binaire"),
    ("read and write",                  "lecture et écriture"),
    ("file in memory",                  "fichier en mémoire"),
    ("Write to file",                   "Écrire dans un fichier"),
    ("Read from file",                  "Lire depuis un fichier"),
    ("String ↔ object",                 "Chaîne ↔ objet"),
    ("Custom encoder",                  "Encodeur personnalisé"),
    ("Write",                           "Écriture"),
    ("Read",                            "Lecture"),
    ("Never load pickle from untrusted sources",
        "Ne chargez jamais pickle depuis une source non fiable"),
    ("Building paths",                  "Construction de chemins"),
    ("Attributes",                      "Attributs"),
    ("Checks",                          "Vérifications"),
    ("Read / write",                    "Lecture / écriture"),
    ("Make directories",                "Créer des dossiers"),
    ("Glob",                            "Glob"),
    ("Iterate a directory",             "Parcourir un dossier"),
    ("Rename / remove",                 "Renommer / supprimer"),
    ("delete file",                     "supprimer le fichier"),
    ("Working with extensions",         "Manipulation des extensions"),
    ("Basic structure",                 "Structure de base"),
    ("Division error",                  "Erreur de division"),
    ("Type or value",                   "Type ou valeur"),
    ("Unknown error",                   "Erreur inconnue"),
    ("All good!",                       "Tout va bien !"),
    ("Always runs",                     "S'exécute toujours"),
    ("Exception hierarchy",             "Hiérarchie des exceptions"),
    ("Re-raising",                      "Relance"),
    ("Caught, re-raising",              "Attrapé, on relance"),
    ("Exception chaining",              "Chaînage d'exceptions"),
    ("Suppressing exceptions",          "Suppression d'exceptions"),
    ("won't fail",                      "ne plantera pas"),
    ("Real-world example",              "Exemple concret"),
    ("Simple custom exception",         "Exception personnalisée simple"),
    ("Validation failure",              "Échec de validation"),
    ("Resource not found",              "Ressource non trouvée"),
    ("Handling",                        "Traitement"),
    ("Exception with context",          "Exception avec contexte"),
    ("Configuration error",             "Erreur de configuration"),
    ("Import styles",                   "Styles d'import"),
    ("entire module",                   "module entier"),
    ("submodule",                       "sous-module"),
    ("specific names",                  "noms spécifiques"),
    ("alias",                           "alias"),
    ("Relative imports (inside a package)",
        "Imports relatifs (à l'intérieur d'un paquet)"),
    ("public API",                      "API publique"),
    ("In mymodule.py",                  "Dans mymodule.py"),
    ("Package layout",                  "Structure du paquet"),
    ("Package layout",                  "Disposition du paquet"),
    ("makes the dir a package",         "transforme le dossier en paquet"),
    ("Modern standard",                 "Standard moderne"),
    ("Dynamic import",                  "Import dynamique"),
    ("Check whether a module exists",   "Vérifier qu'un module existe"),
    ("OS operations",                   "Opérations système"),
    ("current directory",               "dossier courant"),
    ("change directory",                "changer de dossier"),
    ("Environment",                     "Environnement"),
    ("File ops",                        "Opérations fichier"),
    ("delete a file",                   "supprimer un fichier"),
    ("list of names",                   "liste des noms"),
    ("File info",                       "Infos du fichier"),
    ("size in bytes",                   "taille en octets"),
    ("Run a command",                   "Lancer une commande"),
    ("Standard streams",                "Flux standards"),
    ("an error message",                "un message d'erreur"),
    ("module search paths",             "chemins de recherche de modules"),
    ("prepend a path",                  "ajouter un chemin en tête"),
    ("exit with code 0 (success)",      "quitter avec le code 0 (succès)"),
    ("hostname",                        "nom de l'hôte"),
    ("date math",                       "arithmétique de dates"),
    ("Days until New Year",             "Jours avant le Nouvel An"),
    ("Time zones (Python 3.9+)",        "Fuseaux horaires (Python 3.9+)"),
    ("Precise timer",                   "Chronomètre précis"),
    ("Format codes",                    "Codes de formatage"),
    ("year",                            "année"),
    ("month",                           "mois"),
    ("hour",                            "heure"),
    ("minute",                          "minute"),
    ("second",                          "seconde"),
    ("weekday name",                    "nom du jour"),
    ("month name",                      "nom du mois"),
    ("microseconds",                    "microsecondes"),
    ("join iterables",                  "joindre des itérables"),
    ("cartesian product",               "produit cartésien"),
    ("combinations and permutations",   "combinaisons et permutations"),
    ("grouping (input must be sorted!)", "regroupement (l'entrée doit être triée !)"),
    ("slice an iterator",               "trancher un itérateur"),
    ("memoize results",                 "mémoïser les résultats"),
    ("fast despite recursion",          "rapide malgré la récursion"),
    ("fix some arguments",              "fixer certains arguments"),
    ("fold",                            "réduction"),
    ("fill in comparison operators",    "complète les opérateurs de comparaison"),
    ("are generated automatically",     "sont générés automatiquement"),
    ("reproducible",                    "reproductible"),
    ("one element",                     "un élément"),
    ("with replacement",                "avec remise"),
    ("unique",                          "unique"),
    ("in-place shuffle",                "mélange sur place"),
    ("Normal distribution",             "Loi normale"),
    ("Cryptographic random",            "Aléa cryptographique"),
    ("Searching",                       "Recherche"),
    ("first match",                     "première correspondance"),
    ("checks the start of the string",  "vérifie le début de la chaîne"),
    ("all matches as a list",           "toutes les correspondances en liste"),
    ("iterator of Match objects",       "itérateur d'objets Match"),
    ("Replacing",                       "Remplacement"),
    ("Replace via callable",            "Remplacement via callable"),
    ("Splitting",                       "Découpage"),
    ("Groups",                          "Groupes"),
    ("Named groups",                    "Groupes nommés"),
    ("Compilation",                     "Compilation"),
    ("capitalized words",               "mots avec majuscule"),
    ("Flags",                           "Drapeaux"),
    ("case-insensitive",                "insensible à la casse"),
    ("on each line",                    "sur chaque ligne"),
    ("Common patterns",                 "Motifs courants"),
    ("for I/O (network, files)",        "pour les E/S (réseau, fichiers)"),
    ("Manual control",                  "Contrôle manuel"),
    ("wait for completion",             "attendre la fin"),
    ("Subclassing Thread",              "Sous-classer Thread"),
    ("Lock",                            "Verrou"),
    ("Other primitives",                "Autres primitives"),
    ("modern API",                      "API moderne"),
    ("keeps order",                     "préserve l'ordre"),
    ("returns Future",                  "retourne Future"),
    ("for CPU-heavy code",              "pour le code intensif CPU"),
    ("IMPORTANT on Windows/macOS",      "IMPORTANT sur Windows/macOS"),
    ("Queue between processes",         "File entre processus"),
    ("done signal",                     "signal de fin"),
    ("response as a dict",              "réponse en dict"),
    ("response as text",                "réponse en texte"),
    ("Query params",                    "Paramètres de requête"),
    ("JSON body",                       "Corps JSON"),
    ("Form data",                       "Données de formulaire"),
    ("Headers / auth",                  "En-têtes / auth"),
    ("Basic Auth",                      "Authentification basique"),
    ("Timeout / errors",                "Timeout / erreurs"),
    ("seconds",                         "secondes"),
    ("raises on 4xx/5xx",               "lève sur 4xx/5xx"),
    ("Timed out",                       "Délai dépassé"),
    ("Connection failed",               "Connexion échouée"),
    ("Session — connection reuse",      "Session — réutilisation de connexion"),
    ("same TCP connection",             "même connexion TCP"),
    ("Streaming download",              "Téléchargement en streaming"),
    ("Form upload",                     "Téléversement de formulaire"),
    ("Inspecting",                      "Inspection"),
    ("Selecting data",                  "Sélection de données"),
    ("column",                          "colonne"),
    ("several columns",                 "plusieurs colonnes"),
    ("row by label",                    "ligne par label"),
    ("rows by position",                "lignes par position"),
    ("single cell",                     "cellule unique"),
    ("Filtering",                       "Filtrage"),
    ("Grouping",                        "Regroupement"),
    ("Missing values",                  "Valeurs manquantes"),
    ("Creating arrays",                 "Création de tableaux"),
    ("zeros",                           "zéros"),
    ("ones",                            "uns"),
    ("identity matrix",                 "matrice identité"),
    ("random in",                       "aléatoire dans"),
    ("Reshape",                         "Reformatage"),
    ("transpose",                       "transposée"),
    ("Math (element-wise)",             "Math (élément par élément)"),
    ("Aggregations",                    "Agrégations"),
    ("by columns",                      "par colonnes"),
    ("by rows",                         "par lignes"),
    ("Linear algebra",                  "Algèbre linéaire"),
    ("matrix multiplication",           "multiplication matricielle"),
    ("determinant",                     "déterminant"),
    ("inverse",                         "inverse"),
    ("eigen values",                    "valeurs propres"),
    ("Basic coroutine",                 "Coroutine de base"),
    ("doesn't block the event loop",    "ne bloque pas la boucle d'événements"),
    ("Run",                             "Exécution"),
    ("Parallel execution (gather)",     "Exécution parallèle (gather)"),
    ("Run all CONCURRENTLY",            "Lancer tout EN PARALLÈLE"),
    ("Done in",                         "Fait en"),
    ("Tasks",                           "Tâches"),
    ("Tasks scheduled",                 "Tâches planifiées"),
    ("Do something else while tasks run",
        "Faire autre chose pendant les tâches"),
    ("Wait for results",                "Attendre les résultats"),
    ("Timeout",                         "Délai d'attente"),
    ("Async generator",                 "Générateur async"),
    ("Async context manager",           "Gestionnaire de contexte async"),
    ("Connection opened",               "Connexion ouverte"),
    ("Connection closed",               "Connexion fermée"),
    ("Flatten a nested list",           "Aplatir une liste imbriquée"),
    ("Unique items, preserving order",  "Éléments uniques, ordre préservé"),
    ("Group by key",                    "Regrouper par clé"),
    ("Invert a dict",                   "Inverser un dict"),
    ("Merge two lists into a dict",     "Fusionner deux listes en dict"),
    ("Transpose a matrix",              "Transposer une matrice"),
    ("Sliding windows",                 "Fenêtres glissantes"),
    ("Find duplicates",                 "Trouver les doublons"),
    ("Efficient",                       "Efficace"),
    ("Safe nested-dict access",         "Accès sûr à un dict imbriqué"),
    ("Chunk a list",                    "Découper une liste en morceaux"),
    ("Sort by multiple keys",           "Trier par plusieurs clés"),
    ("by age then name",                "par âge puis nom"),
    ("Cached property",                 "Propriété mise en cache"),
    ("computed once",                   "calculé une fois"),
    ("Singleton alternative",           "Alternative au singleton"),
    ("Naming",                          "Nommage"),
    ("Avoid common pitfalls",           "Éviter les pièges courants"),
    ("Mutable default argument",        "Argument par défaut mutable"),
    ("is shared between calls",         "est partagé entre les appels"),
    ("Correct",                         "Correct"),
    ("Comparison via",                  "Comparaison via"),
    ("Catching everything",             "Attraper tout"),
    ("catches even SystemExit",         "attrape même SystemExit"),
    ("Specific exceptions",             "Exceptions spécifiques"),
    ("Pythonic style",                  "Style pythonique"),
    ("Use enumerate instead of range(len())",
        "Utilisez enumerate au lieu de range(len())"),
    ("Use zip for parallel iteration",  "Utilisez zip pour itérer en parallèle"),
    ("Use any/all",                     "Utilisez any/all"),
    ("There are positives",             "Il y en a des positifs"),
    ("EAFP rather than LBYL",           "EAFP plutôt que LBYL"),
    ("or simply",                       "ou simplement"),
    ("Basic tests",                     "Tests basiques"),
    ("Parametrize",                     "Paramétrer"),
    ("Testing exceptions",              "Tester les exceptions"),
    ("Cannot divide by zero",           "Impossible de diviser par zéro"),
    ("Fixtures",                        "Fixtures"),
    ("Scoped fixture",                  "Fixture avec portée"),
    ("Mock object",                     "Objet Mock"),
    ("Running",                         "Exécution"),
    ("all tests",                       "tous les tests"),
    ("one file",                        "un fichier"),
    ("verbose",                         "verbeux"),
    ("only tests with",                 "seulement les tests avec"),
    ("coverage",                        "couverture"),
    # Common short words / fragments. Перенесены в конец, чтобы не
    # перехватывать длинные фразы.
    ("default",                         "défaut"),
    ("descending",                      "décroissant"),
    ("by 2nd item",                     "par le 2e élément"),
    ("Hi, ",                            "Salut, "),
    ("Hello",                           "Bonjour"),
    ("Number of occurrences",           "Nombre d'occurrences"),
    ("number of occurrences",           "nombre d'occurrences"),
    ("number of",                       "nombre de"),
    ("Sum",                             "Somme"),
    ("Sum: ",                           "Somme : "),
    ("Counter arithmetic",              "Arithmétique de Counter"),
    ("top-3",                           "top 3"),
    ("to end",                          "à la fin"),
    ("to start",                        "au début"),
    ("Always runs",                     "S'exécute toujours"),
]


def _translate_code_to_fr(code: str) -> str:
    """Заменяет английские комментарии на французские в коде секции.

    Только строки-комментарии (начинающиеся с ``#``) и текст внутри
    строковых литералов в скобках :class:`f"..."` оставляем.
    Идентификаторы и ключевые слова не трогаем — иначе сломаем код.
    """
    out_lines = []
    for line in code.split("\n"):
        stripped = line.lstrip()
        # Переводим только строки, у которых видимая часть — комментарий.
        if stripped.startswith("#"):
            new_line = line
            for en, fr in _EN_FR_PHRASES:
                new_line = new_line.replace(en, fr)
            out_lines.append(new_line)
        else:
            out_lines.append(line)
    return "\n".join(out_lines)


# Применяем перевод комментариев ко всем секциям, у которых
# есть английская версия. Если для секции нет EN-кода, оставляем
# оригинал (русский).
for _ru_title, _fr_patch in list(_FR.items()):
    _en_patch = SECTION_OVERRIDES["en"].get(_ru_title, {})
    _en_code = _en_patch.get("code")
    if _en_code:
        _fr_patch.setdefault("code", _translate_code_to_fr(_en_code))


# ── Multi-language data registration ────────────────────────
# Python data was defined above as SECTIONS / VIDEOS / QUIZ.
# Регистрируем его и контент остальных языков.

LANGUAGES_DATA["python"] = {
    "sections": SECTIONS,
    "videos":   VIDEOS,
    "quiz":     QUIZ,
}


def _q(ru, en, fr):
    """Helper for trilingual question/title text in language packs."""
    return {"ru": ru, "en": en, "fr": fr}


# ── JavaScript ──────────────────────────────────────────────
JS_SECTIONS = [
    {
        "tab": "Основы",
        "title": "JS: Variables & Types",
        "tags": ["let", "const", "var", "types"],
        "description": (
            "JavaScript — динамически типизированный язык. "
            "let — переменная с блочной областью, const — неизменяемая привязка, "
            "var — устаревшее объявление с функциональной областью."
        ),
        "code": '''\
// ── Variables ─────────────────────────────────
let count = 42;
const PI = 3.14159;
var legacy = "old style";

// ── Primitive types ───────────────────────────
let s = "hello";          // string
let n = 3.14;             // number
let big = 9007199254740993n;  // bigint
let yes = true;            // boolean
let nothing = null;        // null
let und;                   // undefined
let id = Symbol("id");     // symbol

// ── Template literals ─────────────────────────
const name = "Alice";
console.log(`Hello, ${name}! 1 + 2 = ${1 + 2}`);

// ── Type checks ───────────────────────────────
console.log(typeof s);          // "string"
console.log(Array.isArray([])); // true

// ── Conversion ────────────────────────────────
Number("42");      // 42
String(123);       // "123"
Boolean(0);        // false
parseInt("10px");  // 10
''',
    },
    {
        "tab": "Функции",
        "title": "JS: Functions & Arrow",
        "tags": ["function", "arrow", "callback"],
        "description": (
            "Функции в JS — объекты первого класса. "
            "Стрелочные функции имеют лексический this и краткий синтаксис."
        ),
        "code": '''\
// ── Function declaration ──────────────────────
function add(a, b) {
    return a + b;
}

// ── Function expression ───────────────────────
const sub = function(a, b) { return a - b; };

// ── Arrow function ────────────────────────────
const mul = (a, b) => a * b;
const square = x => x * x;

// ── Default & rest ────────────────────────────
function greet(name = "World", ...tags) {
    return `Hello, ${name}! Tags: ${tags.join(", ")}`;
}
console.log(greet("Alice", "js", "dev"));

// ── Destructuring args ────────────────────────
function showUser({ name, age = 18 }) {
    console.log(`${name}, ${age}`);
}
showUser({ name: "Bob" });

// ── Higher-order ──────────────────────────────
[1, 2, 3]
    .map(x => x * 2)        // [2, 4, 6]
    .filter(x => x > 2)     // [4, 6]
    .reduce((a, b) => a + b, 0); // 10
''',
    },
    {
        "tab": "Структуры данных",
        "title": "JS: Arrays & Objects",
        "tags": ["array", "object", "destructuring"],
        "description": (
            "Массивы и объекты — основные структуры данных. "
            "Современный JS поддерживает деструктуризацию и spread."
        ),
        "code": '''\
// ── Arrays ────────────────────────────────────
const fruits = ["apple", "banana", "cherry"];
fruits.push("date");
fruits.unshift("avocado");
const last = fruits.pop();
fruits.includes("apple");
fruits.indexOf("banana");

for (const f of fruits) console.log(f);
fruits.forEach((f, i) => console.log(i, f));

// ── Spread / rest ─────────────────────────────
const more = [...fruits, "elderberry"];
const [first, second, ...rest] = fruits;

// ── Objects ───────────────────────────────────
const user = {
    name: "Alice",
    age: 30,
    greet() { return `Hi, ${this.name}`; },
};

const { name, age } = user;
const updated = { ...user, age: 31 };

Object.keys(user);
Object.values(user);
Object.entries(user);

// ── Map & Set ─────────────────────────────────
const m = new Map();
m.set("a", 1).set("b", 2);
const s = new Set([1, 2, 2, 3]);
''',
    },
    {
        "tab": "Asyncio",
        "title": "JS: Promises & async/await",
        "tags": ["promise", "async", "await", "fetch"],
        "description": (
            "Promises представляют будущие значения. "
            "async/await — синтаксический сахар для работы с ними."
        ),
        "code": '''\
// ── Creating a promise ────────────────────────
const wait = (ms) => new Promise(res => setTimeout(res, ms));

fetch("https://api.github.com/users/python")
    .then(r => r.json())
    .then(data => console.log(data.login))
    .catch(err => console.error(err));

// ── async / await ─────────────────────────────
async function loadUser(name) {
    try {
        const r = await fetch(`https://api.github.com/users/${name}`);
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return await r.json();
    } catch (e) {
        console.error("Failed:", e);
        return null;
    }
}

// ── Parallel ─────────────────────────────────
const [u1, u2] = await Promise.all([
    loadUser("python"),
    loadUser("microsoft"),
]);

// ── Async iteration ──────────────────────────
async function* counter() {
    for (let i = 0; i < 3; i++) {
        await wait(100);
        yield i;
    }
}
for await (const n of counter()) console.log(n);
''',
    },
]

JS_VIDEOS = [
    {"topic": "tab_basics", "channel": "freeCodeCamp",
     "duration": "3h 26m", "level": "beginner",
     "title": _q("JavaScript для начинающих", "JavaScript for beginners",
                 "JavaScript pour débutants"),
     "url": "https://www.youtube.com/watch?v=PkZNo7MFNFg"},
    {"topic": "tab_functions", "channel": "Fireship",
     "duration": "12m", "level": "beginner",
     "title": _q("JS функции за 12 минут", "JS functions in 12 minutes",
                 "Fonctions JS en 12 min"),
     "url": "https://www.youtube.com/watch?v=gigtS_5KOqo"},
    {"topic": "tab_data", "channel": "Web Dev Simplified",
     "duration": "20m", "level": "intermediate",
     "title": _q("Массивы JS — продвинутые методы",
                 "JS arrays — advanced methods",
                 "Tableaux JS — méthodes avancées"),
     "url": "https://www.youtube.com/watch?v=R8rmfD9Y5-c"},
    {"topic": "tab_async", "channel": "Fireship",
     "duration": "12m", "level": "intermediate",
     "title": _q("async/await за 12 минут", "async/await in 12 minutes",
                 "async/await en 12 min"),
     "url": "https://www.youtube.com/watch?v=vn3tm0quoqE"},
]

JS_QUIZ = {
    "easy": [
        {"q": _q("Какой результат `typeof null` ?",
                 "What does `typeof null` return?",
                 "Que retourne `typeof null` ?"),
         "options": ["null", "object", "undefined", "Error"], "answer": 1},
        {"q": _q("Как объявить константу в JS?",
                 "How do you declare a constant?",
                 "Comment déclarer une constante ?"),
         "options": ["var", "let", "const", "final"], "answer": 2},
        {"q": _q("Что выведет `[1,2,3].length` ?",
                 "What does `[1,2,3].length` print?",
                 "Que vaut `[1,2,3].length` ?"),
         "options": ["2", "3", "undefined", "Error"], "answer": 1},
        {"q": _q("Какой оператор для строгого равенства?",
                 "Which operator is strict equality?",
                 "Quel opérateur pour l'égalité stricte ?"),
         "options": ["==", "===", "=", "<=>"], "answer": 1},
        {"q": _q("Как добавить элемент в конец массива?",
                 "How to push an item to the end of an array?",
                 "Comment ajouter un élément à la fin d'un tableau ?"),
         "options": [".push()", ".add()", ".append()", ".insert()"], "answer": 0},
    ],
    "medium": [
        {"q": _q("Что выведет `[1,2,3].map(x => x*2)` ?",
                 "What does `[1,2,3].map(x => x*2)` return?",
                 "Que retourne `[1,2,3].map(x => x*2)` ?"),
         "options": ["[1,2,3]", "[2,4,6]", "6", "undefined"], "answer": 1},
        {"q": _q("Что такое замыкание (closure)?",
                 "What is a closure?",
                 "Qu'est-ce qu'une fermeture ?"),
         "options": [
             "Удаление переменной",
             "Функция, помнящая свою лексическую область",
             "Закрытое соединение с сервером",
             "Класс без public методов",
         ], "answer": 1},
        {"q": _q("Что вернёт `JSON.parse('null')` ?",
                 "What does `JSON.parse('null')` return?",
                 "Que retourne `JSON.parse('null')` ?"),
         "options": ["null", "undefined", "\"null\"", "Error"], "answer": 0},
        {"q": _q("Как объявить класс в JS?",
                 "How do you declare a class in JS?",
                 "Comment déclarer une classe en JS ?"),
         "options": ["class Foo {}", "function class Foo()", "struct Foo {}", "type Foo = {}"], "answer": 0},
        {"q": _q("Что делает `...args` в сигнатуре функции?",
                 "What does `...args` do?",
                 "Que fait `...args` ?"),
         "options": [
             "Игнорирует аргументы",
             "Собирает остаток аргументов в массив",
             "Распаковывает массив",
             "Создаёт generator",
         ], "answer": 1},
    ],
    "hard": [
        {"q": _q("Что выведет `console.log(0.1 + 0.2 === 0.3)` ?",
                 "What does `console.log(0.1 + 0.2 === 0.3)` print?",
                 "Que produit `console.log(0.1 + 0.2 === 0.3)` ?"),
         "options": ["true", "false", "NaN", "Error"], "answer": 1},
        {"q": _q("Что такое event loop?",
                 "What is the event loop?",
                 "Qu'est-ce que la boucle d'événements ?"),
         "options": [
             "Ошибка сборщика мусора",
             "Механизм асинхронного выполнения задач",
             "Цикл while внутри функции",
             "Тип Promise",
         ], "answer": 1},
        {"q": _q("Что вернёт `[] + []` ?",
                 "What does `[] + []` return?",
                 "Que retourne `[] + []` ?"),
         "options": ["[]", "\"\"", "0", "Error"], "answer": 1},
        {"q": _q("Какой тип у `function* gen()` ?",
                 "What kind of function is `function* gen()` ?",
                 "Quel type est `function* gen()` ?"),
         "options": [
             "Async function",
             "Generator function",
             "Constructor",
             "Arrow function",
         ], "answer": 1},
        {"q": _q("Что делает Object.freeze(obj) ?",
                 "What does Object.freeze(obj) do?",
                 "Que fait Object.freeze(obj) ?"),
         "options": [
             "Удаляет объект",
             "Делает объект неизменяемым (поверхностно)",
             "Сериализует в JSON",
             "Блокирует событие",
         ], "answer": 1},
    ],
}

LANGUAGES_DATA["js"] = {"sections": JS_SECTIONS, "videos": JS_VIDEOS, "quiz": JS_QUIZ}


# ── TypeScript ──────────────────────────────────────────────
TS_SECTIONS = [
    {
        "tab": "Основы",
        "title": "TS: Types & Interfaces",
        "tags": ["type", "interface", "generics"],
        "description": (
            "TypeScript добавляет в JS статическую типизацию. "
            "Типы и интерфейсы описывают форму данных и контракты."
        ),
        "code": '''\
// ── Primitive types ───────────────────────────
let count: number = 42;
let name: string = "Alice";
let ok: boolean = true;
let ids: number[] = [1, 2, 3];
let pair: [string, number] = ["age", 30];

// ── Union & literal types ─────────────────────
type Status = "idle" | "loading" | "done" | "error";
let s: Status = "idle";

let id: string | number;
id = 42;
id = "abc";

// ── Interfaces ────────────────────────────────
interface User {
    id: number;
    name: string;
    email?: string;
    readonly createdAt: Date;
}

const u: User = {
    id: 1, name: "Bob",
    createdAt: new Date(),
};

// ── Type aliases & intersections ──────────────
type Point = { x: number; y: number };
type Named = { name: string };
type NamedPoint = Point & Named;

// ── Generics ──────────────────────────────────
function first<T>(arr: T[]): T | undefined {
    return arr[0];
}
const n = first<number>([1, 2, 3]);

// ── Utility types ─────────────────────────────
type PartialUser = Partial<User>;
type ReadonlyUser = Readonly<User>;
type NameOnly = Pick<User, "name">;
''',
    },
    {
        "tab": "ООП",
        "title": "TS: Classes & Decorators",
        "tags": ["class", "decorator", "abstract"],
        "description": (
            "Классы в TS поддерживают модификаторы доступа, "
            "абстрактные методы, дженерики и декораторы."
        ),
        "code": '''\
class Account {
    private balance: number = 0;
    constructor(public readonly owner: string) {}

    deposit(amount: number): void {
        this.balance += amount;
    }

    get value(): number {
        return this.balance;
    }
}

const a = new Account("Alice");
a.deposit(100);
console.log(a.value);

abstract class Shape {
    abstract area(): number;
    describe(): string {
        return `Area = ${this.area()}`;
    }
}

class Circle extends Shape {
    constructor(private r: number) { super(); }
    area(): number { return Math.PI * this.r ** 2; }
}

interface Serializable {
    toJSON(): object;
}

class Note implements Serializable {
    constructor(public text: string) {}
    toJSON() { return { text: this.text }; }
}

class Stack<T> {
    private items: T[] = [];
    push(x: T) { this.items.push(x); }
    pop(): T | undefined { return this.items.pop(); }
}
''',
    },
]

TS_VIDEOS = [
    {"topic": "tab_basics", "channel": "Fireship",
     "duration": "12m", "level": "beginner",
     "title": _q("TypeScript за 100 секунд", "TypeScript in 100 seconds",
                 "TypeScript en 100 secondes"),
     "url": "https://www.youtube.com/watch?v=zQnBQ4tB3ZA"},
    {"topic": "tab_oop", "channel": "Net Ninja",
     "duration": "15m", "level": "intermediate",
     "title": _q("Классы и интерфейсы в TS",
                 "Classes and interfaces in TS",
                 "Classes et interfaces en TS"),
     "url": "https://www.youtube.com/watch?v=hltK1aDgKPM"},
    {"topic": "tab_basics", "channel": "Matt Pocock",
     "duration": "60m", "level": "advanced",
     "title": _q("TS Generics — мастер-класс",
                 "TS Generics — masterclass",
                 "TS Generics — masterclass"),
     "url": "https://www.youtube.com/watch?v=nViEqpgwxHE"},
]

TS_QUIZ = {
    "easy": [
        {"q": _q("Какой тип у `let x: string`?", "What's the type of `let x: string`?",
                 "Quel est le type de `let x: string` ?"),
         "options": ["any", "string", "String", "char"], "answer": 1},
        {"q": _q("Как пометить поле необязательным?", "How to mark a field as optional?",
                 "Comment marquer un champ optionnel ?"),
         "options": ["field!", "field?", "?field", "field??"], "answer": 1},
        {"q": _q("Что делает union `string | number`?", "What does the union `string | number` do?",
                 "Que fait l'union `string | number` ?"),
         "options": ["Только строка", "Только число", "Любое из двух", "Их пересечение"], "answer": 2},
        {"q": _q("Какой ключ. слово для интерфейса?", "Which keyword declares an interface?",
                 "Quel mot-clé déclare une interface ?"),
         "options": ["type", "interface", "struct", "shape"], "answer": 1},
        {"q": _q("Что значит `readonly` ?", "What does `readonly` mean?",
                 "Que signifie `readonly` ?"),
         "options": [
             "Поле только для чтения", "Поле скрыто",
             "Поле обязательно", "Поле статическое",
         ], "answer": 0},
    ],
    "medium": [
        {"q": _q("Что делает `Partial<T>` ?", "What does `Partial<T>` do?",
                 "Que fait `Partial<T>` ?"),
         "options": [
             "Делает все поля required",
             "Делает все поля optional",
             "Делает T readonly", "Удаляет лишние поля",
         ], "answer": 1},
        {"q": _q("Какие типы могут быть union'ом?", "Which types can form a union?",
                 "Quels types peuvent former une union ?"),
         "options": ["Только примитивы", "Только классы", "Любые типы", "Только литералы"], "answer": 2},
        {"q": _q("Что вернёт `keyof { a: 1; b: 2 }` ?", "What is `keyof { a: 1; b: 2 }`?",
                 "Que vaut `keyof { a: 1; b: 2 }` ?"),
         "options": ["1 | 2", "\"a\" | \"b\"", "string", "any"], "answer": 1},
        {"q": _q("Что такое generic `<T>` ?", "What is a generic `<T>`?",
                 "Qu'est-ce qu'un générique `<T>` ?"),
         "options": ["Параметр-тип", "Параметр-значение", "Аннотация комментария", "Имя класса"], "answer": 0},
        {"q": _q("Что делает `as const` ?", "What does `as const` do?",
                 "Que fait `as const` ?"),
         "options": [
             "Делает значение immutable + literal types",
             "Объявляет const переменную",
             "Запрещает любой тип",
             "Создаёт interface",
         ], "answer": 0},
    ],
    "hard": [
        {"q": _q("Что делает conditional type `T extends U ? A : B`?",
                 "What does `T extends U ? A : B` do?",
                 "Que fait `T extends U ? A : B` ?"),
         "options": [
             "Если T ⊆ U → A, иначе B", "Цикл for",
             "Объединение типов", "Проверка во время выполнения",
         ], "answer": 0},
        {"q": _q("Что такое discriminated union?",
                 "What is a discriminated union?",
                 "Qu'est-ce qu'une discriminated union ?"),
         "options": [
             "Union с общим литеральным полем для сужения",
             "Тип-функция", "Дженерик ограничения", "Класс-наследник",
         ], "answer": 0},
        {"q": _q("Что значит `infer` ?", "What does `infer` mean?",
                 "Que signifie `infer` ?"),
         "options": [
             "Объявить generic",
             "Извлечь тип внутри conditional type",
             "Преобразовать в any", "Создать union",
         ], "answer": 1},
        {"q": _q("Что такое mapped type?", "What is a mapped type?",
                 "Qu'est-ce qu'un mapped type ?"),
         "options": [
             "Тип, итерирующийся по ключам другого",
             "Объект-ключ-значение", "Map в стандартной библиотеке",
             "Декоратор класса",
         ], "answer": 0},
        {"q": _q("unknown vs any?", "unknown vs any?",
                 "unknown vs any ?"),
         "options": [
             "unknown — безопаснее, требует сужения",
             "Они одинаковые",
             "any требует assert, unknown — нет",
             "unknown — алиас для never",
         ], "answer": 0},
    ],
}

LANGUAGES_DATA["ts"] = {"sections": TS_SECTIONS, "videos": TS_VIDEOS, "quiz": TS_QUIZ}


# ── C++ ─────────────────────────────────────────────────────
CPP_SECTIONS = [
    {
        "tab": "Основы",
        "title": "C++: Hello & Variables",
        "tags": ["iostream", "auto", "types"],
        "description": (
            "C++ — компилируемый язык со статической типизацией. "
            "Современный C++ (11/14/17/20) предлагает auto, range-for, lambda."
        ),
        "code": '''\
#include <iostream>
#include <string>

int main() {
    int count = 42;
    double pi = 3.14159;
    auto name = std::string("Alice");
    bool ok = true;

    std::cout << "Hello, " << name << "!\\n";
    std::cout << "count = " << count << ", pi = " << pi << '\\n';

    const int MAX = 100;
    constexpr double TAU = 2 * 3.14159;

    auto x = 42;
    auto y = 3.14;
    auto s = "hello";

    return 0;
}
''',
    },
    {
        "tab": "Структуры данных",
        "title": "C++: STL Containers",
        "tags": ["vector", "map", "stl"],
        "description": (
            "Стандартная библиотека C++ предоставляет контейнеры: "
            "vector, map, set, deque и алгоритмы (sort, find и т.д.)."
        ),
        "code": '''\
#include <iostream>
#include <vector>
#include <map>
#include <set>
#include <algorithm>

int main() {
    std::vector<int> nums = {3, 1, 4, 1, 5, 9, 2, 6};
    nums.push_back(5);
    nums.pop_back();

    for (auto n : nums) {
        std::cout << n << ' ';
    }
    std::cout << '\\n';

    std::sort(nums.begin(), nums.end());

    std::map<std::string, int> ages;
    ages["Alice"] = 30;
    ages["Bob"]   = 25;
    for (const auto& [name, age] : ages) {
        std::cout << name << ": " << age << '\\n';
    }

    std::set<int> unique = {3, 1, 4, 1, 5};

    auto it = std::find(nums.begin(), nums.end(), 4);
    if (it != nums.end()) {
        std::cout << "found\\n";
    }
    return 0;
}
''',
    },
    {
        "tab": "ООП",
        "title": "C++: Classes & Smart Pointers",
        "tags": ["class", "raii", "smart-ptr"],
        "description": (
            "Современный C++ использует RAII и smart pointers вместо ручного "
            "управления памятью."
        ),
        "code": '''\
#include <iostream>
#include <memory>
#include <vector>
#include <string>

class Animal {
public:
    Animal(std::string name) : name_(std::move(name)) {}
    virtual ~Animal() = default;
    virtual std::string speak() const = 0;
    const std::string& name() const { return name_; }
private:
    std::string name_;
};

class Dog : public Animal {
public:
    using Animal::Animal;
    std::string speak() const override { return "Woof!"; }
};

class Cat : public Animal {
public:
    using Animal::Animal;
    std::string speak() const override { return "Meow!"; }
};

int main() {
    std::unique_ptr<Animal> d = std::make_unique<Dog>("Rex");
    std::cout << d->name() << ": " << d->speak() << '\\n';

    std::shared_ptr<Animal> c = std::make_shared<Cat>("Kitty");
    auto c2 = c;

    std::vector<std::unique_ptr<Animal>> zoo;
    zoo.push_back(std::make_unique<Dog>("Buddy"));
    zoo.push_back(std::make_unique<Cat>("Whiskers"));
    for (const auto& a : zoo) {
        std::cout << a->name() << ": " << a->speak() << '\\n';
    }
    return 0;
}
''',
    },
]

CPP_VIDEOS = [
    {"topic": "tab_basics", "channel": "The Cherno",
     "duration": "10m", "level": "beginner",
     "title": _q("C++ за 10 минут", "C++ in 10 minutes",
                 "C++ en 10 minutes"),
     "url": "https://www.youtube.com/watch?v=18c3MTX0PK0"},
    {"topic": "tab_data", "channel": "freeCodeCamp",
     "duration": "5h", "level": "intermediate",
     "title": _q("STL — полный курс", "STL — full course",
                 "STL — cours complet"),
     "url": "https://www.youtube.com/watch?v=8jLOx1hD3_o"},
    {"topic": "tab_oop", "channel": "The Cherno",
     "duration": "20m", "level": "intermediate",
     "title": _q("Smart Pointers в C++", "Smart Pointers in C++",
                 "Smart Pointers en C++"),
     "url": "https://www.youtube.com/watch?v=UOB7-B2MfwA"},
]

CPP_QUIZ = {
    "easy": [
        {"q": _q("Какой заголовок для cout?", "Which header provides cout?",
                 "Quel en-tête fournit cout ?"),
         "options": ["<stdio.h>", "<iostream>", "<string>", "<fstream>"], "answer": 1},
        {"q": _q("Что делает `auto x = 42;` ?", "What does `auto x = 42;` do?",
                 "Que fait `auto x = 42;` ?"),
         "options": [
             "x — int (тип выводится)", "Ошибка компиляции",
             "x — std::auto", "x — string",
         ], "answer": 0},
        {"q": _q("Какой контейнер аналог list в Python?",
                 "Which container is closest to a Python list?",
                 "Quel conteneur ressemble à une liste Python ?"),
         "options": ["std::list", "std::array", "std::vector", "std::deque"], "answer": 2},
        {"q": _q("Что выведет `5 / 2` если оба int?",
                 "What does `5 / 2` print when both int?",
                 "Que produit `5 / 2` avec des int ?"),
         "options": ["2.5", "2", "3", "Error"], "answer": 1},
        {"q": _q("Какой ключ. слово для константы времени компиляции?",
                 "Keyword for compile-time constant?",
                 "Mot-clé pour constante de compilation ?"),
         "options": ["const", "constexpr", "static", "final"], "answer": 1},
    ],
    "medium": [
        {"q": _q("Что делает std::move?", "What does std::move do?",
                 "Que fait std::move ?"),
         "options": [
             "Перемещает память физически",
             "Кастует в rvalue для move-семантики",
             "Удаляет объект", "Копирует значение",
         ], "answer": 1},
        {"q": _q("В чём разница vector и array?",
                 "Difference between vector and array?",
                 "Différence entre vector et array ?"),
         "options": [
             "vector динамический, array фиксированный",
             "Они одинаковые",
             "array быстрее в любом случае",
             "vector только для строк",
         ], "answer": 0},
        {"q": _q("Какой деструктор у unique_ptr?",
                 "How does unique_ptr destruct its content?",
                 "Comment unique_ptr libère son contenu ?"),
         "options": [
             "Автоматически при выходе из области",
             "Никогда — это leak",
             "Нужен явный delete",
             "Только через .release()",
         ], "answer": 0},
        {"q": _q("Что значит `override` ?", "What does `override` mean?",
                 "Que signifie `override` ?"),
         "options": [
             "Помечает виртуальный метод-перегрузку",
             "Отменяет наследование",
             "Запрещает копирование", "Делает метод приватным",
         ], "answer": 0},
        {"q": _q("Что такое RAII?", "What is RAII?", "Qu'est-ce que RAII ?"),
         "options": [
             "Resource Acquisition Is Initialization",
             "Real-time Asynchronous Interface",
             "Random Access Internal Iterator",
             "Recursive Array Index",
         ], "answer": 0},
    ],
    "hard": [
        {"q": _q("Что делает шаблон `template<typename T> T f(T)` ?",
                 "What does `template<typename T> T f(T)` do?",
                 "Que fait `template<typename T> T f(T)` ?"),
         "options": [
             "Объявляет шаблон функции",
             "Динамическая диспетчеризация",
             "Создаёт класс", "Запрещает наследование",
         ], "answer": 0},
        {"q": _q("Что выведет:\\n```\\nint a=1;\\nint& r=a;\\nr=5;\\n// std::cout<<a;\\n```",
                 "Same code with int& reference, what prints a?",
                 "Code avec int&, que vaut a ?"),
         "options": ["1", "5", "0", "Error"], "answer": 1},
        {"q": _q("Что такое SFINAE?", "What is SFINAE?", "Qu'est-ce que SFINAE ?"),
         "options": [
             "Substitution Failure Is Not An Error",
             "Static Function Inline Annotation Error",
             "Stream Fast Input Allocation",
             "Symbol Free Internal Argument",
         ], "answer": 0},
        {"q": _q("Разница struct и class в C++?",
                 "struct vs class in C++?",
                 "struct vs class en C++ ?"),
         "options": [
             "Только видимость по умолчанию (public/private)",
             "struct не поддерживает методы",
             "struct нельзя наследовать",
             "Они полностью разные",
         ], "answer": 0},
        {"q": _q("Что вернёт `std::string{} == \"\"` ?",
                 "What does `std::string{} == \"\"` return?",
                 "Que retourne `std::string{} == \"\"` ?"),
         "options": ["true", "false", "0", "Error"], "answer": 0},
    ],
}

LANGUAGES_DATA["cpp"] = {"sections": CPP_SECTIONS, "videos": CPP_VIDEOS, "quiz": CPP_QUIZ}


# ── Java ────────────────────────────────────────────────────
JAVA_SECTIONS = [
    {
        "tab": "Основы",
        "title": "Java: Hello & Variables",
        "tags": ["main", "system", "types"],
        "description": (
            "Java — статически типизированный объектно-ориентированный язык на JVM. "
            "Точка входа — public static void main(String[] args)."
        ),
        "code": '''\
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, World!");

        int    count = 42;
        long   big   = 1_000_000_000_000L;
        double pi    = 3.14159;
        char   c     = 'A';
        boolean ok   = true;

        String name = "Alice";
        String hi = String.format("Hi, %s! Age: %d", name, 30);
        System.out.println(hi);

        var inferred = "type inferred";
        var nums = new int[]{1, 2, 3};

        System.out.println(7 / 2);
        System.out.println(7 / 2.0);
    }
}
''',
    },
    {
        "tab": "ООП",
        "title": "Java: Classes & Inheritance",
        "tags": ["class", "extends", "interface"],
        "description": (
            "Java — чисто объектно-ориентированный язык. "
            "Классы поддерживают наследование, абстрактные методы и интерфейсы."
        ),
        "code": '''\
abstract class Animal {
    private final String name;
    Animal(String name) { this.name = name; }
    public String getName() { return name; }
    public abstract String speak();
    @Override
    public String toString() {
        return name + " says " + speak();
    }
}

class Dog extends Animal {
    public Dog(String name) { super(name); }
    @Override public String speak() { return "Woof!"; }
}

class Cat extends Animal {
    public Cat(String name) { super(name); }
    @Override public String speak() { return "Meow!"; }
}

interface Trainable {
    void train(String trick);
    default void praise() { System.out.println("Good boy!"); }
}

class Poodle extends Dog implements Trainable {
    public Poodle(String name) { super(name); }
    @Override
    public void train(String trick) {
        System.out.println(getName() + " learns " + trick);
    }
}

public class Main {
    public static void main(String[] args) {
        Animal[] zoo = { new Dog("Rex"), new Cat("Kitty"),
                         new Poodle("Coco") };
        for (Animal a : zoo) {
            System.out.println(a);
        }
    }
}
''',
    },
    {
        "tab": "Структуры данных",
        "title": "Java: Collections",
        "tags": ["list", "map", "stream"],
        "description": (
            "java.util предоставляет List, Map, Set и т.д. "
            "Stream API позволяет функционально обрабатывать коллекции."
        ),
        "code": '''\
import java.util.*;
import java.util.stream.*;

public class Demo {
    public static void main(String[] args) {
        List<String> fruits = new ArrayList<>(
            List.of("apple", "banana", "cherry"));
        fruits.add("date");
        fruits.remove("banana");

        Map<String, Integer> ages = new HashMap<>();
        ages.put("Alice", 30);
        ages.put("Bob", 25);
        ages.forEach((name, age) ->
            System.out.println(name + ": " + age));

        Set<Integer> unique = new HashSet<>(
            Arrays.asList(1, 2, 2, 3));

        List<Integer> evens = Stream.of(1, 2, 3, 4, 5, 6)
            .filter(n -> n % 2 == 0)
            .map(n -> n * n)
            .collect(Collectors.toList());

        int sum = IntStream.rangeClosed(1, 100).sum();
    }
}
''',
    },
]

JAVA_VIDEOS = [
    {"topic": "tab_basics", "channel": "freeCodeCamp",
     "duration": "12h", "level": "beginner",
     "title": _q("Java — полный курс для начинающих",
                 "Java — full course for beginners",
                 "Java — cours complet débutant"),
     "url": "https://www.youtube.com/watch?v=xk4_1vDrzzo"},
    {"topic": "tab_oop", "channel": "Telusko",
     "duration": "20m", "level": "beginner",
     "title": _q("Java ООП за 20 минут", "Java OOP in 20 minutes",
                 "POO Java en 20 min"),
     "url": "https://www.youtube.com/watch?v=BSVKUk58K6U"},
    {"topic": "tab_data", "channel": "Amigoscode",
     "duration": "30m", "level": "intermediate",
     "title": _q("Stream API в Java", "Stream API in Java",
                 "Stream API en Java"),
     "url": "https://www.youtube.com/watch?v=VNovNwIhVrU"},
]

JAVA_QUIZ = {
    "easy": [
        {"q": _q("Точка входа Java-программы?", "Java program entry point?",
                 "Point d'entrée Java ?"),
         "options": [
             "static void main()",
             "public static void main(String[] args)",
             "function main()", "void start()",
         ], "answer": 1},
        {"q": _q("Что выведет `System.out.println(7/2)` ?",
                 "What does `System.out.println(7/2)` print?",
                 "Que produit `System.out.println(7/2)` ?"),
         "options": ["3.5", "3", "4", "Error"], "answer": 1},
        {"q": _q("Какой тип у `boolean` ?", "What's the type of boolean?",
                 "Quel est le type de boolean ?"),
         "options": ["примитив", "класс", "интерфейс", "enum"], "answer": 0},
        {"q": _q("Какой ключ. слово для наследования?",
                 "Which keyword inherits a class?",
                 "Quel mot-clé pour hériter ?"),
         "options": ["inherits", "extends", "implements", "uses"], "answer": 1},
        {"q": _q("Где String хранятся?", "Where are String literals stored?",
                 "Où sont stockés les String literals ?"),
         "options": ["В стеке", "В String pool", "В куче напрямую", "На диске"], "answer": 1},
    ],
    "medium": [
        {"q": _q("Какой интерфейс реализует HashMap?",
                 "What interface does HashMap implement?",
                 "Quelle interface HashMap implémente ?"),
         "options": ["List", "Map", "Set", "Queue"], "answer": 1},
        {"q": _q("Что такое generic List<String>?",
                 "What is a generic List<String>?",
                 "Qu'est-ce qu'un List<String> générique ?"),
         "options": [
             "Список любого типа",
             "Список с проверкой типа на компиляции",
             "Алиас для ArrayList", "Только для String",
         ], "answer": 1},
        {"q": _q("Что такое `final` у класса?",
                 "What does `final` mean for a class?",
                 "Que signifie `final` sur une classe ?"),
         "options": [
             "Класс нельзя инстанциировать",
             "От класса нельзя наследоваться",
             "Все методы статические", "Класс синглтон",
         ], "answer": 1},
        {"q": _q("Что делает `@Override`?", "What does `@Override` do?",
                 "Que fait `@Override` ?"),
         "options": [
             "Помечает переопределение метода",
             "Делает метод abstract",
             "Запрещает переопределение", "Делает поле final",
         ], "answer": 0},
        {"q": _q("Класс для функциональной обработки?",
                 "Class for fluent data processing?",
                 "Classe pour traitement fluide ?"),
         "options": ["Stream", "List", "Optional", "Iterator"], "answer": 0},
    ],
    "hard": [
        {"q": _q("Что такое JIT?", "What is JIT?", "Qu'est-ce que JIT ?"),
         "options": [
             "Just-In-Time компиляция байткода",
             "Java Internal Tool",
             "JVM Initialization Time",
             "Joint Iteration Tracker",
         ], "answer": 0},
        {"q": _q("Разница `==` и `.equals()` для String?",
                 "Difference between `==` and `.equals()` for String?",
                 "Différence entre `==` et `.equals()` pour String ?"),
         "options": [
             "== сравнивает ссылки, equals — содержимое",
             "Они идентичны", "equals быстрее", "== только для null",
         ], "answer": 0},
        {"q": _q("Что такое thread-safe collection?",
                 "What is a thread-safe collection?",
                 "Qu'est-ce qu'une collection thread-safe ?"),
         "options": [
             "Безопасная для многопоточного доступа",
             "Хранится в одном потоке",
             "Только immutable", "ArrayList",
         ], "answer": 0},
        {"q": _q("Что вернёт `Integer.valueOf(127) == Integer.valueOf(127)` ?",
                 "Same in EN", "Idem en FR ?"),
         "options": ["true", "false", "Error", "depends"], "answer": 0},
        {"q": _q("Что такое sealed class (Java 17)?",
                 "What is a sealed class (Java 17)?",
                 "Qu'est-ce qu'une sealed class (Java 17) ?"),
         "options": [
             "Класс с явно указанным списком наследников",
             "Окончательный класс final",
             "Класс с private конструктором",
             "Анонимный класс",
         ], "answer": 0},
    ],
}

LANGUAGES_DATA["java"] = {"sections": JAVA_SECTIONS, "videos": JAVA_VIDEOS, "quiz": JAVA_QUIZ}


# ── Go ──────────────────────────────────────────────────────
GO_SECTIONS = [
    {
        "tab": "Основы",
        "title": "Go: Hello & Types",
        "tags": ["package", "func", "types"],
        "description": (
            "Go — компилируемый язык от Google. Минималистичный синтаксис, "
            "встроенная конкурентность через goroutines."
        ),
        "code": '''\
package main

import (
    "fmt"
    "strconv"
)

func main() {
    var name string = "Alice"
    age := 30
    const pi = 3.14159

    var x int = 42
    var y float64 = 3.14
    var ok bool = true
    var s string = "hello"

    fmt.Println("Hi,", name, age)
    fmt.Printf("x=%d y=%.2f ok=%t s=%q\\n", x, y, ok, s)

    n, err := strconv.Atoi("42")
    if err != nil {
        fmt.Println("parse error:", err)
        return
    }
    fmt.Println(n * 2)

    fmt.Println(divmod(10, 3))
}

func divmod(a, b int) (int, int) {
    return a / b, a % b
}
''',
    },
    {
        "tab": "Asyncio",
        "title": "Go: Goroutines & Channels",
        "tags": ["go", "channel", "concurrency"],
        "description": (
            "Goroutines — лёгкие потоки выполнения. "
            "Channels — типизированный обмен данными между ними."
        ),
        "code": '''\
package main

import (
    "fmt"
    "sync"
    "time"
)

func worker(id int, wg *sync.WaitGroup) {
    defer wg.Done()
    fmt.Printf("worker %d start\\n", id)
    time.Sleep(time.Millisecond * 100)
    fmt.Printf("worker %d done\\n", id)
}

func main() {
    var wg sync.WaitGroup
    for i := 0; i < 3; i++ {
        wg.Add(1)
        go worker(i, &wg)
    }
    wg.Wait()

    ch := make(chan int, 3)
    go func() {
        for i := 0; i < 3; i++ {
            ch <- i * i
        }
        close(ch)
    }()
    for v := range ch {
        fmt.Println("got", v)
    }

    c1, c2 := make(chan string), make(chan string)
    go func() { time.Sleep(50 * time.Millisecond); c1 <- "one" }()
    go func() { time.Sleep(80 * time.Millisecond); c2 <- "two" }()
    for i := 0; i < 2; i++ {
        select {
        case msg1 := <-c1:
            fmt.Println("got", msg1)
        case msg2 := <-c2:
            fmt.Println("got", msg2)
        }
    }
}
''',
    },
]

GO_VIDEOS = [
    {"topic": "tab_basics", "channel": "freeCodeCamp",
     "duration": "7h", "level": "beginner",
     "title": _q("Go — полный курс", "Go — full course",
                 "Go — cours complet"),
     "url": "https://www.youtube.com/watch?v=YS4e4q9oBaU"},
    {"topic": "tab_async", "channel": "JustForFunc",
     "duration": "11m", "level": "intermediate",
     "title": _q("Goroutines и каналы", "Goroutines and channels",
                 "Goroutines et channels"),
     "url": "https://www.youtube.com/watch?v=f6kdp27TYZs"},
]

GO_QUIZ = {
    "easy": [
        {"q": _q("Какой ключ. слово для пакета?",
                 "Which keyword declares a package?",
                 "Quel mot-clé déclare un paquet ?"),
         "options": ["module", "package", "namespace", "library"], "answer": 1},
        {"q": _q("Точка входа в Go-программе?",
                 "Go program entry point?", "Point d'entrée Go ?"),
         "options": ["start()", "main()", "init()", "Run()"], "answer": 1},
        {"q": _q("Как создать срез?", "How to create a slice?",
                 "Comment créer un slice ?"),
         "options": ["[]int{}", "Array<int>", "list[int]", "{int}"], "answer": 0},
        {"q": _q("Какой результат `len(\"hello\")` ?",
                 "What is `len(\"hello\")` ?",
                 "Que vaut `len(\"hello\")` ?"),
         "options": ["4", "5", "6", "Error"], "answer": 1},
        {"q": _q("Какое значение по умолчанию у int?",
                 "Default value of int?",
                 "Valeur par défaut d'un int ?"),
         "options": ["nil", "0", "undefined", "garbage"], "answer": 1},
    ],
    "medium": [
        {"q": _q("Чем `:=` отличается от `=` ?",
                 "Difference between `:=` and `=`?",
                 "Différence entre `:=` et `=` ?"),
         "options": [
             ":= объявляет и присваивает",
             "Они идентичны",
             ":= только для глобальных",
             "= для каналов",
         ], "answer": 0},
        {"q": _q("Как запустить goroutine?", "How to start a goroutine?",
                 "Comment lancer une goroutine ?"),
         "options": [
             "go funcName()", "thread funcName()",
             "spawn funcName()", "async funcName()",
         ], "answer": 0},
        {"q": _q("Что значит `chan int` ?", "What is `chan int` ?",
                 "Qu'est-ce que `chan int` ?"),
         "options": [
             "Канал, передающий int",
             "Список int", "Указатель на int", "Строка из int",
         ], "answer": 0},
        {"q": _q("Что делает `defer` ?", "What does `defer` do?",
                 "Que fait `defer` ?"),
         "options": [
             "Откладывает вызов до выхода из функции",
             "Запускает goroutine",
             "Создаёт горутину-демон", "Импортирует модуль",
         ], "answer": 0},
        {"q": _q("Что делает `range` по слайсу?",
                 "What does `range` do over a slice?",
                 "Que fait `range` sur un slice ?"),
         "options": [
             "Возвращает индекс и значение",
             "Возвращает только значение",
             "Создаёт диапазон чисел", "Сортирует слайс",
         ], "answer": 0},
    ],
    "hard": [
        {"q": _q("Что произойдёт при чтении из закрытого канала?",
                 "Reading from a closed channel returns?",
                 "Lire un channel fermé retourne ?"),
         "options": [
             "Panic", "Нулевое значение типа",
             "nil", "Блокируется навсегда",
         ], "answer": 1},
        {"q": _q("Что такое interface{} (или any) в Go?",
                 "What is interface{} (or any)?",
                 "Qu'est-ce que interface{} (ou any) ?"),
         "options": [
             "Пустой интерфейс — любой тип",
             "Только структуры", "Указатель на nil",
             "Только встроенные типы",
         ], "answer": 0},
        {"q": _q("Разница slice и array в Go?",
                 "slice vs array in Go?",
                 "slice vs array en Go ?"),
         "options": [
             "Slice — динамическая обёртка над array",
             "Array быстрее всегда",
             "Они одинаковые", "Slice только для строк",
         ], "answer": 0},
        {"q": _q("Что делает sync.WaitGroup ?",
                 "What does sync.WaitGroup do?",
                 "Que fait sync.WaitGroup ?"),
         "options": [
             "Ждёт завершения набора goroutines",
             "Запускает их параллельно",
             "Создаёт новый канал", "Ограничивает память",
         ], "answer": 0},
        {"q": _q("Что такое goroutine leak?",
                 "What is a goroutine leak?",
                 "Qu'est-ce qu'une fuite de goroutine ?"),
         "options": [
             "Goroutine, которая никогда не завершается",
             "Утечка памяти у канала",
             "Сборщик не доходит до неё",
             "Закрытый main",
         ], "answer": 0},
    ],
}

LANGUAGES_DATA["go"] = {"sections": GO_SECTIONS, "videos": GO_VIDEOS, "quiz": GO_QUIZ}


# ── Rust ────────────────────────────────────────────────────
RUST_SECTIONS = [
    {
        "tab": "Основы",
        "title": "Rust: Hello & Variables",
        "tags": ["fn", "let", "mut"],
        "description": (
            "Rust — системный язык со строгой системой владения памятью. "
            "По умолчанию переменные иммутабельны."
        ),
        "code": '''\
fn main() {
    let x = 42;
    // x = 10;          // ← ошибка компиляции

    let mut y = 5;
    y += 1;
    println!("y = {}", y);

    let count: i32 = 100;
    let pi: f64 = 3.14159;
    let ok: bool = true;
    let s: &str = "hello";
    let owned: String = String::from("world");

    let pair: (i32, f64) = (1, 2.0);
    let arr: [i32; 3] = [1, 2, 3];

    println!("Hi, {}! Pi = {:.2}", owned, pi);

    let n = 5;
    let n = n + 1;
    let n = n * 2;
    println!("n = {}", n);
}
''',
    },
    {
        "tab": "ООП",
        "title": "Rust: Ownership & Structs",
        "tags": ["ownership", "struct", "enum"],
        "description": (
            "Владение и заимствование — ключевые концепции Rust. "
            "Структуры и enum — основные строительные блоки."
        ),
        "code": '''\
struct User {
    name: String,
    age:  u32,
}

impl User {
    fn new(name: &str, age: u32) -> Self {
        User { name: name.to_string(), age }
    }
    fn greet(&self) -> String {
        format!("Hello, {}!", self.name)
    }
}

enum Shape {
    Circle(f64),
    Rectangle(f64, f64),
}

impl Shape {
    fn area(&self) -> f64 {
        match self {
            Shape::Circle(r)         => std::f64::consts::PI * r * r,
            Shape::Rectangle(w, h)   => w * h,
        }
    }
}

fn main() {
    let u = User::new("Alice", 30);
    println!("{}", u.greet());

    let s = String::from("hello");
    let len = take_borrow(&s);
    println!("len of '{}' = {}", s, len);

    match "42".parse::<i32>() {
        Ok(n)  => println!("got {}", n),
        Err(e) => println!("err {}", e),
    }

    let shapes = vec![
        Shape::Circle(5.0),
        Shape::Rectangle(3.0, 4.0),
    ];
    for s in &shapes {
        println!("area = {:.2}", s.area());
    }
}

fn take_borrow(s: &String) -> usize { s.len() }
''',
    },
]

RUST_VIDEOS = [
    {"topic": "tab_basics", "channel": "Let's Get Rusty",
     "duration": "8m", "level": "beginner",
     "title": _q("Rust за 100 секунд", "Rust in 100 seconds",
                 "Rust en 100 secondes"),
     "url": "https://www.youtube.com/watch?v=5C_HPTJg5ek"},
    {"topic": "tab_oop", "channel": "Let's Get Rusty",
     "duration": "20m", "level": "intermediate",
     "title": _q("Ownership и Borrowing", "Ownership and Borrowing",
                 "Ownership et Borrowing"),
     "url": "https://www.youtube.com/watch?v=VFIOSWy93H0"},
]

RUST_QUIZ = {
    "easy": [
        {"q": _q("Какой ключ. слово для функции?",
                 "Which keyword declares a function?",
                 "Quel mot-clé déclare une fonction ?"),
         "options": ["function", "fn", "def", "func"], "answer": 1},
        {"q": _q("Какие переменные в Rust по умолчанию?",
                 "Variables in Rust are by default…?",
                 "Les variables Rust sont par défaut…?"),
         "options": ["mutable", "immutable", "global", "static"], "answer": 1},
        {"q": _q("Какой макрос для печати?",
                 "Which macro is used for printing?",
                 "Quel macro pour imprimer ?"),
         "options": ["print()", "println!", "echo!", "puts!"], "answer": 1},
        {"q": _q("Что такое &str?", "What is &str?", "Qu'est-ce que &str ?"),
         "options": [
             "Срез строки (string slice)",
             "Указатель на String",
             "Тип-функция", "Только ASCII",
         ], "answer": 0},
        {"q": _q("Какой ключ. слово для изменяемой переменной?",
                 "Which keyword for mutable variable?",
                 "Quel mot-clé pour mutable ?"),
         "options": ["var", "mut", "let mut", "letmut"], "answer": 2},
    ],
    "medium": [
        {"q": _q("Что такое ownership?", "What is ownership?",
                 "Qu'est-ce que l'ownership ?"),
         "options": [
             "Концепция владения значением",
             "Привилегия root",
             "Указатель", "Только для String",
         ], "answer": 0},
        {"q": _q("Что значит `&` перед типом?",
                 "What does `&` before a type mean?",
                 "Que signifie `&` avant un type ?"),
         "options": [
             "Заимствование (borrow)",
             "Указатель C", "Битовое И", "Pointer arithmetic",
         ], "answer": 0},
        {"q": _q("Что вернёт Option<T>?", "What does Option<T> represent?",
                 "Que représente Option<T> ?"),
         "options": [
             "Some(T) или None", "Только Some",
             "Указатель на T", "Тип-сумму с ошибкой",
         ], "answer": 0},
        {"q": _q("Что такое match?", "What is match?",
                 "Qu'est-ce que match ?"),
         "options": [
             "Полное сопоставление с образцом",
             "Цикл", "Тип", "Макрос",
         ], "answer": 0},
        {"q": _q("Что такое trait?", "What is a trait?",
                 "Qu'est-ce qu'un trait ?"),
         "options": [
             "Аналог интерфейса",
             "Тип-сумма", "Структура", "Атрибут",
         ], "answer": 0},
    ],
    "hard": [
        {"q": _q("Что такое lifetime 'a ?", "What is a lifetime 'a ?",
                 "Qu'est-ce qu'une lifetime 'a ?"),
         "options": [
             "Аннотация для проверки заимствований",
             "Время жизни в секундах",
             "Версия Rust", "Имя функции",
         ], "answer": 0},
        {"q": _q("Что произойдёт после move?",
                 "What happens after move?",
                 "Que devient une variable après move ?"),
         "options": [
             "Старую нельзя использовать",
             "Создаётся копия",
             "Ошибка времени выполнения",
             "Ничего не меняется",
         ], "answer": 0},
        {"q": _q("Что такое Box<T>?", "What is Box<T>?",
                 "Qu'est-ce que Box<T> ?"),
         "options": [
             "Указатель с ownership на куче",
             "Стек-аллокация",
             "Массив T", "Алиас Vec<T>",
         ], "answer": 0},
        {"q": _q("Send vs Sync?", "Send vs Sync?", "Send vs Sync ?"),
         "options": [
             "Маркер-trait'ы для безопасности потоков",
             "Каналы", "Атрибуты", "Макросы",
         ], "answer": 0},
        {"q": _q("Что такое unsafe { ... } ?",
                 "What does unsafe { ... } mean?",
                 "Que signifie unsafe { ... } ?"),
         "options": [
             "Блок, где можно нарушать гарантии безопасности",
             "Объявление ошибки",
             "Запуск GC", "Только для async",
         ], "answer": 0},
    ],
}

LANGUAGES_DATA["rust"] = {"sections": RUST_SECTIONS, "videos": RUST_VIDEOS, "quiz": RUST_QUIZ}


# ── C ───────────────────────────────────────────────────────
C_SECTIONS = [
    {
        "tab": "Основы",
        "title": "C: Hello & Variables",
        "tags": ["printf", "types", "main"],
        "description": (
            "C — низкоуровневый компилируемый язык с ручным управлением памятью. "
            "Точка входа — int main(void). Стандарт C99/C11/C17 рекомендуется."
        ),
        "code": '''\
#include <stdio.h>
#include <stdint.h>

int main(void) {
    /* ── Variables ──────────────────────────── */
    int    count = 42;
    long   big   = 1000000L;
    double pi    = 3.14159;
    char   c     = 'A';

    /* ── Output ─────────────────────────────── */
    printf("Hello, World!\\n");
    printf("count = %d, pi = %.2f, ch = %c\\n", count, pi, c);

    /* ── Input ──────────────────────────────── */
    /* int n;
       scanf("%d", &n); */

    /* ── Const ──────────────────────────────── */
    const double TAU = 2 * 3.14159;

    /* ── Fixed-width integers (C99) ─────────── */
    uint32_t a = 0xDEADBEEF;
    int64_t  b = -1;

    /* ── Arrays ─────────────────────────────── */
    int arr[5] = {1, 2, 3, 4, 5};
    for (int i = 0; i < 5; i++) {
        printf("%d ", arr[i]);
    }
    printf("\\n");

    return 0;
}
''',
    },
    {
        "tab": "Структуры данных",
        "title": "C: Pointers & Memory",
        "tags": ["pointer", "malloc", "free"],
        "description": (
            "Указатели — основа C. malloc/free выделяют и освобождают память "
            "динамически. Каждый malloc должен иметь парный free."
        ),
        "code": '''\
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void increment(int *p) {
    *p += 1;
}

int main(void) {
    /* ── Basic pointer ──────────────────────── */
    int x = 10;
    int *px = &x;
    printf("x = %d, *px = %d\\n", x, *px);
    increment(px);
    printf("after increment: x = %d\\n", x);

    /* ── Pointer arithmetic ─────────────────── */
    int arr[3] = {10, 20, 30};
    int *p = arr;
    printf("%d %d %d\\n", *p, *(p + 1), *(p + 2));

    /* ── Dynamic allocation ─────────────────── */
    int n = 5;
    int *buf = (int *)malloc(n * sizeof(int));
    if (buf == NULL) {
        fprintf(stderr, "out of memory\\n");
        return 1;
    }
    for (int i = 0; i < n; i++) buf[i] = i * i;
    for (int i = 0; i < n; i++) printf("%d ", buf[i]);
    printf("\\n");
    free(buf);

    /* ── Strings (char arrays) ──────────────── */
    char name[32];
    strcpy(name, "Alice");
    printf("Hi, %s! len = %zu\\n", name, strlen(name));

    return 0;
}
''',
    },
    {
        "tab": "ООП",
        "title": "C: Structs & Function Pointers",
        "tags": ["struct", "typedef", "function-pointer"],
        "description": (
            "В C нет классов, но struct + typedef + указатели на функции "
            "позволяют моделировать «методы» и полиморфизм вручную."
        ),
        "code": '''\
#include <stdio.h>

/* ── Struct ─────────────────────────────────── */
typedef struct {
    char name[32];
    int  age;
} Person;

void person_print(const Person *p) {
    printf("%s, %d years\\n", p->name, p->age);
}

/* ── Function pointer ──────────────────────── */
typedef int (*BinOp)(int, int);

int add(int a, int b) { return a + b; }
int mul(int a, int b) { return a * b; }

int apply(BinOp op, int a, int b) {
    return op(a, b);
}

int main(void) {
    Person p = {.name = "Alice", .age = 30};
    person_print(&p);

    BinOp ops[] = {add, mul};
    const char *names[] = {"add", "mul"};
    for (int i = 0; i < 2; i++) {
        printf("%s(3, 4) = %d\\n", names[i], apply(ops[i], 3, 4));
    }
    return 0;
}
''',
    },
]

C_VIDEOS = [
    {"topic": "tab_basics", "channel": "freeCodeCamp",
     "duration": "4h", "level": "beginner",
     "title": _q("C — полный курс для начинающих",
                 "C — full course for beginners",
                 "C — cours complet débutant"),
     "url": "https://www.youtube.com/watch?v=KJgsSFOSQv0"},
    {"topic": "tab_data", "channel": "Jacob Sorber",
     "duration": "12m", "level": "intermediate",
     "title": _q("Указатели в C", "Pointers in C", "Pointeurs en C"),
     "url": "https://www.youtube.com/watch?v=2GDiXG4_pRk"},
    {"topic": "tab_oop", "channel": "Eskil Steenberg",
     "duration": "20m", "level": "advanced",
     "title": _q("Имитация ООП в C", "Faking OOP in C", "Simuler la POO en C"),
     "url": "https://www.youtube.com/watch?v=oGPIkGwIqo4"},
]

C_QUIZ = {
    "easy": [
        {"q": _q("Какой заголовок для printf?", "Which header for printf?",
                 "Quel header pour printf ?"),
         "options": ["<stdio.h>", "<iostream>", "<string.h>", "<stdlib.h>"], "answer": 0},
        {"q": _q("Точка входа C-программы?", "C program entry point?",
                 "Point d'entrée C ?"),
         "options": ["start()", "int main(void)", "void Main()", "begin()"], "answer": 1},
        {"q": _q("Какой формат для int в printf?",
                 "Format specifier for int?",
                 "Spécificateur de format pour int ?"),
         "options": ["%s", "%d", "%f", "%c"], "answer": 1},
        {"q": _q("Что вернёт sizeof(int) на 32-bit?",
                 "What is sizeof(int) on 32-bit?",
                 "Que vaut sizeof(int) en 32-bit ?"),
         "options": ["1", "2", "4", "8"], "answer": 2},
        {"q": _q("Как объявить массив 5 int?",
                 "How to declare an array of 5 ints?",
                 "Comment déclarer un tableau de 5 int ?"),
         "options": ["int[5] arr;", "int arr[5];", "array<int,5> arr;", "int arr(5);"], "answer": 1},
    ],
    "medium": [
        {"q": _q("Что такое указатель?", "What is a pointer?",
                 "Qu'est-ce qu'un pointeur ?"),
         "options": [
             "Адрес памяти",
             "Дубликат переменной",
             "Тип данных",
             "Макрос препроцессора",
         ], "answer": 0},
        {"q": _q("Что нужно после malloc?", "What must follow malloc?",
                 "Que faire après malloc ?"),
         "options": [
             "Ничего",
             "free() при выходе",
             "delete",
             "calloc()",
         ], "answer": 1},
        {"q": _q("Что значит NULL?", "What is NULL?", "Qu'est-ce que NULL ?"),
         "options": [
             "Особый указатель «никуда»",
             "Число 1",
             "Тип данных", "Ошибка компилятора",
         ], "answer": 0},
        {"q": _q("Чем `*p` отличается от `p`?",
                 "Difference between `*p` and `p`?",
                 "Différence entre `*p` et `p` ?"),
         "options": [
             "*p — значение, p — адрес",
             "Они идентичны",
             "*p всегда NULL", "p — массив",
         ], "answer": 0},
        {"q": _q("Что делает strlen(\"hello\")?",
                 "What does strlen(\"hello\") return?",
                 "Que retourne strlen(\"hello\") ?"),
         "options": ["4", "5", "6", "Error"], "answer": 1},
    ],
    "hard": [
        {"q": _q("Что такое buffer overflow?",
                 "What is a buffer overflow?",
                 "Qu'est-ce qu'un buffer overflow ?"),
         "options": [
             "Запись за пределы выделенной памяти",
             "Деление на 0",
             "Неопределённое поведение целых",
             "Утечка памяти",
         ], "answer": 0},
        {"q": _q("Что произойдёт при двойном free?",
                 "What happens with double free?",
                 "Que produit un double free ?"),
         "options": [
             "Безопасно",
             "Undefined behavior / crash",
             "Возвращает NULL",
             "free игнорирует",
         ], "answer": 1},
        {"q": _q("Что значит const int *p?",
                 "What is const int *p?",
                 "Que signifie const int *p ?"),
         "options": [
             "Указатель на неизменяемое значение",
             "Неизменяемый указатель",
             "Оба неизменяемые",
             "Ошибка синтаксиса",
         ], "answer": 0},
        {"q": _q("Что такое volatile?", "What is volatile?",
                 "Qu'est-ce que volatile ?"),
         "options": [
             "Запрет оптимизаций чтения переменной",
             "Изменчивый по типу",
             "Аналог const", "Только для float",
         ], "answer": 0},
        {"q": _q("Что вернёт printf(\"%d\", 1/0) ?",
                 "What does printf(\"%d\", 1/0) return?",
                 "Que produit printf(\"%d\", 1/0) ?"),
         "options": [
             "0",
             "INT_MAX",
             "Undefined behavior (compile/run-time)",
             "Infinity",
         ], "answer": 2},
    ],
}

LANGUAGES_DATA["c"] = {"sections": C_SECTIONS, "videos": C_VIDEOS, "quiz": C_QUIZ}


# ── Ruby ────────────────────────────────────────────────────
RUBY_SECTIONS = [
    {
        "tab": "Основы",
        "title": "Ruby: Hello & Variables",
        "tags": ["puts", "variables", "string"],
        "description": (
            "Ruby — динамический интерпретируемый язык с богатым синтаксисом. "
            "Всё — объект, даже nil и числа."
        ),
        "code": '''\
# ── Variables ─────────────────────────────────
count = 42
name = "Alice"
PI = 3.14159        # Constants — capitalized

# ── String interpolation ──────────────────────
puts "Hello, #{name}! 1 + 2 = #{1 + 2}"

# ── Symbols ───────────────────────────────────
status = :active
puts status.to_s    # "active"

# ── Numbers ───────────────────────────────────
puts 7 / 2          # 3 (integer division)
puts 7.0 / 2        # 3.5
puts 2 ** 10        # 1024

# ── Conditionals ──────────────────────────────
age = 20
greeting = if age >= 18
             "adult"
           else
             "minor"
           end

# ── Postfix conditions ────────────────────────
puts "small" if count < 100

# ── Ranges ────────────────────────────────────
(1..5).each { |i| puts i }

# ── Methods ───────────────────────────────────
def greet(name = "World")
    "Hello, #{name}!"
end
puts greet
puts greet("Alice")
''',
    },
    {
        "tab": "Структуры данных",
        "title": "Ruby: Arrays & Hashes",
        "tags": ["array", "hash", "blocks"],
        "description": (
            "Ruby славится выразительными коллекциями и блоками. "
            "Hash — ключ-значение, Array — упорядоченный список."
        ),
        "code": '''\
# ── Arrays ────────────────────────────────────
fruits = ["apple", "banana", "cherry"]
fruits << "date"            # push
fruits.unshift("avocado")
fruits.pop                  # remove last
fruits.first                # "avocado"
fruits.include?("apple")    # true

# ── Block iteration ───────────────────────────
fruits.each { |f| puts f }
fruits.each_with_index do |f, i|
    puts "#{i}: #{f}"
end

# ── Map / select / reduce ─────────────────────
upper = fruits.map(&:upcase)
short = fruits.select { |f| f.length < 6 }
sum = (1..100).reduce(:+)   # 5050

# ── Hashes ────────────────────────────────────
ages = { alice: 30, bob: 25 }
ages[:eve] = 27
ages.each { |name, age| puts "#{name}: #{age}" }

# ── Ranges ────────────────────────────────────
nums = (1..10).to_a
puts nums.last(3).inspect   # [8, 9, 10]

# ── Set ───────────────────────────────────────
require "set"
s = Set.new([1, 2, 2, 3])  # #<Set: {1, 2, 3}>

# ── Splat / destructuring ─────────────────────
a, *rest = [1, 2, 3, 4]
puts a          # 1
puts rest.inspect # [2, 3, 4]
''',
    },
    {
        "tab": "ООП",
        "title": "Ruby: Classes & Modules",
        "tags": ["class", "module", "mixin"],
        "description": (
            "В Ruby всё — объект. Модули используются как mixin'ы для "
            "композиции поведения без наследования."
        ),
        "code": '''\
# ── Class ─────────────────────────────────────
class Animal
    attr_accessor :name, :sound

    def initialize(name, sound)
        @name = name
        @sound = sound
    end

    def speak
        "#{@name} says #{@sound}!"
    end
end

dog = Animal.new("Rex", "Woof")
puts dog.speak
puts dog.name

# ── Inheritance ───────────────────────────────
class Cat < Animal
    def initialize(name)
        super(name, "Meow")
    end
end
puts Cat.new("Kitty").speak

# ── Module as mixin ───────────────────────────
module Trainable
    def train(trick)
        "#{@name} learns #{trick}"
    end
end

class Dog < Animal
    include Trainable
end

d = Dog.new("Buddy", "Woof")
puts d.train("sit")

# ── Class methods (self.) ─────────────────────
class Counter
    @@count = 0
    def self.increment
        @@count += 1
    end
    def self.value
        @@count
    end
end

Counter.increment
Counter.increment
puts Counter.value   # 2
''',
    },
]

RUBY_VIDEOS = [
    {"topic": "tab_basics", "channel": "freeCodeCamp",
     "duration": "3h 35m", "level": "beginner",
     "title": _q("Ruby — полный курс", "Ruby — full course",
                 "Ruby — cours complet"),
     "url": "https://www.youtube.com/watch?v=t_ispmWmdjY"},
    {"topic": "tab_data", "channel": "GoRails",
     "duration": "10m", "level": "intermediate",
     "title": _q("Блоки и итераторы Ruby",
                 "Ruby blocks and iterators",
                 "Blocs et itérateurs Ruby"),
     "url": "https://www.youtube.com/watch?v=oIFLaOSU-Cs"},
    {"topic": "tab_oop", "channel": "Net Ninja",
     "duration": "15m", "level": "intermediate",
     "title": _q("ООП в Ruby", "Ruby OOP", "POO en Ruby"),
     "url": "https://www.youtube.com/watch?v=t_ispmWmdjY"},
]

RUBY_QUIZ = {
    "easy": [
        {"q": _q("Как вывести строку в Ruby?",
                 "How to print a line in Ruby?",
                 "Comment afficher une ligne en Ruby ?"),
         "options": ["puts", "echo", "console.log", "print()"], "answer": 0},
        {"q": _q("Какой комментарий в Ruby?",
                 "Comment syntax in Ruby?",
                 "Syntaxe d'un commentaire Ruby ?"),
         "options": ["//", "#", "--", "/* */"], "answer": 1},
        {"q": _q("Как создать массив?", "How to make an array?",
                 "Comment créer un tableau ?"),
         "options": ["[]", "{}", "Array<>", "()"], "answer": 0},
        {"q": _q("Что такое :symbol ?", "What is :symbol ?",
                 "Qu'est-ce que :symbol ?"),
         "options": [
             "Иммутабельная строка-идентификатор",
             "Указатель", "Класс", "Хеш",
         ], "answer": 0},
        {"q": _q("Какой результат `7 / 2` ?",
                 "What is `7 / 2` in Ruby?",
                 "Que vaut `7 / 2` en Ruby ?"),
         "options": ["3.5", "3", "4", "Error"], "answer": 1},
    ],
    "medium": [
        {"q": _q("Что делает `&:upcase` ?",
                 "What does `&:upcase` do?",
                 "Que fait `&:upcase` ?"),
         "options": [
             "Передаёт метод upcase как блок",
             "Создаёт символ",
             "Конкатенация", "Регулярное выражение",
         ], "answer": 0},
        {"q": _q("Что такое attr_accessor?",
                 "What is attr_accessor?",
                 "Qu'est-ce que attr_accessor ?"),
         "options": [
             "Создаёт getter и setter",
             "Только getter",
             "Только setter", "Декоратор",
         ], "answer": 0},
        {"q": _q("Чем `puts` отличается от `print`?",
                 "Difference between puts and print?",
                 "Différence puts vs print ?"),
         "options": [
             "puts добавляет \\n",
             "Они идентичны",
             "print быстрее", "puts только для чисел",
         ], "answer": 0},
        {"q": _q("Что вернёт `(1..3).to_a`?",
                 "What does `(1..3).to_a` return?",
                 "Que retourne `(1..3).to_a` ?"),
         "options": ["[1,2]", "[1,2,3]", "[2,3]", "1..3"], "answer": 1},
        {"q": _q("Что такое модуль (module)?",
                 "What is a module in Ruby?",
                 "Qu'est-ce qu'un module ?"),
         "options": [
             "Контейнер методов и констант для mixin",
             "Класс", "Файл", "Только namespace",
         ], "answer": 0},
    ],
    "hard": [
        {"q": _q("Что такое `method_missing` ?",
                 "What is `method_missing`?",
                 "Qu'est-ce que `method_missing` ?"),
         "options": [
             "Хук, ловящий вызов несуществующего метода",
             "Ошибка времени выполнения",
             "Аналог finally", "Метод базового класса",
         ], "answer": 0},
        {"q": _q("Что значит `frozen?` ?",
                 "What does `frozen?` mean?",
                 "Que signifie `frozen?` ?"),
         "options": [
             "Объект нельзя изменить",
             "Удалён", "Сериализуется", "Закэширован",
         ], "answer": 0},
        {"q": _q("Что такое блок vs Proc vs lambda?",
                 "block vs Proc vs lambda?",
                 "block vs Proc vs lambda ?"),
         "options": [
             "Все — закрытые лексические объекты, отличаются по semantics",
             "Они идентичны",
             "lambda быстрее всего",
             "block — только для итераторов",
         ], "answer": 0},
        {"q": _q("Что такое monkey patching?",
                 "What is monkey patching?",
                 "Qu'est-ce que monkey patching ?"),
         "options": [
             "Динамическое изменение классов",
             "Обезьянье тестирование",
             "Сборщик мусора",
             "Способ дебага",
         ], "answer": 0},
        {"q": _q("Что вернёт `nil.to_s`?",
                 "What does `nil.to_s` return?",
                 "Que retourne `nil.to_s` ?"),
         "options": ["\"nil\"", "\"\"", "nil", "Error"], "answer": 1},
    ],
}

LANGUAGES_DATA["ruby"] = {"sections": RUBY_SECTIONS, "videos": RUBY_VIDEOS, "quiz": RUBY_QUIZ}


# ── Swift ───────────────────────────────────────────────────
SWIFT_SECTIONS = [
    {
        "tab": "Основы",
        "title": "Swift: Hello & Variables",
        "tags": ["let", "var", "optionals"],
        "description": (
            "Swift — современный язык от Apple. Статически типизирован, "
            "выводит типы. let — константа, var — изменяемая."
        ),
        "code": '''\
import Foundation

// ── Variables ────────────────────────────────
let count = 42                  // immutable
var counter = 0                 // mutable
let pi: Double = 3.14159

// ── Strings ──────────────────────────────────
let name = "Alice"
print("Hello, \\(name)!")

let multi = """
Multi-line
string
"""

// ── Optionals ────────────────────────────────
var maybeNumber: Int? = 5
maybeNumber = nil

// ── Optional binding ─────────────────────────
if let n = maybeNumber {
    print("got \\(n)")
} else {
    print("nothing")
}

// ── Nil-coalescing ───────────────────────────
let x = maybeNumber ?? 0

// ── Tuples ───────────────────────────────────
let point = (x: 3, y: 4)
print(point.x, point.y)

// ── Conditionals ─────────────────────────────
let age = 20
let status = age >= 18 ? "adult" : "minor"

// ── Loops ────────────────────────────────────
for i in 1...5 {
    print(i)
}
let evens = (1...10).filter { $0 % 2 == 0 }
''',
    },
    {
        "tab": "Структуры данных",
        "title": "Swift: Arrays, Dicts, Sets",
        "tags": ["array", "dictionary", "set"],
        "description": (
            "Swift коллекции типизированы и поддерживают функциональные операции "
            "map / filter / reduce."
        ),
        "code": '''\
// ── Array ─────────────────────────────────────
var fruits: [String] = ["apple", "banana"]
fruits.append("cherry")
fruits += ["date"]
let first = fruits.first
let count = fruits.count

// Iteration
for f in fruits {
    print(f)
}

// Functional
let upper = fruits.map { $0.uppercased() }
let short = fruits.filter { $0.count < 6 }
let joined = fruits.reduce("") { $0 + $1 + " " }

// ── Dictionary ────────────────────────────────
var ages: [String: Int] = ["Alice": 30, "Bob": 25]
ages["Eve"] = 27
for (name, age) in ages {
    print("\\(name): \\(age)")
}

// ── Set ───────────────────────────────────────
let unique: Set<Int> = [1, 2, 2, 3]   // {1, 2, 3}
let union = Set([1, 2]).union([2, 3]) // {1, 2, 3}

// ── Range / stride ────────────────────────────
let range = 1...10
for n in stride(from: 0, to: 20, by: 5) {
    print(n)   // 0 5 10 15
}

// ── Tuples for multi-return ───────────────────
func minMax(_ a: [Int]) -> (Int, Int)? {
    guard let f = a.first else { return nil }
    return (a.min() ?? f, a.max() ?? f)
}
''',
    },
    {
        "tab": "ООП",
        "title": "Swift: Structs, Classes, Protocols",
        "tags": ["struct", "class", "protocol"],
        "description": (
            "Swift предпочитает structs (value types) классам (reference). "
            "Протоколы — основа для интерфейсов и расширений."
        ),
        "code": '''\
// ── Struct (value type) ───────────────────────
struct Point {
    var x: Double
    var y: Double

    func distance() -> Double {
        return (x*x + y*y).squareRoot()
    }
}

var p = Point(x: 3, y: 4)
print(p.distance())   // 5.0

// ── Class (reference type) ────────────────────
class Animal {
    let name: String
    init(name: String) { self.name = name }
    func speak() -> String { "..." }
}

class Dog: Animal {
    override func speak() -> String { "Woof!" }
}

let d = Dog(name: "Rex")
print("\\(d.name) says \\(d.speak())")

// ── Protocol ──────────────────────────────────
protocol Greetable {
    var greeting: String { get }
    func sayHi()
}

extension Greetable {
    func sayHi() {
        print(greeting)
    }
}

struct Person: Greetable {
    let name: String
    var greeting: String { "Hi, I'm \\(name)" }
}

Person(name: "Alice").sayHi()

// ── Enum with associated values ───────────────
enum Result {
    case success(value: Int)
    case failure(reason: String)
}

let r: Result = .success(value: 42)
switch r {
case .success(let v): print("ok \\(v)")
case .failure(let reason): print("err \\(reason)")
}
''',
    },
]

SWIFT_VIDEOS = [
    {"topic": "tab_basics", "channel": "Sean Allen",
     "duration": "1h", "level": "beginner",
     "title": _q("Swift для начинающих", "Swift for beginners",
                 "Swift pour débutants"),
     "url": "https://www.youtube.com/watch?v=8Xg7E9shq0U"},
    {"topic": "tab_data", "channel": "Hacking with Swift",
     "duration": "20m", "level": "intermediate",
     "title": _q("Коллекции Swift", "Swift collections",
                 "Collections Swift"),
     "url": "https://www.youtube.com/watch?v=PUWrzaTY7sw"},
    {"topic": "tab_oop", "channel": "Sean Allen",
     "duration": "16m", "level": "intermediate",
     "title": _q("Протоколы в Swift", "Swift protocols",
                 "Protocoles Swift"),
     "url": "https://www.youtube.com/watch?v=GTjvr8n_AY8"},
]

SWIFT_QUIZ = {
    "easy": [
        {"q": _q("Какой ключ. слово для константы?",
                 "Which keyword for a constant?",
                 "Quel mot-clé pour une constante ?"),
         "options": ["const", "let", "final", "val"], "answer": 1},
        {"q": _q("Какой ключ. слово для изменяемой?",
                 "Which keyword for a mutable variable?",
                 "Quel mot-clé pour une variable mutable ?"),
         "options": ["mut", "var", "let mut", "let"], "answer": 1},
        {"q": _q("Что такое Optional<T>?",
                 "What is Optional<T>?",
                 "Qu'est-ce que Optional<T> ?"),
         "options": [
             "Тип, который может быть nil",
             "Только nil",
             "Псевдоним T", "Класс",
         ], "answer": 0},
        {"q": _q("Как развернуть Optional?",
                 "How to unwrap an Optional?",
                 "Comment unwrap un Optional ?"),
         "options": ["if let / guard let / ?? / !", "*x", ".unwrap()", "T(x)"], "answer": 0},
        {"q": _q("Какой синтаксис интерполяции строк?",
                 "What's string interpolation syntax?",
                 "Syntaxe d'interpolation des chaînes ?"),
         "options": ["${x}", "\\(x)", "{x}", "%x%"], "answer": 1},
    ],
    "medium": [
        {"q": _q("Чем struct отличается от class?",
                 "Difference struct vs class?",
                 "Différence struct vs class ?"),
         "options": [
             "struct — value type, class — reference",
             "Они идентичны",
             "struct без методов", "class быстрее",
         ], "answer": 0},
        {"q": _q("Что делает guard?", "What does guard do?",
                 "Que fait guard ?"),
         "options": [
             "Ранний выход при невыполнении условия",
             "Защищает от исключений",
             "Создаёт мьютекс", "Рантайм-проверка",
         ], "answer": 0},
        {"q": _q("Что такое extension?",
                 "What is an extension?",
                 "Qu'est-ce qu'une extension ?"),
         "options": [
             "Добавление методов к существующему типу",
             "Декоратор",
             "Класс-наследник", "Протокол",
         ], "answer": 0},
        {"q": _q("Что значит `?.` ?",
                 "What does `?.` mean?",
                 "Que signifie `?.` ?"),
         "options": [
             "Optional chaining",
             "Тернарный оператор",
             "Force unwrap", "Async-операция",
         ], "answer": 0},
        {"q": _q("Чем actor отличается от class?",
                 "How is actor different from class?",
                 "actor vs class ?"),
         "options": [
             "actor сериализует доступ — concurrency-safe",
             "Они идентичны",
             "actor только для UI",
             "actor — устаревшее",
         ], "answer": 0},
    ],
    "hard": [
        {"q": _q("Что такое property wrapper?",
                 "What is a property wrapper?",
                 "Qu'est-ce qu'un property wrapper ?"),
         "options": [
             "Тип, инкапсулирующий доступ к свойству",
             "Декоратор",
             "Класс наследник", "Способ инициализации",
         ], "answer": 0},
        {"q": _q("Что делает `@MainActor` ?",
                 "What does `@MainActor` do?",
                 "Que fait `@MainActor` ?"),
         "options": [
             "Гарантирует выполнение на главном потоке",
             "Создаёт actor",
             "Запрещает async", "Декоратор класса",
         ], "answer": 0},
        {"q": _q("Что такое existential type any P?",
                 "What is `any P` (existential)?",
                 "Qu'est-ce que `any P` (existentiel) ?"),
         "options": [
             "Тип «любой, реализующий протокол P»",
             "Тип-сумма",
             "Класс", "Алиас Self",
         ], "answer": 0},
        {"q": _q("Что вернёт `let x: Int? = nil; x! ` ?",
                 "What is `let x: Int? = nil; x!` ?",
                 "Que produit `let x: Int? = nil; x!` ?"),
         "options": ["0", "nil", "Runtime crash", "Optional(nil)"], "answer": 2},
        {"q": _q("Что такое опциональная цепочка?",
                 "What is optional chaining?",
                 "Qu'est-ce que l'optional chaining ?"),
         "options": [
             "Безопасный доступ к свойствам Optional",
             "Цикл по Optional",
             "Слияние массивов",
             "Только для protocols",
         ], "answer": 0},
    ],
}

LANGUAGES_DATA["swift"] = {"sections": SWIFT_SECTIONS, "videos": SWIFT_VIDEOS, "quiz": SWIFT_QUIZ}


# ── Kotlin ──────────────────────────────────────────────────
KOTLIN_SECTIONS = [
    {
        "tab": "Основы",
        "title": "Kotlin: Hello & Variables",
        "tags": ["val", "var", "fun"],
        "description": (
            "Kotlin — статически типизированный язык от JetBrains, "
            "100% совместим с Java. val — read-only, var — mutable."
        ),
        "code": '''\
// ── Variables ────────────────────────────────
val count = 42        // read-only
var counter = 0       // mutable
counter += 1

val pi: Double = 3.14159

// ── String templates ─────────────────────────
val name = "Alice"
println("Hello, $name! 1 + 2 = ${1 + 2}")

// ── Multi-line ───────────────────────────────
val multi = """
    First line
    Second line
""".trimIndent()

// ── Nullable types ───────────────────────────
var maybeName: String? = "Bob"
maybeName = null

// Safe call & Elvis
val len = maybeName?.length ?: 0

// ── Type inference ───────────────────────────
val x = 1.5    // Double
val s = "hi"   // String

// ── Functions ────────────────────────────────
fun add(a: Int, b: Int): Int = a + b
fun greet(name: String = "World"): String = "Hi, $name!"

println(add(2, 3))
println(greet())
println(greet("Alice"))

// ── When (switch on steroids) ────────────────
fun describe(x: Any): String = when (x) {
    0       -> "zero"
    is Int  -> "int $x"
    is String -> "string of length ${x.length}"
    else    -> "unknown"
}
''',
    },
    {
        "tab": "Структуры данных",
        "title": "Kotlin: Collections",
        "tags": ["list", "map", "set"],
        "description": (
            "Kotlin различает immutable (List/Map/Set) и mutable варианты, "
            "плюс богатый набор функциональных операций."
        ),
        "code": '''\
// ── Lists ─────────────────────────────────────
val readonly: List<Int> = listOf(1, 2, 3)
val mutable = mutableListOf("a", "b")
mutable.add("c")
mutable.removeAt(0)

// ── Maps ─────────────────────────────────────
val ages = mapOf("Alice" to 30, "Bob" to 25)
for ((name, age) in ages) {
    println("$name: $age")
}

val mutableAges = mutableMapOf<String, Int>()
mutableAges["Eve"] = 27

// ── Sets ─────────────────────────────────────
val unique = setOf(1, 2, 2, 3)   // {1, 2, 3}

// ── Functional ───────────────────────────────
val nums = (1..10).toList()
val evens = nums.filter { it % 2 == 0 }
val squares = nums.map { it * it }
val sum = nums.reduce { a, b -> a + b }   // 55

val words = listOf("apple", "banana", "kiwi")
val grouped = words.groupBy { it.first() }
// {a=[apple], b=[banana], k=[kiwi]}

// ── Sequences (lazy) ─────────────────────────
val result = nums.asSequence()
    .map { it * it }
    .filter { it > 10 }
    .take(3)
    .toList()
''',
    },
    {
        "tab": "ООП",
        "title": "Kotlin: Classes & Data classes",
        "tags": ["class", "data-class", "interface"],
        "description": (
            "Kotlin предлагает data class для DTO, sealed class для иерархий, "
            "extension-функции и object для синглтонов."
        ),
        "code": '''\
// ── Class ─────────────────────────────────────
class Person(val name: String, var age: Int) {
    fun greet(): String = "Hi, I'm $name"
}

val p = Person("Alice", 30)
println(p.greet())

// ── Data class ───────────────────────────────
data class User(val id: Int, val name: String)

val u1 = User(1, "Bob")
val u2 = u1.copy(name = "Eve")
println(u1 == User(1, "Bob"))   // true (auto equals)

// ── Inheritance ──────────────────────────────
open class Animal(val name: String) {
    open fun speak() = "..."
}

class Dog(name: String) : Animal(name) {
    override fun speak() = "Woof!"
}

// ── Interface ────────────────────────────────
interface Trainable {
    fun train(trick: String): String
    fun praise() = "Good boy!"   // default implementation
}

class Poodle(name: String) : Animal(name), Trainable {
    override fun speak() = "Yip!"
    override fun train(trick: String) = "$name learns $trick"
}

// ── Sealed class ─────────────────────────────
sealed class Result {
    data class Success(val value: Int) : Result()
    data class Failure(val error: String) : Result()
}

fun describe(r: Result) = when (r) {
    is Result.Success -> "ok ${r.value}"
    is Result.Failure -> "err ${r.error}"
}

// ── Object (singleton) ───────────────────────
object Counter {
    private var count = 0
    fun increment() = ++count
}
println(Counter.increment())
''',
    },
]

KOTLIN_VIDEOS = [
    {"topic": "tab_basics", "channel": "freeCodeCamp",
     "duration": "1h 14m", "level": "beginner",
     "title": _q("Kotlin для начинающих", "Kotlin for beginners",
                 "Kotlin pour débutants"),
     "url": "https://www.youtube.com/watch?v=F9UC9DY-vIU"},
    {"topic": "tab_data", "channel": "Philipp Lackner",
     "duration": "20m", "level": "intermediate",
     "title": _q("Коллекции Kotlin",
                 "Kotlin collections",
                 "Collections Kotlin"),
     "url": "https://www.youtube.com/watch?v=mdLBr9V-yT4"},
    {"topic": "tab_oop", "channel": "Philipp Lackner",
     "duration": "13m", "level": "intermediate",
     "title": _q("Sealed classes в Kotlin",
                 "Sealed classes in Kotlin",
                 "Sealed classes en Kotlin"),
     "url": "https://www.youtube.com/watch?v=YOuC3z4Yp2Y"},
]

KOTLIN_QUIZ = {
    "easy": [
        {"q": _q("Какой ключ. слово для read-only?",
                 "Read-only declaration keyword?",
                 "Mot-clé pour read-only ?"),
         "options": ["const", "let", "val", "final"], "answer": 2},
        {"q": _q("Какой ключ. слово для функции?",
                 "Function declaration keyword?",
                 "Mot-clé pour fonction ?"),
         "options": ["function", "fun", "def", "fn"], "answer": 1},
        {"q": _q("Что значит `String?` ?",
                 "What does `String?` mean?",
                 "Que signifie `String?` ?"),
         "options": [
             "Nullable String",
             "Boolean", "Класс ?", "Generic",
         ], "answer": 0},
        {"q": _q("Какой синтаксис строки-шаблона?",
                 "Template string syntax?",
                 "Syntaxe template string ?"),
         "options": ["${x}", "${x}", "%x%", "{{x}}"], "answer": 0},
        {"q": _q("Как объявить data class?",
                 "How to declare a data class?",
                 "Comment déclarer une data class ?"),
         "options": [
             "data class Foo(...)",
             "@data class",
             "class data Foo", "DataClass Foo",
         ], "answer": 0},
    ],
    "medium": [
        {"q": _q("Что делает Elvis-оператор `?:`?",
                 "What does `?:` (Elvis) do?",
                 "Que fait `?:` (Elvis) ?"),
         "options": [
             "Возвращает правую часть, если левая null",
             "Тернарный оператор",
             "Force unwrap", "Map.get",
         ], "answer": 0},
        {"q": _q("Что значит `it` в лямбде?",
                 "What is `it` in a lambda?",
                 "Que signifie `it` dans une lambda ?"),
         "options": [
             "Единственный параметр по умолчанию",
             "Имя класса",
             "this", "any",
         ], "answer": 0},
        {"q": _q("Что такое extension function?",
                 "What is an extension function?",
                 "Qu'est-ce qu'une extension function ?"),
         "options": [
             "Добавление функции к существующему типу",
             "Декоратор",
             "Метод класса", "Лямбда",
         ], "answer": 0},
        {"q": _q("Что делает `lateinit` ?",
                 "What does `lateinit` do?",
                 "Que fait `lateinit` ?"),
         "options": [
             "Позволяет инициализировать var позже",
             "Делает val lazy",
             "Запрещает init", "Singleton",
         ], "answer": 0},
        {"q": _q("Что вернёт when без else?",
                 "What does `when` without else return?",
                 "Que produit `when` sans else ?"),
         "options": [
             "Ошибка при несовпадении (если выражение)",
             "null", "Unit",
             "Вызывает default",
         ], "answer": 0},
    ],
    "hard": [
        {"q": _q("Что делает `inline fun` ?",
                 "What does `inline fun` do?",
                 "Que fait `inline fun` ?"),
         "options": [
             "Подставляет тело функции в место вызова",
             "Запускает асинхронно",
             "Только для классов",
             "Делает функцию final",
         ], "answer": 0},
        {"q": _q("Что такое coroutine?",
                 "What is a coroutine?",
                 "Qu'est-ce qu'une coroutine ?"),
         "options": [
             "Лёгкая приостанавливаемая функция",
             "Поток ОС",
             "Аналог Promise", "Аналог thread",
         ], "answer": 0},
        {"q": _q("Что значит sealed class?",
                 "What is a sealed class?",
                 "Qu'est-ce qu'une sealed class ?"),
         "options": [
             "Иерархия с фиксированным списком наследников",
             "Final класс",
             "Singleton", "Anonymous class",
         ], "answer": 0},
        {"q": _q("Чем object отличается от class?",
                 "How is `object` different from `class`?",
                 "Différence object vs class ?"),
         "options": [
             "object — singleton",
             "class — singleton",
             "Они идентичны", "object — abstract",
         ], "answer": 0},
        {"q": _q("Что вернёт `null!!`?",
                 "What does `null!!` do?",
                 "Que produit `null!!` ?"),
         "options": [
             "NullPointerException",
             "null", "Unit", "0",
         ], "answer": 0},
    ],
}

LANGUAGES_DATA["kotlin"] = {"sections": KOTLIN_SECTIONS, "videos": KOTLIN_VIDEOS, "quiz": KOTLIN_QUIZ}


# ── PHP ─────────────────────────────────────────────────────
PHP_SECTIONS = [
    {
        "tab": "Основы",
        "title": "PHP: Hello & Variables",
        "tags": ["echo", "variables", "types"],
        "description": (
            "PHP — серверный язык для веба. Все переменные начинаются с $. "
            "Синтаксис близок к C/Perl, типизация динамическая."
        ),
        "code": '''\
<?php
// ── Variables ────────────────────────────────
$count = 42;
$name  = "Alice";
$pi    = 3.14159;
$ok    = true;

// ── Output ───────────────────────────────────
echo "Hello, World!\\n";
echo "Hi, $name!\\n";              // double-quoted: interpolation
echo 'No interpolation: $name\\n'; // single-quoted: literal
printf("count = %d, pi = %.2f\\n", $count, $pi);

// ── Concatenation ────────────────────────────
$msg = "Hello, " . $name . "!";

// ── Constants ────────────────────────────────
define("MAX", 100);
const TAU = 6.28318;
echo MAX, "\\n";

// ── Type coercion ────────────────────────────
var_dump("5" == 5);    // bool(true)  loose
var_dump("5" === 5);   // bool(false) strict

// ── Arrays ───────────────────────────────────
$fruits = ["apple", "banana", "cherry"];
$ages = ["Alice" => 30, "Bob" => 25];
echo $fruits[0], "\\n";
echo $ages["Alice"], "\\n";

// ── Loops ────────────────────────────────────
foreach ($ages as $name => $age) {
    echo "$name: $age\\n";
}
''',
    },
    {
        "tab": "Функции",
        "title": "PHP: Functions & Closures",
        "tags": ["function", "closure", "arrow-fn"],
        "description": (
            "Функции в PHP первого класса. Анонимные функции и стрелочные "
            "(PHP 7.4+) удобны для коллбеков."
        ),
        "code": '''\
<?php
// ── Function declaration ─────────────────────
function add(int $a, int $b): int {
    return $a + $b;
}

echo add(2, 3), "\\n";

// ── Default & nullable ───────────────────────
function greet(string $name = "World", ?string $title = null): string {
    return $title
        ? "Hello, $title $name!"
        : "Hello, $name!";
}

echo greet(), "\\n";
echo greet("Alice", "Dr."), "\\n";

// ── Variadic ─────────────────────────────────
function total(int ...$nums): int {
    return array_sum($nums);
}
echo total(1, 2, 3), "\\n";       // 6

// ── Anonymous function ───────────────────────
$square = function (int $x): int {
    return $x * $x;
};
echo $square(5), "\\n";

// ── Arrow function (PHP 7.4+) ────────────────
$double = fn(int $x): int => $x * 2;

// ── Closures with `use` ──────────────────────
$multiplier = 3;
$times = function (int $x) use ($multiplier): int {
    return $x * $multiplier;
};

// ── Higher-order with array_* ────────────────
$nums = [1, 2, 3, 4, 5];
$evens = array_filter($nums, fn($x) => $x % 2 === 0);
$squares = array_map(fn($x) => $x * $x, $nums);
$sum = array_reduce($nums, fn($acc, $x) => $acc + $x, 0);
''',
    },
    {
        "tab": "ООП",
        "title": "PHP: Classes & Traits",
        "tags": ["class", "interface", "trait"],
        "description": (
            "ООП в PHP — современное и полноценное. Trait — горизонтальное "
            "переиспользование кода, аналог mixin."
        ),
        "code": '''\
<?php
abstract class Animal {
    public function __construct(
        protected string $name,
        protected string $sound,
    ) {}

    abstract public function speak(): string;

    public function describe(): string {
        return "{$this->name} says {$this->speak()}";
    }
}

class Dog extends Animal {
    public function speak(): string {
        return $this->sound;
    }
}

interface Trainable {
    public function train(string $trick): string;
}

trait Praiseable {
    public function praise(): string {
        return "Good boy!";
    }
}

class Poodle extends Animal implements Trainable {
    use Praiseable;

    public function speak(): string {
        return "Yip!";
    }
    public function train(string $trick): string {
        return "{$this->name} learns $trick";
    }
}

$d = new Dog("Rex", "Woof!");
echo $d->describe(), "\\n";

$p = new Poodle("Coco", "Yip!");
echo $p->train("sit"), "\\n";
echo $p->praise(), "\\n";

// ── Static & class constants ─────────────────
class Config {
    public const VERSION = "1.0";
    private static array $values = [];

    public static function set(string $k, $v): void {
        self::$values[$k] = $v;
    }
    public static function get(string $k) {
        return self::$values[$k] ?? null;
    }
}

Config::set("debug", true);
echo Config::VERSION, "\\n";
''',
    },
]

PHP_VIDEOS = [
    {"topic": "tab_basics", "channel": "Program With Gio",
     "duration": "1h 30m", "level": "beginner",
     "title": _q("PHP за 1.5 часа", "PHP in 1.5 hours",
                 "PHP en 1h30"),
     "url": "https://www.youtube.com/watch?v=BUCiSSyIGGU"},
    {"topic": "tab_functions", "channel": "Codecourse",
     "duration": "12m", "level": "intermediate",
     "title": _q("PHP-замыкания", "PHP closures", "Closures PHP"),
     "url": "https://www.youtube.com/watch?v=8M3KX5s_b4Y"},
    {"topic": "tab_oop", "channel": "Program With Gio",
     "duration": "45m", "level": "intermediate",
     "title": _q("ООП в современном PHP",
                 "OOP in modern PHP",
                 "POO en PHP moderne"),
     "url": "https://www.youtube.com/watch?v=MF0jFKvS4SI"},
]

PHP_QUIZ = {
    "easy": [
        {"q": _q("Какой префикс у переменных?",
                 "What prefix do variables have?",
                 "Quel préfixe ont les variables ?"),
         "options": ["@", "$", "#", "&"], "answer": 1},
        {"q": _q("Какой тег открытия PHP?",
                 "PHP opening tag?",
                 "Balise d'ouverture PHP ?"),
         "options": ["<?php", "<%", "<script>", "{{"], "answer": 0},
        {"q": _q("Как вывести строку?",
                 "How to print a string?",
                 "Comment afficher une chaîne ?"),
         "options": ["echo / print", "puts", "console.log", "writeln"], "answer": 0},
        {"q": _q("Что вернёт `\"5\" == 5` ?",
                 "What does `\"5\" == 5` return?",
                 "Que retourne `\"5\" == 5` ?"),
         "options": ["true", "false", "0", "Error"], "answer": 0},
        {"q": _q("Какой ключ. слово для класса?",
                 "Class declaration keyword?",
                 "Mot-clé pour déclarer une classe ?"),
         "options": ["class", "klass", "type", "object"], "answer": 0},
    ],
    "medium": [
        {"q": _q("Чем `==` отличается от `===` ?",
                 "Difference between `==` and `===` ?",
                 "Différence entre `==` et `===` ?"),
         "options": [
             "=== строгое сравнение (с типом)",
             "Они идентичны",
             "== только для чисел", "=== только для null",
         ], "answer": 0},
        {"q": _q("Что такое trait?", "What is a trait?",
                 "Qu'est-ce qu'un trait ?"),
         "options": [
             "Горизонтальное переиспользование кода (mixin)",
             "Интерфейс",
             "Класс-наследник", "Сабкласс",
         ], "answer": 0},
        {"q": _q("Что делает `array_map`?",
                 "What does `array_map` do?",
                 "Que fait `array_map` ?"),
         "options": [
             "Применяет функцию к каждому элементу",
             "Сортирует массив",
             "Объединяет массивы", "Создаёт hash-map",
         ], "answer": 0},
        {"q": _q("Какой синтаксис ассоциативного массива?",
                 "Associative array syntax?",
                 "Syntaxe d'un tableau associatif ?"),
         "options": [
             "[\"k\" => \"v\"]",
             "{\"k\": \"v\"}", "[\"k\": \"v\"]", "[k=v]",
         ], "answer": 0},
        {"q": _q("Что делает `??`?", "What does `??` do?",
                 "Que fait `??` ?"),
         "options": [
             "Null-coalescing — возвращает правую если левая null",
             "Тернарный оператор",
             "XOR", "Spaceship operator",
         ], "answer": 0},
    ],
    "hard": [
        {"q": _q("Что такое namespace?",
                 "What is a namespace?",
                 "Qu'est-ce qu'un namespace ?"),
         "options": [
             "Логическая группировка классов/функций",
             "Алиас для include",
             "Singleton", "Анонимный класс",
         ], "answer": 0},
        {"q": _q("Что такое PSR-4?",
                 "What is PSR-4?",
                 "Qu'est-ce que PSR-4 ?"),
         "options": [
             "Стандарт автозагрузки классов",
             "Стандарт безопасности",
             "Версия PHP", "Кодировка",
         ], "answer": 0},
        {"q": _q("Что делает `??=` ?",
                 "What does `??=` do?",
                 "Que fait `??=` ?"),
         "options": [
             "Присваивает только если переменная null",
             "Сравнение",
             "XOR + assign", "Тернарный",
         ], "answer": 0},
        {"q": _q("Что такое spaceship `<=>` ?",
                 "What is spaceship `<=>` ?",
                 "Qu'est-ce que `<=>` (spaceship) ?"),
         "options": [
             "Трёхпутевое сравнение (-1/0/1)",
             "Стрелочная функция",
             "Match operator", "Goto",
         ], "answer": 0},
        {"q": _q("Что такое readonly property (PHP 8.1)?",
                 "What is a readonly property (PHP 8.1)?",
                 "Qu'est-ce qu'une propriété readonly (PHP 8.1) ?"),
         "options": [
             "Свойство, которое можно установить один раз",
             "Public свойство",
             "Static-only", "Защищённое от чтения",
         ], "answer": 0},
    ],
}

LANGUAGES_DATA["php"] = {"sections": PHP_SECTIONS, "videos": PHP_VIDEOS, "quiz": PHP_QUIZ}


# ── Entry point ──────────────────────────────────────────────

if __name__ == "__main__":
    # Стартовый сплеш: используем сам splash как корневое Tk-окно.
    # Когда пользователь выбирает язык, splash закрывается, и
    # уже после этого создаётся главное окно ``App``.

    _picked = {"id": None}

    def _on_pick(lang_id: str):
        _picked["id"] = lang_id
        SETTINGS["prog_lang"] = lang_id
        save_settings(SETTINGS)

    splash = LangSplash(on_pick=_on_pick)
    splash.mainloop()

    if _picked["id"] is None:
        sys.exit(0)

    app = App()
    app.mainloop()