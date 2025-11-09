from  abc import ABC, abstractmethod


class Engine:
    def __init__(self, horsepower:int, fuel_type: str):
        self.horsepower = horsepower
        self.fuel_type = fuel_type


class Vehicle(ABC):
    def __init__(self, license_plate=None, year= None):
        self.__license_plate  = license_plate
        self.__year = year

    def get_license_plate(self):
        if self.__license_plate is not None:
            return self.__license_plate
        else:
            return "license plate cano't ba empty"

    def get_year(self):
        if self.__year is not None:
            return self.__year
        else:
            return "year cano't ba empty"

    def set_license_plate(self, license_plate=None):
        if license_plate is not None:
            self.__license_plate = license_plate

    def set_year(self,year=None):
        if year is not None:
            self.__year = year

    @abstractmethod
    def calculate_annual_tax(self):
        pass


