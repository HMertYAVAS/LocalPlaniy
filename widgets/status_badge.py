"""Durum rozeti widget'ı"""

import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk

from constants import STATUS_COLORS


class StatusBadge(Gtk.Box):
    def __init__(self, status):
        super().__init__(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        
        color = STATUS_COLORS.get(status, "#9ca3af")
        
        # Renkli nokta
        dot = Gtk.Box()
        dot.set_size_request(8, 8)
        dot.add_css_class("circular")
        
        css = f"box {{ background: {color}; }}"
        provider = Gtk.CssProvider()
        provider.load_from_data(css.encode())
        dot.get_style_context().add_provider(provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
        
        label = Gtk.Label(label=status)
        label.add_css_class("caption")
        
        self.append(dot)
        self.append(label)