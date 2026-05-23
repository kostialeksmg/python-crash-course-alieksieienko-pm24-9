# Add a constructor to the class Vehicle
class Vehicle:
        def __init__(self, make, model):
            self.make = make
            self.model = model


if __name__ == "__main__":
    # Assign the needed value to the variable `c`
    # to make the script work without errors
    c = None

    assert isinstance(c, Vehicle)
    assert c.name == "Mercedes"
