import flet as ft
from theme import *
from views.components.button_box import ButtonBox
from views.components.button_icon import IconButton
from views.components.badge import Badge
from views.components.reaction_items import ReactionItem
from views.components.dropdown import StyledDropdown


class IssueReportCard(ft.Container):
    def __init__(
        self,
        reporter="",
        title="",
        description="",
        location="",
        date="",
        status="",
        image_src="",

        # STATE REACTIONS
        support_count=0,
        comment_count=0,
        solution_up_count=0,
        solution_down_count=0,

        # LOGIN
        is_owner=False,
        user_role="warga",

        # VOTE STATES (HARUS BOOLEAN)
        is_support_active=False,
        is_solution_up_active=False,
        is_solution_down_active=False,

        # CALLBACKS
        on_support=None,
        on_comment=None,
        on_solution_up=None,
        on_solution_down=None,
    ):

        super().__init__()

        # ==========================================
        # LOGIC ENABLE/DISABLE
        # ==========================================
        can_support = (user_role == "warga")
        can_comment = (user_role == "warga")
        can_solution_vote = (user_role == "warga" and status == "Solusi Telah Diimplementasikan")
        can_edit_delete = (is_owner and status == "Diterima")
        can_change_status = (
            user_role == "pemerintah"
            and status not in [
                "Solusi Telah Diimplementasikan",
                "Ditutup Otomatis",
                "Solusi Memuaskan",
                "Solusi Tidak Memuaskan"
            ]
        )

        # ==========================================
        # IMAGE
        # ==========================================
        image_box = ft.Container(
            width=280,
            height=140,
            border_radius=RADIUS["lg"],
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            content=ft.Image(
                src=image_src,
                fit=ft.ImageFit.COVER,
                error_content=ft.Container(
                    bgcolor=NEUTRALS[200],
                    alignment=ft.alignment.center,
                    content=ft.Icon(
                        ft.Icons.IMAGE_NOT_SUPPORTED_ROUNDED,
                        size=40,
                        color=NEUTRALS[300]
                    )
                )
            )
        )

        # DETAIL BUTTON
        detail_button = ButtonBox(
            text="Lihat Detail",
            width=180,
            radius=RADIUS["md"],
        )

        # ==========================================
        # REACTION BUTTONS (FIX ACTIVE / DISABLED)
        # ==========================================
        support_button = ReactionItem(
            icon=ft.Icons.ARROW_CIRCLE_UP_ROUNDED,
            count=support_count,
            enable=can_support,
            active=is_support_active,
            on_click=on_support,
        )

        comment_button = ReactionItem(
            icon=ft.Icons.COMMENT_ROUNDED,
            count=comment_count,
            enable=can_comment,
            active=False,
            on_click=on_comment,
        )

        solution_up = ReactionItem(
            icon=ft.Icons.THUMB_UP_ALT_ROUNDED,
            count=solution_up_count,
            enable=can_solution_vote,
            active=is_solution_up_active,
            on_click=on_solution_up,
        )

        solution_down = ReactionItem(
            icon=ft.Icons.THUMB_DOWN_ALT_ROUNDED,
            count=solution_down_count,
            enable=can_solution_vote,
            active=is_solution_down_active,
            on_click=on_solution_down,
        )

        # ==========================================
        # EDIT / DELETE BUTTONS
        # ==========================================
        edit_delete_button = (
            ft.Row(
                controls=[
                    IconButton(icon=ft.Icons.EDIT_ROUNDED, disabled=not can_edit_delete),
                    IconButton(icon=ft.Icons.DELETE_ROUNDED, size=20, disabled=not can_edit_delete),
                ]
            )
            if can_edit_delete else ft.Container()
        )

        # ==========================================
        # STATUS DROPDOWN / BADGE
        # ==========================================
        status_component = (
            StyledDropdown(
                value=status,
                options=[
                    "Solusi Telah Diimplementasikan",
                    "Ditutup Otomatis",
                    "Solusi Memuaskan",
                    "Solusi Tidak Memuaskan"
                ],
                border_color="transparent",
                width=280,
                radius=50,
                fill_color=SECONDARY[500],
                text_color="white",
                bg_color="white",
                selected_icon=ft.Icon(ft.Icons.EXPAND_LESS_ROUNDED, color="white", size=20),
                trailing_icon=ft.Icon(ft.Icons.EXPAND_MORE_ROUNDED, color="white", size=20),
                on_change=lambda e: print("Status changed:", e.control.value),
            )
            if can_change_status else Badge(status)
        )

        # ==========================================
        # LOCATION
        # ==========================================
        lokasi = ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
            controls=[
                ft.Icon(ft.Icons.LOCATION_ON_ROUNDED,
                        color=NEUTRALS[600], size=20),
                ft.Text(location, style=TEXT_STYLE["p2"],
                        color=NEUTRALS[900], max_lines=1),
            ],
        )

        # ==========================================
        # HEADER
        # ==========================================
        header_card = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(reporter, style=TEXT_STYLE["t6"], color=NEUTRALS[900]),
                ft.Container(expand=True),
                ft.Text(date, style=TEXT_STYLE["p2"], color=NEUTRALS[500]),
                edit_delete_button,
            ],
        )

        # ==========================================
        # TITLE + DESCRIPTION
        # ==========================================
        judul_desc = ft.Column(
            spacing=16,
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text(
                    title,
                    style=TEXT_STYLE["t3"],
                    color=NEUTRALS[900],
                    max_lines=1,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
                ft.Text(
                    description,
                    style=TEXT_STYLE["p2"],
                    color=NEUTRALS[900],
                    max_lines=2,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
            ],
        )

        main_content = ft.Row(
            spacing=16,
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Column(
                    expand=True,
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    horizontal_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        judul_desc,
                        ft.Container(expand=True),
                        lokasi,
                    ],
                ),
                image_box,
            ],
        )

        # ==========================================
        # FOOTER
        # ==========================================
        interactive_buttons = ft.Row(
            controls=[
                detail_button,
                support_button,
                comment_button,
                solution_up,
                solution_down,
            ]
        )

        footer_card = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[interactive_buttons, status_component],
        )

        # ==========================================
        # CARD STYLING (tidak diubah)
        # ==========================================
        self.bgcolor = "white"
        self.margin = ft.margin.only(top=12)
        self.border_radius = RADIUS["lg"]
        self.shadow = SHADOWS["elevation_1"]
        self.padding = 24
        self.expand = True

        self.content = ft.Column(
            spacing=16,
            expand=True,
            controls=[header_card, main_content, footer_card],
        )
