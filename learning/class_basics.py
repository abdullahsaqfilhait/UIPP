class Motor:
    def __init__(self, name, max_speed):
        self.name = name
        self.max_speed = max_speed
        self.speed = 0
        self.running = False

    def start(self, speed):
        if speed > self.max_speed:
            print(f"{self.name}: {speed} is too fast, limiting to {self.max_speed}")
            speed = self.max_speed
        self.speed = speed
        self.running = True
        print(f"{self.name} started at {self.speed} rpm")

    def stop(self):
        self.speed = 0
        self.running = False
        print(f"{self.name} stopped")


conveyor = Motor("Conveyor", 1500)
fan = Motor("Fan", 3000)

conveyor.start(1000)
fan.start(5000)
print(conveyor.speed, fan.speed)

conveyor.stop()
print(conveyor.running, fan.running)
pump = Motor("Pump", 2000)
pump.status()
pump.change_speed(500)
pump.start(800)
pump.status()
pump.change_speed(2500)
pump.status()
pump.stop()
pump.start(1200)
print(pump.start_count)