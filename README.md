# Condensate Storage Tank Management System

#### Video Demo:  <https://youtu.be/znIid8PT0Gg>

#### Description:

Welcome to the comprehensive documentation for the Condensate Storage Tank Management System. This intricate program is meticulously designed to revolutionize the management and monitoring of condensate storage tanks. By integrating an intuitive user interface, automated calculations, color-coded output, and decision-making assistance, this system aims to simplify the complex task of overseeing storage tank networks. This detailed document provides an in-depth exploration of the program's features, underlying logic, and practical usage.

## Table of Contents

- [Introduction](#introduction)
- [Program Overview](#program-overview)
- [The Tank Class](#the-tank-class)
- [Calculations and Logic](#calculations-and-logic)
  - [Initial and Current Stock Calculation](#initial-and-current-stock-calculation)
  - [Total Production and Shipping Calculation](#total-production-and-shipping-calculation)
  - [Ullage Calculation](#ullage-calculation)
- [Validation Logic](#validation-logic)
- [Color Coding for Enhanced Usability](#color-coding-for-enhanced-usability)
- [Empowering Decision-Making](#empowering-decision-making)
- [How to Use the System](#how-to-use-the-system)
- [Conclusion](#conclusion)

## Introduction

The Condensate Storage Tank Management System represents a transformative solution for the management of condensate storage tanks in industrial settings. Acknowledging the complexity of this task, the system amalgamates user-friendly data entry, intricate calculations, visually enhanced output, and decision-making support. This documentation is your guide to understanding the intricacies of the system, exploring its components, and harnessing its capabilities to streamline storage tank management.

## Program Overview

In industries where condensate and water storage are essential, the effective management of storage tanks is pivotal. The Condensate Storage Tank Management System is meticulously crafted to cater to the nuanced needs of such industries. Embracing a user-centric approach, the system combines user-friendly data input with advanced calculations. By encapsulating tank attributes and behaviors within the `Tank` class, the system ensures that even users unfamiliar with the intricacies of tank management can seamlessly navigate and utilize its functionalities.

## The Tank Class

The foundation of the Condensate Storage Tank Management System is the versatile `Tank` class. This class is engineered to encapsulate key attributes and functions of a storage tank. Its attributes include:

- `total_level`: Reflecting the total height of the tank in meters.
- `water_level`: Indicating the height of the water in the tank in meters.
- `eq_volume`: Signifying the equivalent volume of the tank per meter in bbls/meter.

The `Tank` class is home to methods that facilitate the calculation of pivotal metrics such as water stock, condensate stock, and total capacity. By abstracting these calculations into the class, the system ensures accuracy and consistency across all calculations.

## Calculations and Logic

### Initial and Current Stock Calculation

The Condensate Storage Tank Management System excels in calculating both initial and current condensate and water volumes for each tank. Achieved through the `calculate_initial_stock` and `calculate_current_stock` functions, these calculations involve iterating through the provided tank data. For each tank, a corresponding `Tank` object is instantiated with either initial or current levels. Leveraging the `water_stock` and `condensate_stock` methods of the `Tank` class, the system precisely computes the water and condensate stock.

### Total Production and Shipping Calculation

The `calculate_total_production_and_shipping` function takes the calculated initial and current volumes and deduces the total production of condensate and water across all tanks. Furthermore, this function calculates the total shipping of condensate and water. The calculations consider a comparison between initial and current levels, showcasing the system's adaptability. Utilizing the `condensate_stock` method of the `Tank` class, these calculations ensure accuracy.

### Ullage Calculation

Ullage, or the free volume, is a vital metric for informed decision-making in storage tank management. The `calculate_ullage` function addresses this calculation by generating `Tank` instances based on maximum levels and current total levels. The `condensate_stock` method of the `Tank` class is then employed to determine the condensate stock linked to the ullage.

## Validation Logic

To uphold data accuracy and integrity, the Condensate Storage Tank Management System implements meticulous validation. The `validate_tank_properties` function enforces specific conditions, including verifying that maximum levels exceed minimum levels, and that initial and current levels fall within acceptable ranges. When these validations fail, a `ValueError` is raised, guiding users to rectify their input.

## Color Coding for Enhanced Usability

A hallmark of the Condensate Storage Tank Management System is its intuitive and visually engaging interface. Employing color coding enhances both data input and presentation. During data entry, distinct colors guide users through prompts and instructions. The program's calculated results, displayed in the output, are presented with color-coded text. This approach enriches the user experience, aiding users in swiftly comprehending diverse metrics and their significance.

## Empowering Decision-Making

A standout feature of the program is its presentation of calculations as percentages of total capacity. This strategic approach furnishes users with actionable insights for decision-making. By quantifying metrics relative to each tank's total capacity, the system empowers users to rapidly assess and compare tank statuses, production rates, and free volumes. This feature significantly streamlines the decision-making process, making it more informed and efficient.

## How to Use the System

1. Open a terminal window.
2. Navigate to the directory containing the script `project.py`.
3. Execute the script using the command: `python project.py`.
4. Follow the on-screen prompts to input the number of tanks and the relevant properties for each tank.
5. The system processes the entered data, performs necessary calculations, and presents comprehensive results with color-coded text.

## Conclusion

The Condensate Storage Tank Management System transcends conventional storage tank management approaches. By harmonizing user-friendliness, validation logic, color coding, and advanced calculations, the system offers a holistic solution for the challenges associated with managing condensate and water storage. As a tool that empowers users to make informed decisions through precise calculations presented as percentages of total capacity, this program exemplifies the potential of technology in simplifying intricate tasks.
