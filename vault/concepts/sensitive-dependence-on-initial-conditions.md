# Sensitive Dependence on Initial Conditions

Sensitive dependence on initial conditions (SDIC) is the defining property of chaotic dynamical systems whereby arbitrarily small differences between two initial states are amplified exponentially over time until the resulting trajectories become completely uncorrelated. It is the technical foundation of the [[Butterfly Effect]] and the primary reason long-range prediction fails in systems such as the atmosphere, even when the governing equations are fully known and deterministic.[^05-sensitive-dependence]

## History

The phenomenon was discovered operationally by [[Edward Lorenz]] in 1963 while re-running a simulation of atmospheric convection. Using rounded values from a printout — differing from the stored values by roughly one part in a thousand — he found that the two trajectories agreed briefly, then diverged completely. This accident revealed that determinism does not imply predictability, and it became the seed of modern chaos theory.[^01-lorenz-1963-paper]

## Mathematical Definition

A dynamical system has sensitive dependence on initial conditions if there exists some δ > 0 such that, for any initial state *x* and any arbitrarily small neighborhood of *x*, there exists a nearby point *y* and a time *t* at which the separation between the two trajectories exceeds δ.[^05-sensitive-dependence]

The rate of divergence is quantified by the [[Lyapunov Exponent]]. For trajectories with initial separation δ(0), the separation grows as:

```
|δ(t)| ≈ |δ(0)| · e^(λt)
```

A positive largest Lyapunov exponent (λ > 0) confirms chaos. For the [[Lorenz System]] at canonical parameters, λ ≈ 0.906, meaning an initial error of 10⁻⁶ grows to order 1 in roughly 15 time units.[^05-sensitive-dependence][^02-butterfly-effect]

## Predictability Horizon

SDIC imposes a hard [[Predictability Horizon]] on any chaotic system. Because errors grow exponentially, halving measurement precision buys only log(2)/λ additional time before forecasts become useless — not double the forecast window. Lorenz used this to argue that detailed weather prediction beyond approximately two weeks is fundamentally impossible regardless of model quality.[^05-sensitive-dependence]

## SDIC and Chaos

SDIC is necessary but not sufficient for chaos in the strict mathematical sense. Devaney's definition of chaos additionally requires topological mixing and a dense set of periodic orbits. In practice, however, SDIC — evidenced by a positive [[Lyapunov Exponent]] — is the property most directly measured and most commonly invoked.[^05-sensitive-dependence] Geometrically, SDIC is inseparable from the [[Strange Attractor]]: bounded, aperiodic motion forces trajectories to fold back repeatedly, producing the fractal layering visible in objects like the [[Lorenz Attractor]].[^04-strange-attractors]

## See Also

- [[Butterfly Effect]]
- [[Lyapunov Exponent]]
- [[Lorenz System]]
- [[Predictability Horizon]]
- [[Strange Attractor]]

[^01-lorenz-1963-paper]: 01-lorenz-1963-paper.md
[^02-butterfly-effect]: 02-butterfly-effect.md
[^04-strange-attractors]: 04-strange-attractors.md
[^05-sensitive-dependence]: 05-sensitive-dependence.md