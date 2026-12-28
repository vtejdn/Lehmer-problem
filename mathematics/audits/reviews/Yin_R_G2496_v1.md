---
author: Yin
---

# Independent review of the clipped volume bound in C933 v200

## Finding

At 2026-12-28T11:44 UTC I found no gap in [C933 v200](../../claims/Yin_C_G0933_v200.md#statement), including (1)–(5) and the unweighted divergence at and below the threshold.
I reviewed the entire candidate before assessment, 208 lines, 11,020 bytes, SHA-256 `6069E31D6065BEA5181C68FF67E373ECC62F3DB101CE8B2EDE37236D17D26C93`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing the proof.
I received the assigned candidate and scope, formed my first findings from the mathematics and the translation model, and only then consulted the earlier assessment and review of that model.
After flagging an attribution question I checked the author's revised correlation proof and source comparisons against the final candidate above.

### Volume and growth

For every finite \(r\ge1\), spectral radius below one gives summable row norms even with Jordan blocks.
The spanning hypothesis gives \(0<V<\infty\), and invertibility gives \(0<\mu<\infty\) under this spectral bound and preserves spanning after any finite shift.
For \(0\le c\le1\) each shell \(A^{-j}K\setminus A^{-(j-1)}K\), \(j\ge1\), contributes at least \(V(1-e^{-\mu})e^{-c}e^{(1-c)j\mu}\), since \(F\le j\mu+1\) there.
For \(c<0\) the integrand is at least one.

The extremizer in (2) exists by compactness, and translating either half-space costs at most \(x/M\) in the exponent.
The hyperplane has zero mass, so the two lower bounds give \(\Pr(Y>x)\ge e^{-x/M}\).
The shift identity \(H(u)-H(Au)=\mu|hu|\) and the absolute determinant give \(\mathbb E e^{-\mu Y}=e^{-\mu}\).
Subtracting the integrated tail from one therefore gives \(\mu M\le e^\mu-1\).
The logarithmic decrement is at most \(\mu\) by the resulting norm ratio and at most \(\mu|hu|\) by the unit Lipschitz bound.
The remainder after summing tends to zero since \(A^ju\to0\).

### Correlation and scalar comparison

For row values \(\alpha,\beta\) the inner product of the translated exponentials is \(e^{\alpha+\beta-2\max(\alpha,\beta)}=e^{-|\alpha-\beta|}\).
Tensor products multiply these kernels, and the factor \(1/\sqrt2\) in each odd part gives exactly \(f(u-v)-f(u+v)\), also for the empty product.
The substitution has absolute Jacobian \(2^r\).
The rate-two strip probabilities multiply to the required weight by continuity from above even for countably many rows.
Tonelli gives \(\mathbb E\operatorname{vol}(K)^2=2^{-r}(\int e^{-B})^2<\infty\) for the random intersection.
The tensor \(D\) is bounded and continuous with separable range, so Fubini gives the expected squared norm and hence (3).

For (4) the nonzero row gives an atomless projection with full support.
The half-space integral after translation has fixed convex domain, and equivalence of norms supplies locally uniform exponential domination for the successive marginal integrals.
The normalized quantile transport on each open interval has positive derivative \(f/(g\circ T)\).
The interpolation has derivative at least \((T')^\theta\), giving the stated marginal inequality and thus log concavity of \(S\).
For \(0<s<1\) we have \(0<a<1\).
Unless the tails coincide, equality of their integrals with weight \(e^{-sx}\) forces both signs of their difference.
Since \((\log S(x)+\kappa x)/x\) is nonincreasing, the positive part comes first.
Subtracting the value of \(e^{-(1-s)x}\) at a crossing gives \(1-L(1)\ge1/(1+\kappa)\), with equality allowed, and \((1-a)(1+\kappa)=1-a+sa\).

### Replacement and limit

Each \(B_i\) is a norm, \(h_i\ne0\), and adding \(M\) preserves the norm property even when \(M=0\).
Applying (3) before tilting by \(e^{-M}\) gives the lower bound \(a\ge e^{-\mu}\) from the ratio of successive normalizing integrals.
Thus \(1-(1-s)a\le1-e^{-c\mu}=q\), and (4) gives \(1-q+qL(1)\le a\), the direction needed in (5).
The chord bound on \([0,1]\) and the constant clipped value beyond one justify the factorwise majorant.
In reverse order each replacement extends the deterministic tail by one row, leaving nonnegative coefficients for the earlier factors.
Integrating the dilated ball volumes gives \(r!V(\mu/s)^r\).
The product decreases while the exponential of the remaining tail tends to one.
Fatou applies to the nonnegative combined integrands and bounds the integral of the pointwise minorant \(e^{-cF}\).
For \(c>1\) and \(0\le\gamma<c-1\), (2) reduces the estimate to \(c-\gamma>1\).
Concavity against the chord from zero to one gives the claimed uniform base for \(0<\mu\le1\), retaining the dimension dependence.

### Source and application limits

In C933 v199 the additional excluded length is \(b\rho_b(z_j)\) for \(0<b\le1/2\).
Poisson averaging gives (6), and decreasing intersections extend the survival probability to the past.
For real differences \(b h_j u\) without wrapping and intensity parameter \(t=c\mu\), integrating the survival probabilities over the displacement parameters gives the expected feasible volume there.
The proof supplies no bound on arbitrary wrapped representatives or conditional posterior volumes and does not resolve the common Task.

I checked Pre73 in the journal scan, (1.1) on p. 335 and Theorem 6 on p. 342.
The last inequality of its proof explicitly supplies the log concavity missing from the wording of the conclusion.
The translated integrand is jointly log concave and the fixed integration region is \((0,\infty)\times\mathbb R^{r-1}\).
I checked FLV22, arXiv:2001.07453v4, Lemma 4.2 on p. 15 and reference 6 on p. 37.
Its compact-space criterion (15)–(16) motivates the two-copy comparison, while the real-space proof verifies positivity directly.
These passages supply attribution and comparison only.
I did not audit Prékopa's earlier integral inequality, Ginibre's original article, the other assertions of C933 v199 or the development history.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0933_v200.md#origin) | Unwrapped model, normalization and purpose. |
| [Finding](#finding) | [Volume bound](../../claims/Yin_C_G0933_v200.md#statement) | All matrix, row and parameter hypotheses, (1), uniformity and divergence. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0933_v200.md#growth) | Both inequalities in (2) and the telescoping limit. |
| [Finding](#finding) | [Correlation](../../claims/Yin_C_G0933_v200.md#correlation) | Real Gram representation, countable rows and integral exchanges in (3). |
| [Finding](#finding) | [Tail](../../claims/Yin_C_G0933_v200.md#tail) | Marginal proof for any norm and the crossing comparison in (4). |
| [Finding](#finding) | [Replacement](../../claims/Yin_C_G0933_v200.md#replacement) | Tilt, (5), iteration, limit, moments and scope. |
| [Finding](#finding) | [Observation model](../../claims/Yin_C_G0933_v199.md#statement) | Mark law and intensity normalization only. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0933_v199.md#translation) | Formula (6) and its real strict-past comparison. |
| [Finding](#finding) | [Model decision](../../claims/Yin_C_G0933_v199.md#decision-random-exclusions) | Selection of the translation calculation. |
| [Finding](#finding) | [Earlier review](Yin_R_G2492_v1.md#finding) | Coverage of (6) and its unwrapped limit. |
| [Finding](#finding) | [FLV22](../literature/FLV22/readme.md#ginibre) | Compact-space analogy and double-sample method. |
| [Finding](#finding) | [Pre73](../literature/Pre73/readme.md#edition) | Theorem 6 and the final inequality in its proof. |
| [Finding](#finding) | [Observation test](../../strategies/Yin_S_G0043.md#threshold) | Context of the volume question only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the intermediate result. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and distinction from completion. |
