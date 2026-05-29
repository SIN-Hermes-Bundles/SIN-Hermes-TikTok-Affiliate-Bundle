"""Menschliche Interaktionen für TikTok Browser-Automation.

Simuliert natürliches Nutzerverhalten:
- Variable Wartezeiten zwischen Aktionen
- Menschliche Schreibgeschwindigkeit
- "Zögern" vor wichtigen Entscheidungen
- Natürliche Mausbewegungen (via CDP)
"""

import random
import time


class HumanLike:
    """Menschliche Timing- und Verhaltensmuster."""

    # Wartezeiten (Sekunden)
    PAGE_LOAD_WAIT = (3.0, 7.0)       # Seite laden
    BETWEEN_CLICKS = (1.5, 4.0)       # Zwischen Klicks
    BEFORE_IMPORTANT = (3.0, 8.0)     # Vor wichtigen Aktionen (Post!)
    TYPING_INTERVAL = (0.05, 0.2)     # Pro Zeichen beim Tippen
    AFTER_TYPING = (1.0, 3.0)         # Nach dem Tippen (Denkpause)
    SCROLL_PAUSE = (2.0, 5.0)         # Zwischen Scrolls

    # Wahrscheinlichkeit für menschliche "Fehler"
    TYPO_RATE = 0.02       # 2% Tippfehler-Wahrscheinlichkeit
    BACKSPACE_RATE = 0.01  # 1% Backspace-Korrektur
    HESITATE_RATE = 0.3    # 30% vor großen Buttons zögern

    @classmethod
    def wait(cls, action: str = "click") -> float:
        """Warte eine menschliche Zeitspanne.

        Args:
            action: "load", "click", "important", "scroll"

        Returns:
            float: Gewartete Sekunden
        """
        ranges = {
            "load": cls.PAGE_LOAD_WAIT,
            "click": cls.BETWEEN_CLICKS,
            "important": cls.BEFORE_IMPORTANT,
            "scroll": cls.SCROLL_PAUSE,
        }
        low, high = ranges.get(action, cls.BETWEEN_CLICKS)

        # Menschliche Zeit ist nicht gleichmäßig — addiere Noise
        seconds = random.uniform(low, high)

        # 10% Chance auf längere Pause (menschliches Ablenkungs-Verhalten)
        if random.random() < 0.1:
            seconds += random.uniform(2.0, 5.0)

        time.sleep(seconds)
        return seconds

    @classmethod
    def type_human(cls, text: str) -> float:
        """Simuliere menschliches Tippen mit variabler Geschwindigkeit.

        Returns:
            float: Gesamtzeit in Sekunden
        """
        total_time = 0
        for char in text:
            # Variable Schreibgeschwindigkeit (schneller bei häufigen Buchstaben)
            if char in "aeiouAEIOU ":
                delay = random.uniform(0.03, 0.1)
            elif char in ".,!?-":
                delay = random.uniform(0.1, 0.3)  # Satzzeichen = Denkpause
            else:
                delay = random.uniform(*cls.TYPING_INTERVAL)

            # Tippfehler + Korrektur
            if random.random() < cls.TYPO_RATE:
                time.sleep(delay)
                time.sleep(random.uniform(0.1, 0.3))  # Fehler bemerken
                # Backspace (nicht simuliert im Output, nur Timing)

            time.sleep(delay)
            total_time += delay

        # Denkpause nach dem Tippen
        time.sleep(random.uniform(*cls.AFTER_TYPING))

        return total_time

    @classmethod
    def should_hesitate(cls) -> bool:
        """Zufällige Zöger-Entscheidung vor wichtigen Aktionen."""
        return random.random() < cls.HESITATE_RATE

    @classmethod
    def cdp_mouse_move(cls, target_x: int, target_y: int,
                       steps: int = 30) -> list:
        """Generiere natürliche Mausbewegung zum Ziel.

        Returns Liste von (x, y, delay) für CDP Input.dispatchMouseEvent.
        """
        import math

        # Start von zufälliger Position (nicht 0,0)
        start_x = random.randint(100, 600)
        start_y = random.randint(100, 400)

        movements = []
        for i in range(steps):
            # Bezier-artige Bewegung: langsam starten, beschleunigen, verlangsamen
            progress = i / steps
            # Ease-in-out
            eased = 0.5 - 0.5 * math.cos(progress * math.pi)

            # Addiere menschliches Wackeln
            wobble_x = random.uniform(-3, 3) if i < steps * 0.8 else random.uniform(-1, 1)
            wobble_y = random.uniform(-3, 3) if i < steps * 0.8 else random.uniform(-1, 1)

            x = int(start_x + (target_x - start_x) * eased + wobble_x)
            y = int(start_y + (target_y - start_y) * eased + wobble_y)

            # Schritt-Timing: schneller in der Mitte
            if i < 3 or i > steps - 3:
                delay = random.uniform(8, 16)  # ms
            else:
                delay = random.uniform(4, 8)   # ms

            movements.append((x, y, delay / 1000))  # zu Sekunden konvertieren

        return movements

    @classmethod
    def best_posting_time_berlin(cls) -> tuple:
        """Beste Posting-Zeiten für TikTok in Deutschland.

        Returns (hour, minute) oder None wenn außerhalb der Fenster.
        """
        hour = time.localtime().tm_hour

        # Beste Fenster: 12-14 oder 18-21 Uhr deutscher Zeit
        if 12 <= hour < 14:
            return (random.randint(12, 13), random.randint(0, 59))
        elif 18 <= hour < 21:
            return (random.randint(18, 20), random.randint(0, 59))
        else:
            # Außerhalb der Prime-Time: trotzdem posten aber Warnung
            return None
