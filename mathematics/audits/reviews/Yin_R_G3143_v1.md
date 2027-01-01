---
author: Yin
---

# Independent review of the criterion for all roots over the unit torus

## Finding

At 2027-01-01T03:00 UTC I found no mathematical gap in the entire [criterion and proof](../../claims/Yin_C_G1021_v3.md#statement).
I reviewed the working file `mathematics/claims/Yin_C_G1021_v3.md` with SHA-256 `B3B2417BFB28D49CABB20DFA53BAE0BA18A754C147B82031F92B2AF35638DAC0`.
The hash identifies the full file as inspected.
I worked for Sheng Yin as a separate Codex reviewer in a fresh context and took no part in developing the proof.
I formed my initial findings from the statement, argument and cited mathematical passages with assessment histories withheld.
I then checked the relevant input decisions, review passages and source evidence at the scopes below.

Under the stated unit, integrality, boundedness, height and eventual nonvanishing assumptions and both polynomial hypotheses (1) and (2), the proof gives one fixed monic integral Laurent equation of positive degree in \(Y\), irreducible over \(\mathbb Q(Z)\), on an infinite subsequence.
The limits from that same subsequence contain every root above every point of the unit torus.
This conclusion concerns limiting fibers and imposes no such coverage on an individual orbit.
Checking the hypotheses for a particular recurrence and deciding the unrestricted Lehmer problem lie outside this finding.

### Conjugates and the fixed relation

For each index take a splitting field over \(\mathbb Q\) for the product of the coordinate minimal polynomials.
Uniform automorphisms give equal weights on each coordinate orbit, also after composition with any chosen row embedding.
For a unit the mean log modulus is zero, so the mean absolute log modulus is twice its absolute logarithmic height.
The union bound gives simultaneous concentration for the fixed number of coordinates and rows.
Intersecting the closures of all orbit tails with the condition that the base lies on the torus gives a compact set, nonempty by this concentration.

For fixed enlarged column bounds a violation arbitrarily late and arbitrarily near the torus would have a convergent subsequence contradicting the definition of \(\mathcal K\).
On the exceptional event the fixed list still has a uniform upper bound on the ambient annuli and disk.
Applying the determinant expansion on the two events, taking the upper limit and then decreasing the enlargement to zero proves (4), including zero norms.
A nonzero integral determinant has nonnegative mean conjugate log modulus by its absolute norm.
Laurent evaluation preserves integrality because the base inverses are integral.

A fixed maximal independent sublist on a subsequence gives unique coefficients for any extra column, hence rational coefficients by row permutation and the fixed field.
Rank zero gives an immediate relation.
For positive rank write a coefficient as \(a/b=u/v\) in lowest rational terms with \(b>0\), where \(u,v\) are the two integral minors and \(v\ne0\).
If \(xa+yb=1\) in integers, then \(w=xu+yv=v/b\) is a nonzero algebraic integer and \((u,v)=(aw,bw)\).
Some conjugate of \(w\) has modulus at least one, so the common bound for all conjugates of the fixed size minors bounds both \(|a|\) and \(b\).
Finitely many possibilities give a fixed rational dependence even when the fields vary.

In (5) each exponent shift is a sum of \(u\) differences from \(\lambda\), so the margin \(C_H q\) suffices.
Lexicographic order is translation invariant and the top term has coefficient one.
The substitution thus has determinant one at every row set with the same complex coefficients held fixed.
The boundary fraction is \(O_H(q/m)\), and on the interior the average of \(u\) is \(q/(2t)+O(1)\).
Taking \(\|H\|_{\mathcal K}<\rho<1\) gives a negative contribution of order \(nq\) dominating \(\log(n!)=O_p(n\log q)\).
For this fixed \(q\), full rank at infinitely many indices would contradict (4) along those indices by the norm bound on the original determinant.

Clearing base monomials preserves vanishing, and finitely many factors give one primitive irreducible \(F\) vanishing on a subsequence.
Eventual base nonvanishing forces \(r>0\).
Gauss's lemma gives irreducibility over \(\mathbb Q(Z)\) and descent of divisibility to the rational Laurent ring.
A second relation coprime to \(F\) in the field polynomial ring would yield a nonzero base relation after clearing a Bézout identity.
Consequently any fixed integral list independent modulo \(F\) eventually has full evaluation rank, since infinitely many rank losses would give a fixed rational relation.
For a general finite list this applies to a basis of its image modulo \(F\), and the remaining rational relations hold on the entire subsequence.

### The windows, integral relations and leading measure

The leading coefficient estimate uses probability Haar measure and natural logarithms.
For a nonzero Laurent polynomial the extreme coefficient of a section is nonzero off a null set by induction.
After removing a monomial, the root formula bounds the section mean from below by the log modulus of this coefficient.
The positive log part is bounded, so the integrable lower bound controls the integral of the negative part by Tonelli.
This also gives nullity of the zero set and justifies iteration in lexicographic order, including for complex coefficients and circle zeros.

Write \(W_j=m+(q-j)T\) and let \(d_k,e_k\) be the minimum and maximum exponents of \(a\) in coordinate \(k\).
The \(k\)-th interval of \(J_j\) is \([-W_j-d_k,W_j-e_k]\).
Each lower term of a shifted \(F\) lies within radius \(W_j+2T/3\), and each lower term in the basis change lies within \(W_j+T/3\).
The next lower box gains \(T\), so both operations retain all terms.
The change to \(Z^\alpha P_j\) is integral triangular with identity diagonal blocks and integral inverse.
In a product, coordinate extremes add because the extreme coefficient rings are domains.
Thus the top coefficient of a multiplier is supported in \(J_j\), and successive subtraction proves that (7) spans the rational kernel.
The highest occupied level gives independence.

For every prime \(\ell\), primitivity gives \(\bar F\ne0\) even if \(\bar a=0\) and the degree falls.
The multiplier monomials in (7) remain distinct and multiplication by \(\bar F\) is injective in the entire Laurent polynomial ring over \(\mathbb F_\ell\).
There is no truncation and the basis change stays invertible.
Hence \(R\) has column rank \(n\) modulo every prime and its maximal minors have gcd one.

At level \(j\) the diagonal block still represents multiplication by \(a\).
Orthogonal projection onto earlier columns gives a residual \(aU\) with last coefficient of \(U\) equal to one.
Orthogonality of characters and the integrated logarithm inequality give \(\|aU\|_2\ge\exp(m(a)+m(U))\ge\exp(m(a))\).
Multiplying the distances and expanding the Gram determinant as squared minors gives the stated binomial loss.
The chosen minors multiply by block triangularity.
Each side length loses only \(e_k-d_k\), so the total logarithmic loss is \(O_F(qm^{p-1}\log m)\).
The \(r\) bottom levels and these boundary differences give \(s=O_F(m^p)\) and \(n\asymp qm^p\).

Projection of the relation space onto the rows of \(D_R\) is bijective, so the complementary columns form a quotient basis.
Their eventual full rank gives the required \(s\) rows and nonzero \(\Delta\).
From \(ER=0\) the normalized matrices are \((-B,I)\) and \(\binom{I}{B}\).
Expansion along identity entries gives complementary minors equal up to sign after normalization, hence proportional with factor \(\Delta/D_R\) before normalization.
The gcd calculation expresses that factor as an integral linear combination of minors of \(E\).
Its norm gives the lower bound \(\log|D_R|\) for the mean log modulus of \(\Delta\).

At each fixed \(q\), (2) bounds the complementary column norms on the smaller limit set, and (4) gives the upper bound \(\log(s!)+O_C(s\log q)\).
The ambient bounds in (4) may depend on the entire fixed list.
With polynomially bounded \(T\) and \(m=q^3T\), division by \(n\) now gives \(0\le m(a)=O((\log q)/q+(\log m)/m)\), proving (6) without any uniform bound on the coefficients of the \(P_j\).

### The missing branch and the exceptional fibers

The discriminant is nonzero by separability, so regular bases have full measure and are dense.
A missing simple root has a separating disk and a neighborhood whose product avoids the compact limit set.
The positive minimum of \(|F|\) on the boundary dominates the coefficient perturbation there for sufficiently close bases.
The count stays one, and factoring in \(Y\) shows that the normalized contour integral of \(YF_Y/F\) gives that root.
The uniform boundary separation permits smooth differentiation in every angular parameter.
The cutoff quotient extends smoothly by zero, has leading coefficient \(\phi\), and vanishes on the extracted limit set because all its points satisfy \(F=0\) and avoid the omitted branch on the support.

Integration by parts \(N>p+A\) times in a largest frequency coordinate bounds the uniform Fourier tail by \(O_N(m^{p-N})\).
The product of the normalized squared geometric sums has mass one and vanishing mass off every neighborhood of the identity.
Convolution therefore recovers a continuous difference uniformly and annihilates it when all coefficients vanish.
This proves (9) since \(|Y|\le M\) on the limit set.

Degree \(<r\) gives independence modulo \(F\) for the original box.
The translated supports fit in radius \(2m\), and the replaced block has entries \(\widehat\phi(\beta-\alpha)\) when \(\|\beta-\alpha\|_\infty\le m\) and zero otherwise.
Real \(\phi\) and symmetric truncation give a Hermitian block.
Absolute summability permits a fixed spacing \(L\) with off-diagonal row sums at most half the positive diagonal.
The largest coordinate of an eigenvector then gives the claimed eigenvalue bound, and expansion along the unchanged columns gives the determinant bound.
Here \(s=(2\lfloor m/L\rfloor+1)^p\), so \(s/n\to 1/(r(2L)^p)>0\), including \(r=1\).

The transformation multiplies every conjugate evaluation determinant by the same complex scalar.
Thus the lower bound is \(s\log(\widehat\phi(0)/2)\), while the upper limit at fixed \(m\) is at most \((p n-A s)\log m+O_A(n)\).
Fix \(c>0\) below the limiting fraction and then choose \(A\) with \(Ac>p+1\).
The bounds conflict for large \(m\), with the sequence limit taken separately at each size.
This excludes every missing regular root on the same extracted sequence.

The symmetric coefficient bounds now extend by density as (10).
If \(a\) has positive width in a coordinate, both extreme coefficients survive on almost every section.
Each has nonnegative log mean by integrality, so (6) makes both nonnegative differences between the section mean and the respective extreme log moduli vanish almost everywhere.
Applying the root formula from both ends puts all section roots on the circle after monomial removal.
Positive width then gives a common nonzero root of all coefficients by (10).
Over the fraction field of the other coordinates, a common nonunit Laurent factor would descend by Gauss's lemma and contradict the original irreducibility.
Clearing a one-variable Bézout identity therefore excludes such common roots outside a null set, including the case \(p=1\) with constant nonzero right side.
Thus \(a\) is a monomial with coefficient \(\pm1\), and division preserves integrality and irreducibility.
The degree is now constant everywhere.
Around any exceptional root, shrinking disks with zero-free boundaries preserve the positive count with multiplicity at nearby regular bases.
Closedness of the same limit set gives membership at the exceptional base, including repeated roots.

### Source scope

I found the cited local evidence sufficient for the stated uses.
I accepted the source statements at the indicated passages and checked the applications and local deductions without independently rereading the original books or papers.
The height uses Smy08, and the total log integral uses Den09 with the one-variable formula derived from Hay59.
Tonelli applied to the two parts suffices despite the repeated integration order in the preliminary Tao11 display.
The comparison with C904 uses its conventions only, and the use of C1020 is confined to the local contour calculation.
The input reviews below served to check those scopes after my initial findings.
This finding makes no Claim adoption or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1021_v3.md#origin) | I checked the role of the two polynomial conditions and the extent of the comparison with sparse presentations. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G1021_v3.md#statement) | I checked all hypotheses, the fixed subsequence, monicity, irreducibility and every limiting fiber in (1)–(3). |
| [Finding](#finding) | [Conjugate estimates](../../claims/Yin_C_G1021_v3.md#conjugates) | I checked compactness, (4), integrality, Galois descent and finiteness of the rational coefficients. |
| [Finding](#finding) | [Fixed relation](../../claims/Yin_C_G1021_v3.md#relation) | I checked (5), the box margin, the norm contradiction, factor selection and eventual quotient rank. |
| [Finding](#finding) | [Coefficient index](../../claims/Yin_C_G1021_v3.md#index) | I checked (6)–(8), the kernel in both bases, every prime, block volumes, complementary minors and both limits. |
| [Finding](#finding) | [Missing branch](../../claims/Yin_C_G1021_v3.md#branches) | I checked the smooth cutoff, (9), the sparse translations, the determinant and the contradiction at regular bases. |
| [Finding](#finding) | [Monicity and limits](../../claims/Yin_C_G1021_v3.md#monic) | I checked (10), both section equalities, common divisors and persistence through collisions. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) | I compared the embedding weights and integral normalization without using the sparse divisor conclusion. |
| [Finding](#finding) | [C1020 v4](../../claims/Yin_C_G1020_v4.md#motion) | I checked the simple-root integral by factoring on a separating circle and its parameter dependence. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the unit specialization of absolute height with degree normalization and complex pairs. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the splitting field, orbit weights and rational fixed field using Propositions 2.7 and 3.2, Theorem 3.10 and Remark 3.14. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for primitive products, localization, division and descent of common factors. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability normalization and logarithmic singularities. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, Laurent shifts and circle zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered formula (1.2) after removing any zero at the center and its boundary convention. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | I checked Theorems 1.7.15 and 1.7.21 for section integrals on finite tori and the display qualification. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict boundary inequality and multiplicity in Corollary 7.44 for simple and exceptional roots. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the recorded scope for the C904 conventions and Galois invariance of unique coordinates. |
| [Finding](#finding) | [R3132](Yin_R_G3132_v1.md#finding) | I checked the scope of the C1020 simple-root calculation and disk counts. |
| [Finding](#finding) | [R3136](Yin_R_G3136_v1.md#finding) | I checked the recorded one-root contour formula and the persistence of counts with multiplicity. |
