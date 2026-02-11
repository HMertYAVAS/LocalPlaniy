"""Uygulama sınıfı"""

import sys
import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Adw

from constants import APP_ID
from window import MainWindow


class TodoApp(Adw.Application):
    def __init__(self):
        super().__init__(application_id=APP_ID)
        self.window = None
        self.connect("shutdown", self.on_shutdown)

    def do_activate(self):
        if not self.window:
            self.window = MainWindow(self)
        self.window.present()

    def on_shutdown(self, app):
        if self.window:
            self.window.sync_storage()


def main():
    app = TodoApp()
    return app.run(sys.argv)


if __name__ == "__main__":
    main()