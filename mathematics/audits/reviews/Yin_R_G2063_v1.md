---
author: Yin
---

# Independent review of cofactor exclusions, prime conditions and forced multiplicity

## Finding

At 2026-12-20T19:25 UTC I found Theorems 1 and 2, the estimates (5)–(7) and the stated consequences of [C147 v246](../../claims/Yin_C_G0147_v246.md#statement) supported at their stated scope.
I found no mathematical gap or unresolved source dependency in the assigned proof.
The sum price is the largest pair price, and the dyadic lower bounds do not supply a corresponding upper bound.
This key-step review makes no Claim assessment or Task completion decision.

I reviewed for Sheng Yin in a separate isolated Codex context with no role in developing or repairing the proof.
I checked the complete working file through line 366 before any subsequent decision, with SHA-256 `6981CC5B9457E0509300DB045959438D6FA063EFDB4F1C3AD86A5A31589F7B7F`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical arguments before consulting prior assessments or review conclusions.
I then checked the relevant source passages, decisions, findings, relationships and bindings against the actual uses below.

### Individual and simultaneous avoidance

Reciprocity and monicity give \(F(0)=1\), since the opposite sign would give a root at one.
The power basis modulo \(F\) is integral and evaluation at the distinct complex roots diagonalizes multiplication by \(H\), giving the stated resultant as determinant.
Reduction modulo \(m_0>1\) gives an invertible matrix exactly when its determinant is a unit, including at prime powers.
A preimage of one gives the inverse of the class of \(H\), and conversely an inverse gives an inverse multiplication matrix.
The case \(m_0=1\) imposes no condition.

The witness \(G=F\) makes every infimum finite, and every admissible \(G\) has at least two nonzero integer coefficients since it has a nonzero root.
Increasing the exponent to the full multiplicity preserves avoidance and cannot raise either charge.
An extra copy of \(F\) in the cofactor would give zero resultant, impossible in (1) for \(m_0>1\).
For a nonreciprocal primitive \(P\), irreducibility rules out any common factor with its reversal by degree and primitivity, including \(X^*=1\).
The replacement thus avoids \(P\), preserves the circle modulus and does not increase degree.
For the \(k\)-th power, orthogonality of the monomials under probability arclength bounds the Euclidean coefficient norm by \(\ell(G)^k\).
The sum of absolute coefficients costs at most the additional factor \(\sqrt{k\deg G+1}\), whose logarithm divided by \(ka\) tends to zero.
This argument treats a single exclusion at a time.

For \(M>T\), only finitely many factors of the first cofactor need additional witnesses, even for an infinite list.
The individual infima and the reversal argument provide these with both inequalities strict.
Passing to exact exponents, then a common multiple of the exponents by powering, preserves the bounds by submultiplicativity.
Removing integer contents also preserves them.
Every prohibited divisor of the first cofactor is absent from at least one of the resulting cofactors.
Their primitive gcd \(D_0\) therefore avoids the list in (3), and in (2) its resultant is prime to \(m_0\) by multiplicativity, including when \(D_0\) is constant.
Primitive division leaves integral \(U_i\) with no common complex zero, since a common root would give a common minimal polynomial over the rationals.

### The real span and the residue class

For \(m>0\), at each root of a degree-\(m\) member \(U\) the polynomial in the real parameter \(t\) used to choose \(V\) is nonzero.
A single choice outside finitely many exceptional values makes \(V\) invertible modulo \(U\), even for repeated roots.
In a relation with coefficient polynomials of degree below \(m\), reduction modulo \(U\) kills the coefficient of \(V^k\).
Successive cancellation and reduction then give independence of all \(m(k+1)\) columns.
Their degrees are at most \(km+m-1\), so they fill that space and \(X^m U^k\) supplies the last degree.
Expanding \(V\) uses only products from (8), allowing the basis to be chosen from the integral products themselves.
This last choice gives (9) by multiplying the corresponding \(G_i\) and shifting.

Rounding the real coordinates of one after division by \(m_0\) subtracts an integral multiple of \(m_0\) in every ordinary coefficient.
The residual basis coordinates have modulus at most \(m_0/2\), with no requirement that the basis generate the integer lattice.
For \(n>0\) the two endpoint factors and the size-\(2n\) Sylvester determinant have total degree at most \(2n+2\) in the perturbation parameters.
Their product is nonzero somewhere because the real affine map is onto and \(X^n+2\) has no common root with \(1+2X^n\).
The grid has \(2n+3\) choices per coordinate, so successive univariate interpolation gives a simultaneous nonvanishing choice.
The end coefficients ensure that the fixed degrees in the determinant are the actual degrees.
Any self-reciprocal factor up to sign would divide both polynomials, which rules it out.
For \(m=n=0\) the choice one works and the integral basis constant has modulus at least one.

The cofactor \(D_0^k V_1\) consequently meets the required restriction, using \(V_1\equiv1\bmod m_0\) in (2).
The entire cofactor is congruent to \(D_0^k\) modulo \(m_0\), which suffices because the class of \(D_0\) is already a unit for \(m_0>1\).
Each final coordinate for \(n>0\) has modulus at most \(m_0(2n+5/2)\), within the stated bound.
Compared with the largest original charges, the additional degree charge is at most \(m/(ka d)\) and the additional coefficient charge is at most \(\log((n+1)m_0(2n+3))/(ka)\).
Both tend to zero with the finite list and modulus fixed, so the two strict margins survive.
Conversely (1) excludes every member of \(\mathcal S_{m_0}\) by resultant multiplicativity, and exact multiplicity permits adjoining \(F\) throughout.
This gives both directions of (2)–(3) without a simultaneous nonreciprocal avoidance assumption.

### Optimization and attainment

In (10) taking \(x\downarrow D\) from above includes \(D=1\), and approximation at each fixed \(x\) gives the reverse inequalities with the same restriction.
For \(x>\sup_P B_P\), witnesses approaching each \(B_P\) eventually have \(D<x\), giving \(b_P(x)\le B_P\).
Taking \(x\) below any larger test value for the maximum and applying (3) proves the desired upper bound.

For the sum, multiplication with powers preserves avoidance because a primitive irreducible is prime.
With \(w_i=k_i a_i/(k_1a_1+k_2a_2)\), the product satisfies \(D=\sum_i w_iD_i\) and \(h\le\sum_i w_i h_i\).
The ratios of these weights are dense in the positive reals, and strict inequalities persist near a chosen interior ratio.
Thus each union of open intervals is an interval, also for the shortened upper endpoints.
For \(M\) above the pair supremum choose \(\delta>0\) with \(M-\delta\) still above it.
Each pair has a common witness of cost below \(M-\delta\), giving an intersection of length greater than \(\delta/2\) after shortening by \(\delta/2\), including for a repeated pair.
Every shortened left endpoint plus \(\delta/2\) is therefore at most every shortened right endpoint.
All intervals lie in \((1,M)\), so a point strictly between the two extremal endpoints exists even for infinitely many factors.
At that point (3) gives \(x_0+b_S(x_0)\le M-\delta/2\).
Letting \(M\) decrease to the pair supremum proves the upper bound, and restriction gives the lower bound in both optimizations.

A witness below a strict threshold forces every individual exclusion reaching it to divide a single nonzero cofactor.
This proves finiteness and attainment for individuals above the unrestricted value.
For a sequence approaching a strictly larger pair supremum, the same finite set supplies a fixed first member on a subsequence after exchanging the two positions if necessary.
If that member alone falls short, a witness avoiding it below the supremum restricts the second member to another finite set on the tail.
A repeated pair realizes any single price, and \(F\) alone realizes the unrestricted value even for an empty list.
Thus a strict increase has actual excluded witnesses, with \(F\) dispensable.
For a product of distinct primes the exclusion set is the union of the individual sets.
Choosing a prime for each witnessing factor and using monotonicity gives the assertions for one or two primes, including equality throughout when there is no increase.

### Division and the dyadic estimates

For \(r>0\) at current degree \(L\), division by \((X-\beta)^r\) uses only inverse coefficients through \(L-r\).
For \(|\beta|\ge1\) their moduli sum to at most \(\sum_{t=0}^{L-r}\binom{r+t-1}{t}=\binom Lr\) by formal expansion.
Reversing through the current degree gives the same estimate from \((1-\beta X)^{-r}\) for \(|\beta|<1\), including zero.
Each of the \(n\) stages costs at most \(\binom Nr\), and division by the leading coefficient to power \(r\) cannot increase the norm.
The integral final quotient still contains \(F^a\) and its cofactor avoids \(P\).
For \(r>0\), the index-\(r\) term of \((1+r/N)^N\le e^r\) gives the error in (5) with \(N=adD\) and \(r=as\).
There is no loss at \(r=0\).
For fixed \(F,P\), the error tends uniformly to zero as \(s\downarrow0\) on bounded degree charges.
These charges are bounded by \(x\) or by the approximating maximum, so a fixed positive price difference forces \(s\) away from zero.

Degree preservation gives full simple powered lists with \(m(P_i)=2^i m(P_0)\), and initial reciprocity pairs the powered roots with their inverses.
The positive entry separates the minima and gives \(m(P_i)<1\) for \(i<j\).
The squaring map on monic coefficient vectors has coordinates \(c_t^2+2H_t(c)\) with integral \(H_t\).
It fixes residues modulo two and gains one digit from any congruence modulo \(2^u\) with \(u\ge1\).
Telescoping therefore gives \(P_j\equiv P_i\bmod 2^{i+1}\) for every \(i<j\).
Evaluation of the integral difference quotient at a root of \(P_i\) gives a nonzero algebraic integer, so taking the norm of \(P_j(\beta)\) in the degree-\(d\) field of that root \(\beta\) gives divisibility by \(2^{d(i+1)}\).
This also verifies membership in \(\mathcal S_2\).

At each simple root \(\beta\) of \(P=P_i\), the order-\(r\) Taylor coefficient is \(F(\beta)^a P'(\beta)^r H_0(\beta)\), with no factorial.
The product of the absolute derivatives is the absolute polynomial discriminant by monicity, and the factor from \(H_0\) is a nonzero integer in absolute value.
The coefficient estimate uses \(\binom tr\le\binom Nr\) and \(t-r\le N-r\) for \(r\le t\le N\).
Dividing the product inequality in logarithms by \(ad\) gives
\[
 (i+1)\log 2\le h+(D-s_i/d)m(P_i)
       +a^{-1}\log\binom Nr-\frac{s_i}{d}\log|\operatorname{disc}P_i|.
\]
Dropping the nonpositive measure correction and combining the binomial contribution \(s_i\log d\) with the discriminant gives exactly the upper estimate in (6) after taking the positive part.
At zero multiplicity the bound is \(h+Dm(P_i)\), at most each of \(h+xm(P_i)\), \((1+m(P_i))\max(D,h)\) and \(h+D\).
This gives all three individual bounds by infimization.

Distinct factors of degree \(d\) consume at most \(\deg H=ad(D-1)\) degrees, so \(\sum_{i<j}s_i\le D-1\).
The continuous extension of \(s\log(\mathrm e D/s)\) increases from zero to \(D\) on \([0,D]\).
Each positive deficit in (7) is thus at most \(s_i\Delta_{P_i}\), and division by \(1+\Delta_{P_i}\) costs at most \(s_i\), including when \(\Delta_{P_i}=0\).
This covers \(D=1\) and the empty sum at \(j=0\).
For an avoided \(P\ne F\) of degree \(n\), the ordinary root product similarly gives \(\log|\operatorname{Res}(P,F)|\le nh+dD m(P)\), including the leading coefficient of \(P\).
Such lower tests do not establish simultaneous low cost.

### Source scope and limitations

I matched the mathematical texts before the assessment histories of C147 v225, v228, v229, v233 and v242 to the respective prior review digests with LF endings and a single terminal newline.
I used prior findings only for the unchanged passages identified below.
I checked the general span, residue perturbation, price optimizations, varying degree in division and simultaneous tower estimates directly.
The annular hypotheses in v228, the unit construction in v233 and the distribution results used elsewhere in the earlier work are unnecessary here.
I checked the retained Milne and Mazur–Petrenko statements against the applications and used the cited source units for the conventions.
The finite coefficient identities and inequalities were checked directly.
I found no missing substantive attribution at this scope.
I did not re-audit the complete external proofs or undertake formal verification.
The fixed reciprocal problem and the conditional tower estimates settle neither alternative for unrestricted positive total logarithmic Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | The unrestricted alternatives and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the question about powers and short multiples. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials with leading coefficient and multiplicities and no degree normalization, for scope only. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v246.md#origin) | Opening claims, comparison of primes and the role of the earlier spanning construction. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v246.md#statement) | All definitions, order, modulus, strict degree constraint, arbitrary sets of factors reciprocal up to sign, (1)–(3) and the individual nonreciprocal case. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v246.md#charges) | Both charges, (4), prime subsets, finiteness and attainment for actual excluded factors. |
| [Finding](#finding) | [Multiplicity bounds](../../claims/Yin_C_G0147_v246.md#multiplicity) | All hypotheses, discriminant convention, fixed-input implication and constants in (5)–(7). |
| [Finding](#finding) | [Individual exclusions](../../claims/Yin_C_G0147_v246.md#proof) | Exact multiplicity, reversal, norm limit, witnesses, common exponent, contents and gcd. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v246.md#spanning) | Real span (8), bound (9), rounding, grid, constant case, residue condition and both strict limits. |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0147_v246.md#intervals) | Both infima in (10), products, open intervals and uniform margin for infinite intersections. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G0147_v246.md#attainment) | Individual finiteness, pair subsequences, repeated indices and reduction to at most two primes. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0147_v246.md#division) | Formal expansions on both sides of the circle, zero roots, nonmonic factors, binomial bound and fixed-degree uniformity. |
| [Finding](#finding) | [Dyadic estimates](../../claims/Yin_C_G0147_v246.md#tower) | Every preceding level, power congruence, norm, Taylor coefficient, signs, all three prices, summed deficits and final limits. |
| [Finding](#finding) | [C147 v242 prices](../../claims/Yin_C_G0147_v242.md#statement) | Equation (1) for the degree and logarithmic charges and the prime sum price, with the fixed-multiple comparison in (2). |
| [Finding](#finding) | [C147 v242 comparison](../../claims/Yin_C_G0147_v242.md#tower) | The preceding minimum at two and the distinction from choosing a prime after fixing a multiple, as motivation only. |
| [Finding](#finding) | [C147 v229 cost](../../claims/Yin_C_G0147_v229.md#statement) | Equation (1) at \(\lambda=1\) only, without invoking any realization theorem. |
| [Finding](#finding) | [C147 v233 rounding](../../claims/Yin_C_G0147_v233.md#rounding) | Reduction modulo a coprime polynomial, counting dimensions and real rounding in (6) as precedent for the new proof. |
| [Finding](#finding) | [C147 v225 tower](../../claims/Yin_C_G0147_v225.md#tower) | Nontorsion algebraic unit and degree preservation at dyadic powers, with initial reciprocity added in v246. |
| [Finding](#finding) | [C147 v225 proof](../../claims/Yin_C_G0147_v225.md#proof) | Primitive division, full powered lists, telescoping and degree factor in the norm in (9) only. |
| [Finding](#finding) | [C147 v228 removal](../../claims/Yin_C_G0147_v228.md#removal) | Truncated formal inversion and reversal for each linear power, with the degree and leading coefficient rechecked here. |
| [Finding](#finding) | [C147 v228 multiplicity](../../claims/Yin_C_G0147_v228.md#multiplicity) | The Taylor coefficient, integer resultant and discriminant product of (6), without importing the annular bound. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded one-variable formula in section 1 of v1, with total logarithm, leading coefficient, multiplicities and circle zeros. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions in v1 for the root product and coefficient length, with the order determinant verified here. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 of v2 for the polynomial discriminant in degree at least two, with the linear empty product fixed in v246. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at powers of two and the integer norm, without the interval criterion. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient contraction for the full power polynomial, including repeated residues. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Adjacent characteristic polynomials of the integral companion as a second check of the coefficient congruence. |
| [Finding](#finding) | [MP10 p. 184](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii) at \(p=2\) and exponent parameter \(i+1\), checked at statement and applicability depth. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Kea Books pagination for the identities used in v228. |
| [Finding](#finding) | [Mil22 pp. 72–73](../../literature/pdf/Mil22.pdf#page=82) | Propositions 4.35(a)–(b) and 4.36 for interchange, the leading term and the monic derivative product. |
| [Finding](#finding) | [R2061](Yin_R_G2061_v1.md#finding) | Independent coverage of v242 prices and the preceding dyadic minimum only. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of the v229 definition and normalization of the maximum. |
| [Finding](#finding) | [R2051](Yin_R_G2051_v1.md#finding) | Independent coverage of the real span and coordinate rounding in v233. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of the v225 tower, power congruence, norm and primitive cancellation. |
| [Finding](#finding) | [R2042](Yin_R_G2042_v1.md#finding) | Independent coverage of the Taylor product and formal division under the original v228 hypotheses. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent coverage of the digit iteration and integer norm in C911 v1. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coverage of the universal coefficient contraction in C904 v244. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Independent coverage of the matrix congruence and attribution in C345 v206. |
