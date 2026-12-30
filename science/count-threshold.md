# Resolving a rotation after an inefficient photon count

An array of N excited atoms decays only through the collective lowering operator. At $`Nt=\ln N+s`$ for fixed s, keep the total r from independent detection at fixed efficiency $`\eta\in(0,1)`$, with $`r/(N\eta)\to1/2`$. Compare the resulting state to its rotation about y through $`1/\sqrt N`$ with equal priors in one joint test. Use generators equal to half the summed Pauli operators.

The [conditional counting analysis and trace-norm proof](https://github.com/GoGoKo699/Dicke-Counting-Entanglement/blob/360a17b3743288a663ca0ed5efaae12550988931/science/count-threshold.md) give limiting trace distance

```math
D=\mathbb E_{\phi}\,\mathrm{erf}
\left(\frac{|\cos\phi|}{4}\sqrt{\frac{\eta}{1-\eta}}\right)
```

for uniform azimuth. Success is $`(1+D)/2`$. At efficiencies 0.75 and 0.95 the distances are respectively 0.29865505 and 0.62331614. A pure product has squared overlap at least $`\cos^{2N}(1/(2\sqrt N))`$ and can attain it. Mixtures obey the resulting trace-distance ceiling by convexity. The limiting ceiling is 0.47031821, crossed exactly for efficiencies above approximately 0.89546731.

## How to use the azimuth

The [finite-rotation cosine law](finite-angles.md) describes displacements of individual levels. For a smooth count distribution we can retain a second coordinate when deciding between the two hypotheses.

1. Group consecutive Dicke levels into windows of $`\lfloor N^{1/4}\rfloor`$ levels. Resolve the window and the discrete Fourier index within it. Complete the basis arbitrarily on any short remainder.
2. Use $`x=(a-r/\eta)/\sqrt N`$ at the window's first level a, with $`\phi`$ the corresponding Fourier angle. Compare the centered normal density of variance $`(1-\eta)/(2\eta)`$ at x and at $`x-\cos\phi/2`$.
3. Choose the larger likelihood. A reversal of the rotation sign reverses the shift.

Indeed on central windows the scaled count is nearly constant, and the rotated observable differs by $`-J_x/N+o(1)`$ in operator norm. Its transverse term tends locally to minus one quarter times each of the two adjacent shifts. Fourier vectors diagonalize those shifts up to vanishing endpoint error. Applying the Gaussian density preserves the vanishing vector error by the spectral theorem. After division by $`\sqrt N`$ the errors sum to vanishing trace norm on every fixed scaled range of x. The two retained traces approach one as the range grows. Hence the classical decision attains the joint optimum. Averaging the shifted likelihood first would throw away the measured Fourier index.

The comparison conditions on the count. No improvement per preparation including failed selections is claimed. The initial mixture and generator scale differ from the uniform band with particle loss in the [multiple-trial theorem](results.md).

[Overview](../README.md)

[Companion analysis in Dicke-Counting-Entanglement](https://github.com/GoGoKo699/Dicke-Counting-Entanglement/blob/360a17b3743288a663ca0ed5efaae12550988931/science/count-threshold.md). Convert the conditional Dicke histogram into a trace-norm approximation at the moving count center.
