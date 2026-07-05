# Simulation & Modelling Implementations

This repository contains three distinct simulation implementations demonstrating core concepts in stochastic modelling, discrete-event simulation, and visual agent-based modelling.

---

## 📊 1. Die Roll Simulation

**Purpose**: Demonstrates Monte Carlo simulation and the Law of Large Numbers through repeated die rolls.

**Key Concepts**:
- Random variate generation (continuous uniform → discrete categorical)
- Inverse transform method for discrete distributions
- Empirical vs. theoretical probability comparison

**Implementation Highlights**:
- Generates 1000 simulated die rolls using `random.random()`
- Maps `[0,1)` intervals to six equal-probability faces
- Computes empirical frequencies and percentages
- Compares observed counts against theoretical expectation (`rolls/6`)

**Learning Outcomes**:
- Understanding pseudo-random number generation
- Visualising convergence to theoretical probabilities
- Basic Monte Carlo principles

---

## ⏱️ 2. Single-Server Queue Simulation (M/M/1)

**Purpose**: Implements a discrete-event simulation of an M/M/1 queueing system to estimate performance metrics.

**Key Concepts**:
- Discrete-event simulation (DES)
- Event-scheduling approach
- Continuous-time statistics (area-under-curve method)
- Poisson arrival process and exponential service times

**Implementation Highlights**:
- Event-driven with `heapq` priority queue
- Tracks arrival and departure events
- Maintains accumulators for time-weighted averages
- Calculates: average delay, average queue length, server utilisation
- Reads parameters from `params.txt`, writes results to `results.txt`

**Performance Measures**:
- **Average Delay**
- **Average Queue Length**
- **Server Utilisation**

**Learning Outcomes**:
- Understanding stochastic processes (Poisson, exponential)
- Event-oriented vs. time-stepped simulation
- Statistical accumulation in terminating simulations

---

## 🚗 3. Vehicle Drawing Simulation

**Purpose**: Visual simulation demonstrating object-oriented modelling with stochastic attribute generation.

**Key Concepts**:
- Object-oriented modelling and inheritance
- Stochastic attribute generation
- Hierarchical visual composition
- User-interactive parameter exploration

**Implementation Highlights**:
- Base `Vehicle` class with random attributes (make, year, mileage, price, capacity)
- Three specialised subclasses: `Sedan`, `Truck`, `SUV`
- Each subclass implements custom drawing logic
- GUI with Tkinter for interactive vehicle spawning
- Random scaling (0.8–1.4×) and colour variation
- Decorative environment (road, grass, flowers)

**Visual Attributes**:
| Vehicle | Width | Height | Wheel Span | Distinct Features |
|---------|-------|--------|------------|-------------------|
| Sedan | 160×size | 35×size | 90×size | Sloped roofline |
| Truck | 180×size | 45×size | 120×size | Separate cabin + bed |
| SUV | 170×size | 75×size | 100×size | Tall body, 3 windows |

**Learning Outcomes**:
- Abstraction and encapsulation in modelling
- Parameterisation and scalability
- Visual validation of model components
- Stochastic population generation

---

## 🛠️ Technologies Used

- **Python 3.x**
- **Libraries**:
  - `random` – random variate generation
  - `math` – mathematical operations
  - `heapq` – priority queue for event scheduling
  - `tkinter` – GUI and canvas rendering
  - `datetime` – timestamping

---

## 📁 Repository Structure

```
├── die_roll.py              # Die roll simulation
├── single_server_queue.py   # M/M/1 queue simulation
├── vehicles.py              # Vehicle class definitions
├── car_truck_suv.py         # Vehicle drawing GUI application
├── params.txt               # Queue simulation parameters
└── results.txt              # Queue simulation output
```

---

## 🎯 Pedagogical Value

This repository serves as a comprehensive introduction to:

| Simulation Type | Core Concept | Application Area |
|-----------------|--------------|------------------|
| Die Roll | Monte Carlo methods | Probability theory |
| Queue (DES) | Stochastic processes | Operations research, performance analysis |
| Vehicle Drawing | Object-oriented modelling | Visualisation, agent-based modelling |

Each implementation builds on the others, progressing from:
1. **Basic random variate generation** → 
2. **Stochastic process simulation** → 
3. **Visual agent representation**

---

## 🚀 Getting Started

```bash
# Run die roll simulation
python die_roll.py

# Run queue simulation (uses params.txt)
python single_server_queue.py

# Run vehicle drawing GUI
python car_truck_suv.py
```

---

## 📊 Example Queue Simulation Output

```
Simulation Results
------------------
Total Time:         125.4321
Average Delay:      4.8765
Average Queue:      3.2100
Utilisation:        0.7980
Customers:          100
```

---

## 🤝 Contributing

Feel free to extend these implementations with:
- Confidence intervals (multiple replications)
- Warm-up periods and steady-state analysis
- Additional vehicle types
- Animation and movement
- Statistical hypothesis testing

