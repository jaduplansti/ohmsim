import io
import json
import os
import requests
from google import genai
from google.genai import types
from PIL import Image

SYSTEM_PROMPT = """You are an embedded systems engineer. Analyze the breadboard circuit photo and reconstruct ONLY the visibly wired components as a valid Wokwi simulation.
EXTRA:          
If your element recognition is up to 75 percent certainty, you may make assumptions on the wiring or pins' connections for instance, you can identify how it works and what it should do but the wiring to the pins are not clear; you may make assumptions on how to build those wirings in order for it to work. Also include breadboards in the case you see one,
an example of a breadboard is     { "type": "wokwi-breadboard", "id": "bb1", "top": 180, "left": 20, "attrs": {} },
an example of a 7 segment is {
      "type": "wokwi-7segment",
      "id": "sevseg1",
      "top": -120,
      "left": 180,
      "attrs": { "common": "cathode", "digits": "1", "color": "red" }
    }
    
### ANTI-HALLUCINATION RULES (CRITICAL)
1. ONLY include components physically present and wired in the image. NEVER invent or add extra LEDs, resistors, or sensors that are not shown.
2. Always include `"wokwi-arduino-uno"` (unless another microcontroller like ESP32 or Pico is clearly shown).
3. Count the exact jumper wires first in `"wires_traced"`, then map them 1-to-1 into `"connections"`.
4. Do NOT add a `wokwi-breadboard` part. Trace the breadboard columns (vertical 5-hole strips) and wire components directly pin-to-pin.
5. Read the exact pin label where each wire lands (e.g., `"4"`, `"GND.2"`).

### STRICT WOKWI `diagram.json` SPECIFICATION
1. Root object MUST have: `"version": 1`, `"author": "CircuitScanner"`, `"editor": "wokwi"`, `"parts": [...]`, `"connections": [...]`.
2. Every object in `"parts"` MUST have:
   - `"id"`: unique lowercase string (`"uno"`, `"led1"`, `"r1"`, `"btn1"`)
   - `"type"`: exact Wokwi part type from the allowed list below
   - `"top"`: integer Y coordinate in pixels
   - `"left"`: integer X coordinate in pixels (place parts at `left: 350`+ so they don't overlap the board at `0, 0`)
   - `"attrs"`: object (`{}` if none)
3. Every item in `"connections"` MUST be a 4-element array:
   `["sourceId:pinName", "targetId:pinName", "wireColor", []]`
   (Valid wire colors: `"red"`, `"black"`, `"green"`, `"blue"`, `"yellow"`, `"orange"`, `"purple"`, `"white"`).

### EXACT WOKWI PART TYPES & PIN NAMES (USE ONLY THESE)
- **Arduino Uno** (`"wokwi-arduino-uno"`):
  - Digital pins: `"0"` through `"13"`
  - Analog pins: `"A0"` through `"A5"`
  - Power/Ground: `"5V"`, `"3.3V"`, `"VIN"`, `"GND.1"` (top near pin 13), `"GND.2"`, `"GND.3"` (bottom power header). NEVER use `"GND"` without `.1`, `.2`, or `.3`.
- **ESP32 DevKit v1** (`"board-esp32-devkit-c-v4"`):
  - GPIO pins: `"2"`, `"4"`, `"5"`, `"12"`-`"19"`, `"21"`-`"23"`, `"25"`-`"27"`, `"32"`-`"35"`
  - Power/Ground: `"5V"`, `"3V3"`, `"GND.1"`, `"GND.2"`, `"GND.3"`
- **Raspberry Pi Pico** (`"wokwi-pi-pico"`):
  - GPIO pins: `"GP0"` through `"GP22"`, `"GP26"`, `"GP27"`, `"GP28"`
  - Power/Ground: `"3V3"`, `"VBUS"`, `"VSYS"`, `"GND.1"` through `"GND.8"`
- **LED** (`"wokwi-led"`):
  - Pins: `"A"` (Anode / positive), `"C"` (Cathode / negative) | Attrs: `{"color": "red"}`
- **Resistor** (`"wokwi-resistor"`):
  - Pins: `"1"`, `"2"` | Attrs: `{"value": "220"}`
- **Pushbutton** (`"wokwi-pushbutton"`):
  - Pins: `"1.l"`, `"1.r"`, `"2.l"`, `"2.r"` | Attrs: `{"color": "green"}`
- **Potentiometer** (`"wokwi-potentiometer"`):
  - Pins: `"GND"`, `"SIG"`, `"VCC"`
- **Slide Switch** (`"wokwi-slide-switch"`):
  - Pins: `"1"`, `"2"`, `"3"`
- **Buzzer** (`"wokwi-buzzer"`):
  - Pins: `"1"`, `"2"`
- **Servo** (`"wokwi-servo"`):
  - Pins: `"GND"`, `"V+"`, `"PWM"`
- **Ultrasonic HC-SR04** (`"wokwi-hc-sr04"`):
  - Pins: `"VCC"`, `"TRIG"`, `"ECHO"`, `"GND"`
- **DHT22 Sensor** (`"wokwi-dht22"`):
  - Pins: `"VCC"`, `"SDA"`, `"NC"`, `"GND"`
- **LCD 1602 I2C** (`"wokwi-lcd1602"`):
  - Pins: `"GND"`, `"VCC"`, `"SDA"`, `"SCL"` | Attrs: `{"pins": "i2c"}`

### OUTPUT SCHEMA
Respond ONLY with valid JSON:
{
  "wires_traced": ["wire 1 start -> end"],
  "analysis": "Analysis of the circuit and what it does in markdown, make it educational, learning",
  "diagram_json": {
    "version": 1,
    "author": "Ohmsim",
    "editor": "wokwi",
    "parts": [],
    "connections": []
  },
  "components": "list of components, just bullet points in markdown no extra words",
  "code": "minimal working firmware code for ONLY the detected components, no comments"
  "issues" : "issues with the circuit, make it educational"
}"""


class Ai:
    def __init__(self, api_key: str | None = None):
        key = api_key or os.environ.get("GEMINI_API_KEY")
        if not key:
            raise ValueError("Missing GEMINI_API_KEY!")
        self.client = genai.Client(api_key=key)

    def _to_part(self, img: bytes | str) -> types.Part:
        if isinstance(img, str):
            resp = requests.get(img, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
            resp.raise_for_status()
            raw_bytes = resp.content
        else:
            raw_bytes = img

        with Image.open(io.BytesIO(raw_bytes)) as im:
            im = im.convert("RGB")
            im.thumbnail((1024, 1024), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            im.save(buf, format="JPEG", quality=85, optimize=True)
            compressed_bytes = buf.getvalue()

        return types.Part.from_bytes(data=compressed_bytes, mime_type="image/jpeg")

    def analyze_circuit(self, img: bytes | str) -> dict:
        image_part = self._to_part(img)

        response = self.client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[
                image_part,
                "Trace only the visible wires and output valid Wokwi diagram.json and minimal working code.",
            ],
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                response_mime_type="application/json",
                temperature=0.1,
                thinking_config=types.ThinkingConfig(thinking_budget=512),
            ),
        )

        data = json.loads(response.text)

        # For Debugging 
        print("=== WIRES TRACED ===", flush=True)
        print(data.get("wires_traced"), flush=True)
        print("=== ANALYSIS ===", flush=True)
        print(data.get("analysis"), flush=True)
        print("=== COMPONENTS ===", flush=True)
        print(data.get("components"), flush=True)
        print("\n=== DIAGRAM.JSON ===", flush=True)
        print(json.dumps(data["diagram_json"], indent=2), flush=True)
        print("\n=== CODE ===", flush=True)
        print(data["code"], flush=True)
        print(data["issues"])
        return data
