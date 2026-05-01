# Logistic Map

The logistic map is a one-dimensional discrete dynamical system defined by the recurrence relation x_{n+1} = r · x_n · (1 − x_n), where x_n ∈ [0, 1] represents a normalized population (or state) at time step n and r is a control parameter. Despite its algebraic simplicity, the map displays the full spectrum of dynamical behavior — stable fixed points, periodic orbits, and deterministic chaos — making it the canonical pedagogical entry point into chaos theory. [^06-bifurcations-routes-to-chaos]

## Mathematical Definition

The map iterates a single quadratic rule on the unit interval. The parameter r typically ranges from 0 to 4; outside this range, iterates escape [0, 1]. The term (1 − x_n) introduces a nonlinear "saturation" that prevents unbounded growth, analogous to resource limits in population models.

## Dynamics and the Period-Doubling Route to Chaos

As r increases, the long-term behavior changes through a sequence of [[Bifurcation]]s:[^06-bifurcations-routes-to-chaos]

- **r < 3**: a stable fixed point attracts all orbits.
- **r ≈ 3.0**: the fixed point loses stability; a period-2 orbit is born.
- **r ≈ 3.449**: a period-4 orbit replaces the period-2 orbit.
- Successive period-doublings — 8, 16, 32, … — accumulate at r ≈ 3.5699, beyond which chaotic behavior emerges.

This [[Period-Doubling Route to Chaos]] is governed by the [[Feigenbaum Constant]] δ ≈ 4.6692, the universal ratio by which successive bifurcation intervals shrink. The same constant appears in unrelated physical systems, demonstrating deep mathematical universality. [^06-bifurcations-routes-to-chaos]

## Chaos and Sensitive Dependence

In the chaotic regime, the map exhibits [[Sensitive Dependence on Initial Conditions]]: two starting values separated by an arbitrarily small amount diverge exponentially with each iteration. This divergence is quantified by a positive [[Lyapunov Exponent]]. [^05-sensitive-dependence] The trajectory is bounded but aperiodic — properties shared with [[Strange Attractor]]s in higher-dimensional systems such as the [[Lorenz System]].

## Applications

The logistic map arises naturally in population dynamics, where r represents a growth rate. Laboratory studies of insect and microbial populations have recorded period-doubling and chaotic fluctuations consistent with the map's predictions. [^07-applications-of-chaos] It also serves as a simple testbed for numerical methods and for introducing concepts such as the [[Predictability Horizon]] and [[Fractal Dimension]] of chaotic invariant sets.

## Significance

The logistic map demonstrated that chaos does not require many equations or continuous time — a single quadratic iteration suffices. Together with the work of [[Edward Lorenz]] on continuous flows, it established that determinism and unpredictability coexist in the simplest of mathematical objects. [^06-bifurcations-routes-to-chaos]

## See Also

- [[Period-Doubling Route to Chaos]]
- [[Feigenbaum Constant]]
- [[Bifurcation]]
- [[Sensitive Dependence on Initial Conditions]]
- [[Lorenz System]]