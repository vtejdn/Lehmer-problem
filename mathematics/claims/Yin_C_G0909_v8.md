---
author: Yin
---

# Which lists outside the unit disk come from integer polynomials?

<a id="test"></a>
## An arithmetic test using only the exterior points

**Definition.** Let \(\Lambda\) be a finite nonempty conjugation-invariant multiset of complex numbers of modulus greater than one, with no algebraicity assumed.
Call it admissible if it is exactly the exterior multiset of a monic integer polynomial, counting multiplicities.
Put \(\mu=\sum_{\lambda\in\Lambda}\log|\lambda|\), and for positive integer indices define
\[
       r_n=\frac1n\sum_{\lambda\in\Lambda}(\lambda^n-\bar\lambda^{-n}),
       \quad u_n=\sum_{a\mid n}\frac{\mu_{\rm M}(a)}a r_{n/a},
       \quad \epsilon_n=u_n-\lfloor u_n+1/2\rfloor,
       \quad h_n=\sum_{a\mid n}\frac{\epsilon_{n/a}}a,                 \tag{1}
\]
where \(\mu_{\rm M}\) denotes the Möbius function.
In particular \(u_n\) is real and the tie convention is fixed.
The following conditions are equivalent:

1. The list is admissible.
2. For every \(\delta>0\), \(\epsilon_n=O_{\Lambda,\delta}(n^{-1+\delta})\).
3. For some \(1<p<2\), \(\sum_{n\ge1}|\epsilon_n|^p<\infty\).
4. The sequence \(h\) belongs to \(\ell^2\).

In particular for a single real \(\lambda>1\), condition 3 characterizes the union of Pisot and Salem numbers.
Equivalently one can use the distances to integers of
\[
                    \frac1n\sum_{a\mid n}\mu_{\rm M}(a)\lambda^{n/a}   \tag{2}
\]
in that condition.
The test concerns a divisor sum and division by \(n\), not ordinary nearest integers to \(\lambda^n\).
For a singleton the minimum of the exterior root must divide any realizing polynomial and conversely realizes the list if all other conjugates have modulus at most one.
These are precisely the two cases, according as no other conjugate or some other conjugate lies on the circle.

**Qualification.** The preceding converse is not valid from the modulus condition alone.
Use the [corrected singleton argument](Yin_C_G0909_v9.md#criterion), including algebraic integrality and the source of the Salem criterion, in place of those two sentences.

The difference between (2) and \(u_n\) is bounded by the divisor count \(\tau(n)\) divided by \(n\), whose sequence is in every \(\ell^p\) with \(p>1\), and distance to the integers is Lipschitz.

<a id="arithmetic"></a>
## From rounding to an integral meromorphic germ

Write \(K,J\) for the [inverse divisor operators](Yin_C_G0909_v7.md#coefficients) in (1), so \(u=Kr\), \(h=J\epsilon\).
For an admissible list reverse the realizing polynomial to obtain a constant-one integer polynomial \(P\) with the original nonzero roots as bases in the factors \(1-\alpha z\).
Let \(d\) be its degree and \(c_n\) the sum of the \(n\)-th powers of the reflected bases divided by \(n\), reflecting \(\alpha\) to \(1/\bar\alpha\) only for \(|\alpha|>1\).
The [integral Euler exponents](Yin_C_G0147_v180.md#last) are \(K(c+r)\), so
\[
                 |\epsilon_n|\le |(Kc)_n|\le d\,\tau(n)/n.
\]
For each fixed \(\delta>0\), \(\tau(n)\ll_\delta n^\delta\): for large primes \(p\) use \(a+1\le2^a\le p^{a\delta}\) and for each remaining prime bound \((a+1)p^{-a\delta}\) uniformly.
This gives 2 and hence 3.
For 3 implying 4 use the divisor convolution inequality in the [proof of (10)](Yin_C_G0909_v7.md#integers) with output exponent two and kernel \(1/a\) of exponent \(s\) given by \(1/s=3/2-1/p\).
Here \(s>1\); the proof for finite sequences extends by truncation and the coordinatewise finite sums.

Assume 4 and put
\[
       B(z)=\prod_{\lambda\in\Lambda}\frac{1-\lambda z}{1-\bar\lambda^{-1}z},
       \qquad F(z)= B(z)\exp\left(\sum_{n\ge1}h_nz^n\right).
\]
The exponential is holomorphic and zero-free in the disk by Cauchy–Schwarz.
The product \(B\) is analytic through the closed disk, with constant boundary modulus \(e^\mu\) and constant coefficient one.
Writing \(k_n=\lfloor u_n+1/2\rfloor\), the formal logarithm of \(F\) has coefficients \(-r_n+h_n=-(Jk)_n\).
Consequently \(F=\prod_{n\ge1}(1-z^n)^{k_n}\) as a formal series and all its Taylor coefficients are integers.
The formal equality does not assert convergence of that product throughout the disk.
For \(0<\rho<1\) the mean positive logarithm of \(F(\rho z)\) over normalized arclength is at most \(\mu+\|h\|_2\), by the maximum modulus principle for \(B\) and Parseval for the series in the exponential.
The [integral meromorphic series theorem](Yin_C_G0147_v201.md#poles) applies with no poles, making \(F\) a quotient of coprime integer polynomials with both constant terms one.
Its reduced numerator thus has exactly the interior zeros \(1/\lambda\) with the prescribed multiplicities.
Reversing the numerator gives a monic integer polynomial realizing the list, as required.

<a id="scales"></a>
## A necessary concentration on the initial scales

**Definition.** Use the dyadic sequence norm \(Y_p(v)=\sup_{l\ge0}(\sum_{2^l\le n<2^{l+1}}|v_n|^p)^{1/p}\) for \(1\le p<2\), and set
\[
    \mathcal B_p(v)=\inf_{v=x+y}\big(\|x\|_{\ell^2}+Y_p(y)\big).
\]
The exterior rounding and the option of a separate error on each dyadic interval were proposed in a strategy investigation for Yin.
No admissibility assumption is needed for the following lower bounds.
Let \(N\) be the first \(n\) with \(|u_n|\ge1/2\), and truncate the sequences to \(n<N\), writing the truncation as \(v^{<N}\).
For all sufficiently small \(\mu>0\),
\[
       \mathcal B_p(h^{<N})\gg_p\mu^{-1/2},\qquad
       Y_p(\epsilon^{<N})\gg_p\mu^{-1/2}.                              \tag{3}
\]
Indeed \(N\) exists since otherwise \(|r_n|\le(1+\log n)/2\) would give a holomorphic logarithm for \(B\) on the disk despite its zeros.
On this prefix \(k_n=0\), hence \(h_n=r_n\).
Use the [analytic factorization](Yin_C_G0909_v7.md#analytic) with numerator \(B\) and denominator one: the sum of squares of the nonconstant Taylor coefficients of \(B\) is \(e^{2\mu}-1\).
The [first crossing estimate](Yin_C_G0909_v7.md#crossing) therefore gives \(\|Mr\|_2\gg\mu^{-1/2}\), where \(M\) uses only indices below \(N\).
The two [matrix bounds](Yin_C_G0909_v7.md#matrix) applied to any decomposition give the first assertion of (3).
For the second, take \(p<q<2\) and apply that assertion with \(q\) and \(x=0\), then use \(Y_q(h^{<N})\ll_{p,q}Y_p(\epsilon^{<N})\) by the [block convolution estimate](Yin_C_G0909_v7.md#integers).

Thus to force a uniform Lehmer gap it would suffice to bound \(\mathcal B_p(h)\) uniformly for admissible lists with \(0<\mu\le1\), or even to make it \(o(\mu^{-1/2})\) along a subsequence of every shrinking sequence of such lists.
Indeed the first and last nonzero coefficients of any integer polynomial of measure below \(\log 2\) have absolute value one, and its exterior list gives exactly that measure.
Truncation cannot increase \(\mathcal B_p\).
Condition 4 gives finiteness for each individual input but supplies no uniform estimate.
For general sequences \(\mathcal B_p\) can stay bounded even when the quadratic norm tends to infinity, as for ones at the first entries of successively many dyadic intervals and zeros elsewhere.

<a id="controls"></a>
## Arithmetic controls for the proposed upper bound

The irreducible rational [one-prime models](Yin_C_G0910_v6.md#range) and [models with integral initial coefficients](Yin_C_G0916_v5.md#model) have a genuine denominator in the monic minimum of their exterior root.
They therefore fail condition 3, since that condition would make the root an algebraic integer.
An initial segment of the rounding test cannot substitute for its infinite tail.
Appending any cyclotomic products as in the [reducible trace tests](Yin_C_G0147_v125.md#tests) leaves the exterior list and all the sequences in (1) unchanged.

On any family of admissible lists with realizations of uniformly bounded coefficient length, even \(\|h\|_2\) stays bounded.
Indeed \(\|c\|_2\) is bounded by the [second moment estimate](Yin_C_G0147_v203.md#moment) for the reversed polynomial and the reflected Fourier formula, since the total measure is at most the logarithm of the length.
Put \(e=K(c+r)\) and \(b=e-k\).
Then \(b=Kc+\epsilon\), so \(|b_n|\le2|(Kc)_n|\) wherever the integer \(b_n\) is nonzero.
The [restricted Gram estimate](Yin_C_G0909_v7.md#integers) applied on any finite prefix with \(x=c,y=0\) bounds \(\|Jb\|_2\) uniformly there: only integrality and this domination are required for (9).
Since \(h=Jb-c\), the claim follows by increasing the prefix.
This includes the [growing Salem family](Yin_C_G0925_v1.md#salem) \(z^n(z-3)+1-3z\) for odd \(n\ge3\), of length eight.
The bound on this family gives no estimate for unrestricted admissible lists.

## Assessment history

### Decision exterior-multisets

| Field | Value |
| --- | --- |
| date | 2026-12-12T16:09 |
| status | proved |
| reason | Integral Euler exponents give the decay for each realization. Conversely the rounded series is integral and has bounded characteristic, and the recovered numerator has exactly the required interior zeros. This decision covers the multiset criterion, the distance replacement in (2), the concentration bounds and controls. The separate singleton classification uses the corrected version, not the unqualified converse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exterior test](#test) | Conditions 1–4 on all the stated multisets, and the equivalent distances in (2). The classification by conjugates is assessed in v9. Both lower bounds, without admissibility, and a sufficient upper estimate for the gap. Rational and reducible tests and the bounded-length family. |
| argument | [Distance comparison](#test) | Discarded inverse powers and the Lipschitz estimate only. |
| argument | [Integral germ](#arithmetic) | Necessity, convolution, normalization, integrality, rationality and reversal. |
| argument | [Concentration](#scales) | First crossing and truncation of the mixed and dyadic norms. |
| argument | [Controls](#controls) | Failure of integrality, invariance of the exterior list and the restricted Gram argument. |
| dependency | [Euler expansion](Yin_C_G0147_v180.md#last) | Integral formal exponents for constant-one polynomials. |
| dependency | [Meromorphic series](Yin_C_G0147_v201.md#poles) | Rationality in the pole-free case and coprime normalization. |
| dependency | [Divisor maps](Yin_C_G0909_v7.md#coefficients) | Inversion and reflected Fourier coefficients. |
| dependency | [Analytic factors](Yin_C_G0909_v7.md#analytic) | Exterior Blaschke product alone. |
| dependency | [Matrix](Yin_C_G0909_v7.md#matrix) | Both norms on the absolute matrix. |
| dependency | [Crossing](Yin_C_G0909_v7.md#crossing) | Strict prefix with denominator one. |
| dependency | [Integral bounds](Yin_C_G0909_v7.md#integers) | Restricted Gram matrices and both forms of the divisor convolution bound. |
| dependency | [Second moment](Yin_C_G0147_v203.md#moment) | Bounded-length realization. |
| dependency | [One denominator](Yin_C_G0910_v6.md#range) | Genuine denominator of the minimum. |
| dependency | [Initial coefficients](Yin_C_G0916_v5.md#model) | Rational root model with a prescribed integral prefix. |
| dependency | [Reducible models](Yin_C_G0147_v125.md#tests) | Adjoining cyclotomic products. |
| dependency | [Salem example](Yin_C_G0925_v1.md#salem) | The length-eight family at odd delays. |
| review | [Independent review](../audits/reviews/Yin_R_G1484_v1.md#finding) | All four sections with the explicit exception to the singleton explanation. |

The [next version](Yin_C_G0909_v9.md#criterion) supplies the corrected singleton proof and a separate rearrangement test.

## Current assessment

[Selected decision](#decision-exterior-multisets)
