class Witness:
    # 1. The Constructor: This initializes a new witness object with specific details
    def __init__(self, name, testimony):
        self.name = name           # Attribute: The witness's name
        self.testimony = testimony # Attribute: What they saw or know

    # 2. A Method: An action the witness can perform
    def speak(self):
        print(f"Witness {self.name} takes the stand and states: '{self.testimony}'")

    # 1. The Blueprint (Class)
    class Witness:
        def __init__(self, name, testimony):
            self.name = name
            self.testimony = testimony

        def speak(self):
            print(f"Witness {self.name} takes the stand and states: '{self.testimony}'")

    # 2. Creating the Objects (Building the TV)
    witness_1 = Witness("Alice", "I saw the defendant near the scene at 8 PM.")
    witness_2 = Witness("Bob", "The security cameras were offline during the incident.")

    # 3. CALLING the method (Pressing the power button - THIS is what makes it print!)
    witness_1.speak()
    witness_2.speak()
