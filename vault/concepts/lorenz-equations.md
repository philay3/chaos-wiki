# Lorenz Equations

The **Lorenz equations** are a system of three coupled, first-order, nonlinear ordinary differential equations that arise as a drastically simplified model of atmospheric convection. They were derived and studied by [[Edward Lorenz]] in 1963 and are the prototypical low-dimensional example of [[Deterministic Chaos]]. [^01-lorenz-1963-paper.md] [^03-lorenz-equations.md]

## The System

```
dx/dt = σ (y − x)
dy/dt = x (ρ − z) − y
dz/dt = x y − β z
```

The state of the system is a point (x, y, z) in three-dimensional phase space. The two product terms `xy` and `xz` are the only nonlinearities — both are quadratic — and yet they are sufficient to produce chaotic dynamics.

## Physical Origin

Lorenz derived the equations from the partial differential equations governing Rayleigh–Bénard convection — a layer of fluid heated from below and cooled from above. Through a Galerkin truncation he reduced the full system to three modes:

- **x** is proportional to the rate of convective overturning
- **y** is proportional to the horizontal temperature variation
- **z** is proportional to the vertical departure from a linear temperature profile

The reduction is severe and the resulting system is no longer quantitatively faithful to convection. Its importance lies elsewhere: it is the simplest model that retains qualitative behavior of interest. [^03-lorenz-equations.md]

## Parameters and the Onset of Chaos

The system has three parameters:

- **σ** — the Prandtl number (Lorenz used σ = 10)
- **ρ** — the Rayleigh number, the strength of the driving (Lorenz used ρ = 28)
- **β** — a geometric factor (Lorenz used β = 8/3)

The qualitative behavior changes through a sequence of [[Bifurcation]]s as ρ is increased:

- 0 < ρ < 1: the origin is stable — no convection
- ρ = 1: a pitchfork bifurcation creates two new fixed points C+ and C− (steady convective rolls in opposite directions)
- ρ ≈ 24.74: a subcritical Hopf bifurcation makes those fixed points unstable
- ρ > 24.74: the trajectories settle onto the [[Lorenz Attractor]], a chaotic strange attractor

At the canonical ρ = 28, the system is firmly in the chaotic regime, with a positive largest [[Lyapunov Exponent]] of approximately 0.906. [^05-sensitive-dependence.md]

## Significance

The Lorenz system was the first widely studied continuous (rather than discrete) dynamical system clearly exhibiting chaos. It demonstrated that:

- chaos requires only **three** degrees of freedom in continuous time
- chaos can arise from **quadratic** nonlinearities — the simplest available
- chaos is consistent with strict determinism

For these reasons it remains the canonical pedagogical example used to introduce nonlinear dynamics and chaos.

## See Also

- [[Lorenz Attractor]]
- [[Edward Lorenz]]
- [[Deterministic Chaos]]
- [[Bifurcation]]
- [[Sensitive Dependence on Initial Conditions]]
