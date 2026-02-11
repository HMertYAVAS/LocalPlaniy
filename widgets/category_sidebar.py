"""Kategori yan menüsü"""

import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk


class CategorySidebar(Gtk.Box):
    def __init__(self, categories, on_category_changed, on_add_category, on_delete_category):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.categories = categories
        self.on_category_changed = on_category_changed
        self.on_add_category = on_add_category
        self.on_delete_category = on_delete_category
        self.current_filter = "Hepsi"
        
        self.build_ui()

    def build_ui(self):
        self.set_margin_top(10)
        self.set_margin_start(10)
        self.set_margin_end(10)
        
        # Header
        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        header.set_margin_bottom(10)
        
        title = Gtk.Label(label="Kategoriler", xalign=0)
        title.add_css_class("heading")
        title.set_hexpand(True)
        
        add_btn = Gtk.Button()
        add_btn.set_icon_name("list-add-symbolic")
        add_btn.add_css_class("circular")
        add_btn.set_tooltip_text("Yeni Kategori Ekle")
        add_btn.connect("clicked", self.on_add_category)
        
        header.append(title)
        header.append(add_btn)
        self.append(header)
        
        # Liste
        self.list_box = Gtk.ListBox()
        self.list_box.add_css_class("navigation-sidebar")
        self.list_box.connect("row-selected", self.on_row_selected)
        self.append(self.list_box)
        
        self.refresh_list()

    def refresh_list(self):
        # Temizle
        while True:
            row = self.list_box.get_first_child()
            if row is None:
                break
            self.list_box.remove(row)
        
        # Hepsi
        self.add_category_row("Hepsi", deletable=False)
        
        # Kategoriler
        for cat in self.categories:
            self.add_category_row(cat, deletable=True)

    def add_category_row(self, name, deletable=True):
        if deletable:
            row = Gtk.ListBoxRow()
            box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
            box.set_margin_start(10)
            box.set_margin_end(10)
            box.set_margin_top(8)
            box.set_margin_bottom(8)
            
            lbl = Gtk.Label(label=name, xalign=0)
            lbl.set_hexpand(True)
            
            del_btn = Gtk.Button()
            del_btn.set_icon_name("user-trash-symbolic")
            del_btn.add_css_class("flat")
            del_btn.add_css_class("circular")
            del_btn.set_size_request(28, 28)
            del_btn.connect("clicked", lambda b, n=name: self.on_delete_category(n))
            
            box.append(lbl)
            box.append(del_btn)
            row.set_child(box)
            self.list_box.append(row)
        else:
            lbl = Gtk.Label(label=name, xalign=0)
            lbl.set_margin_start(10)
            lbl.set_margin_top(10)
            lbl.set_margin_bottom(10)
            self.list_box.append(lbl)

    def on_row_selected(self, listbox, row):
        if not row:
            return
        
        child = row.get_child()
        if isinstance(child, Gtk.Box):
            label = child.get_first_child()
            while label and not isinstance(label, Gtk.Label):
                label = label.get_next_sibling()
            category = label.get_label() if label else "Hepsi"
        else:
            category = child.get_label()
        
        self.current_filter = category
        self.on_category_changed(category)

    def update_categories(self, categories):
        self.categories = categories
        self.refresh_list()