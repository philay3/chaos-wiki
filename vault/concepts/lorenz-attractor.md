# Lorenz Attractor

The Lorenz attractor is the [[Strange Attractor|strange attractor]] traced by trajectories of the [[Lorenz System]] in three-dimensional phase space — a bounded, aperiodic, butterfly-shaped geometric object with a fractal [[Fractal Dimension|Hausdorff dimension]] of approximately 2.06.[^04-strange-attractors] It is the defining visual signature of deterministic chaos and the most studied example of complex behavior arising from simple equations.

## History

In 1963, [[Edward Lorenz]] published "Deterministic Nonperiodic Flow," in which he showed that a three-equation model of atmospheric convection produced trajectories that were bounded but never periodic.[^01-lorenz-1963-paper] Plotted in phase space, these trajectories traced the now-iconic two-lobed figure. The attractor went largely unrecognized outside meteorology until mathematicians rediscovered it in the 1970s. The term "strange attractor" itself was coined by David Ruelle and Floris Takens in 1971.[^04-strange-attractors]

## Mathematical Definition

The attractor is the long-run limit set of the [[Lorenz System|Lorenz equations]]:[^03-lorenz-equations]

```
dx/dt = σ(y − x)
dy/dt = x(ρ − z) − y
dz/dt = xy − βz
```

At the canonical parameters σ = 10, ρ = 28, β = 8/3, the system possesses three unstable fixed points. Trajectories spiral around one lobe, then switch unpredictably to the other, indefinitely — never crossing themselves and never repeating.[^04-strange-attractors] The attractor emerges when ρ exceeds approximately 24.74, the point of a subcritical Hopf [[Bifurcation]].[^06-bifurcations-routes-to-chaos]

## Key Properties

The Lorenz attractor exhibits all hallmarks of a strange attractor:[^04-strange-attractors]

- **Bounded**: trajectories remain in a finite region of phase space.
- **Aperiodic**: no trajectory ever exactly repeats.
- **Fractal**: its Hausdorff dimension of ≈ 2.06 is non-integer — neither a surface nor a volume.
- **Sensitive to initial conditions**: nearby trajectories diverge exponentially, quantified by a largest [[Lyapunov Exponent]] of approximately 0.906.[^05-sensitive-dependence] This is the geometric basis of the [[Butterfly Effect]].

## Significance

The Lorenz attractor demonstrated for the first time that a continuous, fully deterministic, three-dimensional system could generate sustained chaos.[^01-lorenz-1963-paper] It connected dynamical systems theory, fractal geometry, and [[Sensitive Dependence on Initial Conditions]] in a single concrete object. In meteorology, it established a fundamental [[Predictability Horizon]] for weather forecasting — not a limitation of technology, but of mathematics.[^05-sensitive-dependence] It remains the canonical pedagogical example in nonlinear dynamics.

## See Also

- [[Strange Attractor]]
- [[Lorenz System]]
- [[Butterfly Effect]]
- [[Sensitive Dependence on Initial Conditions]]
- [[Lyapunov Exponent]]