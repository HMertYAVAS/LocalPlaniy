"""Kategori ekleme dialog'u"""

import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Adw


class AddCategoryDialog(Adw.Dialog):
    def __init__(self, parent, existing_categories, callback):
        super().__init__()
        self.existing_categories = existing_categories
        self.callback = callback
        
        self.set_title("Yeni Kategori")
        self.set_content_width(350)
        
        self.build_ui()

    def build_ui(self):
        content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        content.set_margin_top(24)
        content.set_margin_bottom(24)
        content.set_margin_start(24)
        content.set_margin_end(24)
        
        title = Gtk.Label(label="Kategori Ekle", xalign=0)
        title.add_css_class("heading")
        content.append(title)
        
        subtitle = Gtk.Label(
            label="Yeni bir kategori adı girin",
            xalign=0,
            wrap=True
        )
        subtitle.add_css_class("dim-label")
        content.append(subtitle)
        
        self.entry = Gtk.Entry(placeholder_text="Örn: Sağlık, Spor, Proje X...")
        self.entry.set_hexpand(True)
        self.entry.connect("activate", self.on_add)
        content.append(self.entry)
        
        btn_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8, halign=Gtk.Align.END)
        btn_box.set_margin_top(8)
        
        cancel_btn = Gtk.Button(label="İptal")
        cancel_btn.connect("clicked", lambda x: self.close())
        
        add_btn = Gtk.Button(label="Ekle")
        add_btn.add_css_class("suggested-action")
        add_btn.connect("clicked", self.on_add)
        
        btn_box.append(cancel_btn)
        btn_box.append(add_btn)
        content.append(btn_box)
        
        self.set_child(content)

    def on_add(self, btn=None):
        text = self.entry.get_text().strip()
        if text and text not in self.existing_categories and text != "Hepsi":
            self.callback(text)
            self.close()