from classes.engine import Engine, Vehicle

class Mixins(Engine, Vehicle):

        @staticmethod
        def charge():
            print(f"yor car is charge")


class LuxuryMixin(Engine, Vehicle):
    @staticmethod
    def get_luxury_features():
        return "fansy"