#  Discount Allocation System for RedHealth

##  Approach

We use a two-level weighted allocation system:
1. **Hospitals** are allocated budget based on performance, revenue, ratings, and service quality.
2. **Agents** receive sub-allocations based on performance, retention, satisfaction, client metrics, and workload.

All values are normalized and bounded by min/max caps to ensure fairness.

##  Assumptions

- Input is collected interactively.
- Configurable logic is loaded from `config.json` (weights, feature ranges, discount limits).
- Normalization scales all metrics to [0, 1] range.
- Minimum and maximum allocation limits are respected at both hospital and agent levels.

##  How to Run

Ensure Python is installed and all files are in one directory.

```bash
python red_health_allocation.py
```

##  Test Cases

###  Normal Case (Multiple Hospitals and Agents)

**Input:**
- 3 Hospitals, each with 3 Agents
- Diverse performance metrics

**Expected Output:**
- Hospital-level allocation based on combined metrics
- Agent-level allocation proportionally from hospital share
- Final output includes summary and JSON structure

**Sample Output Excerpt:**
```
Agent H2_A1 → ₹106711.63
Justification: Agent H2_A1 has performance (90.0), retention (80.0%), satisfaction (70.0), upselling rate (80.0%), 55.0 months of experience, workload complexity (4.0).
...
Agent H3_A3 → ₹20146.55
Justification: Agent H3_A3 has performance (20.0), retention (39.0%), satisfaction (40.0), upselling rate (45.0%), 12.0 months of experience, workload complexity (2.0).
```

###  All-Same Scores Case

**Input:**
- All hospitals and agents have identical scores

**Expected Output:**
- Equal allocation among all hospitals
- Equal distribution to each agent within their hospital

###  Rounding Edge Case

**Input:**
- Values that push boundaries of rounding (e.g., 1 agent, 1 hospital, extreme scores)

**Expected Output:**
- Allocation properly rounded
- Does not exceed total kitty or violate min/max rules