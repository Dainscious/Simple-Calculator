# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.__battery = battery  # private attribute (encapsulation)

    # Method to display phone details
    def phone_info(self):
        return f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.__battery}%"

    # Method to simulate charging
    def charge(self, amount):
        self.__battery = min(100, self.__battery + amount)
        return f"{self.model} charged to {self.__battery}%"

    # Method to simulate battery usage
    def use(self, hours):
        drain = hours * 5
        self.__battery = max(0, self.__battery - drain)
        return f"{self.model} used for {hours} hrs. Battery now at {self.__battery}%"

    # Getter for private attribute
    def get_battery(self):
        return self.__battery


# Child class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, gpu_power):
        super().__init__(brand, model, storage, battery)
        self.gpu_power = gpu_power  # unique attribute for gaming phones

    # Polymorphism: override phone_info()
    def phone_info(self):
        base_info = super().phone_info()
        return base_info + f" | GPU Power: {self.gpu_power}"


# --- Testing the classes ---
# Create objects
phone1 = Smartphone("Samsung", "Galaxy S24", 256, 80)
gaming_phone = GamingPhone("Asus", "ROG 6", 512, 90, "Ultra-X")

# Use methods
print(phone1.phone_info())
print(phone1.use(3))
print(phone1.charge(15))
print()

print(gaming_phone.phone_info())
print(gaming_phone.use(5))
