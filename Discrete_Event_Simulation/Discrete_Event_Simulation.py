import heapq
import random
import math
from datetime import datetime


class SingleServerQueueSimulation:

    def __init__(self, arrival_rate, service_rate, n_customers, random_seed=None):
        self.arrival_rate = arrival_rate
        self.service_rate = service_rate
        self.n_customers = n_customers

        self.rng = random.Random(random_seed)

        # State variables
        self.server_busy = False
        self.queue = []
        self.queue_length = 0

        # Time variables
        self.clock = 0.0
        self.last_event_time = 0.0

        # Event list (priority queue)
        self.event_list = []

        # Statistics
        self.num_delayed = 0
        self.total_delay = 0.0
        self.area_under_Q = 0.0
        self.area_under_B = 0.0
        self.all_delays = []

    # =============================
    # RANDOM TIME GENERATORS
    # =============================
    def generate_interarrival_time(self):
        return self.rng.expovariate(self.arrival_rate)

    def generate_service_time(self):
        return self.rng.expovariate(self.service_rate)

    # =============================
    # INITIALIZATION
    # =============================
    def initialize(self):
        self.server_busy = False
        self.queue = []
        self.queue_length = 0

        self.clock = 0.0
        self.last_event_time = 0.0

        self.num_delayed = 0
        self.total_delay = 0.0
        self.area_under_Q = 0.0
        self.area_under_B = 0.0
        self.all_delays = []

        # First event
        first_arrival = self.generate_interarrival_time()
        self.event_list = [(first_arrival, 'arrival')]

    # =============================
    def update_area_accumulators(self):
        time_passed = self.clock - self.last_event_time
        self.area_under_Q += self.queue_length * time_passed
        self.area_under_B += (1 if self.server_busy else 0) * time_passed
        self.last_event_time = self.clock

    # =============================
    # ARRIVAL EVENT
    # =============================
    def handle_arrival(self):
        arrival_time = self.clock
        self.update_area_accumulators()

        if not self.server_busy:
            self.server_busy = True
            delay = 0.0

            self.num_delayed += 1
            self.total_delay += delay
            self.all_delays.append(delay)

            service_time = self.generate_service_time()
            heapq.heappush(self.event_list,
                           (self.clock + service_time, 'departure'))

        else:
            self.queue.append(arrival_time)
            self.queue_length = len(self.queue)

        # Schedule next arrival
        next_arrival = self.clock + self.generate_interarrival_time()
        heapq.heappush(self.event_list, (next_arrival, 'arrival'))

    # =============================
    # DEPARTURE EVENT
    # =============================
    def handle_departure(self):
        self.update_area_accumulators()

        if self.queue:
            arrival_time = self.queue.pop(0)
            self.queue_length = len(self.queue)

            delay = self.clock - arrival_time
            self.num_delayed += 1
            self.total_delay += delay
            self.all_delays.append(delay)

            service_time = self.generate_service_time()
            heapq.heappush(self.event_list,
                           (self.clock + service_time, 'departure'))

        else:
            self.server_busy = False

    # =============================
    # RUN SIMULATION
    # =============================
    def run(self):
        self.initialize()

        while self.num_delayed < self.n_customers:
            event_time, event_type = heapq.heappop(self.event_list)
            self.clock = event_time

            if event_type == 'arrival':
                self.handle_arrival()
            else:
                self.handle_departure()

        self.update_area_accumulators()

        total_time = self.clock

        avg_delay = self.total_delay / self.num_delayed
        avg_queue = self.area_under_Q / total_time
        utilization = self.area_under_B / total_time

        return {
            "total_time": total_time,
            "avg_delay": avg_delay,
            "avg_queue": avg_queue,
            "utilization": utilization,
            "customers": self.n_customers
        }


# =====================================================
# READ INPUT FILE
# =====================================================
def read_input_file(filename):
    params = {
        "arrival_rate": 0.8,
        "service_rate": 1.0,
        "n_customers": 100,
        "random_seed": None
    }

    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if "=" in line and not line.startswith("#"):
                    key, value = line.split("=")
                    key = key.strip()
                    value = value.strip()

                    if key == "arrival_rate":
                        params[key] = float(value)
                    elif key == "service_rate":
                        params[key] = float(value)
                    elif key == "n_customers":
                        params[key] = int(value)
                    elif key == "random_seed":
                        params[key] = None if value == "None" else int(value)

    except FileNotFoundError:
        print("params.txt not found. Creating default file...")
        create_default_input_file(filename)

    return params


# =====================================================
# CREATE DEFAULT INPUT FILE
# =====================================================
def create_default_input_file(filename):
    with open(filename, "w") as f:
        f.write("""# Simulation Parameters
arrival_rate = 0.8
service_rate = 1.0
n_customers = 100
random_seed = None
""")


# =====================================================
# WRITE OUTPUT FILE
# =====================================================
def write_output_file(filename, results):
    with open(filename, "w") as f:
        f.write("===== SIMULATION RESULTS =====\n\n")
        f.write(f"Run Time: {datetime.now()}\n\n")

        f.write("Input:\n")
        f.write(f"Customers: {results['customers']}\n\n")

        f.write("Output:\n")
        f.write(f"Total Time: {results['total_time']:.4f}\n")
        f.write(f"Average Delay: {results['avg_delay']:.4f}\n")
        f.write(f"Average Queue Length: {results['avg_queue']:.4f}\n")
        f.write(f"Utilization: {results['utilization']:.4f}\n")

    print(f"Results written to {filename}")


# =====================================================
# MAIN PROGRAM
# =====================================================
if __name__ == "__main__":

    INFILE = "params.txt"
    OUTFILE = "results.txt"

    print("Reading input file...")
    params = read_input_file(INFILE)

    print(f"Customers: {params['n_customers']}")

    sim = SingleServerQueueSimulation(
        params["arrival_rate"],
        params["service_rate"],
        params["n_customers"],
        params["random_seed"]
    )

    print("Running simulation...")
    results = sim.run()

    print("Writing results...")
    write_output_file(OUTFILE, results)

    print("Done!")
