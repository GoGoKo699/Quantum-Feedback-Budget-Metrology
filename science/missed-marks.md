# Independently missed detector marks

A detector can fail to report a physical flip. This is different from a late report: the missing time never reaches the controller. We keep the [same signal-observable action charge](model.md#what-is-charged), zero report latency, and fixed-array local estimation criterion.

## Instrument and theorem

At site $`i`$, independently thin the physical Poisson flip rate $`\gamma_i>0`$ into a reported rate $`\lambda_i(T)=\gamma_i-\mu_i(T)`$ and an unreported rate $`\mu_i(T)`$. All rates are known; the clocks are mutually independent and parameter-independent. An unreported jump is still a physical $`X_i`$ flip.

As in the original model, in-run unitaries depend only on external reports and independent classical randomness. Intermediate ancillary syndrome measurements and classical feedforward from them are not supplied. **Sign-preserving controls** conjugate every physical $`Z_i`$ to a fixed sign times itself; continuous controls in this class commute with every $`Z_i`$. A sign reversal costs one. Coherent parity copying costs zero under the action charge, while its memory and gate use are separate resources.

Suppose $`B/T\to b`$ and $`\mu_i(T)T\to\kappa_i`$ for a fixed array. For finite $`\kappa\ge0`$ define

```math
L_\kappa(x)=\int_0^x e^{-2\kappa u}\,du,\qquad
D_\kappa(x)=\int_0^x\int_0^x e^{-2\kappa|u-v|}\,du\,dv .
```

At $`\kappa=0`$ these equal $`x`$ and $`x^2`$; for positive finite $`\kappa`$,

```math
L_\kappa(x)=\frac{1-e^{-2\kappa x}}{2\kappa},\qquad
D_\kappa(x)=\frac{x}{\kappa}-\frac{1-e^{-2\kappa x}}{2\kappa^2}.
```

Set both functions to zero for $`\kappa=\infty`$.

**Theorem.** The optimal local classical Fisher information over sign-preserving controls obeys

```math
\begin{aligned}
\lim_{T\to\infty}\frac{F_{\mathrm{sign}}^*(T,B)}{T^2}
&=\max_{\substack{0\le x_i\le1\\ \sum_i\gamma_i x_i\le b}} J(x),\\
J(x)&=\sum_iw_i^2D_{\kappa_i}(x_i)
+2\sum_{i\lt j}w_iw_jL_{\kappa_i}(x_i)L_{\kappa_j}(x_j).
\end{aligned}
```

Perfect detection recovers the squared [knapsack value](fisher-bound.md#a-finite-bound-and-its-long-time-coefficient). One unit-weight sensor gives $`D_\kappa(\min(1,b/\gamma))`$. The expected missed count determines the crossover. If every site has a fixed positive missing rate, the quadratic coefficient vanishes. For one sensor with missing rate $`\mu>0`$,

```math
F_{\mathrm{sign}}^*(T,B)\le w^2\left[\frac{T}{\mu}-
\frac{1-e^{-2\mu T}}{2\mu^2}\right]\le\frac{w^2T}{\mu}
```

even with arbitrarily generous action. This is not a converse for arbitrary coherent controls.

## Converse: conditional parity kernels

Grant the entire hidden path to the **terminal measurement only** as an upper bound. Let $`N_i,M_i`$ count the reported and unreported jumps, $`K_i`$ the control reversals. Along a path,

```math
U_0(t)^\dagger Z_i U_0(t)=q_i(t)H_i(t)Z_i,\qquad
q_i(t)=(-1)^{N_i(t)+K_i(t)},\quad H_i(t)=(-1)^{M_i(t)}.
```

The $`q_i`$ paths are independent of every hidden process because controls use only the reported paths and independent seeds. Commuting gates that store syndromes do not alter this identity. Purifying the input, use the projected vectors $`v_i=PZ_i|\psi\rangle`$ of the [full-record bound](fisher-bound.md#the-local-derivative-along-a-marked-record), with $`\|v_i\|\le1`$. For $`A_i=\int_0^T q_i(t)H_i(t)\,dt`$,

```math
F\le\mathbb E\left\|\sum_i w_i A_i v_i\right\|^2 .
```

Conditional on all reported paths, the hidden averages yield diagonal kernel $`e^{-2\mu_i|t-s|}`$ and off-diagonal kernel $`e^{-2\mu_i t}e^{-2\mu_j s}`$. After rescaling time by $`T`$, kernels of finite-$`\kappa_i`$ sites converge uniformly on the unit interval. For infinite $`\kappa_i`$, the diagonal second moment divided by $`T^2`$ is at most $`D_{\mu_iT}(1)\to0`$; cross terms involving that site vanish by Cauchy–Schwarz. The one-sensor finite bound is the same diagonal integral in physical time.

### The hard cap constrains time profiles

Partition the unit interval into $`m`$ equal bins (physical-time intervals $`I_j`$), and form $`f_i^T`$, the bin averages of $`q_i(Tu)`$. They satisfy $`|f_i^T|\le1`$. At finite $`\kappa_i`$, the reported rate approaches positive $`\gamma_i`$. The scalar compensated-count identity on each bin is

```math
\lambda_i\int_{I_j}q_i(t)\,dt=
\frac{q_i(t_j)-q_i(t_{j+1})+C_{ij}}2-\mathcal M_{ij},
\qquad \mathcal M_{ij}=\int_{I_j}q_i(t-)\,d\widetilde N_i(t),
```

where $`\widetilde N_i(t)=N_i(t)-\lambda_i t`$. Control-induced sign differences $`C_{ij}`$ have magnitude at most twice the paid reversals on the bin. Natural jumps use the predictable pre-jump sign; immediate feedback comes afterwards. The right-continuous sign assigns events to $`(t_j,t_{j+1}]`$ so no boundary action counts twice. The pathwise cap implies

```math
\sum_{i:\kappa_i\lt\infty}\lambda_i\int_0^1 |f_i^T(u)|\,du
\le\frac{B+Nm+\sum_{i,j}|\mathcal M_{ij}|}{T}.
```

The martingale sum here includes only finite-$`\kappa_i`$ sites. The Poisson isometry and Cauchy–Schwarz give $`\mathbb E\sum_j|\mathcal M_{ij}|\le\sqrt{m\lambda_i T}`$ even when the controllers use all reported channels. At fixed $`m`$ the last term divided by $`T`$ vanishes in mean. Thus the masses $`x_i=\int |f_i^T|`$ lie in the displayed allocation cube up to a budget excess vanishing in probability.

Approximating the continuous limiting kernels by their values at bin centers gives identical integrals for signs and bin averages up to a uniform error tending to zero as $`m\to\infty`$. Take the time limit first at fixed $`m`$, then refine the partition. This approximation is uniform in the controllers.

### Initial contiguous windows optimize both kernels

The conditional diagonal and cross terms are bounded in magnitude by replacing signs with their absolute values, since all kernels are nonnegative, and bounding inner products of $`v_i`$ in modulus by one. For a density $`p`$ with $`0\le p\le1`$ on the unit interval of mass $`x`$, its mass-coordinate quantile $`Q:[0,x]\to[0,1]`$ obeys $`Q(v)-Q(u)\ge v-u`$ for $`v\ge u`$: the interval between quantiles cannot carry more mass than its length. Also $`Q(u)\ge u`$. Hence

```math
\begin{aligned}
\int_0^1 p(u)e^{-2\kappa u}\,du&\le L_\kappa(x),\\
\int_0^1\int_0^1 p(u)p(v)e^{-2\kappa|u-v|}\,du\,dv
&\le D_\kappa(x).
\end{aligned}
```

Both bounds are attained by the indicator of $`[0,x]`$. Thus both diagonal and factorized cross terms are optimized by the same intervals, giving $`J(x)`$. Compactness and bounded continuity imply that a random budget excess vanishing in probability cannot increase the limiting expected maximum. This proves the converse.

## Attainment without a hidden bath record

Choose fractions with strict budget slack and omit the infinite-$`\kappa_i`$ sites. If $`b=0`$ the zero coefficient is immediate. Otherwise prepare a GHZ state of the used sensors and a shared noiseless reference. Correct every eligible **reported** mark during the initial interval of length $`x_iT`$, stopping all paid operations on exhaustion of the hard cap. Planned corrections are Poisson with mean $`T\sum_i\lambda_i x_i`$, so the clipping probability is exponentially small at fixed slack.

In the unclipped policy $`q_i=1`$ on the protected interval, and its contribution to the normalized first and second moments tends to $`L_{\kappa_i}(x_i)`$ and $`D_{\kappa_i}(x_i)`$. The unprotected suffix has second moment $`O(T)`$ by the fresh reported telegraph sign's decaying correlation. Cross terms involving suffixes vanish after division by $`T^2`$. Hidden signs on distinct sites are independent. Clipping changes bounded normalized exposures only on an exponentially rare event. Hence the full-path GHZ exposure $`A=\sum_iw_iA_i`$ has normalized second moment tending to $`J(x)`$.

The actual measurement is not supplied the hidden path. At deterministic grid times separated by $`h_T=o(T)`$, copy each sensor's parity relative to the reference into a fresh scratch qubit. Two CNOTs (controlled respectively by the sensor and by the reference) give

```math
|j,j\oplus e,0\rangle\longmapsto|j,j\oplus e,e\rangle .
```

Both commute with physical sensor observables. The scratch stores the error bit rather than the logical branch; leave it untouched until terminal readout. For example, $`h_T=\sqrt{T/\gamma_*}`$ for fixed $`\gamma_*>0`$ uses $`O(NT/h_T)`$ scratch qubits and two CNOTs per logged syndrome. Zero action under this convention does not mean zero implementation cost.

At readout use all scratch and, if needed, a final coherent parity copy to obtain the final sensor-reference syndromes. Together with the reported and controlled flips these give hidden parity on the grid. Approximating this hidden parity by its previous-grid value gives a record-measurable exposure $`A_{\mathrm{grid}}`$. Only cells containing a hidden jump can be wrong: the exposure discrepancy on a site is at most $`2h_TM_i(T)`$. Since the finite-$`\kappa_i`$ hidden count has bounded second moment,

```math
\mathbb E|A_i-A_{i,\mathrm{grid}}|^2
\le4h_T^2\mathbb E[M_i(T)^2]=o(T^2).
```

The same normalized bound holds for the weighted sum. Let $`R`$ denote the record, including scratch. A GHZ quadrature parity (measure Y on the noiseless reference and X on each used sensor) preserves the common branch-relative phase and has conditional likelihood

```math
p(z\mid R)=\frac{1+z\,\mathbb E[\sin(\omega A)\mid R]}{2},
\qquad z\in\{-1,1\}.
```

At nominal zero the record law is parameter-independent, and this actual binary measurement gives local Fisher information $`\mathbb E[(\mathbb E[A\mid R])^2]`$. Compared to the full-path information, its loss is

```math
\mathbb E[A^2]-\mathbb E[(\mathbb E[A\mid R])^2]
=\mathbb E[\mathrm{Var}(A\mid R)]
\le\mathbb E[(A-A_{\mathrm{grid}})^2]=o(T^2).
```

The coefficient therefore matches the theorem without a supplied hidden path and without dropping trials. Send slack to zero after taking the long-time limit.

Measuring the scratch and feeding back during sensing would provide a different in-run classical interface. A coherent syndrome-controlled correction can instead conjugate $`Z_i`$ to $`Z_iZ_{\mathrm{syndrome}}`$, which is not a fixed sign times $`Z_i`$.

## Coherent refresh beyond sign control

For one unit-weight sensor at any positive cap rate $`b`$, ignore the reported record entirely. Use the [coherent repetition refresh](latency.md#coherent-refresh-can-do-better) with a noiseless reference and a new blank scratch at each periodic recovery of spacing $`h>1/b`$. The composite gate costs one and restores the sensor while preserving the relative phase. This uses $`O(T/h)`$ scratch qubits; hidden syndromes are not assumed to be recyclable. Correct the final partial block's error as part of the terminal measurement.

The signed exposure of each independent interval has mean $`(1-e^{-2\gamma h})/(2\gamma)`$. Discarding the stored interval syndromes gives a logical coherence factor $`\mathbb E[e^{i\omega A}]`$. At nominal zero its derivative is $`i\mathbb E A`$, so the actual quadrature parity's local Fisher information is $`(\mathbb E A)^2`$. Letting $`h`$ approach $`1/b`$ from above after the time limit gives

```math
\liminf_{T\to\infty}\frac{F_{\mathrm{coherent}}^*(T,B)}{T^2}
\ge\left(\frac{1-e^{-2\gamma/b}}{2\gamma/b}\right)^2>0 .
```

The result holds even when **no** external marks are received. At fixed positive missing rate the sign-preserving class has at most linear information under the same action budget. Arbitrary-coherent optimality remains open; the refresh is only an attainable lower bound. Local information is evaluated at the compensated origin, not as a rank-sensitive limiting QFI or a guarantee of precision over unknown frequencies on a fixed band. At finite residual detuning stochastic phase fluctuations can dephase the logical state.

## A changed allocation decision

Take weights $`(1,3)`$, rates $`(1,2)`$, missed-count limits $`(0,3)`$ and budget rate one. The perfect-record greedy policy spends all planned action on site 2. Under missed marks the objective instead gives:

| Protection fractions | Coefficient |
| --- | ---: |
| $`(0,1/2)`$ (perfect-record priority) | 1.024894 |
| $`(1,0)`$ | 1.000000 |
| $`(0.8,0.1)`$ | 1.075357 |

This feasible split improves both endpoints. The allocation problem is no longer the original linear knapsack. For one site with rate and action rate both one, a coherent refresh gives coefficient 0.186911 even without reports; the sign optimum at missed-count limit ten gives 0.095000.

[Related work](../references/RELATED_WORK.md#missed-marks-and-the-information-boundary) distinguishes the new allocation converse from inherited monitored metrology and repetition recovery. [Finite reproduction](../verification/README.md#independently-missed-marks) checks the kernels, allocation example and parity copying/refresh. The theorem is analytical.
