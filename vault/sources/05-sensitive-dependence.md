# 05-sensitive-dependence.md

## Summary

Sensitive dependence on initial conditions (SDIC) is the defining property of chaotic dynamical systems, meaning arbitrarily small differences in initial states grow until trajectories become completely uncorrelated. The primary quantitative tool is the **Lyapunov exponent** (λ), which captures the average exponential divergence rate via |δ(t)| ≈ |δ(0)|·e^(λt); a positive largest Lyapunov exponent indicates chaos, and for the Lorenz system at standard parameters this value is approximately 0.906. This exponential growth defines a **predictability horizon**, beyond which forecasting is fundamentally impossible regardless of model quality—a principle Lorenz applied to argue that detailed weather prediction beyond roughly two weeks is inherently limited. The source also covers the formal mathematical definition of chaos due to Robert Devaney, which requires SDIC together with topological mixing and density of periodic orbits, noting that SDIC alone is necessary but not sufficient. A key clarification is that SDIC does not imply randomness—chaotic systems are fully deterministic and remain bounded to their attractor. This source is most useful as a reference for the technical definition and measurement of chaos, Lyapunov exponents, and the theoretical basis for forecast limits in the Lorenz system.

## Original Content

# Sensitive Dependence on Initial Conditions

**Sensitive dependence on initial conditions** (often abbreviated SDIC) is the defining technical property of a chaotic dynamical system. Informally: arbitrarily small differences in starting conditions are amplified by the dynamics until, after enough time, the two trajectories bear no resemblance to each other.

## Formal Definition

A dynamical system on a metric space is said to have sensitive dependence on initial conditions if there exists some δ > 0 such that, for any initial state x and any neighborhood U of x, there exists a point y in U and a time t for which the distance between the trajectories starting at x and y exceeds δ.

In plain English: no matter how close you start two systems together, you can always wait long enough for them to be observably different.

## Lyapunov Exponents

The quantitative measure of SDIC is the **Lyapunov exponent**. Roughly, it measures the average exponential rate at which infinitesimally close trajectories separate:

```
|δ(t)| ≈ |δ(0)| · e^(λt)
```

where δ(0) is the initial separation, δ(t) is the separation at time t, and λ is the largest Lyapunov exponent. If λ > 0, nearby trajectories diverge exponentially and the system is chaotic. If λ ≤ 0, the system is not chaotic.

For the Lorenz system at the standard parameters, the largest Lyapunov exponent is approximately 0.906 (in inverse time units). This means an initial uncertainty of 10⁻⁶ grows to order 1 in roughly log(10⁶)/0.906 ≈ 15 time units — explaining why long-term forecasts become useless quickly.

## Practical Consequence: The Predictability Horizon

For any chaotic system, you can compute a rough **predictability horizon** — a time after which prediction is essentially impossible regardless of how good your model is, given the precision of your initial measurements. Halving the measurement error doesn't halve the time to losing predictability; because the error grows exponentially, halving the initial error only buys you log(2)/λ additional units of predictability.

This is why Lorenz argued that detailed weather prediction beyond about two weeks is fundamentally impossible. The atmosphere has a Lyapunov time of order days, so even with perfect models, observation error sets a hard limit.

## SDIC vs Chaos

SDIC is necessary but not sufficient for chaos. A system can have sensitive dependence without being chaotic in the full mathematical sense. The standard mathematical definition of chaos (due to Robert Devaney) requires three things together:

1. **Sensitive dependence on initial conditions**
2. **Topological mixing** (orbits visit all parts of the attractor)
3. **Density of periodic orbits** (periodic orbits are everywhere dense in the chaotic set)

In practice, the first property — exponential divergence of nearby trajectories — is the one most directly observed and measured. It's what people usually mean when they say "chaotic."

## Misconceptions

SDIC does not mean a system is random. The dynamics are fully deterministic — the same initial state produces the same trajectory every time. SDIC also doesn't mean a system can do "anything"; chaotic trajectories are still bounded to their attractor and respect any conservation laws the system has. Chaos is *constrained* unpredictability.

