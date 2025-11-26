import flet as ft
from views.components.detail_laporan import detail_laporan
from views.components.delete_popup import build_delete_popup_content
from views.components.komentar_detail import komentar_detail
from views.components.button_icon import IconButton
from theme import RADIUS, TEXT_STYLE, NEUTRALS
from controllers.issue_report_detail_controller import IssueReportDetailController
from controllers.issue_report_controller import IssueReportController
from controllers.session_controller import SessionController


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
    is_support_active=False,
    is_solution_up_active=False,
    is_solution_down_active=False,
    
    # --- LOGIC LOGIN ---
    is_logged_in_user=False,   # true = warga log in
    is_owner=False,            # true = user pemilik laporan
    user_role="guest",
    
    # Comments data
    comments=[],
    current_user_profile_picture="",
    
    # CALLBACKS
    on_support_click=None,
    on_solution_up_click=None,
    on_solution_down_click=None,
    on_send_comment=None,
    on_edit_click=None,
    on_delete_click=None,
    on_status_change=None,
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
                is_support_active=is_support_active,
                is_solution_up_active=is_solution_up_active,
                is_solution_down_active=is_solution_down_active,
                is_logged_in_user=is_logged_in_user,
                is_owner=is_owner,
                user_role=user_role,
                on_support_click=on_support_click,
                on_solution_up_click=on_solution_up_click,
                on_solution_down_click=on_solution_down_click,
                on_edit_click=on_edit_click,
                on_status_change=on_status_change,
                on_delete_click=on_delete_click,
            ),
            komentar_detail(
                comments=comments,
                current_user_profile_picture=current_user_profile_picture,
                can_comment=can_comment,
                on_send_comment=on_send_comment,
            ),
        ]
    )


# Global dialog instance
_detail_dialog = None


def get_detail_dialog(page):
    """Get or create the detail dialog instance"""
    global _detail_dialog
    if _detail_dialog is None:
        # Provide a minimal placeholder content so Flet AlertDialog always has something to render.
        # Real content is injected later by update_detail_dialog_content_full / open_detail_dialog.
        _detail_dialog = ft.AlertDialog(
            modal=True,
            content_padding=0,
            content=ft.Container(),  # non-empty placeholder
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
    
    # Work on a copy so we can enrich without mutating caller data
    normalized_report_data = dict(report_data or {})
    if "reporter_id" not in normalized_report_data:
        normalized_report_data["reporter_id"] = normalized_report_data.get("user_id") or normalized_report_data.get("issue_reporter_id")

    def _sync_count_aliases(target):
        target["support_count"] = target.get("support_vote_count", target.get("support_count", 0))
        target["solution_up_count"] = target.get("solution_up_vote_count", target.get("solution_up_count", 0))
        target["solution_down_count"] = target.get("solution_down_vote_count", target.get("solution_down_count", 0))
        target["comment_count"] = target.get("comment_count", len(target.get("comments", []) or []))

    _sync_count_aliases(normalized_report_data)

    def _compute_is_owner(data_dict):
        reporter_id = (
            data_dict.get("reporter_id")
            or data_dict.get("user_id")
            or data_dict.get("issue_reporter_id")
        )
        current_id = data_dict.get("current_user_id")
        is_owner = bool(reporter_id is not None and current_id is not None and str(reporter_id) == str(current_id))
        print(f"[DetailDialog] reporter_id={reporter_id} current_user_id={current_id} -> is_owner={is_owner}")
        return is_owner

    def _reaction_states(data_dict):
        support_active = data_dict.get("current_user_support_voted", 0) == 1
        solution_vote_type = data_dict.get("current_user_solution_vote_type", 0) or 0
        return {
            "is_support_active": support_active,
            "is_solution_up_active": solution_vote_type == 1,
            "is_solution_down_active": solution_vote_type == -1,
        }
    
    def _notify_parent(payload):
        if on_detail_click:
            try:
                on_detail_click(payload)
            except TypeError:
                on_detail_click()

    # attempt to load comments if not provided
    issue_id = normalized_report_data.get("id") or normalized_report_data.get("issue_report_id")
    comments_data = normalized_report_data.get("comments")
    if (not comments_data) and issue_id:
        try:
            resp = IssueReportDetailController.get_comments(issue_id)
            if isinstance(resp, dict) and resp.get("ok"):
                comments_data = resp.get("comments", [])
        except Exception:
            comments_data = comments_data or []
    if comments_data is None:
        comments_data = []
    
    # Get current session info for authorization checks
    current_user = SessionController.get_user()
    user_role = current_user.get_role() if current_user else None
    is_citizen = user_role in ("citizen", "warga")
    normalized_report_data["user_role"] = user_role or "guest"
    normalized_report_data["current_user_id"] = current_user.get_id() if current_user else None
    normalized_report_data["current_user_profile_picture"] = (
        current_user.get_image_path() if current_user and hasattr(current_user, "get_image_path") else normalized_report_data.get("current_user_profile_picture", "")
    )
    normalized_report_data["is_logged_in_user"] = is_citizen
    normalized_report_data["is_owner"] = _compute_is_owner(normalized_report_data)
    
    # Function to handle comment submission
    def handle_send_comment(comment_text: str):
        if not issue_id:
            return
        
        # Check if user can comment (frontend check - only citizens)
        if not is_citizen:
            page.snack_bar = ft.SnackBar(
                content=ft.Text("Hanya warga yang dapat mengirim komentar"),
                bgcolor="red"
            )
            page.snack_bar.open = True
            page.update()
            return
        
        try:
            resp = IssueReportDetailController.submit_comment(issue_id, comment_text)
            if isinstance(resp, dict) and resp.get("ok"):
                # Reload full issue report detail to get updated comment count
                detail_resp = IssueReportDetailController.get_issue_report_detail(issue_id)
                if isinstance(detail_resp, dict) and detail_resp.get("ok"):
                    full_report = detail_resp.get("issue_report", {})
                    updated_report_data = normalized_report_data.copy()
                    updated_report_data.update(full_report)
                    
                    # Reload comments after successful submission
                    comments_resp = IssueReportDetailController.get_comments(issue_id)
                    if isinstance(comments_resp, dict) and comments_resp.get("ok"):
                        # Update the dialog with new comments
                        new_comments = comments_resp.get("comments", [])
                        updated_report_data["comments"] = new_comments
                        updated_report_data["comment_count"] = len(new_comments)
                        _sync_count_aliases(updated_report_data)
                        # Recreate the detail view with updated comments
                        update_detail_dialog_content_full(page, updated_report_data)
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
    
    # Function to handle support vote
    def handle_support_click(e=None):
        if not issue_id:
            return
        
        # Only citizens can support
        if not is_citizen:
            page.snack_bar = ft.SnackBar(
                content=ft.Text("Hanya warga yang dapat memberikan dukungan"),
                bgcolor="red"
            )
            page.snack_bar.open = True
            page.update()
            return
        
        try:
            resp = IssueReportDetailController.toggle_support_vote(issue_id)
            if isinstance(resp, dict) and resp.get("ok"):
                # Reload full issue report detail to get updated support count
                detail_resp = IssueReportDetailController.get_issue_report_detail(issue_id)
                if isinstance(detail_resp, dict) and detail_resp.get("ok"):
                    full_report = detail_resp.get("issue_report", {})
                    updated_report_data = normalized_report_data.copy()
                    updated_report_data.update(full_report)
                    
                    # Reload comments
                    comments_resp = IssueReportDetailController.get_comments(issue_id)
                    if isinstance(comments_resp, dict) and comments_resp.get("ok"):
                        updated_report_data["comments"] = comments_resp.get("comments", [])
                    _sync_count_aliases(updated_report_data)
                    update_detail_dialog_content_full(page, updated_report_data)
                    _notify_parent(updated_report_data)
            else:
                # Show error message
                error_msg = resp.get("message", "Gagal memberikan dukungan")
                page.snack_bar = ft.SnackBar(content=ft.Text(error_msg), bgcolor="red")
                page.snack_bar.open = True
                page.update()
        except Exception as e:
            page.snack_bar = ft.SnackBar(content=ft.Text(f"Error: {str(e)}"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
    
    def _refresh_issue_detail(source_data=None):
        updated_report_data = normalized_report_data.copy()
        if isinstance(source_data, dict):
            updated_report_data.update(source_data)
        try:
            detail_resp = IssueReportDetailController.get_issue_report_detail(issue_id)
            if isinstance(detail_resp, dict) and detail_resp.get("ok"):
                updated_report_data.update(detail_resp.get("issue_report", {}))
        except Exception as exc:
            print(f"[DetailDialog] refresh detail failed: {exc}")
        try:
            comments_resp = IssueReportDetailController.get_comments(issue_id)
            if isinstance(comments_resp, dict) and comments_resp.get("ok"):
                updated_report_data["comments"] = comments_resp.get("comments", [])
        except Exception as exc:
            print(f"[DetailDialog] refresh comments failed: {exc}")
        _sync_count_aliases(updated_report_data)
        updated_report_data["is_owner"] = _compute_is_owner(updated_report_data)
        update_detail_dialog_content_full(page, updated_report_data)
        _notify_parent(updated_report_data)

    def handle_edit_issue(e=None):
        if not issue_id:
            return

        def _after_edit(updated_issue):
            _refresh_issue_detail(updated_issue or {})

        open_edit_issue_dialog(page, normalized_report_data, on_success=_after_edit)

    def handle_delete_issue(e=None):
        print("[DetailDialog] handle_delete_issue called, issue_id=", issue_id)
        if not issue_id:
            print("[DetailDialog] handle_delete_issue: no issue_id, abort")
            return

        def _perform_delete():
            try:
                resp = IssueReportDetailController.remove_issue_report(issue_id)
                if isinstance(resp, dict) and resp.get("ok"):
                    page.snack_bar = ft.SnackBar(content=ft.Text("Laporan berhasil dihapus"), bgcolor="green")
                    detail_dialog = get_detail_dialog(page)
                    if detail_dialog:
                        detail_dialog.open = False
                    _notify_parent({"deleted_issue_id": issue_id})
                else:
                    message = (resp or {}).get("message", "Gagal menghapus laporan")
                    page.snack_bar = ft.SnackBar(content=ft.Text(message), bgcolor="red")
                page.snack_bar.open = True
                page.update()
            except Exception as exc:
                page.snack_bar = ft.SnackBar(content=ft.Text(f"Error: {str(exc)}"), bgcolor="red")
                page.snack_bar.open = True
                page.update()

        # Reuse the global detail AlertDialog, but replace its content with the delete popup.
        detail_dialog = get_detail_dialog(page)
        print(f"[DetailDialog] handle_delete_issue: detail_dialog exists={bool(detail_dialog)}, open={getattr(detail_dialog, 'open', None)}")

        def _on_cancel(e=None):
            print("[DetailDialog] delete popup: cancel clicked")
            detail_dialog.open = False
            page.update()

        def _on_confirm(e=None):
            print("[DetailDialog] delete popup: confirm clicked")
            _perform_delete()
            # _perform_delete will close the dialog when successful.

        try:
            popup_content = build_delete_popup_content(_on_cancel, _on_confirm)
            detail_dialog.content = popup_content
            detail_dialog.open = True
            page.update()
            print("[DetailDialog] handle_delete_issue: delete popup content set on detail_dialog and opened")
        except Exception as exc:
            print(f"[DetailDialog] handle_delete_issue: exception while building delete popup: {exc}")
            page.snack_bar = ft.SnackBar(content=ft.Text(f"Error menampilkan popup hapus: {exc}"), bgcolor="red")
            page.snack_bar.open = True
            page.update()

    def handle_status_change(new_status):
        if not issue_id or not new_status:
            return
        try:
            resp = IssueReportDetailController.change_issue_report_status(issue_id, new_status)
            if isinstance(resp, dict) and resp.get("ok"):
                page.snack_bar = ft.SnackBar(content=ft.Text("Status berhasil diubah"), bgcolor="green")
                _refresh_issue_detail(resp.get("issue_report", {}))
            else:
                message = (resp or {}).get("message", "Gagal mengubah status")
                page.snack_bar = ft.SnackBar(content=ft.Text(message), bgcolor="red")
            page.snack_bar.open = True
            page.update()
        except Exception as exc:
            page.snack_bar = ft.SnackBar(content=ft.Text(f"Error: {str(exc)}"), bgcolor="red")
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
                updated_report_data = normalized_report_data.copy()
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
                    _sync_count_aliases(updated_report_data)
                    update_detail_dialog_content_full(page, updated_report_data)
                    _notify_parent(updated_report_data)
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
                updated_report_data = normalized_report_data.copy()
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
                    _sync_count_aliases(updated_report_data)
                    update_detail_dialog_content_full(page, updated_report_data)
                    _notify_parent(updated_report_data)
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
        _sync_count_aliases(updated_report_data)
        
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
        updated_report_data["comments"] = comments_data
        updated_report_data["is_owner"] = _compute_is_owner(updated_report_data)
        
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
            is_logged_in_user=(updated_report_data.get("user_role", "") in ("warga", "citizen")),  # Only citizens can interact
            is_owner=updated_report_data.get("is_owner", False),
            user_role=updated_report_data.get("user_role", "guest"),
            comments=comments_data,
            current_user_profile_picture=updated_report_data.get("current_user_profile_picture", ""),
            on_support_click=handle_support_click,
            on_solution_up_click=handle_solution_up_click,
            on_solution_down_click=handle_solution_down_click,
            on_send_comment=handle_send_comment,
            on_status_change=handle_status_change,
            on_edit_click=handle_edit_issue if updated_report_data.get("is_owner") else None,
            on_delete_click=handle_delete_issue if updated_report_data.get("is_owner") else None,
            **_reaction_states(updated_report_data),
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
        reporter=normalized_report_data.get("reporter", ""),
        title=normalized_report_data.get("title", ""),
        category=normalized_report_data.get("category", ""),
        description=normalized_report_data.get("description", ""),
        location=normalized_report_data.get("location", ""),
        date=normalized_report_data.get("date", ""),
        status=normalized_report_data.get("status", ""),
        image_src=normalized_report_data.get("image", ""),
        support_count=normalized_report_data.get("support_count", 0),
        comment_count=normalized_report_data.get("comment_count", len(comments_data)),
        solution_up_count=normalized_report_data.get("solution_up_count", normalized_report_data.get("solution_up_vote_count", 0)),
        solution_down_count=normalized_report_data.get("solution_down_count", normalized_report_data.get("solution_down_vote_count", 0)),
        is_logged_in_user=is_citizen,  # Only citizens are considered "logged in users" for reactions
        is_owner=normalized_report_data.get("is_owner", False),
        user_role=user_role or "guest",
        comments=comments_data,
        current_user_profile_picture=normalized_report_data.get("current_user_profile_picture", ""),
        on_support_click=handle_support_click,
        on_solution_up_click=handle_solution_up_click,
        on_solution_down_click=handle_solution_down_click,
        on_send_comment=handle_send_comment,
        on_status_change=handle_status_change,
        on_edit_click=handle_edit_issue if normalized_report_data.get("is_owner") else None,
        on_delete_click=handle_delete_issue if normalized_report_data.get("is_owner") else None,
        **_reaction_states(normalized_report_data),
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
    
    detail_dialog.open = False
    detail_dialog.content = dialog_content_container
    assert detail_dialog.content is not None, "Dialog content must not be None"
    detail_dialog.open = True
    page.update()


def open_edit_issue_dialog(page, report_data, on_success=None):
    if page is None:
        return
    issue_id = report_data.get("id") or report_data.get("issue_report_id")
    if not issue_id:
        return

    title_field = ft.TextField(
        label="Judul Laporan*",
        value=report_data.get("title", ""),
        width=420,
    )

    category_options = IssueReportController.issue_report_category_options()
    category_value = (report_data.get("category") or "").strip()
    category_field = ft.Dropdown(
        label="Kategori*",
        width=420,
        options=[ft.dropdown.Option(opt.title()) for opt in category_options],
        value=category_value.title() if category_value else None,
    )

    description_field = ft.TextField(
        label="Deskripsi Laporan*",
        value=report_data.get("description", ""),
        multiline=True,
        min_lines=6,
        width=420,
    )

    location_field = ft.TextField(
        label="Lokasi Masalah*",
        value=report_data.get("location", ""),
        width=420,
    )

    file_state = {"path": None, "name": None, "size": None}

    def _file_label():
        if file_state["path"]:
            size_text = f" ({file_state['size']})" if file_state["size"] else ""
            return f"{file_state['name']}{size_text}"
        if report_data.get("image"):
            return report_data.get("image")
        return "Belum ada file dipilih"

    file_text = ft.Text(_file_label(), color=NEUTRALS[600])

    def _set_file(file_obj):
        if file_obj:
            file_state["path"] = file_obj.path
            file_state["name"] = file_obj.name
            file_state["size"] = f"{round((file_obj.size or 0) / 1024, 1)} KB" if file_obj.size else None
        else:
            file_state["path"] = None
            file_state["name"] = None
            file_state["size"] = None
        file_text.value = _file_label()
        file_text.update()

    def _on_file_result(e: ft.FilePickerResultEvent):
        if e.files:
            _set_file(e.files[0])
        else:
            _set_file(None)

    file_picker = ft.FilePicker(on_result=_on_file_result)
    if file_picker not in page.overlay:
        page.overlay.append(file_picker)
        page.update()

    def _open_picker(e=None):
        file_picker.pick_files(allow_multiple=False)

    def _clear_file(e=None):
        _set_file(None)

    upload_card = ft.Container(
        width=420,
        padding=ft.padding.all(16),
        border=ft.border.all(1, NEUTRALS[200]),
        border_radius=RADIUS["md"],
        content=ft.Column(
            spacing=12,
            controls=[
                ft.Text("Unggah Media", style=TEXT_STYLE["t5"], color=NEUTRALS[900]),
                ft.Text("Ubah bukti laporan Anda di sini", style=TEXT_STYLE["p3"], color=NEUTRALS[600]),
                ft.Container(
                    bgcolor=NEUTRALS[50],
                    border_radius=RADIUS["sm"],
                    padding=ft.padding.all(12),
                    content=ft.Column(
                        spacing=8,
                        controls=[
                            file_text,
                            ft.Row(
                                spacing=8,
                                controls=[
                                    ft.OutlinedButton("Pilih File", on_click=_open_picker),
                                    ft.IconButton(ft.Icons.CLOSE, tooltip="Hapus file", on_click=_clear_file),
                                ],
                            ),
                            ft.Text("Hanya mendukung file .jpg, .png, .jpeg", style=TEXT_STYLE["caption"], color=NEUTRALS[500]),
                        ],
                    ),
                ),
            ],
        ),
    )

    form_column = ft.Column(
        spacing=20,
        controls=[
            ft.Text("Ubah Laporan", style=TEXT_STYLE["t3"], color=NEUTRALS[900]),
            ft.Text("Ubah informasi laporan Anda pada kolom di bawah ini", style=TEXT_STYLE["p2"], color=NEUTRALS[600]),
            title_field,
            category_field,
            description_field,
            location_field,
        ],
    )

    dialog_content = ft.Row(
        spacing=40,
        controls=[
            form_column,
            upload_card,
        ],
    )

    def _close_dialog(e=None):
        page.dialog.open = False
        page.update()

    def _handle_save(e=None):
        title_val = (title_field.value or "").strip()
        category_val = (category_field.value or "").strip().lower()
        description_val = (description_field.value or "").strip()
        location_val = (location_field.value or "").strip()

        if not all([title_val, category_val, description_val, location_val]):
            page.snack_bar = ft.SnackBar(content=ft.Text("Semua kolom wajib diisi"), bgcolor="red")
            page.snack_bar.open = True
            page.update()
            return

        payload = {
            "title": title_val,
            "category": category_val,
            "description": description_val,
            "location": location_val,
        }
        if file_state["path"]:
            payload["selected_file"] = file_state["path"]

        try:
            resp = IssueReportDetailController.edit_issue_report(issue_id, **payload)
            if isinstance(resp, dict) and resp.get("ok"):
                page.dialog.open = False
                page.update()
                if callable(on_success):
                    on_success(resp.get("issue_report", {}))
                page.snack_bar = ft.SnackBar(content=ft.Text("Laporan berhasil diperbarui"), bgcolor="green")
            else:
                message = (resp or {}).get("message", "Gagal memperbarui laporan")
                page.snack_bar = ft.SnackBar(content=ft.Text(message), bgcolor="red")
            page.snack_bar.open = True
            page.update()
        except Exception as exc:
            page.snack_bar = ft.SnackBar(content=ft.Text(f"Error: {str(exc)}"), bgcolor="red")
            page.snack_bar.open = True
            page.update()

    dialog = ft.AlertDialog(
        modal=True,
        content=dialog_content,
        actions=[
            ft.TextButton("Batal", on_click=_close_dialog),
            ft.FilledButton("Simpan", icon=ft.Icons.SAVE, on_click=_handle_save),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )
    page.dialog = dialog
    dialog.open = True
    page.update()
