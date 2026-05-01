# Lyapunov Exponent

A **Lyapunov exponent** is a quantitative measure of the average exponential rate at which infinitesimally close trajectories of a dynamical system separate or converge over time. The largest Lyapunov exponent of a system is the standard rigorous indicator of chaos: a positive value means the system has [[Sensitive Dependence on Initial Conditions]] and is therefore chaotic. [^05-sensitive-dependence.md]

## Definition

For two trajectories starting an infinitesimal distance δ(0) apart, the largest Lyapunov exponent λ is defined by the long-time average separation:

```
|δ(t)| ≈ |δ(0)| · e^(λt)
```

More precisely:

```
λ = lim_{t→∞} (1/t) · ln(|δ(t)| / |δ(0)|)
```

where the limit is taken with δ(0) → 0 first.

A continuous-time *n*-dimensional system has *n* Lyapunov exponents (the **Lyapunov spectrum**), one for each principal direction in phase space. The largest of these governs the leading-order rate of separation and is the one that determines chaos. [^05-sensitive-dependence.md]

## Interpretation

- λ > 0: nearby trajectories diverge exponentially → chaos
- λ = 0: marginal — typical of conservative or quasi-periodic motion
- λ < 0: nearby trajectories converge → attracting fixed point or stable cycle

For dissipative systems, the **sum** of all Lyapunov exponents must be negative (volumes contract), so a chaotic dissipative system in three dimensions must have one positive, one zero, and one negative exponent — exactly the pattern observed in the [[Lorenz Equations]].

## Lorenz System

For the [[Lorenz Equations]] at the canonical parameters (σ = 10, ρ = 28, β = 8/3), the Lyapunov spectrum is approximately:

```
λ₁ ≈ +0.906
λ₂ ≈  0.000
λ₃ ≈ −14.572
```

The positive value confirms chaos. The zero exponent corresponds to the direction along the trajectory itself (motion neither stretches nor contracts in the flow direction). The strongly negative exponent reflects the dissipation of the system and the attraction of trajectories onto the [[Lorenz Attractor]]. [^05-sensitive-dependence.md]

## The Predictability Horizon

The largest Lyapunov exponent sets a fundamental limit on prediction. If your initial state is known to within an error ε₀, and you can tolerate an error of ε_max, then the time before your prediction becomes useless is approximately:

```
T_pred ≈ (1/λ) · ln(ε_max / ε₀)
```

The logarithmic dependence on ε₀ is the harsh fact behind the [[Butterfly Effect]]: even an enormous improvement in measurement precision buys only a modest extension of the predictability horizon. [^05-sensitive-dependence.md] [^07-applications-of-chaos.md]

## Estimation From Data

The Lyapunov exponent can be estimated from a measured time series even when the underlying equations are unknown — using methods such as the Wolf algorithm or the Rosenstein method. This makes Lyapunov exponents one of the few quantitative tools that can detect chaos in real-world experimental data, and they are widely used in fields from cardiology to econometrics. [^07-applications-of-chaos.md]

## See Also

- [[Sensitive Dependence on Initial Conditions]]
- [[Deterministic Chaos]]
- [[Butterfly Effect]]
- [[Lorenz Attractor]]
- [[Strange Attractor]]
