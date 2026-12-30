# How many trials reveal a Dicke rotation?

Large Fisher information can overstate what a single spin experiment resolves. Mix k+1 central Dicke levels uniformly, lose k particles and test a transverse rotation on r independent blocks. For even n ≥ k³ and growing even k, the **crossover occurs at roughly √k trials**.

| Trials | Smallest detectable angle, up to constant factors |
| --- | --- |
| r ≤ √k | k / (nr) |
| r ≥ √k | k³ᐟ⁴ / (n√r) |

An edge of the occupied band contributes strongly to the local sensitivity. Only about one in √k blocks samples the transition region created by particle loss. The result is for a binary test with collective readout.

## Read and reproduce

- [Model and theorem](science/results.md) · [From finite rotations to a test on r blocks](science/finite-angles.md)
- [Learning guide and 30 milestones](learning/README.md) · [Bibliography and comparisons](references/README.md) · [Reader map](llms.txt)
- Run `python3 verification/check.py` from the repository root. [Requirements and expected output](verification/README.md)

## A single rotation test after counting

At half emission the limiting single-test advantage over all separable probes starts above efficiency 0.89546731. A joint readout resolves an azimuth that the count alone discards.

[Derivation](science/count-threshold.md) · [Dicke-Counting-Entanglement](https://github.com/GoGoKo699/Dicke-Counting-Entanglement)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
