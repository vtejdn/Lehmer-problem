---
author: Yin
---

# Independent review of equal initial cyclic resultants in C910 v21

## Finding

At 2027-01-01T20:30 UTC I found no mathematical gap in the full [intermediate statement](../../claims/Yin_C_G0910_v21.md#statement) or its proof at the stated scope.
The identification of the four strict records uses the reported exhaustive catalogue through degree ten.
The large-degree classification concerns ties at a strict minimum and requires sufficiently large degree at each fixed upper bound on total logarithmic measure.
This finding gives no Task verdict.

I reviewed the working file `Yin_C_G0910_v21.md` with SHA-256 `32E529C0427A05EA9E7F2B8DB8FDAF3007D0F9ABADF23703B19BF3CC950B216C` for Sheng Yin as a separate agent in a fresh context.
I had no role in proof development.
I formed my initial findings from the candidate and the mathematical portions of its cited inputs with assessment histories and selectors withheld, including independent arithmetic from the coefficient rows.
I then checked the selected decisions, the relevant portions of their findings and bindings, and the cited source inspections.
I received no proposer discussion or author defense.

### From products to fibers

The root sum uses natural logarithms, probability arclength, multiplicities and the leading coefficient.
Removing any power of $X$ leaves the integral unchanged and the centered Jensen formula counts interior zeros with integrable boundary singularities.
The trace recurrence has unit leading coefficients and gives a bijection of monic trace polynomials with the indicated monic reciprocal polynomials, including repeated roots and traces at the endpoints.
Both the switch of resultant arguments and the switch from $x^n-1$ to $1-x^n$ have positive sign by even degree.
The singleton evaluation points contribute $F(2)$ and $(-1)^g F(-2)$.
The other points pair inversely, cancelling the powers of $X$ and squaring the trace values.
The orders for $X^n+1$ are exactly $2j$ with $j$ dividing $n$ and $n/j$ odd.
This proves (3), including zero factors.
Every competitor in a listed fiber has the same nonzero prefix, so division works through its last reading even if the competitor has other torsion roots.

In the signed version each primitive group of order $2j$ with $j>1$ contributes $R_j$ with sign $(-1)^{g d_j}$ for $d_j=\deg\Psi_{2j}$.
The factor at $-1$ accounts for the odd normalization by $D_1$.
Thus the signed values recover the individual $R_j$ and conversely.
In the free algebra of v19 the parameters omit the group at zero and the multiplication operator uses $F(0)^2$.
The basis survives specialization because the spanning monomials become independent over the formal branch field and the parameter ring embeds there.
Distinct coefficient points give independent evaluations by polynomial interpolation, including in a nonreduced fiber.
Each evaluation is a left eigenvector at the common value, giving lower bounds on multiplicity without an assumption of simplicity.

### Exhaustive calculations at the two degrees

For the negative binomials the $g$ interpolation nodes fix the monic polynomial for each interior sign choice.
I recomputed all 24 cases by evaluating the resultant of $12G$ against $Y^2+Y-1$.
In the order $E,E^-,L,L^-$ the masks retaining the initial absolute value are respectively $\{0,1\},\{0\},\{0\},\{0\}$.
The extra interpolation changes the trace by $2Y(Y^2-4)$.

For the positive binomials the three prescribed values leave exactly the multiple of $H$ shown in the proof.
I checked the three scaled quadratic differences for $L$ by their values on the six nonnegative integer pairs of total degree at most two, which determine a quadratic.
Subtracting the third from the first gives $2u=v^2+v$.
Twice the first minus twice the second after substitution gives $-v(v+5)(v-1)$.
All three candidate pairs satisfy all three original equations.

I recomputed the ranks for all 96 masks over $\mathbb F_{101}$ using values of the row polynomials on the integer simplex of total degree at most $h+2$.
I verified that the monomial evaluation matrix was invertible there, so this change of columns preserves rank.
For each degree-eight input the rank was three at mask zero and four elsewhere.
For $L$ it was twelve at zero and fifteen elsewhere.
For $L^-$ it was fourteen at masks zero and five, and fifteen elsewhere.
The interpolation denominators are invertible modulo 101, so these ranks give lower bounds over the complex numbers.
The constant entry normalizes a solution column and the linear entries recover the point.
Thus nullity at most one allows at most one solution, and full rank excludes all solutions.
The three solutions just checked cover the remaining mask at $L$, and $V$ realizes mask five at $L^-$.
The common eigenvalue is nine in each degree-ten fiber, with multiplicity at least three for $L$ and at least two for $L^-$ in their respective specializations.
Intersecting the two fibers at each input leaves just that input.

### Catalogue, exact measures and examples

I read the [native Mos26 table](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) at the cited header, date, headings and coefficient rows.
The full list dated 31 May 2026 at revision `7e3798516710370a758e16eb5de6bccbee98bb6a` reports completeness below $1.3$ through degree 44.
The separate optimality range through 54 concerns minima.
I used the exhaustion only through ten and did not repeat the underlying enumeration.
Any integer polynomial with $1<M<1.3$ has an irreducible factor of positive logarithmic measure and no larger measure or degree.
After removing zero roots the leading and constant coefficients have absolute value one.
The primitive list excludes substitutions $S(X^k)$ with $k\ge2$ and retains one variable sign.
Descending through substitutions preserves irreducibility of the smaller polynomial and its measure, and both signs preserve degree and measure.
This accounts for all competitors of smaller or equal degree.

I independently checked the record comparison specified in [J194](../../computations/programs/Yin_J_G0194/readme.md#records).
The only row through nine is line 152, and among lines 154 through 160 only 154 falls below $6/5$ by integer root squaring.
For $E^-$ the trace signs at $-2,-1,0,1$ alternate starting positive.
For $L$ they alternate at $-2,-3/2,-1,0,1$ starting negative.
These account for three and four unit pairs respectively.
I obtained negative and positive signs at the respective lower and upper exterior endpoints in the claim.
Reciprocity supplies the inverse and exhausts the degree in each case.
Transitivity sends any chosen representative to the exterior root, so absolute values in a torsion relation isolate its exponent.
Variable negation preserves this argument.

I reconstructed the five coefficient halves from lines 196, 201, 223, 228 and 162 with the indicated substitutions and inverted the trace expansion by binomial coefficients.
I used exact Sylvester determinants for all 14 displayed polynomials including the three sign changes, with primitive orders through 22 and both binomials through 11.
All displayed lists and individual values agree with the calculations and with (3).
In particular $E,E_1$ separate at $A_6$ and $B_3$.
For $L,L_1,L_2$ all six signed primitive values agree, $B_7$ first distinguishes $L_1$ and $B_8(L_2)=58081$.
The values at $A_1$ and $A_3$ distinguish the other entries from $L$ as stated.
The pair $L^-,V$ agrees on $B$ through ten, then gives $-1,-529$.
Their $A_1$ values are $1,5$.

For $P_1,P_2$ even the ten unsquared products agree, with $C_7=-7$.
I found $A_{11}=7,3703$ and $B_6=1,529$.
For $Q_1,Q_2$ the signs differ at $R_2,R_4,R_8$ only through eleven, yielding identical $B$ data, opposite signed second observations and multiplicity at least two at $Z=1$.
Their $A_1$ values are $-1,3$.
For $W,W^-$ both prefixes agree through six, and the seventh readings exchange $1$ and $169$.

The determinant routine is valid because the distinct modulus roots diagonalize multiplication by evaluation.
For each of ten squarings I multiplied $T(X)$ by $T(-X)$ and kept the even coefficients.
The final polynomial has multiplicative measure $M^{1024}$, bounded above by its coefficient sum $S$ in absolute values.
Expansion bounds $S$ by $2^d M^{1024}$.
I reproduced the exponents $110,265,73,206,362,130,83,97,95,104,92$ in table order and checked all three extreme integer inequalities.
They put every additional fiber member above $1.3$ and every polynomial in the three example pairs strictly between $1.18$ and $1.27$.

### Irreducibility and relations

I checked primality by trial division, squarefreeness by derivative gcd and the degrees by successive Frobenius powers modulo each polynomial.
The degrees of the gcd with $X^{p^k}-X$ count the roots in orbits of length dividing $k$.
I obtained a single factor for $E,E_1,V$ modulo two, for all seven specified traces modulo two and for the trace of $W$ modulo three.
Gauss's lemma applies after clearing denominators because the integer targets are monic.
For the three quintic traces I obtained $-1,3$ at $-2,0$, and for the sextic trace $1,-41/64$ at $-2,-3/2$.
A real trace root in $(-2,2)$ makes the inverse quadratic irreducible over its real field, doubling the degree.

At $727,31,29,139$ I obtained the two rows of degrees $1,1,2,7,7$ and the two rows of degrees $2,9,9$ in the given order.
Integral roots reduce distinctly and the finite residue fields are separable, so the lifted Frobenius has those cycles.
The seventh or ninth power leaves a single transposition whose support is stable under fixed-point-free inversion.
Trace transitivity moves that swap to each inverse pair, proving root transitivity.
Positive measure then excludes any torsion root.
Dividing a torsion relation by its image under each swap forces the corresponding doubled exponent to vanish.
This gives independence for every choice and excludes equal positive powers of distinct roots.

### Ties at large strict records

For $d>10$ strict decrease gives $1<M_*<M(L)<1.3$ for both records, even using $L$ simply as an integer competitor.
The strict threshold in Smyth's theorem applies to each irreducible unit.
The norm descent in C933 v35 applies separately at each strict decrease.
If a power lowered the degree, the equal moduli above each embedding of the power field would give a lower-degree norm of positive measure at most the minimum, including the possible repetition factor from the norm's own field.
This rules out a torsion quotient of distinct conjugates.
These deductions require no assumption that a shrinking sequence exists.

The two rational class spaces embed in the common splitting field modulo torsion after tensoring, since inclusion preserves torsion relations.
The exterior product is real by conjugation and differs from $M_*$ only by a sign.
Its nonzero class belongs to both spaces.
Restriction onto each splitting group is surjective by extension of embeddings, so irreducibility turns this intersection into equality.
In C901 v84 the even flips separate coordinate lines in the first case.
In the oriented case strict minimality forces the lower-degree block products to be torsion and the supported alternating factors act on distinct sum-zero summands permuted transitively.
The neutral-conjugate qualification concerns a separate exterior-count consequence.

For $t\ge2$ active blocks there are at least $u/t$ supports and $b^t$ choices on each.
For one active block away from the coordinate lines the sign choices and support counts, or the positions of equal entries in the sum-zero model, give at least $\binom b2$ images per block for large $b$.
Distinct entries in the latter model give $b!/2$ images.
Thus the orbit bound exceeds $2ub$ once $b>5$ in the applicable range, reached uniformly since $u\ll_C(\log(3d))^{212}$.
The class of the second root has at most $d$ images, hence lies on a rational coordinate line.
Conjugation and inversion give positive integers $r,s$ with $s[\beta]=r[\alpha]$.
Each root stabilizer equals its class stabilizer, so the two fields coincide.
Summing positive logarithmic parts over all their embeddings gives $s\,m(Q)=r\,m(P)$, forcing $s=r$ and a twist in $D$.

Conversely for $\zeta$ of order $k$ the polynomial $\prod_{P(x)=0}(X^k-x^k)$ has integral coefficients by symmetry and vanishes at $\zeta\alpha$.
Distinct embeddings remain distinct on the twist by torsion separation, preserving full degree and every modulus.
An embedding identifying two twists must fix $\alpha$ and therefore $D$, proving injectivity.
Every automorphism inverting $\alpha$ inverts the twist by reciprocity and torsion separation of its record.
It therefore inverts $\zeta$ as well.
The action on $\langle\zeta\rangle$ is abelian, so a supported double flip in the commutator forces $\zeta^2=1$.
In the oriented case each supported three-cycle has trivial abelian image by conjugacy to its inverse.
Transitivity on the selected half then lets each element of its stabilizer be matched on $\alpha$ by an element fixing $\zeta$.
Their quotient fixes $D$ pointwise, giving $\mu(D)=\mu(K)$.
An automorphism inverting $\alpha$ exchanges the two halves, so its restriction to $K$ is the nonidentity element of the quadratic group over the block field.
Cyclotomic degree gives $\varphi(k)\mid 2u$, and bounded degree and bounded integral coefficients give finiteness.

Full degree identifies the norm with $A_n$ and nontorsion permits division by it for $B_n$.
Thus the union of the two indicated index sets is necessary and sufficient, also for comparing two twists by equating their norms.
Negation exchanges the two odd readings and preserves the even ones.
Only real inverse pairs contribute negative signs to $P(1)P(-1)$, and each contributes one exterior root while nonreal exterior roots occur in pairs.
This proves separation at one for odd exterior count.
The even-count question and extra oriented twists remain open at the proposed short length.

### Source scope and qualifications

The cited local inspections support the statements and conventions used here.
I used the recorded edition and passage checks without a fresh audit of the original source proofs.
The explicit root sum is the deduction from Hay59 recorded under Den09, and the resultant sign uses the product convention made explicit in the JT26 inspection.
The Graeffe calculation uses only the integer identity, outside the floating-point and powered-minimal-polynomial issues in MV226.
The constant endpoint in the Smy71 coefficient lemma is absent from the theorem application.
I found no unresolved source issue affecting this proof.

I checked the six fixed Claim selections and compared the relevant findings and bindings after my initial checks.
[R3428](Yin_R_G3428_v1.md#finding) and [R3434](Yin_R_G3434_v1.md#finding) cover the signed products and specialized algebra of v19.
Algebraicity there is over the data field, and this proof uses explicit distinct points to establish multiplicities.
[R1890](Yin_R_G1890_v1.md#finding) covers strict descent and [R562 v1494](Yin_R_G0562_v1494.md#finding) retains the external catalogue qualification.
[R2710](Yin_R_G2710_v1.md#finding) originally qualified the approximation construction in C984 v5 on two other inputs.
Only its group argument is used here with independently checked finite reductions.
[R562 v1144](Yin_R_G0562_v1144.md#finding) and [R562 v274](Yin_R_G0562_v274.md#finding) cover the block actions, orbit count and orientation fields at the fixed interfaces used above.
My review reaches those interfaces and does not repeat the full earlier derivation of the canonical partition.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0910_v21.md#origin) | I checked the comparison with the simple-root criterion and the record action. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0910_v21.md#statement) | I checked both complete fibers at each input, the three example pairs and the large-record quantifiers. |
| [Finding](#finding) | [Primitive products](../../claims/Yin_C_G0910_v21.md#products) | I checked (3), nonzero prefixes, signed recovery and the evaluation multiplicities. |
| [Finding](#finding) | [Finite records](../../claims/Yin_C_G0910_v21.md#records) | I checked the degree cutoff, root intervals and independence at the four records. |
| [Finding](#finding) | [Negative binomials](../../claims/Yin_C_G0910_v21.md#minus) | I checked all interpolation masks, the fifth-order norms and the additional polynomial. |
| [Finding](#finding) | [Positive binomials](../../claims/Yin_C_G0910_v21.md#plus) | I checked the quadratic system, all its signed solutions at the specified values and the extra readings. |
| [Finding](#finding) | [Complex fibers](../../claims/Yin_C_G0910_v21.md#ranks) | I checked all modular ranks and the kernel bounds for complex solutions. |
| [Finding](#finding) | [Example pairs](../../claims/Yin_C_G0910_v21.md#examples) | I checked the substitutions, primitive data, collisions and distinguishing readings. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0910_v21.md#arithmetic) | I verified the determinant formulas, all eleven exponents and the exact cutoffs. |
| [Finding](#finding) | [Root orbits](../../claims/Yin_C_G0910_v21.md#orbits) | I checked the reductions, real traces, Frobenius powers and independence arguments. |
| [Finding](#finding) | [Equal measures](../../claims/Yin_C_G0910_v21.md#comparison) | I checked the common module, orbit size, equal fields and both directions of (1). |
| [Finding](#finding) | [Roots of unity](../../claims/Yin_C_G0910_v21.md#twists) | I checked inversion, the commutator argument, the stabilizer and the order restriction. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0910_v21.md#test) | I checked the norm criterion, (2), parity and the remaining questions. |
| [Finding](#finding) | [C910 v19 observations](../../claims/Yin_C_G0910_v19.md#statement) | I matched the observation convention and the root of the characteristic polynomial in (2). |
| [Finding](#finding) | [C910 v19 products](../../claims/Yin_C_G0910_v19.md#products) | I checked the trace recurrence and the signs and divisor recursion of (4). |
| [Finding](#finding) | [C910 v19 algebra](../../claims/Yin_C_G0910_v19.md#algebra) | I checked the free specialization omitting group two and multiplication by the squared value at zero. |
| [Finding](#finding) | [C910 v19 separation](../../claims/Yin_C_G0910_v19.md#separation) | I checked the simple-root hypothesis of the contextual recovery result. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and the degree of every power. |
| [Finding](#finding) | [C901 v377 inputs](../../claims/Yin_C_G0901_v377.md#statement) | I identified the two defining polynomials and the qualification on their record status. |
| [Finding](#finding) | [C901 v377 comparison](../../claims/Yin_C_G0901_v377.md#records) | I checked the primitive catalogue argument and the two root counts and intervals. |
| [Finding](#finding) | [C984 v5 group argument](../../claims/Yin_C_G0984_v5.md#group) | I checked the passage from residue permutations to individual inversions and torsion relations. |
| [Finding](#finding) | [C901 v84 hypotheses](../../claims/Yin_C_G0901_v84.md#statement) | I matched strict minimality, bounded total logarithmic measure and the uniform block bound. |
| [Finding](#finding) | [C901 v84 modules](../../claims/Yin_C_G0901_v84.md#modules) | I checked both representations and irreducibility under the common field action. |
| [Finding](#finding) | [C901 v84 orbit count](../../claims/Yin_C_G0901_v84.md#orbit) | I checked the bound away from coordinate lines for one and several occupied blocks. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked applicability to reciprocal units with distinct classes and the commutator conclusion. |
| [Finding](#finding) | [C345 v274 supported cycles](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the supported alternating action and its transitivity on each half. |
| [Finding](#finding) | [C345 v274 fields](../../claims/Yin_C_G0345_v274.md#fields) | I checked the coefficient stabilizer, degree, involution and least-degree descent. |
| [Finding](#finding) | [J194 comparison](../../computations/programs/Yin_J_G0194/readme.md#records) | I independently checked the catalogue counts, rational threshold and root tests specified by the verifier. |
| [Finding](#finding) | [Mos26 catalogue](../literature/Mos26/readme.md#complete-small-cores) | I checked the 31 May 2026 list, its completeness range, sign convention and all cited rows. |
| [Finding](#finding) | [MRW08 enumeration](../literature/MRW08/Yin_U001.md#mrw08-u001) | I checked the November 2007 manuscript audit on primitivity and the separate range of the search in Section 3 on page 9. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I matched natural logarithms and probability measure in arXiv v1, Section 1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, zero roots and boundary zeros. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) on pages 3 and 4 of Part I in the TIFR edition. |
| [Finding](#finding) | [JT26 convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention recorded for arXiv v1, Section 2. |
| [Finding](#finding) | [Bel17 cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked factorization by order and integrality from the 2017 notes on pages 3 and 6 through 7. |
| [Finding](#finding) | [MV226 squaring](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | I checked the even-degree identity at version 1.0, revision 25cfec7, Sections 2(g), 3 and 11. |
| [Finding](#finding) | [MV226 limits](../literature/MV226/Yin_U001.md#mv226-project-use-boundary) | I checked that the source qualifications leave the exact identity available. |
| [Finding](#finding) | [Hun74 contents](../literature/Hun74/readme.md#primitive-products) | I checked the use of Lemma III.6.11 over the integers for monic rational factorizations. |
| [Finding](#finding) | [Mil22 Galois action](../literature/Mil22/readme.md#finite-splitting-field) | I checked splitting fields, fixed fields and conjugate orbits in the Kea Books edition, Chapters 2 and 3. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked Frobenius over the prime field on pages 65 and 66. |
| [Finding](#finding) | [The26b residue map](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the 15 October 2026 inspections of Tags 09EC and 09ED for a finite Galois extension and separable residue field. |
| [Finding](#finding) | [Smy71 strict inequality](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I matched the algebraic integer hypotheses and the strict multiplicative threshold on page 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the extent of the published proof inspection on pages 169 through 175 and its endpoint qualification. |
| [Finding](#finding) | [Mil22 symmetry](../literature/Mil22/readme.md#symmetric) | I checked integral coefficients using Theorem 5.36 over the integers. |
| [Finding](#finding) | [Mil22 degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 for the order of a root of unity in the coefficient field. |
