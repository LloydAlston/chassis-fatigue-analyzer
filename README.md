# Chassis Load Fatigue Analyzer

Rainflow-based fatigue damage estimation for vehicle chassis load data.

Implements:
- Rainflow cycle counting
- S–N curve (Basquin model)
- Miner’s Rule cumulative damage
- Remaining life estimation
- Time-series load analysis

---

## Project structure

chassis-fatigue-analyzer/
│
├── data/
├── src/
│   ├── generate_data.py
│   ├── fatigue_analysis.py
│   ├── plot_results.py
│
├── main.py
├── requirements.txt
└── README.md

---

## Installation

python3 -m venv venv  
source venv/bin/activate  
pip install -r requirements.txt  

---

## Run

python3 main.py  

---

## Output

Example terminal output:

Cycles counted: 3349  
Total fatigue damage: 0.493  
Finite: True  
Remaining life factor: 2.02  

---

## Theory

### Rainflow counting
Extracts load reversal cycles from time-series stress data.

### S–N curve (Basquin law)

Nf = A * S^-m

S = stress range  
Nf = cycles to failure  
A, m = material constants  

---

### Miner’s Rule

D = Σ (ni / Ni)

ni = applied cycles  
Ni = allowable cycles  
D = cumulative damage  

Failure condition:

D ≥ 1 → failure  
D < 1 → safe  

---

## Remaining life estimate

Life factor ≈ 1 / D  

---

## Dependencies

numpy  
pandas  
matplotlib  
rainflow  
scipy  

---

## Engineering scope

Vehicle chassis fatigue assessment  
Load spectrum reduction  
Structural durability estimation  
Signal-based fatigue analytics  