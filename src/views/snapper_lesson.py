import flet as ft
from wowki import Wowki


class SnapperLesson(ft.View):
    def __init__(self, route: str = "/"):
        super().__init__(route=route)

        self.bgcolor = "#101114"
        self.padding = 20
        self.wowki = Wowki()
        self.analysis_ref = ft.Ref[ft.Markdown]()
        self.component_ref = ft.Ref[ft.Markdown]()
        self.issues_ref = ft.Ref[ft.Markdown]()

        self.controls = [
            ft.SafeArea(
                content=ft.Column(
                    [
                        self.createHeader(),
                        ft.Container(height=20),
                        self.createMarkdown("Analysis", self.analysis_ref),
                        ft.Container(height=20),
                        self.wowki.webview_container,
                        ft.Container(height=20),
                        self.createMarkdown("Components", self.component_ref),
                        ft.Container(height = 20),
                        self.createMarkdown("Issues", self.issues_ref),
                        ft.Container(height=30)
                    ],
                    spacing=0,
                    scroll=ft.ScrollMode.AUTO,
                    height = 700,
                    expand=True
                )
            )
        ]

    def createHeader(self):
        return ft.Row(
            [
                ft.IconButton(
                    ft.Icons.ARROW_BACK_ROUNDED,
                    icon_color="#A0A0AA",
                    on_click=lambda e: self.page.navigate("/snapper")
                ),
                ft.Column(
                    [
                        ft.Text(
                            "Circuit Lab",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color="#FFFFFF"
                        ),
                        ft.Text(
                            "Interactive Lesson",
                            size=11,
                            color="#85858F"
                        )
                    ],
                    spacing=2,
                    expand=True
                ),
                ft.IconButton(
                    ft.Icons.MORE_VERT_ROUNDED,
                    icon_color="#85858F"
                )
            ],
            spacing=8
        )

    def createMarkdown(self, title, ref):
        return ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Container(
                                width=4,
                                height=20,
                                bgcolor="#8294F7",
                                border_radius=10
                            ),
                            ft.Text(
                                title,
                                size=17,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF"
                            )
                        ],
                        spacing=10,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    ft.Markdown(
                        """
    Placeholder text goes here.

    Another paragraph of placeholder text goes here.

    - Placeholder item
    - Placeholder item
                        """,
                        ref=ref,
                        selectable=True,
                        extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
                        md_style_sheet=ft.MarkdownStyleSheet(
                            p_text_style=ft.TextStyle(
                                size=13,
                                color="#B5B5C0"
                            ),
                            h1_text_style=ft.TextStyle(
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF"
                            ),
                            h2_text_style=ft.TextStyle(
                                size=18,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF"
                            ),
                            h3_text_style=ft.TextStyle(
                                size=15,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF"
                            ),
                            list_bullet_text_style=ft.TextStyle(
                                size=13,
                                color="#B5B5C0"
                            ),
                            code_text_style=ft.TextStyle(
                                size=12,
                                color="#8294F7"
                            ),
                            blockquote_text_style=ft.TextStyle(
                                size=13,
                                color="#A0A0AA"
                            )
                        )
                    )
                ],
                spacing=14,
                tight=True
            ),
            padding=18,
            bgcolor="#191A20",
            border=ft.Border.all(1, "#30313A"),
            border_radius=16
        )
    
    def update_circuit(self, page, lesson):
        self.analysis_ref.current.value = lesson.get("analysis")
        self.component_ref.current.value = lesson.get("components")
        self.issues_ref.current.value = lesson.get("issues")

        page.run_task(self.wowki.inject_diagram, lesson.get("diagram_json"))
        page.run_task(self.wowki.inject_code, lesson.get("code"))