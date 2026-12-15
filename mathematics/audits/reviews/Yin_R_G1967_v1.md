---
author: Yin
---

# Divisibility of powered and rotated traces in C147 v218

<a id="finding"></a>
## Independent finding on the whole proof

At 2026-12-15T20:20 UTC I found [the theorem](../../claims/Yin_C_G0147_v218.md#statement), the additional bounds and comparisons through (30), and the stated limits supported.
The equality of the three lattices uses \(\max_I ar\le d/10\).
The size condition for the second inequality of (3) is \(B(S)\le d/10\).
The bounded tests characterize attainment, and the growing test is equivalent to the gap with a vacuous implication from a gap.
The argument supplies neither a uniform gap nor positive measures tending to zero.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, author defense or development summary.
I verified SHA-256 `DA623590216A15D2BE3569E86D4CC51E8F503CEB687E3DEBF0ADD57BDBFF6CDE` before reading the 52,805-byte working file, prior to any decision append.
I read the assignment, current rules, contracts and allocation, then the candidate, the necessary mathematical passages and the relevant source evidence.
The allocation and the candidate identify prior inputs and cite reviews.
I received no prior verdict on v218 and formed my first findings before consulting the earlier review findings.
I then compared the selected dependencies, their review bindings and their limits with the present proofs and checked the two original source statements specified below.
I found no local `mathematics/erratum.md` or relevant pending source objection.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### Rows, observations and signs

Irreducibility and positive measure exclude torsion roots and hence the two fixed points of inversion.
Monicity and reciprocity give constant term one, and inversion pairs the roots, so the degree is even.
For general \(Q\), triangularization of the tensor matrices gives the full power sums with multiplicities, even for zero eigenvalues when their zeroth powers are one.
The product of their characteristic polynomials times \(z-1\) gives a monic integral recurrence of order \(dR(I)+1\).
Thus the initial list runs from zero through \(dR(I)\), with the zeroth row identically zero.
This accounts for the constant removed from every column.
The indexed \((1,1)\) entries recover \(T_1,\ldots,T_d\) by addition of \(d\).
Newton's triangular identities then recover every coefficient and test each division in the integers.
For reciprocal inputs this includes all \(d/2\) independent coordinates of C910 v16.
No such recovery is inferred from the span, a reduced rank or the index.

In any common field the height of \(\zeta\alpha^a\) is \(a\mu/d\), since each embedding of the root field occurs equally often and finite places cost zero.
Equality of two bases forces equal exponents by positivity.
Their root quotient would then be torsion, so the degree hypothesis forces equal roots and hence equal rotations and orders.
The base one is separate.
The Vandermonde matrix on all \(dR(I)+1\) bases is invertible.
In particular no nonzero vector kills the centered rows, and distinct active terms cannot cancel a pole even with opposite signs.
For a term \(v/(1-\lambda z)\) the normalized residue is \(-v\).
Only the term at one can be absent through \(C_w=0\).
The total absolute weight is \(V+|C_w|\le2V\), and each block adds exactly \(a\varphi(r)\mu\) to the positive logarithms.
The product denominator is integral with constant one, so multiplication into the integral Taylor series gives an integral numerator.
The function is nonzero, vanishes at zero and infinity, and has \(D=dR(S)+\mathbf1_{C_w\ne0}\) simple poles.

For the first surviving coefficient of order \(j\ge1\), C345 v624 (3) applies to these nonzero signed weights.
The preceding vanishing moments give the required orthogonality in its exterior-power argument.
Every product of \(j\) distinct entries has modulus at most \(e^{G_w}\), proving \(1\le 2Ve^{G_w}\).
This gives the strict large-support bound on \(EVG\) when \(B(S)>d/10\), since \(E\ge1\) and \(G\ge\mu B(S)\).

### Controls and the two exponents

I obtained \(-1,3/32,-1,3,-1\) at the five trace-polynomial test points and \(5^{10}L(6/5)=6762031\).
Together with \(L(1)=-1\) these give eight circle roots and the remaining inverse pair, with \(0<m(L)<1/5\).
Substitution by a power preserves this total logarithm, and the padding has even multiplicity and zero measure.
Newton recursion through 17 gives \(s_1=-1,\ s_2=1,\ s_{13}=12,\ s_{17}=16\).
For \(q=13,17\), the eleven indices \(q+i\Delta\) in (8) avoid each prime of \(M\), including \(q\) when present because \(1\le i<q\).
The order-eleven annihilator in the progression has constant \(-1\), so the generated ideal contains the initial difference \(q\) in each case.
Their gcd is one.

At fixed active \(a\) the positive-index Vandermonde matrix differs from the ordinary one by invertible column scaling.
For the largest \(a_0\) surviving at the earliest index \(b\), that index is also its own first nonzero index.
This proves \(A=a_0b\le B(S)\) and the triangle inequality gives \(|u_{a_0}(b)|\le V/d\).
When \(10A\le d\), the difference at \(bk,b\) keeps the same Ramanujan factors since \(k\) is prime to every order, including those of the corrections, and also to \(A\).
The padding drops out, and \(A\mid abk\) is equivalent to \(a_0\mid a\).
Only \(a_0\) survives by maximality.
Equation (8) therefore gives \(hA u_{a_0}(b)\in\mathbb Z\setminus\{0\}\) for any \(h\) in (10).
In particular \(e(w)\) works by subtracting the centered constant of \(R_A\).
It is the order of the character induced by \(w\) on \(\Lambda^+/\Lambda_P\), hence divides \(E\).
This gives \(e(w)VB(S)\ge d\) in the stated range and \(EVG\ge d\mu\) when \(B(I)\le d/10\).
If \(d<10\) the latter range is empty and the empty control sum causes no problem.

For (13), the integral Euler recursion applies to the reversed monic polynomial even with zero roots.
The negative logarithmic derivative with the factor \(z\) gives the positive divisor sum in (12).
For \(b\mid n\), \(T_{ab}(Q_{[n/b]})=T_{an}(Q)\), and \(d\sum_bY_{b,1}\) gives the zeroth row.
This proves containment in \(\mathcal U_I\) in every degree.

In the reverse direction each required \(j\le\max_I ar\) has an available control under (4).
Coprimality to \(j\) keeps the divisibility \(j\mid ab\) unchanged at \(bk\).
For \(b'\mid b\), the contribution of the Euler index \(h\) and Ramanujan divisor \(b'\) has factor \(b'jh\mu_{\rm M}(r/b')\) when \(b'\mid r\) and \(jh\mid ab\).
Writing \(g=\gcd(jh,b/b')\) replaces the second test by \(jh/g\mid ab'\) and leaves exactly the multiplier \(g\) in (14).
A nonzero row on the right has second index at most \(\max_I ar\).
All terms with \(b'<b\) are covered regardless of that index.
For \(b'=b\) the \(h>1\) terms have larger second index.
The remaining coefficient is \(s_k-s_1\), so (8) extracts the actual integral generator from centered differences.
This proves (4), including generation within the reciprocal small-measure class.

The selected triangular rows test \(r\mid r'\) and \(a\mid a'\) because \(\gcd(a r_a,r)=r_a\).
Dividing by \(a r r_a\) gives a unimodular basis with diagonal one, including tied products.
For a nonzero row \(Y_{b,j}\), \(g=\gcd(j,b)\) gives \(i=j/g\) prime to \(b/g\), so \(b_i\mid g\).
Divisor closure supplies \((i,b)\), and \(Y_{b,j}=(g/b_i)Y_{b,i b_i}\).
This proves the quotient assertion, with only a surjection in general.
Its index and exponent concern the ambient quotient, separate from \(J,E\).

Since \(\Lambda^+\subseteq\mathcal U_I\), restriction of characters gives \(e(w)\mid e_{\rm all}(w)\), with equality under (4).
Integrality in every degree forces integrality on \(\mathcal U_I\) by the same control induction in one sufficiently large even degree.
Conversely (13) suffices in every degree.
Using \(L(z^A)\) in degree \(10A\) therefore gives the unrestricted bound for \(e_{\rm all}(w)\) because \(V/d\) still measures the original weights.
It gives no unrestricted conclusion of this size for \(e(w)\).

### Index and finite calculations

The coordinate images in \(\mathbb Q/\mathbb Z\) identify the dual classes with the characters of the finite ambient quotient by \(\Lambda_P\).
Cyclic decomposition gives exactly its order, at least \(J\).
Two distinct representatives in one half-open box differ strictly by less than \(U/(ds\varphi(r))\) in each coordinate, including when a coordinate has one interval.
This gives the strict bound in (5).
The quotient of the two images modulo \(p\) is an elementary abelian quotient of \(\Lambda^+/\Lambda_P\), giving both divisibilities in (15) by coprimality across primes.
Away from primes dividing \(\prod_I ar\) the triangular determinant is a unit under (4).
Full rank for \(P\) there makes multiplication by \(p\) surjective on the ambient quotient, which proves the other direction of the test for \(p\mid J\).

Over a splitting field, group the reduced bases with their multiplicities before centering.
The base one contributes zero after centering, and adjoining it to the other distinct bases gives an invertible Vandermonde matrix even with a zero base.
This recovers precisely the multiplicity-row span for each input, also at bad primes.
Extension of scalars preserves the ranks, and these ranks need not detect higher powers.
The adjugate bounds dual denominators by a nonzero minor.
The local factors of \(\varphi(r)^2/r\) fall below one only at \(2^1\), giving (16) and finiteness for the stated discrete bounds.

### The quantitative bound with unbounded rotations

Jensen applies to \(D_1(0)=1\) including boundary zeros.
The v201 transform estimate splits the direct and reflected kernels into at most eight positive pieces plus a constant.
Each piece of mass \(b\) has square-root mean at most \(\sqrt{2b}\) by the positive real part and the mean value property.
With total variation at most \(2V\) this gives exactly the second term of (17) on the admissible inner circles.
On compact arcs away from boundary poles the positive logarithms converge uniformly.
Nonnegativity and exhaustion give the same upper bound on the boundary, where the finitely many logarithmic singularities are integrable.

The v203 length estimate uses normalized arclength and two nonzero integer polynomials.
Its separation at the first nonzero coefficient is \(e^{-H}\).
The shift argument gives \(\log |S_{\rm shifts}|\ll\epsilon^{-2}\log(2/\epsilon)\) with \(\log(1/\epsilon)=O(1+H)\).
The simultaneous rounding has a strict entropy deficit, since the low-mass contribution is at most the shift count and the exceptional set has at most \(3/2\) times that count.
Thus the double exponential in (18) is uniform in the degree, allowing common factors.
In the cross product the intervals for different connected components have disjoint support.
A nonempty component contains terms from both entries and yields the same quotient after translation.
At most \(2K\) terms give span at most \((2K-1)D\), preserving integer coefficients and the length bound separately.
Coprimality forces divisibility by \(D_1\) in the denominator.
Reversal therefore gives (19) at every active base.

For each nonzero integer polynomial \(Y\) in (20) the effective support in C345 v186 is at most its number of terms, at most \(K\).
Hence its width times the height of any nontorsion unit zero is at least \(c_{\rm w}/K^2\).
The degree cap gives (20), hence (21) with the actual height \(a\mu/d\).
The width bound uses the degree of the zero itself, so no degree-preservation assumption on the rotated or intermediate unit has been inserted.

When \(q=p^{t-1}>1\), every lift of \(\eta\) has prime-to-\(p\) order \(u\) and \(p\)-part \(p^t\).
The polynomial of degree below \(q\) in the proof of (22) therefore vanishes identically.
For \(q=p^t>1\) with \(p>K\), dividing the primitive lifts by the chosen \(u\)-th root reduces them to all primitive \(q\)-th roots.
A nonzero multiple of \(\Phi_q\) of degree below \(q\) would contain \(p\) disjoint copies of a nonempty support of width below \(q/p\).
There are at most \(K\) occupied residue classes of exponents of \(Z\), so this is impossible.
In either case every nonzero \(Y_j\) works for all the required \(\alpha,\eta\) at once.
For \(q=1\) this is already (19).

For \(m=aq\), \(v=v_p(m)\), the threshold \(T\) is at least four.
If \(p^v>T\), minimality of \(i\) gives \(p^{i-1}\le T<p^i\) and \(i\le v\).
The unit \(x=\eta\alpha^{m/p^i}\) has \((D/q)h_{\rm abs}(x)=Da\mu/(dp^i)<c_0/(4K^3)\).
This excludes a zero of \(Y\) even from extra factors.
At the other end the \(d\) points \(\eta\beta^m\) are distinct by the hypothesis on \(P\).
Monic division over \(\mathcal O_{\mathbb Q(\eta)}\) thus gives the entire twisted factor of \(Y\).
The successive coefficient precisions are \(v-i+1,\ldots,v\).
Twisting both polynomials by the same \(\eta\) after the congruence multiplies coefficients by units, so \(Y(x)\) belongs to \(p^{v-i+1}\) times the integer ring even when \(p\) divides the order of \(\eta\).

For the nonzero norm in the compositum, division of logarithms by the field degree leaves the lower bound \((v-i+1)\log p\).
The upper bound is \(\log K+(2KD/q)h_{\rm abs}(x)<\log K+1\).
Multiplying by the preceding power yields \(p^v\le\mathrm e KT\), also valid below the threshold.
At most one factor \(p\le K\) has been omitted from the \(p\)-part of \(ar\), giving exactly the \(K^5\) bound in (23).

At least half the total \(\varphi(r)\)-weight lies at \(a\le2B(S)/R\), so every prime power needed for those pairs is bounded by \(J_0\).
Thus \(ar\mid J_0!\) there.
At most \((J_0!)^2\) pairs each supply at most \(J_0!\) rotations, and the least active \(a\) lies in this part.
Substituting \(R\le2(J_0!)^3\) and \(D\le2dR\) into (21) proves (24).
This count uses actual poles, independently of the size and signs of the rational weights.
With \(H_*=1+G_w+\log(1+V)\), (17) gives \(1+H=O(H_*)\).
Both \(K,J_0\) and then \(J_0\log J_0\) are bounded by double exponentials in an absolute multiple of \(H_*\).
Taking one logarithm in (24) therefore gives exactly the triple exponential in (6).

### Records and growth

The degree minima include constants and all integer competitors.
The bound at \(M\le2\) gives finitely many possibilities per degree.
At a strict decrease with \(0<\mu\le1/5\), content or leading modulus above one would cost at least \(\log 2\).
Removing a zero root or selecting a proper positive-measure factor would contradict minimality.
The root product also forces a unit constant term.
Smyth applies since \(e^{1/5}<5/4<\theta_0\).
If \(L'=\mathbb Q(\alpha^n)\) were a proper subfield of \(K'=\mathbb Q(\alpha)\), all extensions of an embedding of \(L'\) would have the same modulus on \(\alpha\).
Thus for \(\gamma=N_{K'/L'}\alpha\) we get \(\mu=[L':\mathbb Q(\gamma)]m(\gamma)\), contradicting strict decrease by a lower-degree competitor.
Failure of a gap supplies infinitely many strict decreases to zero in precisely this domain.

For the bounded assertion v217 (10) applies with \(D_0=1,\ H_0=2K\) after omitting a zero correction.
All moments including the zeroth are integral, and the active bases alone cost \(G_w\le G\).
For a visible rotated base with power \(\gamma=(\zeta\alpha^a)^l\) in the finite set, \(\gamma^r=\alpha^{alr}\) still has degree \(d\).
Hence the maximum degree in that fixed set bounds \(d\) regardless of \(a,l,r\).
Finiteness of the records is equivalent to attainment, since the degree-ten example already lies below the cutoff and all later strict decreases contribute records.
With finitely many records the index condition is vacuous for \(K\) at least all their degrees.
Conversely (5) covers \(d>K\), and the ordinary trace covers \(d\le K\).
These are the only uses of v217's conclusions.
In particular no quantitative bound from its finite lists enters (6).

The first bounded assertion fails exactly when for every integer \(K\ge1\) some record of degree above \(K\) defeats every eligible \(I,w\) by \(V>K\).
The second fails exactly when for every such \(K\) some record of degree above \(K\) satisfies the weak reverse index inequality for every eligible \(I\).
The record may vary with \(K\).
Failure at one index test need not exclude small vectors, and nonattainment permits a positive infimum.

Three increasing logarithms with the stated additions of \(\mathrm e\) convert (6) to (25) since \(H_*\ge1\).
For bounded \(G\) this gives the displayed growth of \(1+V\).
As \(\mu\downarrow0\), \(L_3(\mu)\sim\log\log\log(1/\mu)\) diverges.
The ordinary trace ensures the set of choices is nonempty at every index.
A zero lower limit of the infimal ratios gives a subsequence and simultaneous choices with ratio tending to zero by approximating the infima.
Its exclusion means a positive lower bound on a tail for all choices.
Thus the negation of the universal subsequence assertion requires an actual shrinking sequence, while (25) rules out (26) along any such subsequence.
The index version is sufficient by (5) on that same subsequence.

Voutier's strict bound applies to each original nonzero nontorsion root of degree \(d\ge2\) with \(d h_{\rm abs}=\mu\).
For \(G\le\log(3d)\) it gives \(B(I)<\tfrac12\log^4(3d)\), so (16) gives both size conditions uniformly for large \(d\).
It also bounds \(\exp L_3(\mu)\) by \(O(1+\log\log\log(3d))\) as \(d\to\infty\).
Hence \(L_3=o(\log(3d))\), and \(d/(\log^3(3d)L_3\exp L_3)\to\infty\).
Substitution in \(e(w)\ge d\mu/(VG)\) proves both divergence statements with their indicated hypotheses.
These are necessary costs and supply no existence assertion.

### Examples and the uniform denominator in (28)

For \(B_0<4\) the ordinary weight suffices.
Otherwise the largest allowed dyadic \(a\) lies in \(((B_0-1)/3,2(B_0-1)/3]\).
The coefficient congruence for the \(n\)-th companion power gives divisibility by \(a\), and the zeroth difference is zero.
When \(a=2\) the pair \((1,1)\) carries the negative weight and occurs only once.
Thus \(B(I)\le B_0\) and \(2d/a<6d/(B_0-1)\le8d/B_0\).
The matching lower bound \(d/B_0\) uses (3) for \(e(w)=1\) in its size range, or the all-degree exponent outside it for universally integral weights.
At \(B_0=1/\mu\) the resulting scale \(d\mu\) diverges for growing record degrees and is sublinear exactly when the measures tend to zero.

For \(L\) I checked the stated polynomial against the irreducible Salem factor in the retained verification of \(q_{6,5}\).
Transitivity and uniqueness of the exterior root preclude every power collision.
The differences \(-11,-9\) generate \(\mathbb Z\), giving equality for weight one.
For \(L(z^k)\) the two differences at \(k,2k\) are multiplied by \(k\), and every centered trace is divisible by \(k\).
The padded \(R_1\) gives the original gcd one.
The bounded variation example loses degree under powering and is excluded from the records by \(L\) itself.

For \(P_N\) the shift by one is Eisenstein at two.
The unique minimum-modulus root follows from the strict product comparison in v179 and \(\gcd(N-1,N+1)=1\), giving all power degrees by reciprocity and transitivity.
The damped logarithms there have an integrable lower bound for each \(N\).
The uniform \(O((Nl)^{-1/2})\) oscillatory estimate gives a summable \(O(l^{-3/2})\) majorant after scaling by \(N^{3/2}\).
Thus \(m(P_N)\to\log 2\) without needing the side of approach.
For fixed \(T>0\) this bounds \(B(I)\) uniformly, leaving finitely many \(I\) by (16), possibly none.
The record exclusion and the upper example for \(T>\log 2\) follow.

For each such fixed \(I\), the vanishing trace prefix gives \(X_{P_N}(1)=0\) eventually and hence (29).
An even representative \(\nu_0\) permits the stated choice of \(b>0\) without division by two modulo \(M\).
Then \(m_k\equiv t\), also for \(t=0\) and \(M=1\).
For fixed \(k>b\) the representation of \(am_k\) by \(N-1,N+1\) has coefficients \(a(k-b),ab\).
When both are below \(N-1\), every nontrivial shift by a multiple of \((N+1,-(N-1))\) makes one negative.
The formal logarithm therefore selects precisely \(j=ab\), giving the factor \(am_k/(ab)=m_k/b\) in (30).

The term with \(ab\) singular factors gives the unique highest polynomial degree \(ab-1\) after taking out \(2^{ak}\), with positive leading coefficient.
The largest active exponential in any proposed relation dominates on every progression tail.
Hence two disjoint square bases can be fixed before taking \(N\) large, so only finitely many trace identities have to hold simultaneously.
Multiplying by the inverse matrices shows that each \(D_i\prod_{k\in K_i}m_k\) clears the denominators of the same vector.
Their gcd divides the claimed constant because \(\gcd(m_k,m_j)\mid2b|j-k|\) across the disjoint sets.
For each prime, summing the pairwise minima over the side of larger total valuation covers each valuation on the smaller side.
The two inverse denominators are covered by \(D_1D_2\).

There are finitely many residues and classes of \(N\).
Ramanujan orthogonality leaves exactly \(M\varphi(r)\) when the orders agree by pairing inverse roots, recovering the weights with fixed further denominators.
Taking common multiples and a common degree threshold over the finite choices gives \(D_T\) uniformly.
The dual class count is then at most \(D_T^s\), and a nonzero coordinate has modulus at least \(1/D_T\).
This proves all of (28) for arbitrary signs without extending the obstruction to shrinking measures.

### Source completeness and prior coverage

I found the source evidence adequate for these uses.
I inspected the local editions of Mazur and Petrenko, Theorem 1.1(ii), printed p. 184, and Voutier, pp. 1, 3–4, especially Corollary 2, at statement and applicability depth.
The matrix statement concerns the full characteristic polynomial of an integral matrix at consecutive prime powers and includes two.
The Voutier bound is for the total logarithm.
I used the remaining identified sources through the recorded inspections below, without a new audit of external proofs or a rerun of the Salem enumeration.
The retained verifier checks the actual irreducible factor, which matters because the source convention for a Salem polynomial allows cyclotomic factors.
R513 and R515 are self-reviews.
I also checked the exact factor interface against R523 and the norm calculation directly.
The Newton and Vandermonde formulas match Mas12, Problem 7(a), p. 2, and Kra99, (2.1), p. 5.
For the Euler and Ramanujan formulas I compared the local derivations with the recorded checks of [BGW21 v4, §2, pp. 7–8](https://arxiv.org/pdf/2007.04031v4#page=7) and [TH11 v1, §2.3, (9)–(12)](https://arxiv.org/pdf/1009.5281v1#page=3).
In particular the divisor transform uses the sign of \(-zD'/D\) for the reversed polynomial \(D\).
No catalogue completeness, priority assertion or unverified existence assertion enters this finding.

The mathematical prefixes of C910 v16, C933 v35, C934 v13 and v17 and C147 v207 reproduce their respective review digests.
For C147 v217 I reproduced the R1962 digest by omitting the repeated simple-pole qualification in the introduction.
For v203 I reproduced the R1480 digest by restoring the earlier probability-measure wording in memory.
Its review explicitly requires the normalized arclength now given in both v203 and v218.
Removing the added BR10 and MP10 attribution sentences in memory reproduced the respective R1477 and R1486 digests for v201 and v206.
The current full v199 matches the digest recorded in R1938.
Its pre-assessment text differs from the R1473 candidate, so I checked the present separation and digit estimates directly.
For C917 v80 I checked the actual Vandermonde identity and its attribution independently of later citation edits elsewhere in that file.
I used the earlier findings only for matching mathematical passages.
In particular the earlier backward evaluations do not cover the new rotation step or the weighted count, both checked above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0147_v218.md#statement) | All hypotheses, assertions 1–4, strict inequalities, constants and accompanying comparisons. |
| [Finding](#finding) | [Definitions](../../claims/Yin_C_G0147_v218.md#lattices) | Equations (1)–(2), centering, arbitrary monic inputs, the padded controls, quotient, dual, support and both costs. |
| [Finding](#finding) | [Rows and poles](../../claims/Yin_C_G0147_v218.md#proof) | Tensor matrices, recurrence including zero bases, coefficient recovery, heights, rank, (7), residues and first inequality of (3). |
| [Finding](#finding) | [Trace gcd](../../claims/Yin_C_G0147_v218.md#progressions) | Both prime choices, exclusion of all factors of the modulus and the finite witnesses to (8). |
| [Finding](#finding) | [Control exponent](../../claims/Yin_C_G0147_v218.md#exponent) | First nonvanishing index, largest surviving power, (9)–(10), rational corrections on complete torsion orbits and the second inequality of (3). |
| [Finding](#finding) | [Universal lattice](../../claims/Yin_C_G0147_v218.md#universal) | Equations (11)–(14), both inclusions, divisibility in the double induction and the reciprocal controls in (4). |
| [Finding](#finding) | [Ambient quotient](../../claims/Yin_C_G0147_v218.md#divisors) | Triangular generators, exact divisor-closed case, orders of both characters and the unrestricted all-degree comparison. |
| [Finding](#finding) | [Dual classes](../../claims/Yin_C_G0147_v218.md#index) | Box argument (5), both statements in (15), good and bad primes, multiplicity rows, finite tests and (16). |
| [Finding](#finding) | [Short denominator](../../claims/Yin_C_G0147_v218.md#height) | Boundary passage, normalized height (17), length (18), restriction and reversal (19), width (20) and height (21). |
| [Finding](#finding) | [Rotation orders](../../claims/Yin_C_G0147_v218.md#rotations) | Every case of (22), one simultaneous polynomial, actual degrees, twisting, precision, norm and (23). |
| [Finding](#finding) | [Growth estimate](../../claims/Yin_C_G0147_v218.md#count) | Weighted count with signed residues, least exponent, (24), factorial and the three exponentials in (6). |
| [Finding](#finding) | [Bounded tests](../../claims/Yin_C_G0147_v218.md#records) | Complete record domain, both equivalences, both negations and precise dependence on v217. |
| [Finding](#finding) | [Shrinking sequences](../../claims/Yin_C_G0147_v218.md#growing) | Equations (25)–(26), subsequence quantifiers, exact negation, Voutier comparison, uniform size ranges and exponent divergence. |
| [Finding](#finding) | [Dyadic choices](../../claims/Yin_C_G0147_v218.md#scales) | All real budgets in (27), duplicate pair at two, both lower bounds and the limits at bounded expansion. |
| [Finding](#finding) | [Equality and degree loss](../../claims/Yin_C_G0147_v218.md#dilations) | Irreducible control, gcd, all powers, dilations, exact lattice and exclusion from records. |
| [Finding](#finding) | [Fixed positive limit](../../claims/Yin_C_G0147_v218.md#family) | Equations (28)–(30), uniform finite choices, integral recovery and separate index and variation conclusions. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0147_v218.md#origin) | Method, attribution and evidence boundaries, arithmetic observation and unresolved unrestricted alternatives. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Rank comparison and R1668. |
| [Finding](#finding) | [Reciprocal domain](../../claims/Yin_C_G0910_v16.md#statement) | Degree, power preservation and coefficient setting of the comparison. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal perturbation space. |
| [Finding](#finding) | [Trace rank](../../claims/Yin_C_G0910_v16.md#rank) | Exact prefix recovery at half the degree and the distinction from separate integrality. |
| [Finding](#finding) | [C934 v13 selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Degree-ten argument and R1951 only. |
| [Finding](#finding) | [Control measure](../../claims/Yin_C_G0934_v13.md#calibration) | Trace polynomial, five signs, degree exhaustion, real root bounds and the cutoff. |
| [Finding](#finding) | [C934 v17 selection](../../claims/Yin_C_G0934_v17.md#decision-least-total-cost) | Selected trace calculation, convention and R1957. |
| [Finding](#finding) | [Polar comparison](../../claims/Yin_C_G0934_v17.md#statement) | Single unpowered orbit with repetitions and cyclotomic padding as motivation only. |
| [Finding](#finding) | [Control traces](../../claims/Yin_C_G0934_v17.md#ten) | Polynomial, recurrence and power sums through 17 without a record assumption. |
| [Finding](#finding) | [TH11 attribution](../../claims/Yin_C_G0934_v17.md#origin) | Recorded check of the Ramanujan convention in arXiv:1009.5281v1, §2.3, (9)–(12), pp. 3–4. |
| [Finding](#finding) | [C147 v7 selection](../../claims/Yin_C_G0147_v7.md#decision-toric-cyclotomic-limits) | Sampling formula and R1257 only. |
| [Finding](#finding) | [Ramanujan convention](../../claims/Yin_C_G0147_v7.md#sampling) | Primitive roots, Möbius divisor sum and divisibility at zero. |
| [Finding](#finding) | [C917 v80 selection](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | Reviewed determinant passage and scope of subsequent attributions. |
| [Finding](#finding) | [Vandermonde identity](../../claims/Yin_C_G0917_v80.md#determinant) | Kra99 (2.1), p. 5, and the polynomial identity over the integers used also after reduction. |
| [Finding](#finding) | [C345 v624 selection](../../claims/Yin_C_G0345_v624.md#decision-first-moment-discriminant-reviewed) | First nonzero moment and R562 v761. |
| [Finding](#finding) | [Signed moment](../../claims/Yin_C_G0345_v624.md#moments) | Equation (3), independence of the successive vectors, volume and the maximum over subsets for complex weights. |
| [Finding](#finding) | [C147 v180 selection](../../claims/Yin_C_G0147_v180.md#decision-witt-trace-error) | Formal recursion and R1439 only. |
| [Finding](#finding) | [Euler factors](../../claims/Yin_C_G0147_v180.md#last) | Equation (3), integral exponents and the sign of the logarithmic derivative. |
| [Finding](#finding) | [C909 v12 selection](../../claims/Yin_C_G0909_v12.md#decision-eventual-conditions) | Location of the attribution and the R1489 scope only. |
| [Finding](#finding) | [Dold attribution](../../claims/Yin_C_G0909_v12.md#distinction) | Full-sequence Euler equivalence in the BGW21 reference only. |
| [Finding](#finding) | [C147 v199 selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Current pair convention and supporting argument through the collision. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Normalized logarithmic maximum for two nonzero integer polynomials. |
| [Finding](#finding) | [Analytic majorant](../../claims/Yin_C_G0147_v199.md#separation) | Circle zeros, reality, energy and the first nonzero integer coefficient. |
| [Finding](#finding) | [Digit moments](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison, second and fourth moments and rounding. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Disjoint bands and shift counts for the qualitative relation in the v217 input. |
| [Finding](#finding) | [Short relation](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit and restoration of both tails for that qualitative relation. |
| [Finding](#finding) | [C147 v201 selection](../../claims/Yin_C_G0147_v201.md#decision-total-expansion) | Transform and short relation with the later normalization attribution. |
| [Finding](#finding) | [Moment domain](../../claims/Yin_C_G0147_v201.md#moments) | Disk measure and finite exterior list with the sum of absolute weights. |
| [Finding](#finding) | [Radial means](../../claims/Yin_C_G0147_v201.md#transform) | Estimate following (4), reflected kernels, positive pieces, constant and admissible radii. |
| [Finding](#finding) | [Integral series](../../claims/Yin_C_G0147_v201.md#poles) | Short relation before common-factor removal for v217 (10). |
| [Finding](#finding) | [C147 v203 selection](../../claims/Yin_C_G0147_v203.md#decision-quantitative-pair) | Haar probability, length and R1480. |
| [Finding](#finding) | [Length bound](../../claims/Yin_C_G0147_v203.md#estimate) | Equation (1) for nonzero integral pairs at normalized arclength without coprimality. |
| [Finding](#finding) | [Translate bound](../../claims/Yin_C_G0147_v203.md#shifts) | Box covering, disjoint mass increments, termination and size in (2). |
| [Finding](#finding) | [Integer presentation](../../claims/Yin_C_G0147_v203.md#rounding) | Both entropy estimates in (3), finite rounded output, strict deficit, signs and double exponential length. |
| [Finding](#finding) | [C147 v158 selection](../../claims/Yin_C_G0147_v158.md#decision-implicit-power-equations) | Linear compression and R1412 only. |
| [Finding](#finding) | [Presentation convention](../../claims/Yin_C_G0147_v158.md#bounds) | Reduced degree and total number of terms in both entries. |
| [Finding](#finding) | [Component restriction](../../claims/Yin_C_G0147_v158.md#linear) | Cross-product supports, joint translation, span and divisibility only. |
| [Finding](#finding) | [C345 v186 selection](../../claims/Yin_C_G0345_v186.md#decision-quadratic-sparse-divisor-reviewed) | Unrestricted rational width estimate and R562 v186. |
| [Finding](#finding) | [Width estimate](../../claims/Yin_C_G0345_v186.md#statement) | Equation (1) for every nontorsion algebraic unit zero at its own degree. |
| [Finding](#finding) | [Powered phases](../../claims/Yin_C_G0345_v186.md#primitive-phase) | Degree loss, norm unit, discriminant error and uniform phase control. |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0345_v186.md#radial) | Boundary roots, reversal and clipped derivative bound. |
| [Finding](#finding) | [Effective support](../../claims/Yin_C_G0345_v186.md#comparison) | Scalar autocorrelation, actual width and the squared support bound. |
| [Finding](#finding) | [C345 v108 selection](../../claims/Yin_C_G0345_v108.md#decision-cyclotomic-parent-exclusion-reviewed) | The energy estimate covered by R562 v108. |
| [Finding](#finding) | [Discriminant energy](../../claims/Yin_C_G0345_v108.md#phases) | Equation (3) at the first mode for the distinct conjugates of a powered unit. |
| [Finding](#finding) | [C855 v2 selection](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | Part A and its review by R1086. |
| [Finding](#finding) | [Quadratic floor](../../claims/Yin_C_G0855_v2.md#statement) | Part A for the smaller norm unit with all embeddings counted. |
| [Finding](#finding) | [C911 selection](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Full polynomial congruence and R1126. |
| [Finding](#finding) | [Full-power precision](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) for integral monic polynomials at every exponent valuation. |
| [Finding](#finding) | [C904 v244 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Coefficient contraction and R562 v1967. |
| [Finding](#finding) | [Coefficient lifting](../../claims/Yin_C_G0904_v244.md#digits) | Universal symmetric coefficient contraction, also at two and with repetitions. |
| [Finding](#finding) | [C345 v206 selection](../../claims/Yin_C_G0345_v206.md#decision-uniform-radical-bound-reviewed) | Matrix congruence and R562 v206. |
| [Finding](#finding) | [Matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Integral matrices, trace coefficient and exterior powers for (23) and (27). |
| [Finding](#finding) | [C147 v206 selection](../../claims/Yin_C_G0147_v206.md#decision-all-signed-powers) | Method and later MP10 attribution at the R1486 interface. |
| [Finding](#finding) | [First exponent](../../claims/Yin_C_G0147_v206.md#backwards) | Earlier smaller-power evaluation as method only. |
| [Finding](#finding) | [C147 v207 selection](../../claims/Yin_C_G0147_v207.md#decision-every-active-prime-power) | Scope of the earlier argument and R1500. |
| [Finding](#finding) | [All active exponents](../../claims/Yin_C_G0147_v207.md#backward) | Earlier threshold, nonvanishing and norm comparison as method only. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Strict-decrease argument and R1890 only. |
| [Finding](#finding) | [Degree minima](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), all competitors, strict decreases, coefficient finiteness, reciprocity and norm descent. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selected norm argument and the self-review boundary. |
| [Finding](#finding) | [C231 retained proof](../../claims/Yin_C_G0231_v1.md#argument) | Location of (17)–(19) in the argument bound by R515. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding multiplicities, lower degree, unit and total logarithmic measure. |
| [Finding](#finding) | [C147 v217 selection](../../claims/Yin_C_G0147_v217.md#decision-short-quotient-residues) | Selected finite-list and attainment conclusions and R1962. |
| [Finding](#finding) | [Finite lists](../../claims/Yin_C_G0147_v217.md#statement) | Normalized residue, simple poles, finite denominators and positive powers. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0147_v217.md#limit) | Eventual relations, coprimality and width bound used for the finite list. |
| [Finding](#finding) | [Torsion points](../../claims/Yin_C_G0147_v217.md#point) | Fixed patterns of minimal blocks and the chosen pole on a widest factor. |
| [Finding](#finding) | [Other points](../../claims/Yin_C_G0147_v217.md#nontorsion) | Torsion multiplicity, small height, bounded character and genuine simple pole. |
| [Finding](#finding) | [Residue fields](../../claims/Yin_C_G0147_v217.md#planes) | Bounded-height determinant ratios, finite kernel bases and passage from (7) to (8). |
| [Finding](#finding) | [Factor removal](../../claims/Yin_C_G0147_v217.md#direction) | Derivative rank, descent to a single direction and induction through subtraction. |
| [Finding](#finding) | [Integral moment list](../../claims/Yin_C_G0147_v217.md#moments) | Equation (10) at weight degree one and budget twice the common bound, one finite set for all visible bases. |
| [Finding](#finding) | [Finite records](../../claims/Yin_C_G0147_v217.md#attainment) | Equivalence of assertions 2 and 3 with exactly the cutoff and all integer competitors. |
| [Finding](#finding) | [C345 v236 selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | The bounded-character input and R562 v236. |
| [Finding](#finding) | [Character bound](../../claims/Yin_C_G0345_v236.md#source) | Untwisted BMZ07 Theorem 4.1 on geometric components in the v217 input. |
| [Finding](#finding) | [Geometric intersection](../../claims/Yin_C_G0345_v236.md#descent) | Coprime geometric factors and the dimension condition only. |
| [Finding](#finding) | [C226 selection](../../claims/Yin_C_G0226_v1.md#decision-complete-retained-proof-adoption) | Exact control and R513 at its self-reviewed scope. |
| [Finding](#finding) | [C226 retained proof](../../claims/Yin_C_G0226_v1.md#argument) | Location of the degree-ten control within the selected proof. |
| [Finding](#finding) | [Salem control](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Irreducible degree-ten polynomial and the sole expanding conjugate. |
| [Finding](#finding) | [C247 selection](../../claims/Yin_C_G0247_v1.md#decision-isolated-whole-review-adoption) | Finite identification and R523 only. |
| [Finding](#finding) | [Exact factor](../../claims/Yin_C_G0247_v1.md#excess-two-salem-classification) | Identification of the degree-ten factor in the displayed degree-twelve product. |
| [Finding](#finding) | [C147 v179 selection](../../claims/Yin_C_G0147_v179.md#decision-trace-concentration) | Power preservation, measure limit, trace expansion and R1436. |
| [Finding](#finding) | [Positive limit family](../../claims/Yin_C_G0147_v179.md#concentration) | Polynomial at all powers of two, power degrees and limit of multiplicative measure. |
| [Finding](#finding) | [Largest conjugate](../../claims/Yin_C_G0147_v179.md#family) | Shifted Eisenstein argument, extremal root and all power degrees. |
| [Finding](#finding) | [Sparse traces](../../claims/Yin_C_G0147_v179.md#windows) | Semigroup support of the logarithmic derivative and vanishing prefix. |
| [Finding](#finding) | [Limit of the measures](../../claims/Yin_C_G0147_v179.md#measure) | Damping, frequency selection and uniform oscillatory estimate sufficient for convergence to two. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent rank and prefix check for C910 v16. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Independent degree-ten root and measure calculation only. |
| [Finding](#finding) | [R1957](Yin_R_G1957_v1.md#finding) | Independent trace list through 17 and TH11 attribution. |
| [Finding](#finding) | [R1257](Yin_R_G1257_v1.md#finding) | Ramanujan sum and zero argument in the sampling identity. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Vandermonde formula and Kra99 identification only. |
| [Finding](#finding) | [R562 v761](Yin_R_G0562_v761.md#finding) | First nonzero moment inequality for general weighted finite lists. |
| [Finding](#finding) | [R1439](Yin_R_G1439_v1.md#finding) | Euler recursion and the sign in v180 (3). |
| [Finding](#finding) | [R1489](Yin_R_G1489_v1.md#finding) | BGW21 v4, §2, Lemma 2.6 and Proposition 2.7 as attribution only. |
| [Finding](#finding) | [R1501](Yin_R_G1501_v1.md#finding) | BGW21 v4, §2.2, pp. 6–8, divisor transform and series convention. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Matching separation, digit and collision arguments without assuming byte identity. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Full current v199 digest and direct check through the integer relation. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Earlier comparison of v199 and v203 candidate digests and present mathematical scope. |
| [Finding](#finding) | [R1948](Yin_R_G1948_v1.md#finding) | Current pair and translate interface checks at normalized arclength. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Radial hypothesis, integer relation and reflected kernels with absolute variation. |
| [Finding](#finding) | [R1477 kernel estimate](Yin_R_G1477_v1.md#the-moment-function-and-its-range-of-application) | Positive pieces, square-root means and the exact constant for (17). |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Degree-independent double exponential length for normalized arclength and the exclusion of arbitrary probability measures. |
| [Finding](#finding) | [R1412](Yin_R_G1412_v1.md#finding) | Cross-product component and its length of exponent interval. |
| [Finding](#finding) | [R562 v186](Yin_R_G0562_v186.md#quadratic-divisor) | Scalar width, powered degrees, phase and radial bounds for nontorsion units. |
| [Finding](#finding) | [R562 v108](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion) | Discriminant and diagonal terms for the phase estimate only. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | Quadratic floor on units in Part A only. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Coefficient congruence with the full valuation of the starting exponent. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Coefficient contraction for all multiplicities. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Matrix proof and MP10 attribution on integral matrices. |
| [Finding](#finding) | [R1486](Yin_R_G1486_v1.md#finding) | Earlier first-power argument and the subsequent MP10 attribution. |
| [Finding](#finding) | [R1500](Yin_R_G1500_v1.md#finding) | Prior unrotated argument at every active exponent and the limitations of that comparison. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent strict record reduction without the unrelated code criterion. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm product and degree descent. |
| [Finding](#finding) | [R1962](Yin_R_G1962_v1.md#finding) | Independent finite-list argument, all signed moments in (10), and the equivalence of finiteness and attainment. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Bounded character and geometric coprimality in the v217 argument. |
| [Finding](#finding) | [R562 v236 field convention](Yin_R_G0562_v236.md#scope-of-the-bounded-character-theorem) | Field convention and dependence of the character bound on the component. |
| [Finding](#finding) | [R513](Yin_R_G0513_v1.md#current-joint-minor-finding) | Self-reviewed degree-ten Salem identification and power-degree interface. |
| [Finding](#finding) | [R523](Yin_R_G0523_v1.md#current-excess-two-salem-finding) | Independent verification of the exact irreducible factor and reproduction of the retained finite check. |
| [Finding](#finding) | [R1436](Yin_R_G1436_v1.md#finding) | Independent power preservation, trace support and measure limit for the family in (28). |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithms, leading coefficient and multiplicities. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Actual minimal degree, field extension, units and total measure. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive root set, degree and integral coefficients, pp. 3 and 6–7. |
| [Finding](#finding) | [Newton identities](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Problem 7(a), p. 2, elementary symmetric signs for the full initial prefix. |
| [Finding](#finding) | [Cyclic decomposition](../literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.12, p. 225, applied to the finite quotient over the integers. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2) with zeros on the boundary and center value one. |
| [Finding](#finding) | [Mazur and Petrenko](../../literature/pdf/MP10.pdf#page=2) | Printed pp. 183–184, identity and Theorem 1.1(ii) on characteristic polynomials, read directly. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, retained proof scope and endpoint qualification. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold and reciprocity of the monic irreducible minimizer. |
| [Finding](#finding) | [Minimal sums](../literature/Eve99/Yin_U001.md#eve99-u001) | Fixed coefficients and torsion ratios in nondegenerate blocks for v217. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Author manuscript and page correspondence. |
| [Finding](#finding) | [Voutier bound](../literature/Vou96/Yin_U001.md#height) | Corollary 2 with total logarithmic measure at the original degree. |
| [Finding](#finding) | [Voutier original](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Author edition pp. 1, 3–4, definition, hypotheses and first strict bound of Corollary 2, read directly. |
| [Finding](#finding) | [Salem identification](../literature/MS26/Yin_U001.md#ms26-u001) | Degree-ten factor, expanding conjugate and convention allowing cyclotomic factors. |
| [Finding](#finding) | [Terminal check](../literature/MS26/Yin_U001.md#independent-exact-terminal-verification) | The degree-twelve product at (6,5) and the scope of the exact root count. |
| [Finding](#finding) | [Finite evidence](../../computations/programs/Yin_J_G0001/readme.md#results-and-limits) | Retained exact identification and independent factorization only. |
| [Finding](#finding) | [Factor verifier](../../computations/programs/Yin_J_G0001/verify.py) | Inspected the noncyclotomic irreducible-factor test and exact coefficient comparison at (6,5) without execution. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion at two applied to the shifted polynomial in v179. |
| [Finding](#finding) | [Source identifiers](../../literature/references.bib) | Bibliographic identities for the selected statements and the classical attributions including BGW21, TH11 and Kra99. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active unrestricted objective only. |
| [Finding](#finding) | [Adopted scope](../../tasks/Yin_T_G0001_v1.md#task-coordination) | Full participation and passage between primitive inputs and the joint domain. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, multiplicities and positive total logarithmic measure. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common positive-gap question. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer competitors, unrestricted degrees and both alternatives. |
| [Finding](#finding) | [Research scope](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 arithmetic transfer question and full coefficient observation requirement. |
