import flet as ft 
from lessons.lesson import Lesson 
from wowki import Wowki

STATE1A = """
# What is Arduino?

**Arduino** is an open-source hardware and software platform used to build electronic projects and interactive devices.

It provides **microcontroller boards** that can be programmed to interact with electronic components such as LEDs, sensors, motors, and displays.

## What makes Arduino special?

- **Open-source hardware:** Its hardware designs are publicly available, allowing people to study, modify, and manufacture compatible boards.

- **Open-source software:** Its software and development tools allow users to write and upload programs to Arduino boards.

- **Community-driven:** Developers, students, and hobbyists around the world share projects, tutorials, and ideas.

## Did you know?

Arduino originated in Italy and has become one of the most popular platforms for learning electronics, programming, and prototyping.
"""


STATE1B = """
## Anatomy of an Arduino Board

Although Arduino boards come in different shapes and sizes, most share several important components. These components allow the board to receive instructions, process information, and interact with electronic devices.

Let's explore the key components of an **Arduino UNO**.

![Key components of an Arduino board](https://docs.arduino.cc/static/568dbfa485e7fc6063dca12ac979f9a7/a6d36/board-anatomy.png)

### Key Components

1. **Microcontroller**

   The brain of the Arduino board. It executes the programs uploaded to the board and controls connected electronic components.

2. **USB Port**

   Used to connect the Arduino to a computer. It allows you to upload programs and can also provide power to the board.

3. **USB-to-Serial Chip**

   Handles communication between the computer and the microcontroller, allowing programs to be uploaded through the USB connection.

4. **Digital Pins**

   Used to send or receive digital signals. These pins work with two logic states: **HIGH (1)** and **LOW (0)**. They can control LEDs, read button inputs, and interact with other digital devices.

5. **Analog Pins**

   Used to read analog voltage signals from sensors and other components. On the Arduino UNO, these inputs are converted into values ranging from **0 to 1023** using a 10-bit analog-to-digital converter.

6. **Power Pins (5V / 3.3V)**

   Provide regulated voltage to power compatible external components and sensors.

7. **GND (Ground)**

   Provides the common 0V reference for a circuit. It also serves as the return path for electrical current, helping complete the circuit.

8. **VIN (Voltage In)**

   Allows an external power supply to provide voltage to the Arduino board.

### Remember!

These components form the foundation of an Arduino board. Understanding their purpose will help you build circuits, connect electronic components, and write programs that interact with the physical world.
"""

class Lesson2(Lesson):
    def __init__(self, lesson_view):
        super().__init__(lesson_view)

        # State 1 variables
        self.markdown_state_1_ref = ft.Ref[ft.Container]()

    def step(self):
        if self.state == 0:
            self.createState1()
    
    def updateHeader(self, title, lesson_num, progress): # Move this to abstract class 
        self.lesson_view.header_title_ref.current.value = title
        self.lesson_view.header_lesson_count_ref.current.value = f"LESSON {lesson_num}"
        self.lesson_view.progress_count_ref.current.value = f"{lesson_num}/5"
        self.lesson_view.progress_ref.current.value = progress
        self.lesson_view.progress_text_ref.current.value = f"{round(progress * 100)}%"
        
    def createState1(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls.clear()

        self.updateHeader("Ardruino", 1, 0/4)
        wowki = Wowki()

        lessons_col.controls = [
            self.lesson_view.createMarkdownText(STATE1A, self.markdown_state_1_ref, None),
            self.lesson_view.createGenericInfoContainer(
                "OhmSim comes with built-in Wokwi integration! "
                "Explore the simulator, experiment with circuits, "
                "and bring your electronics lessons to life."
            ),
            wowki.createWebview(),
            self.lesson_view.createNextButton(self.nextState1b),
        ]   

        self.lesson_view.header_ref.current.update()

    def nextState1b(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls.clear()

        lessons_col.controls = [
            self.lesson_view.createMarkdownText(STATE1B, self.markdown_state_1_ref, None),
            self.lesson_view.createNextButton(self.nextState1c),
        ]  

    def nextState1c(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls.clear()
        self.lesson_view.page.navigate("/dashboard")
