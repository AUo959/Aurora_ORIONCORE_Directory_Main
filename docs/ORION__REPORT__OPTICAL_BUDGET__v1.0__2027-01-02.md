# Orion 10T | A finite optical update budget

L1 proposal · 2 January 2027 · [Interactive comparison](ORION__MODEL__OPTICAL_BUDGET__v1.0__2027-01-02.html) · [Replay data](../catalog/ORION__RESULTS__OPTICAL_BUDGET__v1.0__2027-01-02.json)

**Keep the uniform layout for the moving crossing. Test selective refinement on stable structure.** No strategy was accurate on every requested ray. The apparent electrical fit follows from the imposed write ceiling. Actual power remains unresolved.

## Evidence and design

This draft imports [10S #447](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/447) at f5fd54dec505a575b8f88b60581faf99a71f714c as an offline research dependency. It reuses its disks, glossy highlights, wall, moving light, two opposing synthetic walkers, two eyes each, and 36 × 20 exit patch. The 10P load function is reached through 10S. No live observation, tracking, physical measurements or canon change.

1. **Ceiling.** Preload 45,360 slots. The 10P trial permits 56,407 further writes over 90 transitions. Dividing evenly gives 626 per transition, leaving 67 unused. Also test 200. Startup needs separate provisioning. This is a one-second average converted into a scheduling rule.
2. **Persistence.** Keep every slot at its original direction for the whole run. Compare stored RGB and depth to the current target. A combined update costs one write. This assumption favors both strategies.
3. **Allocation.** Both layouts use 21 horizontal samples per exit per height at three heights. Uniform uses equal spacing. The alternative keeps 11 anchors and adds ten midpoints or quarter points. At frame zero, accumulate absolute adjacent maximum-channel differences over 80 intervals and add 512 per visible depth boundary. Rank midpoint by band total and quarter points by half total. Break ties in coordinate generation order.
4. **Visibility.** Only the nearest layer contributes to that ranking. No future trajectory or observer location is given to the allocator. At every tick prioritize changed depth by 512, add maximum RGB change and 16 per consecutive dirty frame, with stable index ties. Pending writes always target the latest state.
5. **Reveals.** A reveal starts when the exact reference at an eye and exit becomes farther. Count the first correct layer before another layer change, departure or end of run. Delay measures frames until that match. Colour may still be wrong. Outside requests cannot start a reveal.
6. **Light.** The inherited directional highlight and wall band test colour sensitivity. Neither models full reflection transport. Mean absolute error uses displayed RGB channels only.
7. **Coverage.** Compare the extended walk in a 1.6 m strip with a preconfigured 2 m strip. Height remains 80 mm. No live expansion or steering cost is assumed.
8. **Saturation.** Pending slots remain unavailable until correct or until their old value becomes current again. Nearest-address errors are separately counted against direct rays. No silent substitution outside coverage.
9. **Research validity.** Unavailable, incorrect and correct samples are distinct. A current slot can still represent a wrong surface between directions. The reference evaluator detects this offline. Do not authorize scientific use on freshness alone.
10. **Cost.** Both arms have identical storage and write limits. The reference recomputes all 45,360 target values each tick. The model omits comparison, masking, sorting, extra control and memory power. No compute-time or hardware guarantee follows.

## Results

Across 262,080 requested samples per run. U is uniform and E is edge plus colour. Wrong surfaces exclude unavailable samples.

| Trial | Layout | Writes after fill | Unavailable | Wrong shown | RGB error / 255 | Immediate / delayed / unresolved reveals |
|---|---|---:|---:|---:|---:|---|
| Crossing 626 | U | 19,654 | 0 | 2,041 | 6.50 | 391 / 235 / 9 |
| Crossing 626 | E | 20,212 | 0 | 2,395 | 7.00 | 400 / 226 / 9 |
| Crossing 200 | U | 18,000 | 4,452 | 1,316 | 6.39 | 121 / 458 / 56 |
| Crossing 200 | E | 18,000 | 6,354 | 1,324 | 6.83 | 83 / 479 / 73 |
| Light 626 | U | 41,462 | 0 | 1,616 | 6.94 | 74 / 54 / 3 |
| Light 626 | E | 41,755 | 264 | 1,072 | 7.53 | 75 / 55 / 1 |
| Light 200 | U | 18,000 | 27,697 | 1,452 | 6.76 | 59 / 64 / 8 |
| Light 200 | E | 18,000 | 29,328 | 946 | 7.30 | 55 / 68 / 8 |
| Static overlap, either cap | U | 0 | 0 | 1,616 | 6.48 | 74 / 54 / 3 |
| Static overlap, either cap | E | 0 | 0 | 1,072 | 6.68 | 75 / 55 / 1 |

At 626 the uniform crossing reproduces 10S exactly. It peaks at 255 writes and the refined layout at 492. The longest resolved delays are 5 and 10 frames (56 and 111 ms). At 200 they rise to 18 and 21 frames. The tighter cap lowers the apparent wrong count by withholding data. For uniform crossing the combined missing or wrong count rises from 2,041 to 5,768. Static refinement cuts wrong surfaces by 33.7% but worsens colour. Its initial allocation becomes less useful when the disks move.

The extended walk at 626 leaves 57,600 unavailable samples in either narrow layout. Preallocating the wider strip removes those gaps but raises uniform mean error from 6.49 on the supported subset to 7.46 across all requests. The wider uniform and refined fields show 2,417 and 2,985 wrong surfaces respectively. Different denominators prevent a direct quality comparison to the narrow subset.

The conditional 18 MW allocation yields 17.98917 MW uniform and 17.98933 MW refined for crossing at 626. The moving light gives 17.99560 and 17.99568 MW. These are extrapolations at 10 pJ per write with inherited bridge and shell loads. The few remaining kW cannot be assigned to unmeasured overhead without evidence.

## Next experiment

10U should permit limited retargeting only when predicted improvement across several frames covers its cost. Reserve writes for changed geometry first, then compare expected colour and reveal gains with holding the current slots. Test unannounced motion and charge for reallocating the strip while occupied. Report missing and incorrect samples together as well as separately.

Run python tools/ORION__ANALYSIS__OPTICAL_BUDGET__v1.0__2027-01-02.py and python tests/ORION__TEST__OPTICAL_BUDGET__v1.0__2027-01-02.py from the draft checkout.
