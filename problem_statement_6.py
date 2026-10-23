
class Distance:
    def __init__(self, meters):
        if not isinstance(meters, (int, float)):
            raise TypeError("Distance must be a number.")

        self.meters = meters

    def __add__(self, other):
        if not isinstance(other, Distance):
            return NotImplemented

        return Distance(self.meters + other.meters)

    def __lt__(self, other):
        if not isinstance(other, Distance):
            return NotImplemented

        return self.meters < other.meters

    def __str__(self):
        return f"{self.meters} meters"


def main():
    distance1 = Distance(100)
    distance2 = Distance(250)

    total = distance1 + distance2

    print("Distance 1:", distance1)
    print("Distance 2:", distance2)
    print("Total distance:", total)

    if distance1 < distance2:
        print("Distance 1 is shorter than Distance 2.")


if __name__ == "__main__":
    main()
