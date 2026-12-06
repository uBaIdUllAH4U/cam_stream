import os
import flet as ft


def main(page: ft.Page):
    page.title = "Cam Stream Sender"
    page.bgcolor = "#0c0f14"
    page.padding = 0

    html_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "android_sender.html")
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    # Use WebView if available in your Flet build, or fall back to a clear message
    if hasattr(ft, "WebView"):
        webview = ft.WebView(
            url=f"file://{html_path}",
            expand=True,
        )
        page.add(webview)
    else:
        page.add(
            ft.SafeArea(
                ft.Container(
                    padding=20,
                    content=ft.Column(
                        [
                            ft.Text("Cam Stream Sender", size=22, weight=ft.FontWeight.BOLD, color="white"),
                            ft.Text(
                                "Loaded android_sender.html successfully. Use a WebView-enabled Flet/Android build to render camera access.",
                                color="#94a3b8",
                            ),
                            ft.Text(f"HTML size: {len(html_content)} bytes", color="#10b981"),
                        ]
                    ),
                )
            )
        )


if __name__ == "__main__":
    ft.app(target=main)