"""Provides the dataclass Boat."""

from dataclasses import dataclass


@dataclass
class Boat:
    """
    A boat. Boats are compared by length and then by year of construction.

    Attributes
    ----------
    make : str
        the manufacturer of the boat
    model : str
        the model of the boat
    year : int
        the year of construction
    length : float
        the length of the boat in meters
    serial_number : str
        the serial number of the boat

    Methods
    -------
    print_infos()
        prints the attributes of the boat
    """
    make: str
    model: str
    year: int
    length: float
    serial_number: str

    def print_infos(self):
        """
        Prints the attributes of the boat.
        :return: None
        """
        print(self)

    def __str__(self):
        """
        Returns the attributes of the boat as a string.
        :return: the attributes of the boat
        """
        return (f'Make: {self.make}, Model: {self.model}, Year: {self.year}, Length: {self.length}, '
                f'Serial Number: {self.serial_number}')

    def __lt__(self, other):
        """
        Compares two boats by length and, if the length is equal, by year of construction.
        :param other: the boat to compare with
        :return: True if this boat is smaller than the other boat
        """
        if self.length == other.length:
            return self.year < other.year
        return self.length < other.length
