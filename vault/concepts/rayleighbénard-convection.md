# Rayleigh–Bénard Convection

Rayleigh–Bénard convection is the buoyancy-driven circulation that arises in a horizontal layer of fluid heated from below and cooled from above. When the temperature difference between the plates exceeds a critical threshold, the fluid becomes unstable and organizes into coherent rolling cells. This physical setup provided the direct physical basis from which [[Edward Lorenz]] derived the [[Lorenz System]] in 1963. [^03-lorenz-equations]

## Physical Description

In the quiescent state, heat moves through the fluid by conduction alone. As the temperature gradient steepens, the buoyant force on warm fluid near the bottom overcomes viscous resistance and the fluid begins to overturn in convective rolls. The key dimensionless parameter governing this transition is the **Rayleigh number** (ρ in Lorenz's notation): below a critical value the fluid is stable; above it, convection develops. A second parameter, the **Prandtl number** σ, describes the ratio of viscous to thermal diffusivity and characterizes the fluid's material properties. [^03-lorenz-equations]

## Connection to the Lorenz System

Lorenz truncated the Navier–Stokes equations for this configuration to just three modes, producing his three coupled ordinary differential equations. In that reduction, the variable **x** is proportional to the rate of convective overturning, **y** to the temperature difference between ascending and descending fluid, and **z** to the deviation of the vertical temperature profile from linearity. [^03-lorenz-equations] [^01-lorenz-1963-paper] The parameters σ = 10, ρ = 28, and β = 8/3 correspond to specific physical conditions under which the convective rolls become unstable and the system enters a chaotic regime.

## Bifurcation Structure

The transition from stillness to chaos in the Rayleigh–Bénard system follows an orderly sequence of [[Bifurcation]]s. At ρ = 1 a pitchfork bifurcation produces two fixed points representing steady clockwise and counterclockwise rolls. These fixed points lose stability near ρ ≈ 24.74 via a subcritical Hopf bifurcation, beyond which trajectories settle onto the [[Lorenz Attractor]] — a [[Strange Attractor]] with fractal structure and positive [[Lyapunov Exponent]]. [^03-lorenz-equations] [^06-bifurcations-routes-to-chaos] This onset of chaos is accompanied by [[Sensitive Dependence on Initial Conditions]], making long-term prediction of the convective state impossible. [^05-sensitive-dependence]

## Significance

Rayleigh–Bénard convection is historically significant as the concrete physical problem from which the abstract machinery of chaos theory first emerged. Lorenz's drastic simplification of it produced what remains the canonical example of deterministic chaos in a continuous dynamical system, demonstrating that unpredictable behavior requires neither randomness nor high dimensionality. [^01-lorenz-1963-paper]

## See Also

- [[Lorenz System]]
- [[Lorenz Attractor]]
- [[Strange Attractor]]
- [[Bifurcation]]
- [[Sensitive Dependence on Initial Conditions]]

[^01-lorenz-1963-paper]: Lorenz's 1963 Paper: "Deterministic Nonperiodic Flow"
[^03-lorenz-equations]: The Lorenz Equations
[^05-sensitive-dependence]: Sensitive Dependence on Initial Conditions
[^06-bifurcations-routes-to-chaos]: Bifurcations and Routes to Chaos