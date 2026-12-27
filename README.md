# Radial feeder data

This package contains a balanced, 49-node simulation model reconstructed from a local low-voltage feeder study in Teshie–Nungua, Ghana. It contains no field measurements. Native ETAP files, protection reports, MATLAB workbooks and search algorithms are excluded. The benchmark layouts are fixed inputs.

## Reproduce the numerical results

Use Python 3.12 in a fresh environment. Run these commands in the extracted directory.

```sh
python -m pip install -r requirements.txt
python run.py
```

The run regenerates layouts.csv and capacity.csv, creates six PDF plots and ten temporary NumPy arrays, and prints numerical diagnostics. It overwrites prior generated results. Only feeder.csv is needed as input. The tested versions are Python 3.12.16, NumPy 2.3.5 and Matplotlib 3.10.8.

## Files and units

- feeder.csv uses zero-based row indices excluding the header. Bus2 is the source at index 0 with a self-reference. Bus3 is the transformer secondary at index 1. Each parent is a row index. The kW and kvar columns are inferred fixed background loads. The last six columns contain reported per-unit voltage magnitudes. GA and PSO refer to the two benchmark layouts.
- study.py sets impedances, charger counts, layout order and scenarios. It evaluates complex voltages from a flat start. Each run array contains, in order, minimum voltage in per unit, active loss in kW, charger input in kW, transformer input in kVA, largest secondary current in amperes and the zero-based index of the minimum-voltage node.
- layouts.csv contains 48,645 unique rows. The two double sites carry two units each and the single site carries one. Moves count units displaced from B3/2, B5, C7/5, C8 and C9/3. Each pass flag requires a minimum voltage of 0.95 per unit, transformer input no greater than 476 kVA and line currents no greater than 230 A. The ninePass flag requires every case except 7. vZ, vI and vP are the minimum voltages in cases 0, 1 and 2. inputZkW and lossPkW are the case 0 charger input and case 2 network loss.
- capacity.csv gives aggregate kW intervals at the adverse corner. Each budget includes layouts with at most that many moves. The final three columns give one lower-endpoint layout. Rounds count upper-endpoint exclusion sweeps. Witnesses count surviving layouts at the lower endpoint.
- results.py generates the layout table. bounds.py checks nominal decisions with squared branch currents. access.py relaxes the site count for zero to two moves. capacity.py uses bisection and checks both endpoints for each budget. diagnose.py prints scenario and profile statistics. plots.py draws the figures.

## Cases

| Index | Charger law | Power factor | Background multiplier | Transformer impedance |
|---|---|---|---|---|
|0|Impedance|0.98|1|4%|
|1|Current|0.98|1|4%|
|2|Power|0.98|1|4%|
|3|Power|0.95|1|4%|
|4|Power|1|1|4%|
|5|Power|0.98|1.2|4%|
|6|Power|0.98|1|5.75%|
|7|Power|0.95|1.2|5.75%|
|8|Impedance|0.95|1|4%|
|9|Impedance|1|1|4%|

Power factors below unity are lagging. Each unit has a nominal grid-side input of 22 kW. The capacity calculation varies that rating uniformly. Expected pass counts in index order are 2531, 2220, 1752, 864, 4278, 286, 228, 0, 1752 and 6034. The nominal paired comparison gives 779 impedance passes excluded at fixed power. Numerical precision describes the simulation only.
