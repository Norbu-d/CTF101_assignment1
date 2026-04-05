

# PROCESS CLASS
# This class represents a single process in the system
class Process:
    def __init__(self, pid, arrival_time, burst_time, priority=0):
        # Basic process information (input by user)
        self.pid = pid                    # Process ID (e.g., "P1", "P2")
        self.arrival_time = arrival_time  # When process arrives in the system
        self.burst_time = burst_time      # Total CPU time needed
        self.priority = priority          # Priority (lower number = higher priority)
        
        # Calculated values (will be computed by scheduling algorithms)
        self.completion_time = 0    # When process finishes execution
        self.turnaround_time = 0    # Total time from arrival to completion
        self.waiting_time = 0       # Time spent waiting in ready queue
        self.remaining_time = burst_time  # For preemptive algorithms (not used here)

# ============================================
# DISPLAY RESULTS FUNCTION
# ============================================
def print_table(processes, algorithm_name):
    """
    Displays the scheduling results in a formatted table.
    Parameters:
        processes: List of Process objects with calculated values
        algorithm_name: Name of the algorithm used (for title)
    """
    print("\n" + "="*80)
    print(f"{algorithm_name} SCHEDULING RESULTS")
    print("="*80)
    
    # Print table headers
    print(f"{'PID':<8} {'Arrival':<10} {'Burst':<10} {'Priority':<10} "
          f"{'Completion':<12} {'Turnaround':<12} {'Waiting':<10}")
    print("-"*80)
    
    total_waiting = 0  # Accumulator for average waiting time calculation
    
    # Print each process's data in a row
    for p in processes:
        print(f"{p.pid:<8} {p.arrival_time:<10} {p.burst_time:<10} {p.priority:<10} "
              f"{p.completion_time:<12} {p.turnaround_time:<12} {p.waiting_time:<10}")
        total_waiting += p.waiting_time  # Sum up waiting times
    
    # Calculate average waiting time
    avg_waiting = total_waiting / len(processes)
    
    # Calculate schedule length = time from first arrival to last completion
    last_completion = max(p.completion_time for p in processes)
    first_arrival = min(p.arrival_time for p in processes)
    schedule_length = last_completion - first_arrival
    
    # Print summary statistics
    print("-"*80)
    print(f"\nAverage Waiting Time: {avg_waiting:.2f}")
    print(f"Schedule Length: {schedule_length}")
    print("="*80)

# ============================================
# FIRST COME FIRST SERVE (FCFS) ALGORITHM
# ============================================
def fcfs_scheduling(processes):
    """
    Implements First Come First Serve scheduling.
    Processes are executed in order of arrival time.
    Non-preemptive: Once a process starts, it runs to completion.
    """
    # Sort processes by arrival time (earliest arrival first)
    sorted_processes = sorted(processes, key=lambda x: x.arrival_time)
    current_time = 0  # Track current CPU time
    
    for p in sorted_processes:
        # If CPU is idle and process hasn't arrived yet, jump to arrival time
        if current_time < p.arrival_time:
            current_time = p.arrival_time
        
        # Calculate completion time (current time + burst time)
        p.completion_time = current_time + p.burst_time
        
        # Turnaround time = time from arrival to completion
        p.turnaround_time = p.completion_time - p.arrival_time
        
        # Waiting time = time spent in ready queue (not including execution)
        p.waiting_time = p.turnaround_time - p.burst_time
        
        # Update current time to when this process finishes
        current_time = p.completion_time
    
    return sorted_processes

# ============================================
# SHORTEST JOB FIRST (SJF) ALGORITHM
# ============================================
def sjf_scheduling(processes):
    """
    Implements Shortest Job First (Non-Preemptive) scheduling.
    At any time, the process with the smallest burst time is executed.
    """
    remaining_processes = processes.copy()  # Processes not yet completed
    completed = []                          # Processes that have finished
    current_time = 0                        # Track current CPU time
    
    while remaining_processes:
        # Find processes that have arrived by current_time
        available = [p for p in remaining_processes if p.arrival_time <= current_time]
        
        if not available:
            # If no process available, jump to next arrival time
            current_time = min(p.arrival_time for p in remaining_processes)
            continue
        
        # Select process with SHORTEST burst time from available processes
        shortest = min(available, key=lambda x: x.burst_time)
        
        # Execute the selected process (non-preemptive)
        shortest.completion_time = current_time + shortest.burst_time
        shortest.turnaround_time = shortest.completion_time - shortest.arrival_time
        shortest.waiting_time = shortest.turnaround_time - shortest.burst_time
        
        # Update current time and move process to completed list
        current_time = shortest.completion_time
        remaining_processes.remove(shortest)
        completed.append(shortest)
    
    return completed

# ============================================
# PRIORITY SCHEDULING ALGORITHM
# ============================================
def priority_scheduling(processes):
    """
    Implements Priority Scheduling (Non-Preemptive).
    Lower priority number = Higher priority.
    The process with highest priority (smallest number) runs first.
    """
    remaining_processes = processes.copy()  # Processes not yet completed
    completed = []                          # Processes that have finished
    current_time = 0                        # Track current CPU time
    
    while remaining_processes:
        # Find processes that have arrived by current_time
        available = [p for p in remaining_processes if p.arrival_time <= current_time]
        
        if not available:
            # If no process available, jump to next arrival time
            current_time = min(p.arrival_time for p in remaining_processes)
            continue
        
        # Select process with HIGHEST priority (lowest priority number)
        highest_priority = min(available, key=lambda x: x.priority)
        
        # Execute the selected process (non-preemptive)
        highest_priority.completion_time = current_time + highest_priority.burst_time
        highest_priority.turnaround_time = highest_priority.completion_time - highest_priority.arrival_time
        highest_priority.waiting_time = highest_priority.turnaround_time - highest_priority.burst_time
        
        # Update current time and move process to completed list
        current_time = highest_priority.completion_time
        remaining_processes.remove(highest_priority)
        completed.append(highest_priority)
    
    return completed

# ============================================
# USER INPUT FUNCTIONS
# ============================================
def get_user_input():
    """
    Gets process information from the user.
    Includes error handling for invalid inputs.
    Returns: List of Process objects
    """
    # Get number of processes with validation
    while True:
        try:
            n = int(input("\nEnter the number of processes: "))
            if n > 0:
                break
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    
    processes = []  # Empty list to store processes
    
    print("\nEnter process details:")
    print("-" * 50)
    
    # Loop to get details for each process
    for i in range(n):
        print(f"\nProcess {i+1}:")
        
        # Get Process ID (user can name it anything)
        pid = input(f"Enter Process ID (e.g., P{i+1}): ").strip()
        
        # Get Arrival Time with validation (cannot be negative)
        while True:
            try:
                arrival = int(input("Enter Arrival Time: "))
                if arrival >= 0:
                    break
                else:
                    print("Arrival time cannot be negative.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        # Get Burst Time with validation (must be positive)
        while True:
            try:
                burst = int(input("Enter Burst Time: "))
                if burst > 0:
                    break
                else:
                    print("Burst time must be positive.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        # Create Process object and add to list
        processes.append(Process(pid, arrival, burst))
    
    return processes

def get_priority_input(processes):
    """
    Gets priority values for each process (used only for Priority Scheduling).
    Lower number = Higher priority.
    """
    print("\nEnter Priority for each process (Lower number = Higher Priority):")
    print("-" * 55)
    
    for p in processes:
        while True:
            try:
                priority = int(input(f"Priority for {p.pid}: "))
                p.priority = priority  # Assign priority to process
                break
            except ValueError:
                print("Invalid input. Please enter a number.")

# ============================================
# MAIN PROGRAM FUNCTION
# ============================================
def main():
    """
    Main program function that controls the flow of the simulation.
    This is the entry point of the program.
    """
    print("="*60)
    print("CPU SCHEDULING ALGORITHM SIMULATOR")
    print("="*60)
    
    # Display menu options
    print("\nAvailable Algorithms:")
    print("1. Shortest Job First (SJF - Non-Preemptive)")
    print("2. First Come First Serve (FCFS)")
    print("3. Priority Scheduling")
    
    # Get user's algorithm choice with validation
    while True:
        try:
            choice = int(input("\nSelect algorithm (1-3): "))
            if 1 <= choice <= 3:
                break
            else:
                print("Please enter 1, 2, or 3.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    # Get process information from user
    processes = get_user_input()
    
    # Create a copy of processes for the algorithm (preserves original data)
    processes_copy = [Process(p.pid, p.arrival_time, p.burst_time, p.priority) 
                      for p in processes]
    
    # Execute the selected scheduling algorithm
    if choice == 1:
        # SJF Algorithm
        # Reset priorities (SJF doesn't use priorities)
        if any(p.priority != 0 for p in processes_copy):
            for p in processes_copy:
                p.priority = 0
        result = sjf_scheduling(processes_copy)
        print_table(result, "SHORTEST JOB FIRST (NON-PREEMPTIVE)")
        
    elif choice == 2:
        # FCFS Algorithm
        result = fcfs_scheduling(processes_copy)
        print_table(result, "FIRST COME FIRST SERVE")
        
    elif choice == 3:
        # Priority Scheduling Algorithm
        get_priority_input(processes_copy)  # Get priority values from user
        result = priority_scheduling(processes_copy)
        print_table(result, "PRIORITY SCHEDULING")
    
    print("\nSimulation completed successfully!")

# ============================================
# PROGRAM ENTRY POINT
# ============================================
# This ensures the program runs only when executed directly
# (not when imported as a module)
if __name__ == "__main__":
    main()