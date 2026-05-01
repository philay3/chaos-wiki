# 03-lorenz-equations.md

## Summary

A reference document for the three coupled nonlinear ODEs that constitute the Lorenz system, including their original physical interpretation as a Rayleigh–Bénard convection problem. Covers the canonical parameter values (σ = 10, ρ = 28, β = 8/3), the meaning of each variable and parameter, and the qualitative bifurcation sequence as ρ is increased — pitchfork bifurcation at ρ = 1, subcritical Hopf bifurcation at ρ ≈ 24.74, and onset of chaos beyond that. Most useful as the technical/mathematical anchor for any article needing the actual equations, parameters, or fixed-point structure of the Lorenz system.

## Original Content

# The Lorenz Equations

The Lorenz equations are a system of three coupled, first-order, nonlinear ordinary differential equations originally derived by Edward Lorenz in 1963 as a drastically simplified model of atmospheric convection. They are now one of the most studied systems in nonlinear dynamics.

## The System

```
dx/dt = σ (y − x)
dy/dt = x (ρ − z) − y
dz/dt = x y − β z
```

Three variables, three equations. The state of the system at any moment is a point (x, y, z) in three-dimensional phase space.

## The Variables

In Lorenz's original derivation, the variables represent properties of a layer of fluid heated from below (a Rayleigh–Bénard convection problem):

- **x** is proportional to the rate of convective overturning of the fluid.
- **y** is proportional to the temperature difference between rising and falling fluid.
- **z** is proportional to the deviation of the vertical temperature profile from linear.

The interpretation matters less than the structure of the equations themselves: the system is deterministic, low-dimensional, and contains the two nonlinear product terms (xy and xz) that are the source of all the interesting behavior.

## The Parameters

There are three constants:

- **σ (sigma)** — the Prandtl number. Lorenz used σ = 10.
- **ρ (rho)** — the Rayleigh number, controlling the strength of the driving convection. Lorenz used ρ = 28.
- **β (beta)** — a geometric factor. Lorenz used β = 8/3.

These are now called the "canonical" or "classical" Lorenz parameters. With these values the system has three unstable fixed points and trajectories settle onto the famous strange attractor.

## Behavior in Different Regimes

The qualitative behavior depends on ρ:
- For 0 < ρ < 1, the origin is the only fixed point and is stable; trajectories die out (no convection).
- At ρ = 1, a pitchfork bifurcation creates two new fixed points, C+ and C−, representing steady convective rolls (clockwise and counter-clockwise).
- As ρ increases further, those fixed points eventually become unstable through a subcritical Hopf bifurcation around ρ ≈ 24.74.
- For ρ > 24.74 (and certainly at ρ = 28), the system exhibits chaotic behavior — the trajectory wanders forever between the two unstable fixed points without ever settling, tracing out the Lorenz attractor.

## Why It Matters

The Lorenz equations were the first concrete, simple, and widely studied example of a continuous (rather than discrete) dynamical system showing chaos. They demonstrate that:
- chaos does not require many degrees of freedom (just three is enough);
- chaos does not require complicated equations (these are quadratic);
- chaos can arise from a fully deterministic, time-invariant system.

For these reasons the Lorenz system became, and remains, the canonical pedagogical example of deterministic chaos.

