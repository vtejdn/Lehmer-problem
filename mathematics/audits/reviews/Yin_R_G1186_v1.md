---
author: Yin
---

# Independent boundary values and power-orbit values at one angle

On 2026-12-10T13:32 UTC an agent outside the development of the first four sections of G0922 physical version 1 independently reviewed those sections and the cited earlier Laurent-polynomial comparison, including the explicit budget and distinct-index qualifications in the final text.
The reviewer received the fixed arguments and requested scope without proof-generation dialogue or an earlier finding for these four sections.
The reviewer authored the last two sections on the range of the inverse modulus.
Those sections are outside this finding.

<a id="finding"></a>
## The independent-value bounds and the same-angle power comparison

Equations (1)–(5) hold with their stated constants.
Uniform anti-concentration of the corrected value laws follows with both the total measure cost and the centered first moment bounded.
For the same-angle statement the pair indices are distinct, and the estimate for the densest moving interval additionally uses a uniform bound on the uncentered first moments.

**Independent arguments and logarithmic integrability.**
Since \(A,B\) have real coefficients, \(U(e^{it})=|A(e^{it})|^2\) and \(V(e^{it})=|B(e^{it})|^2\).
Each separate degree \(d_j\) suffices to clear the \(j\)-th denominator in every monomial of \(G\), including \(d_j=0\).
The resulting integral Laurent polynomial cannot vanish identically: after avoiding poles its values come from evaluating \(G\) on a Cartesian product of infinite images, which forces the zero polynomial only when \(G=0\).
Multiplication by a Laurent monomial does not affect its boundary modulus.
In the last torus variable, outside the null zero set of its leading coefficient, the ordinary Jensen lower bound is the log modulus of that coefficient.
The positive logarithm has a uniform bound from the coefficient sum, so integrating the fiberwise negative parts by Tonelli and inducting on dimension gives finite absolute logarithmic integral and a nonnegative mean.
The same reasoning also establishes the nullity of nonzero polynomial zero sets used in the induction.
Subtracting \(\sum_j d_j\log|V(z_j)|\) therefore costs exactly \(2b\sum_jd_j\).
Common numerator and denominator factors require no coprimality assumption.
Inversion swaps \(a,b\), and cyclotomic factors in a monic denominator contribute zero to \(b\).

**Differences and intervals.**
For \(G(X_1,X_2)=X_1-X_2\) the separate degrees are both one, so the lower bound is \(-4b\).
The absolute logarithmic integral is finite, which also shows that equality of the two squared moduli has probability zero.
With \(D=|f-f'|\), factoring out the larger squared modulus gives exactly \(2m+f+f'+D-\Psi(D)\).
Expectations give \(2m+4b=2(a+b)\), and \(\mathbb ED\le2\|f\|_1\).
The function \(\Psi\) decreases and tends to infinity at zero.
Independence gives the square of the interval probability and the event that both values lie there implies \(D\le u\).
This proves (3) without a restriction on the location of the interval.
Markov's inequality gives tightness for a family with bounded first moments.
Portmanteau for a fixed open interval transfers its uniform mass bound to a weak limit; shrinking neighborhoods of an arbitrary point then proves that every such limit is atomless.

For \(F=P^hD\), the two sides of the reciprocal zero pair both occur in \(F(z)F(1/z)\) and cannot be removed by a cyclotomic denominator.
Writing the signed correction as a ratio of monic cyclotomic products gives \(a=h\,m(P)\), \(b=0\), even with repeated factors.
This anti-concentration conclusion requires \(h\,m(P)\) to be bounded as well as the centered first moment; it applies in particular when the former tends to zero.
The distinction is substantive: for \(P_n=X^2+nX+1\), \(n\ge3\), the centered logarithms tend to zero uniformly while their uncentered measures grow without bound.
The rational function \((z-2)/(2z-1)\) has constant circle modulus one, and clearing a scalar denominator \(q\) costs \(\log|q|\) in \(b\), as indicated.

**One common angle.**
For \(i\ne j\), distinct rational functions \(Y_i,Y_j\) have nonzero difference.
Clearing that difference at a single variable costs \(2m(B_i)+2m(B_j)\).
No independence between the two values is used.
Pointwise factoring the difference as before gives \(X_i+X_j+D_{ij}-\Psi(D_{ij})\) for its logarithm.
Using \(\mathbb E X_h=m(A_h)-m(B_h)\) leaves \(c_i+c_j\).
The difference \(D_{ij}\) is positive almost everywhere, has finite mean, and \(\Psi\) is decreasing and convex on the positive half-line.
Hence \(\Psi(\mathbb E D_{ij})-\mathbb E D_{ij}\le c_i+c_j\).
The left-hand side is \(-\log(2\sinh(\mathbb E D_{ij}))\), yielding the factor \(1/2\) and the negative exponential in the stated inverse hyperbolic sine.
An interval of length \(u\) chosen after observing \(t\) and containing \(k\) of the \(N\) points supplies \(k^2\) ordered pairs at distance at most \(u\), including its diagonal.
The largest such count is measurable, for instance by sorting the finite list.
The \(N\) diagonal terms need no pairwise estimate, and the expected contribution of every off-diagonal term is at most \((2C+2M)/\Psi(u)\).
Division by \(N^2\) proves (5), including arbitrary ties at a given argument.

For substitutions, the rational-map degree of \(Y(z^a)\) is \(a\deg Y\), so distinct positive \(a\) give distinct maps when \(Y\) is nonconstant.
For the actual power-polynomial application the inputs are the full powered multiset of an integral reciprocal unit polynomial, and \(D_i\) may be chosen separately at each exponent with arbitrary signed multiplicities.
In \(F_i(z)F_i(1/z)\), cyclotomic factors have no off-circle zero or pole, and the exterior zero of greatest modulus has modulus \(\operatorname{house}(P)^{a_i}>1\).
These moduli distinguish all the rational functions even if powering merges conjugates.
The total cost \(c_i=a_i m(P)\) follows from the full powered list and a cyclotomic denominator.
Thus the pairwise logarithmic separation at the single Haar argument holds uniformly in a bounded powered-measure window, with (5) subject to its additional moment bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Independent values](../../claims/Yin_C_G0922_v1.md#values) | Separate degrees, Laurent nonvanishing, logarithmic integrability and exact numerator or denominator costs. |
| [Finding](#finding) | [Independent differences](../../claims/Yin_C_G0922_v1.md#difference) | Pair identity, monotonicity, interval square, tightness and absence of atoms in weak limits. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G0922_v1.md#scope) | Signed cyclotomic corrections, total measure budget, nonconstant squared modulus and scalar normalization. |
| [Finding](#finding) | [Common angle](../../claims/Yin_C_G0922_v1.md#shared-angle) | Distinct pairs, Jensen constant, adaptive interval, substitutions and actual powered root lists with individual corrections. |
| [Finding](#finding) | [Earlier Laurent comparison](../../claims/Yin_C_G0901_v514.md#circle) | Independent substitutions, clearing their denominators and torus logarithmic integrability. |
