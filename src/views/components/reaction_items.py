import flet as ft
from theme import NEUTRALS, SECONDARY


class ReactionItem(ft.Row):
    def __init__(self, icon, count, enable=True, active=False, on_click=None):
        super().__init__()

        self.enable = enable
        self.active = bool(active)      # pastikan boolean
        self.on_click_callback = on_click

        # ICON
        self.icon = ft.Icon(
            icon,
            size=20,
            color=self._get_icon_color()
        )

        # COUNT TEXT
        self.count_text = ft.Text(
            str(count),
            size=14,
            color=self._get_icon_color(),
        )

        # WRAPPER BUTTON
        self.btn = ft.GestureDetector(
            content=self.icon,
            on_tap=self._click if enable else None,
            on_hover=self._hover,
        )

        self.controls = [self.btn, self.count_text]
        self.spacing = 6
        self.alignment = ft.MainAxisAlignment.START

    # -----------------------
    # VISUAL STATE HELPERS
    # -----------------------

    def _get_icon_color(self):
        if not self.enable:
            return NEUTRALS[300]
        return SECONDARY[900] if self.active else NEUTRALS[400]

    def _hover(self, e: ft.HoverEvent):
        if not self.enable:
            return

        if e.data == "true":
            # hover sementara
            self.icon.color = SECONDARY[900]
        else:
            # kembalikan ke state asli
            self.icon.color = self._get_icon_color()

        self.icon.update()

    # -----------------------
    # CLICK LOGIC (SEPERTI IG)
    # -----------------------

    def _click(self, e):
        if not self.enable:
            return

        # 1) toggle state
        prev = self.active
        self.active = not self.active

        # 2) update counter SEBELUM callback
        curr = int(self.count_text.value)

        if self.active and not prev:
            curr += 1        # like
        elif (not self.active) and prev:
            curr -= 1        # unlike

        # 3) jangan sampai negatif
        if curr < 0:
            curr = 0

        # 4) apply perubahan ui
        self.count_text.value = str(curr)
        self.count_text.color = self._get_icon_color()
        self.icon.color = self._get_icon_color()

        self.count_text.update()
        self.icon.update()

        # 5) callback ke backend
        if self.on_click_callback:
            self.on_click_callback(e)
