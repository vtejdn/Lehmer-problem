---
author: Yin
---

# Independent review of all roots over the unit torus in C1021 v3

## Finding

I found no gap in the proof of (3) and the all-fibers conclusion under the stated hypotheses, including (1) and (2).
One infinite subsequence and one monic irreducible polynomial work for the entire torus.
The limit set from this subsequence contains every root, including repeated roots, and the sequences of conjugates realizing different points may differ.
The assertion concerns limits of simultaneous conjugates along further subsequences.
This intermediate review makes no Task assessment.

I completed this review at 2027-01-01T03:01 UTC as an isolated Codex reviewer delegated for Sheng Yin, the record author.
I took no part in developing or repairing the proof.
I checked the entire 333-line working text of [C1021 v3](../../claims/Yin_C_G1021_v3.md#statement), the first 23,028 bytes before the subsequent assessment, with SHA-256 `B3B2417BFB28D49CABB20DFA53BAE0BA18A754C147B82031F92B2AF35638DAC0`.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then checked the relevant decisions, review scopes and source evidence.
I used no development dialogue, author defense or prior verdict to establish the result.

### Conjugates and the first determinant

For each index take the splitting field over $\mathbb Q$ of the product of the coordinate minimal polynomials.
Uniform automorphisms give each distinct conjugate of a coordinate the same weight by equality of the stabilizer coset sizes.
Each base unit has absolute norm one, so the mean of the absolute value of its log modulus is twice the mean of the positive part of its log modulus.
Thus all base moduli approach one in probability, also after any extraction.
Compactness gives a nonempty compact torus limit set and uniform bounds by each fixed norm plus $\epsilon$ on sufficiently late conjugates sufficiently close to the torus.
A contrary sequence would have a limit violating one of these bounds.
Any chosen row has the same marginal law after the common random automorphism.
The union bound for a fixed number of rows and a global upper bound off the good event give (4), even for moving rows and a zero norm by taking $\epsilon$ down to zero.

For a fixed integral list, a nonzero minor is an algebraic integer since inverse unit coordinates are integral.
Its mean conjugate log modulus is nonnegative.
If ranks drop infinitely often, fix a maximal independent sublist and an extra column along a subsequence.
Rank zero already gives a fixed vanishing column.
Uniqueness and permutation of all rows make the expansion coefficients Galois fixed.
For a reduced coefficient $a/b=u/v$ obtained from a moving minor, integers $h,k$ with $ha+kb=1$ give $v/b=hu+kv$.
This nonzero algebraic integer has some conjugate of modulus at least one.
At that embedding the fixed bounds for $u,v$ bound both $|a|$ and $b$, so a further infinite subsequence fixes the rational relation.

In (5) the base displacement in each coordinate is at most $u$ times the largest absolute displacement of an exponent of $H$ from $\lambda$.
The interior margin absorbs it, and additivity of lexicographic order gives the unique last term $Z^\alpha Y^j$ with coefficient one.
The complex substitution has determinant one at every row configuration, with its coefficients held fixed.
For $\|H\|_{\mathcal K}<\rho<1$ the interior average log bound is $q\log\rho/(2t)+O(1)$.
The boundary fraction $O(q/m)$ contributes at most $O(q^2/m)$ per column on average.
With $m=q^3$ the negative term dominates $\log(n!)/n=O(\log q)$.
Fixing such a $q$ before varying the tuple rules out infinitely many full ranks by the norm bound on the original determinant.

### Division and the second determinant

Clearing base monomials preserves vanishing at units.
A fixed irreducible rational factor vanishes infinitely often, and eventual base avoidance forces its $Y$ degree $r$ to be positive.
Its primitive integral representative $F$ has content one up to units over $\mathbb Q[Z^{\pm1}]$ by irreducibility before localization.
The primitive product lemma gives irreducibility over $\mathbb Q(Z)$ and justifies division back in the Laurent ring.
Indeed, for a nonzero Laurent polynomial divisible by $F$ over $\mathbb Q(Z)$, write its quotient as a scalar in that field times a primitive polynomial.
The product of the primitive part and $F$ is primitive, so the scalar has no nonunit denominator in $\mathbb Q[Z^{\pm1}]$.
A further rational relation coprime to $F$ in that field would give a nonzero base relation after clearing a Bézout identity.
Consequently any fixed integral list independent modulo $F$ has full evaluation rank eventually by the preceding rational dependence test.
The same subsequence works throughout, with a threshold allowed to depend on the list.

For the measure bound, remove the lowest power in the first variable on each nondegenerate section.
The one-variable formula bounds the section mean below by the log modulus of its leading coefficient.
The positive part is bounded, so the integral of the negative part on the section is bounded above by a constant minus that log modulus.
Induction on the remaining variables and Tonelli give integrability, with exceptional coefficient zero sets null by the same section argument.
Iteration gives the lexicographic bound for complex coefficients and hence $m(a)\ge0$ for the integral leading coefficient.

The increase of at least $T$ at a lower level absorbs shifts of at most $T/3$ for the basis change and $2T/3$ between exponents of $F$.
The change is unit triangular over the integers.
For a multiple of $F$, coordinate extremes of the top coefficient add because the extreme slices multiply in a domain.
This forces the multiplier support into $J_j$ and validates descending subtraction in (7).
Distinct multiplier monomials remain independent after multiplication modulo each prime, even if $a$ disappears or the degree falls, since the full primitive $F$ survives in the Laurent domain.
Thus the maximal minors of $R$ have gcd one.

On a top block each successive residual has polynomial $aU$ with last coefficient of $U$ equal to one, so $m(aU)\ge m(a)$.
Orthogonality identifies its coefficient norm with the torus two-norm, which dominates $\exp m(aU)$ by the log inequality applied to its normalized squared modulus.
The Gram expansion gives the binomial loss in (8), and the chosen blocks multiply by triangularity.
Each side of $J_j$ loses just the corresponding fixed width of $a$ from $I_j$, giving $O_F(m^{p-1})$ lost rows per level in addition to the first $r$ whole levels.
The rows selected for the block minors give an invertible minor $D_R$, so the complementary basis vectors are independent in the quotient by the columns of $R$.
For fixed $q$ their evaluations admit a nonzero minor $\Delta$ at every sufficiently late index.
With $ER=0$, normalization to stacked blocks $I,B$ and horizontal blocks $-B,I$ leaves the same minor of $B$ up to sign for every complementary pair.
Undoing normalization and combining the minors of $R$ to obtain one makes $\Delta/D_R$ an algebraic integer even for changing evaluation rows.

Thus $\log|D_R|$ is bounded above by $\log(s!)+O_C(s\log q)$ via (4) and (2).
Here $m=q^3T$, $T$ can be chosen polynomially bounded, $n\asymp qm^p$ and $s=O_F(m^p)$.
After division by $n$ the upper bound is $O(\log q/q)$ and the loss in (8) is $O(\log m/m)$.
Both vanish, proving (6).
The tuple limit precedes growth in $q$, so large coefficients of the fixed $P_j$ cause no uniformity problem.

### Missing roots and exceptional fibers

Write $K'$ for the limit set after extraction.
All its points satisfy $F=0$ by rationality and continuity.
Separability over $\mathbb Q(Z)$ gives a nonzero discriminant even if $F$ splits over a larger field.
A missing simple root over a regular point has a disk and a base neighborhood whose product misses $K'$ by closedness.
On the boundary the change in the polynomial is smaller than the positive minimum modulus there after shrinking the neighborhood.
The enclosed count stays one and integrating $YF_Y/F$ with factor $1/(2\pi i)$ picks out that root by simple fractions.
The uniform boundary gap permits smooth angular differentiation.

The supported quotient in the proof vanishes on all represented sheets and has top coefficient $\phi$, also when $r=1$ or the local fibers are empty.
Decay of order greater than $A+p$ by integration by parts gives (9) after summing frequencies and using bounded $Y$.
The product of the displayed one-dimensional kernels has unit mass and concentrates at the identity, proving the required Fourier uniqueness by uniform continuity.
The $Y$ degrees below $r$ guarantee eventual full rank for each fixed box.

The replaced block has entries $\widehat\phi(\alpha-\beta)$ when the difference lies in the cutoff and zero otherwise.
Symmetric truncation preserves Hermitian symmetry and can only reduce the off-diagonal absolute row sums.
For fixed sufficiently large $L$, the eigenvalues are at least $\widehat\phi(0)/2$ and $s/n$ tends to $1/(r(2L)^p)$.
The shifts fit in the doubled box, and the unchanged identity columns reduce the transformation determinant to the replaced block.
The same complex transformation multiplies every conjugate evaluation determinant by the same scalar.
The mean log lower bound is therefore at least $s\log(\widehat\phi(0)/2)$.
For $s/n\ge c>0$ the upper bound is at most $(p-Ac)n\log m+O_A(n)$.
Choosing $Ac>p+1$ before increasing $m$ contradicts the lower bound and excludes every missing regular root.

All roots above regular points are now bounded by $M$, so the elementary symmetric bounds give (10) on a dense set and continuity extends them everywhere.
If $a$ has positive width in one coordinate, almost every section retains both extremes.
The differences of the section mean from each extreme log modulus are nonnegative and have integral zero by (6) and integrality of the two extreme coefficient polynomials.
The root formula for the section and its reversal forces every root after removing the lowest power to have modulus one.
Positive width gives at least one such root shared by all coefficients by (10).
A common nonunit in the one-variable Laurent ring over the fraction field of the other variables would descend by primitive factorization.
Such a factor contradicts the content of $F$, and the section variable is a Laurent unit.
Clearing denominators in a Laurent Bézout identity thus gives a nonzero polynomial in the remaining variables that would vanish almost everywhere.
For $p=1$ the same contradiction concerns a nonzero rational constant.
Thus $a$ is a single monomial with coefficient $\pm1$ by (6).
Division preserves integrality and irreducibility and gives a monic polynomial everywhere.
For each remaining root, shrinking disks with root-free boundaries retain their positive total root counts at sufficiently close regular points by the same strict comparison.
Closedness of $K'$ gives the root itself.

### Source scope

I checked [the C904 v309 decision](../../claims/Yin_C_G0904_v309.md#decision-rational-divisors) and [the C1020 v4 decision](../../claims/Yin_C_G1020_v4.md#decision-conjugate-angles) and the corresponding scopes in [R2861](Yin_R_G2861_v1.md#finding), [R3132](Yin_R_G3132_v1.md#finding) and [R3136](Yin_R_G3136_v1.md#finding).
Only the integration and embedding conventions and the local contour calculation enter here.
I checked these directly without importing a sparse presentation theorem or an angular estimate.

I checked the statements in the cited local source records and their applicability to this proof.
I checked the one-variable deduction from centered Jensen with the leading coefficient retained and boundary zeros allowed.
The centered formula and boundary argument in Hay59 suffice despite the electronic display issue, and Tao11 Theorem 1.7.15 applied to nonnegative parts supplies both integration orders despite the duplicated order in Theorem 1.7.21.
I found no unresolved source issue affecting this proof.
I did not re-audit the original books or papers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1021 v3 context](../../claims/Yin_C_G1021_v3.md#origin) | I checked the role of the height conventions and the limits of the recurrence motivation. |
| [Finding](#finding) | [C1021 v3 statement](../../claims/Yin_C_G1021_v3.md#statement) | I checked all tuple hypotheses, the complex coefficients in (1) and integral coefficients in (2), and the common subsequence for (3) and all fibers. |
| [Finding](#finding) | [Conjugates](../../claims/Yin_C_G1021_v3.md#conjugates) | I checked (4), moving rows, norm bounds and stabilization of rational dependence. |
| [Finding](#finding) | [Fixed relation](../../claims/Yin_C_G1021_v3.md#relation) | I checked (5), the first growth comparison, factor selection and eventual quotient rank. |
| [Finding](#finding) | [Coefficient index](../../claims/Yin_C_G1021_v3.md#index) | I checked (6)–(8), primitive division, modular independence, complementary minors and growth after the tuple limit. |
| [Finding](#finding) | [Missing branch](../../claims/Yin_C_G1021_v3.md#branches) | I checked the local quotient, (9), translation density and the determinant comparison on the extracted set. |
| [Finding](#finding) | [Monicity and limits](../../claims/Yin_C_G1021_v3.md#monic) | I checked (10), both section equalities, the common-root contradiction and exceptional multiplicities. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) | I compared normalized Haar integration and the counting of both embeddings in each complex pair. |
| [Finding](#finding) | [C1020 v4](../../claims/Yin_C_G1020_v4.md#motion) | I checked the separating circle and simple-root integral for the local branch only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the unit specialization of absolute logarithmic height in the recorded v2 normalization. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked finite splitting fields, the rational fixed field and the conjugate orbit in the 2022 edition. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content identity in Lemma III.6.11 and its use for descent and localization. |
| [Finding](#finding) | [Den09 U001 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and probability Haar convention of the preprint in Section 1. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the audit's deduction of the root sum and the invariance under monomial shifts. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with the zero at the origin removed and the boundary convention retained. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | I checked the preliminary edition's Tonelli statement for section bounds and iterated logarithmic integrals. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict boundary hypothesis and multiplicity count of Corollary 7.44 for both uses. |
