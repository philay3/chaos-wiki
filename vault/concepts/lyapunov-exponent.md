# Lyapunov Exponent

A **Lyapunov exponent** is a quantitative measure of the average rate at which nearby trajectories in a dynamical system diverge or converge exponentially over time. A system with a positive largest Lyapunov exponent exhibits [[Sensitive Dependence on Initial Conditions]] and is classified as chaotic; a zero or negative value indicates non-chaotic behavior. The full spectrum of Lyapunov exponents characterizes how a small volume in phase space stretches and contracts along different directions.[^05-sensitive-dependence]

## Mathematical Definition

For two trajectories separated by an infinitesimal distance δ(0) at time zero, the separation evolves approximately as:

```
|δ(t)| ≈ |δ(0)| · e^(λt)
```

where λ is the largest Lyapunov exponent. If λ > 0, the separation grows exponentially and the system is chaotic. If λ ≤ 0, trajectories do not diverge in this exponential sense.[^05-sensitive-dependence]

## Connection to the Lorenz System

For the [[Lorenz System]] at its canonical parameters (σ = 10, ρ = 28, β = 8/3), the largest Lyapunov exponent is approximately **0.906** per unit time.[^02-butterfly-effect] This means an initial measurement error of 10⁻⁶ grows to order 1 in roughly 15 time units, placing a hard upper bound on useful prediction regardless of model quality. This limit is formalized as the [[Predictability Horizon]].[^05-sensitive-dependence] The positive exponent confirms that the [[Lorenz Attractor]] is a [[Strange Attractor]] — bounded, aperiodic, and geometrically fractal.[^04-strange-attractors]

## Role in Identifying Chaos

A positive largest Lyapunov exponent is the standard operational criterion for chaos. It is more directly measurable than topological conditions such as density of periodic orbits, making it the preferred diagnostic in both numerical experiments and empirical data analysis. Lyapunov exponents can be estimated from time-series data, and this technique has been applied in fields ranging from cardiology to finance.[^07-applications-of-chaos]

## Significance

The Lyapunov exponent gives [[Edward Lorenz]]'s intuition about the [[Butterfly Effect]] its precise mathematical form: it is the rate at which ignorance of initial conditions spreads through the system. It also connects to the geometry of [[Strange Attractor]]s — a positive exponent forces trajectories to fold back on themselves, generating the fractal layering that defines strange attractors and their non-integer [[Fractal Dimension]].[^04-strange-attractors]

## See Also

- [[Sensitive Dependence on Initial Conditions]]
- [[Butterfly Effect]]
- [[Strange Attractor]]
- [[Predictability Horizon]]
- [[Lorenz System]]

[^05-sensitive-dependence]: 05-sensitive-dependence.md
[^02-butterfly-effect]: 02-butterfly-effect.md
[^04-strange-attractors]: 04-strange-attractors.md
[^07-applications-of-chaos]: 07-applications-of-chaos.md