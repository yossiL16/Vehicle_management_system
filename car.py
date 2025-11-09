from classes.engine import Vehicle, Engine


class Car:

    def __init__(self, engine:Engine):
        self.engine = engine

    def calculate_annual_tax(self,horsepower, year):
        if horsepower < 150:
            if year < 2000:
                return f"yor tax is 5000"
            elif year < 2015:
                return f"yor tax is 7000"
            else:
                return f"yor tax is 10000"
        elif horsepower < 250:
            if year < 2000:
                return f"yor tax is 10000"
            elif year < 2015:
                return f"yor tax is 17000"
            else:
                return f"yor tax is 20000"
        else:
            return f"yor tax is 28000"



