# Base class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery = battery  # Encapsulated (private) attribute

    def charge(self, amount):
        """Increase battery by a given amount."""
        self.__battery = min(100, self.__battery + amount)
        print(f"{self.model} charged to {self.__battery}%")

    def use(self, hours):
        """Use battery for a given number of hours."""
        drain = hours * 10  # 10% battery per hour
        self.__battery = max(0, self.__battery - drain)
        print(f"{self.model} used for {hours} hours. Battery at {self.__battery}%")

    def get_battery(self):
        """Accessor for private battery attribute."""
        return self.__battery

    def __str__(self):
        return f"{self.brand} {self.model} ({self.storage}GB Storage, Battery: {self.__battery}%)"


# Derived class: iPhone (inherits from Smartphone)
class iPhone(Smartphone):
    def __init__(self, model, storage, battery, face_id=True):
        super().__init__("Apple", model, storage, battery)
        self.face_id = face_id

    def charge(self, amount):
        """Override charge() for faster charging (polymorphism)."""
        amount *= 1.5  # Fast charging multiplier
        super().charge(amount)

    def use_siri(self):
        print(f"{self.model}: 'Hey Siri, how’s my battery?' → {self.get_battery()}%")

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S25", 256, 80)
iphone1 = iPhone("iPhone 16 Pro", 512, 60)

phone1.use(2)
iphone1.charge(20)
iphone1.use_siri()

print(phone1)
print(iphone1)



# ACTIVITY 2 


# Base class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery = battery  # Encapsulated (private) attribute

    def charge(self, amount):
        """Increase battery by a given amount."""
        self.__battery = min(100, self.__battery + amount)
        print(f"{self.model} charged to {self.__battery}%")

    def use(self, hours):
        """Use battery for a given number of hours."""
        drain = hours * 10  # 10% battery per hour
        self.__battery = max(0, self.__battery - drain)
        print(f"{self.model} used for {hours} hours. Battery at {self.__battery}%")

    def get_battery(self):
        """Accessor for private battery attribute."""
        return self.__battery

    def __str__(self):
        return f"{self.brand} {self.model} ({self.storage}GB Storage, Battery: {self.__battery}%)"


# Derived class: iPhone (inherits from Smartphone)
class iPhone(Smartphone):
    def __init__(self, model, storage, battery, face_id=True):
        super().__init__("Apple", model, storage, battery)
        self.face_id = face_id

    def charge(self, amount):
        """Override charge() for faster charging (polymorphism)."""
        amount *= 1.5  # Fast charging multiplier
        super().charge(amount)

    def use_siri(self):
        print(f"{self.model}: 'Hey Siri, how’s my battery?' → {self.get_battery()}%")

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S25", 256, 80)
iphone1 = iPhone("iPhone 16 Pro", 512, 60)

phone1.use(2)
iphone1.charge(20)
iphone1.use_siri()

print(phone1)
print(iphone1)

