import os
import flet as ft


def main(page: ft.Page):
    page.title = "Cam Stream Sender"
    page.bgcolor = "#0c0f14"
    page.padding = 0

    html_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "android_sender.html")

    try:
        import flet_webview as fw

        webview = fw.WebView(
            url=f"file://{html_path}",
            expand=True,
        )
        page.add(webview)
    except ImportError:
        with open(html_path, "r", encoding="utf-8") as f:
            html_content = f.read()

        page.add(
            ft.SafeArea(
                ft.Container(
                    padding=20,
                    content=ft.Column(
                        [
                            ft.Text("Cam Stream Sender", size=22, weight=ft.FontWeight.BOLD, color="white"),
                            ft.Text(
                                "flet-webview is not installed yet, so this fallback screen is showing instead.",
                                color="#94a3b8",
                            ),
                            ft.Text(f"Loaded android_sender.html ({len(html_content)} bytes)", color="#10b981"),
                        ]
                    ),
                )
            )
        )


if __name__ == "__main__":
    ft.run(main)
