---
author: Yin
---

# Independent review of the growing exceptional count in an integral finite free sum

## Finding

I found no unresolved gap in either coefficient estimate in (2) or in the exclusion of the simultaneous conditions in (1).
I reviewed the entire working copy of Yin_C_G1003_v4 for Sheng Yin at 2026-12-30T21:43 UTC.
Its SHA-256 was `885E6F170ED8852781559E4AB8605DCD3D2077929573370ECC93C07D1817F518`.
I was the isolated Codex reviewer and had no part in developing the proof.
The assignment identified the adoption of v2 and supplied no prior verdict on v4.
I formed my initial findings from v4, the relevant mathematical passages of v2 and the cited mathematical inputs before consulting the v2 decision or its review.
I then compared the [selected v2 decision](../../claims/Yin_C_G1003_v2.md#decision-almost-scalar-input) and the applicable parts of [R2963](Yin_R_G2963_v1.md#finding) with the interfaces checked below.
The v2 text preceding the assessment sections, with one final line feed, reproduces the SHA-256 in R2963.

I took \(n=O(r^4)\) as a hypothesis throughout.
The statement allows the minimizing input, the largest integer multiplicity, the coefficient index and both root lists to vary along the sequence.
In (2) the bounds concern each nonzero coefficient at the two specified positions for the displayed factorization of \(p\).
The proof of that arithmetic assertion needs no minimality among the two inputs.
The exclusion in (1) leaves bounded \(r\), degrees beyond the assumed growth range and the general Task outside this finding.

### The differential operator and the prime losses

Absorbing the two signs from Definition 1.1 into the ordinary coefficients gives the weight in (3), since \((n-j)_i/(n)_i=(n)_{i+j}/((n)_i(n)_j)\).
For \(l>10r\) dividing the binomial, exactly one of the \(r\) consecutive numerator factors is divisible by \(l\), and \(r!\) is a unit.
Eventually \(l^5>n\), so \(e=v_l(n-t)=v_l\binom nr\le4\).
The coefficients \(l^e a_i/(n)_i\) of the differential operator vanish modulo \(l^e\) for \(i\le t\) and have valuation \(v_l(a_i)\) for \(i>t\).
When \(l\nmid w(0)\), the coefficient at \(i=r\) is a unit.

On polynomials of degree at most \(n\) over \(\mathbb Z/l^e\mathbb Z\), the first unit at \(h\) gives the invertible factor \(U(D)\) because its nonconstant part is nilpotent.
The two commuting operators \(A=D^{h-t-1}\) and \(B=-lU(D)^{-1}V(D)\) satisfy \(A\xi=B\xi\) for \(\xi=D^{t+1}q\).
Commutativity gives \(A^e\xi=B^e\xi=0\), including \(h=t+1\).
The differentiation order in (4) is at most \(eh\le4r\).
For both \(j\) the residue \(l+t-j\) is at least \(9r\), so the falling factorial multiplying \(b_j\) is a unit and no other monomial contributes to its degree.
This proves divisibility by the full \(l^e\).

Clearing rational factors to primitive integral factors and using multiplicativity of content leaves a unit scalar by primitivity of \(w\).
Monicity then gives monic integral factors after adjusting signs.
Their distinct product has degree \(s\) by separability and has the same constant-term prime divisors as \(w\).
Its constant term has modulus between \(1\) and \(C^s\), so the omitted large powers cost at most \(4s\log C=O(r)\).
Each factorial floor difference contributes at most one per level, giving a cost at most \(\log n\) per prime.
The central binomial estimate bounds the sum of prime logarithms up to \(x\) by \(O(x)\) on summing dyadic intervals.
Primes above \(\sqrt{x}\) each contribute at least \((\log x)/2\), giving the stated prime count and total cost \(O(r)\) through \(10r\).
Taking the product of the retained coprime powers proves the first bound of (2) whenever the coefficient is nonzero.

### Higher powers at intermediate primes

For fixed \(\epsilon>0\) in the stated range, eventually \(n>25r\) and \((\epsilon r)^5>n\).
A qualifying integer \(x\) therefore gives a positive multiple with \(2\le m\le4\), \(M\ge\epsilon^m\) and rounding error at most \(25r/x^m=O_\epsilon(r^{-1})\) in \(f(x)\).
The \(k\)-th derivative has constant sign and magnitude comparable to \(M/r^k\) on the whole interval.
Rolle's theorem applied \(k\) times to the interpolation residual gives the asserted leading coefficient.
Each Lagrange basis denominator contains \(k\) differences of magnitude at least \(\sqrt L\).

In the three rows, dividing the perturbation bound by \(M/r^k\) gives respectively
\[
 O_\epsilon(r^{-1/128}),\qquad O_\epsilon(r^{-1/224}),\qquad O_\epsilon(r^{-1/24}).
\]
In particular the middle saving is \(1/28-1/32\).
Multiplying the upper bounds for \(M/r^k\) by \(L^{k(k+1)/2}\) gives respectively
\[
 O(r^{-1/64}),\qquad O(r^{-1/56}),\qquad O(r^{-1/3}).
\]
Thus the rounded leading coefficient stays nonzero while its product with the integer Vandermonde has modulus below one.
That product is integral since each basis denominator divides the Vandermonde up to sign.
At most \(k\) points of a maximal separated set cover the qualifying integers in each piece by neighborhoods of radius \(\sqrt L\).
The largest of the three bounds \(O_\epsilon(r/\sqrt L)\) is \(O_\epsilon(r^{1-1/128})\).
Even charging \(\log n=O(\log r)\) per integer for each of the three exponents gives \(o(r)\).

### The block equations and the first gap

For a retained intermediate prime, the \(i\) factors in \((n)_i\) contain exactly the multiples counted in (5) for \(i\le25r\), all of valuation one.
Also \(l^2>r\), so subtraction of \(v_l(r!)\) gives \(z>t\) and binomial valuation one.
With residues \(x,y\), the ceiling in the valuation formula is nonnegative and is at least one if either residue exceeds \(t\).
A negative valuation therefore requires both to exceed \(t\) and \(x+y\le l+t\), including equality.
It is then exactly \(-1\), equivalent in the shifted indices to \(v+v'<W\).
The largest coefficient index in any block used is at most \((m_*+1)l-1\le r+l\), and \(k\le r+1+l+t<25r<n\) eventually.
After multiplication by \(l/u_k\), integrality kills the left side and every term of nonnegative valuation modulo \(l\).
Since \(v+v'\) and \(v_0\) both belong to \([0,W-1]\) with \(W<l\), equality of the total indices forces their equality and \(a+b=m\).
This gives every coefficient in (6) even when \(2(t+1)\ge l\).

For \(s=o(r)\), omitting the intermediate divisors of \(w(0)\) costs \(O_\epsilon(s)\) by the same distinct product and bounded valuations.
Each prime with \(l-z\le D_0\) divides a numerator factor of \(\binom{r+D_0}{D_0}\) and exceeds \(D_0\) eventually.
Their product thus divides this binomial, whose logarithm is \(o(r)\) since \(D_0/r\to0\).
The remaining primes satisfy \(W\ge s\) and exclude zero as a reduced root.
Reduction of the distinct product of integral factors still contains every distinct reduced root of \(w\), so their number is at most \(s\).

If the first \(s\) block coefficients vanish, then \(t<r\) and either \(a_r\) vanishes modulo \(l\) or \(t+s<r\).
In the latter case \(UH_1'-VH_1\) is divisible by \(X^{r-t-1}\), while the lower part contributes degree at most \(r-t-2\).
They must vanish separately.
Thus the logarithmic derivatives of \(H_1\) and \(\bar w\) agree, and regularity of the latter at zero forces the order of \(H_1\) there to be zero modulo \(l\).
Every integer in \([r-t,r]\) has residue between \(z-t\) and \(z\), both strictly between zero and \(l\).
This proves (7) even for multiplicities reaching or exceeding \(l\).

For \(v=\operatorname{ord}_0 A_0<s\), the equation at \(m=0\) gives order at least \(W-v\) for \(B_0\).
At step \(m\), every term with \(a>0\) has \(b\le m-1\) and order at least \(W-mv\), forcing that bound for \(A_0B_m\).
Removing \(v\) gives (8), also for vanishing blocks.
There is no wrap at \(z+1\), and for both choices of \(j\) we have \(m+1\le 2+1/\epsilon\) and \(l-(j\bmod l)\ge D_0>(m+1)v\).
The position in question is consequently strictly below the guaranteed order and \(l\mid b_j\).
This accounts for the entire intermediate valuation.
Below \(\epsilon r\), the limit superior of \(\pi(\epsilon r)\log n/r\) is \(O(\epsilon)\) with an absolute constant.
Taking the limit superior for fixed \(\epsilon\) before sending it to zero proves the second bound of (2) for either nonzero coefficient.

### Real lists and the coefficient comparison

I checked the permutation formula in v2 by the disjoint placement probability \(\binom{n-i}{j}/\binom nj\).
It gives translation covariance and addition of means for arbitrary real lists.
In the pencil \(F_t=F_0-tB\) of v2, real-rootedness holds for every real replacement \(t\).
The convergence of \(-F_t/t\) to \(B\) on circles excluding its zeros prevents any nonreal zero of \(B\).
Then \(F_0/B\) avoids real values in the upper half-plane and its asymptote fixes the positive sign of its imaginary part.
Its derivative to the right of the last zero of \(B\) is nonnegative by the boundary limit.
If that zero lay beyond all roots of \(F_t\), the nondecreasing quotient \(F_t/B\) would start at positive infinity.
Thus \(B\) is nonnegative at the last root of \(F_t\), proving monotonicity even at a common last zero.

Lowering two averaged entries to \(-T\) and dividing the value at the averaged maximum root by \(T^2\) gives a nonnegative mixed coefficient in the limit.
The original product of the two entries is smaller by one quarter of their squared difference, so averaging cannot raise the maximum root.
At each fixed degree, averaging the extremes of just the selected coordinates drives their range to zero by the squared deviation identity.
Uniform convergence on isolating circles preserves the root counts with multiplicity.
Reflection gives the lower comparison in v2 (4).

Since \(r=o(n)\), eventually the minimizing input has an integer root of multiplicity \(n-r>0\).
Opposite integer translations preserve \(F\) and both exceptional counts.
The range comparison bounds \(p\) once it contains zero, and bounds \(q\) using the mean identity.
The further nearest-integer shift preserves integrality and boundedness even if its choice varies with the lists.
In \(q_0\), zero has multiplicity at most \(n-r\).
Simultaneous vanishing of \(B_r,B_{r+1}\) annihilates the linear and constant terms of \(q_0^{(n-r-1)}\).
For a real-rooted polynomial the inherited derivative roots and one simple root in each successive gap exhaust its derivative degree.
Iterating backwards gives multiplicity at least \(n-r+1\), a contradiction.

The squared-modulus inequality summed over the roots gives (9) by coefficient integration, with a uniform quadratic constant.
The first radius gives \(nbu\le j\) and \(nu^2\le j\).
In \(\log\binom nr\) the falling factorial correction is \(O(r^2/n)\), integral comparison for \(r!\) costs \(O(\log r)\), and passing from \(r\) to \(j\) in \(r\log(n/r)+r\) costs \(O(\log n)\).
All three are \(o(r)\).
The first lower bound in (2) therefore gives \(\log b_0\ge-O(1)\).
Since \(\sqrt{j/n}\to0\), eventually \(b=b_0\) is bounded away from zero.
Now \(nbu=j\) and \(nu^2=O(j^2/n)=o(r)\), so \(j\log b\le-r\log 2\) yields (10), including a nearest-integer tie.

### Strictness at the endpoint

I returned to the lists after the opposite translations.
Boundedness permits subsequence extraction by the monotone quantile argument in v2, and the mean of \(p\) tends to zero.
Comparison (4) of v2 confines the limiting law of \(q\) to \([-2,2]\).
For a monic irreducible factor of degree \(d\), its nonzero integral discriminant bounds the fraction of roots in an interval of length \(0<\delta<1\) by \(1/d+\sqrt{\log C/\log(1/\delta)}\), where \(C>1\) bounds all distances.
Thus concentration at a point makes the degree fraction of sufficiently large factors negligible, counting repetitions.
Only finitely many bounded-degree factors are possible, so concentration forces asymptotically full multiplicity at the point itself.
Every nonlinear irreducible contributes at most half its roots there, forcing an integer point.
The mean separation already proved rules this out, giving \(V>0\) and \(-2<m<2\).

If the upper comparison is sharp along a subsequence, \(x_n\to2-m\) and the mean \(c_n\) of the remaining entries tends to zero.
Averaging these entries at each degree keeps the modified maximum output root at most \(2+o(1)\).
Subtracting \(c_n\) from the averaged first list leaves a single exceptional entry \(x_n-c_n\).
Translating the output back gives \(q(X-c_n)-(x_n-c_n)q'(X-c_n)/n\) by (3).
For fixed \(t>2\), the modified output and \(q(t-c_n)\) are eventually positive.
The quotient \(q'(t-c_n)/(nq(t-c_n))\) is the empirical average of \(1/(t-c_n-y)\).
The gap from \(t\) is eventually at least \((t-2)/2\) for the shifted roots, so weak convergence and \(c_n\to0\) justify the limit.
The exact expansion about \(m\) has zero integrated linear term, and \(t-y\le t+2\) gives the displayed variance correction.
After multiplying by \(2-m\), the lower bound tends to \(1+V/(4(2-m))>1\) as \(t\downarrow2\), contradicting the quotient inequality.
This uses only fixed exterior test points before the final scalar limit.

The strict upper margin and the lower comparison put all roots of \(p\) eventually in a single interval of length \(4c<4\) on this subsequence.
The squared Vandermonde on the distinct roots of \(w\) is a nonzero integral discriminant.
The recurrence gives monic columns in positive degrees after rescaling, with supremum at most \(2c^j\) by the unit circle parametrization.
Using the constant column \(1\), the product of column norms bounds the absolute determinant by \(2^{s-1}s^{s/2}c^{s(s-1)/2}\).
If \(s\) were unbounded, this upper bound would tend to zero along a further subsequence with \(s\to\infty\), contradicting the discriminant lower bound.
The second lower bound in (2) now contradicts (10) on the same subsequence.

### Source scope

I checked [MSS15 arXiv v2](../literature/MSS15/readme.md#yin-arxiv-v2), Definition 1.1 and Theorem 1.3 on pages 2–3, against the local source unit.
I accept the real-rootedness statement for two real-rooted degree-\(n\) polynomials, including repeated roots and real replacements with no integrality requirement.
I checked Sha23, Corollary 7.44 on page 83 and the multiplicity convention of Theorem 7.43 on page 81.
The polynomial comparisons use a strictly positive minimum modulus on each chosen boundary and uniform convergence there.
I used these two established results at statement scope without reauditing their original proofs.
I read the statement and proof of Hun74, Lemma III.6.11 on pages 162–163 and checked its application over \(\mathbb Z\).
For Nat26 I used the recorded DLMF 1.2.8 inspection of 3.3.1–3.3.2 and verified the basis formula directly, since each basis polynomial takes value one at its node and zero at all others.
The difference of two interpolants of degree at most \(k\) vanishes at \(k+1\) distinct nodes and hence is zero.
I did not retrieve the online DLMF pages or rely on a separate interpolation remainder theorem.
I found no unresolved source dependency for the stated uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1003_v4.md#statement) | I checked the sequence quantifiers, minimum exceptional count, degree range and both conditional coefficient bounds. |
| [Finding](#finding) | [Large primes](../../claims/Yin_C_G1003_v4.md#large) | I checked the full prime powers, the commuting operators, both differentiated indices and the first total loss. |
| [Finding](#finding) | [Higher powers](../../claims/Yin_C_G1003_v4.md#powers) | I checked all three interpolation scales, the denominator obstruction and the logarithmic cost. |
| [Finding](#finding) | [Block products](../../claims/Yin_C_G1003_v4.md#carry) | I checked the valuation cases, the truncation and the coefficient identities for every required block. |
| [Finding](#finding) | [First block](../../claims/Yin_C_G1003_v4.md#first) | I checked the gap at zero, induction for the other list, both target positions and the order of limits in the prime losses. |
| [Finding](#finding) | [Nearest integer](../../claims/Yin_C_G1003_v4.md#mean) | I checked boundedness, the nonzero index choice, both estimates at the chosen radius and the binomial comparison. |
| [Finding](#finding) | [Strict endpoint](../../claims/Yin_C_G1003_v4.md#edge) | I checked the point mass exclusion, averaging of the remaining entries, the variance inequality and the determinant bound. |
| [Finding](#finding) | [Signed formula](../../claims/Yin_C_G1003_v2.md#statement) | I checked formula (1) at dimension \(n\) and its real-rootedness input. |
| [Finding](#finding) | [Extreme roots](../../claims/Yin_C_G1003_v2.md#bounds) | I checked the permutation formula, shifts, monotonicity, pair averaging, reflection and (4) for arbitrary real lists. |
| [Finding](#finding) | [Integral limits](../../claims/Yin_C_G1003_v2.md#integer) | I checked compactness and the first discriminant argument through the integer point mass conclusion. |
| [Finding](#finding) | [Earlier modular gap](../../claims/Yin_C_G1003_v2.md#prime) | I compared the logarithmic derivative argument and verified the new residue test at zero independently of the earlier multiplicity restriction. |
| [Finding](#finding) | [MSS15 definition](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked the symmetric additive weights and the conversion of signs. |
| [Finding](#finding) | [MSS15 theorem](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked Theorem 1.3 for every real substitution used in the comparison. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked strict disk comparisons and preservation of multiplicities in the real list argument. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product rule for the integral factors used in the prime and discriminant bounds. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked the leading coefficient formula for distinct integer nodes without equal spacing. |
