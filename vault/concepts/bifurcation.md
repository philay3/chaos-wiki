# Bifurcation

A **bifurcation** is a qualitative change in the long-term behavior of a dynamical system that occurs as a parameter is smoothly varied. At a bifurcation point, the number or stability of fixed points, periodic orbits, or other invariant structures changes discontinuously, even though the parameter itself changes continuously. Bifurcations are the primary framework for understanding how orderly behavior transitions into chaos.[^06-bifurcations-routes-to-chaos]

## Types of Bifurcations

Four bifurcation types appear most frequently in the study of nonlinear systems:[^06-bifurcations-routes-to-chaos]

- **Saddle-node (fold)**: a stable and an unstable fixed point collide and mutually annihilate as a parameter crosses a threshold.
- **Pitchfork**: a single stable fixed point loses stability and splits into two stable fixed points flanking one unstable point. The [[Lorenz System]] undergoes a pitchfork bifurcation at ρ = 1, at which point two new fixed points C+ and C− are born, representing steady convective rolls.[^03-lorenz-equations]
- **Hopf**: a fixed point loses stability and a limit cycle emerges around it. In the [[Lorenz System]], a subcritical Hopf bifurcation occurs near ρ ≈ 24.74, beyond which trajectories settle onto the chaotic [[Lorenz Attractor]].[^03-lorenz-equations]
- **Period-doubling**: a stable periodic orbit of period T becomes unstable and is replaced by a stable orbit of period 2T.

## Period-Doubling Cascade and Routes to Chaos

Repeated period-doubling bifurcations form a cascade — period 2, 4, 8, 16, … — that accumulates at a finite parameter value, beyond which chaos begins. This sequence was first characterized in the [[Logistic Map]] and leads to the [[Period-Doubling Route to Chaos]]. The ratio of successive bifurcation intervals converges to the [[Feigenbaum Constant]] (δ ≈ 4.6692…), a universal number that appears across physically unrelated systems.[^06-bifurcations-routes-to-chaos]

Other routes to chaos include the quasi-periodic (Ruelle–Takens–Newhouse) route, intermittency, and crisis bifurcations, in which a chaotic attractor collides with an unstable orbit and changes discontinuously in size or disappears.[^06-bifurcations-routes-to-chaos]

## Significance

Bifurcation analysis provides chaos theory with predictive structure. While individual trajectories on a [[Strange Attractor]] are rendered unpredictable by [[Sensitive Dependence on Initial Conditions]], the *transitions* between dynamical regimes are orderly and, in many cases, universal. Knowing a system's bifurcation type allows qualitative predictions about an entire class of systems without solving any particular one in detail.[^06-bifurcations-routes-to-chaos]

## See Also

- [[Period-Doubling Route to Chaos]]
- [[Lorenz System]]
- [[Feigenbaum Constant]]
- [[Logistic Map]]
- [[Strange Attractor]]