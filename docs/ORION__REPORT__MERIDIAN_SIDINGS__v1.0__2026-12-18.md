# Meridian 9I · Selective axial sidings

[Comparison](./ORION__MODEL__MERIDIAN_SIDINGS__v1.0__2026-12-18.html) · [Model](../tools/ORION__ANALYSIS__MERIDIAN_SIDINGS__v1.0__2026-12-18.py) · [Results](../catalog/ORION__RESULTS__MERIDIAN_SIDINGS__v1.0__2026-12-18.json) · [Tests](../tests/ORION__TEST__MERIDIAN_SIDINGS__v1.0__2026-12-18.py)

Offline on #305 at 272d83d86a3adc1b8093acedf7b82922485ef714. Keep paired circulation for predictable short stops. Study selective withdrawal for a known long service or immobilized passenger exchange. Retain split planes as the independent timing reference.

## Where can a car wait?

An inward pocket encounters the 10 m bearing. A stationary outward pocket at the spoke plane risks a rotating spoke strike. Move the entire 4.6 m captured carriage axially on a powered transfer table at zero angular speed. Put one pocket forward and the opposite one aft. Offset 5.2 m clears the ring envelope by 0.6 m. The parked end reaches 7.5 m, crossing the old 6 m lobby face by 1.5 m. Move the face to 8.4 m to restore 0.9 m connector space. Reserve both sides locally. The axial extent between the two far ends is 15 m at opposite azimuths. This does not prove a fit inside the 8 m wheel.

The hardest interface is the ordinary stop. With the car on the ring, passengers must cross 6.1 m to the new lobby face. Propose an enclosed retractable bridge through the empty pocket. A stored bridge cannot occupy the transfer table sweep. Withdraw and verify the bridge before shifting. A parked car needs only a short connector. Existing dwell estimates include all pressure and connector operations by assumption. Test actual cycle times before claiming the ordinary 75 s result.

## One exchange

Use 9H's 13 m radius, 2 rpm and 15 s ramps. Predict service requirements before choosing the switch. Matching return slots use paired operation. Otherwise hold the fast carriage opposite while the slower carriage withdraws in 20 s, including table reset and guide proof. Both stationary landings can operate separately. The fast carriage takes its next eligible spoke. Require the entire carriage to vacate the annulus into a spoke receiver, assumed 10 s after rejoin. A capsule leaving its cradle behind fails this test. Reinsertion takes another 20 s after both dwell and clearance. Lock the ring against other traffic until the second departure. The model does not grant continuous circulation.

| A / B minimum service seconds | Paired return | Split return | Selective return |
|---|---|---|---|
| 30 / 30 | 75 / 75 | 75 / 75 | 75 / 75 |
| 46 / 30 | 105 / 105 | 105 / 75 | 135 / 75 |
| 120 / 30 | 165 / 165 | 165 / 75 | 195 / 75 |
| A held / 30 | both held | held / 75 | held / 75 |

For the one-second overrun total return time is unchanged versus paired. For 120 seconds the fast car saves 90 s and the slow car loses 30 s. Rejoin time is neither passenger arrival nor network throughput. Unknown exit clearance keeps the slow car parked. A switch jam before guide proof holds both. These are fault assumptions, not a certified controller.

## Decision

Prove the 6.1 m bridge, physically clearable carriage, latch and pressure sequence, support loads and rescue access before choosing sidings. The original two-car trial cannot establish extra medical reserve capacity, storage for a third car or routing to another wheel. Test those only after resolving physical clearance and shared failure paths. Run study and tests in the 9H environment. No deployment or canon changes.
