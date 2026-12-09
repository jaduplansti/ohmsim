import asyncio
import json
import flet as ft
import flet_webview as fwv


class Wowki:
    def __init__(self):
        self._page_ready = asyncio.Event()
        self.createWebview()

    def _on_page_ended(self, e):
        self._page_ready.set()

    def createWebview(self):
        self.webview = fwv.WebView(
        url="https://wokwi.com/projects/new/arduino-uno",
        on_page_ended=self._on_page_ended,
        expand=True,
        )

        self.webview_container = ft.Container(
        content=ft.Column(
            spacing=10,
            controls=[
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                ft.Row(
                    spacing=8,
                    controls=[
                    ft.Icon(
                        ft.Icons.MEMORY,
                        color="#7C9CFF",
                        size=20,
                    ),
                    ft.Text(
                        "WOKWI LAB",
                        weight=ft.FontWeight.BOLD,
                        size=13,
                        color="#E2E8F0",
                    ),
                    ],
                ),
                ft.Container(
                    content=ft.Row(
                    spacing=5,
                    controls=[
                        ft.Container(
                        width=7,
                        height=7,
                        bgcolor="#4ADE80",
                        border_radius=10,
                        ),
                        ft.Text(
                        "SIMULATOR",
                        size=10,
                        weight=ft.FontWeight.BOLD,
                        color="#4ADE80",
                        ),
                    ],
                    ),
                    bgcolor="#183329",
                    padding=ft.Padding.symmetric(
                    horizontal=10,
                    vertical=6,
                    ),
                    border_radius=20,
                ),
                ],
            ),
            ft.Container(
                content=self.webview,
                height=370,
                border_radius=12,
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                bgcolor="#111318",
            ),
            ft.Row(
                spacing=6,
                controls=[
                ft.Icon(
                    ft.Icons.INFO_OUTLINE,
                    size=14,
                    color="#8492A6",
                ),
                ft.Text(
                    "Build, modify, and simulate your circuit.",
                    size=11,
                    color="#8492A6",
                ),
                ],
            ),
            ],
        ),
        padding=14,
        bgcolor="#1C2029",
        border_radius=20,
        border=ft.Border.all(
            1,
            "#343C4B",
        ),
        shadow=ft.BoxShadow(
            blur_radius=18,
            spread_radius=1,
            color="#30000000",
            offset=ft.Offset(0, 5),
        ),
        )

        return self.webview_container

    async def _inject_file(self, filename: str, content: str):
        await self._page_ready.wait()

        js_code = f"""
        (async () => {{
            const targetFile = {json.dumps(filename)};
            const fileContent = {json.dumps(content)};

            for (let i = 0; i < 50; i++) {{
                if (window.monaco && window.monaco.editor && window.monaco.editor.getModels().length > 0) {{
                    break;
                }}
                await new Promise(r => setTimeout(r, 200));
            }}

            if (!window.monaco || !window.monaco.editor) {{
                return "ERROR: Monaco editor did not load in time";
            }}

            const tabs = Array.from(document.querySelectorAll('button, [role="tab"], span, div'));
            const targetTab = tabs.find(el => el.textContent && el.textContent.trim() === targetFile);
            if (targetTab) {{
                targetTab.click();
                await new Promise(r => setTimeout(r, 250));
            }}

            const models = window.monaco.editor.getModels();
            const targetModel = models.find(m => m.uri.path.endsWith(targetFile))
                || (targetFile === "sketch.ino" ? models[0] : models[models.length - 1]);

            if (targetModel) {{
                targetModel.setValue(fileContent);
                return `SUCCESS: ${{targetFile}} updated`;
            }}

            return `ERROR: ${{targetFile}} model not found`;
        }})();
        """

        return await self.webview.run_javascript(js_code)

    async def inject_code(self, code: str, filename: str = "sketch.ino"):
        return await self._inject_file(filename, code)

    async def inject_diagram(self, diagram_data: dict | str | None = None):
        payload_json = (
            diagram_data
            if isinstance(diagram_data, str)
            else json.dumps(diagram_data or {}, indent=2)
        )
        return await self._inject_file("diagram.json", payload_json)

    

