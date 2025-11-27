import flet as ft
from theme import *
from pathlib import Path
from views.components.button_box import ButtonBox
from views.components.button_icon import IconButton
from views.components.badge import Badge
from views.components.reaction_items import ReactionItem
from views.components.dropdown import StyledDropdown
from views.components.issue_report_detail_view import open_detail_dialog, open_edit_issue_dialog
from controllers.issue_report_detail_controller import IssueReportDetailController

class IssueReportCard(ft.Container):
    def __init__(
        self,
        reporter="",
        title="",
        category="",
        description="",
        location="",
        date="",
        status="",
        image_src="",
        issue_id=None,
        reporter_id="",

        # STATE REACTION
        support_count=0,
        comment_count=0,
        solution_up_count=0,
        solution_down_count=0,

        # --- LOGIC LOGIN ---
        is_owner=False,
        user_role="warga",
        is_logged_in_user=False,

        is_support_active=None,
        is_solution_up_active="",
        is_solution_down_active=None,
        # callbacks
        on_support=None,
        on_comment=None,
        on_solution_up=None,
        on_solution_down=None,
        # detail dialog integration
        page=None,
        detail_data=None,
        on_detail_click=None,
        comments=None,
        current_user_profile_picture="",
        current_user_id=None,
    ):
        super().__init__()

        status_normalized = (status or "").strip().lower()
        is_citizen_role = user_role in ("warga", "citizen")
        is_closed = status_normalized in ('terverifikasi tidak valid', 'laporan berakhir tidak memuaskan', 'laporan berakhir memuaskan', 'laporan ditutup otomatis')
        can_support = is_citizen_role and not is_closed
        can_comment = is_citizen_role
        can_solution_vote = is_citizen_role and status_normalized == "solusi telah diimplementasikan"
        can_edit_delete = bool(reporter_id and current_user_id and str(reporter_id) == str(current_user_id) and status_normalized == "diterima")
        print(f"[IssueReportCard] issue_id={issue_id} reporter_id={reporter_id} current_user_id={current_user_id} status={status} normalized={status_normalized} -> can_edit_delete={can_edit_delete}")
        can_change_status = user_role == "pemerintah" and status_normalized not in ("solusi telah diimplementasikan", "ditutup otomatis", "solusi memuaskan", "solusi tidak memuaskan")


        # IMAGE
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
                    content=ft.Icon(ft.Icons.IMAGE_NOT_SUPPORTED_ROUNDED, size=40, color=NEUTRALS[300])
                )
            )
        )

        # detail dialog payload (merge overrides from caller)
        base_detail_payload = {
            "id": issue_id,
            "reporter": reporter,
            "reporter_id": reporter_id,
            "title": title,
            "category": category,
            "description": description,
            "location": location,
            "date": date,
            "status": status,
            "image": image_src,
            "support_count": support_count,
            "comment_count": comment_count,
            "solution_up_count": solution_up_count,
            "solution_down_count": solution_down_count,
            "is_logged_in_user": is_logged_in_user,
            "is_owner": can_edit_delete,
            "comments": comments or [],
            "current_user_profile_picture": current_user_profile_picture,
            "user_role": user_role,
            "current_user_id": current_user_id,
            "current_user_support_voted": 1 if is_support_active else 0,
            "current_user_solution_vote_type": 1 if is_solution_up_active else (-1 if is_solution_down_active else 0),
            "is_support_active": bool(is_support_active),
            "is_solution_up_active": bool(is_solution_up_active),
            "is_solution_down_active": bool(is_solution_down_active),
        }
        if detail_data:
            base_detail_payload.update(detail_data)
        base_detail_payload["user_role"] = user_role
        base_detail_payload["is_logged_in_user"] = is_logged_in_user
        base_detail_payload["current_user_profile_picture"] = current_user_profile_picture
        base_detail_payload["current_user_support_voted"] = 1 if is_support_active else 0
        base_detail_payload["current_user_solution_vote_type"] = 1 if is_solution_up_active else (-1 if is_solution_down_active else 0)
        base_detail_payload["is_support_active"] = bool(is_support_active)
        base_detail_payload["is_solution_up_active"] = bool(is_solution_up_active)
        base_detail_payload["is_solution_down_active"] = bool(is_solution_down_active)

        def handle_detail_click():
            if page:
                # print(f"[IssueReportCard] Opening detail for issue {issue_id} as user_role={user_role}")
                open_detail_dialog(page, base_detail_payload, on_detail_click)
            elif on_detail_click:
                on_detail_click(base_detail_payload)

        detail_button = ButtonBox(
            text="Lihat Detail",
            width=180,
            radius=RADIUS["md"],
            on_click=handle_detail_click if (page or on_detail_click) else None,
        )

        def _notify_parent():
            if on_detail_click:
                try:
                    on_detail_click(base_detail_payload)
                except TypeError:
                    on_detail_click()

        def handle_edit_click(e=None):
            # Mulai dari sini nik
            if not page or not can_edit_delete:
                return

            def _after_edit(updated_issue):
                if isinstance(updated_issue, dict):
                    base_detail_payload.update(updated_issue)
                _notify_parent()

            try:
                open_edit_issue_dialog(page, base_detail_payload, on_success=_after_edit)
            except Exception as exc:
                if page:
                    page.snack_bar = ft.SnackBar(content=ft.Text(f"Error membuka form edit: {exc}"), bgcolor="red")
                    page.snack_bar.open = True
                    page.update()

        def handle_comment_click(e=None):
            if not page:
                return
            try:
                open_detail_dialog(page, base_detail_payload, on_detail_click)
            except Exception as exc:
                page.snack_bar = ft.SnackBar(content=ft.Text(f"Error membuka detail: {exc}"), bgcolor="red")
                page.snack_bar.open = True
                page.update()

        def handle_delete_click(e=None):
            if not page:
                return
            try:
                open_detail_dialog(page, base_detail_payload, on_detail_click)
            except Exception as exc:
                page.snack_bar = ft.SnackBar(content=ft.Text(f"Error membuka detail: {exc}"), bgcolor="red")
                page.snack_bar.open = True
                page.update()

        # REACTIONS WITH ENABLE/DISABLE LOGIC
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
            on_click=handle_comment_click,
        )

        solution_up = ReactionItem(
            icon=ft.Icons.THUMB_UP_ALT_ROUNDED,
            count=solution_up_count,
            enable= can_solution_vote,
            active=is_solution_up_active,
            on_click=on_solution_up,
        )

        solution_down = ReactionItem(
            icon=ft.Icons.THUMB_DOWN_ALT_ROUNDED,
            count=solution_down_count,
            enable= can_solution_vote,
            active=  is_solution_down_active,
            on_click=on_solution_down,
        )

        edit_delete_button = (
            ft.Row(
                controls=[
                    IconButton(icon=ft.Icons.EDIT_ROUNDED, disabled= not can_edit_delete, on_click=handle_edit_click),
                    IconButton(icon=ft.Icons.DELETE_ROUNDED, size=20, disabled= not can_edit_delete, on_click=handle_delete_click),
                ]
            )
            if can_edit_delete else ft.Container()
        )

        def handle_status_change(e: ft.ControlEvent):
            new_status = e.control.value  
            IssueReportDetailController.change_issue_report_status(issue_id, new_status)

        status_component = StyledDropdown(
            value=status,
            options=["diterima", "sedang diverifikasi", "terverifikasi tidak valid", "diteruskan ke dinas terkait", "dalam pengerjaan", "solusi telah diimplementasikan"],
            border_color="transparent",
            width=280,
            radius=50,
            fill_color=SECONDARY[500],
            text_color = "white",
            bg_color="white",
            selected_icon=ft.Icon(ft.Icons.EXPAND_LESS_ROUNDED, color="white", size=20),
            trailing_icon=ft.Icon(ft.Icons.EXPAND_MORE_ROUNDED, color="white", size=20),
            on_change=handle_status_change
        ) if can_change_status else Badge(status)


        lokasi = ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
            controls=[
                ft.Icon(
                    ft.Icons.LOCATION_ON_ROUNDED,
                    color=NEUTRALS[600],
                    size=20
                ),
                ft.Text(location, style=TEXT_STYLE["p2"], color=NEUTRALS[900],  max_lines=1)
            ]
        )

        header_card = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,   
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    reporter,
                    style=TEXT_STYLE["t6"],
                    color=NEUTRALS[900]
                ),

                ft.Container(expand=True),  

                ft.Text(
                    date,
                    style=TEXT_STYLE["p2"],
                    color=NEUTRALS[500]
                ),
                edit_delete_button,
            ]
        )

        interactive_buttons = ft.Row(
            controls=[
                detail_button,
                support_button,
                comment_button,
                solution_up,
                solution_down,
            ]
        )

        judul_desc = ft.Column(
            spacing= 16,
            alignment= ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                # Judul Laporan 
                ft.Text(
                    title, 
                    style=TEXT_STYLE["t3"], color=NEUTRALS[900],
                    max_lines=1,
                    overflow=ft.TextOverflow.ELLIPSIS,    
                ),

                # Deskripsi Laporan
                ft.Text(
                    description,
                    style=TEXT_STYLE["p2"],       
                    color=NEUTRALS[900],
                    max_lines=2,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
            ]
        )

        main_content= ft.Row(
            spacing=16,
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Column(
                    expand=True,
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN, 
                    horizontal_alignment=ft.CrossAxisAlignment.START,
                    controls= [
                        judul_desc,

                        ft.Container(expand = True),

                        
                        lokasi,

                    ]
                ), 

                image_box
            ]
        )

        footer_card = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                interactive_buttons,

                status_component
            ]
        )


        # CARD
        self.bgcolor = "white"
        self.margin = ft.margin.only(top=8)
        self.border_radius = RADIUS["lg"]
        self.shadow = SHADOWS["elevation_1"]  
        self.padding = 24

        self.expand = True 
        self.width = None

        self.content = ft.Column(
            spacing=16,
            expand=True,
            controls=[
                header_card,
                main_content,
                footer_card    
            ]
        )