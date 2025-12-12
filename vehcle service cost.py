class vehicle:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
class car(vehicle):
    def __init__(self,brand,model,fuel_type):
        super().__init__(brand,model)
        self.fuel_type = fuel_type
class service(car):
    def __init__(self,brand,model,fuel_type):
        super().__init__(brand,model,fuel_type)
    def calculate_service_cost(self):
        if self.fuel_type.lower() == "petrol":
            return 3000
        elif self.fuel_type.lower() == "diesel":
            return 4000
        elif self.fuel_type.lower() == "electric":
            return 1500
        else:
            return 0
    def display_details(self):
        print(f"Brand:{self.brand}")
        print(f"Model:{self.model}")
        print(f"Fuel Type:{self.fuel_type}")
        print(f"Service Cost:{self.calculate_service_cost()}")
if __name__ == "__main__":
    v1 = service("Tata","Nexon","petrol")
    v2 = service("hyundai","Creta","diesel")
    v3 = service("tesla","Model3","electric")
    print("----Vehicle 1----")
    v1.display_details()
    print("\n----Vehicle 2----")
    v2.display_details()
    print("\n----Vehicle 3----")
    v3.display_details()