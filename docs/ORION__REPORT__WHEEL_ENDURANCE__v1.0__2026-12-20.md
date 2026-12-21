# 9Z | Can the residential wheel shed heat continuously?

L1 design study • 20 December 2026 • [9Y draft #351](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/351) at be00463d9f2bfed539a9e2176ccda0ca67b08476

## Decision for the layout

Reserve space on the rotating side for independent circulation paths, isolation at each sector boundary and distributed thermal storage. Carry a 30 second restoration trial into detailed design. Do not credit a standby pump until its power, valves, bypass and startup behavior are independent of the failed path. Keep access clear of both transfer terminals. A shared header is a common failure point.

At broadside Sun with 0.25 absorptance, the hot coolant header reached 300.654 K over 2,880 turns. With 30 seconds of lost flow every hour the first, second and last hourly peaks were 300.981, 301.097 and 301.216 K. The final header was 300.680 K. There is measurable carryover. This supports further design at this operating point only.

## Failure trials

Two hours, disturbance at minute 30, 305 K illustrative upper screen. Recovery means first return to within 0.5 K above the pre-event header after restoration. It does not imply the panels have re-equilibrated.

|Condition|Peak K|Time above baseline before first crossing of 305 K, measured from outage start|Recovery after restoration|
|---|---:|---:|---:|
|Sector 2 disconnected for 10 min|301.46|No crossing|19 min 12 s|
|Half circulation for 10 min|304.69|No crossing|65 min 48 s|
|Zero flow for 10 min|311.32|252 s|Beyond 80 min observation|
|Zero flow with half buffer|322.32|123 s|Beyond observation|
|Zero flow with double buffer|305.74|519 s|Beyond observation|
|Zero flow for 30 s|300.98|No crossing|14 s|

The 30 MJ/K header stores about 137 MJ between its pre-trip temperature and the screen. Even doubling it cannot cover ten minutes. At an assumed 4 kJ/kg/K, 30 MJ/K alone corresponds to 7.5 tonnes of fully coupled fluid. Demonstrate what remains thermally coupled when flow stops. Local equipment may overheat much earlier.

## Electrical and surface constraints

The 9Y 517.62 kW load includes existing transfer heating. For 25% cold load and cooling COP 5, lift takes 25.88 kW. Add 6 kW circulation and divide by 0.96 for upstream power. The inherited 43.58 kW reserve falls to 10.37 kW. The maximum cold fraction at this operating point is roughly 34.6%. At 40% the shortfall is 5.81 kW. COP 3 at 25% leaves a 7.60 kW shortfall. Those trials assume power is available solely to expose the deficit. Startup surge is unpriced.

With 0.40 absorptance the header crosses 305 K after 42 min 34 s without a failure. At 0.12 it drops to 292.50 K after two hours and is still cooling. Provide thermostatic bypass and establish a lower operating bound. No trial models automatic load shedding.

## Model and verification

Reuse 9Y broadside direct and infrared maps, rotating the actual terminal exclusions across them. Eight 45° sectors retain individual panel temperatures. Each second the common header receives the load and auxiliary heat including half the additional transfer losses. Each connected sector draws up to 85 kW at 12 kW/K positive header-to-panel difference. Half flow halves both conductance and cap. Each panel integrates this heat plus absorbed flux less 9Y emission scaled by (T/300 K)⁴. Panel capacity is 12 kJ/m²/K. Initial header and panel temperatures are 300 and 295 K. Isolated panels continue to radiate. Results contain end-of-turn header samples and stepwise peaks. First crossing times use elapsed run seconds in JSON.

The half-second trip repeat agrees within 0.02 K at every turn. Whole-system energy residual stays below 0.001 kJ. These checks cover arithmetic. The lumped model omits pipe transit time, pressure losses, source heat exchangers, individual compartment temperatures, varying COP, changing attitude, startup dynamics and simultaneous faults. No crew actors, live telemetry or changes to canon.

Run with NumPy from repository root.

    python tools/ORION__ANALYSIS__WHEEL_ENDURANCE__v1.0__2026-12-20.py
    python tests/ORION__TEST__WHEEL_ENDURANCE__v1.0__2026-12-20.py

Next design test — route two actual circuits around the 9X geometry, size line volumes and pressure drop, then repeat a blocked branch and loss of common power. Establish source temperature limits and hardware mass before closing thermal feasibility.
