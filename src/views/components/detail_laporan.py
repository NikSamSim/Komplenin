import flet as ft
from theme import TEXT_STYLE, NEUTRALS, RADIUS
from views.components.reaction_items import ReactionItem
from views.components.badge import Badge


def detail_laporan(
    reporter="",
    title="",
    category="",
    description="",
    location="",
    date="",
    status="",
    image_src="",
    
    # STATE REACTION
    support_count=0,
    comment_count=0,
    solution_up_count=0,
    solution_down_count=0,
    is_support_active=False,
    is_solution_up_active=False,
    is_solution_down_active=False,
    
    # --- LOGIC LOGIN ---
    is_logged_in_user=False,   # true = warga log in
    is_owner=False,            # true = user pemilik laporan
    user_role="guest",
    
    # CALLBACKS
    on_support_click=None,
    on_solution_up_click=None,
    on_solution_down_click=None,
    on_edit_click=None,
    on_status_change=None,
    on_delete_click=None,
):
    """Left section - 63% width with xpadding 60, ypadding 40, spacing 20"""
    
    is_closed = status.lower() in ('terverifikasi tidak valid', 'laporan berakhir tidak memuaskan', 'laporan berakhir memuaskan', 'laporan ditutup otomatis')
    can_support = is_logged_in_user and not is_closed
    can_comment = is_logged_in_user
    can_solution_vote = is_logged_in_user and (status.lower() == "solusi telah diimplementasikan")
    
    # LOCATION COMPONENT
    lokasi = ft.Row(
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Icon(
                ft.Icons.LOCATION_ON_ROUNDED,
                color=NEUTRALS[600],
                size=20
            ),
            ft.Text(location, style=TEXT_STYLE["p2"], color=NEUTRALS[900], max_lines=2)
        ]
    )
    
    # REACTION BUTTONS
    support_button = ReactionItem(
        icon=ft.Icons.ARROW_CIRCLE_UP_ROUNDED,
        count=support_count,
        enable=can_support,
        active=is_support_active,
        on_click=on_support_click,
    )
    
    comment_button = ReactionItem(
        icon=ft.Icons.COMMENT_ROUNDED,
        count=comment_count,
        enable=can_comment,
        active=False,
    )
    
    solution_up = ReactionItem(
        icon=ft.Icons.THUMB_UP_ALT_ROUNDED,
        count=solution_up_count,
        enable=can_solution_vote,
        active=is_solution_up_active,
        on_click=on_solution_up_click,
    )
    
    solution_down = ReactionItem(
        icon=ft.Icons.THUMB_DOWN_ALT_ROUNDED,
        count=solution_down_count,
        enable=can_solution_vote,
        active=is_solution_down_active,
        on_click=on_solution_down_click,
    )
    
    status_badge = Badge(status)
    
    interactive_buttons = ft.Row(
        controls=[
            support_button,
            comment_button,
            solution_up,
            solution_down,
            ft.Row(expand=True),
            status_badge
        ]
    )

    owner_actions = (
        ft.Row(
            spacing=12,
            controls=[
                ft.FilledButton(
                    "Ubah Laporan",
                    icon=ft.Icons.EDIT_ROUNDED,
                    disabled=on_edit_click is None,
                    on_click=on_edit_click,
                ),
                ft.OutlinedButton(
                    "Hapus",
                    icon=ft.Icons.DELETE_OUTLINE,
                    disabled=on_delete_click is None,
                    on_click=on_delete_click,
                    style=ft.ButtonStyle(
                        color="#D92D20",
                        overlay_color="#FEE2E2",
                        side=ft.BorderSide(1, "#FCA5A5"),
                    ),
                ),
            ],
        )
        if is_owner
        else ft.Container()
    )
    
    # IMAGE COMPONENT
    image_content = None
    if image_src:
        image_content = ft.Image(
            src=image_src,
            fit=ft.ImageFit.COVER,
            expand=True,
        )
    
    return ft.Container(
        expand=63,
        padding=ft.padding.symmetric(horizontal=60, vertical=40),
        content=ft.Column(
            expand=True,
            spacing=20,
            scroll=ft.ScrollMode.AUTO,
            controls=[
                ft.Column(
                    spacing=20,
                    controls=[
                        ft.Column(
                            spacing=10,
                            controls=[
                                # TITLE
                                ft.Text(
                                    title,
                                    style=TEXT_STYLE["t3"],
                                    color=NEUTRALS[900],
                                    max_lines=1,
                                    overflow=ft.TextOverflow.ELLIPSIS,
                                ),
                                # REPORTER AND DATE ROW
                                ft.Row(
                                    spacing=20,
                                    controls=[
                                        ft.Text(
                                            reporter,
                                            style=TEXT_STYLE["t6"],
                                            color=NEUTRALS[900],
                                            max_lines=2,
                                            overflow=ft.TextOverflow.ELLIPSIS,
                                        ),
                                        ft.Container(expand=True),
                                        owner_actions,
                                        ft.Text(
                                            date,
                                            style=TEXT_STYLE["p3"],
                                            color=NEUTRALS[900],
                                            max_lines=1,
                                            overflow=ft.TextOverflow.ELLIPSIS,
                                        ),
                                    ]
                                ),
                                # MAIN CONTENT
                                ft.Column(
                                    spacing=20,
                                    controls=[
                                        # IMAGE AND CATEGORY
                                        ft.Column(
                                            spacing=15,
                                            controls=[
                                                ft.Container(
                                                    height=370,
                                                    border_radius=RADIUS["md"],
                                                    bgcolor="black",
                                                    clip_behavior=ft.ClipBehavior.HARD_EDGE,
                                                    content=image_content if image_content else ft.Container(expand=True),
                                                ),
                                                ft.Container(
                                                    border_radius=RADIUS["lg"],
                                                    bgcolor=NEUTRALS[200],
                                                    padding=ft.padding.all(12),
                                                    content=ft.Row(
                                                        controls=[
                                                            ft.Text(
                                                                "Kategori",
                                                                style=TEXT_STYLE["p2"],
                                                                color=NEUTRALS[900],
                                                            ),
                                                            ft.Container(expand=True),
                                                            ft.Text(
                                                                category,
                                                                style=TEXT_STYLE["p2"],
                                                                color=NEUTRALS[900],
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        # DESCRIPTION AND LOCATION
                                        ft.Column(
                                            spacing=30,
                                            controls=[
                                                ft.Text(
                                                    description,
                                                    style=TEXT_STYLE["p2"],
                                                    color=NEUTRALS[900],
                                                ),
                                                lokasi,
                                            ]
                                        ),
                                        # INTERACTIVE BUTTONS
                                        interactive_buttons,
                                    ]
                                ),
                            ]
                        ),
                    ]
                ),
            ]
        )
    )

