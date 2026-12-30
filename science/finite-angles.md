# From finite rotations to a test on r blocks

Let $`x=n|\theta|`$. We prove for $`0\lt x\le k`$ that the single-block affinity deficit satisfies

```math
A=1-\mathrm{Tr}(\sqrt\rho\,U\sqrt\rho\,U^\dagger)
=\tfrac12\sum_{m,l}(\sqrt{p_m}-\sqrt{p_l})^2
|\langle l|U|m\rangle|^2
\asymp\min\{x^2/k^{3/2},x/k\}.
```

## Upper estimates

Integrating the derivative of the rotated square root bounds A by $`\theta^2\|[J_y,\sqrt\rho]\|_2^2/2`$ in Hilbert–Schmidt norm. The [summed slope](results.md) gives the quadratic bound. By the Powers–Størmer inequality A also lies below trace distance (half trace norm). Indeed, in an eigenbasis of the difference of the two positive square roots their off-diagonal entries agree. The absolute difference of diagonal entries of the squared operators dominates the squared difference of their diagonals, term by term. Summing proves the bound. Rotating before the partial trace gives the same states by covariance. Before loss, only two boundary pairs contribute to the commutator of the uniform mixture with the generator. Its trace norm is O(n/k), giving the linear bound by integration and contractivity.

## A rotation moves weight outward

Starting at m in the occupied band, let D be the change in magnetic number upon measuring along z after rotation. Its moments are those of

```math
B=J_z\cos\theta-J_x\sin\theta-mI
```

in state m. The mean is $`m(\cos\theta-1)=o(x)`$ uniformly. The second moment is the squared mean plus $`\sin^2\theta\,[s(s+1)-m^2]/2`$, hence of order x². The fourth moment is $`O(x^2+x^4)`$ because $`B|m\rangle`$ has norm O(x), is supported within one step of m, and B on that three-level space has norm O(1+x) into the full space.

For x above a small fixed positive constant, interpolation of first absolute, second and fourth moments gives $`\mathbb E|D|\ge c x`$. With the negligible mean this gives the same order for the positive part. Values below ax contribute at most ax and those above bx contribute at most $`\mathbb E D^2/(bx)`$. Hence for suitable constants $`0\lt a\lt1\lt b`$ the interval [ax,bx] has probability bounded below. For smaller x, direct first-order expansion of U gives probability at least $`c'x^2`$ of D=1 because the amplitude remainder is O(x²) and the first-order term has magnitude comparable to x.

## Sum over both regimes

For small x, use that adjacent transition on order √k shoulder levels, each with root drop of order 1/k. For the remaining x up to $`M\sqrt k`$ with M any fixed constant, use outward movement in [ax,bx] on the same starting levels. The entire displacement stays inside a fixed enlarged shoulder, so the root drop is at least a constant times x/k. Both arguments give the quadratic lower bound on their ranges.

For $`M\sqrt k\le x\le k`$, start at integer m between $`k/2-ax/2`$ and $`k/2-ax/4`$. There are order x such levels. An outward step of at least ax goes from a population bounded below by a constant over k to a much smaller one. Indeed the binomial CDF in the population formula goes from at least 1/2 to at most $`1/(a^2M^2)`$ by Chebyshev, or to zero off the support. Choose M large once. This proves the linear lower bound.

## From affinity to success

For r blocks the affinity is $`(1-A)^r`$. Trace distance lies between one minus this quantity and the square root of one minus its square. The lower estimate again uses Powers–Størmer. The upper follows by comparing canonical square-root purifications with that overlap. Optimal binary success is one half plus half the trace distance.

Consequently an angle smaller by a sufficiently small constant than the scale in [the theorem](results.md) cannot suffice, by the two upper estimates on A. Multiplication of that scale by a sufficiently large constant gives the desired success whenever x stays at most k, since rA can then exceed any prescribed constant. If this choice exceeds k, r is bounded in terms of that constant.

For completeness, even a single block can reach any fixed success below one at $`x=Ck`$ for sufficiently large fixed C. For any starting $`|m|\le k`$, D/x converges in distribution to half the cosine of a uniform angle. To check moments of any fixed order j, only the j-step neighborhood enters powers of B/x. There the diagonal tends uniformly to zero, and the two adjacent entries tend to −1/4 for positive θ. The returning walks give zero odd moments and $`\binom{2l}{l}/4^{2l}`$ at order 2l, precisely the moments of that compactly supported law. Moment convergence gives weak convergence, uniformly by the same argument for every sequence of starting levels. The probability of remaining inside the original support is bounded by the chance of $`|D/x|\le 2/C`$. The limiting distribution has no atom at zero. Measuring whether the output left the band therefore suffices. This closes the bounded-r case.

[Model and theorem](results.md) · [Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
