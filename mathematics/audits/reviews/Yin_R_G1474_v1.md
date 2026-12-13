---
author: Yin
---

# Independent review of signed cyclotomic corrections and type IV input radii

<a id="finding"></a>
## Removal, the fixed window and escape of both radii

At 2026-12-12T13:13 UTC I found all three statements and their proofs in [G0147 v200](../../claims/Yin_C_G0147_v200.md#removal) valid at their stated scope.
I checked the entire candidate before assessment, SHA256 `E5CE1BADCD0C838CA4F97EA99DC4A2D6C18D4FC9E4EB39EF0DF3ACED99687E16`.
I was the separate reviewing agent for Yin and took no part in developing the argument.
I received the fixed candidate, the assignment and the intended uses of the two tests without development discussion, author defenses or prior findings on this candidate.
I examined the proof and its inputs and formed my conclusions before consulting the earlier reviews of the dependencies cited below.

### Removing both torsion parts

Write \(X=AU,\ Y=BV\).
Even at a common circle zero, the separate logarithms are locally integrable and their difference agrees almost everywhere with the log modulus of the quotient.
Thus
\[
  2h(X,Y)=m(A)+m(B)+\|\log|X/Y|\|_1 .
\]
This follows from the real maximum identity and the vanishing measures of \(U,V\).
In particular \(h\ge0\), and the [reviewed pair estimate](Yin_R_G1473_v1.md#finding) applies to these two nonzero integer polynomials without reduction.
I checked the uniformity in v199.
The common analytic denominator has value \(e^h\) at zero, so the first surviving integer coefficient gives separation \(e^{-H}\).
The normalized coefficient energy is at most two.
The finite threshold construction chooses the shift bound before the smaller cutoff in each band.
The small-energy band bounds the sum of the coordinate entropies outside \(S+\Lambda\) by \(C_{q,M}\epsilon |S|\), leaving the total strictly below the input entropy.
Restoring omitted coefficients after a collision costs at most \(4M|S|t_{j+1}<e^{-H}/2\) in each coordinate, in addition to the rounding error \(e^{-H}/4\).
The resulting relation is exact, with both entries nonzero and lengths bounded solely in terms of \(H\).

The critical point in the [descent](Yin_R_G1408_v1.md#finding) is where one stops.
If each integer length is at most \(L\), the starting coefficient lists have finitely many possibilities in at most \(2L\) variables.
At each node the multivariate gcd and the two residuals specialize nontrivially because both original specializations are nonzero.
A common geometric hypersurface of the residuals would give a rational common factor by taking the distinct normalized conjugates.
A common nontorsion zero \(\alpha\ne0\) after specialization therefore gives a point \(\alpha^u\) on a component of codimension at least two.
The bounded character gives \(\alpha^{b\cdot u}=1\), hence \(b\cdot u=0\).
Taking the primitive relation and restricting both original forms preserves the specializations and lowers the rank.
There are finitely many choices at each node, and a Laurent Bézout identity in rank one survives power substitution, including exponent zero.
Rank zero gives constants.
Consequently the terminal integral residuals range over specializations of a finite list, with length bounded even after collisions.
This step allows torsion zeros on either reduced side.

At every nonzero nontorsion point the residual multiplicities have minimum zero and difference \(\operatorname{ord} A-\operatorname{ord} B\).
Coprimality makes them exactly the two original multiplicities, including repetitions.
After removing monomials the remaining torsion roots occur in full Galois orbits with equal multiplicities within each orbit.
The two residuals thus equal \(aCA,bDB\) for nonzero integer leading coefficients \(a,b\) and monic cyclotomic products \(C,D\).
Division by the leading coefficients preserves integrality by this factorization and cannot increase length.
This covers either or both constant inputs.
A common nontorsion divisor would be invisible in the difference of orders.

For \(T=CA\) or \(DB\), the support size is at most \(\ell(T)\).
The [full divisor argument](Yin_R_G1379_v1.md#finding) controls exactly \(C\) or \(D\).
The bordered minors are nonzero by their pivot coefficients, and the rational ratio-order bound gives finitely many minimal-block patterns for fixed support, allowing repeated terms.
Each consistent pattern cuts out a translated root group because at least one exponent difference is nonzero.
Intersections for the Euler derivatives and inclusion–exclusion through multiplicity at most the support size minus one give the bounded signed binomial count.
The change from constant-one to monic normalization has modulus one.
Each rotated binomial contributes the same finite \(L^1\) norm by Haar invariance, and the empty divisor contributes zero.
Since
\[
 \|\log|T|\|_1=2\int\log^+|T|\,d\nu-m(T)\le 2\log\ell(T),
\]
subtraction gives both bounds in (2) independently of the size and overlap of \(U,V\).

### The five quantities and the quantifier on the window

The nontorsion hypothesis excludes the endpoints \(1,-1\), so inversion pairs the roots, the degree is even and the constant term is one.
Kronecker's theorem gives \(\mu=m(P)>0\).
The full square list gives a monic integral reciprocal \(G=P_{[2]}\) of the same degree, with \(m(G)=2\mu\) and no torsion roots.
A common root would force \(P\mid G\), hence equality, contradicting the measures.
For example, the roots of \(P=z^4-4z^2+1\) collide under squaring and give \(G=(z^2-4z+1)^2\).
Here \(P\) has no rational root, and an integral monic quadratic factorization would require an integer square equal to \(2\) or \(6\).

For either corrected logarithm \(f\), its mean is \(\mu\), so \(|w-\mu|\le\|f-w\|_1\).
Choosing within one of each infimum therefore bounds \(\|f\|_1\) uniformly whenever that infimum and \(\mu\) are bounded.
The two pair heights are then \((\mu+\|f\|_1)/2\) and \((3\mu+\|f\|_1)/2\), respectively.
Removal yields a short cyclotomic multiple of \(P\) in either case, on the denominator side in the second.
The length minimum exists by integrality and the choice of multiplier one.
Its boundedness gives the uncorrected log bound by the divisor estimate above.
Conversely \(P(z)P(-z)=G(z^2)\) gives \(\|\log|G|\|_1\le2\|\log|P|\|_1\), so the trivial corrections and center zero bound both infima.
The common half-degree phase gives \(|P^2+G^2|=|P|^2+|G|^2\) on the circle.
The square root of half this sum lies between \(\max(|P|,|G|)/\sqrt2\) and \(\max(|P|,|G|)\).
Integration gives precisely the two inequalities for \(L_P\), and \(h(P,G)\) is the second pair height with trivial corrections.

For fixed \(u>0\), eventually \(0<m(F_i)<u\).
Minimality then gives \(u\le n_i m(F_i)<2u\), including equality at the lower end.
Window membership is a tail assertion.
Degree preservation makes each full \(P_i\) an irreducible reciprocal unit minimum and gives \(m(P_i)=n_i m(F_i)\).
In the [dyadic limit](Yin_R_G1311_v1.md#finding) the conductor tends to infinity at each fixed \(P_i\), so the input-dependent error causes no interchange of limits.
As a separate check put \(j=v_2(n_i)\) and \(G_i=(P_i)_{[2]}\).
The coefficient congruence gives \(G_i-P_i\in 2^{j+1}\mathbb Z[z]\), and the distinct measures give \(G_i-P_i\ne0\).
Consequently
\[
 (j+1)\log 2\le m(G_i-P_i)\le L_{P_i}+\log 2,
\]
where the upper bound follows from \(|G_i-P_i|^2\le2(|G_i|^2+|P_i|^2)\).
Thus \(L_{P_i}\to\infty\) since \(n_i\to\infty\) through powers of two.
Any failure of divergence of one of the other quantities gives a bounded subsequence and contradicts the equivalence there.

Under gap failure, factoring after removing zero roots gives positive-measure unit factors once the total measure is below \(\log 2\).
In the [degree reduction](Yin_R_G1126_v1.md#finding), taking the norm to a proper power subfield lowers degree and divides the positive logarithmic measure by the index of the norm-generated field in that subfield.
Indeed all extensions of a given embedding have equal root modulus.
The norm remains a unit and the process terminates.
Smyth's bound gives reciprocity at the endpoint once the original measure is below the logarithm of the plastic number.
Hence a uniform bound for either infimum throughout one such window would prove the unrestricted gap, with choices allowed to vary with the polynomial.

The integrality and torsion cautions withstand direct tests.
The rational pair \((z+1/N,1)\) for integers \(N\ge2\) has height at most \(\log 2\), yet every integral presentation has denominator divisible coefficientwise by \(N\).
Appending \((z-1)^k\) to a fixed minimum allows exact cancellation by a signed correction while the uncorrected log norm grows at least as \(k\|\log|z-1|\|_1-\|\log|P|\|_1\).

### Both input radii

The type IV hypotheses are those of equation (7.3) with both inputs monic and SS-interlacing of type 2.
I checked the [ordering and simplicity](Yin_R_G0562_v1896.md#finding) and the [Pisot extraction](Yin_R_G0562_v1895.md#finding).
Pairing the two negative exterior residues after squaring the real coordinate leaves one negative square.
The divided-difference vectors for distinct repeated real solutions would be orthogonal null vectors, necessarily proportional, which the distinct poles preclude.
With just one pole the derivative cannot vanish.
A repeated Salem trace would have a distinct repeated compact conjugate, so the exterior solution is simple.
The signs above the exterior pole and at a possible endpoint pole then force \(P\) reciprocal, \(Q\) antireciprocal and \(\tau<r_P<r_Q\).
For \(D=Q/(z-1)\) the deformation \(P-cD\) moves compact roots inward initially and permits no circle crossing for \(0<c<1\).
At \(c=1\) the signs at \(\tau,r_P\) locate the sole exterior root \(\theta\) strictly between them, even if a factor \(z-1\) remains.

The cleared \(F\) is monic with constant term \(-1\).
Clearing can add only endpoint roots by coprimality.
Thus \(F\) and either \(J\) have a single simple exterior root each.
Kronecker's theorem makes every other irreducible factor cyclotomic, giving the [complete factorizations](Yin_R_G1147_v1.md#finding) with \(m(F)=\log\tau\), \(m(J)=\log r_J\).
Equality of \(R,H_J\) would give that minimum two distinct exterior roots.

The [centered comparison](Yin_R_G1176_v1.md#finding) uses both complete root lists.
On either open semicircle, successive roots of \(J\) bracket an output root by alternation and the constant sign of the intervening phase multiplier.
The disjoint intervals leave only boundedly many unmatched roots by the degree difference of one, including endpoints with multiplicity.
The two positive reciprocal pairs project to equal masses at angle zero and cancel.
After subtracting the uniform mass difference, the signed counting measure has a mean-zero primitive bounded absolutely in supremum norm.
At frequency \(k\ne0\) the projected log difference has Fourier coefficient \(2\pi i k\,(-1/(2|k|))=-\pi i\operatorname{sgn} k\) times that of the primitive.
For each pair \(r,r^{-1}\) the correction from projection to the centered logarithm has coefficient of modulus \((1-r^{-|k|})/|k|\).
Parseval therefore gives an absolute \(L^2\) bound \(C\) for the centered difference, independent of both radii and all degrees.
Cauchy–Schwarz on the probability circle now gives
\[
  2h(F,J)\le \log\tau+\log r_J+|\log\tau-\log r_J|+C
            =2\log r_J+C .
\]
On a subsequence with \(r_J\) bounded, (2) gives a monic integral cyclotomic multiple of \(R\) of uniformly bounded length, hence uniformly bounded support.
Its total logarithmic measure is exactly \(\log\tau>0\), contradicting isolation of zero as \(\tau\to1\).
This excludes a bounded subsequence separately for either input, which proves divergence of both.

In the [radius comparison](Yin_R_G1188_v1.md#finding), the two evaluations are at \(1/\theta\) and \(1/r_P\), strictly below \(1/\tau\).
The centered estimate gives bounded normalized outer factors and inverses there by the Poisson estimate, since \(\theta\) is at least the plastic number.
Their errors from one are \(O(1/\theta)\) and \(O(1/r_P)\), respectively.
The first ratio in (1) of G0914 v8 bounds \(r_P-\theta\), forcing \(\theta\to\infty\) because \(r_P\to\infty\).
Since \(\tau\) is bounded, the relative estimates give \(r_P-\theta=1+O(1/\theta)\) and \(r_Q-r_P=r_P-\tau+O(1)\).
This excludes every bounded limiting triple, including the setting of [the earlier relation test](Yin_R_G1242_v1.md#finding), without any relation hypothesis.
The comparison with that test uses only its bounded limiting regime.

### Source coverage and limits

I checked [Bombieri, Masser and Zannier, Theorem 4.1](../../literature/pdf/BMZ07.pdf#page=20), published pp. 20–21, for components over \(\overline{\mathbb Q}\) in rank at least two with trivial twists.
For the rational minimal-block bound I checked the local prime-power and square-free grouping proof and the attribution to Mann's Theorem 1 in [Evertse, equation (2.1) and the paragraph before Lemma 1](../../literature/pdf/Eve99.pdf#page=3), manuscript pp. 2–3.
The local proof allows repeated roots and supplies the bound without using Mann's original proof.
I checked [McKee and Smyth](../../literature/pdf/MS12b.pdf#page=5), arXiv:1008.0731v2, §§2.4–2.5 and Theorem 7.3 on pp. 5–6 and 16–17, for the input conditions, residue signs and equation.
The argument needs no assertion that every Salem number admits type IV.
I checked [Dobrowolski and Smyth, Theorem 2](../../literature/pdf/DS17.pdf#page=2), arXiv:1606.04376v2, p. 2, for the entire nonzero integer multiple at fixed support.
I used the recorded primary inspection of Smyth's 1971 theorem for the nonreciprocal gap.
I accept the external inputs at statement and applicability depth without a new audit of their proofs.
I found no missing substantive source or unresolved dependency for the candidate.

The proof supplies neither the uniform bound on a window nor an exclusion of escaping type IV witnesses.
This finding covers the fixed Claim only and makes no Task completion judgment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Separate nontorsion parts](../../claims/Yin_C_G0147_v200.md#removal) | Statement and proof of (1) implying both bounds in (2), including constants, multiplicities and unrestricted cyclotomic products. |
| [Finding](#finding) | [Fixed window](../../claims/Yin_C_G0147_v200.md#window) | Statement and proof of equivalence among the five bounds, dyadic divergence, the unrestricted implication and limitations on the hypotheses. |
| [Finding](#finding) | [Type IV](../../claims/Yin_C_G0147_v200.md#radii) | Statement and proof for each input, escape of the Pisot root, both asymptotics and the remaining scope. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) and short integral presentation (2) for arbitrary nonzero integral pairs. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Energy and integer separation for a common denominator. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Coordinate entropy bounds and order of choices. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform sumset and band bounds independent of degrees. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit and restoration of the omitted tails. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Through specialization of both short residuals with no common nontorsion root. |
| [Finding](#finding) | [Character theorem](../../claims/Yin_C_G0345_v236.md#source) | Bound depending only on each algebraic component, with twists one. |
| [Finding](#finding) | [Lattice quotient](../../claims/Yin_C_G0345_v236.md#descent) | Primitive restriction, rank loss and finite branching. |
| [Finding](#finding) | [Entire torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Bounded signed rotated binomial representation with all multiplicities. |
| [Finding](#finding) | [Minimal blocks](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Rational signs, repetitions and the square-free ratio-order bound. |
| [Finding](#finding) | [Mann attribution](../../claims/Yin_C_G0345_v204.md#orders) | Identification via Evertse for nondegenerate rational relations only. |
| [Finding](#finding) | [Doubling integral](../../claims/Yin_C_G0147_v58.md#limit) | Total measure normalization and the full-degree floor at each fixed input. |
| [Finding](#finding) | [Dyadic estimate](../../claims/Yin_C_G0147_v56.md#digits) | Valuation and conductor dependence of (4). |
| [Finding](#finding) | [Powering and reduction](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient congruence, unit factor, norm descent and eventual reciprocity. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Full square lists and the increase by one dyadic digit. |
| [Finding](#finding) | [All powers](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Preservation of units, degree drop and exact division of total logarithmic measure. |
| [Finding](#finding) | [Complete factors](../../claims/Yin_C_G0914_v4.md#core-moments) | Single exterior minima of the output and each input with their full cyclotomic factors. |
| [Finding](#finding) | [Strict order](../../claims/Yin_C_G0904_v189.md#statement) | Input orientation, ordering and lower bound for the intermediate root. |
| [Finding](#finding) | [Simplicity](../../claims/Yin_C_G0904_v189.md#poles) | Single negative residue, repeated traces and endpoint pole exclusion. |
| [Finding](#finding) | [Pisot root](../../claims/Yin_C_G0904_v189.md#pisot) | Location and extraction including the equal endpoint case. |
| [Finding](#finding) | [Centered comparison](../../claims/Yin_C_G0914_v7.md#input-tail) | Absolute full-polynomial logarithmic distance in the proof of (1), before the crossing tests. |
| [Finding](#finding) | [Complete arc counts](../../claims/Yin_C_G0914_v5.md#transfer) | Bounded centered primitive for either full input against the output. |
| [Finding](#finding) | [Semicircle pairing](../../claims/Yin_C_G0901_v575.md#circle) | Pairing with bounded exceptions for either input, unaffected by the sign of the cleared polynomial. |
| [Finding](#finding) | [Angular identity](../../claims/Yin_C_G0917_v2.md#angular) | Fourier multiplier of the projected logarithm in turns. |
| [Finding](#finding) | [Large radii](../../claims/Yin_C_G0914_v8.md#radii) | Two absolute comparisons and their relative errors along the escaping sequence. |
| [Finding](#finding) | [Evaluations](../../claims/Yin_C_G0914_v8.md#outer) | Normalized factors and both identities in (4). |
| [Finding](#finding) | [Three-radius test](../../claims/Yin_C_G0914_v20.md#height) | Comparison only with the bounded smallest quadratic limit, without relying on its relation-height bound. |
| [Finding](#finding) | [Mahler convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Circle probability, total logarithmic measure and Kronecker's characterization including multiplicities. |
| [Finding](#finding) | [Reciprocity convention](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Reciprocity up to sign and the nonreciprocal threshold. |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold for a nonzero nontorsion algebraic integer. |
| [Finding](#finding) | [Type IV definition](../literature/MS12b/Yin_U002.md#ms12b-u002) | Both monic inputs, type 2 SS-interlacing, signs and nonzero solutions of (7.3). |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Isolation of zero for total logarithmic measures of entire integer polynomials with bounded support. |
