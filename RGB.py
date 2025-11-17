import time
import random
import os
import threading

class RGB:
    def __init__(self, texto, delay=0.1):
        self.texto = texto
        self.delay = delay
        self.running = False

    def _loop(self):
        try:
            while self.running:
                r = random.randint(0, 255)
                g = random.randint(0, 255)
                b = random.randint(0, 255)
                os.system('cls' if os.name == 'nt' else 'clear')
                print(f"\033[38;2;{r};{g};{b}m{self.texto}\033[0m")
                time.sleep(self.delay)
        except Exception:
            pass

    def start(self):
        self.running = True
        thread = threading.Thread(target=self._loop)
        thread.start()
        try:
            input("")
        except KeyboardInterrupt:
            pass
        self.stop()
        thread.join()

    def stop(self):
        self.running = False
    

