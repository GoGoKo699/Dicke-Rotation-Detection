# Two scales for one binary experiment

Write $`J_z,J_x,J_y`$ for sums of Pauli matrices divided by two, with ℏ=1. The symmetric n-spin Dicke basis has magnetic numbers from −n/2 to n/2. Initially use an equal **mixture** of the k+1 levels from −k/2 through k/2. Discard k spins without reading their state. Let ρ be the result, supported on spin $`s=(n-k)/2`$. Test ρ against $`U\rho U^\dagger`$ with $`U=e^{-i\theta J_y}`$ acting on survivors. Priors are equal, and each of r independent blocks has the same hypothesis. Allow any joint measurement.

**Theorem.** As even k grows with even $`n\ge k^3`$, the smallest positive angle giving any prescribed success strictly between 1/2 and 1 has order

```math
\frac{1}{n}\max\left\{\frac{k}{r},\frac{k^{3/4}}{\sqrt r}\right\}
```

uniformly in integer r ≥ 1. The one-block quantum Fisher information has order $`n^2/k^{3/2}`$. This is a detection threshold for the stated probe. No angle estimator or optimum over inputs is assumed.

## Populations after loss

Put $`p_m=\langle m|\rho|m\rangle`$, setting missing populations to zero. The marginal is diagonal since distinct surviving counts of a given input imply orthogonal lost counts. Symmetry gives $`p_{-m}=p_m`$. Counting strings with ℓ up spins lost gives, for $`0\le m\le k`$,

```math
p_m=\frac1{k+1}\sum_{\ell=0}^{k-m}
\frac{\binom k\ell\binom{n-k}{s+m}}
{\binom n{n/2+m+\ell-k/2}}.
```

In each summand the fraction equals $`b_\ell(1+O(k^2/n))`$, where $`b_\ell=2^{-k}\binom k\ell`$. Indeed its ratio to the binomial coefficient counts the probability of a specified pattern in k draws without replacement, each conditional probability $`(1+O(k/n))/2`$. For common terms when m increases by one, the ratio of consecutive fractions is $`1+O(k/n)`$ by the adjacent binomial ratios. Thus for $`j=k-m`$ and $`F_j=\sum_{\ell\le j} b_\ell`$,

```math
p_m\asymp F_j/k,\qquad
p_m-p_{m+1}=\frac{b_j}{k+1}(1+O(k^2/n))+O(k/n)p_m .
```

On any fixed-width scaled shoulder $`|m-k/2|\le B\sqrt k`$, Stirling gives $`b_j\asymp_B k^{-1/2}`$ and $`F_j\asymp_B1`$ by summing a neighboring strip. Therefore the **square-root** population drops by order 1/k at each step there.

## Summed slope and Fisher information

The squared square-root gradients sum to order $`k^{-3/2}`$. The shoulder gives the lower bound. For the upper, bound each square by $`(p_m-p_{m+1})^2/p_m`$ for m nonnegative, then reflect. The total is at most a constant times

```math
\frac1k\sum_{j=0}^k\frac{b_j^2}{F_j}+(k/n)^2 .
```

To see that the sum is $`O(k^{-1/2})`$, use $`F_j\ge1/2`$ above the center. Below it, put $`u=k/2-j`$. Then $`b_j/F_j\le C(1/\sqrt k+u/k)`$. For $`j\le k/4`$ this follows from the trivial bound one. Otherwise sum the last $`1+\lfloor c k/(u+\sqrt k)\rfloor`$ terms of the cumulative distribution with c small. Each is comparable to the last because the product of l successive ratios $`(j-i)/(k-j+i+1)`$ has log magnitude $`O((lu+l^2)/k)`$ in this range. Average the resulting bound under b using its variance k/4.

The spectral formula for rotation Fisher information is

```math
4\sum_{m=-s}^{s-1}|\langle m+1|J_y|m\rangle|^2
\frac{(p_{m+1}-p_m)^2}{p_{m+1}+p_m}.
```

Omit zero denominators. The fraction lies between one and two times the squared root gradient. The spin matrix element has magnitude $`\sqrt{(s-m)(s+m+1)}/2`$, of order n throughout the contributing region. This proves the local statement.

**Continue with [From finite rotations to a test on r blocks](finite-angles.md).**

[Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
