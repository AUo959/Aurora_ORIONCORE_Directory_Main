# P7 pneumatic engine: which latency model is canonical (2026-12-27)

- Queue item: `p7-external-latency-divergence`
- Source: `archives/recovered_prototypes/biological_pneumatic_engine/` (frozen prototype and its behavior inventory, item 7)
- Targets (committed, from `pneumatic_validation_metrics.csv`): latency under 10 ms, efficiency over 0.85
- Authority: engineering record for any future migration. No code routes to this engine today, so nothing changes at runtime.

## Decision

The canonical latency model is the prototype's **pressure-differential model with a dimensionless flow term**: the complexity penalty uses flow divided by the input pressure scale (`Σ|flow| · viscosity / P₀`). Neither of the two current forms is canonical as it stands:

- The **external prototype** fails its own targets because its penalty, `0.3 · Σ|flow|` with `flow = ΔP / viscosity`, grows with the units of the input pressure. At the default pressure of 100 and viscosity of 0.1, the penalty alone is over 200 ms.
- The **pdp_v2_mvp fallback** meets the targets, but the inventory records that it drives the gradient from attention values instead of node pressures. That makes it a different model from the one the whitepaper and the prototype describe, so passing the targets does not make it the same engine.

Retuning the constants hides the unit problem instead of fixing it. Viscosity 10 passes at the default pressure (7.5 ms, efficiency 0.850) and then fails again for larger inputs. The dimensionless term passes at every pressure scale and keeps the pressure-differential driver.

## Evidence

The table below comes from a stand-alone reimplementation of the prototype's documented equations (inventory sections 3 and 5): 5 nodes, attention 1.0, 10 steps of dt 0.01, breathing phase 0. I did not run the frozen prototype or the fallback itself.

| Model | Input pressure | Viscosity | Latency (ms) | Efficiency | Targets |
| --- | --- | --- | --- | --- | --- |
| External, as written | 100 | 0.1 | 220.0 | 0.000 | fail |
| External, as written | 100 | 1.0 | 33.3 | 0.333 | fail |
| External, retuned viscosity | 100 | 10 | 7.5 | 0.850 | latency passes, efficiency at the line |
| Dimensionless flow | 10 | 0.1 | 4.7 | 0.906 | pass |
| Dimensionless flow | 100 | 0.1 | 4.7 | 0.906 | pass |
| Dimensionless flow | 1000 | 0.1 | 4.7 | 0.906 | pass |
| Fallback (inventory, 2026-07-10 run) | 100 | n/a | 5.2 to 5.5 | about 0.89 | pass |

The inventory's own run of the prototype recorded about 202 ms. The reimplementation gives 220 ms. Both fail by a factor of about 20, so the decision does not depend on the difference, but the gap is unexplained. One run of the frozen prototype would settle it.

## Limits

- The pdp_v2_mvp source (`projects/Aurora_New_11_9/04_DEVELOPMENT/Python_Modules/pdp_v2_mvp/`) lives only in the owner's local clone and is not in any repository, so its numbers come from the inventory and are not re-measured here.
- The archive copy stays frozen. Any migration to CloudBank starts from the behavior inventory, applies this flow term, and keeps the committed targets as tests.

## Reproduction

```python
import math

def latency(pressure=100.0, viscosity=0.1, n=5, steps=10, dt=0.01, k=0.3, dimensionless=False):
    p, flow = [pressure] + [0.0] * (n - 1), [0.0] * (n - 1)
    for _ in range(steps):
        for i in range(n - 1):
            flow[i] = (p[i] - p[i + 1]) / viscosity          # attention factor 1.0
            p[i] -= flow[i] * dt * 0.5
            p[i + 1] += flow[i] * dt * 0.5
    total = sum(abs(f) for f in flow) * (viscosity / pressure if dimensionless else 1.0)
    ms = max(5.0 + k * total - 0.5 * math.cos(0.0), 2.0)
    return round(ms, 3), round(max(1 - ms / 50, 0.0), 4)
```
