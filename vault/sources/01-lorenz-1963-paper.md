# 01-lorenz-1963-paper.md

## Summary

Lorenz's 1963 paper "Deterministic Nonperiodic Flow," published in the *Journal of the Atmospheric Sciences*, is widely considered the founding document of modern chaos theory. Working from a simplified three-equation model of atmospheric convection — dx/dt = σ(y − x), dy/dt = x(ρ − z) − y, dz/dt = xy − βz — Lorenz discovered that tiny differences in initial conditions (as small as one part in a thousand) caused trajectories to diverge completely, a property now called **sensitive dependence on initial conditions**. With canonical parameters σ = 10, ρ = 28, and β = 8/3, the system produces bounded but nonperiodic trajectories that trace the iconic butterfly-shaped **Lorenz attractor** in phase space. The paper demonstrated that a fully deterministic system with no randomness can generate essentially unpredictable behavior, overturning the assumption that determinism implies predictability. Lorenz later gave this phenomenon its popular name — the **butterfly effect** — in a 1972 talk. This source is most useful in the wiki as a foundational reference for the Lorenz system, the Lorenz attractor, sensitive dependence on initial conditions, and the historical origins of chaos theory.

## Original Content

# Lorenz's 1963 Paper: "Deterministic Nonperiodic Flow"

In 1963, MIT meteorologist Edward Norton Lorenz published a paper titled "Deterministic Nonperiodic Flow" in the *Journal of the Atmospheric Sciences*. It is now considered one of the most important papers of 20th-century science and is widely regarded as the founding document of modern chaos theory.

## Background

Lorenz had been working on a simplified mathematical model of atmospheric convection — fluid heated from below and cooled from above, like air over a warm surface. He reduced the governing partial differential equations (the Navier–Stokes equations together with thermal convection terms) to a system of just three ordinary differential equations in three variables, x, y, and z. The variables roughly represent the rate of convective overturning, the horizontal temperature variation, and the vertical temperature variation.

## The Discovery

The pivotal moment came when Lorenz re-ran a simulation. Instead of starting from the original initial conditions, he typed in numbers from a printout — but the printout had been rounded to three decimal places, while the computer carried six. He expected the new run to closely follow the original. Instead, after a short period of agreement, the trajectories diverged completely. A change in the sixth decimal place — about one part in a thousand — produced an entirely different weather pattern.

This was the moment Lorenz realized that long-range weather prediction was fundamentally limited, no matter how good the model or how powerful the computer. He had stumbled onto what would become known as **sensitive dependence on initial conditions**.

## The Equations

The system Lorenz studied is:

```
dx/dt = σ(y − x)
dy/dt = x(ρ − z) − y
dz/dt = xy − βz
```

For the canonical parameter values σ = 10, ρ = 28, β = 8/3, the trajectories never settle into a fixed point or a periodic orbit. They are bounded (they don't fly off to infinity) but they are also nonperiodic — they never repeat. Plotted in three-dimensional phase space, they trace out the now-iconic butterfly-shaped figure called the Lorenz attractor.

## Significance

The paper showed for the first time that a simple, fully deterministic system — only three equations, no randomness anywhere — could generate behavior that looks essentially random and is unpredictable in practice. This dissolved a long-standing assumption that determinism implied predictability. Lorenz's result lay largely unnoticed in the meteorology literature for about a decade before mathematicians and physicists rediscovered it in the 1970s and recognized its general importance.

Lorenz himself coined the now-famous metaphor in a 1972 talk titled "Predictability: Does the Flap of a Butterfly's Wings in Brazil Set Off a Tornado in Texas?" — giving us the term "the butterfly effect."

