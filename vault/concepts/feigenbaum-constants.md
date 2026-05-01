# Feigenbaum Constants

The **Feigenbaum constants** are two universal real numbers, δ ≈ 4.6692 and α ≈ 2.5029, that govern the geometric structure of the [[Period-Doubling Cascade]] in a wide class of nonlinear dynamical systems. They were discovered by physicist Mitchell Feigenbaum in 1975 and represent one of the most striking examples of universality in nonlinear dynamics. [^06-bifurcations-routes-to-chaos.md]

## The Two Constants

- **δ ≈ 4.66920160910299…** is the limiting ratio of successive parameter intervals between [[Bifurcation]]s in a period-doubling cascade. If r_n denotes the parameter value at which the period-2ⁿ orbit becomes unstable, then:

```
δ = lim_{n→∞} (r_n − r_{n−1}) / (r_{n+1} − r_n)
```

- **α ≈ 2.50290787509589…** describes the corresponding geometric self-similarity in *state space* — the ratio of widths of successive sub-bands of the resulting fractal set.

## Universality

The remarkable property of these constants is that they are not specific to any one system. Any one-dimensional iterated map with a single quadratic-like maximum produces the same δ and α — including the [[Logistic Map|logistic map]], the sine map x_{n+1} = a·sin(π·x_n), the cosine map, and many others. More striking still, the same constants appear in the period-doubling cascades of physical systems that bear no apparent resemblance to one-dimensional maps:

- convecting fluids near the onset of turbulence
- oscillating chemical reactions (e.g. the Belousov–Zhabotinsky reaction)
- driven nonlinear electronic circuits
- some laser systems

The class of systems sharing the constants is now known as the **Feigenbaum universality class**. [^06-bifurcations-routes-to-chaos.md]

## Why They Are Universal

The deep reason is a renormalization-group argument. Near the accumulation point of the cascade, zooming in on the structure of the map and rescaling produces a transformation that has a fixed point as an operator on the space of maps. The eigenvalues of the linearization of this operator at its fixed point are precisely δ and α — and because the fixed point is the same for all maps in the universality class, the eigenvalues are the same too.

This is mathematically analogous to the renormalization-group treatment of critical phenomena in statistical physics, and it placed nonlinear dynamics on rigorous footing as a science with universal quantitative predictions. [^06-bifurcations-routes-to-chaos.md]

## Significance

Before Feigenbaum, chaos was widely viewed as a collection of pathological examples without unifying structure. The discovery that completely different systems share *exactly the same numerical constants* in their route to chaos showed that nonlinear dynamics has universal mathematical content as deep as that found anywhere else in physics. The constants are now standard reference values, computed to hundreds of decimal places, and Feigenbaum's argument is a textbook example of how renormalization-group thinking applies beyond statistical mechanics.

## See Also

- [[Period-Doubling Cascade]]
- [[Bifurcation]]
- [[Deterministic Chaos]]
- [[Strange Attractor]]
- [[Sensitive Dependence on Initial Conditions]]
