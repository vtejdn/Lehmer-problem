---
author: Yin
---

# Independent review of powered discriminants and short arcs in C147 v273

## Finding

At 2026-12-20T22:21 UTC I found both theorems of [C147 v273](../../claims/Yin_C_G0147_v273.md#statement) supported at their stated scope under (1).
I found no gap in the multiplier estimates or in the deduction of the angular counts from the full radial estimates of v272.
The latter dependence is essential to the proof under review.

I reviewed for Sheng Yin as a separate Codex agent in a fresh isolated context with no part in developing or repairing the proof.
I checked the entire 374-line working file before any later decision, with SHA-256 `B84054C2B525DB4304595890EA95AE7667C580A4670B4FD429D682C02E87C9A4`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed initial findings from the candidate and the necessary mathematical bodies before consulting earlier assessments and review findings.
I then checked the relevant source records, decisions and review bindings.
For v272 I checked the hypotheses, estimates and their use here without consulting any concurrent assessment or undertaking its separate whole-proof review.
The inspected v272 text through line 259 has SHA-256 `5EE5E1D0C4C8FC184FB2903D89C48F52B5245A4406212AB4E11E51DC0F2A6ADF`.

### Power lists, comparison and scale

The degree condition makes restriction to each powered field bijective on embeddings, so all \(d\) powered roots are distinct and \(m(P_a)=a\mu\) with the total logarithmic normalization.
The powered basis has full rank, so its integral change of basis determinant has absolute value \(I_a\ge1\) and its squared Vandermonde ratio gives the discriminant factor \(I_a^2\) used in both earlier comparisons.
Zero measure would keep all powered lists in the closed disk and hence give only finitely many monic integral polynomials and powers, contradicting nontorsion.
The coefficient bound \(\binom dj e^\mu\) likewise forces \(d\to\infty\) as \(\mu\to0\), and the parameters are used on the tail where \(0<\mu<e^{-1}\).
Distinct exponents give distinct irreducibles by their measures, so all the discriminants and mixed resultants used are nonzero integers.
The elementary symmetric functions at \(ap\) reduce to the \(p\)-th powers of the integral ones at \(a\), giving the asserted congruence even for \(p\mid a\).
The norm of \(P_{ap}(\alpha^a)/p\) has absolute value \(|\operatorname{Res}(P_a,P_{ap})|/p^d\), so every summand of \(R_a\) is nonnegative.

The reflected root has modulus \(e^{-|\lambda_i|}\) and argument \(\theta_i\), and damping makes the positive-frequency series absolutely convergent at each input.
At radius \(e^{-2av}\) the diagonal estimate of v225 (21) after division by \(d\) costs at most \(\log(2/(av))+2a\mu+dav\) before subtracting \(D_a\), using \(1-e^{-2av}\ge av/2\) for \(av\le1\).
Here \(\log(2/(av))=B+E_0-\log a\).
For distinct exponents the reflected distance comparison at \(e^{-(a+b)v}\) costs \((a+b)v/2\) per ordered pair, and the log denominators sum to \(d(a+b)\mu\).
Subtracting the log resultant and dividing by \(d\) gives (10) for arbitrary distinct positive exponents, even with reflected coincidences.
Only the diagonal requires the depth restriction, which holds uniformly for \(a\le mTZ\) with fixed \(m\) since \(av\le mTt/d\) and \(\kappa a=O_m(tL)\).

By (1), \(tB/\log B\to(9/4)^{1/3}\), so \(L\sim3\log B\) and \(B\sim(3/4)T^2 M\).
With \(Z/\log Z\sim3/(2t^2)\), the integrals of \(f(x)=3(T-x)/2\), \(xf(x)\) and \(f(x)^2\) on \([0,T]\) are \(3T^2/4,1/9,1/3\).
They give the stated \(C,H,J_0\) in (9) and \(N=\sum_a c_a^2\to3/2\).
In v268 (8) the leading term is asymptotic to \(B\), the left side is at most \(B\), and the arithmetic remainder is nonnegative.
Counting positive frequencies once gives \(E(\nu)=d\|V_1\|^2\), so the term \(E(\nu)/(dN)=o(B)\) gives \(\|V_1\|^2=o(B)\).
This use needs no short-trace approximation.

### Multiples and signs

Sampling at coordinate \(rk\) preserves the damping and changes the normalization by \(\sqrt r\) for both vectors, so \(\|V_j\|^2\le j\|V_1\|^2\).
After the triangle inequality the coefficient at \(n\) is \(\Omega(n)=\sum_{r\mid n}r b_r\).
Expanding \(\Omega(n)^2\) against \(|X_h(n)|^2\) selects multiples of \([r,s]\), giving exactly \(rs/[r,s]=\gcd(r,s)\) times the squared norm at \(h[r,s]\) before the weights.
Since \([r,s]\le rs\le TZ\), this sum is \(O_h(B)\) by (4) and (10), proving (11) by Cauchy–Schwarz for fixed \(h,j\).
At a single multiplier \(\|V_{jr}\|^2\le jr\|V_1\|^2=o(B)\) suffices instead.

For \(h=j\) the mixed costs sum to \(\kappa hr(C+H-2)\) and subtract \(J_0+R_{hr}\).
Adding the diagonal cost \(2\kappa hr\) thus gives (12).
The weights have bounded mass by \(\gcd(r,s)\ge1\) or by the point mass assumption.
Since \(|B-J_0|+E_0=o(B)\) and \(\kappa(C+H)=O(L)\), the total cost is \(o(B)\) by (11) and \(L\sum r b_r=o(B)\).
Before substitution the same inequality bounds the deficit of \(\|X_{hr}\|^2\) below \(B\), and (10) bounds the excess by \(E_0+2\kappa hr\).
These two bounds control the absolute deviation.

For \(h\ne j\) the upper bound \(\kappa r(h+j)\) controls the positive part.
For the negative part, subtracting the prime terms from the pairing with \(V_{jr}\) requires upper bounds on those terms.
Their nonexceptional sum costs at most \(\kappa r(hC+jH)\), even when \(jrp\) exceeds the diagonal range.
Only \(jp=h\) gives a diagonal term, of size \(O_h(tB)\) including its weight.
This proves (5) with both choices of weights and yields (3) at \(r=1\).

For fixed \(0<\beta<1\), \(\log X=\beta L/3\) and \(\log Y=L/3+\log(TL)/2\).
Partial summation on \((X,Y]\) has vanishing boundary terms and bounded main integral tending to \(\log(1/\beta)\), so the relative prime count error uniform above \(X\) contributes \(o(1)\).
Unequal primes have gcd one, equal primes cost at most the reciprocal sum, and \(t\pi(Y)=O(L^{-1/2})\).
This gives (6) by positivity.
The fixed interior interval in (7) contains \((3(a_1-a_0)/2+o(1))/t^2\) primes of weight at least \(3t(T-a_1)/2\).
Dividing the bound on the weighted excess by this count and minimum weight gives \(o(tB)=o(L)\) with no exclusion of \(p=r\).

### Full radial energy and arc averages

The hypotheses of v272 (6) at \(\rho=1\) match (1) with the same unit, degree, weights and depths.
In its (7) the integral is zero at opposite signs or a zero argument and otherwise runs to the smaller absolute radius in logarithmic coordinates.
This expresses \(Q_k\) as a sum of squares and integrals of squares, with the imaginary parts cancelling in the ordered sum.
In v272 (4) the off-diagonal cost uses \(\max(x,y)=x^++y^+-J(x,y)\), and adding back the diagonal of the maxima costs zero because \(\sum_i\lambda_i=0\).
Extending the depth cost to all pairs gives \(dvCH\) after division by \(d\), and the ordered distances give the discriminants and twice the unordered mixed logarithms.
In v272 (4) at these parameters, \(2J_0-(2\mu+dv)CH\sim(9/8)T^2 M\sim NB\) and \(NE_0=o(B)\).
Thus (6) gives \(\mathcal E/d=o(B)\) and \(\mathcal J=o(B)\) separately by nonnegativity.
The normalization by \(m_A\) divides \(\mathcal E\) by \((dC)^2\) and \(\mathcal J\) by \(dC^2\), including diagonal pairs.
Since \(B/(dC^2)\asymp U\), this proves the first two bounds of (13).
The comparison in v272 bounds the reflected energy from above by the full energy, so small reflected energy alone would not justify this step.

The unit norm makes \(\sum_i|\lambda_i|=2\mu\), giving the stated first moment \(2\mu H/(dC)=O(U)\), and \(s_*/U\le T/L\) eventually.
For fixed \(\eta>0\), pairs in either same-sign tail beyond \(\eta U\) contribute at least \(\eta U\) times that tail's squared mass to the normalized \(J\) sum.
Both masses therefore vanish.
The linear interpolants partition unity and interpolate \(|x|/U\) exactly because zero is a mesh point.
In particular \(M_0\to1\) by first fixing \(\eta\) and then taking it to zero, and \(\sum |n|M_n=O(1)\).

In (15) the derivative jump of \(f\) combines every coefficient at a repeated \(x_A\).
Integration by parts gives the factor \(2k\) with positive sign, and the boundary terms at infinity vanish also for \(g=f\).
Thus the squared energy norm of \(f\) is \(2kQ_k\).
For \(g\) interpolating \(u_n\), the difference inequality gives the derivative cost \(4/U\) and convexity gives the squared norm cost \(U\) per unit of \(\sum|u_n|^2\).
Cauchy–Schwarz and finite-dimensional duality give exactly \((4/U+k^2U)Q_k/(2k)\), including when \(Q_k=0\).

Probability arclength gives an arc mass \(u/\pi\), so the raw and smoothed means are both \(M_n\), including \(u=\pi\).
The geometric series at each positive depth converges absolutely and the two frequency signs give equal squared moduli.
With the arc multiplier bounded in modulus by \(\min(1,1/(ku))\), their factor two cancels the two in (15) and the coefficient of \(Q_k/k\) is at most \((4+c^{-2})/U\).
Equation (13) therefore gives (16) uniformly for each fixed \(c>0\).

Both \(s_*/\eta_*\) and \(\eta_*/U\) equal \(\sqrt{s_*/U}=o(1)\).
The Poisson numerator is at most \(2s\) and the denominator dominates a constant times \(|\theta|_{2\pi}^2\) for \(s\le1\), giving the uniform integrated tail bound.
The enlarged arc captures the required mass even at the original endpoints by the circle triangle inequality, and captures all mass when capped at \(\pi\).
The factor \(u'/u\) is uniformly \(1+o(1)\).
Squaring the resulting one-sided domination and subtracting the common squared means costs only \(o(1)\sum M_n^2\) in addition to the variance bound, proving (17).

The central component converges to one in \(L^2\), hence in \(L^{3/2}\).
The other components have \(\int A\,d\sigma=o(1)\) since their total mean tends to zero and (17) controls their summed variances.
At most \(2J\) nonzero indices lie in \(0<|n|\le J\), and the rest cost at most \(W/J\).
For \(A>0\), \(W\ge R\ge\sqrt A\) makes the chosen real cutoff admissible and yields \(R^{3/2}\ll\sqrt{AW}\), also valid when \(A=0\).
The bound \(\int W\,d\sigma=O(1)\) then proves (8) by Cauchy–Schwarz, uniformly over the stated radii.
The base has mean \(1/C\) and is bounded by \(F_u\), so splitting at two bounds its \(3/2\) power integral by \(\sqrt2/C+2^{3/2}\|F_u-1\|_{3/2}^{3/2}\).
This vanishes uniformly and the prime renormalization tends to one.

### Source coverage and limits

The recorded source evidence suffices for the stated uses.
The first 278 lines of v268 and 605 lines of v225 match the respective digests in R2092 and R2033.
Their independent findings cover the earlier comparisons at the bindings below.
R515 records self-review of C231, whose embedding argument I checked directly.
Ked07 Theorem 4 at \(q=a=1\) and error exponent two gives the prime asymptotics by the recorded statement and the page check in R2092.
I used the existing source inspections without a new audit of the originals or any effective error threshold.
The polynomial conventions and disk kernel attribution agree with the formulas used here.

This is an independent key-step review of v273 only.
The prime mean gives no unconditional pointwise rate for growing multipliers, and the supremum of norms in (8) neither controls every center nor separates individual primes.
The proof assumes the sequence in (1) and establishes neither its existence nor a contradiction.
This finding makes no adoption decision and supplies no completion review of either alternative for all nonzero integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap or arbitrarily small positive total logarithmic measures and the separate review obligations. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the resumed individual question. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Leading coefficient, multiplicities, total logarithm, unrestricted domain and both completion criteria. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v273.md#origin) | Opening summary and the distinction between earlier comparisons and the two new deductions. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v273.md#statement) | All hypotheses and definitions in (1)–(2), fixed powers, varying weights in (4), (3) and (5), and the separate point mass. |
| [Finding](#finding) | [Prime ranges](../../claims/Yin_C_G0147_v273.md#prime-range) | Reciprocal mass, endpoints, (6), the uniform prime mean (7) and inclusion of the equal prime. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v273.md#arcs) | Actual arc counts, probability measure, fixed positive lower scale factor, supremum in (8) and removal of the base. |
| [Finding](#finding) | [Power comparisons](../../claims/Yin_C_G0147_v273.md#proof) | Power lists, integrality, Frobenius, (9), (10) and the precise range of the diagonal estimate. |
| [Finding](#finding) | [Common multiples](../../claims/Yin_C_G0147_v273.md#multiples) | Sampling identities, lcm bound, gcd sum, (11) and the alternative point mass argument. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0147_v273.md#consequences) | Both signs in (5), (12), the exceptional prime, the fixed pair and partial summation through (7). |
| [Finding](#finding) | [Radial estimates](../../claims/Yin_C_G0147_v273.md#radial) | Full ordered sums, signs, all factors in (13), tail masses, interpolation and (14). |
| [Finding](#finding) | [Frequency bound](../../claims/Yin_C_G0147_v273.md#kernel) | Repeated radii, integration by parts, norm constants and duality in (15). |
| [Finding](#finding) | [Arc estimates](../../claims/Yin_C_G0147_v273.md#smoothing) | Fourier normalization, uniform (16), enlargement up to the whole circle and the variance deduction (17). |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G0147_v273.md#tails) | Central term, optimized split including zero tail, integrated bound and prime renormalization. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v273.md#scope) | Conditional hypotheses, weighted versus pointwise conclusions and limits for the Task. |
| [Finding](#finding) | [Earlier selection](../../claims/Yin_C_G0147_v268.md#decision-weighted-primes-with-traces) | Exact adopted v268 comparison and its review scope. |
| [Finding](#finding) | [Earlier weights](../../claims/Yin_C_G0147_v268.md#statement) | Power stability, total measure, natural logarithms and weights on the base and primes. |
| [Finding](#finding) | [Earlier averages](../../claims/Yin_C_G0147_v268.md#limits) | Interior prime averages as context only. |
| [Finding](#finding) | [Pair inequalities](../../claims/Yin_C_G0147_v268.md#proof) | Equations (5)–(7), including why the pair calculation extends to arbitrary positive exponents. |
| [Finding](#finding) | [Prime sums](../../claims/Yin_C_G0147_v268.md#primes) | Both prime asymptotics, constants and retained positive-frequency energy in (8). |
| [Finding](#finding) | [Equality scale](../../claims/Yin_C_G0147_v268.md#scale) | Equality hypothesis, degree scale and vanishing reflected energy only. |
| [Finding](#finding) | [Radial hypotheses](../../claims/Yin_C_G0147_v272.md#statement) | Unit, all power degrees, logarithmic radii and same-sign minima. |
| [Finding](#finding) | [Radial input](../../claims/Yin_C_G0147_v272.md#energy) | Precisely (3)–(6) at \(\rho=1\), including support, depths and both nonnegative remainders. |
| [Finding](#finding) | [Radial kernel](../../claims/Yin_C_G0147_v272.md#proof) | Decomposition (7), positivity and the ordered arithmetic terms of (4). |
| [Finding](#finding) | [Radial prime sums](../../claims/Yin_C_G0147_v272.md#optimization) | Equation (9) at \(\rho=1\) only. |
| [Finding](#finding) | [Radial equality](../../claims/Yin_C_G0147_v272.md#equality) | Passage from (4) to (6) at equality, without the separate review of v272. |
| [Finding](#finding) | [Full power lists](../../claims/Yin_C_G0231_v1.md#statement) | Part A at full powered degree only. |
| [Finding](#finding) | [Embedding fibers](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Formula (1) for the full simple lists and (2)–(3) for the nonnegative index terms of the comparisons. |
| [Finding](#finding) | [Distance comparison](../../claims/Yin_C_G0147_v225.md#discriminant) | Damped and reflected pair inequalities and (21) on monic simple lists. |
| [Finding](#finding) | [Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Recorded preprint Section 9 polynomial discriminant convention only. |
| [Finding](#finding) | [Resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | Recorded Section 2 convention specialized to monic cross products in absolute value. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, page 3, at modulus one at statement depth only, with no numerical threshold. |
| [Finding](#finding) | [Edition](../literature/Ked07/readme.md#edition) | Spring 2007 lecture and page identification only. |
| [Finding](#finding) | [Poisson attribution](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded disk formula and mass on printed pages 12–15 only, with the series and tail estimate checked locally. |
| [Finding](#finding) | [Prior comparison review](Yin_R_G2092_v1.md#finding) | Independent v268 coverage of the pair bounds, constants, equality argument and prior Ked07 page check only. |
| [Finding](#finding) | [Earlier pair review](Yin_R_G2033_v1.md#finding) | Independent v225 coverage of (21) and its distance inequalities. |
| [Finding](#finding) | [Earlier power review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the full powered lists and determinant in C231. |
