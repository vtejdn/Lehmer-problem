---
author: Yin
---

# Small values at all conjugates of a strict record in C904 v298

## Finding

At 2026-12-26T21:42 UTC I completed an isolated independent review for Sheng Yin of the entire working [C904 v298](../../claims/Yin_C_G0904_v298.md#statement).
The SHA-256 of the file as supplied and read was `BC4ADA4B002DD00262538C124891284F8C64AAE2BD5C2AAFD94053A1ADFC5234`.
I was the reviewing Codex agent and took no part in developing the argument.
I formed my initial findings from this text and the mathematical bodies of the indicated local inputs before checking their selected decisions, the relevant portions of earlier findings and the source evidence.
I used no development dialogue, drafts or proposer defenses.
The earlier findings below concern the inputs alone.

**Condition (1) is equivalent to the zero class or (2), and the uniqueness, real-root assertion and sharp lattice lemma hold as stated.**
I found no outstanding mathematical objection or attribution defect at the inspected scope.
The threshold for sufficiently late records is independent of the conductor, the interpolant and its degree.
The theorem classifies small integral interpolations on a hypothetical sequence of strict records of positive total logarithmic measure tending to zero.
It gives neither the existence nor the exclusion of such a sequence and makes no Task decision.

### Record hypotheses and relative heights

The coefficient bound at multiplicative measure at most two gives finiteness in every bounded degree, hence \(d\to\infty\).
A zero root or a proper factorization would give a smaller-degree competitor of positive measure at most \(\mu\).
Eventually the nonzero integer constant term has modulus at most \(e^\mu<2\), hence modulus one.
For \(\theta_0>1\) satisfying \(\theta_0^3-\theta_0-1=0\), Smyth's strict threshold gives reciprocity since eventually \(e^\mu<\theta_0\) and the roots are neither zero nor one.
There are no torsion roots.
For \(k>0\), put \(K_a=\mathbb Q(a)\), \(D=\mathbb Q(a^k)\) and \(\gamma=N_{K_a/D}(a)\).
All extensions of each embedding \(\tau\) of \(D\) give the same modulus on \(a\), so \(\log^+|\tau\gamma|=\sum_{\sigma\mid\tau}\log^+|\sigma a|\).
Thus \(\mu=[D:\mathbb Q(\gamma)]m(\gamma)\).
A proper \(D\) would give a positive competitor of lower degree, even if the measures were equal.
Inversion handles \(k<0\).

The height formula in Smy08 (2)–(5) gives \(h(a)=\mu/d\).
Each complex pair counts twice and finite places contribute zero for units.
The mean logarithm of a unit is zero, so negative powers cost the absolute exponent and torsion costs nothing.
For \(F(a)\) one must use its own absolute height, with \(h(0)=0\) handled separately.

I checked Del09, printed pp. 981–984, including the inequality in Theorem 1.6 and the admissible constant on p. 984.
The theorem concerns the product of individual heights at every positive dimension.
Its inclusive upper threshold puts the point in a union of torsion translates of proper subtori.
On a translate containing the point, a nontrivial character annihilating the subtorus has a root of unity as its value.
Raising to its order contradicts independence, giving the strict lower bound in (4).
Substitution gives
\[
 (A_1,\kappa_2(1),c_2(1))=(16,48,2\exp(16384)),\qquad
 (A_2,\kappa_2(2),c_2(2))=(108,69984,64\exp(69657034752)).
\]
In particular the entire \(c_2(s)D_{\rm ab}(\log(3D_{\rm ab}))^{\kappa_2(s)}\) is inverted.
Since \(E\subset\mathbb Q^{\rm ab}\), adjoining \((a,y_a)\) over this base gives exactly \(\mathbb Q^{\rm ab}(a)\), of relative degree at most \(d\).
Replacing that degree by \(d\) can only weaken the lower bound because \(D(\log(3D))^{\kappa_2(s)}\) increases for \(D\ge1\).
For nonzero \(y_a\), the upper bound \((\mu/d)H\) therefore contradicts independence even at equality in (1).

In a dependence the exponent on \(y_a\) cannot vanish.
Dividing by the gcd leaves a torsion factor in \(E(a)\), and comparison of two reduced equations forces equal slopes by nontorsion of \(a\).
Equation (5) gives the integral inverse \(y_a^{q_a-1}\eta_a^{-1}a^{-p_a}\) since \(a\) is a unit and \(F(a)\) is integral by the coefficient hypothesis.
Thus \(h(y_a)=|p_a|\mu/(q_a d)\).
The Bézout combination \(z\) has a \(q_a\)-th power equal to \(a\) times torsion, so it is nontorsion of height \(\mu/(dq_a)\).
Both \(z\) and \(a\) have relative degree at most \(d\) over the abelian base.
Dimension one gives \(q_a<c_2(1)\mu L^{48}\) and \(\mu>1/(c_2(1)L^{48})\), hence (6).
This includes \(p_a=0\), when \(q_a=1\), and the bound on \(\mu\) uses \(a\) alone.

### Invariant partitions, zeros and integral inverses

The normalized logarithmic norm is unchanged by extension, so \(c\) can be computed in \(S\) and is invariant under \(G\).
In C904 v296 (4) the block stabilizer contains the point stabilizer and takes \(a\) through its entire block.
The index of the block stabilizer is \(m\), and each block is a conjugate root set of the minimal polynomial over \(J\).
Multiplying the averaged row by \(d\) counts every ordered pair across blocks once.
In the product basis of \(\mathcal O_J[a]\), removal of the within-block Vandermonde matrices leaves \(d/m\) copies of the embedding matrix of \(\mathcal O_J\).
Passing to the sublattice \(\mathbb Z[a]\) multiplies the squared absolute determinant by the square of the index.
Cancelling the within-block products gives exactly (7), with the nonnegative term \((2/d)\log[\mathcal O_J[a]:\mathbb Z[a]]\).
The volume comparison in v296 (6) counts a complex modulus twice and gives the factor \((\pi/4)^{r_2}\) in the lower bound for the square root of the discriminant.
Using \(2r_2\le m\) and \(m!\le((m+1)/2)^m\) gives the uniform root discriminant bound \((\pi/4)(2m/(m+1))^2\ge4\pi/9>1\) for \(m\ge2\).
The sign-specific dyadic restriction plays no role.

For a nonempty proper zero set the monic product over all zeros divides \(F\) integrally by the remainder test.
At any nonzero output its value divides a unit.
Every difference joining a zero to a nonzero output is therefore a unit.
For the indicator of the zero set, two roots in distinct classes of (8) admit a translate separated by the indicator, so invariance makes their original weight zero.
Right translation permutes the tests, hence these classes form an invariant partition contradicting (7).
Vanishing everywhere gives the zero class by division in \(\mathcal O_E[X]\).
Otherwise the multiplication determinant is the product of all unit outputs after splitting over \(M\).
Its inverse belongs to \(E\) and is integral, so the adjugate supplies the inverse of \(F\) in the quotient.
The constant term gives the inverse of \(X\) already over \(\mathbb Z\).

### Supported permutations and comparison of slopes

A torsion quotient would identify embeddings on a full-degree power.
Applying this test to an inverse leaves exactly the inverse pairs as labels, without any loss of degree in compression.
In C345 v966 (1) the upper endpoint tends to infinity since the loss in its logarithm is \(o(\log d)\).
Equations (2)–(3) there give the individual alternating factors and \(u=d/(2b)\ll\mu^2L^{36}\), with \(b\to\infty\).
I checked this specialization of the block theorem against R2187 and R2188, including the distinction between the label action and lifts on roots.
The current input fixes the constant in its (6) before the threshold constant, as required by those findings.

A lift of a three-cycle has cube in the sign kernel of exponent at most two.
Its fourth power removes signs on fixed labels and has order three.
A nonconstant kernel sign on a block would give a double flip by commuting with a cycle on three entries of both signs, and conjugation would give every such flip.
In the even inversion case the order-three lift has zero or two negative targets on its cycle, so flipping those targets gives a pure cycle.
In the oriented case kernel signs are constant per block, so a supported lift is unique.
For the supported lifts of \((1\,2\,i)\) and \((1\,2\,j)\) with distinct \(i,j\), the square of their product lies in the kernel on at most four labels and is trivial.
Following label \(1\) shows that the two transports to \(2\) agree, giving the consistent orientations of C345 v274.
Uniqueness transports the two halves under \(G\).
Pure cycles connect each chosen half and act in parallel on its inverse.
A double flip connects inverse partners whenever flips are available, giving the claimed orbits in both cases.

With rightmost action first, the product of the two indicated involutions is \((i\,k\,j)\), so their commutator is \((i\,j\,k)\).
The displayed factorization of each involution uses pure cycles.
Conjugating \(\delta_{il}\) by \((i\,j\,k)\) gives \(\delta_{jl}\), whose product with \(\delta_{il}\) is \(\delta_{ij}\).
The spare labels exist.
Normality extends the individual arguments to \(M\), and their commutator fixes every abelian subextension, including \(E\) and the fields of the torsion factors.
Consequently (5) and uniqueness propagate all three data \(p,q,\eta\) on each orbit, without requiring \(\eta\in E\).

For (11), reflection outside the circle is \(w_i\mapsto1/\overline{w_i}\).
The mixed inside-outside distance inequality is equality, and for either same-side case the disk identity proves the inequality, including boundary points.
The ordered distances \(|w_i-w_j|\) for \(i\ne j\) multiply to the absolute discriminant of the monic minimal polynomial.
Its negative logarithm is nonpositive, and each \(A_i\) occurs \(2(N-1)\) times.
The factor \(\sqrt t\) costs \((N-1)s/N\) after normalization and the diagonal costs at most \(B_t/N\).
Absolute convergence permits the complete series, with no truncation to the first moment.
Since \(|1-w_i|=A_i|1-z_i|\le A_i t^{-1/2}|1-tz_i|\), the remaining series in the upper bound for the mean logarithm is \(-\operatorname{Re}\sum_{\ell\ge1}t^\ell M_\ell/\ell\).
Cauchy–Schwarz with weights of sum \(B_t\) gives
\[
 0\le\lambda(1-w)\le h(w)+s+
       \sqrt{B_t\bigl(B_t/N+s+2h(w)\bigr)}.
\]
The lower bound uses the nonzero integer norm, since \(N\ge d>1\).
With \(1-t=L^{-200}\), \(s\le L^{-200}\) eventually, \(B_t=200\log L\), \(B_t/N=o(L^{-200})\) and \(h(w)=O(L^{-69936})\).
This gives (10) uniformly even for unbounded \(N\).

For unequal slopes the class \(\eta_D^{-1}F^{q_D}X^{-p_D}\) has an integral representative \(U_D\) over \(M\) because \(X\) is invertible over \(\mathbb Z\) modulo \(P\).
Equation (5) makes \(U_D-1\) vanish on the whole orbit \(D\).
For \(a\in C\) put \(w=U_D(a)\) and let \(t\) be the order of \(\eta_C^{q_D}\eta_D^{-q_C}\).
Then \(w^{tq_C}=a^{t(p_Cq_D-p_Dq_C)}\) with nonzero exponent.
Thus \(w\) is a nontorsion unit of absolute degree at least \(d\).
Its height is \(q_D|r_C-r_D|\mu/d\le2q_DH\), within (10) by (6), also when one slope is zero.
Monic division gives \(\prod_{b\in D}(a-b)\mid w-1\) in \(\mathcal O_M\).
The integral quotient is nonzero and has nonnegative normalized log norm, so the sum over \(D\) costs only one copy of (10).

Each class for the slope coloring is a union of orbits because \(G\) permutes the orbits.
For every orbit outside the class of \(a\), one translate separating a single pair separates that entire orbit from the image of \(a\).
Invariance gives \(\sum_{b\in D}c(a,b)=\sum_{b'\in gD}c(ga,b')\).
Equation (12) then applies to the translated roots with the original \(F\), even if the translating automorphism moves coefficients.
Summing at most \(2u\) bounds costs \(O(L^{-64}\sqrt{\log L})=o(1)\).
This contradicts (7) for any nonconstant coloring, uniformly in the initial data.

### Short tensors and descent to the order

The averaged Hermitian form is real on the lattice by conjugate pairing.
After complexifying the first factor, expansion gives the squared norm as the mean of squared vector lengths.
Inclusion from a subfield preserves the norm by equal embedding multiplicities, and multiplication by any root of unity on the second factor is isometric.

Bell's degree and integer-ring formulas apply to every positive \(n\).
For \(m=n/p\) with \(p^2\mid n\), the relative degree is \(p\).
Grouping integral powers of \(\xi_n\) modulo \(p\) spans over \(\mathcal O_m\) and the relative degree gives independence.
Over each base embedding the \(p\) roots of the transformed binomial are all present, killing the mixed terms in (14).
A nonzero tensor below the cutoff has exactly one nonzero coefficient by induction.
For \(p\nmid m\), Bézout gives \(\mathcal O_n=\mathcal O_m[\xi_p]\) and the degree ratio is \(p-1\).
Removing the trivial character from the full Fourier sum leaves exactly the sum of squared pair differences over unordered pairs.
Thus (15) is independent of the redundant common coefficient.

For nonzero \(T\) the entries cannot all agree since the sum of all the \(p\)-th roots is zero.
A largest equal class of size \(s\) gives at least \(s(p-s)\ge p-1\) pairs with unequal entries, each difference of squared length at least one.
For \(p=2\) only the difference remains, including the redundant presentation \(E_{2m}=E_m\) for odd \(m\).
For \(p=3\) three distinct entries already cost \(3/2\).
For \(p\ge5\) all distinct entries cost at least \(p/2\), and \(2\le s\le p-2\) costs at least \(2(p-2)/(p-1)\ge3/2\).
Below the cutoff subtraction of the common value therefore leaves one difference of the original norm.
Induction down to \(n=1\) gives (13) with its root of unity in \(E_n\), without a bound on either rank.
The scalar \(1+\xi_5\) has mean square \(2-2/4=3/2\).
An integer times a root of unity has squared norm equal to an integer square, proving sharpness.

The power basis identifies the quotient with the tensor product of the order and \(\mathcal O_E\).
Vandermonde invertibility gives a lattice and the geometric mean of squared moduli gives the minimum bound for the order itself.
Expanding a squared evaluation in (16) factors each averaged cross term into the two normalized forms.
All pairs of embeddings occur independently even when \(K\cap E\) is nontrivial.
Extending only the coefficient embedding \(\tau\) to \(g\) gives \(V^\tau(a)=g(V(g^{-1}a))\) for every pair since \(g^{-1}a\) remains a root.
No injectivity of evaluation at \(a_0\) on the tensor product is needed.

For the common reduced slope take \(ep+fq=1\).
The integral inverses make \(W=F^eX^f\) well defined for either sign of each exponent.
Then \(W(a)^q=\eta_a^e a\), so every entry above row \(a\) has modulus \(|a|^{1/q}\).
Since \(\log^+|a|\le\mu\), the squared norm is at most \(\exp(2\mu/q)\le\exp(2\mu)<3/2\) eventually, including \(p=0,q=1\).
Write \(W=v\otimes\xi\) by (13).
Evaluation gives \(v^q=\eta_{a_0}^e\xi^{-q}a_0\), making \(v\in\mathbb Z[a_0]\) a nontorsion algebraic unit.
Its degree is at most \(d\), so
\[
  \mu\le m(v)=[\mathbb Q(v):\mathbb Q]\frac{\mu}{dq}\le\frac{\mu}{q}.
\]
The first inequality includes competitors of degree exactly \(d\), forcing \(q=1\).

Now \(FX^{-p}\) has torsion entries in every row and column, hence squared norm one.
The second application of (13) supplies \(\zeta\in E\) torsion and an element \(Q(a_0)\) of the order with \(Q\in\mathbb Z[X]\).
It equals \(\eta_{a_0}/\zeta\), hence is torsion in that order.
The tensor equality yields (2) in the quotient with \(j=p\), and every \(Q(a)\) is the corresponding conjugate of \(Q(a_0)\).
A real embedding sends this torsion element to a rational sign and injectivity gives the same sign at \(a_0\).
The height is therefore exactly \(|j|\mu/d\) at every root, giving the required bound on \(j\) and the converse, with the zero class immediate.
Two exponents would give a torsion power of the nontorsion \(a_0\), hence coincide.
After cancelling \(X^j\), a nonzero coefficient of the integral remainders forces the ratio of the two coefficient-field factors to be rational and therefore a sign.

### Comparisons and source evidence

The selected local decisions cover the inputs at the scopes below.
C904 v288 (8) gives a qualitative limit, whereas the series in v271 before retaining its first term yields the rate here.
For a nontorsion unit the minimal polynomial satisfies the no-torsion hypothesis of C147 v45, and conjugating the reflected points leaves the squared moments in (2) there unchanged.
C345 v78 permits any nonzero \(y\in K\) below its strict height threshold, which eventually exceeds \(H\) by a factor tending to infinity.
An integer interpolant then leaves its torsion quotient in the order since \(a_0^{-1}\) belongs to that order.
For C345 v336 the class of \(a_0\) is primitive because divisibility by \(k>1\) would give a unit of degree at most \(d\) and positive measure at most \(\mu/k\).
For a single nontorsion twisted power lying in \(K\mathbb Q^{\rm ab}\), the relative degree \(s\) in v336 is one, so the reduced denominator divides the number of roots of unity of \(K\).
The argument above establishes the stronger denominator conclusion using simultaneous integral evaluations.

C904 v281 requires a specified product value, degree inequalities and independence in a monomial box over the coefficient field.
C904 v295 covers integral interpolation of prescribed shifts and permuted powers, with a separate height and label-use condition in the product extension.
The comparison concerns the absence of a general matching conclusion across orbits and does not assert realizability of arbitrary separate choices.
C904 v296 treats signs for arbitrary monic irreducible integer inputs and number fields, using rank at most eight for its length argument.
The present estimate has no such rank restriction.
The interpolation conclusion precedes any trace and supplies no nonvanishing or energy estimate for the periodic point in S28.

I accept the statements of Del09 and Bel17 at the checked interfaces.
I did not re-audit Delsinne's proof or appendix, Bell's underlying irreducibility and integer-ring references, or the full background of the permutation theorem.
I used the retained Smy71 inspection for reciprocity.
The current v296 citation to Sutherland, Corollary 14.20, gives precisely the first discriminant inequality, resolving the attribution question in R2236 and R2237.
Loxton (2.4) sums ordered pairs, giving (15) after division by two in the numerator and denominator.
In (2.8) the primitive prime-power generator differs from the choice in (14) by a permutation of the basis powers modulo \(p\) and root-of-unity factors in the base field.
Indeed for \(n=p^a t\), \(p\nmid t\), one has \(\xi_n=\xi_{p^a}^{u}\xi_t^{v}\) with \(ut+vp^a=1\), so \(u\) is invertible modulo \(p\).
Loxton credits Cassels for the identities.
CMS10, Lemma 5.1.3, credits Cassels' Lemma 2 for the bound \(\mathscr M(\alpha)\ge3/2\) when the minimum number of root-of-unity summands is at least two.
I checked the cited passages for attribution, without auditing Cassels' original proof or inferring priority for the vector lemma.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v298 origin](../../claims/Yin_C_G0904_v298.md#origin) | Question and provenance of the assigned interpolation problem. |
| [Finding](#finding) | [C904 v298 statement](../../claims/Yin_C_G0904_v298.md#statement) | All late strict records, simultaneous quantifiers, (1)–(2), both torsion locations and uniqueness. |
| [Finding](#finding) | [C904 v298 relative](../../claims/Yin_C_G0904_v298.md#relative) | Record consequences, product and single-coordinate bounds, endpoint, dependence, units and (3)–(6). |
| [Finding](#finding) | [C904 v298 cross](../../claims/Yin_C_G0904_v298.md#cross) | Normalized norms, (7)–(8), exclusion of mixed zeros and quotient inverses. |
| [Finding](#finding) | [C904 v298 actions](../../claims/Yin_C_G0904_v298.md#actions) | Label compression, (9), pure permutations, commutators and propagation of all data. |
| [Finding](#finding) | [C904 v298 norm](../../claims/Yin_C_G0904_v298.md#norm) | Full reflected series, discriminant, radial comparison, Cauchy–Schwarz and uniform rate in (10)–(11). |
| [Finding](#finding) | [C904 v298 slopes](../../claims/Yin_C_G0904_v298.md#slopes) | Integral product divisibility, degree and height of the comparison unit, translation and summation in (12). |
| [Finding](#finding) | [C904 v298 tensor](../../claims/Yin_C_G0904_v298.md#tensor) | Both prime cases, vector identities (14)–(15), multiplicities, minimum, (13) and sharpness. |
| [Finding](#finding) | [C904 v298 descent](../../claims/Yin_C_G0904_v298.md#descent) | Independent embeddings in (16), Bézout combination, record minimality, torsion, signs, converse and uniqueness. |
| [Finding](#finding) | [C904 v298 scope](../../claims/Yin_C_G0904_v298.md#scope) | Single-value and interpolation comparisons, attribution and limits before descent. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima (9), degree growth, irreducibility, reciprocity and preservation of power degrees. |
| [Finding](#finding) | [C904 v296 cross](../../claims/Yin_C_G0904_v296.md#cross) | Arbitrary invariant partitions, block field, ordered product and index in (4). |
| [Finding](#finding) | [C904 v296 degree](../../claims/Yin_C_G0904_v296.md#degree) | General Minkowski estimate (6), including the signature normalization. |
| [Finding](#finding) | [C904 v295 actions](../../claims/Yin_C_G0904_v295.md#actions) | Supported actions and identification of the root orbits. |
| [Finding](#finding) | [C345 v966 statement](../../claims/Yin_C_G0345_v966.md#statement) | Conditions (1), alternating actions (2) and first block bound in (3) for uncompressed inverse pairs. |
| [Finding](#finding) | [C345 v966 suborbits](../../claims/Yin_C_G0345_v966.md#suborbits) | Two-label count, exponent 36 and the order of the constants before (7). |
| [Finding](#finding) | [C345 v966 product](../../claims/Yin_C_G0345_v966.md#product) | Unique minimal partition and separate alternating factors in the label image. |
| [Finding](#finding) | [C345 v274 statement](../../claims/Yin_C_G0345_v274.md#statement) | Reciprocal unit hypotheses, independent even inversions or canonical halves. |
| [Finding](#finding) | [C345 v274 cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Kernel signs, supported three-cycles, consistent orientations and conjugation. |
| [Finding](#finding) | [C904 v281 action](../../claims/Yin_C_G0904_v281.md#action) | Pure lifts by fourth powers and flips at negative targets. |
| [Finding](#finding) | [C904 v288 finite](../../claims/Yin_C_G0904_v288.md#finite) | Qualitative limit (8) for nontorsion units, for comparison only. |
| [Finding](#finding) | [C904 v271 phases](../../claims/Yin_C_G0904_v271.md#phases) | Full logarithm series following (4), over the rational base before fixing the radius. |
| [Finding](#finding) | [C147 v45 energy](../../claims/Yin_C_G0147_v45.md#energy) | Alternative (2) with conjugate reflections for a nontorsion unit and the actual discriminant. |
| [Finding](#finding) | [C904 v296 tensor](../../claims/Yin_C_G0904_v296.md#tensor) | Power basis, normalized inner products and independent embedding sums in (7). |
| [Finding](#finding) | [C345 v78 statement](../../claims/Yin_C_G0345_v78.md#statement) | Strict threshold for arbitrary nonzero elements of the record field. |
| [Finding](#finding) | [C345 v78 minimum](../../claims/Yin_C_G0345_v78.md#minimum) | Small cyclic subgroup at a record and specialization to integer coefficients. |
| [Finding](#finding) | [C345 v336 statement](../../claims/Yin_C_G0345_v336.md#statement) | Reduced nontorsion twist in (1) over the abelian compositum. |
| [Finding](#finding) | [C345 v336 norm](../../claims/Yin_C_G0345_v336.md#norm) | Power-field and primitive-unit hypotheses at strict minima. |
| [Finding](#finding) | [C904 v281 statement](../../claims/Yin_C_G0904_v281.md#statement) | Restrictions in the original two rational interpolation bounds. |
| [Finding](#finding) | [C904 v295 statement](../../claims/Yin_C_G0904_v295.md#statement) | Shifts and permuted powers, ranges and within-orbit conclusion. |
| [Finding](#finding) | [C904 v295 products](../../claims/Yin_C_G0904_v295.md#products) | Prescribed signed Laurent products, use of each label and quotient heights. |
| [Finding](#finding) | [C904 v296 statement](../../claims/Yin_C_G0904_v296.md#statement) | Sign classification and prescribed coefficient-field condition. |
| [Finding](#finding) | [C904 v296 lattice](../../claims/Yin_C_G0904_v296.md#lattice) | Length estimate (9) and the strict exclusion of ranks two through eight. |
| [Finding](#finding) | [Smy08 U001 smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, absolute height, complex weights, field extension and zero convention. |
| [Finding](#finding) | [Smy71 U001 smy71-u001](../literature/Smy71/Yin_U001.md#smy71-u001) | Retained inspection of the reciprocity theorem and endpoint qualification. |
| [Finding](#finding) | [Smy71 U001 smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in the reduction to reciprocal units. |
| [Finding](#finding) | [Del09 U001 del09-u001](../literature/Del09/Yin_U001.md#del09-u001) | Published edition, Theorem 1.6 and inspection boundary for the constants. |
| [Finding](#finding) | [Del09 U001 relative-obstruction-and-torsion-conventions](../literature/Del09/Yin_U001.md#relative-obstruction-and-torsion-conventions) | Product of coordinate heights, relative degree, torsion translates and (1)–(2) at ranks one and two. |
| [Finding](#finding) | [Bel17 U001 bel17-u001](../literature/Bel17/Yin_U001.md#bel17-u001) | Degree and full ring of integers for arbitrary positive cyclotomic indices. |
| [Finding](#finding) | [Lox72 U001 normalizations](../literature/Lox72/Yin_U001.md#normalizations) | Mean squared modulus over all conjugates and extension multiplicities. |
| [Finding](#finding) | [Lox72 U001 prime-descent](../literature/Lox72/Yin_U001.md#prime-descent) | Scalar (2.8) and (2.4), bases, normalizations and attribution to Cassels. |
| [Finding](#finding) | [CMS10 source note cassels](../literature/CMS10/readme.md#cassels) | Scalar cutoff, definitions and secondary citation of Cassels, Lemma 2. |
| [Finding](#finding) | [Sut18 source note discriminant](../literature/Sut18/readme.md#discriminant) | External attribution now present in v296 for the general discriminant estimate. |
| [Finding](#finding) | [Smy08 PDF p. 1](../../literature/pdf/Smy08.pdf#page=1) | Smy08 pp. 322–323, (1)–(5), Mahler product and absolute logarithmic height. |
| [Finding](#finding) | [Del09 PDF p. 2](../../literature/pdf/Del09--published.pdf#page=2) | Del09 pp. 981–982, normalized Weil height, maximal abelian base and proper torsion translates. |
| [Finding](#finding) | [Del09 PDF p. 4](../../literature/pdf/Del09--published.pdf#page=4) | Del09 p. 983, both kappa exponents and the inclusive hypothesis of Theorem 1.6. |
| [Finding](#finding) | [Del09 PDF p. 5](../../literature/pdf/Del09--published.pdf#page=5) | Del09 p. 984, outer factor, factorials, powers and exponential in the admissible constant. |
| [Finding](#finding) | [Bel17 PDF p. 6](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Bell pp. 6–7, irreducibility statement, degree and integral ring formula after Theorem 7. |
| [Finding](#finding) | [Lox72 PDF p. 2](../../literature/pdf/Lox72--published.pdf#page=2) | Loxton pp. 70–71, mean square, credit and the two scalar prime identities. |
| [Finding](#finding) | [CMS10 PDF p. 4](../../literature/pdf/CMS10--arxiv-v3.pdf#page=4) | CMS10 Definitions 2.0.1–2.0.2, summand count and mean square. |
| [Finding](#finding) | [CMS10 PDF p. 18](../../literature/pdf/CMS10--arxiv-v3.pdf#page=18) | CMS10 Lemma 5.1.3, threshold and attribution. |
| [Finding](#finding) | [CMS10 PDF p. 47](../../literature/pdf/CMS10--arxiv-v3.pdf#page=47) | CMS10 reference 7 identifying the Cassels paper. |
| [Finding](#finding) | [Sut18 PDF p. 8](../../literature/pdf/Sut18.pdf#page=8) | Sutherland, Lecture 14, Corollary 14.20, first inequality with complex pairs. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict degree records, the norm descent and the precise use of Smyth. |
| [Finding](#finding) | [R2236](Yin_R_G2236_v1.md#finding) | Arbitrary partition identity, signed-case distinction, general volume comparison, embeddings and attribution question. |
| [Finding](#finding) | [R2237](Yin_R_G2237_v1.md#finding) | Ordered differences, index, complex factors, independent embeddings and scope of the earlier citation issue. |
| [Finding](#finding) | [R2235](Yin_R_G2235_v1.md#finding) | Supported permutations on actual roots in both cases. |
| [Finding](#finding) | [R2187](Yin_R_G2187_v1.md#finding) | Degree counts, block bound, independence of factors and the order of choice of constants. |
| [Finding](#finding) | [R2188](Yin_R_G2188_v1.md#finding) | Uniformity of the constants and the permutation conclusions at the required specialization. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Localization, kernel dichotomy and transported orientations. |
| [Finding](#finding) | [R2217](Yin_R_G2217_v1.md#finding) | Pure lifts and sign correction on the targets of the cycle. |
| [Finding](#finding) | [R2226](Yin_R_G2226_v1.md#finding) | Scope of the qualitative small-height logarithm limit in v288. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | Full reflected moment identity and radial cost in v271. |
| [Finding](#finding) | [R1297](Yin_R_G1297_v1.md#finding) | Normalization and multiplicities of the pre-specialization energy inequality in C147 v45. |
| [Finding](#finding) | [R562 v78](Yin_R_G0562_v78.md#record-field-restrictions) | Minimum hypothesis and the single-field threshold, including nonintegral values. |
| [Finding](#finding) | [R562 v336](Yin_R_G0562_v336.md#cyclotomic-radical-compression-review) | Primitivity, power-field inclusion and residual denominator over the abelian compositum. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted nonzero integer polynomials and the two alternatives, for scope only. |
| [Finding](#finding) | [S28 periodic point](../../strategies/Yin_S_G0028.md#mechanism) | Nonvanishing and energy requirements beyond interpolation, for comparison only. |
