import flet as ft
from datetime import datetime
from theme import TEXT_STYLE, NEUTRALS, RADIUS
from views.components.button_icon import IconButton
from views.components.field_input import UniversalInputField


def _format_upload_time(upload_time):
    if not upload_time:
        return ""
    try:
        if isinstance(upload_time, datetime):
            dt = upload_time
        else:
            dt = datetime.fromisoformat(str(upload_time))
        date_part = f"{dt.day} {dt.strftime('%b %Y')}"
        time_part = dt.strftime("%I:%M %p")
        return f"{date_part}, {time_part}"
    except ValueError:
        return str(upload_time)


def komentar_card(
    sender_name="",
    sender_profile_picture="",
    comment_content="",
    comment_date="",
):
    """Comment card component with profile pic, name, comment, date"""
    
    # PROFILE PICTURE
    profile_pic = ft.Container(
        content=(
            ft.Image(
                src=sender_profile_picture,
                width=40,
                height=40,
                border_radius=9999,
                fit=ft.ImageFit.COVER,
            )
            if sender_profile_picture
            else ft.Icon(
                ft.Icons.ACCOUNT_CIRCLE,
                size=40,
                color=NEUTRALS[400],
            )
        ),
        width=40,
        height=40,
        border_radius=9999,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
    )
    
    return ft.Container(
        width=403,
        padding=20,
        bgcolor="white",
        border_radius=RADIUS["lg"],
        content=ft.Column(
            spacing=15,
            controls=[
                # HEADER: Profile pic and name
                ft.Row(
                    controls=[
                        profile_pic,
                        ft.Text(
                            sender_name,
                            style=TEXT_STYLE["t5"],
                            color=NEUTRALS[900],
                        ),
                    ],
                    spacing=12,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                # COMMENT CONTENT
                ft.Text(
                    comment_content,
                    style=TEXT_STYLE["p2"],
                    color=NEUTRALS[900],
                ),
                # FOOTER: Date
                ft.Row(
                    controls=[
                        ft.Text(
                            _format_upload_time(comment_date),
                            style=TEXT_STYLE["p3"],
                            color=NEUTRALS[500],
                        ),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ]
        )
    )


def komentar_detail(
    comments=[],
    current_user_profile_picture="",
    can_comment=False,
    on_send_comment=None,
):
    """Right section - 37% width for comments"""
    
    # COMMENT INPUT SECTION
    comment_input_container = ft.Container()
    
    if can_comment:
        # Create text field reference
        comment_text_field_ref = UniversalInputField(
            placeholder="Tulis komentar...",
            width=None,
            content_padding=ft.padding.symmetric(vertical=10, horizontal=16),
        )
        
        # Handler for send button
        def handle_send_click(e):
            comment_text = comment_text_field_ref.text_field.value
            if comment_text and comment_text.strip():
                if on_send_comment:
                    on_send_comment(comment_text.strip())
                    # Clear the input field after sending
                    tf = comment_text_field_ref.text_field
                    tf.value = ""
                    if getattr(tf, "page", None):
                        tf.update()
                else:
                    # Show error if callback not available (shouldn't happen if can_comment is correct)
                    pass
            elif not comment_text or not comment_text.strip():
                # Empty comment - could show message but usually just ignore
                pass
        
        send_button = IconButton(
            icon=ft.Icons.SEND_ROUNDED,
            size=20,
            disabled=not can_comment,
            on_click=handle_send_click,
        )
        
        # PROFILE PICTURE FOR INPUT
        profile_pic_input = ft.Container(
            content=(
                ft.Image(
                    src=current_user_profile_picture,
                    width=40,
                    height=40,
                    border_radius=9999,
                    fit=ft.ImageFit.COVER,
                )
                if current_user_profile_picture
                else ft.Icon(
                    ft.Icons.ACCOUNT_CIRCLE,
                    size=40,
                    color=NEUTRALS[400],
                )
            ),
            width=40,
            height=40,
            border_radius=9999,
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
        )
        
        comment_input_container = ft.Row(
            controls=[
                profile_pic_input,
                ft.Container(
                    expand=True,
                    content=comment_text_field_ref,
                ),
                send_button,
            ],
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )
    
    # SCROLLABLE COMMENTS LIST
    comments_list = ft.Column(
        expand=True,
        spacing=16,
        scroll=ft.ScrollMode.AUTO,
        controls=[
            komentar_card(
                sender_name=comment.get("sender_name", ""),
                sender_profile_picture=comment.get("sender_profile_picture", ""),
                comment_content=comment.get("content", ""),
                comment_date=comment.get("upload_time", ""),
            )
            for comment in comments
        ]
    ) if comments else ft.Container(
        expand=True,
        alignment=ft.alignment.center,
        content=ft.Text(
            "Belum ada komentar",
            style=TEXT_STYLE["p2"],
            color=NEUTRALS[500],
        ),
    )
    
    return ft.Container(
        expand=37,
        bgcolor=NEUTRALS[200],
        padding=ft.padding.all(40),
        content=ft.Column(
            expand=True,
            spacing=70,
            controls=[
                ft.Column(
                    spacing=30,
                    expand=True,
                    controls=[
                        ft.Text(
                            "Komentar",
                            style=TEXT_STYLE["t4"],
                            color=NEUTRALS[700]
                        ),
                        ft.Container(
                            expand=True,
                            content=comments_list,
                        ),
                    ]
                ),
                comment_input_container if can_comment else ft.Container(),
            ]
        )
    )

