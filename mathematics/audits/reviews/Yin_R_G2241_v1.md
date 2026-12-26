---
author: Yin
---

# Independent proof review of small values of one integral polynomial at all conjugates of a record

## Finding

At 2026-12-26T21:45 UTC I completed an independent review for Sheng Yin of the entire working [C904 v298](../../claims/Yin_C_G0904_v298.md#statement).
The SHA-256 of the full file was `BC4ADA4B002DD00262538C124891284F8C64AAE2BD5C2AAFD94053A1ADFC5234`.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing the statement or proof.
I formed my initial findings from the candidate and the mathematical bodies of its inputs before checking the selected fixed input decisions, pertinent earlier findings and source evidence.
I received no proof-development discussion or author defense.

**I found no mathematical gap in either implication, the uniqueness assertions or the sharp lattice lemma.**
For every sufficiently late strict record in the stated sequence the classification is simultaneous in the cyclotomic field, the integral polynomial and the chosen root.
The estimates are independent of the conductor, the degree of the coefficient field and the degree of the interpolant.
This is an intermediate proof review.
It assumes a sequence with positive total logarithmic measures tending to zero and makes no Task decision.

### Records, relative degrees and denominators

Finiteness at bounded degree and multiplicative measure at most two forces \(d\to\infty\).
Below \(\log 2\) a zero root could be removed without changing the measure, and a nonzero constant coefficient has absolute value at most \(\exp(\mu)<2\).
A proper factorization would give a smaller-degree positive competitor by additivity and nonnegativity.
Thus the roots are nontorsion units.
Smyth's theorem applies once \(\exp(\mu)<\theta_0\), since neither zero nor one is a root.
For \(K=\mathbb Q(a)\) and \(J=\mathbb Q(a^k)\), \(k\ne0\), all extensions to \(K\) of a given embedding of \(J\) give the same modulus on \(a\).
For each embedding \(\tau\) of \(J\) this gives \(\sum_{\sigma\mid\tau}\log^+|\sigma a|=\log^+|\tau(N_{K/J}a)|\).
A proper \(J\) therefore gives a smaller-degree unit of positive total measure \(\mu/[J:\mathbb Q(N_{K/J}a)]\le\mu\), impossible even at equality.
This proves the degree assertion in (3) and excludes torsion quotients of distinct roots.

I checked Smy08, (1)–(5), and Delsinne's published pp. 981–984, including the displayed exponents and the outer inverse in Theorem 1.6.
The product is of individual absolute heights and the degree is over \(\mathbb Q^{\rm ab}\).
On any proper torsion translate some nontrivial character takes a torsion value, so independence implies a strict lower bound.
Substitution gives
\[
 (A_1,A_2)=(16,108),\qquad
 (\kappa_2(1),\kappa_2(2))=(48,69984),\qquad
 c_2(1)=2e^{16384},\quad c_2(2)=64e^{69657034752}.
\]
As \(E\subset\mathbb Q^{\rm ab}\), adjoining \(y_a=F(a)\) to \(\mathbb Q^{\rm ab}(a)\) costs no degree.
The denominator in (4) increases with \(D_{\rm ab}\ge1\), so replacing this degree by \(d\) weakens the lower bound.
For \(y_a\ne0\), (1) gives \(h(a)h(y_a)\le 1/(c_2(2)dL^\kappa)\), excluding independence even at the endpoint.

Since \(a\) is nontorsion, the exponent on \(y_a\) cannot vanish in a nontrivial relation.
Dividing by the gcd leaves the torsion factor \(y_a^{q_a}a^{-p_a}\) inside \(E(a)\).
Cross multiplication and nontorsion of \(a\) give uniqueness, including \(p_a=0,\ q_a=1\) for torsion outputs.
The inverse \(y_a^{q_a-1}\eta_a^{-1}a^{-p_a}\) is integral.
Thus the height of \(y_a\) is \(|p_a|\mu/(q_a d)\), also for negative \(p_a\), since a unit has mean log modulus zero.
Bézout gives \(z^{q_a}=\eta_a^{e_a}a\), so \(z\) is nontorsion of height \(\mu/(dq_a)\) and relative degree at most \(d\).
Rank one applied to \(z\) gives \(q_a<c_2(1)\mu L^{48}\), and applied to \(a\) it gives \(\mu>1/(c_2(1)L^{48})\) even if all outputs vanish.
In particular
\[
 q_a H < \frac{c_2(1)}{c_2(2)}L^{-69936}.
\]
Here the factor \(\mu\) cancels before any estimate on \(H\) alone.

### Invariant partitions, zeros and integral inverses

In (7) the point stabilizer lies in the block stabilizer, whose orbit of \(a\) is its block.
Consequently \(J\subseteq\mathbb Q(a)\) and its \(m\) embeddings index the blocks, even when \(J\) is nonnormal.
Averaging a row and multiplying by \(d\) counts every ordered crossing once.
The product basis of \(\mathcal O_J[a]\) has squared absolute embedding determinant \(|\operatorname{disc}J|^{d/m}\) times the product of the within-block absolute discriminants.
Passing to the sublattice \(\mathbb Z[a]\) multiplies this by the square of the index.
Cancelling the within-block terms proves (7), with the same normalized log norm in \(S\) and \(SE\).
The volume and covolume factors in v296 give \((\pi/4)^{r_2}m^m/m!\) for the lower bound on the square root of the discriminant.
Since \(2r_2/m\le1\) and \(2m/(m+1)\ge4/3\), the row costs at least \(\log(4\pi/9)>0\) for \(m\ge2\).
No restriction from sign interpolation on the discriminant primes is used.

Monic division over \(\mathcal O_M\) gives the whole product over the zero set as a divisor, since the remainder vanishes at more distinct roots than its degree.
At a nonzero output each factor divides a unit.
Any pair separated by a translated zero indicator therefore has cost zero, by invariance of \(c\) alone.
A nonempty proper zero set, even one orbit, contradicts (7) for the partition in (8).
Vanishing everywhere gives the zero class by division over \(\mathcal O_E\).

Otherwise evaluation over \(M\) diagonalizes multiplication by \(F\) and its determinant is a product of units.
The determinant lies in \(\mathcal O_E\) and its inverse in \(E\cap\mathcal O_M=\mathcal O_E\).
Applying the inverse matrix to one supplies an inverse in the quotient ring, including when \(P\) splits over \(E\).
The constant coefficient of \(P\) similarly makes \(X\) invertible already over \(\mathbb Z\).
No division by a root difference in the integral ring is required.

### Supported permutations and coefficient fields

Reciprocity and (3) make compression trivial and give two roots per label.
Dependence of two label representatives would force equal absolute exponents by their common positive height, hence a torsion product or quotient.
For \(\mu\le1\) the upper endpoint of C345 v966 (1) tends to infinity because \(L^{3/4}(\log(2L))^{1/4}=o(\log d)\).
I checked the order of constants flagged by R2187 and R2188.
The fixed text takes the uniform \(C_2\) first, then \(C_1=C_2\) and \(C_0\ge2C_2+1\).
In this application even the two-label count gives the required size estimate.
For a stabilizer orbit of size \(s\) off one label in its block, the first root image determines the orbit and the second has at most \(2s\) choices.
With \(J_2\le2ds\) and \(J_2\le d^2\), AV12, Corollary 1.6, yields
\[
 (\mu/d)^2\ge\frac{1}{2ds(67200L)^{36}},\qquad
 u=\frac{d}{2b}\le\mu^2(67200L)^{36}.
\]
Here \(s\le b\), and \(b\ge9\) eventually.
I use the independently reviewed alternating product in v966 on these actual labels.

If the sign kernel varies on one block, commuting with a three-cycle on mixed signs gives a double flip and conjugation gives all such flips in each block.
The fourth power of a lift of a three-cycle has order three, fixes all roots off the triple and has even sign parity on it.
Flipping its negative targets gives a pure cycle.
For blockwise constant kernel signs, supported lifts are unique since \(b>3\).
For the lifts of \((1\,2\,i)\) and \((1\,2\,j)\) the square of their product has kernel support at most four, hence is trivial.
This forces the same transport from \(1\) to \(2\) and gives the consistent orientations of v274.
Conjugation preserves the system of halves by uniqueness.
The resulting orbits in the two cases are respectively the full sets over the blocks and the halves, in all at most \(2u\).

With rightmost-first composition the product of the two indicated double transpositions is \((i\,k\,j)\), whose square is \((i\,j\,k)\).
Both double transpositions are available as products of pure cycles.
Conjugating \(\delta_{il}\) by \((i\,j\,k)\) gives \(\delta_{jl}\), and multiplying by \(\delta_{il}\) gives \(\delta_{ij}\).
Thus each required generator lifts by taking a commutator of arbitrary extensions of its two arguments.
Restriction to any cyclotomic subfield of \(M\) kills this commutator.
This fixes \(F\) and every \(\eta_a\), even when \(S\cap E\ne\mathbb Q\).
Uniqueness in (5) now transports the entire triple on each orbit.

### Reflected means and comparison across orbits

I checked (11) before any truncation to a first moment.
For \(|w_i|>1\) reflection gives \(z_i=1/\overline{w_i}\).
The mixed inside-outside pair gives equality in the normalized distance estimate.
On the same side, the disk identity applied to the two reflected points gives the lower bound, also at modulus one.
For \(0<t<1\) absolute convergence permits summing over all pairs.
Each diagonal costs at most \(B_t\).
The off-diagonal terms cost at most
\[
 N(N-1)s+2N(N-1)h(w)-\log|\operatorname{disc}P_w|,
\]
where \(P_w\) is the monic minimal polynomial.
Each \(A_i\) occurs \(2(N-1)\) times and the ordered distances already give the full absolute discriminant, a positive integer.
This proves (11) after division by \(N^2\), even for torsion units of degree \(N\ge d>1\).
The latter degree condition excludes a conjugate equal to one.

The identity \(|1-w_i|=A_i|1-z_i|\) and \(|1-z_i|\le t^{-1/2}|1-tz_i|\) give the one-point upper bound with cost \(h(w)+s\).
Cauchy–Schwarz uses the same weights \(t^\ell/\ell\) and their sum \(B_t\).
For \(x=1-t=L^{-200}\), eventually \(s\le x\), \(h(w)\le x\) and \(B_t/N\le200\log L/d\le x\).
Thus the upper bound is at most \(2x+\sqrt{800x\log L}\).
The lower bound follows from the integer norm of \(1-w\).
This gives an absolute constant in (10) without any upper bound on \(N\).

For differing slopes, \(U_D-1\) has an integral representative vanishing on all of \(D\).
At \(a\in C\) the unit \(w=U_D(a)\) satisfies
\[
 w^{q_C t_0}=a^{(p_C q_D-p_D q_C)t_0},
 \qquad t_0=\operatorname{ord}(\eta_C^{q_D}\eta_D^{-q_C}).
\]
The right side has degree \(d\) and is nontorsion, so \(N\ge d\) and \(w\ne1\).
Taking heights and dividing by \(q_C t_0\) gives \(h(w)=q_D|r_C-r_D|\mu/d\le2q_DH\), within (10) even if one slope vanishes.
Monic division gives the product of all the differences against \(D\) as a divisor of \(w-1\), with just one cost (10) for that orbit.

The classes of (8) are unions of whole orbits since \(G\) permutes the orbits.
For each outside orbit one separating translate works on all its members.
Only the row cost is transported, and (12) is applied anew to the original \(F\) at the translated roots.
Summing at most \(2u\) terms gives \(O(L^{-64}\sqrt{\log L})\) uniformly, contradicting (7) for any nonconstant coloring.
This establishes a common reduced slope without assuming common torsion.

### Short tensors and the strict cutoff

The normalized embedding pairing is real, and the squared product norm is the mean squared Hermitian length after applying each embedding to the second factor.
It is preserved by inclusion from \(E_m\) and by torsion multiplication.
Bell's degree and integer ring formulas hold for every positive \(n\).
For \(p^2\mid n\) the relative degree over \(E_{n/p}\) is \(p\).
Grouping integral powers of \(\xi_n\) by residue gives integral coefficients and uniqueness follows from that degree.
The \(p\) possible images over each base embedding cancel all mixed terms, proving (14).
Induction gives the minimum and permits only one nonzero coefficient below \(3/2\).

For \(m=n/p\) with \(p\nmid m\), Bézout expresses \(\xi_n\) as a product of powers of \(\xi_m,\xi_p\), both integral units.
The relative degree \(p-1\) gives exactly the nonidentity images of \(\xi_p\), including the redundant presentation for \(p=2\).
Subtracting the identity term from the full sum of squared lengths leaves the sum of squared differences over unordered pairs.
Division by \(p-1\) occurs only in the average of squared lengths, leaving all lattice coefficients integral.
If the largest multiplicity is \(s\), nonvanishing gives \(1\le s<p\), with at least \(s(p-s)\ge p-1\) unequal pairs.
For \(p\ge5\), all distinct entries cost at least \(p/2\), and intermediate multiplicities cost at least \(2(p-2)/(p-1)\ge3/2\).
Three distinct entries at \(p=3\) cost at least \(3/2\).
For \(p=2\) there is just the difference.
Below the cutoff subtracting the common entry therefore leaves a single term of unchanged norm to which induction applies, down to \(n=1\).
This also handles nonminimal conductors and arbitrary lattice rank.
The scalar \(1+\xi_5\) has squared norm \(3/2\), impossible for an integer times a root of unity.

I tested the simultaneous effects of ramification, overlap and a zero with \(\omega=\xi_3\), \(K=E=\mathbb Q(\omega)\), \(P=X^2+X+1\) and \(V=\omega-\omega^2 X\).
This tests the algebra and norm steps alone, outside the record hypothesis.
In inclusion and conjugation order the independent evaluation table is \(\operatorname{diag}(\omega-1,\omega^2-1)\).
Both diagonal entries are nonzero, so the tensor has rank two, and its squared norm is \(6/4=3/2\).
In the expansion for (15) its three coefficients \(0,1,-\omega\) have all three distances one.
Any decrease of this squared norm for three distinct entries would require a distance below one.
Here \((1-\omega)^2=-3\omega\), and normalizing the nonzero output to one would divide by \(\omega-1\), of field norm three.
The resulting coefficient \(\omega/(\omega-1)\) has field norm \(1/3\), and monic reduction rules out an integral alternative.
Adding one to the original \(V\) gives the unit outputs \(\omega,1\) and the pure tensor represented by \(-\omega^2(1+X)\).

### Returning to the order and checking both directions

The Vandermonde embedding gives a lattice on the power basis of \(\mathbb Z[a_0]\), with minimum at least one by the absolute norm.
Monic reduction identifies the quotient with the tensor product of this order and \(\mathcal O_E\).
Expanding the square in (16) gives the product pairing because the embedding indices are independent.
For each \(\tau\) extend it to \(g\) on \(M\), then use \(g^{-1}a\) as the input.
This proves \(V^\tau(a)=g(V(g^{-1}a))\) for every pair, with no simultaneous prescription on \(K\cap E\).

The integral inverses justify both signs of \(e,f\) in \(W=F^eX^f\).
Since \(ep+fq=1\), every entry of its table has modulus \(|a|^{1/q}\).
Since \(\log^+|a|\le\mu\), this gives \(\|W\|_n^2\le\exp(2\mu/q)<3/2\) once \(\mu<\tfrac12\log(3/2)\).
For the pure tensor \(v\otimes\xi\) given by (13), evaluation gives \(v^q=\eta_{a_0}^e\xi^{-q}a_0\).
Hence \(v\) is a nontorsion unit in \(K\), and its minimal polynomial has positive total measure \([\mathbb Q(v):\mathbb Q]\mu/(dq)\le\mu/q\).
Minimality also in degree \(d\) forces \(q=1\).

Now \(FX^{-p}\) has torsion entries throughout the table and squared norm one.
The second application of (13) gives the equality in the tensor ring itself, with \(Q(a_0)\in\mathbb Z[a_0]\) torsion by evaluation and the other factor a root of unity in \(E\).
Every \(Q(a)\) is a conjugate of \(Q(a_0)\).
Thus (2) gives height exactly \(|j|\mu/d\), proving necessity and sufficiency of the inclusive bound, also at \(j=0\).
The zero class has height zero everywhere.
Two exponents would give a torsion power of \(a_0\), so they agree.
After cancelling \(X^j\), comparing a nonzero coefficient of the two integer remainders forces the ratio of the two scalar factors to be rational and hence a sign.
A real embedding sends the order factor to a sign and injectivity forces that same sign in \(K\).

### Source completeness and limits

I found the cited statements and attributions sufficient for these uses.
I checked the relevant passages in Smy08, Smy71, Del09, AV12 and Bell's notes of 12 April 2017 against the source units.
I accept the external theorems at statement and applicability level.
I did not re-audit their original proofs, Delsinne's appendix or the classification results behind the reviewed permutation theorem.

Loxton, published pp. 70–71, credits Cassels and gives (2.4) with ordered pairs and \(2(p-1)\), and (2.8) with a primitive \(p^a\)-th root for \(p^a\Vert n\), \(a\ge2\).
In the latter case writing \(n=p^a h\) and \(hu+p^a v=1\) gives \(\xi_n=\xi_{p^a}^u\xi_h^v\).
Changing the basis to powers of \(\xi_n\) permutes the residues modulo \(p\) and multiplies the coefficients by roots of unity of \(E_{n/p}\).
I checked CMS10, arXiv:1004.0665v3, Definitions 2.0.1 and 2.0.2 on p. 4, Lemma 5.1.3 on p. 18 and reference 7 on p. 47.
The authors explicitly credit Cassels' Lemma 2 for \(\mathscr N(\alpha)\ge2\Rightarrow\mathscr M(\alpha)\ge3/2\).
A nonzero cyclotomic integer below that threshold thus needs just one summand.
These are scalar attributions only.
I did not inspect Cassels' original paper or infer priority for the vector lemma.

For the comparison in \(K\), the rank-two absolute product bound in AD99 has exponent \(2(3\cdot6^2-2)=212\), and \(H\mu L^{212}\to0\).
For a nonzero integer-polynomial value, division by a power of \(a_0\) stays in the order.
Divisibility of the record unit class by \(k>1\) would give a positive competitor of measure at most \(\mu/k\).
Thus the primitivity needed in C345 v336 holds, and \(s=1\) there for a twist already in \(K\mathbb Q^{\rm ab}\).
The tuple test in v281 assumes a degree range and linear independence, and v295 prescribes the values and limits label usage in its product extension.
The rank argument in v296 relies on the bound of eight for realizable signs.
The qualitative mean in v288 alone gives no \(o(1/u)\) estimate for a growing number of orbits.
The present proof gives no existence or energy estimate for a periodic point and no conclusion on the unrestricted Mahler gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v298 Question](../../claims/Yin_C_G0904_v298.md#origin) | The interpolation question and the distinction from the motivating application. |
| [Finding](#finding) | [C904 v298 Classification](../../claims/Yin_C_G0904_v298.md#statement) | All strict records sufficiently far along the sequence, all cyclotomic coefficient fields and both implications of (1)–(2). |
| [Finding](#finding) | [C904 v298 Rational powers](../../claims/Yin_C_G0904_v298.md#relative) | Power degrees, relative heights, strict constants, units and reduced denominators in (3)–(6). |
| [Finding](#finding) | [C904 v298 Crossing costs](../../claims/Yin_C_G0904_v298.md#cross) | The universal bound in (7), the translated partition (8), simultaneous zeros and inverses in the order. |
| [Finding](#finding) | [C904 v298 Supported actions](../../claims/Yin_C_G0904_v298.md#actions) | The size estimate (9), both sign cases and lifts fixing all cyclotomic subfields. |
| [Finding](#finding) | [C904 v298 Mean logarithm](../../claims/Yin_C_G0904_v298.md#norm) | The full series, discriminant and absolute uniform rate in (10)–(11). |
| [Finding](#finding) | [C904 v298 Comparing slopes](../../claims/Yin_C_G0904_v298.md#slopes) | The degree and height of the comparison unit, product divisibility and summation of (12). |
| [Finding](#finding) | [C904 v298 Short tensors](../../claims/Yin_C_G0904_v298.md#tensor) | Both prime steps of (13)–(15), integral coefficients, small primes and sharpness. |
| [Finding](#finding) | [C904 v298 Descent](../../claims/Yin_C_G0904_v298.md#descent) | All pairs in (16), both tensor applications, record minimality, converse and uniqueness. |
| [Finding](#finding) | [C904 v298 Comparisons](../../claims/Yin_C_G0904_v298.md#scope) | Earlier hypotheses, scope of the scalar attributions and the remaining limits. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | Minimum through degree \(d\), reciprocity and the degree of every nonzero power. |
| [Finding](#finding) | [C904 v296 Invariant partitions](../../claims/Yin_C_G0904_v296.md#cross) | Equation (4) for arbitrary invariant partitions and the direction of the index. |
| [Finding](#finding) | [C904 v296 Discriminant bound](../../claims/Yin_C_G0904_v296.md#degree) | Only the general volume argument for (6), without the sign restriction. |
| [Finding](#finding) | [C904 v296 Embedding table](../../claims/Yin_C_G0904_v296.md#tensor) | Power-basis identification and the double average in (7) adapted to \(E\). |
| [Finding](#finding) | [C904 v295 Root actions](../../claims/Yin_C_G0904_v295.md#actions) | Choice of representatives and the two systems of orbits. |
| [Finding](#finding) | [C345 v966 Alternating factors](../../claims/Yin_C_G0345_v966.md#statement) | Equations (1)–(3) with no compression and two roots per label. |
| [Finding](#finding) | [C345 v966 Orbit sizes](../../claims/Yin_C_G0345_v966.md#suborbits) | The two-label count, exponent 36 and the order of the absolute constants before (7). |
| [Finding](#finding) | [C345 v966 Product action](../../claims/Yin_C_G0345_v966.md#product) | Unique minimal partition and separate alternating factors acting on labels. |
| [Finding](#finding) | [C345 v274 Sign alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Reciprocal unit with bounded measure and no torsion quotient. |
| [Finding](#finding) | [C345 v274 Canonical halves](../../claims/Yin_C_G0345_v274.md#cycles) | Kernel dichotomy, uniqueness of supported lifts and transport of the halves. |
| [Finding](#finding) | [C904 v281 Pure lifts](../../claims/Yin_C_G0904_v281.md#action) | Fourth powers, correction of target signs and extension of embeddings. |
| [Finding](#finding) | [C904 v288 Qualitative mean](../../claims/Yin_C_G0904_v288.md#finite) | The vanishing mean (8) as a comparison only. |
| [Finding](#finding) | [C904 v271 Reflection](../../claims/Yin_C_G0904_v271.md#phases) | All moments after (4) over the rational base before specializing the radius. |
| [Finding](#finding) | [C147 v45 Discriminant energy](../../claims/Yin_C_G0147_v45.md#energy) | Equation (2) for the minimal polynomial in the nontorsion case. |
| [Finding](#finding) | [C345 v78 Small elements](../../claims/Yin_C_G0345_v78.md#statement) | Height range and record assumptions for the comparison over \(K\). |
| [Finding](#finding) | [C345 v78 Saturation](../../claims/Yin_C_G0345_v78.md#minimum) | Absolute product estimate and exclusion of a proper power by minimality. |
| [Finding](#finding) | [C345 v336 Twisted powers](../../claims/Yin_C_G0345_v336.md#statement) | Equation (1) for a nontorsion twist already in the abelian compositum. |
| [Finding](#finding) | [C345 v336 Primitivity](../../claims/Yin_C_G0345_v336.md#norm) | Exclusion of a divisible unit class at a strict record. |
| [Finding](#finding) | [C345 v336 Residual denominator](../../claims/Yin_C_G0345_v336.md#descent) | The case of relative degree one and divisibility by the torsion order. |
| [Finding](#finding) | [C904 v281 Tuple comparison](../../claims/Yin_C_G0904_v281.md#statement) | Rational function, prescribed product, independence box and degree hypotheses. |
| [Finding](#finding) | [C904 v295 Shift comparison](../../claims/Yin_C_G0904_v295.md#statement) | Separate shifts and signed powers after permutation at their stated ranges. |
| [Finding](#finding) | [C904 v295 Product comparison](../../claims/Yin_C_G0904_v295.md#products) | Label usage and height conditions for signed monomials. |
| [Finding](#finding) | [C904 v296 Sign comparison](../../claims/Yin_C_G0904_v296.md#statement) | Realizable signs for monic irreducible inputs and prescribed fields. |
| [Finding](#finding) | [C904 v296 Rank comparison](../../claims/Yin_C_G0904_v296.md#lattice) | Range two through eight where (9) excludes squared norm one. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Equations (1)–(5), natural logarithms, all embeddings, finite places and height zero at zero. |
| [Finding](#finding) | [Del09 U001](../literature/Del09/Yin_U001.md#del09-u001) | Published Theorem 1.6 and admissible constants on pp. 983–984 in dimensions one and two. |
| [Finding](#finding) | [Del09 conventions](../literature/Del09/Yin_U001.md#relative-obstruction-and-torsion-conventions) | Relative joint degree, torsion translates and product of coordinate heights on pp. 981–983. |
| [Finding](#finding) | [Del09 constants](../literature/Del09/Yin_U001.md#exact-positive-denominator-and-logarithmic-exponent) | Outer reciprocal, strict contrapositive and both numerical substitutions. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic degrees and full ring of integers on pp. 6–7, with no conductor restriction. |
| [Finding](#finding) | [Lox72 means](../literature/Lox72/Yin_U001.md#normalizations) | Equality of the conjugate mean square and the average in any containing cyclotomic field. |
| [Finding](#finding) | [Lox72 identities](../literature/Lox72/Yin_U001.md#prime-descent) | Published (2.4) and (2.8), normalization and attribution to Cassels. |
| [Finding](#finding) | [CMS10 scalar threshold](../literature/CMS10/readme.md#cassels) | Version 3, pp. 4, 18 and 47, including the precise credit to Cassels for Lemma 5.1.3. |
| [Finding](#finding) | [Smy71 source scope](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and applicability of the stated theorem to nonzero roots other than one. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold on p. 169 in the record reduction. |
| [Finding](#finding) | [AV12 U002](../literature/AV12/Yin_U002.md#product) | Corollary 1.6, p. 359, applied to two independent representatives in their joint field. |
| [Finding](#finding) | [Sut18 discriminant](../literature/Sut18/readme.md#discriminant) | Signature and volume normalization in Corollary 14.20 for the v296 bound. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Fixed dimension one and bounded continuous truncations in the qualitative comparison. |
| [Finding](#finding) | [AD99 U001](../literature/AD99/Yin_U001.md#ad99-u001) | Absolute product bound of Theorem 1.6 at rank two for the comparison in \(K\). |
| [Finding](#finding) | [AD99 exponents](../literature/AD99/Yin_U001.md#exact-selected-statement) | Joint degree and exponent 212 for the comparison at rank two. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | C933 v35, (9) and the equal-modulus norm argument for powers. |
| [Finding](#finding) | [R2236 v1](Yin_R_G2236_v1.md#finding) | C904 v296, ordered crossing product, discriminant constant and integral lattice norm. |
| [Finding](#finding) | [R2237 v1](Yin_R_G2237_v1.md#finding) | C904 v296, index direction, complex pairs and embeddings with overlapping fields. |
| [Finding](#finding) | [R2235 v1](Yin_R_G2235_v1.md#finding) | C904 v295, the actual root orbits and the common label partition. |
| [Finding](#finding) | [R2187 v1](Yin_R_G2187_v1.md#finding) | C345 v966, the dependence of \(C_0\) on \(C_2\), separate alternating factors and source limits. |
| [Finding](#finding) | [R2188 v1](Yin_R_G2188_v1.md#finding) | C345 v966, the compatible constants, two-label estimate and product on the actual labels. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | C345 v274, the sign kernel and intrinsic orientations. |
| [Finding](#finding) | [R2217 v1](Yin_R_G2217_v1.md#finding) | C904 v281, pure cycles and available double flips. |
| [Finding](#finding) | [R2226 v1](Yin_R_G2226_v1.md#finding) | C904 v288, truncation and the qualitative unit mean (8). |
| [Finding](#finding) | [R2177 v1](Yin_R_G2177_v1.md#finding) | C904 v271, ordered distances and the full reflected series. |
| [Finding](#finding) | [R1297 v1](Yin_R_G1297_v1.md#finding) | C147 v45, the discriminant and diagonal terms of (2). |
| [Finding](#finding) | [R562 v78](Yin_R_G0562_v78.md#record-field-restrictions) | C345 v78, the small-element comparison and the independent and dependent cases. |
| [Finding](#finding) | [R562 v336](Yin_R_G0562_v336.md#cyclotomic-radical-compression-review) | C345 v336, norm and torsion divisibility in the abelian compositum. |
