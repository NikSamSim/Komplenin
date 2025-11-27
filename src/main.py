import flet as ft
from theme import *
from views.auth_view import AuthView
from views.activity_history_view import ActivityHistoryView
from views.beranda_view import BerandaView
from views.components.side_bar import Sidebar
from views.submit_issue_report_view import SubmitIssueReportView
from views.profile_view import ProfileView
from views.dashboard_view import DashboardView

def main(page: ft.Page):
    page.title = "Komplenin"
    page.padding = ft.padding.all(PADDING["md"])
    page.bgcolor = BASE["white"]

    page.fonts = {
        "Poppins": "assets/fonts/Poppins-Regular.ttf",
        "Poppins-Bold": "assets/fonts/Poppins-Bold.ttf",
        "Poppins-Medium": "assets/fonts/Poppins-Medium.ttf",
        "Poppins-SemiBold": "assets/fonts/Poppins-SemiBold.ttf",
    }
    page.theme = ft.Theme(font_family="Poppins")

    def _app_layout(content_view, sidebar_selected_key):
        return ft.View(
            route=f"/{sidebar_selected_key}" if sidebar_selected_key != "profile" else "/profile",
            controls=[
                ft.Row(
                    expand=True,
                    spacing=0,
                    controls=[
                        Sidebar(selected=sidebar_selected_key, page=page),
        
                        # CONTENT AREA (Kanan)
                        ft.Container(
                            expand=True,
                            padding=ft.padding.only(left=PADDING["md"]),
                            content=content_view
                        ),
                    ],
                ),
            ],
            padding=page.padding,
            bgcolor=BASE["white"],
        )

    def route_change(e):
        page.views.clear()

        # --- LOGIN ---
        if page.route == "/" or page.route == "/login":
            page.views.append(
                ft.View(
                    route="/",
                    controls=[AuthView(page)],
                    padding=0,
                    bgcolor=BASE["white"],
                )
            )

        # --- BERANDA ---
        elif page.route == "/beranda":
            # Sidebar key: 'beranda'
            page.views.append(_app_layout(BerandaView(page), "beranda"))
        # --- DASHBOARD (government) ---
        elif page.route == "/dashboard":
            # Check role before showing dashboard
            from controllers.session_controller import SessionController
            user = SessionController.get_user()
            role = user.get_role() if user else None
            if role != "government":
                page.go("/beranda")
            else:
                try:
                    page.views.append(_app_layout(DashboardView(page), "dashboard"))
                except Exception as e:
                    print(f"[DASHBOARD ERROR] {e}")
                    import traceback
                    traceback.print_exc()
        
        # --- RIWAYAT ---
        elif page.route == "/issue_report_list":
            content = ft.Container(
                expand=True,
                bgcolor=NEUTRALS[100], 
                content=ActivityHistoryView(page)
            )
            page.views.append(_app_layout(content, "riwayat"))

        # --- LAPORKAN ---
        elif page.route == "/laporkan":
            page.views.append(_app_layout(SubmitIssueReportView(page), "laporkan"))

        # --- PROFILE ---
        elif page.route == "/profile":
            page.views.append(_app_layout(ProfileView(page), "profile"))

        page.update()

    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go("/")

ft.app(target=main, assets_dir="assets")