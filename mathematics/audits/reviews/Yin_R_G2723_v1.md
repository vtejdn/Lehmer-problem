---
author: Yin
---

# Independent review of the length criterion for one bounded integer recurrence

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T18:17 UTC I found the full statement and argument of [C986 v5](../../claims/Yin_C_G0986_v5.md#statement) valid at SHA-256 7A97C2FA7052079EB52DD3E62A1B3444CC4A03D4DC411E8ACC3BD3CBCDB869E4.
I worked for Yin in an isolated agent context and took no part in developing the proof.
I reported my initial findings from the fixed text before reading earlier assessments, reviews or source inspections.
I then checked the mathematical inputs, their selected evidence and the comparison example without consulting development discussions, drafts or strategies.
The equivalence holds for each fixed \(B>1/2\), including the restricted test, and the criterion using numerators of degree \(o(d)\) has both stated directions.
The uniform upper bound (1) remains open, so this finding gives no resolution of the unrestricted gap or Task completion assessment.

## Length and volume

The unit end coefficients give unique integral extension from any \(d\) successive entries.
When \(N\ge2d-1\), all \(d\) windows of length \(n=N-d+1\) contain full initial states, including the endpoint \(n=d\).
The first state is nonzero, and a first dependence among its initial \(d\) iterates would make the preceding rational span a nonzero invariant subspace of dimension below \(d\).
Irreducibility excludes this, and a nonzero rational minor remains nonzero over the reals.
The windows therefore span a finite-index sublattice of \(\Lambda_n\), with volume between \(e^{dh_n}\) and \((U\sqrt n)^d\).

I checked the growth bounds with \(g_d=0\) in the initial coordinates.
Dropping the first observation from a longer prefix preserves the next entry and can only reduce the prefix energy, which stays positive by unique extension.
Thus the maximum ratio of squared next entry to prefix energy cannot increase with length, giving nonincreasing increments \(\rho_N\) by the determinant formula.
Extension has all singular values at least one with product \(e^{\rho_N}\), and dropping a coordinate contracts every exterior power.
The determinant modulus on the real expanding subspace of the shift is \(e^\mu\), giving \(\rho_N\ge\mu\).
The evaluation Gram bound uses all roots, with squared Vandermonde modulus \(\delta^d\), so \(g_N\le(N-1)\mu+(d/2)\log(N/\delta)\).
This proves the required inputs to (3) and the counts.
If \(\mu\ge c>0\), absorbing \(\tfrac12\log(n/d)\le cn/(2d)+O_c(1)\) leaves \(n/d=O_{B,c}(\log d)\).
Adding \(d-1\) and allowing \(d\le N<2d-1\) preserve a uniform constant since \(d\ge2\).

## Counts in the cube

Projection gives variance at most \(\sigma^2\) in every ambient coordinate.
The two tails together cost at most \(2\exp(-U^2/(8\sigma^2))=1/(2N)\), so a union bound leaves probability at least \(1/2\) in the section.
Dividing by the maximum density and then by the covolume gives mean translate count at least \((\sqrt{2\pi}\sigma)^d e^{-dh_N}/2\) by tiling the real span.
Taking differences from one fixed point keeps all chosen points distinct and places every coordinate in \([-U,U]\).
Before subtraction, each specified coordinate has at most \(\lfloor U\rfloor+1\le2U\) integer values in its translated interval.
The largest class thus retains at least a fraction \((2U)^{-(d-s)}\) regardless of the positions, proving (4) and (5) with absolute error constants also at \(U=1\), \(s=0\) and \(s=d\).
The origin alone gives the zero lower bound for the logarithm.

For the upper estimate the ball parameter of C986 v2 is \(b=U\sqrt{N/d}\), since its radius is \(\sqrt d\,b\).
The shift is an integral automorphism moving each nonzero proper rational filtration vertex, so the jump bound yields \(h_N-\lambda_-\le\rho_N\).
Using the scalar Gaussian shape \(b^2I\) and \(\gamma=e^{\lambda_-}\) gives the upper bound \(\max(0,\log b-\lambda_-)+\pi+\tfrac12\log2\) per dimension.
The positive part is 1-Lipschitz, giving precisely the two losses \(\tfrac12\log(N/d)\) and \(\rho_N\).
For \(N>d\) the latter is at most \(g_N/(N-d)\le N\mu/(N-d)+d\log N/(2(N-d))\) since \(\delta\ge1\).
For bounded \(\mu\), \(N/d\to\infty\) and \(N=d^{1+o(1)}\), both losses and the lower error \(O(1+\log\log(4N))\) are \(o(\log d)\) independently of \(U\).

## Quantifiers and numerators

If the unrestricted gap fails, the coefficient bound at multiplicative measure at most two gives attained minima and infinitely many strict decreases to zero.
Below \(\log2\) strict improvement forces full degree, no zero roots, irreducibility and unit end coefficients up to sign.
Smyth's strict threshold gives reciprocity eventually.
If any positive power dropped degree, the norm to the smaller field would have smaller degree and positive total logarithmic measure at most \(\mu\), since extensions of each embedding give equal root moduli.
Even equality contradicts the preceding minimum.
This supplies the restricted records.

For every shrinking sequence in the polynomial class, \(A=\min(\mu^{-1/2},\log d)\) diverges and \(A\mu\le\sqrt\mu\).
The floor changes \(N/(d\log d)\) by at most \(1/\log d\), and \(\log(N/d)\le2\log\log d\) eventually.
Substituting the Gram estimate into (4) gives (2) with the nonnegative term \(\log\delta/(2\log d)\) and a strictly positive eventual lower bound.
For fixed \(0<\theta\le1\) and \(s=\lceil\theta d\rceil\) the same substitution in (5) gives at least \(B\theta-1/2-o(1)\) after normalization of the log count by \(d\log d\), uniformly for every prescribed set.
Thus even the capped test with those zeros excludes a shrinking record sequence when \(B\theta>1/2\).

For variable \(s\) write \(\alpha=s/d\) and \(\beta=\mu+1/\log d\).
As \(\alpha/\beta\to\infty\), \(A=(\alpha\beta)^{-1/2}\le1/\beta\le\log d\) eventually, \(A\mu\le\sqrt{\beta/\alpha}\to0\) and \(A\alpha=\sqrt{\alpha/\beta}\to\infty\).
Consequently \(N/(d\log U)=A\alpha+O(1/\log d)\), and \(s\log U=d\log d\) gives the asserted exponent in (5) even after removing one word.
For each extended word, the coefficient of \(z^{i+d}\) in \(PF\) is the recurrence at \(i\) by reciprocity.
The initial \(d-s\) zeros therefore give \(PF=z^{d-s}W\) with \(\deg W<s\), and division by the unit series \(P\) recovers the word uniquely.
Shifting back leaves exactly \(N-d+s\) bounded coefficients starting at degree zero.
Conversely the first nonzero term of the shifted numerator occurs before degree \(d\) and survives division, so a single such \(W\) yields a nonzero integral word.
For \(t=N/d\), the hypothesis gives \(\log U=o(t)\), \(\log d\le\log U\) and \(t\to\infty\).
In (3) the coefficient of \(\mu\) is \(t-2+1/d\) and the upper bound is \(o(t)\), forcing \(\mu\to0\).
The choice \(s=\lceil d\sqrt\beta\rceil\) satisfies \(s/d\to0\) and \(s/(d\beta)\to\infty\) on the shrinking records.

## Comparison and source evidence

On \(n\equiv9\bmod120\), parity and the residues \(1\bmod8\) and \(9\bmod30\) exclude every cyclotomic factor in the cited table.
The unique expanding root tends to the real root of \(z^3-z-1\) above one.
For \(r=\lfloor2\log d/\log3\rfloor\), multiplying the finite geometric sum by \(P\) leaves \(h^r\) modulo \(z^{nr}\), without the earlier counting restriction on the number of blocks.
The blocks are disjoint since \(3(r-1)<n\), and the sum of absolute coefficients in each block is at most \(3^{r-1}\).
The word starts with one, has bound \(d^2\) and length asymptotic to \((2/\log3)d\log d\).
The two Vandermonde factors cancel the product of partial fraction denominators in absolute value, giving \(H=|\operatorname{Res}(P,h)|^r=1\) since \(P(\xi)=-\xi^{n+1}(\xi+1)\) at each root of \(h\) and \(h(0)=h(-1)=1\).
This comparison uses positive limiting measure and supplies no shrinking records.

The selected decisions for C986 v1, v2 and v4 and C933 v35 cover the relevant interfaces.
I found no unresolved premise or source issue in these uses.
I used the recorded inspection of Smyth's theorem, the checked attribution of the fundamental cell argument in R2719 and the source checks cited in R2720 for the slope and Gaussian estimates.
I did not reread the original publications, re-audit the entire chains behind those accepted inputs or review the other determinant estimates in C986 v4.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Length criterion](../../claims/Yin_C_G0986_v5.md#statement) | All fixed exponents above one half, both directions, restricted tests, (2) and the comparison. |
| [Finding](#finding) | [Single solution](../../claims/Yin_C_G0986_v5.md#single) | All windows in (3), the initial states, volumes and the short lengths. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_G0986_v5.md#cube) | All lengths and bounds, prescribed zeros, absolute losses, upper bound and uniform asymptotic. |
| [Finding](#finding) | [Shrinking sequences](../../claims/Yin_C_G0986_v5.md#records) | Choice of length, discriminant term, strict records and arbitrary prescribed positions. |
| [Finding](#finding) | [Numerators](../../claims/Yin_C_G0986_v5.md#numerator) | Every permitted sequence of degree bounds, count, truncation, converse and sublinear choice. |
| [Finding](#finding) | [Gap](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted class and total measure convention only. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Integral extension, lattice coordinates, covolume and translate averaging. |
| [Finding](#finding) | [Volume notation](../../claims/Yin_C_G0986_v2.md#statement) | Lattice norm, log covolume and normalization by degree. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0986_v2.md#growth) | Both bounds in (1), monotonicity of increments and the initial value. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_G0986_v2.md#spread) | Lower control of the least slope by the mean minus the increment. |
| [Finding](#finding) | [Gaussian bound](../../claims/Yin_C_G0986_v2.md#bounds) | Alternative upper bound in (4) for a ball containing the coordinate cube. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima over all degrees through the given one, reciprocity and preservation of every power degree. |
| [Finding](#finding) | [Comparison hypotheses](../../claims/Yin_C_G0986_v4.md#question) | Word and polynomial hypotheses for the example only. |
| [Finding](#finding) | [Hankel determinant](../../claims/Yin_C_G0986_v4.md#identity) | Ordinary Vandermonde expression for the initial Hankel determinant. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0986_v4.md#example) | Length, bound, nonvanishing, positive limiting measure and unimodularity. |
| [Finding](#finding) | [Gram estimate](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2) for the full distinct root list. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0917_v156.md#fiber) | Tiling and differences from one fixed point. |
| [Finding](#finding) | [Fukshansky](../literature/Fuk19/readme.md#edition) | Attribution of the cell and difference arguments in §1.3, pp. 10–11. |
| [Finding](#finding) | [Power descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Root product with the embedding multiplicities in (18). |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold on p. 169 and reciprocal convention. |
| [Finding](#finding) | [Source inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded scope and endpoint qualification. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0926_v1.md#statement) | Exterior norms and the simultaneous jump bound for an integral automorphism. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive sublattice minima and quotient slopes. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Positive crossings, the maximal exterior component and the integral norm bound. |
| [Finding](#finding) | [Gaussian normalization](../../claims/Yin_C_G0926_v5.md#gaussians) | Euclidean width and exponent. |
| [Finding](#finding) | [Least slope](../../claims/Yin_C_G0926_v5.md#slope) | Sublattice condition and scalar shape. |
| [Finding](#finding) | [Covariance](../../claims/Yin_C_G0926_v5.md#duality) | Shift comparison used on the maximizing support. |
| [Finding](#finding) | [Mass bound](../../claims/Yin_C_G0926_v8.md#determinant) | Inequality (B) at a positive scalar shape. |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0926_v8.md#optimization) | Stationarity, density integral and scaling for the upper bound. |
| [Finding](#finding) | [Salem progression](../../claims/Yin_C_G0986_v1.md#salem) | Irreducibility, degree and limiting measure on the indicated progression. |
| [Finding](#finding) | [Finite expansion](../../claims/Yin_C_G0986_v1.md#failure) | Polynomial identity in (5) with multiplier one. |
| [Finding](#finding) | [Salem factor](../../claims/Yin_C_G0248_v1.md#excess-three-family) | Single expanding root, limit and factorization. |
| [Finding](#finding) | [Cyclotomic factors](../../claims/Yin_C_G0248_v1.md#family-cyclotomic-factors) | Residue exclusions for the five possible factors. |
| [Finding](#finding) | [Measure convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, additivity and the cyclotomic residual factors. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Recorded review of the strict minima and norm descent only. |
| [Finding](#finding) | [R2719](Yin_R_G2719_v1.md#finding) | Recurrence, cell argument, family and attribution checks. |
| [Finding](#finding) | [R2720](Yin_R_G2720_v1.md#finding) | Growth, spread, Gaussian count and recorded source checks. |
| [Finding](#finding) | [R2722](Yin_R_G2722_v1.md#finding) | Scope of the review of the long Salem example only. |
