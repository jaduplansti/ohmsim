import flet as ft 
import asyncio

from views.dashboard import Dashboard
from views.lesson_view import LessonView 
from views.snapper import Snapper 
from views.snapper_lesson import SnapperLesson
from lessons.lesson1 import Lesson1 
from lessons.lesson2 import Lesson2
from user import User 

"""
    Main Driver Module.

    Handles all the routing and stuff, including basic initialization
"""

def createAppBar():
    return ft.AppBar(
        leading_width = 150,
        leading=ft.Container(padding = ft.Padding.only(left = 20), content = ft.Image(src = "banner.png", fit = ft.BoxFit.CONTAIN, width = 500, height = 500)),
        actions_padding=15,
        bgcolor = "#fe5f1d",
        actions=[
            ft.Row(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Icon(ft.Icons.CALENDAR_TODAY, size=28, color=ft.Colors.WHITE),
                            ft.Text("1", size=20, weight=ft.FontWeight.BOLD)
                        ],
                        spacing=5,
                    ),

                    ft.Row(
                        controls=[
                            ft.Icon(ft.Icons.STAR, size=28, color=ft.Colors.AMBER_500),
                            ft.Text("1", size=20, weight=ft.FontWeight.BOLD)
                        ],
                        spacing=5,
                    ),
                ],
                spacing=20,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            )
        ]
    )

def handleLesson(page):
    lesson_view = LessonView()
    page.views.append(lesson_view)
    page.update()

    if page.user.current_lesson == 0:
        lesson = Lesson1(lesson_view)
    elif page.user.current_lesson == 1:
        lesson = Lesson2(lesson_view)
    else: lesson = None 

    lesson_view.lesson = lesson 
    lesson_view.step()

def handleSnapperLesson(page):
    lesson = page.current_circuit 
    snapper_lesson = SnapperLesson()
    snapper_lesson.update_circuit(page, lesson)
    
    page.views.append(snapper_lesson)
    
    page.update()

def main(page: ft.Page):
    page.user = User()

    def navigation_bar_change(e : ft.Event[ft.NavigationBar]):
        selected_index = e.control.selected_index 

        if selected_index == 0:
            page.navigate("/dashboard")

    def route_changed():
        page.views.clear()

        if page.route == "/dashboard":
            page.views.append(Dashboard(navigation_bar, appbar))
        elif page.route == "/snapper":
            page.views.append(Snapper())
        elif page.route == "/snapper-lesson":
            handleSnapperLesson(page)
        elif page.route == "/lesson":
            handleLesson(page)
        page.update()

    
    navigation_bar = ft.NavigationBar(
        destinations = [
            ft.NavigationBarDestination(label = "Home", icon = ft.Icons.HOME),
            ft.NavigationBarDestination(label = "Settings", icon = ft.Icons.SETTINGS),
        ],
        on_change = navigation_bar_change
    )

    appbar = createAppBar()
    page.theme_mode = ft.ThemeMode.DARK 
    page.dark_theme = ft.Theme(
        color_scheme_seed=ft.Colors.ORANGE,
        surfaces=ft.ThemeSurfaces.TONAL,
    )
    page.on_route_change = route_changed
    page.navigate("/dashboard")
    route_changed()

if __name__ == "__main__":
    ft.run(main)
