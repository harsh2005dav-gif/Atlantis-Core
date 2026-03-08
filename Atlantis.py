import time
import random

class AtlantisCore:
    def __init__(self, depth):
        self.depth = depth
        self.oxygen = 21.0
        self.hull = 100.0
        self.CYAN = '\033[96m' 
        self.GREEN = '\033[92M'
        self.RED = '\033[91m'
        self.YELLOW = '\033[93m'
        self.RESET = '\033[0m'

    def print_art(self):
        art = f"""{self.CYAN}
            .      .                      .
             .               🔱           .
            .      ATLANTIS-CORE           .
            .         v1.0.0               .
        {self.RESET}"""
        print(art)

    def sonar(self):
        if random.random() > 0.7:
            objs = ["SHARK", 'GIANT SQUID', "SUBMARINE", "WHALE"]
            print(f"{self.CYAN}📡 SONAR: {random.choice(objs)} detected nearby!{self.RESET}")

    def run(self, duration):
        self.print_art()
        print(f"Initializing Sanctuary at {self.depth}m...")
        time.sleep(1)

        start = time.time()
        while (time.time() - start) < duration:

            pressure = 1 + (self.depth / 10)
            consumption = random.uniform(0.1, 0.2)
            self.oxygen -= consumption

            status_color  = self.GREEN
            if pressure > 500:
                self.hull -= (pressure - 500) * 0.1
                status_color = self.YELLOW
            if self.hull < 30:
                status_color = self.RED

                print(f"{status_color} Depth: {self.depth}m | Hull: {self.hull:.1f}% | O2: {self.oxygen:.1f}%{self.RESET}")
                self.sonar()

                if self.hull <= 0:
                    print(f"{self.RED}💥 CRITICAL: HULL IMPLOSION.{self.RESET}")
                    break

                time.sleep(1)
            print(f"\n{self.GREEN}---MISSION COMPLETE: SYSTEM STABLE---{self.RESET}")

my_city = AtlantisCore(depth=4500)
my_city.run(duration=15)