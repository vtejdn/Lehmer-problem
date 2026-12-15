---
author: Yin
---

# Walsh support, dyadic cancellation and lattice volume in C933 v38

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T15:12 UTC I found the full [statement and argument of C933 v38](../../claims/Yin_C_G0933_v38.md#statement) mathematically supported, including (1)–(16) and the scope of the record implication.
For each fixed admissible \(P\), the volume of \(K_\Lambda(L_D)\) eventually falls below the stated Minkowski threshold in every rank under either order hypothesis of (10).
The individual norm inequality excludes every nonzero integer array meeting all three conditions of (1) on the same tail.
The onset can depend on \(P\).
Neither conclusion supplies a shrinking record sequence or proves a positive gap.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the task scope, fixed path, digest and requested checks.
Before reading the candidate I verified SHA-256 `606A0D0E30C8C196463D7D018F9279085409128C497376F2AE2D15B88E1E6E7C`.
I examined the 35,105 working bytes through line 626 before any assessment append.
I read the rules and Task context, examined the candidate and the necessary arguments and source evidence, then formed my first findings before consulting prior project verdicts.
I subsequently compared the selected dependency findings, relationships and bindings with the versions and uses below.
There was no local `mathematics/erratum.md`.
This finding makes no Claim or Task decision.

### Full observation and finite estimates

Distinct powered conjugates occur once by degree preservation.
No conjugate is torsion by irreducibility and positive measure.
Inverse pairing and the monic trace recurrence with the constant basis element give integral \(Q_e\) and \(m(F_e)=e\mu\) without the upper bound on \(\mu\) used elsewhere in v8.
The translate of \(X^{N/2}+1\) is Eisenstein at two.
Conjugation pairs the \(2D\) embeddings and the real subfield has degree \(D\), total ramification at two and residue field \(\mathbb F_2\).
The factors of \(2-t_N\) are \(1-\zeta_N\) and its conjugate, both of order \(1/(2D)\).
Thus \(v(t_N)=1/D<1\).
With no prefix and one primitive orbit, (2) of C910 v16 gives rank \(\min(g,D)=g\).
The exact coordinates of \(Q_1(t_N)\) at the original degree retain \(P\) since \(g<D\).
No recovery from the weights alone is presumed.

At \(p=2\) the first Frobenius congruence and two further squarings give \(F_8\equiv F_4\bmod8\), preserved by the triangular trace change.
Distinct valuation fractions of the nonzero terms give \(\lambda\le g/D\).
The two measures differ, so \(Q_8-Q_4\) is nonzero of degree below \(D\), even when constant.
Its evaluation has finite order \(\theta\ge3\), hence the two trace orders coincide and \(\Delta\ge\delta>0\).
The unique dyadic place makes these orders constant over the labels.
The integer norms give \(\ell_e\ge\lambda\log2\).
Pairing primitive roots under inversion counts each trace twice, so \(\exp(2D\ell_e)=\prod_\gamma\lvert1+\gamma^{eN/2}\rvert\le2^{2g}\exp(eN\mu/2)\).
Division by \(2D\) gives \(\ell_e\le e\mu+(g/D)\log2\).
This proves the bounds on \(T_N\).
For \(H_N\), replacing \(\lvert A_a\rvert+\lvert B_a\rvert\) by \(\lvert B_a-A_a\rvert\) gives the lower bound \((\theta-1)\log2-(\ell_4+\ell_8)/2\), exactly the middle expression in (4).
Using \(\theta\ge3\) and the two upper bounds for \(\ell_e\) gives \(2\log2-6\mu-(g/D)\log2\).
The circle bound on each factor of \(F_e\) and nonnegative \(\ell_e\) give the stated upper bound.

Under the normalized exponential weights the signs are independent with means \(-\tanh w_i'\) and positive standard deviations \(1/\cosh w_i'\).
In the orthonormal basis of products of centered, normalized signs the coefficient at \(t\) receives contributions only from supersets.
At a maximal word it is \(C(t)\prod_{i\in t}s_i/n\).
Squaring and restoring \(n\prod_i\cosh w_i'\) gives (12).
The geometric mean of each summand's share of the total is at most its arithmetic mean.
Summing these bounds shows that the sum of geometric means is at most the geometric mean of the sums.
Every coordinate visits every label equally often, giving the factor \(\exp((D-2|t|)H_N)\).
Modulation by \(\chi_u\) shifts the Walsh support and preserves each weighted square sum.
On one translated layer every word is maximal and \(\sum_t C(t)^2=n\sum_z c_z^2\).
This proves (2)–(3) for arbitrary real weights without assuming the translated degree is unchanged.

Subset inversion gives integral multilinear coefficients.
The transform of \(z^I\) at a subset \(t\subseteq I\) is \((-1)^{|t|}2^{D-|I|}\) and vanishes elsewhere.
Hence each top word contributes a square at least \(2^{2(D-j)}\) in (2).
There are \(\kappa\binom Dj\) top words, and for \(2j\le D\) we have \(\binom Dj\ge\binom{2j}j\ge2^{2j}/(2j+1)\), including \(j=0\).
This proves (5).
Under the extra restriction on \(j\), eventually \(D-2j\ge12\mu D-\sqrt D>0\).
Dropping \((D-2r_D)\log2\ge0\) leaves a loss at most \((d\log2+8\mu)\sqrt D+\log(D+1)\) in (6).

For a complete top layer the mean distance is at most \(\lvert D/2-j\rvert+\sqrt D/2\) by the binomial variance.
The upper side \(j\ge D/2\) cannot supply \(6\mu D\) under \(j\le D/2+D^{2/3}+1\) for fixed \(\mu>0\) eventually.
The lower side forces precisely the degree restriction in (6).
Distance to one word already forces \(\mu\le1/12\) in (1), so (4) gives \(\liminf H_N\ge2\log2-1/2>1/12\).
Thus (6) contradicts \(\kappa=1\), also for a union of whole layers.
Permitting a whole layer does not force its use.
No independence theorem enters (2)–(6).

### Arithmetic on a common tail

I checked the two indices \(0,1\) in v33.
By v6 an ideal giving the original root order \(4N\) at \(p\not\equiv\pm1\bmod4N\) divides the fixed derivative \(F_2'(\alpha^2)\).
In the collision there, the divided difference of the order power is a unit since the residue characteristic is prime to the order.
The disjoint exceptional orders therefore cease on a tail.
The remaining trace labels have degree one and free conjugate orbits.

For the weight in v9 the input at order \(N\) is \(\alpha^4\).
Degrees at four and eight are \(d\), and eventually \(N\ge d^2\) and \(2d=o(\varphi(N))\).
The twist in v2 is \(x=-(\alpha^4)^{N/2}\ne1\).
The equal-field triple \((x,-1,1-x)\) has no exceptional equation or relative ramification charge.
Its height dominates \(\varphi(N)4\mu/d\), and its radical counts each prime of \(1-x\) once with one division by \(d\).
At fixed positive tolerance the field cost is bounded while that height scale diverges.
The binomial norm bound gives the matching upper limit before the tolerance decreases.
The simple-ideal squeeze and the inverse pairs of total residue degree two outside the fixed derivative loss in v6 give total and distinct trace weights \(L\sim W\sim4D\mu\).
The odd weight lies between \(2W-L\) and \(W\).

Two labels over a prime or an earlier occurrence supply two conjugates, distinct up to inversion, whose \(4N\)-th powers reduce to one at a common prime.
All earlier dyadic orders divide \(4N\).
Equal positive heights and preservation of every power degree preclude a multiplicative relation between these conjugates.
CZ05 Proposition 2 applies to the finitely many pairs in the fixed splitting field.
The normalized finite contribution uses the minimum of the two ideal orders.
Charging at most \(g\) labels per rational prime gives \(o_P(D)\) deletion, including zero cost for an empty pair set.
Thus both levels eventually have new singleton primes.
The opposite-trace norm in v11 projects the upper odd support to that of \(Q_8(t_N)\) with residue degree one.
At the highest participating level a singleton survives restriction, moves through \(D\) distinct primes and is absent at all earlier levels.
A participating conjugate has odd parity at a prime where all the others have even parity.

For the ratio identity, v10 applies to the supported ideals since the split primes satisfy the stronger congruence modulo \(4N=16D\).
The odd class number preserves parity and the local unit approximation permits the signed norm adjustment and a representative congruent to one modulo eight.
Equal odd parities and trivial dyadic classes give equal signs by the product formula against the signature basis.
The square fractional ideal of the quotient has principal square root by odd class number, and the totally positive unit left over is a square.
Thus \([B_a/A_a]\) uses the two corresponding classes, without identifying either trace separately with its prescribed class.
These \(D\) disjoint pairs among \(2D\) independent classes are independent.

A square root in a preceding extension would be an eigenvector for every earlier sign flip and hence a multiple of one basis monomial, contradicting independence upon squaring.
Thus the \(n\) monomials form a basis, every sign occurs and \(V(c)\ne0\) for \(c\ne0\) integral.
At one the order \(\theta-\lambda>2\) exceeds twice the derivative order, so strong Hensel lifting gives complete splitting.
At each place the two factors \(1\pm U_a\) sum to two and their orders sum to \(2+\Delta\), forcing orders \(1,1+\Delta\).
Sign flips translate the indexing words, each occurring once with local degree \(D\).
In Walsh inversion the \(D\) smaller orders offset \(2^{-D}\), leaving the coefficient order plus \(\Delta\) per mismatch.
Taking minima proves (13) and then the second half of (11).
For the two singleton characters both terms at the zero word have order \(D+\Delta\).
Their quotient reduces to one in \(\mathbb F_2\), so the sum has strictly greater finite order.

### Determinant and volume

The integer matrix of basis columns has rank \(k\) over both \(\mathbb R\) and \(E\).
Multiplication by the radical diagonal and the Walsh matrix preserves rank.
One nonzero ordered minor stays nonzero under every translation because translation applies a field automorphism.
The averaging counts automorphisms even when translated row sets repeat.
In \(Z_I\) each pair of monomials absorbs one \(A_*\), leaving only \(A_a,B_a\) and \(A_aU_a\), the last integral since its square is integral.
Thus no odd denominator can reduce the lower bound for the absolute integer norm.

Every product in the minor uses each selected row once.
At \(\epsilon\) its order is at least \(\sum_{s\in I}m_\Lambda(\epsilon+s)\), using actual entry orders after summation.
The rational norm exponent weights \(v_\epsilon\) by the local degree \(D\) because \(v_\epsilon(2)=1\).
For the squared minor with \(A_*^k\) restored, the normalized exponent is therefore
\[
 \frac{v_2(\mathrm N_{E/\mathbb Q}Z_I)}{Dn}
 =\frac{1}{Dn}\sum_\epsilon Dv_\epsilon(Z_I)
 \ge kD\lambda+2\sum_{s\in I}\mathbb E_\epsilon m_\Lambda(\epsilon+s)
 =kD\lambda+2kM_\Lambda .
\]
Each translation permutes the words, giving (15) after multiplication by \(\log2\) and use of integrality.
No common minimizing column is required.

For each \(b\), the sign sum in the Hermitian Gram matrix cancels all distinct vertices, including with imaginary radicals.
The diagonal weights are \(n\exp(\sum_i w_{ba_i})e^{Y_b(z)}\), proving (16).
The normalized columns are orthonormal, and every row belongs to a nonsingular translate.
The squared row lengths are therefore positive with sum \(k\).
By Hadamard's inequality the mean log squared modulus of the normalized minor is at most \(\sum_{s\in I}\mathbb E_u\log h'_{s+u}\le k\log(k/n)\).
This cancels \(k\log n\) from the Gram determinant up to \(k\log k\).
Restoring \(A_*^k\) leaves \(kD(\ell_4+\ell_8)/2\) from the trace values, counting all complex embeddings separately.
Comparison with (15) gives (14), including \(k=n\).
At \(k=1\) the logarithmic determinant average is exactly \(\mathcal L(c)\), giving the first half of (11).

Unimodular changes preserve coordinate volume, and integral combinations cannot lower the minimum basis order at a fixed place.
Each positive definite form gives a continuous positive radial bound, with two directions for \(k=1\).
The ellipsoid change of variables normalizes each \(q_b^{-k/2}\sqrt{\det G_b}\) to integral one on the probability sphere.
Their geometric mean has integral at most one by the pointwise arithmetic mean bound.
The radial formula therefore contributes \(-k^{-1}\mathbb E_b\log\det G_b\) in the logarithm of the volume to power \(2/k\).
The Gaussian integral restricted to the unit ball gives \(k\omega_k^{2/k}\le2\pi e\), absorbing the rank factor in (14) for every \(1\le k\le n\).
No convexity of the region is assumed.

### One unit of order and the selection threshold

The lower bound in (8) follows place by place.
For the upper bound, all random combinations are nonzero by linear independence.
After fixing the other coordinates, two distinct choices at the locally minimizing column giving \(W_\epsilon>t\) differ by an integer of order strictly greater than \(t\).
Even for fractional \(W_\epsilon\), the difference has integral order, so the modulus is \(2^{\lfloor t\rfloor+1}\).
For \(0\le t<B\) at most one class qualifies and it has proportion \(2^{-\lfloor t\rfloor-1}\) in the sample interval.
The integral of the resulting tail bound is \(\sum_{j=1}^B2^{-j}=1-2^{-B}\).
For \(W_\epsilon>B\) there is at most one choice.
The union bound leaves probability at least \(1-n2^{-B}>0\) that no place exceeds \(B\).
On this event the truncated average equals the actual excess.
Its conditional mean is at most the unconditional truncated bound divided by that probability, by nonnegativity.
One vector therefore satisfies \(\overline v(c)-M_\Lambda\le(1-2^{-B})/(1-n2^{-B})\) for the average over all places.
Taking the infimum before \(B\to\infty\) with \(N\) fixed proves the upper bound of one uniformly in rank and level.
This argument needs neither independent places nor a uniform truncation for all \(N\).

In (9) enlarging supports to the common set can only decrease each distance.
By (13) even the pointwise minimum is at least \(r_D+\delta\min_{t\in S_*}d_H(\epsilon,t)\), so \(M_\Lambda\ge r_D+6\delta\mu D\).
An integral combination with coefficients \(h^{j-1}\) realizes the union by avoiding finitely many roots.
Separate distances for a basis do not suffice, as the character basis example gives singleton means \(D/2\) and a union mean at most \(\sqrt D/2\) by the same variance bound.
Substituting in (7) cancels \(2r_D\log2\).
The resulting exponent is
\[
 -(12\log2-7)\mu D+(12\mu+1)g\log2 .
\]
An infimum bound alone loses at most \(2\log2\) in this exponent by (8), hence the factor four.
Since \(12\log2>7\), both bounds tend to zero uniformly in rank and lattice for each fixed \(P\).
There is no uniform onset asserted over degrees or measures.

Fuk19 gives the sufficient threshold \(2^k\), including equality for compact convex origin-symmetric bodies in the unit lattice.
Its \(2/k\) power is four.
Inclusion rules out reaching it inside the region.
In dimension at least two an arbitrarily thin symmetric box can still contain a nonzero lattice point.
In rank one the region is a centered interval and length below two already excludes such a point.
For the individual exclusion, (11) gives \(\mathcal L(c)-L_D\) at least the negative of the displayed exponent whenever \(\overline v(c)\ge r_D+6\delta\mu D\).
This is eventually strictly positive, and the degree and distance conditions imply that order for the same vector.
No common lattice support or restriction on when the vector is chosen is needed.

### Records and evidence limits

At bounded degree the coefficient bounds at \(M\le2\) give attainment, with the constant two available.
Failure of the gap would force infinitely many strict decreases to zero, with each minimum taken also against all competitors of the same degree.
Below \(\log2\), the leading coefficient and content have modulus one, a zero root is removable and the nonzero constant coefficient has modulus one.
Additivity rules out reducibility at a strict decrease.
Smy71 forces reciprocity below its strict multiplicative threshold, and the inverse pairs have no fixed points.
If \(L=\mathbb Q(\alpha^m)\) is a proper subfield, all extensions of a given embedding of \(L\) have a common modulus on \(\alpha\).
For the relative norm \(\gamma\) this gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
The lower-degree unit has positive measure at most the record value, contradicting strict decrease even at equality.

The exact negation of the v37 selection assertion requires one shrinking sequence of admissible strict records with only finitely many indices admitting unbounded successful levels.
Equivalently, each sufficiently late record has its own cutoff beyond which, at every dyadic level, every nonzero integer array violates at least one test.
The failed test may depend on the array.
The fixed-\(P\) calculation supplies the cutoffs, leaving existence of the sequence unresolved.
A gap makes the selection assertion vacuous.

I accept the equal-field triple of Ope26u relative Theorem B, family 383 at `0a7d702ba75db81ba09de7600adeefcd637588c1`, on the recorded evidence in U001 and R1812.
It enters the lattice and individual norm arguments through the odd weight in v33.
I checked the cited passages in the local KS21, ODo14, Nay18, Mil96, Sut21c and Fuk19 editions.
The product basis, unequal-bias coefficient formula, determinant inequality and degree calculation have direct arguments in the selected material.
The remaining classical inputs use the recorded source inspections at the scopes below.
I found adequate source identification and applicability, with one citation-format omission.
Lines 225–226 of v38 identify O'Donnell's May 2021 edition and the correct passages but omit its registered key `ODo14`.
I did not re-audit entire external proofs, inspect Lean code or replay external verification.

The mathematical prefixes of C933 v2, v6, v8–v11, v27, v33, v35 and v37 match the respective review digests below, as do C910 v16, C917 v42 and v49 and the Ope26u unit.
Restoring only the earlier opening of C917 v50 line 281 in memory reproduced the R1574 digest.
That limit clarification and the separate minimization qualification in R1853 leave the local unit and class arguments unchanged.
R515 is self-review and I checked the descent directly.
I used no abundance or concentration theorem from v37.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Polynomial and cube](../../claims/Yin_C_G0933_v38.md#statement) | Whole statement, all subsections, exact observation, normalization, array domains, level convention and (1). |
| [Finding](#finding) | [Maximal coefficients](../../claims/Yin_C_G0933_v38.md#maximal) | All translations and real weights in (2)–(3), trace estimates (4), integer layers (5)–(6) and their distinct hypotheses. |
| [Finding](#finding) | [Lattice assertions](../../claims/Yin_C_G0933_v38.md#lattice) | Radicals, all dyadic places, arbitrary integral bases, every rank and real threshold, (7)–(8). |
| [Finding](#finding) | [Selection bounds](../../claims/Yin_C_G0933_v38.md#common) | Sufficiency of (9), both forms of (10), uniformity, Minkowski comparison and both individual inequalities (11). |
| [Finding](#finding) | [Weighted orthogonality](../../claims/Yin_C_G0933_v38.md#proof) | Walsh normalization, product probability, maximal terms in (12), logarithmic averaging, modulation and homogeneous support. |
| [Finding](#finding) | [Finite arithmetic cost](../../claims/Yin_C_G0933_v38.md#trace) | Dyadic orders, norm lower bounds, paired root product, both sides of (4) and fixed-input boundedness. |
| [Finding](#finding) | [Integer layers](../../claims/Yin_C_G0933_v38.md#layers) | Divisibility, central coefficient, endpoint, floor and error, distance dichotomy and complete top layer. |
| [Finding](#finding) | [Places and signs](../../claims/Yin_C_G0933_v38.md#places) | Two-level independence, degree, basis, splitting, sign indexing, (13), example of strict cancellation and second inequality of (11). |
| [Finding](#finding) | [Integral minor](../../claims/Yin_C_G0933_v38.md#minor) | Rank, a common nonzero ordered minor, integrality at every prime and the translated row minima in (15). |
| [Finding](#finding) | [Translated minors](../../claims/Yin_C_G0933_v38.md#gram) | All extensions, complex Gram identity (16), row lengths, determinant averages, (14) and rank one in (11). |
| [Finding](#finding) | [Radial integration](../../claims/Yin_C_G0933_v38.md#volume) | Basis invariance, compact radial region, ellipsoid normalization, rank one, arithmetic mean and rank factor in (7). |
| [Finding](#finding) | [Minimum and mean](../../claims/Yin_C_G0933_v38.md#cancellation) | Both sides of (8), strict tail events, fractional orders, truncation, union bound, a single combination and fixed-level limit. |
| [Finding](#finding) | [Volume and individual exclusion](../../claims/Yin_C_G0933_v38.md#threshold) | Support union and example, (9)–(10), factor four, uniformity, volume threshold and separate individual contradiction. |
| [Finding](#finding) | [Record implication](../../claims/Yin_C_G0933_v38.md#scope) | Full-domain descent, order of quantifiers, exact negation and absence of either Task conclusion. |
| [Finding](#finding) | [Dependency scope](../../claims/Yin_C_G0933_v38.md#inputs) | Uses of v33, v35 and v37, higher abc reliance, external attributions and distinction between comparisons and premises. |
| [Finding](#finding) | [Earlier polynomial and cube](../../claims/Yin_C_G0933_v37.md#statement) | Original degree, all labels, energy, unnormalized transform and distances. |
| [Finding](#finding) | [Earlier norm comparison](../../claims/Yin_C_G0933_v37.md#transfer) | Equations (1)–(2) for comparison with the actual orders at rank one. |
| [Finding](#finding) | [Degree threshold](../../claims/Yin_C_G0933_v37.md#abundance) | Definition of \(r_D\) only. |
| [Finding](#finding) | [Selection question](../../claims/Yin_C_G0933_v37.md#criterion) | One array satisfying (9), unbounded levels for each selected record and exact negation. |
| [Finding](#finding) | [Earlier transfer argument](../../claims/Yin_C_G0933_v37.md#proof) | Degree, local orders and norm interfaces in the three subsections. |
| [Finding](#finding) | [Walsh degree](../../claims/Yin_C_G0933_v37.md#degree) | Interpolation, square identity, transform of a monomial and divisibility. |
| [Finding](#finding) | [Earlier place indexing](../../claims/Yin_C_G0933_v37.md#orders) | Classes, splitting and valuation conventions for the actual radicals. |
| [Finding](#finding) | [Earlier individual norm](../../claims/Yin_C_G0933_v37.md#norm) | Walsh expansion, term orders, integral square and sign averages for comparison. |
| [Finding](#finding) | [Earlier record argument](../../claims/Yin_C_G0933_v37.md#records) | Strict record reduction and fixed-polynomial exclusion from simultaneous selection. |
| [Finding](#finding) | [Trace conventions](../../claims/Yin_C_G0933_v35.md#statement) | Full powers, degree, original observation and labels. |
| [Finding](#finding) | [Radical calculation](../../claims/Yin_C_G0933_v35.md#proof) | All \(D\) labels, disjoint pairs, degree, dyadic place and (3). |
| [Finding](#finding) | [Power product](../../claims/Yin_C_G0933_v35.md#norm) | Norm multiplicities and the primitive root product following (5) at four and eight. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment over all degrees up to a bound, unit, reciprocity, power preservation and converse. |
| [Finding](#finding) | [Prescribed classes](../../claims/Yin_C_G0933_v33.md#fields) | Definition of \(x_N(I)\) and rank of the conjugate span. |
| [Finding](#finding) | [Actual polynomial](../../claims/Yin_C_G0933_v33.md#actual) | Hypotheses and (3)–(5) at the two indices zero and one. |
| [Finding](#finding) | [Simultaneous deletion](../../claims/Yin_C_G0933_v33.md#deletion) | One reduction, independent conjugates, fixed-field loss (8), all earlier levels and empty pair set. |
| [Finding](#finding) | [Singleton primes](../../claims/Yin_C_G0933_v33.md#independence) | Use of the fourth-power weight, common tail, restriction and last participating level. |
| [Finding](#finding) | [Ratio identity](../../claims/Yin_C_G0933_v33.md#representatives) | First identity for indices one and zero only, with no individual representative assumed. |
| [Finding](#finding) | [Sign induction](../../claims/Yin_C_G0933_v27.md#signs) | Quadratic basis and independent flips over the base field. |
| [Finding](#finding) | [Power notation](../../claims/Yin_C_G0933_v8.md#statement) | Domain of the earlier estimate and distinction from the algebraic identities. |
| [Finding](#finding) | [Power traces](../../claims/Yin_C_G0933_v8.md#powers) | First paragraph on inverse pairs, degree, integral trace coordinates and total measure. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) at zero prefix and one primitive orbit, saturation and joint power-basis coordinates. |
| [Finding](#finding) | [Coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at prime two and exponent four, including repeated residues. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient polynomials and the gain of one digit per squaring. |
| [Finding](#finding) | [Trace inputs](../../claims/Yin_C_G0933_v9.md#transfer) | Fixed-polynomial conditions and the two powers. |
| [Finding](#finding) | [Real field](../../claims/Yin_C_G0933_v9.md#proof) | Half-conductor, degree, integral basis, dyadic order, split primes and signature basis. |
| [Finding](#finding) | [Odd support](../../claims/Yin_C_G0933_v9.md#support) | Original residue order, exceptional derivative charge and splitting on the tail. |
| [Finding](#finding) | [Individual weight](../../claims/Yin_C_G0933_v9.md#weights) | Exponent four, distinct and total trace weights and the simple and odd weight squeeze. |
| [Finding](#finding) | [Local square](../../claims/Yin_C_G0933_v9.md#dyadic) | Integral triangular change, least valuation and strict lifting condition. |
| [Finding](#finding) | [Ideal conventions](../../claims/Yin_C_G0933_v11.md#statement) | Odd valuation support and parity after projection. |
| [Finding](#finding) | [Actual ideals](../../claims/Yin_C_G0933_v11.md#chains) | First identity in (5) for the adjacent levels. |
| [Finding](#finding) | [Support budget](../../claims/Yin_C_G0933_v11.md#prime-budget) | Order \(4N\), prime congruences, degree one and at most \(g\) labels. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0933_v11.md#norm) | Opposite traces in (9), relative residue degrees and projection of odd valuations. |
| [Finding](#finding) | [Adjacent traces](../../claims/Yin_C_G0933_v11.md#dyadic) | Power congruences and local square ratios for the same lift. |
| [Finding](#finding) | [Class theorem](../../claims/Yin_C_G0933_v10.md#statement) | Domain of ideals and existence and uniqueness in (1). |
| [Finding](#finding) | [Unit facts](../../claims/Yin_C_G0933_v10.md#units) | Circular index, signature rank, local approximation and squaring in (7). |
| [Finding](#finding) | [Class construction](../../claims/Yin_C_G0933_v10.md#square) | Norm adjustment, parity, Hilbert symbols, signs, uniqueness and products in (8). |
| [Finding](#finding) | [Cyclotomic field](../../claims/Yin_C_G0917_v42.md#field) | Eisenstein translate, valuations, integral basis and action at half-conductor \(N/2\). |
| [Finding](#finding) | [Real integers and units](../../claims/Yin_C_G0917_v49.md#field) | Integral trace basis, real circular index, signature rank and odd ordinary class number. |
| [Finding](#finding) | [Local approximation](../../claims/Yin_C_G0917_v50.md#local) | Injection, local square count, signed norms and approximation modulo eight. |
| [Finding](#finding) | [Revision comparison](../../claims/Yin_C_G0917_v50.md#limits) | Line 281 only for the scope of the R1574 digest. |
| [Finding](#finding) | [Primitive weights](../../claims/Yin_C_G0933_v2.md#statement) | Equations (1)–(2) at \(\alpha^4\) on the fixed dyadic tail. |
| [Finding](#finding) | [Unit triple](../../claims/Yin_C_G0933_v2.md#inputs) | Specialization (3) and one degree normalization. |
| [Finding](#finding) | [Fixed height scale](../../claims/Yin_C_G0933_v2.md#size) | Divergence at fixed positive measure and upper bound for the norm. |
| [Finding](#finding) | [Dyadic twist](../../claims/Yin_C_G0933_v2.md#twists) | Eventual squarefree divisor two and the unique negative twist. |
| [Finding](#finding) | [Radical estimate](../../claims/Yin_C_G0933_v2.md#transfer) | Fixed tolerance before the limit, constant field cost and the dyadic factor. |
| [Finding](#finding) | [Simple divisors](../../claims/Yin_C_G0933_v2.md#simple) | Loss above two, exact order, simple weights and the product giving (2). |
| [Finding](#finding) | [Exceptions](../../claims/Yin_C_G0933_v6.md#statement) | Equations (1)–(2) with prime parameter two, \(b=1\) and fixed derivative. |
| [Finding](#finding) | [Trace weight](../../claims/Yin_C_G0933_v6.md#labels) | Equations (3)–(4) for the minimal polynomial of \(\alpha^4\). |
| [Finding](#finding) | [Derivative bound](../../claims/Yin_C_G0933_v6.md#collision) | Residue Frobenius, divided difference and valuation descent to the original field. |
| [Finding](#finding) | [Trace multiplicities](../../claims/Yin_C_G0933_v6.md#count) | Reduction in the full order, inverse pairs and discarded derivative weight in (9)–(10). |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), the relative norm and the exact embedding multiplicity for a degree drop. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active unrestricted question only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, primitive reduction and both alternatives, without completion review. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and unbounded degrees for the record implication. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common question only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 scope of full arithmetic observation and individual arrays only. |
| [Finding](#finding) | [Actual classes](../../strategies/Yin_S_G0020.md#independence-actual) | Original polynomial and actual radical values as context. |
| [Finding](#finding) | [Selection context](../../strategies/Yin_S_G0020.md#codes) | Joint choice across embeddings and the role of v37. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Smy08 p. 322, root product, multiplicities and distinction from absolute height. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and depth of the source inspection. |
| [Finding](#finding) | [Nonreciprocal threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Smy71 p. 169 for an algebraic integer other than zero or one, with a strict multiplicative inequality. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 at two for the translated dyadic polynomial. |
| [Finding](#finding) | [Strong Hensel lemma](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1, p. 18 at one in the complete dyadic field with derivative two. |
| [Finding](#finding) | [Decomposition group](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09ED and 09E8 for residue lifts and degree sum in the derivative argument. |
| [Finding](#finding) | [Trace primes](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Theorem 6.14, p. 9 in the full monogenic real cyclotomic order. |
| [Finding](#finding) | [Principal norms](../../literature/pdf/Sut21c.pdf#page=4) | Sut21c Propositions 6.6–6.7, field norm and multiplicativity for rings of integers. |
| [Finding](#finding) | [Prime norms](../../literature/pdf/Sut21c.pdf#page=5) | Sut21c Theorem 6.10, residue degree in projection and norm multiplicity. |
| [Finding](#finding) | [Quadratic symbols](../literature/Mil96/Yin_U002.md#mil96-u002) | Local norm test and product formula for the uniqueness argument in v10. |
| [Finding](#finding) | [Kummer degree](../../literature/pdf/Mil96--v4.03.pdf#page=235) | Mil96 v4.03, Chapter VII, Appendix A, Theorem A.3, printed p. 226 with exponent two and subgroup of size \(n\). |
| [Finding](#finding) | [Common divisors](../literature/CZ05/Yin_U001.md#s-unit-gcd) | CZ05 arXiv v2, Proposition 2, p. 7 for independent pairs in the fixed splitting field and normalized finite contribution. |
| [Finding](#finding) | [Relative theorem](../literature/Ope26u/readme.md#edition) | Family 383 revision and separation of the challenge and theorem. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative Theorem B for three terms, ratio field degree one, zero relative charge and no exceptional equation. |
| [Finding](#finding) | [Height and radical](../literature/Ope26u/Yin_U001.md#normalization) | One normalized height and one count per distinct prime of \(1-x\) for the unit twist. |
| [Finding](#finding) | [External acceptance](../literature/Ope26u/Yin_U001.md#evidence) | Recorded statement, verification evidence and inspection limits only. |
| [Finding](#finding) | [Sphere signs](../../literature/pdf/KS21--arxiv-v1.pdf#page=2) | KS21 §1, p. 2, character signs in the Krawchouk sum only. |
| [Finding](#finding) | [Book contents](../../literature/pdf/ODo14--arxiv-v1.pdf#page=5) | ODo14 May 2021 edition, printed pp. v–vii, PDF pp. 5–7 for the Chapter 8 locators and contents check. |
| [Finding](#finding) | [Product basis](../../literature/pdf/ODo14--arxiv-v1.pdf#page=210) | ODo14 May 2021 arXiv edition, Proposition 8.13 and its proof for identical coordinate laws. |
| [Finding](#finding) | [Single sign](../../literature/pdf/ODo14--arxiv-v1.pdf#page=220) | ODo14 Definition 8.39, probability of the negative sign, mean and standard deviation. |
| [Finding](#finding) | [Substitution](../../literature/pdf/ODo14--arxiv-v1.pdf#page=221) | ODo14 Definition 8.40 and (8.5), product and affine transformation. |
| [Finding](#finding) | [Unequal biases](../../literature/pdf/ODo14--arxiv-v1.pdf#page=237) | ODo14 Exercise 8.24, coordinate probabilities strictly between zero and one. |
| [Finding](#finding) | [Coefficient formula](../../literature/pdf/ODo14--arxiv-v1.pdf#page=238) | ODo14 Exercise 8.25(b), derivative at the means times the product of the selected standard deviations. |
| [Finding](#finding) | [Row determinant](../../literature/pdf/Nay18--1704.05421v2.pdf#page=1) | Nay18 arXiv v2 §1, complex Hadamard inequality by row norms. |
| [Finding](#finding) | [Gram determinant](../../literature/pdf/Nay18--1704.05421v2.pdf#page=2) | Nay18 Theorem 1.1 at singleton blocks of the positive definite row Gram matrix. |
| [Finding](#finding) | [Minkowski source](../literature/Fuk19/readme.md#edition) | Fuk19 Math 195 edition and page correspondence. |
| [Finding](#finding) | [Volume one](../../literature/pdf/Fuk19.pdf#page=14) | Fuk19 §1.3, Theorem 1.3.1 and proof, printed p. 10 including the compact equality case. |
| [Finding](#finding) | [Minkowski threshold](../../literature/pdf/Fuk19.pdf#page=15) | Fuk19 Theorem 1.3.2 and proof, printed p. 11 for the unit lattice and compact convex origin-symmetric sets. |
| [Finding](#finding) | [R1896](Yin_R_G1896_v1.md#finding) | C933 v37, normalization, individual transfer, selection quantifiers and strict records only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | C933 v35, two-level classes, radical field, normalized orders, root product and record descent. |
| [Finding](#finding) | [R1879](Yin_R_G1879_v1.md#finding) | C933 v33, class representation, deletion, odd weight, projected singletons and independence for the two levels. |
| [Finding](#finding) | [R1873](Yin_R_G1873_v1.md#finding) | C933 v27, induction on square classes and independent flips only. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | C933 v11, prime congruences, relative norms and projected odd parity. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | C933 v10, existence and uniqueness in (1), local unit argument and unrelated qualification on minimization. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | C933 v9, real field, order transfer, odd weight and dyadic calculation. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | C933 v8, algebra of full powers and trace conversion only. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | C933 v6, exceptional ideal estimate and trace pairing for the two-power application. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | C933 v2, primitive weights and recorded primary, normalization and external comparison checks for Ope26u. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | C910 v16, equality observations, rank and reconstruction in the power basis. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | C917 v50, local unit approximation and the separate clarification of the limit. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | C917 v49, real integers, CDPR16 real index, DDK19 dyadic signature rank and class number parity. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | C917 v42, full field degree, valuation and conjugate action only. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | C911 v1, coefficient congruence at the even prime for arbitrary exponents. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | C904 v244, coefficient contraction including the even prime. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231 v1, embedding multiplicities and measure in the norm descent. |
