---
author: Yin
---

# Independent review of equal initial cyclic resultants in C910 v21

## Finding

I find the full argument of [C910 v21](../../claims/Yin_C_G0910_v21.md#statement) correct at its stated scope, with the small record identifications relying on the reported catalogue exhaustion.
Each displayed example is reproducible from the coefficients and exact arithmetic.
This finding covers the working file with SHA-256 `32E529C0427A05EA9E7F2B8DB8FDAF3007D0F9ABADF23703B19BF3CC950B216C`.
I completed the review at `2027-01-01T20:31` UTC.
I reviewed it for Sheng Yin as a separate Codex agent with no role in developing the proof.
I formed my initial findings from the candidate, the cited mathematical arguments and independent calculations on the coefficient data before consulting the selected input decisions, review findings and source inspections.
I received no proposer discussion or defense.
I checked the six fixed Claim inputs at the sections used below and confirmed their selected decisions and corresponding review coverage.
The relevant earlier findings cover the [specialized algebra](Yin_R_G3428_v1.md#finding), [separation criterion](Yin_R_G3434_v1.md#finding), [record comparison](Yin_R_G0562_v1494.md#finding), [power descent](Yin_R_G1890_v1.md#finding), [Frobenius argument](Yin_R_G2710_v1.md#finding), [module and orbit estimates](Yin_R_G0562_v1144.md#finding) and [block actions](Yin_R_G0562_v274.md#finding).
This is an intermediate proof review with no Task verdict.

### Products and complete fibers

Both reversing the resultant arguments and changing $x^n-1$ to $1-x^n$ in the root product have positive sign because the degree is even.
An inverse pair of evaluation points cancels the two monomial factors in $P$ and gives $F(s)^2$.
The singleton contributions are $F(2)$ and $(-1)^g F(-2)$.
The orders for $X^n+1$ are exactly $2j$ with $j$ dividing $n$ and $n/j$ odd.
These checks give (3), including the triangular divisions since the target prefixes are nonzero.
Any competitor with a zero in that prefix is excluded, and the tests impose no prior exclusion of torsion at other orders.

I reconstructed the traces by successively subtracting the highest powers of $X+X^{-1}$ from $X^{-g}P$.
Using integer Sylvester determinants with fraction-free elimination, I computed $C_m$ through 22 and both binomial resultants through 11 for all fourteen polynomials including the sign variants.
All displayed values agree, including the later separating readings.
For the even signed readings I evaluated the recurrence $T_{k+1}=YT_k-T_{k-1}$ with initial polynomials $2,Y$ at index $n/2$ on the roots of $F$ and multiplied the results.
For the odd ratios the same recurrence starts at $1,Y-1$ and uses index $(n-1)/2$.
This independently recovers the factors $(-1)^{g\deg\Psi_{2j}}R_j$ for $j>1$ and gives the signed list $(1,-3,1,1,1,9)$ at each of $L,L_1,L_2$.

For $A$ I enumerated all $4+4+8+8$ sign choices at the interior singleton nodes with the endpoints fixed.
The monic constraint leaves exactly the stated interpolation polynomial in each case.
Taking the resultant of $Y^2+Y-1$ with $12G$ reproduces all four rows of $144C_5$ in mask order.
Only mask one at $E$ accompanies the four original masks, and its correction is $2Y(Y^2-4)$.
The two values of $A_6$ are $-27,-1323$ and those of $B_3$ are $-1,-49$.

For $B$ I interpolated the three nodes, cleared denominators by forming $6G$, and recovered the coefficients of $36q_j$ by finite differences of the quadratic resultants.
Scaling by 36 is invertible modulo 101.
I eliminated rows for all 96 masks.
For each quartic trace I obtained rank three at mask zero and four elsewhere.
For $L$ I obtained rank twelve at mask zero and fifteen elsewhere.
For $L^-$ I obtained rank fourteen on masks zero and five and fifteen elsewhere.
The nonzero minors persist over the complex numbers.
The constant coordinate of a solution vector is one and its linear coordinates give every parameter, so nullities zero and one give the required exclusion and uniqueness.
At mask five for $L^-$ the parameters $(-2,2)$ in $G=J+HU$ give $V$.

For mask zero at $L$ I recovered the displayed quadratics with scale factors $4,5,6$.
Subtracting the third normalized expression from the first gives $v^2+v-2u$.
After substitution the first minus the second is $-v(v+5)(v-1)/2$.
All three listed solutions satisfy all three equations.
Consequently the fiber sizes in input order are $(2,1,1,1)$ for $A$ and $(1,1,3,2)$ for $B$, and the intersections are singletons.
In the finite free algebra of C910 v19 the parameters omit group two, whose squared value is the observed eigenvalue.
At fixed parameters the evaluations of distinct solutions are independent by polynomial interpolation, including in a nonreduced fiber.
This proves the claimed lower multiplicities at $L,L^-$ and the repeated root for the degree-20 pair.

### Catalogue, measure and irreducibility

I checked the 31 May 2026 full table identified by the Mos26 note, including its sign convention, physical line numbers and central coefficients.
The local table has SHA-256 `797A2B294BD36403BF5FD814922EC9B3E3F20C24096B2AE1281B416029470B9B`.
The only row through degree nine is 152 and the seven degree-ten rows are 154 through 160.
The decimal exponents of the tenth root-squaring coefficient sums in these eight rows are $110,73,88,93,104,106,112,116$.
Exact comparison with $(6/5)^{1024}$ using (4) leaves only row 154 below the cutoff.
For the traces of $E^-$ and $L$ I obtained alternating signs on the respective node lists $(-16,-14,-5,4)/8$ and $(-16,-15,-11,-4,8)/8$.
The original polynomials change from negative to positive across their stated exterior intervals.
These distinct interior traces and one exterior inverse pair exhaust each degree.
Sending any representative to the exterior root leaves all other pairs on the circle, so absolute values kill its exponent in a torsion relation.

I checked the two search ranges on page 9 of the MRW08 author manuscript.
The Mos26 header reports completeness below $1.3$ through degree 44.
MRW08 distinguishes the enumeration at 42 and 44 from the searches for degree minima through 54.
I accept exhaustion only through ten here and did not rerun the source searches.
An integer competitor below $1.3$ of positive logarithmic measure has a positive-measure irreducible factor of no larger measure, with unit leading and constant coefficients after discarding monomials.
Removing substitutions $X\mapsto X^k$ preserves measure by the root formula and decreases degree, and both variable signs are restored.
This justifies the strict records against all lower degrees and ties at the same degree.

For the other examples I used only the five indicated coefficient rows, applying $-X$ on lines 196, 223 and 228.
The degree-18 pair agrees even before squaring the ten primitive products and gives $(B_6(P_1),B_6(P_2))=(1,529)$.
The degree-20 pair agrees through $B_{11}=1331$ and gives $(A_1(Q_1),A_1(Q_2))=(-1,3)$ and opposite values of $D_2$.
The degree-12 pair agrees on both lists through six and gives $(A_7,B_7)=(1,169)$ and $(169,1)$ respectively.

I formed $T(X)T(-X)$ ten times, retaining the even coefficients with their indices halved at each step.
Even degree gives monicity and preserves every squared root with multiplicity.
The circle supremum bounds the multiplicative measure above by $S$, and the product expansion bounds $S$ above by $2^d M(P)^{1024}$.
I reproduced the exponents $110,265,73,206,362,130,83,97,95,104,92$ in table order and checked all three strict integer comparisons in the candidate.
They prove the bounds for the small pairs and exclude each extra record-fiber entry below $1.3$.

Every asserted reduction is relatively prime to its derivative.
I checked primality by trial division and computed the degrees of the greatest common divisors (gcds) with $X^{p^k}-X$ by modular powering for every $k$ through the reduced degree.
For each asserted irreducible reduction the first positive gcd degree occurs at the full degree and equals it.
For both degree-18 reductions the gcd degrees at $k=1,2,7,14$ are $2,4,16,18$.
For both degree-20 reductions they are $0,2,18,20$ at $k=1,2,9,18$.
Subtracting the contributions of proper divisors gives exactly the four cycle types.
The trace signs for $L,L_1,L_2$ are witnessed by $-1,3$, and those for $W$ by $1,-41/64$.
A real trace strictly inside $(-2,2)$ gives a negative quadratic discriminant in that real embedding, hence the required doubling of degree.

At a prime above each listed prime the distinct reductions identify the lifted Frobenius permutation on the actual roots.
Taking its seventh or ninth power leaves precisely a transposition.
Inversion preserves this two-element support and has no fixed point there, so the transposition flips one inverse pair.
Transitivity on traces transports the flip to every pair and gives transitivity on roots.
Positive measure then excludes torsion by irreducibility.
Dividing a torsion relation by its image under each flip isolates a power with twice the corresponding exponent, proving the stated independence.

### Tied strict records

For $d>10$ the common positive record measure has $M_*<M(L)<1.3$ and the strict Smyth bound applies.
If a power identified two conjugates, its field would have smaller degree.
The relative norm down to that field has positive logarithmic measure at most the original one since all extensions of a fixed embedding have equal absolute value on the root.
This contradicts strict decrease, even at equality of measures.

In a common splitting field the class of the exterior product is $[M_*]$ since complex conjugation preserves the exterior set and the real sign is torsion.
This class survives rationalization and is nonzero.
Restriction onto each individual Galois group is surjective, so the two irreducible spans coincide by their invariant intersection.
In the cited orbit estimate, $t\ge2$ active blocks give at least $(u/t)b^t$ images, and a single block off the coordinate lines gives at least $u\binom b2$ by the support or coordinate multiplicity count.
Both bounds exceed $2ub$ for sufficiently large $b$, which follows uniformly from the bound on $u$ at fixed $C$.
The second root must therefore lie on a conjugate coordinate line modulo torsion.

After conjugation and possible inversion the rational ratio is positive.
The two root stabilizers equal their respective class stabilizers and hence each other, giving the same degree-$d$ field.
Summing positive logarithmic parts over its embeddings forces the ratio to be one because both total logarithms are equal and positive.
Conversely the symmetric product in the proof gives integrality of each twist, and distinct embeddings stay distinct on it by the torsion-quotient exclusion.
All moduli are preserved, so each twist attains the strict record.
An embedding identifying two such twists fixes the original class and hence the field pointwise, proving injectivity.

Reciprocity and the same exclusion force any lift of inversion at $\alpha$ to invert the twisting root of unity.
The action on its cyclic group is abelian, so a supported double flip in the commutator forces order at most two.
In the oriented case each supported three-cycle is conjugate to its inverse inside the alternating factor for $b\ge5$, so its abelian image is trivial.
Transitivity on the selection then lets each selection stabilizer element be corrected by such a permutation to fix $\alpha$.
Thus the stabilizer fixes every twist scalar and $\mu(D)=\mu(K)$.
The index-two block action induces the stated involution, and the cyclotomic degree divides $2u$.

Finally full degree identifies the norms with $A_n$, and $A_{2n}=A_nB_n$ with no zero denominator gives exactly the union of index sets in the test.
Negation interchanges the odd readings and preserves the even ones.
Only real inverse pairs contribute negative signs to $P(1)P(-1)$, while nonreal exterior roots occur in pairs.
This gives the odd exterior-count conclusion and leaves the even case and additional oriented twists at the stated limits.
The comparison assumes equal minima before using the readings and gives no uniform Lehmer bound.

### Source scope

The cited source evidence supports the uses below at its recorded depth.
I checked the local table and the specified MRW08 page directly and used the cited inspections for the other external statements.
I did not independently audit the original external proofs or verify the local catalogue bytes against a remote copy.
The normalization retains the leading coefficient, natural logarithm, multiplicities and integrable circle zeros throughout.
The root sum is the local deduction from the centered Jensen formula with zero roots removed.
The argument uses exact integer root squaring and makes no use of floating-point enclosures.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0910_v21.md#origin) | I checked the scope of the comparison with the earlier separation criterion. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0910_v21.md#statement) | I checked the exact classes of competitors, measures, quantifiers and conclusions. |
| [Finding](#finding) | [Primitive products](../../claims/Yin_C_G0910_v21.md#products) | I verified both signs, division, signed recovery and evaluation multiplicities. |
| [Finding](#finding) | [Small records](../../claims/Yin_C_G0910_v21.md#records) | I checked the inference from the catalogue, root locations and independence. |
| [Finding](#finding) | [Negative binomials](../../claims/Yin_C_G0910_v21.md#minus) | I recomputed all interpolation masks and the order-five norms. |
| [Finding](#finding) | [Positive binomials](../../claims/Yin_C_G0910_v21.md#plus) | I checked the elimination, solutions and later readings for the quintic traces. |
| [Finding](#finding) | [Ranks](../../claims/Yin_C_G0910_v21.md#ranks) | I recomputed all modular ranks and checked the complex kernel argument. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0910_v21.md#examples) | I reconstructed the five source rows and verified all three pairs. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0910_v21.md#arithmetic) | I checked the determinant algorithm, squaring bounds and strict integer inequalities. |
| [Finding](#finding) | [Irreducibility](../../claims/Yin_C_G0910_v21.md#orbits) | I verified the reductions, real trace arguments, inversions and torsion tests. |
| [Finding](#finding) | [Equal measure](../../claims/Yin_C_G0910_v21.md#comparison) | I checked the common span, orbit bound, common field and twist bijection. |
| [Finding](#finding) | [Twists](../../claims/Yin_C_G0910_v21.md#twists) | I verified the commutator and selection arguments and the order restriction. |
| [Finding](#finding) | [Norm test](../../claims/Yin_C_G0910_v21.md#test) | I checked the two-way test, the parity assertion and the remaining limits. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and extent of the claim with the unrestricted question. |
| [Finding](#finding) | [C910 v19 observations](../../claims/Yin_C_G0910_v19.md#statement) | I checked the signed quantities and the observed root in (2). |
| [Finding](#finding) | [C910 v19 products](../../claims/Yin_C_G0910_v19.md#products) | I checked the trace conversion and every sign in (4). |
| [Finding](#finding) | [C910 v19 algebra](../../claims/Yin_C_G0910_v19.md#algebra) | I checked freeness, specialization and the multiplication operator omitting group two. |
| [Finding](#finding) | [C910 v19 separation](../../claims/Yin_C_G0910_v19.md#separation) | I checked the simple-root implication and its use as motivation. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked definition (9), irreducibility, reciprocity and the degree descent for powers. |
| [Finding](#finding) | [C901 v377 records](../../claims/Yin_C_G0901_v377.md#records) | I checked the record comparison and the signatures of the two inputs. |
| [Finding](#finding) | [J194 records](../../computations/programs/Yin_J_G0194/readme.md#records) | I checked the coefficient selection and root tests in the linked verifier and reproduced the needed comparisons independently. |
| [Finding](#finding) | [C984 v5 group](../../claims/Yin_C_G0984_v5.md#group) | I checked the mechanism for lifting a permutation and conjugating a single inversion. |
| [Finding](#finding) | [C901 v84 statement](../../claims/Yin_C_G0901_v84.md#statement) | I checked the common measure bound and the uniform growth of the block size. |
| [Finding](#finding) | [C901 v84 modules](../../claims/Yin_C_G0901_v84.md#modules) | I checked irreducibility for the signed coordinates and for the oriented quotient. |
| [Finding](#finding) | [C901 v84 orbit](../../claims/Yin_C_G0901_v84.md#orbit) | I checked the lower bound on the number of images off the root lines before the exterior-count estimate. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked the hypotheses for the two block actions and the degree of the selected field. |
| [Finding](#finding) | [C345 v274 cycles](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the supported double flips and pure alternating lifts on selections. |
| [Finding](#finding) | [C345 v274 fields](../../claims/Yin_C_G0345_v274.md#fields) | I checked the stabilizers, field inclusions and involution exchanging the selections. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I used the probability integral and natural logarithm from arXiv v1, §1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local one-variable deduction with the leading coefficient. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) and the treatment of boundary zeros on printed pages 3–4. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention in the inspection of §2. |
| [Finding](#finding) | [Bel17 cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the order factorization and integrality used to form the trace groups. |
| [Finding](#finding) | [Mos26 full list](../literature/Mos26/readme.md#complete-small-cores) | I used the 31 May 2026 list identified at revision 7e3798516710370a758e16eb5de6bccbee98bb6a and its reported exhaustion through the required degrees. |
| [Finding](#finding) | [MRW08 searches](../literature/MRW08/Yin_U001.md#mrw08-u001) | I checked §3 and Tables 2 and 3 of the November 2007 manuscript on page 9 against the recorded classification scope. |
| [Finding](#finding) | [Native coefficient table](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | I checked the header, date, headings and physical rows 152, 154–160, 162, 196, 201, 223 and 228. |
| [Finding](#finding) | [MV226 squaring](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | I checked the even-degree transform of version 1.0 at 25cfec7 and preservation of multiplicities. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the finite Galois, conjugate orbit and fixed field uses on pages 31, 37, 42 and 44–46. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the Frobenius action used to count irreducible degrees on pages 65–66. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked the deduction of integral monic factors from Lemma III.6.11 over the integers. |
| [Finding](#finding) | [The26b residue lift](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the hypotheses of Tags 09EC and 09ED in the 15 October 2026 snapshots for each splitting field. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold and exclusions in the published theorem on page 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I confirmed the scope of the inspection of pages 169–175 and the inapplicability of the endpoint caveat. |
| [Finding](#finding) | [Mil22 symmetric polynomials](../literature/Mil22/readme.md#symmetric) | I checked the integral coefficient argument using Theorem 5.36. |
| [Finding](#finding) | [Mil22 cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the order restriction using Lemma 5.9 and Theorem 5.10 over the rationals. |
