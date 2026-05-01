# Sensitive Dependence on Initial Conditions

**Sensitive dependence on initial conditions** (SDIC) is the defining technical property of a chaotic dynamical system: arbitrarily small differences in starting state are amplified by the dynamics until, after enough time, the two trajectories have diverged completely. SDIC is the formal content behind the popular [[Butterfly Effect]] metaphor and was first identified clearly by [[Edward Lorenz]] in his 1963 study of the [[Lorenz Equations]]. [^01-lorenz-1963-paper.md] [^05-sensitive-dependence.md]

## Formal Definition

A dynamical system on a metric space has SDIC if there exists δ > 0 such that, for any initial state x and any neighborhood U of x, some y ∈ U eventually evolves to a distance greater than δ from the trajectory of x. In words: no matter how close you start two systems together, you can wait long enough for them to be observably different. [^05-sensitive-dependence.md]

## Quantitative Measure: Lyapunov Exponents

The standard quantitative measure of SDIC is the [[Lyapunov Exponent]]. Roughly, the largest Lyapunov exponent λ describes the average exponential rate of separation of nearby trajectories:

```
|δ(t)| ≈ |δ(0)| · e^(λt)
```

If λ > 0, the system is chaotic; if λ ≤ 0, it is not. For the Lorenz system at the canonical parameters σ = 10, ρ = 28, β = 8/3, the largest Lyapunov exponent is approximately **0.906** in inverse time units. [^05-sensitive-dependence.md]

## The Predictability Horizon

A direct practical consequence of SDIC is a hard limit on prediction. Because errors grow exponentially, halving the precision of an initial measurement only buys a fixed additional amount of predictable time — log(2)/λ. This is why Lorenz argued that no amount of investment in measurement or computation can extend detailed weather forecasts much beyond about two weeks: the atmosphere has a Lyapunov time of order days. [^05-sensitive-dependence.md] [^07-applications-of-chaos.md]

## SDIC vs. Chaos

SDIC is necessary for chaos but not sufficient on its own. Robert Devaney's influential definition of chaos requires three properties together: SDIC, topological mixing, and density of periodic orbits within the chaotic set. In everyday usage, however, SDIC is the property most often invoked when a system is called "chaotic," because it is the property most directly observed in numerical experiments and time series. [^05-sensitive-dependence.md]

## Common Misconceptions

SDIC does not imply randomness. The dynamics are fully deterministic — the same initial condition produces the same trajectory every time. SDIC also does not mean the system can do anything; chaotic trajectories remain bounded to their attractor (such as the [[Lorenz Attractor]]) and respect any conservation laws of the system. Chaos is *constrained* unpredictability. [^02-butterfly-effect.md]

## See Also

- [[Butterfly Effect]]
- [[Lyapunov Exponent]]
- [[Deterministic Chaos]]
- [[Lorenz Attractor]]
- [[Strange Attractor]]
