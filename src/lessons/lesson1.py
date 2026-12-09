import flet as ft
from lessons.lesson import Lesson 
import asyncio 
import math 
import flet_charts as fch


"""
    Genuinely what am i looking at..
    this is the first lesson, 5 states (each state is a sublesson)
    honestly could have named it better but who's gonna read this besides me.

    Massive monolithic module, but hey, the bigger the better.
"""


# TODO: Dear future me, please implement interactive higlighting where you can highlight certain texts and a info card pops out
STATE1 = """
Electricity involves the movement of **electric charge**.

Electrons carry negative electric charge, and their
movement allows us to transfer electrical energy.

## Everyday Applications

- 💡 **Lightbulbs** — Produce light.
- 📱 **Smartphones** — Power electronic components.
- 🔊 **Speakers** — Produce sound.

> Electricity allows us to power the devices
> we use every day
"""


STATE2A = """
## What is Voltage?

Voltage is the **difference in electrical potential energy between two points** in a circuit.

Think of it as the electrical push that drives charges through a circuit.

- **Unit:** Volts (V)
- **Symbol:** V
- **Named after:** Alessandro Volta, an Italian physicist who developed an early battery.

A higher voltage means more energy is transferred per unit of electric charge.
"""

STATE2B = """
## The Water Tank Analogy

We can understand electricity by comparing it to water flowing through a pipe.

- 💧 **Water = Charge** — The amount of electrical charge.
- 💨 **Pressure = Voltage** — The push that moves the water.
- 🌊 **Flow = Current** — How much water moves through the pipe.

Think of it this way: voltage provides the push, while current is the resulting flow of electric charge.
"""

STATE2BQUIZ = [
    "Voltage", "Current", "Magic", "Electric Flux"
]


STATE3A = """
## What is Electric Current?

Electric current is the **flow of electric charge** through a circuit.

Remember our water tank analogy? The amount of water flowing through a hose represents electric current.

- 🌊 **Water flow = Electric current**
- **Unit:** Amperes (A), commonly called Amps.
- **Symbol:** I

One Ampere means that approximately **6.24 × 10¹⁸ electrons** pass through a point in a circuit every second.

### How do we calculate it?

Current is the amount of electric charge flowing through a point per second.

Don't worry about memorizing the formula just yet. We'll explore how it works in the next lessons!
"""

STATE3B = """
## Try It Yourself!

Move the slider to adjust the electric current flowing through the circuit.

Notice how the flow indicator changes as you increase or decrease the current.

- **Higher current:** More electric charge flows per second.
- **Lower current:** Less electric charge flows per second.
- **Zero current:** No electric charge flows.

Remember: Current measures the rate at which electric charge flows through a circuit, measured in **Amperes (A)**.
"""

STATE3BQUIZ = [
    "Volts", "Amperes", "Ohms", "Watts"
]

STATE4A = """
## Introducing Ohm's Law

We've learned about three important electrical quantities:

- **Voltage (V)** – The electrical push.
- **Current (I)** – The flow of electric charge.
- **Resistance (R)** – How much a material opposes that flow.

But how are these three connected?

A scientist named **Georg Ohm** discovered a relationship between them. This relationship is called **Ohm's Law**.

It tells us that:

- Higher voltage produces more current.
- Higher resistance produces less current.

Let's see how these quantities work together!
"""

STATE4B = """
## Understanding Their Relationships

Ohm's Law shows us how voltage, current, and resistance are connected. Changing one variable can affect the others.

- **Voltage and Current:** When resistance stays constant, increasing voltage increases current. They are directly proportional.

- **Resistance and Current:** When voltage stays constant, increasing resistance decreases current. They are inversely proportional.

- **Voltage and Resistance:** When current stays constant, increasing resistance requires more voltage. They are directly proportional.

### Remember!

The relationship between two variables depends on which other variable stays constant.

Understanding these relationships helps us predict how a circuit behaves, even before calculating its exact values.
"""

STATE4C = """
## Let's Put It Into Practice!

Now that you understand how voltage, current, and resistance are related, let's see if you can apply what you've learned.

Your goal is to **match a target electric current** by adjusting the voltage and resistance of a circuit.

Pay attention to how each adjustment affects the current.

Remember: You can use **Ohm's Law** to guide you!

Can you find the right combination?
"""

class Lesson1(Lesson):
    def __init__(self, lesson_view):
        super().__init__(lesson_view)

        # State 1 Variables
        self.bulb_voltage = 0 
        self.voltage_ref = ft.Ref[ft.Text]()
        self.bulb_icon_ref = ft.Ref[ft.Icon]()
        self.markdown_ref = ft.Ref[ft.Container]()
        self.state1_answered = False 

        # State 2 Variables 
        self.markdown_state_2_ref = ft.Ref[ft.Container]()

        # State 3 Variables 
        self.markdown_state_3_ref = ft.Ref[ft.Container]()

        # State 4 Variables
        self.markdown_state_4_ref = ft.Ref[ft.Container]()
        self.formula_switcher_state_4_ref = ft.Ref[ft.AnimatedSwitcher]()
        self.formula_index = 0 

    def step(self):
        if self.state == 0:
            self.createState1()
        elif self.state == 1:
            self.createState2()
        elif self.state == 2:
            self.createState3()
        elif self.state == 3:
            self.createState4()
        elif self.state == 4:
            self.createState5()
        
    def updateHeader(self, title, lesson_num, progress):
        self.lesson_view.header_title_ref.current.value = title
        self.lesson_view.header_lesson_count_ref.current.value = f"LESSON {lesson_num}"
        self.lesson_view.progress_count_ref.current.value = f"{lesson_num}/5"
        self.lesson_view.progress_ref.current.value = progress
        self.lesson_view.progress_text_ref.current.value = f"{round(progress * 100)}%"
        
    def createState1(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls.clear()

        self.updateHeader("Electricity", 1, 0/4)
    
        lessons_col.controls = [
            self.lesson_view.createMarkdownText(STATE1, self.markdown_ref, self.nextState1),
            self.lesson_view.createNextButton(self.onNextState1),
           
        ]   
        self.lesson_view.header_ref.current.update()

    def onNextState1(self):
        self.markdown_ref.current.opacity = 0
        self.markdown_ref.current.update()
    
    def nextState1(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls = [
            self.createAskState1(),
            self.createBulbState1(),
            self.createSliderState1()
        ]

    def createAskState1(self):
        return self.lesson_view.createGenericContainer(
            content=ft.Row(
                controls=[
                    ft.Icon(
                        ft.Icons.LIGHTBULB_OUTLINE,
                        color="#38BDF8",
                        size=24
                    ),
                    ft.Column(
                        controls=[
                            ft.Text(
                                "Your turn!",
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color="#F1F5F9"
                            ),
                            ft.Text(
                                "Try lighting up the lightbulb by "
                                "adjusting the voltage slider.",
                                size=12,
                                color="#94A3B8"
                            )
                        ],
                        spacing=4,
                        expand=True
                    )
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            ),
            
        )

    def createBulbState1(self):
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Column(
                        controls=[
                            ft.Text(
                                "POWER SOURCE",
                                size=10,
                                color="#94A3B8",
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                f"{self.bulb_voltage} V",
                                ref = self.voltage_ref,
                                size=32,
                                weight=ft.FontWeight.BOLD,
                                color="#F1F5F9"
                            ),
                            ft.Text(
                                "330 ohms resistance.",
                                size=11,
                                color="#64748B"
                            )
                        ],
                        spacing=3
                    ),
                    ft.Container(expand=True),
                    ft.Container(
                        content=ft.Icon(
                            ft.Icons.LIGHTBULB_OUTLINE,
                            size=38,
                            color = ft.Colors.GREY,
                            ref = self.bulb_icon_ref,
                        ),
                        bgcolor="#1E293B",
                        padding=18,
                        border_radius=16
                    )
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            ),
            bgcolor="#142238",
            border_radius=18,
            padding=20,
        )


    def createSliderState1(self):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Text(
                                "Voltage",
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color="#F1F5F9"
                            ),
                        ]
                    ),
                    ft.Slider(
                        min=0,
                        max=6,
                        divisions=12,
                        value=0,
                        active_color="#38BDF8",
                        inactive_color="#334155",
                        thumb_color="#38BDF8",
                        on_change = self.sliderChangedState1
                    ),
                    ft.Row(
                        controls=[
                            ft.Text("0 V", size=11, color="#64748B"),
                            ft.Container(expand=True),
                            ft.Text("6 V", size=11, color="#64748B")
                        ]
                    )
                ],
                spacing=10
            ),
            bgcolor="#142238",
            border_radius=16,
            padding=18,
        )

    
    def sliderChangedState1(self, e):
        voltage = e.control.value 
        self.bulb_voltage = voltage
        self.voltage_ref.current.value = f"{voltage} V"
        
        if voltage <= 2:
            color = ft.Colors.GREY
        elif voltage <= 3.5:
            color = ft.Colors.YELLOW
        else:
            color = ft.Colors.RED

        self.bulb_icon_ref.current.color = color

        if self.state1_answered != True: #TODO: Respectfully please put this in a function
            if voltage > 2 and voltage <= 3.5:
                self.lesson_view.showDialog(
                    "Correct! The voltage is high enough to make the yellow LED glow. "
                    "As voltage increases, more current flows through the LED, making it brighter.",
                    True,
                    self.handleDialogState1
                )
                self.state1_answered = True 
            elif voltage > 3.5:
                self.lesson_view.showDialog(
                    "Too much voltage! Increasing voltage too far can cause excessive "
                    "current to flow through the LED. This can damage the LED if there "
                    "isn't enough resistance to limit the current.",
                    False,
                    self.handleDialogState1
                )
                self.state1_answered = True 
                    
        self.bulb_icon_ref.current.update()
        self.voltage_ref.current.update()
    
    def handleDialogState1(self, e): 
        self.lesson_view.page.pop_dialog()
        self.state += 1
        self.step()

    # State 2 

    def createState2(self): #TODO: add voltage lesson, add a visual interactive example of current
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls.clear()
        self.updateHeader("Voltage", 1, 1/4)
        lessons_col.controls = [
            self.lesson_view.createMarkdownText(STATE2A, self.markdown_state_2_ref, self.nextState2a),
            self.lesson_view.createNextButton(self.onNextState2a)
        ]
        self.lesson_view.header_ref.current.update()
        lessons_col.update()

    def onNextState2a(self):
        self.markdown_state_2_ref.current.opacity = 0 
        self.markdown_state_2_ref.current.update()

    def onNextState2b(self):
        self.markdown_state_2_ref.current.opacity = 0 
        self.markdown_state_2_ref.current.update()

    def nextState2a(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls = [
            self.lesson_view.createMarkdownText(STATE2B, self.markdown_state_2_ref, None),
            self.createFaucetImageState2(),
            self.lesson_view.createNextButton(self.nextState2b)
        ]

    def nextState2b(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls = [
            self.lesson_view.createGenericAskContainer("Which of the following is the potential of electricity passing through?"),
            self.lesson_view.createGenericQuizButtons(STATE2BQUIZ, self.onQuizButtonClickState2),
            self.lesson_view.createQuestionBuddy()
        ]

    def createFaucetImageState2(self):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Image(
                        src="https://media1.tenor.com/m/gt90XdBtzoMAAAAd/tap-water.gif",
                        width=180,
                        height=150,
                        fit=ft.BoxFit.CONTAIN,
                    ),
                    ft.Text(
                        "Understanding Water Flow",
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Text(
                        "Water flowing from a faucet represents "
                        "electric current in a circuit.",
                        size=12,
                        text_align=ft.TextAlign.CENTER,
                        color=ft.Colors.GREY_500,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=8,
            ),
            padding=20,
            bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.WHITE),
            border=ft.Border.all(
                1,
                ft.Colors.with_opacity(0.12, ft.Colors.WHITE),
            ),
            border_radius=18,
            alignment=ft.Alignment.CENTER,
        )

    def onQuizButtonClickState2(self, index):
        if index == 0:
            self.lesson_view.showDialog(
                "That's correct! Voltage (V) is the difference in electrical potential between two points. It represents how much energy is transferred per unit of electric charge.",
                True,
                self.handleDialogState2
            )

        elif index == 1:
            self.lesson_view.showDialog(
                "Not quite! Current (I) measures the flow of electric charge through a circuit. Remember: voltage is the electrical potential difference, while current is the flow.",
                False,
                self.handleDialogState2 
            )

        elif index == 2:
            self.lesson_view.showDialog(
                "Nice try! Magic isn't an electrical quantity. Electricity follows physical principles that we can measure and understand.",
                False,
                self.handleDialogState2
            )

        elif index == 3:
            self.lesson_view.showDialog(
                "Not quite! Electric flux describes how much electric field passes through a given surface. Voltage measures the electrical potential difference between two points.",
                False,
                self.handleDialogState2
            )

    def handleDialogState2(self):
        self.lesson_view.page.pop_dialog()
        self.state += 1
        self.step()

    # State3 

    def createState3(self): 
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls.clear()
        self.updateHeader("Current", 2, 2/4)
        lessons_col.controls = [
            self.lesson_view.createMarkdownText(STATE3A, self.markdown_state_3_ref, self.nextState3a),
            self.lesson_view.createNextButton(self.onNextState3a)
        ]
        self.lesson_view.header_ref.current.update()
        lessons_col.update()
    
    def onNextState3a(self):
        self.markdown_state_3_ref.current.opacity = 0 
        self.markdown_state_3_ref.current.update()

    def nextState3a(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls = [
            self.lesson_view.createMarkdownText(STATE3B, None, None),
            self.createCurrentControl(),
            self.lesson_view.createNextButton(self.nextState3b)
        ]
    
    def createCurrentControl(self):
        current_value = ft.Text(
            "2.0 A",
            size=24,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.CYAN_300,
        )

        flow_bar = ft.ProgressBar(
            value=0.4,
            color=ft.Colors.YELLOW,
            bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.WHITE),
            height=8,
            border_radius=10,
        )

        self.current = 2.0
        self.running = True

        def on_current_change(e):
            self.current = e.control.value
            current_value.value = f"{self.current:.1f} A"
            current_value.update()

        async def animate_flow():
            phase = -math.pi / 2

            while self.running:
                if self.current > 0:
                    phase += 0.08 * self.current
                    flow_bar.value = (math.sin(phase) + 1) / 2
                else:
                    flow_bar.value = 0
                    phase = -math.pi / 2

                flow_bar.update()
                await asyncio.sleep(0.05)

        self.lesson_view.page.run_task(animate_flow)

        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Text(
                                "Electric Current",
                                size=15,
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Container(expand=True),
                            current_value,
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Slider(
                        min=0,
                        max=5,
                        value=2,
                        divisions=50,
                        on_change=on_current_change,
                        active_color=ft.Colors.CYAN_400,
                    ),
                    flow_bar,
                    ft.Text(
                        "Adjust the current flowing through the circuit.",
                        size=12,
                        color=ft.Colors.GREY_500,
                    ),
                ],
                spacing=12,
            ),
            padding=18,
            border_radius=16,
            bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.WHITE),
            border=ft.Border.all(
                1,
                ft.Colors.with_opacity(0.12, ft.Colors.WHITE),
            ),
        )


    def nextState3b(self):
        self.running = False # To stop the task previously, see the method above 
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls = [
            self.lesson_view.createGenericQuizFillBlanks(
                question="Electric current is measured in {}.",
                answers=STATE3BQUIZ,
                drag_complete=self.checkFillAnswerState3b,
            )
        ]
    
    def checkFillAnswerState3b(self, answer):
        if answer == "Amperes":
            self.lesson_view.showDialog(
                "That's correct! Electric current is measured in Amperes (A). One Ampere represents one Coulomb of electric charge flowing through a point every second.",
                True,
                self.handleDialogState3,
            )

        elif answer == "Volts":
            self.lesson_view.showDialog(
                "Not quite! Volts (V) measure voltage, which describes the electrical potential difference between two points. Remember, current is the flow of electric charge!",
                False,
                self.handleDialogState3,
            )

        elif answer == "Ohms":
            self.lesson_view.showDialog(
                "Not quite! Ohms (Ω) measure electrical resistance, which describes how much a material opposes the flow of electric current.",
                False,
                self.handleDialogState3,
            )

        elif answer == "Watts":
            self.lesson_view.showDialog(
                "Not quite! Watts (W) measure electrical power, or the rate at which electrical energy is transferred.",
                False,
                self.handleDialogState3,
            )

    def handleDialogState3(self):
        self.lesson_view.page.pop_dialog()
        self.state += 1
        self.step()
    
    # State 4 

    def createState4(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls.clear()
        self.updateHeader("Ohms Law", 3, 3/4)
        lessons_col.controls = [
            self.lesson_view.createMarkdownText(STATE4A, self.markdown_state_4_ref, self.nextState4b),
            self.lesson_view.createGenericInfoContainer("Tap the formula to see how it can be rearranged to solve for different values."),
            ft.Container(ft.AnimatedSwitcher(ref = self.formula_switcher_state_4_ref, duration = 200, content = self.lesson_view.createGenericFormulaContainer(
                title="Ohm's Law",
                formula="I = V / R",
                description="Current = Voltage / Resistance"
            )), on_click = self.swapFormula),
            self.lesson_view.createNextButton(self.onNextState4a)
        ]
        self.lesson_view.header_ref.current.update()
        lessons_col.update()
    
    def swapFormula(self, e):
        if self.formula_index == 0:
            self.formula_switcher_state_4_ref.current.content = self.lesson_view.createGenericFormulaContainer(
                title="Voltage",
                formula="V = I × R",
                description="Voltage = Current × Resistance"
            )
            self.formula_index += 1
        elif self.formula_index == 1:
            self.formula_switcher_state_4_ref.current.content = self.lesson_view.createGenericFormulaContainer(
                title="Resistance",
                formula="R = V / I",
                description="Resistance = Voltage / Current"
            )
            self.formula_index += 1
        else:
            self.formula_switcher_state_4_ref.current.content = self.lesson_view.createGenericFormulaContainer(
                title="Ohm's Law",
                formula="I = V / R",
                description="Current = Voltage / Resistance"
            )
            self.formula_index = 0 
            
    def onNextState4a(self):
        self.markdown_state_4_ref.current.opacity = 0
        self.markdown_state_4_ref.current.update()
    
    def nextState4b(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls = [
            self.lesson_view.createMarkdownText(STATE4B, self.markdown_state_4_ref, self.nextState4c),
            self.lesson_view.createGenericImageContainer("https://www.build-electronic-circuits.com/wp-content/uploads/2014/09/Ohms-law-cartoon-cropped.jpg"),
            self.lesson_view.createNextButton(self.onNextState4b)
        ]
    
    def onNextState4b(self):
        self.markdown_state_4_ref.current.opacity = 0
        self.markdown_state_4_ref.current.update()
    
    def nextState4c(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls = [
            self.lesson_view.createMarkdownText(STATE4C, None, None),
            self.createInteractiveMatchState4(3)
        ]

    def createInteractiveMatchState4(self, target_current):
        voltage = 6.0
        resistance = 3.0

        target_text = ft.Text(
            f"{target_current:.1f} A",
            size=30,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.GREEN_300,
        )

        current_text = ft.Text(
            "2.0 A",
            size=26,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.CYAN_300,
        )

        feedback_text = ft.Text(
            "Adjust the sliders to match the target current!",
            size=12,
            color=ft.Colors.GREY_400,
            text_align=ft.TextAlign.CENTER,
        )

        voltage_value = ft.Text("6.0 V", weight=ft.FontWeight.BOLD)
        resistance_value = ft.Text("3.0 Ω", weight=ft.FontWeight.BOLD)

        progress = ft.ProgressBar(
            value=1,
            color=ft.Colors.CYAN_300,
            bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.WHITE),
            height=8,
            border_radius=10,
        )

        def update_values(e=None):
            nonlocal voltage, resistance

            calculated_current = voltage / resistance
            difference = abs(calculated_current - target_current)

            current_text.value = f"{calculated_current:.2f} A"
            voltage_value.value = f"{voltage:.1f} V"
            resistance_value.value = f"{resistance:.1f} Ω"

            progress.value = max(0, 1 - difference / target_current)

            if difference <= 0.05:
                current_text.color = ft.Colors.GREEN_300
                feedback_text.value = "Perfect! You matched the target current!"
                feedback_text.color = ft.Colors.GREEN_300
                self.lesson_view.showDialog(
                    "Excellent work! You successfully matched the target current. Notice how adjusting voltage and resistance changes the amount of current flowing through the circuit. This demonstrates Ohm's Law in action: current increases with voltage and decreases with resistance.",
                    True,
                    self.handleDialogState4
                )
            else:
                current_text.color = ft.Colors.CYAN_300
                feedback_text.value = "Keep adjusting until you match the target!"
                feedback_text.color = ft.Colors.GREY_400

            current_text.update()
            voltage_value.update()
            resistance_value.update()
            progress.update()
            feedback_text.update()

        def on_voltage_change(e):
            nonlocal voltage
            voltage = e.control.value
            update_values()

        def on_resistance_change(e):
            nonlocal resistance
            resistance = e.control.value
            update_values()

        voltage_slider = ft.Slider(
            min=1,
            max=12,
            divisions=22,
            value=voltage,
            active_color=ft.Colors.CYAN_300,
            on_change=on_voltage_change,
        )

        resistance_slider = ft.Slider(
            min=1,
            max=12,
            divisions=22,
            value=resistance,
            active_color=ft.Colors.ORANGE_300,
            on_change=on_resistance_change,
        )

        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        "MATCH THE CURRENT",
                        size=11,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.CYAN_300,
                    ),
                    ft.Text(
                        "Adjust voltage and resistance to reach the target current.",
                        size=13,
                        color=ft.Colors.GREY_400,
                    ),
                    ft.Container(
                        content=ft.Column(
                            controls=[
                                ft.Text("TARGET CURRENT", size=11, color=ft.Colors.GREY_400),
                                target_text,
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=5,
                        ),
                        padding=15,
                        alignment=ft.Alignment.CENTER,
                        bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.GREEN),
                        border_radius=14,
                    ),
                    ft.Container(
                        content=ft.Column(
                            controls=[
                                ft.Text("YOUR CURRENT", size=11, color=ft.Colors.GREY_400),
                                current_text,
                                progress,
                                feedback_text,
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=10,
                        ),
                        padding=15,
                        bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.WHITE),
                        border_radius=14,
                    ),
                    ft.Column(
                        controls=[
                            ft.Row(
                                controls=[
                                    ft.Text("Voltage", weight=ft.FontWeight.BOLD),
                                    voltage_value,
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                            voltage_slider,
                            ft.Row(
                                controls=[
                                    ft.Text("Resistance", weight=ft.FontWeight.BOLD),
                                    resistance_value,
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                            resistance_slider,
                        ],
                        spacing=5,
                    ),
                ],
                spacing=15,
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
    
    def handleDialogState4(self):
        self.lesson_view.page.pop_dialog()
        self.state += 1
        self.step()
    
    def createState5(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        

        self.updateHeader("Quiz", 4, 4/4)
        self.final_quiz_state = 0 

        self.createQuizState5()
        self.lesson_view.header_ref.current.update()
        lessons_col.update()
    
    def createQuizState5(self):
        lessons_col = self.lesson_view.lessons_col_ref.current 
        lessons_col.controls.clear()

        if self.final_quiz_state == 0:
            lessons_col.controls = [
                self.lesson_view.createGenericAskContainer("What does electric current measure?"),
                self.lesson_view.createGenericQuizButtons([
                    "The flow of electric charge",
                    "The opposition to electric flow",
                    "The electrical potential difference",
                    "The energy consumed by a circuit"
                ], self.handleState5Answer)
            ]

        elif self.final_quiz_state == 1:
            lessons_col.controls = [
                self.lesson_view.createGenericQuizFillBlanks(
                    question="Electric current is measured in {}.",
                    answers=["Amperes", "Volts", "Ohms", "Watts"],
                    drag_complete=self.handleState5Answer
                )
            ]

        elif self.final_quiz_state == 2:
            lessons_col.controls = [
                self.lesson_view.createGenericAskContainer("What does voltage represent in a circuit?"),
                self.lesson_view.createGenericQuizButtons([
                    "The rate of electric charge flow",
                    "The electrical potential difference",
                    "The opposition to current",
                    "The amount of resistance"
                ], self.handleState5Answer)
            ]

        elif self.final_quiz_state == 3:
            lessons_col.controls = [
                self.lesson_view.createGenericAskContainer("What happens to current when resistance increases while voltage stays constant?"),
                self.lesson_view.createGenericQuizButtons([
                    "Current increases",
                    "Current decreases",
                    "Current stays the same",
                    "Current becomes zero"
                ], self.handleState5Answer)
            ]

        elif self.final_quiz_state == 4:
            lessons_col.controls = [
                self.lesson_view.createGenericAskContainer("Which formula correctly represents Ohm's Law when solving for voltage?"),
                self.lesson_view.createGenericQuizButtons([
                    "V = I × R",
                    "V = I / R",
                    "V = R / I",
                    "V = I + R"
                ], self.handleState5Answer)
            ]

        elif self.final_quiz_state == 5:
            lessons_col.controls = [
                self.lesson_view.createGenericAskContainer("A circuit has a voltage of 12 V and a resistance of 4 Ω. What is its current?"),
                self.lesson_view.createGenericQuizButtons([
                    "2 A",
                    "3 A",
                    "4 A",
                    "8 A"
                ], self.handleState5Answer)
            ]

        elif self.final_quiz_state == 6:
            lessons_col.controls = [
                self.lesson_view.createGenericQuizFillBlanks(
                    question="Electrical resistance is measured in {}.",
                    answers=["Ohms", "Amperes", "Volts", "Watts"],
                    drag_complete=self.handleState5Answer
                )
            ]

        elif self.final_quiz_state == 7:
            lessons_col.controls = [
                self.lesson_view.createGenericAskContainer("A circuit has a current of 2 A and a resistance of 5 Ω. What is its voltage?"),
                self.lesson_view.createGenericQuizButtons([
                    "2.5 V",
                    "5 V",
                    "10 V",
                    "20 V"
                ], self.handleState5Answer)
            ] 
        lessons_col.update()

    def handleState5Answer(self, answer):
        correct_answers = {
            0: 0,
            1: "Amperes",
            2: 1,
            3: 1,
            4: 0,
            5: 1,
            6: "Ohms",
            7: 2,
        }

        if answer == correct_answers[self.final_quiz_state]:
            self.lesson_view.showDialog(
                "Correct!",
                True,
                self.handleDialogCorrectState5,
            )
        else:
            self.lesson_view.showDialog(
                "Not quite!",
                False,
                self.handleDialogWrongState5,
            )        
    
    def handleDialogCorrectState5(self):
        self.lesson_view.page.pop_dialog()
        if self.final_quiz_state > 4:
            self.lesson_view.page.navigate("/dashboard")
        else:
            self.final_quiz_state += 1
            self.createQuizState5()

    def handleDialogWrongState5(self):
        self.lesson_view.page.pop_dialog()
