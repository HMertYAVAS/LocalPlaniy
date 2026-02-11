"""Ana pencere"""

import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Adw

from constants import APP_TITLE, DEFAULT_SIZE
from widgets import TaskRow, TaskForm, CategorySidebar
from models import TaskModel, CategoryModel


class MainWindow(Adw.ApplicationWindow):
    def __init__(self, app):
        super().__init__(application=app)
        self.set_title(APP_TITLE)
        self.set_default_size(*DEFAULT_SIZE)
        
        self.categories = CategoryModel.load()
        self.current_filter = "Hepsi"
        
        self.build_ui()
        self.load_tasks()

    def build_ui(self):
        self.split_view = Adw.NavigationSplitView()
        
        # Sidebar
        self.sidebar = CategorySidebar(
            self.categories,
            self.on_category_changed,
            self.on_add_category,
            self.on_delete_category
        )
        sidebar_page = Adw.NavigationPage(title="Menü")
        sidebar_page.set_child(self.sidebar)
        
        # İçerik
        content_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        
        header = Adw.HeaderBar()
        menu_btn = Gtk.Button(icon_name="open-menu-symbolic")
        menu_btn.connect("clicked", lambda x: self.split_view.set_show_sidebar(not self.split_view.get_show_sidebar()))
        header.pack_start(menu_btn)
        content_box.append(header)
        
        # Ana içerik alanı
        main_content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        main_content.set_margin_top(20)
        main_content.set_margin_bottom(20)
        main_content.set_margin_start(24)
        main_content.set_margin_end(24)
        
        # Form
        self.task_form = TaskForm(self.categories, self.on_task_added)
        main_content.append(self.task_form)
        
        # Liste
        scrolled = Gtk.ScrolledWindow(vexpand=True)
        scrolled.set_margin_top(10)
        
        self.list_box = Gtk.ListBox()
        self.list_box.add_css_class("boxed-list")
        
        self.empty_label = Gtk.Label(
            label="Görev bulunmuyor\nYeni görev eklemek için yukarıdaki formu kullanın"
        )
        self.empty_label.add_css_class("dim-label")
        self.empty_label.set_justify(Gtk.Justification.CENTER)
        self.empty_label.set_margin_top(40)
        self.list_box.set_placeholder(self.empty_label)
        
        scrolled.set_child(self.list_box)
        main_content.append(scrolled)
        
        content_box.append(main_content)
        
        content_page = Adw.NavigationPage(title="Görevler")
        content_page.set_child(content_box)
        
        self.split_view.set_sidebar(sidebar_page)
        self.split_view.set_content(content_page)
        self.set_content(self.split_view)

    def on_task_added(self, title, category, status, date, description):
        task = TaskModel.create_task(title, category, status, date, description)
        
        row = TaskRow(task, self.delete_task, self.sync_storage, self.edit_task, self.categories)
        self.list_box.append(row)
        
        # Filtre uygula
        is_visible = (self.current_filter == "Hepsi" or category == self.current_filter)
        row.set_visible(is_visible)
        
        self.sync_storage()

        row = TaskRow(task, self.delete_task, self.sync_storage, self.edit_task, self.categories, self.on_task_category_changed)

    def on_task_category_changed(self, row, old_category, new_category):
        """Görev kategorisi değiştiğinde filtre kontrolü"""
        # Eğer mevcut filtre "Hepsi" değilse ve yeni kategori filtreye uymuyorsa gizle
        if self.current_filter != "Hepsi":
            if new_category != self.current_filter:
                row.set_visible(False)
            else:
                row.set_visible(True)

    def on_category_changed(self, category):
        self.current_filter = category
        current = self.list_box.get_first_child()
        while current:
            if isinstance(current, TaskRow):
                is_visible = (category == "Hepsi" or current.task_data.get('category') == category)
                current.set_visible(is_visible)
            current = current.get_next_sibling()

    def on_add_category(self, btn):
        from dialogs import AddCategoryDialog
        dialog = AddCategoryDialog(self, self.categories, self.on_category_added)
        dialog.present(self)

    def on_category_added(self, name):
        self.categories.append(name)
        CategoryModel.save(self.categories)
        self.sidebar.update_categories(self.categories)
        self.task_form.update_categories(self.categories)

    def on_delete_category(self, category):
        dialog = Adw.AlertDialog.new(
            "Kategori Silinecek",
            f"'{category}' kategorisini silmek istediğinize emin misiniz?\n\nBu kategorideki görevler 'Genel' kategorisine taşınacak."
        )
        dialog.add_response("cancel", "İptal")
        dialog.add_response("delete", "Sil")
        dialog.set_response_appearance("delete", Adw.ResponseAppearance.DESTRUCTIVE)
        
        def on_response(dialog, response):
            if response == "delete":
                if category in self.categories:
                    self.categories.remove(category)
                    CategoryModel.save(self.categories)
                    self.sidebar.update_categories(self.categories)
                    self.task_form.update_categories(self.categories)
                    
                    # Görevleri güncelle
                    current = self.list_box.get_first_child()
                    while current:
                        if isinstance(current, TaskRow):
                            if current.task_data.get('category') == category:
                                current.task_data['category'] = "Genel"
                                current.update_data(current.task_data)
                        current = current.get_next_sibling()
                    
                    self.sync_storage()
                    self.current_filter = "Hepsi"
                    self.sidebar.list_box.select_row(self.sidebar.list_box.get_row_at_index(0))
        
        dialog.connect("response", on_response)
        dialog.present(self)

    def delete_task(self, row):
        self.list_box.remove(row)
        self.sync_storage()

    def edit_task(self, row, new_data):
        row.update_data(new_data)
        self.sync_storage()

    def sync_storage(self):
        tasks = []
        current = self.list_box.get_first_child()
        while current:
            if isinstance(current, TaskRow):
                tasks.append(current.get_row_data())
            current = current.get_next_sibling()
        TaskModel.save(tasks)

    def load_tasks(self):
        for task in TaskModel.load():
            row = TaskRow(task, self.delete_task, self.sync_storage, self.edit_task, self.categories)
            self.list_box.append(row)
            
            is_visible = (self.current_filter == "Hepsi" or 
                          task.get('category') == self.current_filter)
            row.set_visible(is_visible)