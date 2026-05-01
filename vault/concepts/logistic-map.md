# Logistic Map

The **logistic map** is a one-dimensional iterated map of the unit interval, defined by:

```
x_{n+1} = r · x_n · (1 − x_n)
```

with parameter r typically taken between 0 and 4. Despite its extreme simplicity — a single quadratic, a single parameter — it is the canonical pedagogical example of how complex chaotic behavior can arise from very simple deterministic rules. It is also the system in which the [[Period-Doubling Cascade]] and the universal [[Feigenbaum Constants]] were first studied in detail. [^06-bifurcations-routes-to-chaos.md]

## Origin

The map was popularized as a simple model of population growth: x_n is the population in generation n, scaled to lie between 0 and 1, and r controls the per-capita growth rate. The term `r·x_n` produces growth, and the term `(1 − x_n)` produces a saturation effect when the population gets large. The biologist Robert May championed the map in a hugely influential 1976 *Nature* article ("Simple mathematical models with very complicated dynamics") that brought chaotic behavior in iterated maps to wide attention.

## Behavior as r Varies

The logistic map walks through nearly every kind of long-term behavior a 1D system can have, just by tuning a single parameter:

| Parameter range | Behavior |
|---|---|
| 0 < r < 1 | x → 0 (extinction) |
| 1 < r < 3 | stable fixed point at x = 1 − 1/r |
| 3 ≤ r < 3.4495… | stable period-2 orbit |
| 3.4495… ≤ r < 3.5441… | period-4 |
| 3.5441… ≤ r < 3.5644… | period-8 |
| … | period-16, 32, 64, … |
| r ≥ 3.5699… | chaotic regime, interrupted by periodic windows |
| r = 4 | fully chaotic, ergodic on [0, 1] |

The cascade of [[Bifurcation]]s leading up to r ≈ 3.5699 is the [[Period-Doubling Cascade]], with successive bifurcation intervals shrinking by the [[Feigenbaum Constants|Feigenbaum constant]] δ ≈ 4.6692. [^06-bifurcations-routes-to-chaos.md]

## Periodic Windows in the Chaotic Regime

Above the accumulation point, the chaotic regime is not uniform — it contains "windows" of regular behavior. The most prominent is a wide period-3 window starting near r ≈ 3.828, which opens via a saddle-node [[Bifurcation]] and immediately starts its own period-doubling cascade (period 3 → 6 → 12 → …) governed by the same Feigenbaum constants. The presence of a period-3 orbit, by Sharkovsky's theorem, implies orbits of every other period exist somewhere in the system — a result sometimes loosely summarized as "period three implies chaos."

## Why It Matters

The logistic map is important out of all proportion to its simplicity. It demonstrates that:

- [[Deterministic Chaos]] does not require many degrees of freedom — one is enough.
- The route to chaos has universal structure (the [[Feigenbaum Constants]]).
- Even iterated maps far simpler than continuous flows like the [[Lorenz Equations]] can capture the qualitative essence of chaos.

For these reasons it is the system most often used to introduce chaos in textbooks and lectures, and the system in which the deepest theoretical results — universality, renormalization, symbolic dynamics — were first proved. [^06-bifurcations-routes-to-chaos.md]

## See Also

- [[Period-Doubling Cascade]]
- [[Feigenbaum Constants]]
- [[Bifurcation]]
- [[Deterministic Chaos]]
- [[Sensitive Dependence on Initial Conditions]]
