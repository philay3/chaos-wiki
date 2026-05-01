# Feigenbaum Constant

The **Feigenbaum constant** (δ ≈ 4.6692016…) is a universal mathematical constant describing the geometric rate at which successive [[Period-Doubling Route to Chaos|period-doubling bifurcations]] accelerate as a dynamical system approaches chaos. Discovered by physicist Mitchell Feigenbaum in 1975, it is remarkable for being universal: it appears identically across a wide class of nonlinear systems, regardless of their physical origin.

## History

Feigenbaum discovered the constant while studying the [[Logistic Map]], x_{n+1} = r · x_n · (1 − x_n). Tuning the parameter r, he observed successive [[Bifurcation|bifurcations]] at which stable orbits doubled in period — from period-1 to period-2, then period-4, period-8, and so on. He noticed that the intervals between consecutive bifurcation values of r shrank at a consistent geometric ratio. Feigenbaum then found, astonishingly, that the same ratio appeared in entirely unrelated systems: convecting fluids, electronic circuits, and oscillating chemical reactions. This **universality** transformed the constant from a curiosity of the logistic map into a fundamental result of nonlinear dynamics.[^06-bifurcations-routes-to-chaos.md]

## Mathematical Definition

If r_n denotes the value of the control parameter at which the nth period-doubling [[Bifurcation]] occurs, the Feigenbaum constant is defined as the limiting ratio:

```
δ = lim_{n→∞} (r_n − r_{n−1}) / (r_{n+1} − r_n) ≈ 4.6692016...
```

The bifurcation values accumulate at a finite limit r_∞ ≈ 3.5699 (for the logistic map), beyond which the system enters fully chaotic behavior. The constant δ governs how rapidly the cascade converges to that limit.[^06-bifurcations-routes-to-chaos.md]

## Universality

The constant applies to any smooth, one-dimensional map with a single quadratic maximum — a much broader class than the logistic map alone. This universality was established through renormalization-group arguments analogous to those used in statistical physics to explain critical phenomena. The underlying mechanism is that the fine structure of the period-doubling cascade is self-similar: each successive bifurcation is a rescaled copy of the previous one, with δ as the scaling factor.

## Significance

The Feigenbaum constant demonstrates that chaos has deep, system-independent mathematical structure. Even though individual chaotic trajectories — as in the [[Lorenz System]] — are [[Sensitive Dependence on Initial Conditions|sensitively dependent on initial conditions]] and practically unpredictable, the *route* into chaos follows a precisely quantifiable universal law.[^06-bifurcations-routes-to-chaos.md] This insight helped establish chaos theory as a rigorous discipline rather than a collection of isolated observations, connecting it to broader questions about [[Bifurcation|bifurcation]] structure and the geometry of [[Strange Attractor|strange attractors]].

## See Also

- [[Period-Doubling Route to Chaos]]
- [[Logistic Map]]
- [[Bifurcation]]
- [[Strange Attractor]]
- [[Sensitive Dependence on Initial Conditions]]