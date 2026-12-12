
import flet as ft
import flet_camera as fc

from ai import Ai


class Snapper(ft.View):
    def __init__(self, route: str = "/"):
        super().__init__(route=route)

        self.current_camera_ref = ft.Ref[fc.Camera]()
        self.capture_button_ref = ft.Ref[ft.Button]()
        self.model_description_ref = ft.Ref[ft.Text]()
        self.api_key_field_ref = ft.Ref[ft.TextField]()

        self.selected_model = "gemini"
        self.selected_sample = None
        self.current_image = None

        self.samples = [
            {
                "name": "7 display",
                "description": "Basic Pushbutton",
                "image": "https://techatronic.com/wp-content/uploads/2021/04/IMG_20220302_130757.jpg"
            },
            {
                "name": "Led Circuit",
                "description": "Basic Led example",
                "image": "https://docs.arduino.cc/static/d2b1af9db9cbaf9a93b615a320b59cc2/a6d36/circuit.png"
            },
            {
                "name": "Pushbutton 1 Circuit",
                "description": "Even more Basic pushbutton example",
                "image": "https://roboticsbackend.com/wp-content/uploads/2020/12/arduino_push_button_no_pull_up_down.png"
            }, # 
            {
                "name": "Led Pushbutton Circuit",
                "description": "Basic Led Pushbutton example",
                "image": "https://csg.us-east-1.prd.tinkercad.com/things/9lfJOsJYn1b/t725.png?rev=1566602409406000000&s=&v=1&type=circuits"
            },
        ]

        self.sample_cards = []

        self.bgcolor = "#101114"
        self.padding = 20
        self.controls = [
            ft.SafeArea(
                ft.Column(
                    [
                        self.create_header(),
                        ft.Container(height=15),
                        self.createWarningHeader(),
                        ft.Container(height = 15),
                        self.create_camera_section(),
                        ft.Container(height=15),
                        self.createModelSelection(),
                        ft.Container(height=15),
                        self.createSelectSamples(),
                        ft.Container(height=20),
                        self.create_capture_button(),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=0,
                    height = 700,
                    scroll=ft.ScrollMode.AUTO,
                    expand=True
                )
            )
        ]

    def did_mount(self):
        self.page.run_task(self.init_camera)

    def createWarningHeader(self):
        return ft.Container(
            content = ft.Row(controls = [
                ft.Icon(ft.Icons.WARNING),
                ft.Text("Highly Experimental!")
            ]),
            expand = True,
            border_radius = 2,
            bgcolor = "#fe5f1d",
         
        )

    async def init_camera(self):
        try:
            cameras = await self.current_camera_ref.current.get_available_cameras()

            if cameras:
                await self.current_camera_ref.current.initialize(
                    description=cameras[0],
                    resolution_preset=fc.ResolutionPreset.MEDIUM,
                )

                self.capture_button_ref.current.disabled = False

            self.update()

        except Exception:
            self.update()

    def create_header(self):
        return ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(
                            ft.Icons.CAMERA_ALT_ROUNDED,
                            color="#8B9CF7",
                            size=25
                        ),
                        ft.Text(
                            "Snapper",
                            size=23,
                            weight=ft.FontWeight.BOLD,
                            color="#FFFFFF"
                        ),
                        ft.Container(expand=True),
                        
                        ft.IconButton(
                            ft.Icons.SETTINGS_OUTLINED,
                            icon_color="#A0A0AA",
                            tooltip="Settings",
                            on_click = self.handleSettings
                        ),
                        ft.IconButton(
                            ft.Icons.HOME,
                            icon_color="#A0A0AA",
                            tooltip="Dashboard",
                            on_click = lambda: self.page.navigate("/dashboard")
                        )
                    ],
                    alignment=ft.MainAxisAlignment.START
                ),
                ft.Text(
                    "Capture or select a circuit to analyze.",
                    size=14,
                    color="#85858F"
                )
            ],
            spacing=5
        )

    def create_camera_section(self):
        return ft.Container(
            content=ft.Stack(
                [
                    ft.Container(
                        content=self.create_camera(),
                        width=350,
                        height=350,
                        border_radius=20,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS
                    ),
                    ft.Container(
                        content=ft.Row(
                            [
                                ft.Icon(
                                    ft.Icons.FIBER_MANUAL_RECORD,
                                    size=9,
                                    color="#65D6A1"
                                ),
                                ft.Text(
                                    "LIVE PREVIEW",
                                    size=10,
                                    weight=ft.FontWeight.BOLD,
                                    color="#FFFFFF"
                                )
                            ],
                            spacing=6
                        ),
                        bgcolor="#99000000",
                        padding=10,
                        border_radius=20,
                        left=12,
                        top=12
                    )
                ],
                width=350,
                height=350
            ),
            padding=5,
            border=ft.Border.all(1, "#30313A"),
            border_radius=24,
            bgcolor="#191A20"
        )

    def create_camera(self):
        return fc.Camera(
            ref=self.current_camera_ref,
            width=350,
            height=350,
            preview_enabled=True,
        )

    def createModelSelection(self):
        return ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Icon(
                                ft.Icons.AUTO_AWESOME_ROUNDED,
                                color="#8294F7",
                                size=18
                            ),
                            ft.Text(
                                "AI Model",
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF"
                            )
                        ],
                        spacing=8
                    ),
                    ft.Dropdown(
                        value="gemini",
                        options=[
                            ft.dropdown.Option(
                                key="gemini",
                                text="🚀  Gemini - Fast"
                            ),
                            ft.dropdown.Option(
                                key="chatgpt",
                                text="🎯  ChatGPT - Detailed"
                            ),
                            ft.dropdown.Option(
                                key="custom",
                                text="🧠  Custom Model"
                            )
                        ],
                        border_radius=12,
                        border_color="#30313A",
                        focused_border_color="#8294F7",
                        bgcolor="#202127",
                        color="#FFFFFF",
                        text_size=13,
                        content_padding=12,
                        on_select=self.handleModelSelection
                    ),
                    ft.Text(
                        "🚀 Fast multimodal analysis with quick response times.",
                        ref=self.model_description_ref,
                        size=11,
                        color="#85858F"
                    )
                ],
                spacing=10
            ),
            padding=15,
            bgcolor="#191A20",
            border_radius=16,
            border=ft.Border.all(1, "#30313A"),
            width=350
        )

    def handleModelSelection(self, e):
        descriptions = {
            "gemini": "🚀 Fast multimodal analysis with quick response times.",
            "chatgpt": "🎯 Detailed reasoning for comprehensive circuit analysis.",
            "custom": "🧠 Run your own trained or locally hosted model."
        }

        self.selected_model = e.control.value
        self.model_description_ref.current.value = descriptions[self.selected_model]
        self.update()

    def createSelectSamples(self):
        return ft.Container(
            content=ft.Column(
                [
                    ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Icon(
                                        ft.Icons.GRID_VIEW_ROUNDED,
                                        color="#8294F7",
                                        size=18
                                    ),
                                    ft.Text(
                                        "Try a Sample",
                                        size=15,
                                        weight=ft.FontWeight.BOLD,
                                        color="#FFFFFF"
                                    ),
                                    ft.Container(expand=True),
                                    ft.Text(
                                        "3 SAMPLES",
                                        size=10,
                                        color="#777986",
                                        weight=ft.FontWeight.BOLD
                                    )
                                ],
                                spacing=8
                            ),
                            ft.Text(
                                "Choose an example circuit to test the scanner.",
                                size=11,
                                color="#85858F"
                            )
                        ],
                        spacing=5
                    ),
                    ft.GridView(
                        runs_count=2,
                        max_extent=160,
                        child_aspect_ratio=0.95,
                        spacing=10,
                        run_spacing=10,
                        height=270,
                        controls=self.sample_cards
                    )
                ],
                spacing=14
            ),
            padding=15,
            bgcolor="#191A20",
            border=ft.Border.all(1, "#30313A"),
            border_radius=18,
            width=350
        )

    def createSampleCard(self, index):
        sample = self.samples[index]

        card_ref = ft.Ref[ft.Container]()
        check_ref = ft.Ref[ft.Icon]()

        card = ft.Container(
            ref=card_ref,
            content=ft.Column(
                [
                    ft.Stack(
                        [
                            ft.Container(
                                content=ft.Image(
                                    src=sample["image"],
                                    fit=ft.BoxFit.CONTAIN,
                                    width=140,
                                    height=105,
                                    error_content=ft.Icon(
                                        ft.Icons.BROKEN_IMAGE_OUTLINED,
                                        color="#85858F",
                                        size=30
                                    )
                                ),
                                width=140,
                                height=105,
                                bgcolor="#101114",
                                border_radius=10,
                                alignment=ft.Alignment.CENTER
                            ),
                            ft.Container(
                                content=ft.Icon(
                                    ft.Icons.CHECK_CIRCLE_ROUNDED,
                                    color="#8294F7",
                                    size=19,
                                    ref=check_ref
                                ),
                                right=5,
                                top=5,
                                visible=False
                            )
                        ]
                    ),
                    ft.Column(
                        [
                            ft.Text(
                                sample["name"],
                                size=12,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF",
                                max_lines=1
                            ),
                            ft.Text(
                                sample["description"],
                                size=10,
                                color="#85858F",
                                max_lines=1
                            )
                        ],
                        spacing=3
                    )
                ],
                spacing=8
            ),
            padding=9,
            bgcolor="#202127",
            border=ft.Border.all(1, "#30313A"),
            border_radius=14,
            ink=True,
            on_click=lambda e: self.handleSampleSelection(index)
        )

        self.sample_cards.append(card)

        if not hasattr(self, "sample_card_refs"):
            self.sample_card_refs = []

        self.sample_card_refs.append({
            "card": card_ref,
            "check": check_ref
        })

        return card

    def handleSampleSelection(self, index):
        self.selected_sample = index
        self.current_image = self.samples[index]["image"]

        for i, refs in enumerate(self.sample_card_refs):
            selected = i == index

            refs["card"].current.border = ft.Border.all(
                1.5 if selected else 1,
                "#8294F7" if selected else "#30313A"
            )

            refs["card"].current.bgcolor = (
                "#252733" if selected else "#202127"
            )

            refs["check"].current.visible = selected

        self.update()
        self.page.show_dialog(self.createDialog(self.current_image))

    def create_capture_button(self):
        for i in range(len(self.samples)):
            self.createSampleCard(i)

        return ft.Container(
            content=ft.Button(
                ref=self.capture_button_ref,
                content=ft.Row(
                    [
                        ft.Icon(ft.Icons.CAMERA_ALT_ROUNDED),
                        ft.Text(
                            "Capture Image",
                            weight=ft.FontWeight.BOLD
                        )
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10
                ),
                on_click=self.capture,
                disabled=True,
                style=ft.ButtonStyle(
                    bgcolor="#8294F7",
                    color="#FFFFFF",
                    padding=20,
                    shape=ft.RoundedRectangleBorder(radius=14)
                ),
                width=350
            )
        )

    async def capture(self, e=None):
        try:
            image_bytes = await self.current_camera_ref.current.take_picture()

            self.current_image = image_bytes
            self.page.show_dialog(self.createDialog(image_bytes))
            self.page.update()
        except:
            self.page.show_dialog(ft.AlertDialog(title = "Error!", content = ft.Text("An exiting capture is already being processed, calm down.")))

    def createDialog(self, img):
        return ft.AlertDialog(
            modal=True,
            bgcolor="#191A20",
            shape=ft.RoundedRectangleBorder(radius=22),
            title=ft.Row(
                [
                    ft.Icon(
                        ft.Icons.IMAGE_ROUNDED,
                        color="#8294F7",
                        size=22
                    ),
                    ft.Text(
                        "Image Preview",
                        size=19,
                        weight=ft.FontWeight.BOLD,
                        color="#FFFFFF"
                    ),
                    ft.Container(expand=True),
                    ft.IconButton(
                        ft.Icons.CLOSE_ROUNDED,
                        icon_color="#85858F",
                        on_click=lambda e: self.page.pop_dialog()
                    )
                ],
                spacing=8
            ),
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.Container(
                            content=ft.Image(
                                src=img,
                                fit=ft.BoxFit.CONTAIN,
                                width=320,
                                height=300
                            ),
                            width=320,
                            height=300,
                            bgcolor="#101114",
                            border_radius=16,
                            alignment=ft.Alignment.CENTER,
                            border=ft.Border.all(1, "#30313A")
                        ),
                        ft.Text(
                            "Review your captured image before proceeding.",
                            size=12,
                            color="#85858F",
                            text_align=ft.TextAlign.CENTER
                        )
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=12,
                    tight=True
                ),
                width=320
            ),
            actions=[
                ft.TextButton(
                    "Retake",
                    icon=ft.Icons.REPLAY_ROUNDED,
                    on_click=lambda e: self.page.pop_dialog(),
                    style=ft.ButtonStyle(
                        color="#A0A0AA"
                    )
                ),
                ft.Button(
                    "Use Image",
                    icon=ft.Icons.CHECK_ROUNDED,
                    on_click=self.analyze_photo,
                    style=ft.ButtonStyle(
                        bgcolor="#8294F7",
                        color="#FFFFFF",
                        shape=ft.RoundedRectangleBorder(radius=12)
                    )
                )
            ],
            actions_alignment=ft.MainAxisAlignment.END
        )

    def analyze_photo(self, e):
        self.page.pop_dialog()
        try:                
            ai = Ai(getattr(self.page, "api_key"))
            response = ai.analyze_circuit(self.current_image)
            self.page.current_circuit = response
            self.page.navigate("/snapper-lesson")
        except:
            self.page.show_dialog(ft.AlertDialog(title = "Error!", content = ft.Text("Something went wrong, model is temporarily unavailable")))

    def handleSettings(self):
        self.api_key_field = ft.TextField(
            label="API Key",
            hint_text="Enter your API key",
            password=True,
            can_reveal_password=True,
            border_radius=10,
            border_color="#30313A",
            focused_border_color="#8294F7",
            bgcolor="#191A20",
            color="#FFFFFF",
            prefix_icon=ft.Icons.KEY,
            ref = self.api_key_field_ref
        )

        self.page.show_dialog(
            ft.AlertDialog(
                modal=True,
                title=ft.Text(
                    "API Key Settings",
                    size=18,
                    weight=ft.FontWeight.BOLD
                ),
                content=ft.Column(
                    [
                        ft.Text(
                            "Enter your API key to enable circuit analysis.",
                            size=13,
                            color="#A0A0AA"
                        ),
                        self.api_key_field
                    ],
                    tight=True,
                    spacing=16
                ),
                actions=[
                    ft.TextButton(
                        "Cancel",
                        on_click=lambda e: self.page.pop_dialog()
                    ),
                    ft.Button(
                        "Save Key",
                        on_click=self.handleSaveApiKey,
                        bgcolor="#8294F7",
                        color="#FFFFFF"
                    )
                ],
                actions_alignment=ft.MainAxisAlignment.END,
                bgcolor="#191A20",
                shape=ft.RoundedRectangleBorder(radius=16)
            )
        )
    

    def handleSaveApiKey(self):
        api_key = self.api_key_field_ref.current.value
        if api_key:
            self.page.api_key = api_key 
            self.page.pop_dialog()