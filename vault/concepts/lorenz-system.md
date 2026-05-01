# Lorenz System

The Lorenz System is a system of three coupled, first-order, nonlinear ordinary differential equations derived by [[Edward Lorenz]] in 1963 as a simplified model of [[Rayleigh–Bénard Convection]]. It is the foundational example of continuous deterministic chaos, demonstrating that a fully deterministic, low-dimensional system can produce behavior that is bounded, aperiodic, and practically unpredictable.[^01-lorenz-1963-paper] [^03-lorenz-equations]

## History

Working as a meteorologist at MIT, Lorenz reduced the Navier–Stokes equations for atmospheric convection to just three variables. During a re-run of a simulation, he discovered that rounding initial conditions to three decimal places — instead of six — caused trajectories to diverge completely. This accidental experiment revealed [[Sensitive Dependence on Initial Conditions]], the property now synonymous with chaos.[^01-lorenz-1963-paper]

## Mathematical Definition

The equations are:

```
dx/dt = σ(y − x)
dy/dt = x(ρ − z) − y
dz/dt = xy − βz
```

The three variables represent, respectively, the rate of convective overturning, the horizontal temperature difference, and the deviation of the vertical temperature profile. The two nonlinear product terms (`xy` and `xz`) are the sole source of chaotic behavior.[^03-lorenz-equations]

The canonical parameters are **σ = 10** (Prandtl number), **ρ = 28** (Rayleigh number), and **β = 8/3** (geometric factor). Behavior varies with ρ: a [[Bifurcation|pitchfork bifurcation]] at ρ = 1 creates two new fixed points, and a subcritical Hopf bifurcation near ρ ≈ 24.74 destabilizes them, giving way to chaotic dynamics at ρ = 28.[^03-lorenz-equations] [^06-bifurcations-routes-to-chaos]

## The Lorenz Attractor

At the canonical parameters, trajectories converge onto the [[Lorenz Attractor]] — a [[Strange Attractor]] with a characteristic two-lobed butterfly shape and a [[Fractal Dimension]] of approximately 2.06. Trajectories remain bounded yet never repeat, spiraling between the two lobes unpredictably and forever.[^04-strange-attractors]

## Sensitive Dependence and Predictability

The largest [[Lyapunov Exponent]] of the Lorenz system at standard parameters is approximately 0.906, meaning small errors in initial conditions grow exponentially. This defines a finite [[Predictability Horizon]] beyond which forecasts become meaningless — the mathematical basis of Lorenz's argument that long-range weather forecasting is fundamentally limited.[^05-sensitive-dependence] The popular expression of this idea is the [[Butterfly Effect]].[^02-butterfly-effect]

## Significance

The Lorenz System showed for the first time that chaos requires neither randomness nor high dimensionality — three quadratic equations suffice. It remains the canonical pedagogical example in nonlinear dynamics and has influenced fields from meteorology and cardiology to cryptography.[^07-applications-of-chaos]

## See Also

- [[Lorenz Attractor]]
- [[Butterfly Effect]]
- [[Sensitive Dependence on Initial Conditions]]
- [[Strange Attractor]]
- [[Lyapunov Exponent]]

[^01-lorenz-1963-paper]: 01-lorenz-1963-paper.md
[^02-butterfly-effect]: 02-butterfly-effect.md
[^03-lorenz-equations]: 03-lorenz-equations.md
[^04-strange-attractors]: 04-strange-attractors.md
[^05-sensitive-dependence]: 05-sensitive-dependence.md
[^06-bifurcations-routes-to-chaos]: 06-bifurcations-routes-to-chaos.md
[^07-applications-of-chaos]: 07-applications-of-chaos.md