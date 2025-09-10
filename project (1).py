"""
Condensate Storage Tank Management System

This program provides an interface to manage condensate storage tanks. It calculates various properties
such as stock, production, shipping, and ullage for a network of tanks and presents results with color-coded text.

Author: Hesham AbuZaid
Date: Aug 22, 2023
"""


# Main function to interact with the user, perform calculations, and print results.
def main():
    """
    Main function to execute the storage tank management system.
    """

    # Create Project Title Header
    print(f"\033[34m=\033[0m" * 65)
    print(f"\033[34m=\033[0m" * 65)
    print(
        f"\033[34m=\033[0m" * 10
        + "                                             "
        + f"\033[34m=\033[0m" * 10
    )
    print(
        f"\033[34m=\033[0m" * 10
        + f"\033[32m  CONDENSATE STORAGE TANK MANAGEMENT SYSTEM  \033[0m"
        + f"\033[34m=\033[0m" * 10
    )
    print(
        f"\033[34m=\033[0m" * 10
        + "                                             "
        + f"\033[34m=\033[0m" * 10
    )
    print(f"\033[34m=\033[0m" * 65)
    print(f"\033[34m=\033[0m" * 65)

    # Collect data from user input
    tank_data = collect_tank_data()

    # Calculate various properties
    initial_condensate_volume, initial_water_volume = calculate_initial_stock(tank_data)
    current_condensate_volume, current_water_volume = calculate_current_stock(tank_data)
    (
        total_condensate_production,
        total_water_production,
        total_condensate_shipping,
        total_water_shipping,
    ) = calculate_total_production_and_shipping(tank_data)
    ullage, total_capacity = calculate_ullage(tank_data)

    # Print results with color-coded text
    print(f"\033[34m=\033[0m" * 65)
    print(
        f"\033[34m=\033[0m" * 21
        + f"\033[32m  Calculation Results  \033[0m"
        + f"\033[34m=\033[0m" * 21
    )
    print(f"\033[34m=\033[0m" * 65)

    print(
        f"\033[33mTotal Capacity of Tanks    : {total_capacity:,.0f} bbl, {(100):.0f} % of Total Capacity\033[0m"
    )
    print(
        f"\033[32mInitial Condensate Stock   : {initial_condensate_volume:,.0f} bbl, {(initial_condensate_volume/total_capacity*100):.0f} % of Total Capacity\033[0m"
    )
    print(
        f"\033[34mInitial Water Stock        : {initial_water_volume:,.0f} bbl, {(initial_water_volume/total_capacity*100):.0f} % of Total Capacity\033[0m"
    )
    print(
        f"\033[32mCurrent Condensate Stock   : {current_condensate_volume:,.0f} bbl, {(current_condensate_volume/total_capacity*100):.0f} % of Total Capacity\033[0m"
    )
    print(
        f"\033[34mCurrent Water Stock        : {current_water_volume:,.0f} bbl, {(current_water_volume/total_capacity*100):.0f} % of Total Capacity\033[0m"
    )
    print(
        f"\033[32mTotal Condensate Production: {total_condensate_production:,.0f} bbl, {(total_condensate_production/total_capacity*100):.0f} % of Total Capacity\033[0m"
    )
    print(
        f"\033[34mTotal Water Production     : {total_water_production:,.0f} bbl, {(total_water_production/total_capacity*100):.0f} % of Total Capacity\033[0m"
    )
    print(
        f"\033[32mTotal Condensate shipping  : {total_condensate_shipping:,.0f} bbl, {(total_condensate_shipping/total_capacity*100):.0f} % of Total Capacity\033[0m"
    )
    print(
        f"\033[34mTotal Water shipping       : {total_water_shipping:,.0f} bbl, {(total_water_shipping/total_capacity*100):.0f} % of Total Capacity\033[0m"
    )
    print(
        f"\033[33mUllage (Free Volume)       : {ullage:,.0f} bbl, {(ullage/total_capacity*100):.0f} % of Total Capacity\033[0m"
    )
    print(f"\033[34m=\033[0m" * 66)
    print(
        f"\033[34m=\033[0m" * 11
        + f"\033[31m  End of the Program Press Enter to Finish  \033[0m"
        + f"\033[34m=\033[0m" * 11
    )
    print(f"\033[34m=\033[0m" * 66)
    input()


# Define the Tank class
class Tank:
    """
    A class representing a tank for fluid management.

    Attributes:
        total_level (float): The total height of the tank in meters.
        water_level (float): The height of the water in the tank in meters.
        eq_volume (float): The equivalent volume of the tank per meter in bbls/meter.
    """

    # Initialize Tank instance with provided properties.
    def __init__(self, total_level, water_level, eq_volume):
        """
        Initializes a Tank object with the provided data.

        Args:
            total_level (float): The total height of the tank in meters.
            water_level (float): The height of the water in the tank in meters.
            eq_volume (float): The equivalent volume of the tank per meter in bbls/meter.

        Raises:
            ValueError: If the provided levels are invalid or eq_volume is non-positive.
        """
        if water_level > total_level:
            raise ValueError("Water level cannot be greater than total level")
        elif water_level < 0 or total_level < 0 or eq_volume <= 0:
            raise ValueError(
                "Water level, total level, and equivalent volume must be positive"
            )
        self._total_level = total_level
        self._water_level = water_level
        self.eq_volume = eq_volume

    # Calculate and return the water volume in the tank.
    def water_stock(self):
        """
        Calculates the water stock in the tank.

        Returns:
            float: The water stock in the tank in bbls.
        """
        return self._water_level * self.eq_volume

    # Calculate and return the condensate volume in the tank.
    def condensate_stock(self):
        """
        Calculates the condensate stock in the tank.

        Returns:
            float: The condensate stock in the tank in bbls.
        """
        return (self._total_level - self._water_level) * self.eq_volume

    # Calculate and return the condensate volume in the tank.
    def total_capacity(self):
        """
        Calculates the total capacity of the tank.

        Returns:
            float: The total capacity of the tank in bbls.
        """
        return self._total_level * self.eq_volume


# Calculate the initial condensate and water volumes based on tank data.
def calculate_initial_stock(tank_data):
    """
    Calculates the initial condensate and water volumes for all tanks.

    Args:
        tank_data (list): A list of tuples containing tank data.

    Returns:
        tuple: A tuple containing initial condensate volume and initial water volume in bbls.
    """
    initial_water_volume = 0
    initial_condensate_volume = 0

    for tank_num, (
        max_level,
        min_level,
        eq_volume,
        initial_total_level,
        initial_water_level,
        current_total_level,
        current_water_level,
    ) in enumerate(tank_data, start=1):
        # Create a Tank object with initial levels and equivalent volume
        tank = Tank(initial_total_level, initial_water_level, eq_volume)

        # Add the water and condensate stocks of the tank to the respective volumes
        initial_water_volume += tank.water_stock()
        initial_condensate_volume += tank.condensate_stock()

    return initial_condensate_volume, initial_water_volume


# Calculate the current condensate and water volumes based on tank data.
def calculate_current_stock(tank_data):
    """
    Calculates the current condensate and water volumes for all tanks.

    Args:
        tank_data (list): A list of tuples containing tank data.

    Returns:
        tuple: A tuple containing current condensate volume and current water volume in bbls.
    """
    current_water_volume = 0
    current_condensate_volume = 0

    for tank_num, (
        max_level,
        min_level,
        eq_volume,
        initial_total_level,
        initial_water_level,
        current_total_level,
        current_water_level,
    ) in enumerate(tank_data, start=1):
        # Create a Tank object with current levels and equivalent volume
        tank = Tank(current_total_level, current_water_level, eq_volume)

        # Add the water and condensate stocks of the tank to the respective volumes
        current_water_volume += tank.water_stock()
        current_condensate_volume += tank.condensate_stock()

    return current_condensate_volume, current_water_volume


# Calculate the total condensate and water production based on initial and current volumes.
def calculate_total_production_and_shipping(tank_data):
    """
    Calculates the total production of condensate and water from all tanks.

    Args:
        tank_data (list): A list of tuples containing tank data.

    Returns:
        tuple: A tuple containing total production and shipping of condensate and water from all tanks in bbls.
    """
    total_condensate_shipping = 0
    total_water_shipping = 0
    total_condensate_production = 0
    total_water_production = 0

    for tank_num, (
        max_level,
        min_level,
        eq_volume,
        initial_total_level,
        initial_water_level,
        current_total_level,
        current_water_level,
    ) in enumerate(tank_data, start=1):
        # Create a Tank object with initial and current levels and equivalent volume
        tanki = Tank(initial_total_level, initial_water_level, eq_volume)
        tankc = Tank(current_total_level, current_water_level, eq_volume)

        # Calculate production by subtracting intial volumes from current volumes
        if current_total_level >= initial_total_level:
            total_condensate_production = (
                tankc.condensate_stock() - tanki.condensate_stock()
            )

        if current_water_level >= initial_water_level:
            total_water_production = tankc.water_stock() - tanki.water_stock()

        # Calculate production by subtracting intial volumes from current volumes
        if current_total_level < initial_total_level:
            total_condensate_shipping = (
                tanki.condensate_stock() - tankc.condensate_stock()
            )

        if current_water_level < initial_water_level:
            total_water_shipping = tanki.water_stock() - tankc.water_stock()

    return (
        total_condensate_production,
        total_water_production,
        total_condensate_shipping,
        total_water_shipping,
    )


# Calculate the ullage (free space) in the tanks based on current levels.
def calculate_ullage(tank_data):
    """
    Calculates the current free volume (ullage) for all tanks.

    Args:
        tank_data (list): A list of tuples containing tank data.

    Returns:
        float: The current free volume for all tanks in bbls.
    """
    current_free_volume = 0
    total_capacity = 0

    for tank_num, (
        max_level,
        min_level,
        eq_volume,
        initial_total_level,
        initial_water_level,
        current_total_level,
        current_water_level,
    ) in enumerate(tank_data, start=1):
        tank = Tank(max_level, current_total_level, eq_volume)
        current_free_volume += tank.condensate_stock()
        total_capacity += tank.total_capacity()

    return current_free_volume, total_capacity


# Collect tank data from the user.
def collect_tank_data():
    """
    Collects tank data from the user with input error handling.

    Returns:
        list: List of tank data tuples containing various tank properties.
    """
    tank_data = []
    try:
        # Get the number of tanks from user input
        num_tanks = int(input("Enter the number of tanks: "))
        if num_tanks <= 0:
            raise ValueError(
                f"\033[31mNumber of tanks must be a positive integer.\033[0m"
            )

        for tank_num in range(1, num_tanks + 1):
            while True:
                try:
                    tank_properties = get_tank_input(tank_num)
                    validate_tank_properties(*tank_properties)
                    tank_data.append(tank_properties)
                    break  # Exit the loop if input and validation are successful
                except ValueError as e:
                    print(f"\033[31mInput error for Tank {tank_num}: {e}\033[0m")

    except ValueError as e:
        print(f"\033[31mInput error: {e}\033[0m")
        tank_data = collect_tank_data()  # Recursively call function to retry input

    return tank_data


# Define the get_tank_input function
def get_tank_input(tank_num):
    """
    Get tank data input from the user for a specific tank.

    Args:
        tank_num (int): The tank number.

    Returns:
        tuple: Tank data tuple containing various tank properties.
    """
    # Collect data for the tank
    # print(f"Tank {tank_num} data:")
    print(f"\033[34m=\033[0m" * 65)
    print(
        f"\033[34m=\033[0m" * 25
        + f"\033[32m  Tank {tank_num} data  \033[0m"
        + f"\033[34m=\033[0m" * 25
    )
    print(f"\033[34m=\033[0m" * 65)

    max_level = float(
        input(f"\033[33mEnter maximum level for Tank {tank_num} (in meters): \033[0m")
    )
    min_level = float(
        input(f"\033[33mEnter minimum level for Tank {tank_num} (in meters): \033[0m")
    )
    initial_total_level = float(
        input(
            f"\033[32mEnter the initial total level for Tank {tank_num} (in meters): \033[0m"
        )
    )
    initial_water_level = float(
        input(
            f"\033[34mEnter the initial water level for Tank {tank_num} (in meters): \033[0m"
        )
    )
    current_total_level = float(
        input(
            f"\033[32mEnter the current total level for Tank {tank_num} (in meters): \033[0m"
        )
    )
    current_water_level = float(
        input(
            f"\033[34mEnter the current water level for Tank {tank_num} (in meters): \033[0m"
        )
    )
    eq_volume = float(
        input(
            f"Enter equivalent volume per meter for Tank {tank_num} (in bbls/meter): "
        )
    )
    return (
        max_level,
        min_level,
        eq_volume,
        initial_total_level,
        initial_water_level,
        current_total_level,
        current_water_level,
    )


# Define the validate_tank_properties function
def validate_tank_properties(
    max_level,
    min_level,
    eq_volume,
    initial_total_level,
    initial_water_level,
    current_total_level,
    current_water_level,
):
    """
    Validate the provided tank properties.

    Raises:
        ValueError: If any of the properties are invalid.
    """
    if max_level <= min_level or max_level < 0 or min_level < 0:
        raise ValueError(
            "Max level must be greater than min level and both must be positive."
        )
    if (
        initial_total_level < min_level
        or initial_total_level > max_level
        or initial_total_level < 0
    ):
        raise ValueError(
            "Initial total level must be positive and between min and max levels."
        )
    if (
        initial_water_level > initial_total_level
        or initial_water_level > max_level
        or initial_water_level < 0
    ):
        raise ValueError(
            "Initial water level must be positive and less than both Initial total level and max level."
        )
    if (
        current_total_level < min_level
        or current_total_level > max_level
        or current_total_level < 0
    ):
        raise ValueError(
            "Current total level must be positive and between min and max levels."
        )
    if (
        current_water_level > current_total_level
        or current_water_level > max_level
        or current_water_level < 0
    ):
        raise ValueError(
            "Current water level must be positive and less than both current total level and max level."
        )
    if eq_volume <= 0:
        raise ValueError("Equivalent volume must be positive.")


if __name__ == "__main__":
    main()
