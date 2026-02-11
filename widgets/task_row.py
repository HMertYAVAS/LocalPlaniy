"""Görev satırı widget'ı"""

import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Adw, Gio

from constants import STATUS_COLORS, STATUS_ICONS, STATUSES


class TaskRow(Gtk.ListBoxRow):
    def __init__(self, task_data, delete_callback, save_callback, edit_callback, categories, on_category_changed_callback=None):
        super().__init__()
        self.task_data = task_data
        self.delete_callback = delete_callback
        self.save_callback = save_callback
        self.edit_callback = edit_callback
        self.categories = categories
        self.on_category_changed_callback = on_category_changed_callback  # Yeni callback
        
        self.build_ui()

    def build_ui(self):
        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        
        # Durum çubuğu - referansı sakla
        status = self.task_data.get('status', 'Başlamadı')
        self.status_bar = Gtk.Box()
        self.status_bar.set_size_request(-1, 4)
        self.apply_status_bar_color(status)
        main_box.append(self.status_bar)
        
        # İçerik
        content_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        content_box.set_margin_top(12)
        content_box.set_margin_bottom(14)
        content_box.set_margin_start(16)
        content_box.set_margin_end(16)
        
        top_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        
        # TIKLANABİLİR DURUM İKONU
        self.status_btn = Gtk.MenuButton()
        
        # İkon için ayrı Image widget
        self.status_icon_img = Gtk.Image(icon_name=STATUS_ICONS.get(status, "radio-symbolic"))
        self.status_icon_img.set_pixel_size(24)
        self.status_btn.set_child(self.status_icon_img)
        
        self.status_btn.add_css_class("flat")
        self.status_btn.set_tooltip_text(f"Durum: {status} (Değiştirmek için tıklayın)")
        
        # Durum menüsü
        self.update_status_menu()
        
        # Başlık ve bilgiler
        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        vbox.set_hexpand(True)
        
        # Başlık stili
        title_text = self.task_data['title']
        if status == "Bitti":
            title_markup = f"<b><span strikethrough='true' alpha='50%'>{title_text}</span></b>"
        elif status == "İptal":
            title_markup = f"<span strikethrough='true' alpha='40%'>{title_text}</span>"
        else:
            title_markup = f"<b>{title_text}</b>"
            
        self.title_label = Gtk.Label(label=title_markup, xalign=0, use_markup=True)
        self.title_label.set_ellipsize(3)
        self.title_label.set_single_line_mode(True)
        
        # Bilgi satırı
        info_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        info_box.set_opacity(0.7)
        
        # TIKLANABİLİR KATEGORİ
        self.cat_btn = Gtk.MenuButton()
        cat_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        cat_icon = Gtk.Image(icon_name="folder-open-symbolic")
        cat_icon.set_pixel_size(12)
        cat_label = Gtk.Label(label=self.task_data.get('category', 'Genel'), xalign=0)
        cat_label.add_css_class("caption")
        cat_box.append(cat_icon)
        cat_box.append(cat_label)
        self.cat_btn.set_child(cat_box)
        self.cat_btn.add_css_class("flat")
        self.cat_btn.set_tooltip_text("Kategoriyi değiştirmek için tıklayın")
        
        # Kategori menüsü
        self.update_category_menu()
        
        # Tarih
        date_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        date_box.set_margin_start(8)
        date_icon = Gtk.Image(icon_name="calendar-symbolic")
        date_icon.set_pixel_size(12)
        date_label = Gtk.Label(label=self.task_data.get('date', '---'), xalign=0)
        date_label.add_css_class("caption")
        date_box.append(date_icon)
        date_box.append(date_label)
        
        info_box.append(self.cat_btn)
        info_box.append(Gtk.Label(label="•", xalign=0))
        info_box.append(date_box)

        vbox.append(self.title_label)
        vbox.append(info_box)

        # Butonlar
        btn_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        
        edit_btn = self.create_icon_button("document-edit-symbolic", "Düzenle", self.on_edit_clicked)
        del_btn = self.create_icon_button("user-trash-symbolic", "Sil", lambda x: self.delete_callback(self))
        
        btn_box.append(edit_btn)
        btn_box.append(del_btn)

        top_box.append(self.status_btn)
        top_box.append(vbox)
        top_box.append(btn_box)
        
        content_box.append(top_box)
        
        # Açıklama
        description = self.task_data.get('description', '').strip()
        if description:
            desc_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
            desc_box.set_margin_start(36)
            desc_box.set_margin_top(8)
            
            desc_label = Gtk.Label(
                label=description, xalign=0, wrap=True, 
                wrap_mode=2, selectable=True
            )
            desc_label.add_css_class("dim-label")
            desc_box.append(desc_label)
            content_box.append(desc_box)
        
        main_box.append(content_box)
        self.set_child(main_box)

    def create_icon_button(self, icon, tooltip, callback):
        btn = Gtk.Button()
        btn.set_icon_name(icon)
        btn.add_css_class("flat")
        btn.add_css_class("circular")
        btn.set_size_request(32, 32)
        btn.set_tooltip_text(tooltip)
        btn.connect("clicked", callback)
        return btn

    def update_status_menu(self):
        """Durum menüsünü güncelle"""
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        box.set_margin_top(8)
        box.set_margin_bottom(8)
        box.set_margin_start(8)
        box.set_margin_end(8)
        
        for s in STATUSES:
            btn_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
            btn_box.set_margin_top(4)
            btn_box.set_margin_bottom(4)
            
            icon = Gtk.Image(icon_name=STATUS_ICONS.get(s, "radio-symbolic"))
            icon.set_pixel_size(16)
            
            label = Gtk.Label(label=s, xalign=0)
            if s == self.task_data.get('status', 'Başlamadı'):
                label.add_css_class("heading")
            
            btn_box.append(icon)
            btn_box.append(label)
            
            btn = Gtk.Button()
            btn.set_child(btn_box)
            btn.add_css_class("flat")
            btn.connect("clicked", lambda b, new_status=s: self.on_status_changed(new_status))
            box.append(btn)
        
        popover = Gtk.Popover()
        popover.set_child(box)
        self.status_btn.set_popover(popover)

    def update_category_menu(self):
        """Kategori menüsünü güncelle"""
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        box.set_margin_top(8)
        box.set_margin_bottom(8)
        box.set_margin_start(8)
        box.set_margin_end(8)
        
        for cat in self.categories:
            btn_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
            btn_box.set_margin_top(4)
            btn_box.set_margin_bottom(4)
            
            icon = Gtk.Image(icon_name="folder-symbolic")
            icon.set_pixel_size(16)
            
            label = Gtk.Label(label=cat, xalign=0)
            if cat == self.task_data.get('category', 'Genel'):
                label.add_css_class("heading")
            
            btn_box.append(icon)
            btn_box.append(label)
            
            btn = Gtk.Button()
            btn.set_child(btn_box)
            btn.add_css_class("flat")
            btn.connect("clicked", lambda b, new_cat=cat: self.on_category_changed(new_cat))
            box.append(btn)
        
        popover = Gtk.Popover()
        popover.set_child(box)
        self.cat_btn.set_popover(popover)

    def on_status_changed(self, new_status):
        """Durum değiştiğinde"""
        self.task_data['status'] = new_status
        self.task_data['done'] = (new_status == "Bitti")
        
        # İkonu güncelle
        self.status_icon_img.set_from_icon_name(STATUS_ICONS.get(new_status, "radio-symbolic"))
        
        self.status_btn.set_tooltip_text(f"Durum: {new_status} (Değiştirmek için tıklayın)")
        
        # Başlık stilini güncelle
        title_text = self.task_data['title']
        if new_status == "Bitti":
            title_markup = f"<b><span strikethrough='true' alpha='50%'>{title_text}</span></b>"
        elif new_status == "İptal":
            title_markup = f"<span strikethrough='true' alpha='40%'>{title_text}</span>"
        else:
            title_markup = f"<b>{title_text}</b>"
        self.title_label.set_markup(title_markup)
        
        # Menüyü güncelle
        self.update_status_menu()
        
        # RENK ÇUBUĞUNU GÜNCELLE - DÜZELTİLDİ
        self.apply_status_bar_color(new_status)        
        # Kaydet
        self.save_callback()

    def on_category_changed(self, new_category):
        """Kategori değiştiğinde"""
        old_category = self.task_data.get('category', 'Genel')
        self.task_data['category'] = new_category
        
        # UI'ı güncelle
        cat_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        cat_icon = Gtk.Image(icon_name="folder-open-symbolic")
        cat_icon.set_pixel_size(12)
        cat_label = Gtk.Label(label=new_category, xalign=0)
        cat_label.add_css_class("caption")
        cat_box.append(cat_icon)
        cat_box.append(cat_label)
        self.cat_btn.set_child(cat_box)
        
        # Menüyü güncelle
        self.update_category_menu()
        
        # Kaydet
        self.save_callback()
        
        # FİLTRE GÜNCELLEME - Eğer aktif filtre varsa görünürlüğü kontrol et
        if self.on_category_changed_callback:
            self.on_category_changed_callback(self, old_category, new_category)

    def apply_status_bar_color(self, status):
        """Durum çubuğu rengini uygula"""
        color = STATUS_COLORS.get(status, "#9ca3af")
        
        css = f"box {{ background: {color}; }}"
        provider = Gtk.CssProvider()
        provider.load_from_data(css.encode())
        
        self.status_bar.get_style_context().add_provider(
            provider, 
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

    def on_edit_clicked(self, btn):
        from dialogs.edit_task_dialog import EditTaskDialog
        dialog = EditTaskDialog(self.get_root(), self.task_data, self.categories, self.on_edit_save)
        dialog.present()

    def on_edit_save(self, new_data):
        self.edit_callback(self, new_data)

    def update_data(self, new_data):
        """Row verilerini güncelle ve UI'ı yeniden oluştur"""
        self.task_data = new_data
        self.set_child(None)
        self.build_ui()

    def get_row_data(self):
        """Görev verilerini dict olarak döndür"""
        return {
            "title": self.task_data['title'],
            "date": self.task_data.get('date', '---'),
            "category": self.task_data.get('category', 'Genel'),
            "status": self.task_data.get('status', 'Başlamadı'),
            "done": self.task_data.get('done', False),
            "description": self.task_data.get('description', '')
        }