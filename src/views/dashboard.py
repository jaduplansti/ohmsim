import flet as ft

""" 
    Dasbhoard Module.

    Contains The Dashboard View, and is the main view of the application.
"""

class Dashboard(ft.View):
    def __init__(self, navigation_bar : ft.NavigationBar, appbar : ft.AppBar):
        """Creates the dashboard view

        Args:
            navigation_bar (ft.NavigationBar): Generic navigation bar
            appbar (ft.AppBar): Generic app bar
        """
        super().__init__(
            navigation_bar = navigation_bar,
            appbar = appbar,
        )

    def init(self):
        self.controls = [
            ft.SafeArea(
                content = self.createMainColumn()
            )
        ]

        self.floating_action_button = self.createFloatingButton()
        self.floating_action_button_location = ft.FloatingActionButtonLocation.CENTER_FLOAT
        
    def createMainColumn(self):
        return ft.Column(
            controls = [
                ft.Container(
                    content = ft.Column(
                        controls = [
                                ft.Text("Welcome back!", size=26, weight=ft.FontWeight.BOLD),
                                    ft.Text("Continue learning electronics.", color=ft.Colors.GREY_600),
                        ],
                                spacing = 5,
                            ),
                            padding = 20,
                        ),
    
                        self.createLessonsColumn(),
            ],
            spacing = 15,
            scroll = ft.ScrollMode.AUTO,
        )

    def createLessonsColumn(self):
        return ft.Column(
            controls=[
                ft.Text("Your lessons", size=21, weight=ft.FontWeight.BOLD),
                self.createLessonContainer("Foundations of Electricity", "Explore The Wonders Of Electricity!", "4 interactable excercise", 0),
                self.createLessonContainer("Programming", "Learn To Code With Ardruino!", "1 interactable excercise", 1),

            ],
            spacing=12,
        )

    def createLessonContainer(self, title : str, subtitle : str, amount : str, index : int):
        """Creates the lesson container

        Args:
            title (str): the title of the lesson
            subtitle (str): the subtext of the lesson
            amount (str): the amount of activities
            index (int): the index lesson

        Returns:
            ft.Container: returns the built lesson container
        """
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Icon(ft.Icons.ELECTRICAL_SERVICES, size=30),
                        bgcolor=ft.Colors.ORANGE_300,
                        padding=15,
                        border_radius=12,
                    ),
                    ft.Column(
                        controls=[
                            ft.Text(title, weight=ft.FontWeight.BOLD, color = "#fe5f1d", size=16),
                            ft.Text(subtitle, size=12, color="#fe5f1d"),
                            ft.Text(amount, size=11, color=ft.Colors.GREY_400),
                        ],
                        spacing=5,
                        expand=True,
                    ),
                    ft.Icon(ft.Icons.CHEVRON_RIGHT, color=ft.Colors.GREY_500),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            padding=15,
            border_radius=15,
            bgcolor=ft.Colors.WHITE,
            border=ft.Border.all(1, ft.Colors.GREY_300),
            on_click = lambda: self.showLessonPreview(title, subtitle, amount, index),
        )
    
    def createDialog(self, title : str, subtitle : str, amount : str, index : int):
        """Creates a lesson preview

        Args:
            title (str): the title of the lesson
            subtitle (str): the subtest of the lesson
            amount (str): the number of activities
            index (int): the index lesson

        Returns:
            ft.AlertDialog: The built dialog
        """
        return ft.AlertDialog(
            bgcolor = ft.Colors.SURFACE,
            title = ft.Column(
                controls = [
                    ft.Container(
                        content = ft.Icon(
                            ft.Icons.ELECTRICAL_SERVICES,
                            size = 40,
                            color = ft.Colors.WHITE,
                        ),
                        bgcolor = ft.Colors.BLUE_700,
                        padding = 18,
                        border_radius = 16,
                    ),
                    ft.Text(
                        title,
                        size = 24,
                        weight = ft.FontWeight.BOLD,
                        color = ft.Colors.ON_SURFACE,
                    ),
                    ft.Text(
                        subtitle,
                        size = 13,
                        color = ft.Colors.ON_SURFACE_VARIANT,
                    ),
                ],
                spacing = 12,
                tight = True,
            ),
            content = ft.Column(
                controls = [
                    ft.Divider(),
                    ft.Text(
                        "LESSON OVERVIEW",
                        size = 11,
                        weight = ft.FontWeight.BOLD,
                        color = ft.Colors.BLUE_300,
                    ),
                    ft.Row(
                        controls = [
                            ft.Container(
                                content = ft.Column(
                                    controls = [
                                        ft.Icon(ft.Icons.MENU_BOOK, color = ft.Colors.BLUE_300),
                                        ft.Text(amount, size = 12, weight = ft.FontWeight.BOLD, color = ft.Colors.ON_SURFACE),
                                        ft.Text("Activities", size = 11, color = ft.Colors.ON_SURFACE_VARIANT),
                                    ],
                                    horizontal_alignment = ft.CrossAxisAlignment.CENTER,
                                    spacing = 6,
                                ),
                                bgcolor = ft.Colors.SURFACE_CONTAINER_HIGH,
                                padding = 15,
                                border_radius = 12,
                                expand = True,
                            ),
                            ft.Container(
                                content = ft.Column(
                                    controls = [
                                        ft.Icon(ft.Icons.SCHOOL, color = ft.Colors.ORANGE_300),
                                        ft.Text("Beginner", size = 12, weight = ft.FontWeight.BOLD, color = ft.Colors.ON_SURFACE),
                                        ft.Text("Difficulty", size = 11, color = ft.Colors.ON_SURFACE_VARIANT),
                                    ],
                                    horizontal_alignment = ft.CrossAxisAlignment.CENTER,
                                    spacing = 6,
                                ),
                                bgcolor = ft.Colors.SURFACE_CONTAINER_HIGH,
                                padding = 15,
                                border_radius = 12,
                                expand = True,
                            ),
                        ],
                        spacing = 10,
                    ),
                    ft.Container(
                        content = ft.Column(
                            controls = [
                                ft.Row(
                                    controls = [
                                        ft.Icon(ft.Icons.LIGHTBULB, color = ft.Colors.AMBER_300),
                                        ft.Text("What you'll learn", weight = ft.FontWeight.BOLD, size = 14, color = ft.Colors.ON_SURFACE),
                                    ],
                                    spacing = 8,
                                ),
                                ft.Text(
                                    subtitle,
                                    size = 12,
                                    color = ft.Colors.ON_SURFACE_VARIANT,
                                ),
                            ],
                            spacing = 8,
                        ),
                        padding = 15,
                        border_radius = 12,
                        bgcolor = ft.Colors.SURFACE_CONTAINER,
                    ),
                ],
                tight = True,
                spacing = 15,
                width = 350,
            ),
            actions = [
                ft.TextButton("Close", on_click = lambda: self.page.pop_dialog()),
                ft.FilledButton(
                    "Start Learning",
                    icon = ft.Icons.PLAY_ARROW,
                    on_click = lambda : self.goLesson(index),
                ),
            ],
            actions_alignment = ft.MainAxisAlignment.SPACE_BETWEEN,
        )
    
    def goLesson(self, index):
        self.page.pop_dialog()
        self.page.navigate("/lesson")
        self.page.user.current_lesson = index 

    def showLessonPreview(self, title, subtitle, amount, index):
        self.page.show_dialog(self.createDialog(title, subtitle, amount, index))
    
    def createFloatingButton(self):
        return ft.FloatingActionButton(
            icon=ft.Icons.CAMERA_ALT,
            bgcolor="#8294F7",
            foreground_color="#FFFFFF",
            elevation=4,
            tooltip="Scan Circuit",
            on_click = lambda: self.page.navigate("/snapper")
        )