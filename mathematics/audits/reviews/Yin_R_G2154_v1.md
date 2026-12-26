---
author: Yin
---

# Moving sine quotients in the differentiated trace congruence of C933 v137

## Finding

At 2026-12-26T10:24 UTC I found the full [C933 v137 argument](../../claims/Yin_C_G0933_v137.md#statement) supported at its stated scope.
I found no gap in (1)–(20) or the conditional applications.
In particular, (5) holds simultaneously for all the indicated numerators and denominators before further integral correction.
The index estimate (3) survives correction, whereas (5) gives only a necessary size for a successful correction.

Sheng Yin is the human record author.
I reviewed the proof as a separate Codex agent in a fresh context with no role in its development or repair.
I received the fixed candidate, review questions, original objective and startup and allocation facts.
The working file had 25,312 bytes, lines 1–459, with SHA-256 `5C009046E66F238E4B1688CD3D16F72C5A795A8293CB5D537F3BFB7A37B612E8`.
I formed my initial findings from this text and the relevant mathematical arguments of its inputs before checking their decisions, source evidence and prior findings and bindings.
I used no development dialogue, author defense, profile, draft, strategy or coordination list.
This review concerns an intermediate proof and makes no Claim decision or Task verdict.

### Trace coordinates and the index

The symmetric Laurent expansion gives integral monic \(Q\).
Separability and the absence of torsion roots give distinct two-element inverse pairs, since a trace \(u\) determines the quadratic \(X^2-uX+1\).
Thus the pair traces are simple, \(Q(\pm2)\ne0\), and none of the \(m\) distinct grid traces is a root.
Monic division makes \(O\) free of rank \(m\).
Evaluation at the \(m\) roots is injective on the remainders and diagonalizes multiplication by \(Q\) over the reals, so \(\mathcal A\) is finite.

The monic \(W_1,\ldots,W_m\) have successive degrees \(0,\ldots,m-1\).
In (6) the frequency sum satisfies \(0<i+j<n\), and the difference is zero only on the diagonal.
Full-cycle orthogonality gives \(n/2\) there, and reflection gives \(n/4\) on the half grid.
Differentiating \(V_{n+1}(2\cos\theta)=2\cos((n+1)\theta)\) at the nonendpoint nodes gives \(V'_{n+1}(t_\ell)=n+1\).
Consequently \(B(t_\ell)=0\) and \(B'(t_\ell)=nQ'(t_\ell)\).
Reducing the latter polynomial identity by evaluation and monic division justifies (7) even for \(g\ge m\).
Only the rational polynomial remainder of \(B'/n\) is needed.

In (8), \(z_\ell=(-1)^\ell e^{\mathrm i\theta_\ell/2}\) gives the sign \((-1)^{(a-1)\ell}\).
For \(1\le\ell<n\) the order of \(z_\ell\) is the odd prime \(n\), so neither \(z_\ell-z_\ell^{-1}\) nor \(z_\ell^c-z_\ell^{-c}\) vanishes.
For \(cs\equiv1\pmod n\), the product with \(W_s(V_{rc})\) cancels the middle factors, leaving \((z_\ell^{cs}-z_\ell^{-cs})/(z_\ell-z_\ell^{-1})=1\).
This is an inverse over \(O\) because both factors are integral and the product agrees at every root.
Expanding the odd quotient gives \(\sum_{k=-j}^j\zeta^{k\ell}\).
Using \(z_\ell^2=\zeta^\ell\) gives both even quotients in (9), with valid denominators for \(n\nmid k\).
The excluded cases give zero for the odd sum when \(n\mid 2j+1\), and \(0,2\) for \(W_k,V_k\) when \(n\mid k\).
The positive rank of the free lattice rules out an inverse of \(2\).
This also checks the examples \(D_3=1+t\) and \(V_1=t\), including the exception at \(n=3\) for the former.

Multiplying by the unit ratio preserves the ideal of \(Q'\) in \(\mathcal A\).
Reduction modulo \(\Psi_n\) maps \(\mathbb Z[t]/(Q,Q')\) onto the index quotient in (1).
The domain has size \(\left|\prod_{Q(u)=0}Q'(u)\right|=|\operatorname{disc}Q|\) by the full-rank multiplication matrix, also for \(g=1\).
Two quadratic factors at \(u,v\) have resultant \((u-v)^2\) since the first pair has product one.
Their squared resultants and the within-pair differences give
\[
 |\operatorname{disc}P|=|Q(2)Q(-2)|\,|\operatorname{disc}Q|^2.
\]
The endpoint factor has modulus at least one.
The product of the Vandermonde row norms is at most \(d^{d/2}e^{(d-1)\mu}\) with total natural logarithmic measure.
This proves both bounds in (3) for every admissible prime and pair.

### Reduction and the bracketing estimates

Put \(L=\log n\).
Condition (4) gives \(d\log(2d)=o(\mu L)\), \(d=o(L)\), \(1/\mu=o(L)\) and \(L/d\to\infty\).
For \(R=e^{-\mathrm ig\theta}P(e^{\mathrm i\theta})=Q(2\cos\theta)\) the derivative is real and contributes the factor \(1/4\) when replacing \(\sin^2\theta\,|Q'/Q|^2\) by \(|R'/R|^2/4\).
The reflection of the half grid changes \(2/n\) to \(1/n\).
At each node \(1\le\ell<n\) one has \(0<\sin^2(c\theta_\ell/2)\le1\) since \(n\) is prime and \(n\nmid c\).
The comparison needs only positivity and the common upper bound.
At grid nodes alone the numerator square depends only on \(a\bmod n\) up to sign, giving \(1\le b\le m\).
The added zero node contributes zero since \(R(0)\ne0\) and \(w(0)=0\).
The subsequent estimates use the actual function \(\sin(b\theta/2)\) between nodes.
Its square is periodic even for odd \(b\).

In the row subtraction for \(|\alpha|\ge|\gamma|\), the difference in column \(k\ge1\) is bounded by \(k|\alpha-\gamma|\max(1,|\alpha|)^{k-1}\).
Multiplying the new row bound by the other \(d-1\) row bounds gives
\[
 1\le|\operatorname{disc}P|^{1/2}
 \le d^{d/2+1}e^{(d-1)\mu}|\alpha-\gamma|.
\]
Thus \(\log(1/\sigma)=o(L)\).
For a neutral root in the upper half-plane, \(\min(\phi,\pi-\phi)\ge\sin\phi\ge\sigma/2\).
Both bracketing nodes are therefore interior eventually, and neither hits the root.
At either one the pole has modulus at least \(n/(2\pi)\), while the phase derivative and all other terms cost at most \(g+2(d-1)/\sigma=o(n)\).
This proves (11) uniformly, including when a node is exceptionally close to the chosen root.

For \(b\mu\le L/10\), the nonzero integral determinant for \(1-X^b\) has all factors apart from the chosen one bounded in product by \(2^{d-1}e^{b\mu}\).
It gives \(|w(\phi)|\ge 2^{-d}e^{-b\mu}\).
The relative displacement error is at most \(\pi b\,2^d e^{b\mu}/n=o(1)\) uniformly since \(b=o(L^2)\) in this range.
Keeping half the lower bound and one node in (11) gives \(A_b\ge 2^{-2d}n^{4/5}/(64\pi^2)\).
For \(n^{2/3}\le b\le m\), the sine of the argument difference is at most the sum of the two absolute sines and at least \(2b/n\).
Hence \(A_b\ge b^2/(16\pi^2 n)\ge n^{1/3}/(16\pi^2)\).
Both lower bounds multiplied by \(\mu d/L\) diverge, and \(L/(10\mu)<n^{2/3}\) eventually.

### The intermediate arc

If the nearest zero lies within \(1/b\), centering there gives \(|\sin(x/2)|\ge |x|/\pi\), with the neutral root allowed at an endpoint.
Otherwise the entire shorter interval has distance between \(1/(2b)\) and \(\pi/b\) from the nearest zero at each point, so \(|w|\ge\sin(1/4)\ge1/(2\pi)\).
This proves (14).
A period boundary causes no duplication because \(2h<2\pi\), and the full grid also covers arcs crossing \(\pi\).

For \(0<h\le1\), \(2/\pi\le2\eta/h\le1\) and \(\sqrt{1-\eta^2u^2}\ge\sqrt3/2\).
Hence \(2/\pi\le dx/du\le2\), and on the central half \(|u|\le1/(2\cos(h/4))\le2/3\).
After shifting a frequency \(1\le j\le g\), the cosine part is an even polynomial in \(u\) of degree at most \(2j\), and the sine part is \(\sqrt{1-\eta^2u^2}\) times an odd polynomial of degree at most \(2j-1\).
The Jacobian is even, so the cross integral vanishes and
\[
 H\ge (2/\pi)(1-\eta^2)(\|A\|_2^2+\|B\|_2^2)
 \ge (\|A\|_2^2+\|B\|_2^2)/3.
\]
There is no loss depending on the center or on small \(h\).

For \(F(s)=\sin s\,p(\cos s)\) the two half circles give \(\sum |q_j|^2=\pi^{-1}\int_{-1}^1\sqrt{1-u^2}|p(u)|^2\,du\).
Since \((2d+3)/\pi\le2d\) and \(2d(d+1)^2\le5d^3\) for \(d\ge2\), the two coefficient bounds follow by Cauchy–Schwarz.
On \(|u|\le2/3\), division costs at most \(9/5\) in the square.
Globally \(F\) vanishes at both ends of \([0,\pi]\), so division costs at most \(\pi/2\) times the derivative supremum, with the endpoint values of \(p\) recovered by continuity.
The resulting squared constants for \(p\) are at most \(4d\) and \(16d^3\).
Applying the two estimates to both polynomial parts gives \(24dH\) and \(96d^3H\), sufficient for (15).

Nonconstancy and analyticity give \(H,J,M>0\).
With \(\delta=1/(128d)\), the central mass is at most \(2\delta\,32dH=H/2\).
Consequently \(H\le 2^{15}d^2J\).
Integrating from the zero of \(R\) to any point of the arc gives a factor \(h\) since \(f\) is the derivative in angle.
Weighted Cauchy–Schwarz then gives
\[
 M^2\le h^2(J+\delta^2H)\,\pi/\delta\le384\pi d h^2J.
\]

Multiplication by \(e^{\mathrm ig\theta}\) turns \(R''\) into a nonzero polynomial in \(e^{\mathrm i\theta}\) of degree at most \(d\).
There are at most \(d+1\) intervals of monotonicity, giving \(\operatorname{Var}(f)\le2(d+1)\|f\|_\infty\).
For \(x^2f^2\) the contributions in units of \(\|f\|_\infty^2\) are at most \(2\) from \(x^2\), \(4(d+1)\) from \(f^2\) and \(2\) from the boundary jumps.
Using \(4d+8\le8d\) gives \(2^{10}d^4H\le2^{25}d^6J\) for the total variation.
Integration on each mesh cell bounds the total rectangle error by \(\tau\operatorname{Var}(v)\), including a node exactly at either endpoint.
Since \(\tau\le4\pi b/n\), the relative error is bounded by \(2^{27}\pi d^6b/n\le2^{27}\pi d^6n^{-1/3}=o(1)\), independently of the size of \(J\).
The sum divided by \(n\) is thus at least \(hJ/(4\pi)\) eventually.
Equations (14) and (17) yield
\[
 A_b\ge\frac{hJ}{16\pi^3 M^2}
 \ge \frac{1}{6144\pi^4dh}
 \ge \frac b{6144\pi^4d}.
\]
Multiplication by \(\mu\) and \(b\mu>L/10\) give the constant in (5).
All thresholds can be chosen along (4) before choosing \(a,c\).

### The integral correction and the conditional conclusions

In the odd lift the trace operator \(T=S+S^{-1}\) has boundary values \(w_0=0,\ w_{m+1}=-w_m\), including the scalar matrix \((-1)\) at \(n=3\).
The first coordinate vector of the half grid extends to \((S^{-1}-S)e_0\).
For the matrix \(M_0\) of the trace operator, the columns \(M_0^k e_1\) with \(0\le k<m\) end in a one at position \(k+1\).
Thus the integral quotient by \(Q(M_0)\) identifies with \(\mathcal A\), and applying \(Q(M_0)^{-1}\) modulo the integral lattice gives the point of v127.
The image of \(\bar F\mathcal A\) is \(B_y=\mathbb Z[T]y\).
The identity \(S^2=TS-I\) gives \(H_y=B_y+SB_y\).
If \(w,Sw\) are both odd with zero origin, reflection forces \(S^2w=w\), hence \(w=0\) since \(n\) is odd.
This proves the square in (20) even with two-torsion.

By (6) the \(W_j\)-coefficients of \(F/Q\) are exactly the real \(u_j(F)\) in (20), agreeing with projection onto the sine vectors of squared norm \(n/4\).
Opposite coordinates double the squared norm.
All integer vectors \(k\) occur via one \(G=\sum k_jW_j\), and nearest integers attain the minimum even at ties.
Subtraction of \(QG\) preserves the class and changes the coefficient vector from \(u\) to \(u-k\).
For cost at most \(C\) after scaling, the reverse triangle inequality gives
\[
 \sqrt{2\mu}\,\|k\|_2\ge
 \sqrt{\mu\mathcal E(Y_{a,c})}-\sqrt C
 \ge \sqrt{L/(61440\pi^4d)}-\sqrt C.
\]
Thus bounded scaled corrections fail.
The pole estimate alone cannot bound the difference from an unrestricted \(G\) by the same argument.
The example \(QW_1\) has cost two and zero minimum and concerns only the zero class.
Whether an unrestricted correction can simultaneously cancel enough of the derivative representative to keep \(\mu E\) bounded remains open under (4) alone.
The moving multiplier must itself have the indicated quotient form.

For \(\lambda=n\mu\), (4) gives \(d\log(2n)/\lambda=o(1)\) since \(d/\mu=o(L^2)\).
Equation (3) gives \(\log I=o(\lambda)\).
For the additional size requirement, factoring the periodic determinant in inverse pairs gives \(|K|=|P(1)|\,|\mathcal A|^2\), with \(\log|P(1)|\le\mu+d\log 2\).
In v113, nonzero grid fractions for distinct primes in \((N,\kappa N]\) are separated by at least \(1/(\kappa N)^2\), giving at most one exceptional prime per root.
The near-zero comparison retains the product \(e^{-\mu}|P(1)|\ge e^{-\mu}\).
Thus \(\lambda-\mu-O_\kappa(d\log(2N))\le\log|K|\le\lambda+d\log 2\) on the remaining primes.
At the proposed \(N\), \(\mu\log N/(d\log(2d))=d\log(2d)/\mu\to\infty\), and the length condition follows there as well.
In C219 the valuation of \(\binom{2j}{j}\) receives at most one from each power of a prime up to \(2j\), so the entire prime power dividing the binomial coefficient is at most \(2j\).
The lower bound \(4^j/(2j+1)\) therefore gives the lower prime count.
Bounding the prime product on dyadic intervals by \(4^j\) and separating primes below the square root gives the upper count.
Subtracting the two bounds for sufficiently large fixed \(\kappa\) leaves \(\gg N/\log N>d\) primes.
Consequently \(\log|\mathcal A|\sim\lambda/2\) on good primes and (20) gives \(\log|H_{y(Y_{a,c})}|\sim\lambda\) uniformly there.
The exceptional set is unnecessary for (5).

The pressure uses ascending remainder columns and probability Haar measure, with the length limit at fixed \(P\) and \(t=\mu>0\).
The nonnegative Fourier expansion and concatenation give superadditivity of the log integral, bounded above at length \(k\) by \(kt\).
In v113 the character tests all shifts of the same point, and the two copies of the subgroup sum give the factor two in the pressure and finite error.
The extra \(d\) observations separate translates and are included in \(B_{n,d}\).
For \(d\log(2n)=o(\lambda)\) and \(\mu\to0^+\) one has \(d\le n\) eventually and
\[
 2B_{n,d}/\lambda=O(d/n+d\log(2n)/\lambda+1/n)=o(1).
\]
The weaker condition \(\lambda/d\to\infty\) alone does not control the logarithmic term.
Under \(p_P(\mu)=o(\mu)\) and \(\log|H_y|\sim\lambda\), the right side of v113 (1) tends to zero, while \(\mu E(y)\le C\) makes the left side at least \(e^{-\pi^2 C}\) by \(1-\cos(2\pi y_j)\le2\pi^2\|y_j\|_{\mathbb T}^2\).

For strict records, v116 (2) uses the same pressure, prime growth (4) and \(d\to\infty\).
It excludes bounded scaled energy for every nonzero point, allowing the empty minimum, without a subgroup order or neutral-root hypothesis.
In v35 the minimum includes all same-degree competitors.
The coefficient bound \(2\binom ji\) at logarithmic measure at most \(\log 2\) gives finiteness at each bounded degree.
Failure of the gap forces infinitely many strict drops to zero.
Below \(\log 2\), the extreme coefficients have modulus one after excluding a removable zero root, and a proper factorization would give a lower-degree positive competitor.
Smyth's strict threshold gives reciprocity eventually.
This reduction supplies neither the general pressure premise nor the opposing short point on a common subsequence.
The hyperbolic case is outside (5).

### Evidence and limits

I matched the reviewed byte prefixes of C933 v127, v116, v113, v35 and v1 to the SHA-256 values in R2143, R2131, R2128, R1890 and R1811 respectively (29,118, 9,704, 12,705, 27,255 and 25,386 bytes).
I used the selected results at the interfaces below.
In particular, v116 compares the order of the same transported point in its pressure and recurrence arguments.
I relied on R2131 at that scope, including its direct Gram check, without extending this review to all antecedent proofs.
The record reduction uses Smy71 on a nonzero algebraic integer other than one with \(e^\mu<\theta_0\).
The coefficient lemma endpoint in that inspection does not enter this use.
The three source inputs in the factor argument of v116 concern nonzero roots, prime order over \(\mathbb Q\) and degree times height for a nontorsion factor of degree at least two, with degree one treated separately.

I found no missing substantive attribution in the scoped proof.
DDK19 gives the sine formula with conductor \(n\) and embedding \(r\ell\) represented up to sign.
Replacing the embedding index by its negative changes the signs of both sines, whereas negating the numerator index changes only the numerator.
The unit inverse is verified locally.
Mah64 identifies the monic discriminant estimate, EP17 identifies the single-edge method, and DGT20 gives a related spherical comparison.
The estimates here follow from the displayed determinant and circle calculations with their own constants.
I used the cited local source inspections and project passages without reopening the original publications or independently auditing their proofs.
The comparisons in v137 concern the interval test in v115 and the extra recurrence in v123.
The conditional use of v116 retains its own reliance on the substitution and permutation arguments of v115.
I used no later synthesis.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v137 statement](../../claims/Yin_C_G0933_v137.md#statement) | Full hypotheses and conclusions (1)–(5), unbounded positive indices, neutral root and uniform quantifiers. |
| [Finding](#finding) | [Integral basis and units](../../claims/Yin_C_G0933_v137.md#basis) | Sine transform (6), differentiation before reduction (7), signs, integral inverses, inclusions and exclusions (8)–(9). |
| [Finding](#finding) | [Arithmetic index](../../claims/Yin_C_G0933_v137.md#index) | Quotient map, determinant, trace and endpoint factors and the two inequalities in (3). |
| [Finding](#finding) | [Moving frequency](../../claims/Yin_C_G0933_v137.md#grid) | Growth consequences, real derivative, reflection, denominator and reduction on the grid in (10). |
| [Finding](#finding) | [Bracketing nodes](../../claims/Yin_C_G0933_v137.md#pole) | Separation, interior nodes, uniform pole bound (11) and both extreme ranges (12)–(13). |
| [Finding](#finding) | [Intermediate range](../../claims/Yin_C_G0933_v137.md#arc) | Arc placement, polynomial transforms, weighted and sampled estimates (14)–(19), endpoints and final constant. |
| [Finding](#finding) | [Integral correction](../../claims/Yin_C_G0933_v137.md#correction) | Order and minimum (20), single integral polynomial, zero class, necessary correction size and unrestricted minimum. |
| [Finding](#finding) | [Implications](../../claims/Yin_C_G0933_v137.md#transfer) | Good primes, subgroup growth, conditional pressure tests, strict records and limits for the original question. |
| [Finding](#finding) | [Origin and scope](../../claims/Yin_C_G0933_v137.md#origin) | Mathematical comparisons, attributions and distinction from the previous tests only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, multiplicities, leading coefficient and unrestricted scope. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original gap question for scope only. |
| [Finding](#finding) | [C933 v127 reduction](../../claims/Yin_C_G0933_v127.md#statement) | Shift, odd subgroup with zero origin and scope of the reflection result. |
| [Finding](#finding) | [C933 v127 quotient](../../claims/Yin_C_G0933_v127.md#quotient) | Symmetric operator, periodic lattice and cyclic action in (2). |
| [Finding](#finding) | [C933 v127 odd subgroup](../../claims/Yin_C_G0933_v127.md#odd) | Trivial intersection with its shift, direct sum and cardinalities (4)–(5). |
| [Finding](#finding) | [C933 v127 sizes](../../claims/Yin_C_G0933_v127.md#energy) | Upper bounds for the periodic group and constant subgroup in (10). |
| [Finding](#finding) | [C933 v127 sine coordinates](../../claims/Yin_C_G0933_v127.md#sine) | Trace lattice, sign, ideal size, odd real lift and common integral correction (14)–(16). |
| [Finding](#finding) | [C933 v127 pressure tests](../../claims/Yin_C_G0933_v127.md#pressure) | Both requirements in (17)–(18), prime exceptions, size condition and finite error at the original frequency. |
| [Finding](#finding) | [C243 v1](../../claims/Yin_C_G0243_v1.md#reciprocal-trace-order-index) | Signed discriminant identity (7) for inverse pairs with trace polynomial Q. |
| [Finding](#finding) | [C933 v1](../../claims/Yin_C_G0933_v1.md#discriminants) | Monic polynomial part of (16) and Mah64, Theorem 1, p. 261, reprint p. 636. |
| [Finding](#finding) | [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) | Opening binomial argument for the absolute interval prime count only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict minima (9), all integer competitors, bounded-degree finiteness, irreducibility, units and reciprocity. |
| [Finding](#finding) | [C933 v116 all points](../../claims/Yin_C_G0933_v116.md#statement) | Record, pressure and length hypotheses, uniform conclusion (2) and empty minimum. |
| [Finding](#finding) | [C933 v116 multiple](../../claims/Yin_C_G0933_v116.md#collision) | Exclusion of nonzero constants and support size from the chosen multiple. |
| [Finding](#finding) | [C933 v116 transport](../../claims/Yin_C_G0933_v116.md#transport) | Prime permutation, pressure normalization and upper order bound (4). |
| [Finding](#finding) | [C933 v116 recurrence](../../claims/Yin_C_G0933_v116.md#minimal) | Same transported point and subgroup in the determinant estimate (5). |
| [Finding](#finding) | [C933 v116 factor](../../claims/Yin_C_G0933_v116.md#factor) | Source hypotheses and order contradiction yielding (2). |
| [Finding](#finding) | [C933 v113 pressure](../../claims/Yin_C_G0933_v113.md#statement) | Haar probability, fixed-input limit, forward shift, finite inequality (1) and error. |
| [Finding](#finding) | [C933 v113 characters](../../claims/Yin_C_G0933_v113.md#dual) | Test on shifts and factor of two from the subgroup sum in (4)–(5). |
| [Finding](#finding) | [C933 v113 finite error](../../claims/Yin_C_G0933_v113.md#volume) | Extra observations, volume bound and symmetric cosine error. |
| [Finding](#finding) | [C933 v113 periodic order](../../claims/Yin_C_G0933_v113.md#order) | Determinant (6), exceptional primes and lower estimate (7), including near zero. |
| [Finding](#finding) | [C933 v115 comparison](../../claims/Yin_C_G0933_v115.md#statement) | Interval covering of the integral errors as a distinct test. |
| [Finding](#finding) | [C933 v123 comparison](../../claims/Yin_C_G0933_v123.md#statement) | Additional fixed hyperbolic recurrence as a distinct hypothesis. |
| [Finding](#finding) | [DDK19 unit](../literature/DDK19/Yin_U001.md#ddk19-u001) | Conductor and source unit for the published real circular unit formula. |
| [Finding](#finding) | [DDK19 sine formula](../literature/DDK19/Yin_U001.md#sine-signatures) | Sections 2–3, pp. 286–288, (2)–(3), embedding and residue signs only. |
| [Finding](#finding) | [EP17](../literature/EP17/readme.md#edition) | Preprint v1, Theorem 3 and (3), pp. 2–5, distinct nodes and row ordering for one edge. |
| [Finding](#finding) | [DGT20](../literature/DGT20/readme.md#spherical-nikolskii-attribution) | Preprint v1, (1.6), p. 3, comparison with the invariant-space norm estimate only. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175 and extent of source inspection for the record reduction. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold and reciprocity on p. 169. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Removed zero factors and the unused endpoint of the coefficient lemma. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure and Kronecker criterion for irreducible factors with nonzero constant term in v116. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Lemma 5.9 and Theorem 5.10 for the degree of a primitive root of prime order in v116. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for degree times height on an individual nontorsion factor in v116. |
| [Finding](#finding) | [C933 v127 decision](../../claims/Yin_C_G0933_v127.md#decision-odd-projections-at-prime-periods) | Selected reduction, sine and pressure arguments and R2143. |
| [Finding](#finding) | [C933 v116 decision](../../claims/Yin_C_G0933_v116.md#decision-all-points-at-large-primes) | Selected conditional divergence for all points and R2131. |
| [Finding](#finding) | [C933 v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selected finite inequality, order estimate and R2128. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record passage and its source support. |
| [Finding](#finding) | [C933 v1 decision](../../claims/Yin_C_G0933_v1.md#decision-exceptional-power-count) | Selection of the discriminant passage and attribution of (16). |
| [Finding](#finding) | [C243 v1 decision](../../claims/Yin_C_G0243_v1.md#decision-complete-retained-proof-adoption) | Adoption of the signed discriminant argument with self-review. |
| [Finding](#finding) | [C219 v9 decision](../../claims/Yin_C_G0219_v9.md#decision-ramified-complementary-products) | Selection of the interval prime count. |
| [Finding](#finding) | [R2143](Yin_R_G2143_v1.md#finding) | Independent finding and bindings on the odd quotient, (14)–(18), prime exceptions and the pressure applications of v127. |
| [Finding](#finding) | [R2131](Yin_R_G2131_v1.md#finding) | Independent finding and bindings for v116, including the point-dependent multiple, direct Gram calculation and order contradiction. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | Independent finding and bindings on v113 (1), (6) and (7), finite constants and exceptional primes. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent finding and bindings on v35 (9) and the strict record reduction. |
| [Finding](#finding) | [R1811](Yin_R_G1811_v1.md#finding) | Independent finding and bindings on the monic discriminant estimate and Mah64 attribution in v1. |
| [Finding](#finding) | [R519](Yin_R_G0519_v1.md#current-reciprocal-trace-finding) | Self-review and bindings for the signed discriminant identity in C243. |
| [Finding](#finding) | [R1457](Yin_R_G1457_v1.md#finding) | Independent finding and binding for the elementary prime count in C219. |
