"""
This is a stub for the COMP16321 Coding Challenge.
Do not edit or delete any lines given in this file that are marked with a "(s)".
(you can move them to different lines as long as you do not change the overall structure)

Place your code below the comments marked "#Your code here".

Each method is documented to explain what work is to be placed within it.

NOTE: You can create as many more methods as you need. However, you need to add 
self as a parameter of the new method and to call it with the prefix self.name 

EXAMPLE:

def individual_race_result(self, results_string, drivers_string, race_number):#(s)
    results_string = "1, 2, 3, 4, 5"
    single_digit = self.remove_highest_value(results_string)
    return(single_digit)

def remove_highest_value(self, results_string):
    results_string.pop(10)
    return results_string
"""


class Races:#(s)

    def read_results(self):#(s)
        """
            Task 1:
            Read the contents of the text file results.txt and return it as a single string.

            Returns: 
                str: The content of the text file as a single string
        """
        # Your code here
        ResultsFile = open("results.txt", "r")
        result_string = ResultsFile.read()
        return result_string
    pass


    def read_drivers(self):#(s)
        """
            Task 2:
            Read the contents of the text file drivers.txt and return it as a single string.

            Returns: 
                str: The content of the text file as a single string
        """
        # Your code here
        DriversFile = open("drivers.txt", "r")
        drivers_string = DriversFile.read()
        return drivers_string

    pass

    def individual_race_result(self, results_string, drivers_string, race_number):#(s)
        """
            Task 3:
            Calculate and Output the results of a specified race. Where the race to be outputted is given by the automarker.
            This method determines the results of a specific race which is denoted by the "race_number" parameter. The winner is the driver with the lowest overall time for completing the race.
            If a driver crashes or retires their position will be determined by which lap this happens on.
        
            Parameters:
                results_string (str): The text string from Task 1
                drivers_string (str): The text string from Task 2
                race_number (int): An integer denoting which race's results to be calculated

            Returns:
                str: The results from the specified race.
        """
        # Your code here
        results_lines = results_string.strip().split("\n")
        drivers_lines = drivers_string.strip().split("\n")

        #get driver's info
        driver_info = {}
        for driver in drivers_lines:
            driver_id, driver_name, team_name = map(str.strip, driver.split(","))
            driver_info[int(driver_id)] = driver_name

        #filter results for the specified race
        race_results = [line for line in results_lines if int(line.split(",")[0]) == race_number]

        if not race_results:
            return f"No Results Available for Race {race_number}"

        completed = []
        retired = []

        for result in race_results:
            parts = result.split(",")
            driver_id = int(parts[1].strip())

            start = result.find('[') + 1
            end = result.find(']')
            lap_times_str = result[start:end]  
            lap_times = []

            #parse driver's lap detail
            for lap in lap_times_str.split(","):
                lap = lap.strip()
                if lap in ["crashed", "retired"]:
                    lap_times.append(lap)  
                else:
                    lap_times.append(float(lap))

            #chcek if driver have crashed/retired
            if "crashed" in lap_times or "retired" in lap_times:
                crash_retire_lap = lap_times.index("crashed") if "crashed" in lap_times else lap_times.index("retired")
                total_time = sum(lap_times[:crash_retire_lap]) 
                retired.append((driver_id, crash_retire_lap, total_time)) 
            else:
                total_time = sum(lap_times) 
                completed.append((driver_id, total_time)) 

        completed.sort(key=lambda x: x[1])

        retired.sort(key=lambda x: (x[1], x[2], driver_info[x[0]]))

        # Combine results and assign points
        results = []
        points = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]  
        for i, (driver_id, total_time) in enumerate(completed):
            driver_name = driver_info[driver_id]
            point = points[i] if i < len(points) else 0
            place = f"{i + 1}{self.ordinal_suffix(i + 1)}"
            results.append(f"{place} {driver_name} {point}pts")

        # Add retired drivers with 0 points
        for i, (driver_id, crash_retire_lap, total_time) in enumerate(retired, start=len(completed) + 1):
            driver_name = driver_info[driver_id]
            place = f"{i}{self.ordinal_suffix(i)}"
            results.append(f"{place} {driver_name} 0pts")

        return f"Results from Race {race_number}: " + ", ".join(results)

    def ordinal_suffix(self, n):
        if 11 <= (n % 100) <= 13:
            return "th"
        return {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")




    def driver_in_race_result(self, results_string, drivers_string, race_number, driver_number):#(s)
        """
            Task 4:
            Output the results of a specified driver for a specified race. Where the driver and race to be outputted is given by the automarker.
            This method determines the results for a certain drivers in a specific race where the driver is denoted by "driver_number" and race by the "race_number"
        
            Parameters:
                results_string (str): The text string from Task 1
                drivers_string (str): The text string from Task 2
                race_number (int): An integer denoting which race's results to use
                driver_number (int): An integer denoting which drivers details to use

            Returns:
                str: The specific drivers race result.
        """

        # Your code here
        results_lines = results_string.strip().split("\n")
        drivers_lines = drivers_string.strip().split("\n")

        # Parse driver information into a dictionary
        driver_info = {}
        for driver in drivers_lines:
            driver_id, driver_name, team_name = map(str.strip, driver.split(","))
            driver_info[int(driver_id)] = (driver_name, team_name)

        # Filter results for the specified race
        race_results = [line for line in results_lines if int(line.split(",")[0]) == race_number]

        # If no results are found for the race, return the appropriate message
        if not race_results:
            return f"No Results Available for Race {race_number}"

        # Look for the specified driver in the race results
        driver_result = None
        for result in race_results:
            parts = result.split(",")
            race_driver_number = int(parts[1].strip())
            if race_driver_number == driver_number:
                driver_result = result
                break

        # If no results are found for the driver in the race, return the appropriate message
        if not driver_result:
            return f"No Results Available for Driver {driver_number}, Race {race_number}"

        # Parse the driver's lap times or status
        start = driver_result.find('[') + 1
        end = driver_result.find(']')
        lap_times_str = driver_result[start:end]
        lap_times = []

        for lap in lap_times_str.split(","):
            lap = lap.strip()
            if lap in ["crashed", "retired"]:
                return f"Results for Driver {driver_number}, Race {race_number}: {driver_info[driver_number][0]}, {driver_info[driver_number][1]}, {lap.capitalize()}"
            else:
                lap_times.append(float(lap))

        # Calculate total time in seconds
        total_time = sum(lap_times)

        # Convert total time to minutes and seconds
        minutes = int(total_time // 60)
        seconds = int(total_time % 60)

        # Format the output
        return (f"Results for Driver {driver_number}, Race {race_number}: "
                f"{driver_info[driver_number][0]}, {driver_info[driver_number][1]}, "
                f"{minutes}mins {seconds}secs")

    pass

    def average_lap_times(self, results_string, drivers_string, race_number, driver_number):#(s)
        """
            Task 5:
            Output the average lap time for a specified driver to 2dp in a given race where both the driver number and race number is provided.
            The race number will be from 0-x where x is the final race in the input file. For example if race number = 2 then you provide the average lap time for the second race.
            If the race number provide is 0 then you should calculate their average lap time across every race.
        
            Parameters:
                results_string (str): The text string from Task 1
                drivers_string (str): The text string from Task 2
                race_number (int): The race number for the lap times to be averaged
                driver_number (int): The driver to be considered in the calculation

            Returns:
                float: The average lap times for the specified driver
                str: The relevant message if average lap time not appropriate
        """

        # Your code here
        results_lines = results_string.strip().split("\n")

        # Initialize variables to calculate total time and count
        total_time = 0
        lap_count = 0

        # Filter results for the specified race or all races
        if race_number == 0:
            # Calculate across all races
            race_results = [line for line in results_lines if int(line.split(",")[1].strip()) == driver_number]
        else:
            # Calculate for a specific race
            race_results = [line for line in results_lines if int(line.split(",")[0].strip()) == race_number and int(line.split(",")[1].strip()) == driver_number]

        # Process lap times
        for result in race_results:
            start = result.find('[') + 1
            end = result.find(']')
            lap_times_str = result[start:end]

            lap_times = []
            for lap in lap_times_str.split(","):
                lap = lap.strip()
                if lap in ["crashed", "retired"]:
                    return "No Average Lap Time Available"
                else:
                    lap_times.append(float(lap))  # Convert valid lap times to float

            # Add valid lap times to total
            total_time += sum(lap_times)
            lap_count += len(lap_times)

        # Check if no valid lap times are available
        if lap_count == 0:
            return "No Average Lap Time Available"

        # Calculate average lap time
        average_time = total_time / lap_count

        # Return result rounded to 2 decimal places
        return f"{average_time:.2f}"


        pass

    def overall_table(self, results_string, drivers_string):#(s)
        """
            Task 6:
            Output the overall results table for all races.
            This is calculated by adding the points scored for each driver and placing them in order with the largest points total coming first.
        
            Parameters:
                results_string (str): The text string from Task 1
                drivers_string (str): The text string from Task 2

            Returns:
                str: The overall results table.
        """
        # Your code here
        results_lines = results_string.strip().split("\n")
        drivers_lines = drivers_string.strip().split("\n")

        # Parse driver information into a dictionary
        driver_info = {}
        for driver in drivers_lines:
            driver_id, driver_name, team_name = map(str.strip, driver.split(","))
            driver_info[int(driver_id)] = (driver_name, team_name)

        # Initialize a dictionary to store total points and finishes
        driver_points = {driver_id: {"points": 0, "finishes": [0] * 100} for driver_id in driver_info}

        # Define points distribution for top 10 finishes
        points_distribution = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]

        # Process each race
        race_number = 1
        while True:
            race_results = [line for line in results_lines if int(line.split(",")[0]) == race_number]
            if not race_results:
                break  # No more races
            race_number += 1

            # Parse results for the race
            completed = []
            retired = []
            for result in race_results:
                parts = result.split(",")
                driver_id = int(parts[1].strip())

                # Extract lap times
                start = result.find('[') + 1
                end = result.find(']')
                lap_times_str = result[start:end]
                lap_times = []

                for lap in lap_times_str.split(","):
                    lap = lap.strip()
                    if lap in ["crashed", "retired"]:
                        retired.append(driver_id)
                        break
                    else:
                        lap_times.append(float(lap))
                else:
                    total_time = sum(lap_times)
                    completed.append((driver_id, total_time))

            # Sort completed drivers by total time (ascending)
            completed.sort(key=lambda x: x[1])

            # Assign points to completed drivers
            for i, (driver_id, _) in enumerate(completed):
                points = points_distribution[i] if i < len(points_distribution) else 0
                driver_points[driver_id]["points"] += points
                driver_points[driver_id]["finishes"][i] += 1

            # Assign 0 points to retired/crashed drivers
            for driver_id in retired:
                driver_points[driver_id]["finishes"][-1] += 1  # Count as last place

        # Sort drivers by total points, finishes, and name
        sorted_drivers = sorted(
            driver_points.items(),
            key=lambda x: (
                -x[1]["points"],  # Total points (descending)
                x[1]["finishes"],  # Position finishes (ascending per position)
                driver_info[x[0]][0]  # Alphabetical by name
            )
        )

        # Format the output
        results = []
        for rank, (driver_id, data) in enumerate(sorted_drivers, start=1):
            driver_name, team_name = driver_info[driver_id]
            total_points = data["points"]
            place = f"{rank}{self.ordinal_suffix(rank)}"
            results.append(f"{place} {driver_name} {team_name} {total_points}pts")

        return "Overall Results: " + ", ".join(results)
        pass

if __name__ == '__main__':
    # You can place any ad-hoc testing here
    my_instance = Races()
    task_1 = my_instance.read_results()
    #print(task_1)

    task_2 = my_instance.read_drivers()
    #print(task_2)

    task_3 = my_instance.individual_race_result(task_1, task_2, 1) 
    #print(task_3)

    task_4 = my_instance.driver_in_race_result(task_1, task_2, 2, 2) 
    #print(task_4) 

    task_5 = my_instance.average_lap_times(task_1, task_2, 0, 7) 
    #print(task_5)  

    task_6 = my_instance.overall_table(task_1, task_2) 
    print(task_6) 
pass