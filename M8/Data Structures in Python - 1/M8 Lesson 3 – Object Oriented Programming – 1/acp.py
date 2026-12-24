# Robot Introduction (ACP complete solution, DSCM2L3). Python 3 standard library only.


class Robot:
    maker = "Bright Bots"                    # A: class variable, the same for every robot

    def __init__(self, name, model, battery):
        # Step 1: Constructor
        if battery < 0:
            battery = 0
        if battery > 100:
            battery = 100
        self.name = name
        self.model = model
        self.battery = battery

    def introduce(self):
        # Step 2: Introduce
        return f"Hi, I am {self.name}, a {self.model} robot made by {self.maker}. Battery: {self.battery}%"

    def charge(self, amount):
        # Step 3: Charge safely
        if amount <= 0:
            return "Charge amount must be positive."
        self.battery = self.battery + amount
        if self.battery > 100:
            self.battery = 100
        return f"{self.name} charged to {self.battery}%"


# Step 4: Make the robots
tom = Robot("Tom", "T-100", 40)
jerry = Robot("Jerry", "J-200", 120)
print(tom.introduce())                                         # B
print(jerry.introduce())
print(tom.charge(50))                                          # C: normal charge
print(tom.charge(30))                                          #    edge: goes past 100
print(tom.charge(-5))                                          #    edge: bad amount