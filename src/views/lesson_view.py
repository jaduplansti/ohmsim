import flet as ft 
import flet_lottie as ftl 

class LessonView(ft.View):
    def init(self):
        self.lessons_col_ref = ft.Ref[ft.Column]()
        self.header_ref = ft.Ref[ft.Container]()
        self.header_title_ref = ft.Ref[ft.Text]()
        self.header_lesson_count_ref = ft.Ref[ft.Text]()
        self.progress_ref = ft.Ref[ft.ProgressBar]()
        self.progress_count_ref = ft.Ref[ft.Text]()
        self.progress_text_ref = ft.Ref[ft.Text]()
      
        self.controls = [
            ft.SafeArea(
                self.createMainColumn()
            )
        ]
        self.lesson = None 

    def createMainColumn(self):
        return ft.Column(
            controls = [
                self.createHeader(),
                ft.Divider(),
                self.createLessons()
            ]
        )
    
    def createLessons(self):
        return ft.Column(
            ref = self.lessons_col_ref,
            scroll = ft.ScrollMode.AUTO,
            horizontal_alignment = ft.CrossAxisAlignment.CENTER,
            height = 550,
            controls = [

            ]
        )

    
    def createHeader(self):
        return ft.Container(
            ref = self.header_ref,
            content = ft.Column(
                controls = [
                    ft.Row(
                        controls = [
                            ft.Column(
                                controls = [
                                    ft.Text(
                                        "LESSON 03",
                                        ref = self.header_lesson_count_ref,
                                        size = 11,
                                        weight = ft.FontWeight.BOLD,
                                        color = ft.Colors.BLUE_400,
                                    ),
                                    ft.Text(
                                        "Lesson Title Here",
                                        ref = self.header_title_ref,
                                        size = 22,
                                        weight = ft.FontWeight.BOLD,
                                    ),
                                ],
                                spacing = 3,
                                expand = True,
                            ),
                            ft.Container(
                                content = ft.Text(
                                    "1 / 5",
                                    ref = self.progress_count_ref,
                                    size = 13,
                                    weight = ft.FontWeight.BOLD,
                                    color = ft.Colors.BLUE_300,
                                ),
                                padding = ft.Padding.symmetric(horizontal = 12, vertical = 7),
                                bgcolor = ft.Colors.SURFACE_CONTAINER_HIGH,
                                border_radius = 10,
                            ),
                        ],
                        vertical_alignment = ft.CrossAxisAlignment.CENTER,
                    ),
                    ft.Row(
                        controls = [
                            ft.ProgressBar(
                                value = 0.1,
                                ref = self.progress_ref,
                                expand = True,
                                color = ft.Colors.BLUE_400,
                                bgcolor = ft.Colors.SURFACE_CONTAINER_HIGH,
                            ),
                            ft.Text(
                                "10%",
                                ref = self.progress_text_ref,
                                size = 12,
                                color = ft.Colors.ON_SURFACE_VARIANT,
                            ),
                        ],
                        spacing = 12,
                        vertical_alignment = ft.CrossAxisAlignment.CENTER,
                    ),
                ],
                spacing = 14,
            ),
            padding = 20,
            bgcolor = ft.Colors.SURFACE,
            border_radius = 15,
        )
    
    def showDialog(self, text, correct : bool, on_click):
        icon = ft.Icons.CHECK_CIRCLE_ROUNDED if correct else ft.Icons.ERROR_ROUNDED 
        color = ft.Colors.GREEN if correct else ft.Colors.RED 
        title = "Correct!" if correct else "Wrong!"

        self.page.show_dialog(
            ft.AlertDialog(
                modal=True,
                bgcolor="#142238",
                title=ft.Row(
                    controls=[
                        ft.Icon(
                            icon,
                            color,
                            size=28
                        ),
                        ft.Text(
                            title,
                            color="#F1F5F9",
                            size=20,
                            weight=ft.FontWeight.BOLD
                        )
                    ],
                    spacing=10
                ),
                content=ft.Text(
                    text,
                    color="#94A3B8",
                    size=14
                ),
                actions=[
                    ft.TextButton(
                        "Continue",
                        style=ft.ButtonStyle(
                            color="#38BDF8"
                        ),
                        on_click = on_click
                    )
                ],
                actions_alignment=ft.MainAxisAlignment.END,
                shape=ft.RoundedRectangleBorder(radius=16)
            )
        )

    
    def createMarkdownText(self, text, ref, on_delete):
        return ft.Container(
            ref = ref,
            content=ft.Markdown(
                text,
                selectable=True,
                extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
            ),
            padding=20,
            bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.WHITE),
            border=ft.Border.all(
                1,
                ft.Colors.with_opacity(0.12, ft.Colors.WHITE)
            ),
            border_radius=16,
            animate_opacity = 200,
            on_animation_end = on_delete
        )

    
    def createNextButton(self, on_click):
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Text(
                        "Continue",
                        size=16,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE,
                    ),
                    ftl.Lottie(
                        src="https://useanimations.com/icons/arrow-right.json",
                        width=45,
                        height=45,
                        repeat=True,
                    ),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=10,
            ),
            bgcolor=ft.Colors.PURPLE_600,
            border_radius=14,
            padding=ft.Padding.symmetric(horizontal=20, vertical=8),
            width=float("inf"),
            height=60,
            ink=True,
            on_click = on_click

        )

    def createGenericContainer(self, content):
        return ft.Container(
            content = content, 
            bgcolor="#142238",
            border_radius=18,
            padding=20,
        )

    
    
    def createGenericAskContainer(self, question):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Icon(
                                ft.Icons.PSYCHOLOGY_OUTLINED,
                                color=ft.Colors.PURPLE_300,
                                size=22,
                            ),
                            ft.Text(
                                "QUICK CHECK",
                                size=12,
                                weight=ft.FontWeight.BOLD,
                                color=ft.Colors.PURPLE_300,
                            ),
                        ],
                        spacing=8,
                    ),
                    ft.Text(
                        question,
                        size=18,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE,
                    ),
                    ft.Text(
                        "Choose the correct answer below.",
                        size=12,
                        color=ft.Colors.GREY_400,
                    ),
                ],
                spacing=12,
            ),
            padding=20,
            border_radius=16,
            bgcolor=ft.Colors.with_opacity(0.07, ft.Colors.WHITE),
            border=ft.Border.all(
                1,
                ft.Colors.with_opacity(0.12, ft.Colors.WHITE),
            ),
        )


    def createGenericQuizButtons(self, items, on_click):
        buttons = []

        for index, item in enumerate(items):
            buttons.append(
                ft.Button(
                    content=ft.Text(
                        item,
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    expand=True,
                    height=65,
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=14),
                        bgcolor=ft.Colors.with_opacity(
                            0.08, ft.Colors.WHITE
                        ),
                        color=ft.Colors.WHITE,
                        side=ft.BorderSide(
                            1,
                            ft.Colors.with_opacity(0.15, ft.Colors.WHITE)
                        ),
                    ),
                    on_click=lambda e, i=index: on_click(i),
                )
            )

        rows = []

        for i in range(0, len(buttons), 2):
            rows.append(
                ft.Row(
                    controls=buttons[i:i + 2],
                    spacing=10,
                )
            )

        return ft.Container(
            content=ft.Column(
                controls=rows,
                spacing=10,
            ),
            padding=12,
            border_radius=16,
        )

    def createQuestionBuddy(self):
        return ft.Image(
            height = 100,
            width = 100,
            src = "https://media.tenor.com/hlPattPZEW0AAAAj/question-mark.gif"
        )

    def createGenericQuizFillBlanks(self, question, answers, drag_complete):
        before, _, after = question.partition("{}")

        answer_text = ft.Text(
            "DROP ANSWER",
            size=13,
            color=ft.Colors.CYAN_300,
            weight=ft.FontWeight.BOLD,
            text_align=ft.TextAlign.CENTER,
        )

        target = ft.DragTarget(
            group="answers",
            on_accept=lambda e: (
                setattr(answer_text, "value", e.src.data),
                setattr(answer_text, "color", ft.Colors.WHITE),
                answer_text.update(),
                drag_complete(e.src.data),
            ),
            content=ft.Container(
                content=answer_text,
                width=150,
                padding=14,
                alignment=ft.Alignment.CENTER,
                bgcolor=ft.Colors.with_opacity(0.12, ft.Colors.CYAN),
                border=ft.Border.all(2, ft.Colors.CYAN_400),
                border_radius=12,
            ),
        )

        question_card = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Icon(
                                ft.Icons.LIGHTBULB_OUTLINE,
                                color=ft.Colors.AMBER_300,
                                size=20,
                            ),
                            ft.Text(
                                "COMPLETE THE SENTENCE",
                                size=11,
                                weight=ft.FontWeight.BOLD,
                                color=ft.Colors.GREY_400,
                            ),
                        ],
                        spacing=8,
                    ),
                    ft.Row(
                        controls=[
                            ft.Text(before, size=17, weight=ft.FontWeight.BOLD),
                            target,
                            ft.Text(after, size=17, weight=ft.FontWeight.BOLD),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        wrap=True,
                        spacing=6,
                    ),
                ],
                spacing=20,
            ),
            padding=20,
            border_radius=18,
            bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.WHITE),
            border=ft.Border.all(
                1,
                ft.Colors.with_opacity(0.12, ft.Colors.WHITE),
            ),
            width=float("inf"),
        )

        answer_controls = []

        for answer in answers:
            answer_controls.append(
                ft.Draggable(
                    group="answers",
                    data=answer,
                    content=ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Icon(
                                    ft.Icons.DRAG_INDICATOR,
                                    color=ft.Colors.GREY_500,
                                    size=18,
                                ),
                                ft.Text(
                                    answer,
                                    size=14,
                                    weight=ft.FontWeight.BOLD,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=5,
                        ),
                        padding=15,
                        alignment=ft.Alignment.CENTER,
                        border_radius=14,
                        bgcolor=ft.Colors.with_opacity(0.07, ft.Colors.WHITE),
                        border=ft.Border.all(
                            1,
                            ft.Colors.with_opacity(0.15, ft.Colors.WHITE),
                        ),
                    ),
                    content_feedback=ft.Container(
                        content=ft.Text(
                            answer,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.WHITE,
                        ),
                        padding=14,
                        bgcolor=ft.Colors.CYAN_900,
                        border_radius=12,
                    ),
                )
            )

        answer_rows = []

        for i in range(0, len(answer_controls), 2):
            answer_rows.append(
                ft.Row(
                    controls=answer_controls[i:i + 2],
                    spacing=10,
                    alignment=ft.MainAxisAlignment.CENTER,
                )
            )

        answer_section = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(
                            "WORD BANK",
                            size=11,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.GREY_400,
                        ),
                        ft.Container(expand=True),
                        ft.Icon(
                            ft.Icons.TOUCH_APP,
                            size=16,
                            color=ft.Colors.GREY_500,
                        ),
                        ft.Text(
                            "Drag an answer",
                            size=11,
                            color=ft.Colors.GREY_500,
                        ),
                    ],
                ),
                ft.Column(
                    controls=answer_rows,
                    spacing=10,
                ),
            ],
            spacing=12,
        )

        return ft.Column(
            controls=[
                question_card,
                answer_section,
            ],
            spacing=20,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def createGenericFormulaContainer(self, formula, title, description):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Icon(
                                ft.Icons.FUNCTIONS,
                                color=ft.Colors.CYAN_300,
                                size=20,
                            ),
                            ft.Text(
                                title,
                                size=13,
                                weight=ft.FontWeight.BOLD,
                            ),
                        ],
                        spacing=8,
                    ),
                    ft.Container(
                        content=ft.Text(
                            formula,
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.CYAN_300,
                            text_align=ft.TextAlign.CENTER,
                        ),
                        alignment=ft.Alignment.CENTER,
                        padding=20,
                        bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.CYAN),
                        border_radius=14,
                        width=float("inf"),
                    ),
                    ft.Text(
                        description,
                        size=13,
                        color=ft.Colors.GREY_400,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                spacing=12,
            ),
            padding=18,
            border_radius=18,
            bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.WHITE),
            border=ft.Border.all(
                1,
                ft.Colors.with_opacity(0.12, ft.Colors.WHITE),
            ),
            width=float("inf"),
        )

    def createGenericInfoContainer(self, message):
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Icon(
                        ft.Icons.INFO_OUTLINE,
                        color=ft.Colors.CYAN_300,
                        size=22,
                    ),
                    ft.Column(
                        controls=[
                            ft.Text(
                                "DID YOU KNOW?",
                                size=11,
                                weight=ft.FontWeight.BOLD,
                                color=ft.Colors.CYAN_300,
                            ),
                            ft.Text(
                                message,
                                size=13,
                                color=ft.Colors.GREY_300,
                            ),
                        ],
                        spacing=4,
                        expand=True,
                    ),
                ],
                spacing=12,
                vertical_alignment=ft.CrossAxisAlignment.START,
            ),
            padding=15,
            border_radius=14,
            bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.CYAN),
            border=ft.Border.all(
                1,
                ft.Colors.with_opacity(0.2, ft.Colors.CYAN),
            ),
        )

    def createGenericImageContainer(self, img):
        return ft.Container(
            content=ft.Image(
                src=img,
                width=float("inf"),
                fit=ft.BoxFit.CONTAIN,
                border_radius=14,
            ),
            width=float("inf"),
            padding=10,
            border_radius=18,
            bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.WHITE),
            border=ft.Border.all(
                1,
                ft.Colors.with_opacity(0.12, ft.Colors.WHITE),
            ),
        )

    def step(self):
        self.lesson.step()