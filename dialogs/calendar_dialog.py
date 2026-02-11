"""Takvim dialog'u"""

import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Adw


class CalendarDialog(Adw.Dialog):
    def __init__(self, parent, current_date, callback):
        super().__init__()
        self.callback = callback
        
        self.set_title("Tarih Seç")
        self.set_content_width(360)
        self.set_content_height(400)
        
        self.build_ui()

    def build_ui(self):
        content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        
        # Header
        header = Adw.HeaderBar()
        header.set_show_end_title_buttons(False)
        
        cancel_btn = Gtk.Button(label="İptal")
        cancel_btn.connect("clicked", lambda x: self.close())
        header.pack_start(cancel_btn)
        
        select_btn = Gtk.Button(label="Seç")
        select_btn.add_css_class("suggested-action")
        select_btn.connect("clicked", self.on_select)
        header.pack_end(select_btn)
        
        content.append(header)
        
        # Takvim
        cal_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        cal_box.set_margin_top(16)
        cal_box.set_margin_bottom(24)
        cal_box.set_margin_start(16)
        cal_box.set_margin_end(16)
        
        self.cal = Gtk.Calendar()
        self.cal.add_css_class("card")
        
        self.date_label = Gtk.Label(label="", xalign=0.5)
        self.date_label.add_css_class("heading")
        self.date_label.set_margin_bottom(8)
        
        self.cal.connect("day-selected", self.on_date_selected)
        self.update_label()
        
        cal_box.append(self.date_label)
        cal_box.append(self.cal)
        content.append(cal_box)
        
        self.set_child(content)

    def on_date_selected(self, cal):
        self.update_label()

    def update_label(self):
        year = self.cal.get_year()
        month = self.cal.get_month() + 1
        day = self.cal.get_day()
        self.date_label.set_label(f"{day:02d}.{month:02d}.{year}")

    def on_select(self, btn):
        year = self.cal.get_year()
        month = self.cal.get_month() + 1
        day = self.cal.get_day()
        date_str = f"{day:02d}.{month:02d}.{year}"
        self.callback(date_str)
        self.close()