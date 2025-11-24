import flet as ft
from theme import *
from views.auth_view import AuthView
from views.activity_history_view import ActivityHistoryView
from views.beranda_view import BerandaView
from views.components.side_bar import Sidebar
from controllers.authentication_controller import AuthenticationController
from pathlib import Path
from views.submit_issue_report_view import SubmitIssueReportView
from views.profile_view import ProfileView



def main(page: ft.Page):
    page.title = "Komplenin"
    # Global padding for the whole app so sidebar and pages are consistently inset
    page.padding = ft.padding.all(PADDING["md"])
    page.bgcolor = BASE["white"]

    # Konfigurasi Font
    page.fonts = {
        "Poppins": "assets/fonts/Poppins-Regular.ttf",
        "Poppins-Bold": "assets/fonts/Poppins-Bold.ttf",
        "Poppins-Medium": "assets/fonts/Poppins-Medium.ttf",
        "Poppins-SemiBold": "assets/fonts/Poppins-SemiBold.ttf",
    }
    page.theme = ft.Theme(font_family="Poppins")

    def route_change(e):
        page.views.clear()

        # --- ROUTE: LOGIN / AUTH ---
        if page.route == "/" or page.route == "/login":
            page.views.append(
                ft.View(
                    route="/",
                    controls=[AuthView(page)],
                    padding=0,
                    bgcolor=BASE["white"],
                )
            )

        # --- ROUTE: RIWAYAT AKTIVITAS (KHUSUS WARGA) ---
        elif page.route == "/issue_report_list":
            page.views.append(
                ft.View(
                    route="/issue_report_list",
                    controls=[
                        ft.Row(
                            expand=True,
                            spacing=0,
                            controls=[
                                Sidebar(selected="riwayat", page=page),
                                ft.Container(
                                    expand=True,
                                    bgcolor=NEUTRALS[100],
                                    content=ActivityHistoryView(page),
                                ),
                            ],
                        ),
                    ],
                    padding=page.padding,
                    bgcolor=BASE["white"],
                )
            )

        # --- ROUTE: BERANDA (KHUSUS PEMERINTAH) ---
        elif page.route == "/beranda":
            page.views.append(
                ft.View(
                    route="/beranda",
                    controls=[
                        # Layout Sidebar + BerandaView
                        ft.Row(
                            expand=True,
                            spacing=0,
                            controls=[
                                Sidebar(selected="beranda", page=page),
                                ft.Container(
                                    expand=True,
                                    padding=ft.padding.only(left=PADDING["md"]),
                                    content=BerandaView(page),
                                ),
                            ],
                        ),
                    ],
                    padding=page.padding,
                    bgcolor=BASE["white"],
                )
            )
        elif page.route == "/profile":
            page.views.append(
                ft.View(
                    route="/profile",
                    controls=[
                        ft.Row(
                            expand=True,
                            spacing=0,
                            controls=[
                                Sidebar(selected="profile", page=page),
                                ft.Container(
                                    expand=True,
                                    padding=ft.padding.only(left=PADDING["md"]),
                                    content=ProfileView(page),
                                ),
                            ],
                        ),
                    ],
                    padding=page.padding,
                    bgcolor=BASE["white"],
                )
            )

        
        elif page.route == "/laporkan":
            page.views.append(
                ft.View(
                    route="/laporkan",
                    controls=[
                        ft.Row(
                            expand=True,
                            spacing=0,
                            controls=[
                                Sidebar(selected="laporkan", page=page),
                                ft.Container(
                                    expand=True,
                                    padding=ft.padding.only(left=PADDING["md"]),
                                    content=SubmitIssueReportView(page),
                                ),
                            ],
                        ),
                    ],
                    padding=page.padding,
                    bgcolor=BASE["white"],
                )
            )


        page.update()

    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    # Auto-login support: if file `storage/temp/auto_login.txt` exists and contains a national id,
    # attempt an automatic login for convenience (development/testing).
    # try:
    #     auto_file = Path("storage/temp/auto_login.txt")
    #     if auto_file.exists():
    #         nid = auto_file.read_text(encoding='utf-8').strip()
    #         if nid:
    #             AuthenticationController.login_as_citizen_auto(nid)
    # except Exception:
    #     pass

    # For testing, start directly at beranda
    page.go("/")


ft.app(target=main, assets_dir="assets")