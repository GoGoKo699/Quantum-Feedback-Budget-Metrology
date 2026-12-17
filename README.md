# Quantum Feedback Budget Metrology

**How much feedback does a noisy quantum sensor need, and what if some errors are never reported?** A transverse flip reverses the sign of subsequent frequency accumulation. An observed mark reports its site and time; a physical counterpulse restores the sign.

For a fixed array, let $`w_i`$ be the signal strength of site $`i`$, $`\gamma_i`$ its flip rate, and $`b`$ the allowed control action per unit time. With perfect, immediate reports, the optimal long-time local Fisher information is

```math
\lim_{T\to\infty}\frac{F_{\mathrm{opt}}(T,B)}{T^2}
=\left[
\max_{\substack{0\le x_i\le1\\ \sum_i\gamma_i x_i\le b}}
\sum_iw_ix_i
\right]^2,\qquad B/T\to b .
```

The GHZ protocol protects sites in order of decreasing $`w_i/\gamma_i`$, stops applying corrections at the hard cap, and uses the full record in a final parity measurement. For identical sensors, a cap equal to a fraction $`\alpha`$ of the mean number of flips preserves the fraction $`\min(1,\alpha)^2`$ of the noiseless information. For two equally sensitive sensors with flip rates one and three, prioritizing the quieter sensor gives **four times** the long-time information of equal protected time at the same cap.

| Question | Result |
| --- | --- |
| What is the limit at zero feedback delay? | The allocation law is sharp against arbitrary causal coherent controls and noiseless ancillas under the stated action charge. |
| How does delayed pulse feedback change the allocation? | For controls preserving each $`Z_i`$ up to sign, the sharp rule replaces $`w_i`$ by $`w_i e^{-2\gamma_i\delta}`$ at delay $`\delta`$. |
| Can coherent control beat the delayed pulse rule? | Yes. A sensor–ancilla refresh exceeds the sign-preserving class at the same action cap. |
| What if some errors are never reported? | The sharp sign-preserving coefficient is set by the expected missed count per site; fixed nonzero missed rates on all sites destroy quadratic-in-time information. A coherent refresh retains it even without external marks. |

## Missed marks change the allocation

For one unit-weight sensor let $`\alpha=\min(1,b/\gamma)`$ and let the expected number of hidden flips tend to $`\kappa=\lim\mu(T)T`$. The optimal sign-preserving coefficient is

```math
\lim_{T	o\infty}\frac{F^*_{\mathrm{sign}}(T,B)}{T^2}
=\frac{\alpha}{\kappa}-\frac{1-e^{-2\kappa\alpha}}{2\kappa^2}
\quad(\kappa>0).
```

At $`\kappa=0`$ it equals $`\alpha^2`$. The [finite-array theorem](science/missed-marks.md) gives an explicit nonlinear allocation replacing the perfect-record knapsack, and attains it with terminal-only syndrome logging. Under the same one-sensor action cap, periodic coherent refresh retains a positive local quadratic coefficient even when no external marks are reported.

## Read the science

| To inspect | Read |
| --- | --- |
| Monitoring, hard cap, local criterion and theorem | [Model and results](science/model.md) |
| Pulse priorities, explicit parity estimator and finite examples | [Protocol](science/feedback.md) |
| Compensated-jump proof and the no-feedback benchmark | [Fisher-information bound](science/fisher-bound.md) |
| Delayed marks, revised priorities and a coherent separation | [Feedback latency](science/latency.md) |
| Missing marks, exact allocation, and terminal-only syndrome logging | [Missed marks](science/missed-marks.md) |
| Established ingredients and related sensing models | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| Commands and numerical checks | [Verification](verification/README.md) |

These are fixed-array, local-frequency results under a hard bound on changes to physical signal observables. The perfect-report zero-delay theorem allows arbitrary coherent controls; the delay and missed-mark optima are for sign-preserving controls only. The model supplies preparation, classical mark processing and terminal readout, not intermediate ancillary syndrome measurements with outcome-conditioned feedback. Noiseless scratch and its gates are separate resources. The general coherent optimum under delayed or incomplete reports remains open.

## Learn the project

The educational anchor is Francesco Albarelli and Marco G. Genoni's *A pedagogical introduction to continuously monitored quantum systems and measurement-based feedback* (2024). The [monitoring bridge](learning/MONITORING_BRIDGE.md) connects the tutorial's jump and feedback rules to this model. The [30 milestones](learning/MILESTONES.md) develop the protocol, converse, delay and missed-mark results in order. The [reading guide](llms.txt) connects specific questions to their source.

## Reproduce the finite checks

From the repository root, run

```sh
python3 verification/run_checks.py
python3 verification/check_missed_marks.py
```

The checks use Python's standard library. They test the telegraph benchmark, hard-capped protocol, parity readout, heterogeneous allocation, delayed control, missed-mark kernels and syndrome logging. The general and asymptotic statements follow from the analytical proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
