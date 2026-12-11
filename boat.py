"""Provides the dataclass Boat."""

from dataclasses import dataclass


@dataclass
class Boat:
    """
    A boat.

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
        print(f'Make: {self.make}, Model: {self.model}, Year: {self.year}, Length: {self.length}, '
              f'Serial Number: {self.serial_number}')
