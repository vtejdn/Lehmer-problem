---
author: Yin
---

# Independent review of quantitative separation from signed cyclotomic products

<a id="finding"></a>
## The support bound and logarithmic separation hold

At 2026-12-12T15:09 UTC I found no mathematical gap in (1)–(6) or the stated applications of [G0147 v204](../../claims/Yin_C_G0147_v204.md#separation) with the normalizations detailed below.
I reviewed the whole working candidate for Yin, SHA-256 `BE284793496D80F0BA63EE771FB4BEC47BFE027E1DF166360B74F944D4D80AF3`.
I was the separate reviewing agent and took no part in developing or repairing the proof.
I received the fixed object and checking instructions without proposer discussion, defenses or prior verdicts.
I examined the candidate and the mathematical inputs, including the relevant arguments of the earlier Claims, and formed my findings before consulting their assessment histories and independent reviews.

The hypothesis concerns a surviving zero or pole in \(\mathbb C^\times\) of infinite multiplicative order.
A degree difference alone cannot supply this condition.
The measure is total logarithmic measure, with multiplicities, and the circle measure throughout is normalized arclength.
The bounds are uniform over the corrections and presentations, including unbounded common factors, and over the real center.
The doubling comparison uses exact reciprocity \(P^*=P\) of the monic constant-one polynomial.
The conclusion is a necessary obstruction at small positive measure.
It gives neither a positive gap nor inputs tending to zero under the [Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).
This review makes no adoption or completion decision.

### Orders inside the disk and removal of common substitutions

Reversal makes a constant-one integer polynomial monic, so its normalized rational factors are integral by Gauss's lemma applied after reversal.
Separating the complete cyclotomic factors and normalizing at zero gives the asserted integral binomial exponents, including the sign for \(\Phi_1\).
Cancelling a common integral factor subtracts twice its nonnegative measure from the sum.
At least one nontorsion factor remains, so the positive exponent list defining \(a\) is nonempty even if one side is constant.
A common zero or a torsion zero after removal of \(z\mapsto z^a\) would lift to one before removal.
The map preserves circle probability, giving \(m(A_0)+m(B_0)\le\mu\).

If \(o_0\) were invariant under \(\boldsymbol\mu_p\), coprimality would give separate invariance of both root multisets.
The constant coefficients fix the two scalar factors, so every occupied exponent would be divisible by \(p\), contradicting the choice of \(a\).
For a discrepant pair choose a point of nonzero order.
Its inverse is a nonzero nontorsion algebraic integer, hence has a conjugate of modulus greater than one by Kronecker applied to its minimal polynomial.
Extending this embedding to the field containing the pair preserves the two orders and primitivity of the relating root of unity.
Both images thus lie strictly inside the disk.
The power map is unramified off zero and sends \(\boldsymbol\mu_{p^{e_p+1}}\) onto \(\boldsymbol\mu_p\), since \(v_p(a)=e_p\).
Lifting gives the required discrepancy for \(F\) for each \(p\), as the torsion divisor is absent there.

Write \(S_p=I-V_p/p\).
Then \(J_p^e=S_p^{-1}T_p^e S_p\) and \(J_pV_p=I\) since \(S_p\) commutes with \(V_p\).
Averaging over the fibers is contractive by Cauchy–Schwarz, and \(V_p\) is isometric with \(T_pV_p=I\).
Thus \(\|J_p^e\|\le(1+1/p)/(1-1/p)\) even for arbitrarily large \(e\).
The product of these bounds is at most \(\exp(2(Y+1)/(Y-1))\).
The mean functional and the constants are fixed by \(J_p\).
For \(p\nmid j\), multiplying over the preimages gives \(T_pw_j=w_j/p\), so \(T_pS_pw_j=0\).
For \(p\mid j\), \(w_j=V_pw_{j/p}\).
Successive applications therefore retain precisely the binomials whose indices are divisible by \(a\), dividing those indices by \(a\) with the original integral multiplicities.
The other logarithm starts as \(V_a\log|A_0/B_0|\) and each step removes the indicated part of the substitution.
This proves (3) and supplies integral constant-one numerator and denominator for \(G\) of summed measure at most \(\mu\).
All logarithms used here lie in \(L^2\) since only finitely many logarithmic singularities occur.

### Sparsity on the original circle

A scalar and an integral monomial leave orders on \(\mathbb C^\times\) unchanged and change the circle logarithm only by a constant.
Two monomials cannot supply the discrepancy, so \(N\ge2\).
For an actual \(h\)-term polynomial with \(2\le h\le N\) normalized to supremum one, the positive sublevel probability \(\delta\) at \(e^{-t}\) satisfies
\(1\le(A_*/\delta)^{h-1}e^{-t}\) on \([0,2\pi]\).
The exponents are imaginary and no frequency spacing is required.
The resulting tail bound also holds for null sublevel sets, giving squared logarithmic norm at most \(2A_*(N-1)^2\).
A normalized monomial contributes zero.
Centering is an orthogonal projection, so the triangle inequality and (3) give (4) without assuming a sparse presentation of \(G\).

With \(c_*=(\log 2)/64\), failure of (2) gives \(N\le Y^{c_*}\).
The prime count at modulus one, with error exponent two at \(Y,2Y\), gives \(|\Pi|\gg Y/\log Y\).
Each pair causing a deletion loses all remaining distinguishing primes permanently.
There are at most \(M=(2N)^2\) pairs and fewer than \(sM\) deletions per pair, giving the deletion bound below.
For \(s\le\sqrt L/8\) both losses satisfy
\[
 sM^2=16sN^4\le16sY^{4c_*}=o(Y/\log Y),\qquad
 2^{s+1}N/Y\le 2Y^{-1+9(\log 2)/64}=o(1).
\]
Thus \(E\) is nonempty.
If no pair were distinguished, each polynomial would transform by a scalar under every remaining group, contrary to the discrepancy.
Every pair still distinguished in \(E\) has at least \(sM\) choices.
At most \(s(M-1)\) choices have been used before the last request, leaving at least \(s\) for it.
Every block distinguishes every pair distinguished in \(E\), while congruence modulo \(d(E)\) persists on restriction.
This proves equality of the partitions for every nonempty union, even if some primes go unused.

### A simultaneous difference and its projection

The largest radius \(\rho\) exists because a discrepancy occurs at the radius of a zero or pole and there are only finitely many of them.
On the chosen orbit each residue polynomial \(U_j\) transforms by a scalar, so its order and hence the minimum \(m_U\) are constant there.
The same holds for \(V\), whereas \(o\) varies.
At the selected \(x\) the first possible Taylor coefficient of the rotated numerator is
\[
 [t^{m_U}]U(\xi(x+t))=
 \sum_{j:\,\operatorname{ord}_x U_j=m_U}\xi^j[t^{m_U}]U_j(x+t).
\]
Each character on the right has nonzero coefficient and the characters remain distinct on \(\boldsymbol\mu_{d(H)}\) by the partition equality.
For \(h>1\) such terms the adjacent divisors in Meshulam's theorem on the dual group are \(1,p_0\), with \(p_0\ge Y>N\) the least prime divisor.
The vanishing fraction is at most \((h-1)/p_0\), also for nonsquarefree group orders.
A single character never vanishes.
Thus each order fails to attain its minimum with probability at most \((N-1)/Y\).

Coprimality makes each nonempty subproduct uniform on its group.
The union bound over both polynomials and \(2^s-1\) subproducts costs less than one, without independence between subproducts.
Consequently all nonempty terms in the difference have order \(m_U-m_V\) for the quotient, including simultaneous zeros.
Their signs sum to \(-1\), leaving the nonzero discrepancy at \(x\).
Telescoping each block and commuting the rotations gives a nonzero translated summand with one component from each block.
Its primes are distinct.
If a selected component had trivial \(a\)-th power, its rotation difference would annihilate the lifted order everywhere at this radius.
Hence all selected images are primitive, giving (5) at the \(a\)-th power of the translated point.
Every radius strictly between \(\eta=\rho^a\) and one lifts to a radius strictly between \(\rho\) and one.
The same surjections therefore give invariance there under every selected \(\boldsymbol\mu_p\).

### Noncancellation and the first coefficient

For \(|x|=\eta\), the order of \(G_b\) at \(x\) is the sum of the signed orders of \(G\) over \(y^b=x\).
Indeed each occurrence of \(1-\alpha z\) contributes once at \((1/\alpha)^b\) after powering.
This counts collisions with their signs and introduces no factor of \(b\).
For a proper \(k\mid r\) take one prime \(p\mid r\) missing from \(k\).
For every \(b\mid k\) with \(b>1\), choose \(\tau\in\boldsymbol\mu_p\) with \(\tau^b=\zeta_p\), possible since \(p\nmid b\).
Multiplication by \(\tau\) pairs the fibers over \(x,\zeta_p x\) at radius \(\eta^{1/b}\in(\eta,1)\), preserving the orders by the preceding invariance.
Thus the \(p\)-difference kills each of those sums.
For \(b=1\) the orders are \(o_0\) on this circle, so the order function of the mixed quotient there is exactly
\[
                  \mu_{\rm M}(k)\mathcal D o_0\not\equiv0.
\]
Squarefreeness gives the sign, including \(k=1\).
The missing-prime argument makes no assertion for \(k=r\), which is omitted in (6).

The mixed quotient is rational, nonconstant and one at zero, so its formal logarithm is nonzero.
The multiplier \(\prod_{p\mid r}(1-\zeta_p^j)\) retains precisely the indices coprime to \(r\).
This gives the required least \(g\) for each row.
On each side the powered coefficients are symmetric polynomials over the integers in the bases and hence are integers.
Modulo \(p\), powering the bases once more by \(p\) raises these coefficients to the \(p\)-th power and hence fixes their reductions.
Denominators are units at zero, so pairing \(b\) and \(bp\) with opposite Möbius signs gives \(R_k\equiv1\bmod p\) for each \(p\mid k\).
The coefficients \(j l_j\) of \(zR_k'/R_k\) are then in \(k\mathbb Z\), also for \(k=1\).

Divisibility of \(g l_g\) alone would leave a denominator.
Successive cancellation in the integral series ring gives integer \(v_j\) with \(j l_j=-\sum_{d\mid j}d v_d\).
All divisors of an index coprime to \(r\) remain coprime to \(r\).
Induction gives \(v_j=0\) for these indices below \(g\), so \(l_g=-v_g\in\mathbb Z\).
Now \((g,k)=1\) gives \(|l_g|\ge k\).
This checks the use of [G0909 v4](../../claims/Yin_C_G0909_v4.md#mixed) and its [earlier coefficient argument](../../claims/Yin_C_G0904_v239.md#frobenius).
Neither the earlier largest-modulus argument nor its restriction on quotients of roots enters this proof.

### Boundary estimate and simultaneous use of the rows

Since \(p\) is odd and \(p\nmid g\), one can prescribe \(\zeta_p^g=\exp(2\pi i(p-1)/(2p))\).
The multiplier has the same zero set after this choice, so the leading index persists.
The cosine loss is at most \(\pi^2s/(8Y^2)\le1/4\).
The unreduced products have constant coefficients one and equal degrees by parity of the rotation subsets.
Powering multiplies each measure by \(b\), including repeated factors, and rotations preserve it.
Thus \(M_k=m(N_k)+m(D_k)\le 2^s\sigma(k)\mu\), with
\[
 \log\big(2^s(1+2Y)^s e^{-L}\big)
 \le -7L/8+(\log 6)\sqrt L/8 .
\]
In particular \(M_k<\log 2\) uniformly for large \(L\).
Since \(D_k(0)=1\), exponentiating the formal logarithm and multiplying the difference from one by \(D_k\) preserves the leading coefficient.
Its modulus is at least \(3\cdot 2^s k/4\).

I checked the first bound of [G0917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) with its ordered pair \((F,G)=(D_k,N_k)\) and index \(g\).
The factors \(B_F,B_G\) reflecting the interior zeros have constant boundary moduli \(e^{m(F)},e^{m(G)}\).
In its logarithmic derivative identity the divided coefficient from their derivatives has weights \(1-2j/g\), bounded in modulus by one, so Cauchy–Schwarz and Parseval bound this part by \(e^{M_k}\).
For the outer logarithm the positive-index Taylor coefficients are twice the corresponding Fourier coefficients of the boundary log difference.
The logarithmic coefficients of a circle factor have moduli \(1/j\), giving the radial limit in \(L^2\) even at shared boundary zeros.
The remaining weights \(1-j/g\) give the Fejér mean of \(B_FB_G\), bounded by \(e^{M_k}\) since the kernel is \(g^{-1}|\sum_{j=0}^{g-1}e^{ijt}|^2\) of integral one.
Thus the bound is \(e^{M_k}(1+2\|\log|N_k/D_k|\|_1)\), with no reality or coprimality requirement.

Multiplying \(1-\alpha y\) over \(y^b=e^{it}\) gives \(1-\alpha^b e^{it}\), hence the factor \(b\) in \(bT_b f\).
The differences kill the mean.
Dividing the lower bound on the boundary norm by \(2^s k\) yields \(3/16-1/(2^{s+1}k)\ge1/8\) even at \(s=4,k=1\).
For the upper bound put \(X_b^2=\sum_{(n,r)=1}|\widehat u(bn)|^2\) over signed frequencies.
The normalized differences vanish off these output indices and have multiplier modulus at most one for every row's choice of roots.
Since \(\widehat{T_bu}(n)=\widehat u(bn)\) and \(\gcd(|bn|,r)=b\) on this set, \(\sum_{b\mid r}X_b^2\le\|u\|_2^2\).
For fixed \(j=k/b\), the entries \(X_{k/j}\) on \(j\mid k\) have no repeated input index.
The Euclidean triangle inequality with weights \(1/j\) gives the upper factor \((\sum_{j\mid r}1/j)^2\le e^{2s/Y}\).
This verifies the [operator estimate](../../claims/Yin_C_G0909_v4.md#operators) for the new prime interval.
Probability normalization gives the lower bound in (6) from all \(2^s-1\) proper divisors.
Combining with (4) gives \(N\gg 2^{s/2}\ge 2^{-1/2}\exp((\log 2)\sqrt L/16)\), contradicting the assumed upper bound with exponent \((\log 2)/64\) for large \(L\).

### From integer presentations to every real center

I checked the quantitative length assertion of [v203](../../claims/Yin_C_G0147_v203.md#estimate) for the actual unreduced integral pair \(PC,QD\), allowing the sign.
The maximum of the two log moduli is even and integrable.
Its Poisson extension majorizes both disk logarithms by reflection of interior zeros and the radial \(L^2\) limit at boundary zeros.
The common zero-free denominator in [v199](../../claims/Yin_C_G0147_v199.md#separation) has real coefficients and value \(e^H\) at zero.
This bounds the total squared coefficient mass of the two normalized series by two.
Any nonzero integral combination before division has a first surviving integer coefficient, giving separation \(e^{-H}\) after division.

In v203 the doubled box is covered by \(2^l\) translates, so the product of the \(J\) successive size ratios is below \((3/2)^J\).
Each failure adds a set of mass greater than \(\epsilon\) disjoint from the previous box because \(S+B_b\subseteq T\).
The enlarged box contains this set and the previous ones.
At most \(D=\lceil2/\epsilon\rceil\) enlargements therefore give \(\log|S|\ll\epsilon^{-2}\log(2/\epsilon)\) and \(|T|\le3|S|/2\), unchanged by simultaneous translation.

For the digits of v203 write \(R=M/q\), \(q=e^{-H}/4\).
The second and fourth moment estimates of [v199](../../claims/Yin_C_G0147_v199.md#entropy) give bounds \(4R^2v\) and \(48R^4v^2\) on the rounded second moment, including ties.
Comparison with discrete Gaussian weights at parameters \(R^{-2}\) and \(\log(1+v^{-2})\) gives the asserted entropy bounds, using boundedness of \(\sqrt v\log(1+v^{-2})\) for \(0<v\le2\).
Zero variance gives zero entropy.
Taking \(M=\lceil e^{C_3(1+H)}\rceil\) with \(C_3\) sufficiently large gives \(\tfrac32(\log R+C_1)+1<2\log(2M+1)\).
Off \(T\), \(\epsilon=cR^{-8}\) with small absolute \(c\) limits the cost to \(|S|\) by \(\sum_x v_x\le2|S|\).
Only finitely many rounded coordinates can be nonzero over the finite input set by square summability.
Subadditivity bounds the joint entropy by \(|S|(\tfrac32(\log R+C_1)+1)\), strictly below input entropy.
Thus two distinct inputs have identical rounded outputs and each coefficient of the difference before division by \(q\) has modulus at most \(q<e^{-H}\).
Separation forces the exact relation and neither input difference can vanish alone.
For differences \(X',Y'\) the numerator is \(-Y'\) and denominator \(X'\).
The lengths are bounded by \(2M|S|\le\exp(\exp(C_0(1+H)))\) since \(\log(1/\epsilon)=O(1+H)\).
No second moment conclusion of v203 is needed.

Integrality bounds the support sizes by the lengths.
With \(u=\log|F|\), the maximum identity gives \(2H=\mu+\|u\|_1\) even with common factors.
Taking two logarithms of the comparison with (2) gives \(C_0(1+H)>\tfrac12\log L+\log c_*\).
Since \(|\int u\,d\nu|=|m(P)-m(Q)|\le\mu\), one has \(|w|\le\mu+\|u-w\|_1\) and \(H\le\mu+\|u-w\|_1\).
Thus
\[
 \|u-w\|_1>\frac{\log L}{2C_0}+\frac{\log c_*}{C_0}-1-\mu .
\]
In particular \(c=1/(4C_0)\) works after decreasing \(\mu_0\) sufficiently.

### Powers, the reciprocal comparison and the sampled height

After discarding a monomial the product formula bounds both extreme coefficients by \(e^{m(P)}<2\).
They have modulus one, so the sign normalization is available and positive measure forces a nontorsion root.
Such sign and monomial changes preserve all circle moduli and all sampled moduli.
The polynomials formed from the complete powered lists have integer coefficients and measures \(b\,m(P)\) and \(d\,m(P)\) even when some powers coincide within or across the lists.
For \(b\ne d\) their signed mean is nonzero, impossible for a solely cyclotomic quotient normalized at zero.
This verifies the hypothesis of (1) with \((b+d)m(P)\) as the small parameter, without a uniform replacement by \(m(P)\) for varying indices.

For the comparison in lines 216–222, a monic polynomial of degree \(2a'\) in the constant-one normalization has \(P^*=P\) under reciprocity.
The square list is still inversion invariant with product one and real coefficients, so \(P_{[2]}^*=P_{[2]}\) in the same degree.
After multiplication by \(e^{-ia't}\) both values are real.
Hence \(|P^2+P_{[2]}^2|=|P|^2+|P_{[2]}|^2\), giving the lower comparison in [v200](../../claims/Yin_C_G0147_v200.md#window) directly, even with common zeros.
This part of that proof needs no irreducibility.
The height identity with \((b,d)=(1,2)\) and \(w=0\) gives the claimed growth since \(\log\log(1/(3m(P)))\sim\log\log(1/m(P))\) as \(m(P)\downarrow0\).

The sign convention matters if the doubling assertion is quoted separately.
The [reciprocal unit model](../../claims/Yin_C_G0870_v1.md#statement), equation (5), uses the plus sign, whereas [a broader convention](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) allows \(P^*=-P\).
In the latter case the first value after phase removal is purely imaginary.
For example \(P=z^2-1\) has \(P_{[2]}=(z-1)^2\) and \(P^2+P_{[2]}^2=2(z-1)^2(z^2+1)\).
The doubling integral is zero while \(h(P,P_{[2]})-\tfrac12\log 2=\tfrac12\int\log(1+|\cos t|)\,d\nu>0\).
This example has zero measure and only tests the phase argument.
I certify the comparison for the normalized monic reciprocal case only.

For the last assertion take the original integer input without torsion roots and \(n\ge d=\deg P\) a power of two.
The grid consists of all \(n\) primitive \(2n\)-th roots.
Every sample is a nonzero algebraic integer and all embeddings are counted, including repetitions of a value in a smaller field.
Thus \(h_n(P,1)=h_{\rm W}(P(\zeta))\) by [v21](../../claims/Yin_C_G0147_v21.md#spectrum), with no finite-place contribution.
Small positive measure rules out a monomial, as required by that statement.
The nonzero integer resultant gives \(V_n(P)=n^{-1}\log|\operatorname{Norm}P(\zeta)|\ge0\), and each factor satisfies \(|1+\alpha^n|\le2\max(1,|\alpha|)^n\), giving \(V_n(P)\le m(P)+(d/n)\log 2\).

I checked the one-sided error in [v202](../../claims/Yin_C_G0147_v202.md#interpolation) for this same grid.
With mesh \(b=2\pi/n\), the near error \(\log(1+\pi b/\Delta)\) for angular distance \(\Delta\le2b\) integrates to \(O(b)\).
Farther away the cell stays at distance at least \(\Delta/2\) in angle, so the second derivative bound gives error \(O(b^2/\Delta^2)\), again integrating to \(O(b)\).
Both bounds are uniform in the root radius by \(|e^{it}-\alpha|\ge\Delta/\pi\), with a zero root contributing zero.
Summing the positive interpolation excess and reversing its sign by the mean difference gives
\[
 h_n(P,1)\ge h(P,1)-m(P)+V_n(P)-O(d/n)
\]
by convexity of the maximum with zero.
Now \(h(P,1)=(m(P)+\|\log|P|\|_1)/2\), and (1) at \(w=0\) gives the asserted lower bound simultaneously for every such \(n\).
The signed mean estimate gives no uniform upper bound for the positive part.

### Sources and limits of the review

I checked the retained statements of Kedlaya (Ked07, Theorem 4, p. 3), Bownik and Speegle (BS13, Theorem 2.1, p. 556, attributed there to Nazarov), and Meshulam (Mes06, arXiv v1, pp. 1–2, Theorem 1.2).
I accept them at statement and applicability depth without auditing their original proofs.
The absolute constants suffice without a numerical threshold.
For Kronecker I checked the proof in MV226, version 1.0 at `25cfec7`, Section 3.
Repeated squaring stays in a finite monic coefficient box and a repeated multiset makes every nonzero root torsion.
No assertion about a powered minimal polynomial is used.

For the classical steps named without detailed locators in v204, I checked Conrad's Theorem 2.1 on p. 2 of Con26d and Bell's Lemma 1 on p. 3, Theorem 7 and the subsequent irreducibility and degree statements on pp. 6–7 of Bel17.
Reversing the normalized factors meets the monic hypothesis, and Bell's inversion holds as a rational identity after the constant signs are adjusted.
I also checked the centered Jensen formula in Hay59, printed p. 4, (1.2), and the measure and absolute height conventions in Smy08, pp. 322–323, (1)–(5).
I accept these classical inputs at the stated scope.
The cited Claim and source records together with these locators leave no unresolved substantive source input for the deductions reviewed here.

After my initial assessment I compared the applicable findings and bindings in [R1162](Yin_R_G1162_v1.md#finding) and [R1171](Yin_R_G1171_v1.md#finding) for the coefficient and operator arguments.
I checked [R1473](Yin_R_G1473_v1.md#finding) and [R1480](Yin_R_G1480_v1.md#finding) for separation and length, [R1474](Yin_R_G1474_v1.md#finding) for the phase comparison, and [R1478](Yin_R_G1478_v1.md#finding) and [R1273](Yin_R_G1273_v1.md#finding) for sampling and heights.
The arclength restriction in R1480 is explicit in the present v203 and v204.
The present finding rests on the arguments and applications checked above and extends no earlier verdict to the new rotation or noncancellation step.
I found no circular use of the target and made no assessment of unrelated conclusions in those materials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Separation and support](../../claims/Yin_C_G0147_v204.md#separation) | Entire statement (1)–(2), finite nontorsion divisor, original measures, arbitrary signed corrections, centers and complex presentations. |
| [Finding](#finding) | [Substitutions](../../claims/Yin_C_G0147_v204.md#periods) | Integral normalization, maximal common power, interior discrepancies, operators and (3). |
| [Finding](#finding) | [Prime blocks](../../claims/Yin_C_G0147_v204.md#blocks) | Sublevel probabilities, (4), deletion budget, allocation and all restricted partitions. |
| [Finding](#finding) | [Interior rotations](../../claims/Yin_C_G0147_v204.md#rotations) | Residue orders, character sums, simultaneous subproducts, telescoping, (5) and invariance at larger interior radii. |
| [Finding](#finding) | [Proper divisors](../../claims/Yin_C_G0147_v204.md#powers) | Signed fiber sums, survival of the first power, primitive multipliers, congruences, integrality and divisibility. |
| [Finding](#finding) | [Frequency estimates](../../claims/Yin_C_G0147_v204.md#rows) | New rotations, measure and coefficient constants, row norms, joint bound (6) and strict contradiction for (2). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0147_v204.md#consequences) | Proof of (1), normalization of general inputs, full powers, exact reciprocal comparison, dyadic heights and signed norm bounds. |
| [Finding](#finding) | [Coefficient argument](../../claims/Yin_C_G0909_v4.md#mixed) | Transfer of the congruence, rotation and boundary calculation after replacing the existence argument. |
| [Finding](#finding) | [Earlier divisibility argument](../../claims/Yin_C_G0904_v239.md#frobenius) | Congruence and integral first coprime coefficient only, excluding the earlier existence and degree bounds. |
| [Finding](#finding) | [Joint bound](../../claims/Yin_C_G0909_v4.md#operators) | Disjoint inputs and row-dependent rotations for the new squarefree product and proper divisor set. |
| [Finding](#finding) | [First unequal coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Proof and use of the first inequality in (1) for the unreduced complex equal-degree pair. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) for the unreduced integral pair. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Real coefficient mass and first integer coefficient separation used by v203. |
| [Finding](#finding) | [Digit moments](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison and second and fourth moment bounds. |
| [Finding](#finding) | [Quantitative length](../../claims/Yin_C_G0147_v203.md#estimate) | Integer presentation and absolute double exponential length under normalized arclength. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_G0147_v203.md#shifts) | Box size, exceptional set and mass bound in (2). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Entropy bounds, simultaneous rounding, exact collision and length scale. |
| [Finding](#finding) | [Doubling](../../claims/Yin_C_G0147_v200.md#window) | Pointwise phase comparison and lower integral inequality only, verified here for exact reciprocity. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0147_v202.md#grid) | Lower sampling comparison with second polynomial one, single-polynomial upper estimate and resultant sign. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | Uniform integrated positive error per root and passage to the maximum. |
| [Finding](#finding) | [Primitive orbit](../../claims/Yin_C_G0147_v21.md#spectrum) | First identity in (1) for integral values, including repeated embeddings. |
| [Finding](#finding) | [Orbit means](../../claims/Yin_C_G0147_v17.md#orbit) | Definitions of the signed and positive means and full-degree normalization only. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one on the interval from Y to twice Y. |
| [Finding](#finding) | [Kronecker source](../literature/MV226/Yin_U001.md#mv226-u001) | Edition and scope of Section 3 for inverse roots and normalization. |
| [Finding](#finding) | [Kronecker argument](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Closed disk criterion for a monic polynomial with nonzero constant term. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 for normalized complex exponential sums with purely imaginary exponents. |
| [Finding](#finding) | [Meshulam](../literature/Mes06/Yin_U001.md#mes06-u001) | Theorem 1.2 on the dual group below the least prime divisor, including prime powers. |
| [Finding](#finding) | [Gauss](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1 applied to monic reversals. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Factorization, inversion and primitive-root degree for complete torsion factors and the dyadic grid. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula with boundary zeros after removing monomials. |
| [Finding](#finding) | [Measures and heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure versus field-degree-normalized absolute height. |
