"""Görev ekleme formu widget'ı"""

import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, GLib

from constants import STATUSES


class TaskForm(Gtk.Box):
    def __init__(self, categories, on_add_callback):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        self.categories = categories
        self.on_add_callback = on_add_callback
        self.selected_date = "Bugün"
        
        self.build_ui()

    def build_ui(self):
        self.add_css_class("card")
        
        inner = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        inner.set_margin_top(20)
        inner.set_margin_bottom(20)
        inner.set_margin_start(20)
        inner.set_margin_end(20)
        
        # Başlık
        title_box = self.create_form_row("Görev Başlığı")
        self.title_entry = Gtk.Entry(placeholder_text="Ne yapmanız gerekiyor?")
        self.title_entry.set_size_request(-1, 42)
        self.title_entry.connect("activate", lambda x: self.add_task())
        title_box.append(self.title_entry)
        
        # Açıklama
        desc_box = self.create_form_row("Açıklama")
        self.desc_view, self.desc_buffer = self.create_description_field()
        desc_box.append(self.desc_view)
        
        # Alt satır
        bottom_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        bottom_box.set_margin_top(8)
        
        # Durum
        self.status_combo = Gtk.DropDown.new_from_strings(STATUSES)
        self.status_combo.set_selected(0)
        
        # Kategori
        self.update_category_combo()
        
        # Tarih butonu
        self.date_btn = Gtk.Button(label="📅 Bugün")
        self.date_btn.add_css_class("pill")
        self.date_btn.connect("clicked", self.show_calendar)
        
        spacer = Gtk.Box(hexpand=True)
        
        add_btn = Gtk.Button(label="Görev Ekle")
        add_btn.add_css_class("suggested-action")
        add_btn.add_css_class("pill")
        add_btn.connect("clicked", lambda x: self.add_task())
        
        bottom_box.append(Gtk.Label(label="Durum:"))
        bottom_box.append(self.status_combo)
        bottom_box.append(Gtk.Label(label="Kategori:"))
        bottom_box.append(self.cat_combo)
        bottom_box.append(self.date_btn)
        bottom_box.append(spacer)
        bottom_box.append(add_btn)
        
        inner.append(title_box)
        inner.append(desc_box)
        inner.append(bottom_box)
        self.append(inner)

    def create_form_row(self, label_text):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        lbl = Gtk.Label(label=label_text, xalign=0)
        lbl.add_css_class("heading")
        lbl.set_margin_start(4)
        box.append(lbl)
        return box

    def create_description_field(self):
        view = Gtk.TextView()
        view.set_wrap_mode(Gtk.WrapMode.WORD)
        view.set_top_margin(12)
        view.set_bottom_margin(12)
        view.set_left_margin(12)
        view.set_right_margin(12)
        view.set_size_request(-1, 100)
        
        placeholder = Gtk.Label(
            label="Görev hakkında detaylı bilgi ekleyin...",
            xalign=0, yalign=0
        )
        placeholder.add_css_class("dim-label")
        placeholder.set_margin_start(14)
        placeholder.set_margin_top(14)
        placeholder.set_sensitive(False)
        
        buffer = view.get_buffer()
        buffer.connect("changed", lambda b: placeholder.set_visible(not b.get_text(b.get_start_iter(), b.get_end_iter(), False).strip()))
        
        overlay = Gtk.Overlay()
        overlay.set_child(view)
        overlay.add_overlay(placeholder)
        placeholder.set_halign(Gtk.Align.START)
        placeholder.set_valign(Gtk.Align.START)
        
        scroll = Gtk.ScrolledWindow()
        scroll.set_child(overlay)
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        
        return scroll, buffer

    def update_category_combo(self):
        store = Gtk.StringList.new(self.categories if self.categories else ["Genel"])
        if hasattr(self, 'cat_combo'):
            self.cat_combo.set_model(store)
        else:
            self.cat_combo = Gtk.DropDown(model=store)

    def show_calendar(self, btn):
        from dialogs.calendar_dialog import CalendarDialog
        dialog = CalendarDialog(self.get_root(), self.selected_date, self.on_date_selected)
        dialog.present()

    def on_date_selected(self, date):
        self.selected_date = date
        self.date_btn.set_label(f"📅 {date}")

    def add_task(self):
        title = self.title_entry.get_text().strip()
        if not title:
            self.title_entry.add_css_class("error")
            GLib.timeout_add(500, lambda: self.title_entry.remove_css_class("error"))
            return
        
        start = self.desc_buffer.get_start_iter()
        end = self.desc_buffer.get_end_iter()
        description = self.desc_buffer.get_text(start, end, False).strip()
        
        status_idx = self.status_combo.get_selected()
        status = STATUSES[status_idx]
        
        cat_idx = self.cat_combo.get_selected()
        cat_model = self.cat_combo.get_model()
        category = cat_model.get_string(cat_idx) if cat_model else "Genel"
        
        self.on_add_callback(title, category, status, self.selected_date, description)
        self.clear_form()

    def clear_form(self):
        self.title_entry.set_text("")
        self.desc_buffer.set_text("")
        self.status_combo.set_selected(0)
        self.selected_date = "Bugün"
        self.date_btn.set_label("📅 Bugün")

    def update_categories(self, categories):
        self.categories = categories
        self.update_category_combo()