"""Anti-Detection Konfiguration für TikTok Browser-Automation.

Verschleiert Hermes' Browser so dass TikTok ihn als normalen
menschlichen Nutzer sieht — kein Bot, kein Headless Browser.
"""

import random


class StealthConfig:
    """Browser-Fingerprint Konfiguration für menschliches Aussehen."""

    # Deutsche User-Agent Strings (Chrome auf macOS)
    USER_AGENTS = [
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
    ]

    # Deutsche Bildschirmauflösungen (häufigste)
    SCREEN_RESOLUTIONS = [
        (1440, 900),
        (1680, 1050),
        (1920, 1080),
    ]

    # Deutsche Spracheinstellungen
    LANGUAGES = "de-DE,de;q=0.9,en-US;q=0.8,en;q=0.7"

    # Viewport-Größen (Fenster, nicht Fullscreen)
    VIEWPORT_SIZES = [
        (1280, 800),
        (1366, 768),
        (1440, 800),
    ]

    @classmethod
    def random_ua(cls) -> str:
        return random.choice(cls.USER_AGENTS)

    @classmethod
    def random_screen(cls) -> tuple:
        return random.choice(cls.SCREEN_RESOLUTIONS)

    @classmethod
    def random_viewport(cls) -> tuple:
        return random.choice(cls.VIEWPORT_SIZES)

    @classmethod
    def cdp_stealth_config(cls) -> dict:
        """CDP-Befehle für Anti-Detection.

        Returns dict mit method->params für browser_cdp calls.
        """
        screen_w, screen_h = cls.random_screen()
        viewport_w, viewport_h = cls.random_viewport()

        return {
            # User-Agent überschreiben
            "Network.setUserAgentOverride": {
                "userAgent": cls.random_ua(),
                "acceptLanguage": cls.LANGUAGES,
                "platform": "macOS",
            },
            # Screen/Viewport auf deutsche Werte
            "Emulation.setDeviceMetricsOverride": {
                "width": viewport_w,
                "height": viewport_h,
                "deviceScaleFactor": 2,  # macOS Retina
                "mobile": False,
                "screenWidth": screen_w,
                "screenHeight": screen_h,
            },
            # Geolocation auf Deutschland (Berlin)
            "Emulation.setGeolocationOverride": {
                "latitude": 52.52,
                "longitude": 13.405,
                "accuracy": 50,
            },
            # Timezone auf Berlin
            "Emulation.setTimezoneOverride": {
                "timezoneId": "Europe/Berlin",
            },
        }

    @classmethod
    def cdp_evasion_inject(cls) -> str:
        """JavaScript das Headless-Detection-Variablen überschreibt.

        TikTok prüft auf navigator.webdriver, chrome.runtime, etc.
        Dieser Code entfernt alle Bot-Signale.
        """
        return """
        // Entferne webdriver flag
        Object.defineProperty(navigator, 'webdriver', { get: () => false });
        
        // Fake plugins (leerer Array = Headless)
        Object.defineProperty(navigator, 'plugins', { 
            get: () => [1, 2, 3, 4, 5] 
        });
        
        // Fake languages
        Object.defineProperty(navigator, 'languages', { 
            get: () => ['de-DE', 'de', 'en-US', 'en'] 
        });
        
        // Fake hardwareConcurrency
        Object.defineProperty(navigator, 'hardwareConcurrency', { 
            get: () => 8 
        });
        
        // Fake deviceMemory
        Object.defineProperty(navigator, 'deviceMemory', { 
            get: () => 8 
        });
        
        // Entferne chrome.runtime (legt Bot offen)
        window.chrome = { runtime: {} };
        
        // Entferne puppeteer/playwright Spuren
        delete window.__playwright;
        delete window.__pw_manual;
        delete window.__PW_inspect;
        """
