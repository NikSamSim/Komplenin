import flet as ft
from views.components.detail_laporan import detail_laporan
from views.components.komentar_detail import komentar_detail


def DetailLaporanView(
    page,
    # Issue report data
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
    
    # --- LOGIC LOGIN ---
    is_logged_in_user=False,   # true = warga log in
    is_owner=False,            # true = user pemilik laporan
    
    # Comments data
    comments=[],
    current_user_profile_picture="",
    current_user_id=None,
    
    # CALLBACKS
    on_support_click=None,
    on_solution_up_click=None,
    on_solution_down_click=None,
    on_send_comment=None,
    on_delete_comment=None,
):
    """Main detail view that combines detail_laporan and komentar_detail"""
    
    # Determine if user can comment
    can_comment = is_logged_in_user
    
    return ft.Row(
        expand=True,
        spacing=0,
        controls=[
            detail_laporan(
                reporter=reporter,
                title=title,
                category=category,
                description=description,
                location=location,
                date=date,
                status=status,
                image_src=image_src,
                support_count=support_count,
                comment_count=comment_count,
                solution_up_count=solution_up_count,
                solution_down_count=solution_down_count,
                is_logged_in_user=is_logged_in_user,
                is_owner=is_owner,
                on_support_click=on_support_click,
                on_solution_up_click=on_solution_up_click,
                on_solution_down_click=on_solution_down_click,
            ),
            komentar_detail(
                comments=comments,
                current_user_profile_picture=current_user_profile_picture,
                can_comment=can_comment,
                on_send_comment=on_send_comment,
                on_delete_comment=on_delete_comment,
                current_user_id=current_user_id,
            ),
        ]
    )
