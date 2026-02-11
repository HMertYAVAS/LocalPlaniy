"""Görev düzenleme dialog'u"""

import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Adw

from constants import STATUSES


class EditTaskDialog(Adw.Dialog):
    def __init__(self, parent, task_data, categories, callback):
        super().__init__()
        self.task_data = task_data
        self.categories = categories
        self.callback = callback
        
        self.set_title("Görevi Düzenle")
        self.set_content_width(500)
        self.set_content_height(550)
        
        self.build_ui()

    def build_ui(self):
        content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        
        # Header
        header = Adw.HeaderBar()
        header.set_show_end_title_buttons(False)
        
        cancel_btn = Gtk.Button(label="İptal")
        cancel_btn.connect("clicked", lambda x: self.close())
        header.pack_start(cancel_btn)
        
        save_btn = Gtk.Button(label="Kaydet")
        save_btn.add_css_class("suggested-action")
        save_btn.connect("clicked", self.on_save)
        header.pack_end(save_btn)
        
        content.append(header)
        
        # Form
        form = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        form.set_margin_top(24)
        form.set_margin_bottom(24)
        form.set_margin_start(24)
        form.set_margin_end(24)
        
        # Başlık
        form.append(self.create_label("Başlık"))
        self.title_entry = Gtk.Entry(text=self.task_data['title'])
        form.append(self.title_entry)
        
        # Kategori
        form.append(self.create_label("Kategori"))
        cat_store = Gtk.StringList.new(self.categories if self.categories else ["Genel"])
        self.cat_combo = Gtk.DropDown(model=cat_store)
        
        current_cat = self.task_data.get('category', 'Genel')
        for i in range(cat_store.get_n_items()):
            if cat_store.get_string(i) == current_cat:
                self.cat_combo.set_selected(i)
                break
        form.append(self.cat_combo)
        
        # Durum
        form.append(self.create_label("Durum"))
        self.status_combo = Gtk.DropDown.new_from_strings(STATUSES)
        current_status = self.task_data.get('status', 'Başlamadı')
        self.status_combo.set_selected(STATUSES.index(current_status))
        form.append(self.status_combo)
        
        # Tarih
        form.append(self.create_label("Tarih (GG.AA.YYYY)"))
        self.date_entry = Gtk.Entry(text=self.task_data.get('date', 'Bugün'))
        form.append(self.date_entry)
        
        # Açıklama
        form.append(self.create_label("Açıklama"))
        self.desc_view = Gtk.TextView()
        self.desc_view.set_wrap_mode(Gtk.WrapMode.WORD)
        self.desc_view.set_top_margin(12)
        self.desc_view.set_bottom_margin(12)
        self.desc_view.set_left_margin(12)
        self.desc_view.set_right_margin(12)
        self.desc_view.set_size_request(-1, 120)
        
        buffer = self.desc_view.get_buffer()
        buffer.set_text(self.task_data.get('description', ''))
        
        scroll = Gtk.ScrolledWindow()
        scroll.set_child(self.desc_view)
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroll.add_css_class("frame")
        form.append(scroll)
        
        content.append(form)
        self.set_child(content)

    def create_label(self, text):
        lbl = Gtk.Label(label=text, xalign=0)
        lbl.add_css_class("heading")
        return lbl

    def on_save(self, btn):
        new_title = self.title_entry.get_text().strip()
        if not new_title:
            self.title_entry.add_css_class("error")
            return
        
        cat_idx = self.cat_combo.get_selected()
        cat_model = self.cat_combo.get_model()
        new_cat = cat_model.get_string(cat_idx) if cat_model else "Genel"
        
        status_idx = self.status_combo.get_selected()
        new_status = STATUSES[status_idx]
        
        buffer = self.desc_view.get_buffer()
        start = buffer.get_start_iter()
        end = buffer.get_end_iter()
        
        new_data = {
            "title": new_title,
            "category": new_cat,
            "status": new_status,
            "date": self.date_entry.get_text().strip() or "Bugün",
            "description": buffer.get_text(start, end, False).strip(),
            "done": new_status == "Bitti"
        }
        
        self.callback(new_data)
        self.close()