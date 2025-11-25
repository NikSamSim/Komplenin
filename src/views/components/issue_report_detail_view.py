import flet as ft
from views.components.detail_laporan import detail_laporan
from views.components.komentar_detail import komentar_detail
from views.components.button_icon import IconButton
from theme import RADIUS
from controllers.issue_report_detail_controller import IssueReportDetailController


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


# Global dialog instance
_detail_dialog = None


def get_detail_dialog(page):
    """Get or create the detail dialog instance"""
    global _detail_dialog
    if _detail_dialog is None:
        _detail_dialog = ft.AlertDialog(
            modal=True,
            content_padding=0,
            content=None,
            actions=[],
            bgcolor=ft.Colors.with_opacity(0.5, "black"),  # Semi-transparent black background
        )
        # Add dialog to page overlay
        if _detail_dialog not in page.overlay:
            page.overlay.append(_detail_dialog)
    return _detail_dialog


def open_detail_dialog(page, report_data, on_detail_click=None):
    """Open a dialog showing the detail view of an issue report"""
    detail_dialog = get_detail_dialog(page)
    # page.dialog = detail_dialog
    # detail_dialog.open = True
    # page.update()
    
    # Function to close dialog
    def close_dialog():
        detail_dialog.open = False
        page.update()
    
    # Close button positioned absolutely in top right
    close_button = IconButton(
        icon=ft.Icons.CLOSE_ROUNDED,
        size=20,
        on_click=close_dialog,
    )
    
    # attempt to load comments if not provided
    issue_id = report_data.get("id") or report_data.get("issue_report_id")
    comments_data = report_data.get("comments")
    if (not comments_data) and issue_id:
        try:
            resp = IssueReportDetailController.get_comments(issue_id)
            if isinstance(resp, dict) and resp.get("ok"):
                comments_data = resp.get("comments", [])
        except Exception:
            comments_data = comments_data or []
    if comments_data is None:
        comments_data = []
    
    # Function to handle comment submission
    def handle_send_comment(comment_text: str):
        if not issue_id:
            return
        try:
            resp = IssueReportDetailController.submit_comment(issue_id, comment_text)
            if isinstance(resp, dict) and resp.get("ok"):
                # Reload comments after successful submission
                comments_resp = IssueReportDetailController.get_comments(issue_id)
                if isinstance(comments_resp, dict) and comments_resp.get("ok"):
                    # Update the dialog with new comments
                    new_comments = comments_resp.get("comments", [])
                    # Recreate the detail view with updated comments
                    update_detail_dialog_content(page, report_data, new_comments)
            else:
                # Show error message
                error_msg = resp.get("message", "Gagal mengirim komentar")
                page.snack_bar = ft.SnackBar(content=ft.Text(error_msg), bgcolor="red")
                page.snack_bar.open = True
                page.update()
        except Exception as e:
            page.snack_bar = ft.SnackBar(content=ft.Text(f"Error: {str(e)}"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
    
    # Function to handle comment deletion
    def handle_delete_comment(comment_id: int):
        if not comment_id:
            return
        try:
            resp = IssueReportDetailController.remove_comment(comment_id)
            if isinstance(resp, dict) and resp.get("ok"):
                # Reload comments after successful deletion
                if issue_id:
                    comments_resp = IssueReportDetailController.get_comments(issue_id)
                    if isinstance(comments_resp, dict) and comments_resp.get("ok"):
                        new_comments = comments_resp.get("comments", [])
                        update_detail_dialog_content(page, report_data, new_comments)
            else:
                # Show error message
                error_msg = resp.get("message", "Gagal menghapus komentar")
                page.snack_bar = ft.SnackBar(content=ft.Text(error_msg), bgcolor="red")
                page.snack_bar.open = True
                page.update()
        except Exception as e:
            page.snack_bar = ft.SnackBar(content=ft.Text(f"Error: {str(e)}"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
    
    # Function to handle solution upvote
    def handle_solution_up_click(e=None):
        if not issue_id:
            return
        try:
            resp = IssueReportDetailController.up_vote_solution_vote(issue_id)
            if isinstance(resp, dict) and resp.get("ok"):
                # Reload issue report data after successful vote
                updated_report = resp.get("issue_report", {})
                updated_report_data = report_data.copy()
                updated_report_data.update({
                    "solution_up_count": updated_report.get("solution_up_vote_count", 0),
                    "solution_down_count": updated_report.get("solution_down_vote_count", 0),
                })
                # Reload full issue report detail to get latest data
                detail_resp = IssueReportDetailController.get_issue_report_detail(issue_id)
                if isinstance(detail_resp, dict) and detail_resp.get("ok"):
                    full_report = detail_resp.get("issue_report", {})
                    updated_report_data.update(full_report)
                    # Reload comments
                    comments_resp = IssueReportDetailController.get_comments(issue_id)
                    if isinstance(comments_resp, dict) and comments_resp.get("ok"):
                        updated_report_data["comments"] = comments_resp.get("comments", [])
                    update_detail_dialog_content_full(page, updated_report_data)
            else:
                # Show error message
                error_msg = resp.get("message", "Gagal melakukan upvote")
                page.snack_bar = ft.SnackBar(content=ft.Text(error_msg), bgcolor="red")
                page.snack_bar.open = True
                page.update()
        except Exception as e:
            page.snack_bar = ft.SnackBar(content=ft.Text(f"Error: {str(e)}"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
    
    # Function to handle solution downvote
    def handle_solution_down_click(e=None):
        if not issue_id:
            return
        try:
            resp = IssueReportDetailController.down_vote_solution_vote(issue_id)
            if isinstance(resp, dict) and resp.get("ok"):
                # Reload issue report data after successful vote
                updated_report = resp.get("issue_report", {})
                updated_report_data = report_data.copy()
                updated_report_data.update({
                    "solution_up_count": updated_report.get("solution_up_vote_count", 0),
                    "solution_down_count": updated_report.get("solution_down_vote_count", 0),
                })
                # Reload full issue report detail to get latest data
                detail_resp = IssueReportDetailController.get_issue_report_detail(issue_id)
                if isinstance(detail_resp, dict) and detail_resp.get("ok"):
                    full_report = detail_resp.get("issue_report", {})
                    updated_report_data.update(full_report)
                    # Reload comments
                    comments_resp = IssueReportDetailController.get_comments(issue_id)
                    if isinstance(comments_resp, dict) and comments_resp.get("ok"):
                        updated_report_data["comments"] = comments_resp.get("comments", [])
                    update_detail_dialog_content_full(page, updated_report_data)
            else:
                # Show error message
                error_msg = resp.get("message", "Gagal melakukan downvote")
                page.snack_bar = ft.SnackBar(content=ft.Text(error_msg), bgcolor="red")
                page.snack_bar.open = True
                page.update()
        except Exception as e:
            page.snack_bar = ft.SnackBar(content=ft.Text(f"Error: {str(e)}"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
    
    # Function to update dialog content with new comments
    def update_detail_dialog_content(page, report_data, new_comments):
        detail_dialog = get_detail_dialog(page)
        if not detail_dialog or not detail_dialog.open:
            return
        
        # Update report_data with new comments
        updated_report_data = report_data.copy()
        updated_report_data["comments"] = new_comments
        updated_report_data["comment_count"] = len(new_comments)
        
        update_detail_dialog_content_full(page, updated_report_data)
    
    # Function to update dialog content with full report data
    def update_detail_dialog_content_full(page, updated_report_data):
        detail_dialog = get_detail_dialog(page)
        if not detail_dialog or not detail_dialog.open:
            return
        
        # Get comments if not already in data
        issue_id = updated_report_data.get("id") or updated_report_data.get("issue_report_id")
        comments_data = updated_report_data.get("comments")
        if (not comments_data) and issue_id:
            try:
                comments_resp = IssueReportDetailController.get_comments(issue_id)
                if isinstance(comments_resp, dict) and comments_resp.get("ok"):
                    comments_data = comments_resp.get("comments", [])
            except Exception:
                comments_data = comments_data or []
        if comments_data is None:
            comments_data = []
        
        # Recreate detail content
        detail_content = DetailLaporanView(
            page=page,
            reporter=updated_report_data.get("reporter", ""),
            title=updated_report_data.get("title", ""),
            category=updated_report_data.get("category", ""),
            description=updated_report_data.get("description", ""),
            location=updated_report_data.get("location", ""),
            date=updated_report_data.get("date", ""),
            status=updated_report_data.get("status", ""),
            image_src=updated_report_data.get("image", ""),
            support_count=updated_report_data.get("support_count", 0),
            comment_count=updated_report_data.get("comment_count", len(comments_data)),
            solution_up_count=updated_report_data.get("solution_up_count", updated_report_data.get("solution_up_vote_count", 0)),
            solution_down_count=updated_report_data.get("solution_down_count", updated_report_data.get("solution_down_vote_count", 0)),
            is_logged_in_user=updated_report_data.get("is_logged_in_user", False),
            is_owner=updated_report_data.get("is_owner", False),
            comments=comments_data,
            current_user_profile_picture=updated_report_data.get("current_user_profile_picture", ""),
            current_user_id=updated_report_data.get("current_user_id", None),
            on_support_click=None,
            on_solution_up_click=handle_solution_up_click,
            on_solution_down_click=handle_solution_down_click,
            on_send_comment=handle_send_comment,
            on_delete_comment=handle_delete_comment,
        )
        
        # Update dialog content
        dialog_width = min(1400, (page.width * 0.95) if page.width else 1400)
        dialog_height = min(900, (page.height * 0.95) if page.height else 900)
        
        close_button = IconButton(
            icon=ft.Icons.CLOSE_ROUNDED,
            size=20,
            on_click=lambda e: (setattr(detail_dialog, "open", False), page.update()),
        )
        
        dialog_content_container = ft.Stack(
            width=dialog_width,
            height=dialog_height,
            controls=[
                ft.Container(
                    width=dialog_width,
                    height=dialog_height,
                    border_radius=RADIUS["lg"],
                    bgcolor="white",
                    clip_behavior=ft.ClipBehavior.HARD_EDGE,
                    content=detail_content,
                ),
                ft.Container(
                    top=16,
                    right=16,
                    content=close_button,
                ),
            ]
        )
        
        detail_dialog.content = dialog_content_container
        page.update()
    
    # Detail view content using DetailLaporanView (63/37 split)
    detail_content = DetailLaporanView(
        page=page,
        reporter=report_data.get("reporter", ""),
        title=report_data.get("title", ""),
        category=report_data.get("category", ""),
        description=report_data.get("description", ""),
        location=report_data.get("location", ""),
        date=report_data.get("date", ""),
        status=report_data.get("status", ""),
        image_src=report_data.get("image", ""),
        support_count=report_data.get("support_count", 0),
        comment_count=report_data.get("comment_count", 0),
        solution_up_count=report_data.get("solution_up_count", 0),
        solution_down_count=report_data.get("solution_down_count", 0),
        is_logged_in_user=report_data.get("is_logged_in_user", False),
        is_owner=report_data.get("is_owner", False),
        comments=comments_data,
        current_user_profile_picture=report_data.get("current_user_profile_picture", ""),
        current_user_id=report_data.get("current_user_id", None),
        on_support_click=None,
        on_solution_up_click=handle_solution_up_click,
        on_solution_down_click=handle_solution_down_click,
        on_send_comment=handle_send_comment,
        on_delete_comment=handle_delete_comment,
    )
    
    # Dialog content container
    dialog_width = min(1400, (page.width * 0.95) if page.width else 1400)
    dialog_height = min(900, (page.height * 0.95) if page.height else 900)
    
    # Verify detail_content is valid
    if detail_content is None:
        detail_content = ft.Text("Error: Could not load detail content")
    
    # Create the dialog content container with close button positioned absolutely
    dialog_content_container = ft.Stack(
        width=dialog_width,
        height=dialog_height,
        controls=[
            ft.Container(
                width=dialog_width,
                height=dialog_height,
                border_radius=RADIUS["lg"],
                bgcolor="white",
                clip_behavior=ft.ClipBehavior.HARD_EDGE,
                content=detail_content,
            ),
            # Close button positioned in top right
            ft.Container(
                top=16,
                right=16,
                content=close_button,
            ),
        ]
    )
    
    # Ensure dialog is closed before setting new content
    detail_dialog.open = False
    
    # Set the content - this must be set before opening
    detail_dialog.content = dialog_content_container
    
    # Verify content is properly set
    assert detail_dialog.content is not None, "Dialog content must not be None"
    
    # Now open the dialog
    detail_dialog.open = True
    page.update()
    
    # Call the original callback if provided
    if on_detail_click:
        on_detail_click(report_data)
