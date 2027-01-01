---
author: Yin
---

# Height and differential charge for radicals of products of conjugates

## Finding

I found no mathematical gap in (A) through (E) or in the stated consequences of [C995 v3](../../claims/Yin_C_G0995_v3.md#statement).
The discriminant obstruction holds uniformly for the specified multipliers and radicals without assuming the global spectral inequality.
The proof gives no lower bound of the required size for $S(T)$ on arbitrary shrinking records and no general choice of a power meeting the small charge test.

At 2027-01-01T08:22 UTC I completed this isolated independent review for Sheng Yin, the human record author.
I was a fresh-context Codex reviewer with no part in developing the proof.
The SHA-256 of the entire working file I reviewed, including the scope section, was `3D368F4BC6B9BB3E41C865026D2FC5CCBA1438C442DB457D158BE88A0808E47E`.
I formed my initial findings from the candidate and the relevant mathematical arguments of its fixed inputs with assessment histories withheld.
I then compared the applicable decisions, review findings and local source evidence at the interfaces below.
I received no proof-development discussion or author defense.
This is a review of an intermediate result and gives no Task verdict.

### Records and the action on the roots

Removing a monomial factor at zero preserves the circular mean, and Jensen's interior corrections cancel precisely the negative root logarithms.
The logarithmic singularities at circle zeros are integrable, and the term $\log|A|$ survives even for a constant.
For a primitive integer minimal polynomial this total equals the degree times the absolute height, including the finite places.
The bounded coefficient set at measure at most $\log 2$ gives attainment and forces the degrees of shrinking records to diverge.
A zero root or proper factorization would yield a positive competitor of smaller degree, and below $\log 2$ the two extreme coefficients have modulus one.
Smyth's strict threshold gives eventual reciprocity.
For a putative power degree drop, the extensions of any embedding of the power field have the same modulus on the root.
The relative norm therefore has positive total measure at most $\mu$ in smaller degree, contradicting strictness.

Power degree preservation excludes torsion quotients of distinct roots, and reciprocity makes the opposite classes exactly the inverse pairs.
The traces separate these pairs, so their monic integral minimal polynomial has degree $n=d/2$.
The compressed degree remains $d$ and the label multiplicity is two.
The canonical block theorem applies at ceiling one, including $u=1$.
For two labels in one block the joint degree is at most $2d(b-1)$ because the first root stabilizer preserves that block.
The two classes are independent since proportionality and equal positive height would identify the labels.
The curve estimate in C901 v150 thus gives $16\mu^2(29920\log(8d))^{36}\ge d/(2(b-1))>u$.
Consequently $b=d/(2u)\ge d^{2/3}$ eventually, uniformly at this ceiling.

A lift of a supported three-cycle has fourth power acting only on the three pairs, with sign product one there.
In the inversion case double flips remove the remaining signs, also after changing representatives since the symmetric difference of a set and its image has even size.
In the oriented case the supported lifts preserve the selected half, and a general conjugation can reverse the whole half on transport.
Commuting a three-cycle with a flip on a moved and a spare letter produces a flip on the moved letter and its successor.
Together with perfection of the alternating factors this proves perfection of $J$.

The abelian intersection $L\cap E$ is fixed by $J$, which also fixes $B$.
A basis of $EBL\cap\mathcal S$ over $EB$ lies in one finite solvable Galois extension of $EB$ since $EBL/EB$ is finite and finite composita preserve solvability.
Restriction to the intersection kills $J$, so every element lifts fixing $\mathcal S$.
Rational conjugation preserves $EB$ and the family defining $\mathcal S$, hence $\mathcal S$ is normal.
In the signed basis invariance under double flips forces every coefficient to vanish.
In the oriented case each half product has degree at most $2u<d$ and measure at most $2ub\,h(\alpha)=\mu$, so strictness forces torsion.
The rank $ub-u$ makes the block sums a basis for the relations, and invariance forces the coefficients of sum zero on each block to be constant and hence zero.
Thus $[y]\ne0$ excludes $y$ and $x=cy$ from $\mathcal S$.
The action on $[y]$ is determined by the rational coefficients $e_i/r$ for every choice of lifts.
Averaging kills this class, so the product of the images of $x$ is $c^{|J|}$ times torsion.
Subadditivity gives $h(c)\le h(x)$ without a degree, height or integrality bound on $c$.

### Local comparison and the torsion threshold

In the first-order ring, changing a representative by $\xi U$ changes the derivative by $-\theta(U)$.
Expansion in the square-zero ideal gives additivity and the product rule modulo integral elements, with zero derivative class on $\mathbb Z_p$.
Division by a unit is well defined there.
Thus $\lambda$ takes products to sums and inversion to negation.
Multiplication by a nonzero signed integer $k$ shifts a negative valuation by $\ell_p(|k|)$ until the class vanishes, proving (1) with truncation.
A zero exponent contributes zero charge.

I checked the comparison in JT26b at the normalization $\nu(p)=\log p$.
The distinct fractional valuations of the first $e$ powers of a uniformizer give the integral power basis over the unramified ring, where $e$ is the ramification index.
The trace pairing with the reversed basis divided by $A_\pi'(\pi)$ is triangular with unit diagonal by interpolation, and the unramified trace pairing is unimodular.
For the spectral comparison the unramified coefficients lift integrally using the prime-to-$p$ roots of unity of the residue field and uniqueness of the algebraic lift.
Modulo $p$ the numerator $A_\pi(\langle\pi\rangle)$ and $\xi$ both have tilt valuation $\log p$, since the numerator reduces to the $e$-th power of the lifted uniformizer.
Their quotient in $A$ evaluates to a unit.
Expanding the lifted equation therefore gives $\nu(\partial\pi)=-\nu(A_\pi'(\pi))$ for this representative.
Expansion of $U(\pi)$ gives (2), including zero derivative and $e=1$.
The local expression respects valued isomorphisms and the common algebraic lift gives invariance under extension.
The $[N_v:\mathbb Q_p]$ embeddings at each place give (3), field independence and finite support since unramified places contribute zero.

For (B) the equal valuations select the same integral chart even at zero valuation.
Writing $t=wt'$ gives a representative of $t'\partial w$ of valuation at least $-\max(j_v(z),j_v(z'))$ up to an integral error.
Taking valuations before subtracting $\nu(t')=|\nu_v(z)|$ avoids dividing a congruence by a nonunit.
Inversion preserves the unit charge.
The positive and negative finite valuation parts are bounded by $h(z^{-1})$ and $h(z)$ respectively.
This gives (4) and (5) by conjugacy, and in (6) the valuation cost $2h(c)$ combines with $h(y)\le h(x)+h(c)$.

Both translated cyclotomic polynomials reduce to the leading monomial and have constant term of valuation $\log p$.
The translated root has valuation $(\log p)/e$, forcing full ramification and degree $e$.
Differentiation gives the charges $(p-2)\log p/(p-1)$ and $(k-1)\log 2$ in (7), including $k=2$.
At other primes raising to the order leaves charge unchanged and yields one.
Every torsion quotient of order above two has a power of odd prime order or order four, so its global charge is at least $(\log 3)/2$ by (1).
By (5) this forces $J_0(x)+h(x)\ge\tau$.
Below $\tau$ only $x$ and $-x$ can occur in the torsion class, giving $f\le2$ even over $E$.
The powers yielding $1$ and $-1$ are rational and outside the spectral test.

### One denominator before choosing a prime

The product $\gamma$ over the finite torsion class of $E$-conjugates has class $f[x]$ and height $f h(x)$.
Fixing $EL(c)$ fixes $[x]$ and permutes these factors, hence fixes $\gamma$.
Normality of $\mathcal S$ permits a finite Galois $L_0/\mathbb Q$ inside it containing $c$ and the finitely many coefficients from $E$ needed for $\gamma\in L_0L$.
Then $z=\gamma/c^f$ is a torsion multiple of $y^f$ and a global unit, even for nonunit $c$.
Its nonzero class $f[y]$ has fixed component zero in C971 v1 and the group over $L_0$ contains $J$.
The first difference cancels $c^f$ exactly, so the double differences have height at most $4f h(x)$.

I checked the descent of the actual elements in C971 v1.
Successive flips meeting only at $i$ retain $4q_i[a_i]$, and the two cycles meeting only at $i$ retain $(q_i-q_k)([a_i]-[a_l])$.
The perfect subgroup on the remaining $b-1$ or $b-2$ positions fixes the resulting class and acts trivially on torsion, so the torsion multiplier is a trivial character.
This subgroup adjusts any stabilizer of the retained roots to fix the auxiliary roots, using spare letters for permutation and flip parity.
In the oriented case fixing $a_i$ already preserves its half.
The adjusted automorphism commutes with both differences on the two generating fields, and the first difference of its quotient on $z$ is torsion since the relevant coordinates agree.
The second kills that torsion.
This places the elements in $\mathbb Q(a_i)$ and $\mathbb Q(a_i,a_l)$ respectively.
A fractional coefficient on $[a_i]$ in its own field would yield, after subtracting its floor, positive measure below $\mu$ through degree $d$.

In the oriented case transitivity on halves and on ordered pairs transports all differences to one pair field.
For their least common denominator $s$, the integers $s$ and all $s(q_i-q_k)$ have gcd one.
Bézout gives a unit of class $([a_i]-[a_l])/s$ there.
The orbit over $a_i$ consists of the other $b-1$ roots in its half, so the norm has class $b[a_i]/s$ and primitivity gives $s\mid b$.
This unit and an $s$-th root of $a_i$ are independent because a relation on two positions cannot be a nonzero block sum.
Their joint degree is at most $D=sd(b-1)$ and the sum of their heights is at most $3\mu/(sd)$.
More than $D$ monomials through degree $N=\lceil\sqrt{2D}\rceil$ give a plane curve defined over $\mathbb Q$ by selecting an irreducible factor over $\mathbb Q$ through the point.
Its homogenization bounds the degree of definition by $N$ and independence excludes every proper torsion coset.
Amoroso and Viada in ambient dimension two and curve dimension one give the lower bound $1/(N(29920\log(4N))^{18})$ for the projective height, which is at most the height sum.
Using $N\le2\sqrt D\le2d^{3/2}$ gives $sd\le36\mu^2(b-1)W_d^{36}$ and hence $us\le18\mu^2 W_d^{36}$.

Here $Q=s$ suffices because the integers $m_i=s(q_i-q_{i_I})$ represent $s[z]$ by the vanishing block sums.
C971 uses $2s$ for a further equivariant construction that is unnecessary here.
The $b-1$ ratios at fixed numerator have common height and their product has class $b[a_i]$, so each height is at least $b\mu/((b-1)d)$.
Rational scaling of heights follows by clearing denominators.
The double difference bound now gives $g\le4Q f h(x)d/\mu\le72f h(x)d\,\mu W_d^{36}/u$.
In the inversion case $4q_i$ is integral and $|q_i|\mu/d\le f h(x)$.
Negating one exponent and inverting its representative breaks any nonzero constant block when needed.
With $Q=4$ this gives $g\le8f h(x)d/\mu\le32f h(x)d W_d^{18}$ by (8) and $u\ge1$.
In both cases a nonzero difference exists, the residual factor is torsion in $E$, and $g$ is fixed before $p$ varies.
Below $\tau$, $72f h(x)<36\log 3$ and $\log(8d^{3/2})\le2\log(3d)$ give both remaining estimates of (C).

### Three positions and simple discriminant primes

For each prime a nonzero difference attains the valuation of the gcd.
The supported pure cycle fixes $c$ and $\xi_0$ under a lift over $\mathcal S$.
Subtracting the cycled exponents gives (10) with sum zero, so after division by $g$ at least two are units modulo $p$, also for $p=2$.
The third may vanish.
The power in (10) is a global unit, hence so is $x/\sigma x$.
Applying (B) to $x,\sigma x$ and (1) to the quotient charges the finite valuation cost just once in (11), independently of $fQ$.

Restriction from the finite normal field is onto the group on $L$.
After the target block is fixed, two unused positions correct parity in transporting any ordered triple to any other.
This gives a uniform ordered triple of positions even when its signs are correlated or its monomial has fewer than three nonzero exponents.
For $t\ge\ell_p(g)$ the two disjoint choices of a marked position above $t$ with the other two at most $t$ have combined probability $2F_b(s)$ in a block with $s$ positions above $t$.
The numerator counts $2s(b-s)(b-s-1)$ ordered triples out of $b(b-1)(b-2)$, giving zero for $s=0,b-1,b$.
The selected term has valuation strictly below $-(t-\ell_p(g))$ and the others have valuation at least that threshold.
Individual inversions only negate the logarithmic derivatives, so cancellation is impossible on this event.
Integrating the translated tail gives $J_p(R)$.
The upper bound in (11) is uniform in the chosen cycle, so summing over primes and dividing by two gives (D) by (4).

For odd $p$ dividing $\operatorname{disc}T$ exactly once, multiplication by $T'$ has determinant of valuation $\log p$ and nullity one after reduction.
The kernel dimension equals the degree of the reduced gcd, so there is exactly one double residue and all other residues are simple.
The colliding pair is Galois stable locally.
Its sum is in $\mathbb Z_p$, and its squared difference is $p$ times a unit in $\mathbb Z_p$ since every other difference is a unit.
The difference is a quadratic uniformizer, and the two affine expressions with slopes $\pm1/2$ give charge $(\log p)/2$ by (2).
Simple traces have zero charge by their unit derivatives.
The integral factor $1-a_i^{-2}$ in the trace derivative gives at least the trace charge upstairs.
Only simple residues at $2$ or $-2$ can add charged positions, so the total is at most four even when the collision occurs at a branch value.

For $s\le4$ the bound $(b-s)(b-s-1)\ge (b-4)(b-5)$ gives $F_b(s)\ge \rho_b s/b$.
At $p\nmid g$ there are at least two counted positions up to $(\log p)/2$ with the upper endpoint omitted.
The contribution is at least $\rho_b\log p/n$ since $ub=n$.
The product of the discarded distinct primes divides $g$, with the empty product when $g=1$.
Nonnegativity gives the positive part, and the two cases at $\tau$ give (A), including equality at the threshold.
As $\rho_b\to1$ and $\log G_d/n\to0$, a fixed margin above $\kappa$ suffices because $\log 2>2/3$ and $\log 3>1$ give $\kappa<1/4<\tau$.

### Dense blocks and scope

For a pair of units the image of the difference of the logarithmic derivatives vanishes modulo $\{\nu\ge-t\}$ exactly when the quotient charge is at most $t$.
This quotient of additive groups is well defined for $t\ge0$ since the subgroup contains all integral elements.
Conditionally on the block and the image half, the pair is uniform among ordered distinct positions.
Reversing the half negates both images and preserves equality.
The number of equal ordered pairs is $\sum_j r_{p,I,j}(t)(r_{p,I,j}(t)-1)$, including the cases of a single class and of all singletons.
Integrating the complementary probability from $\ell_p(q)$ gives (E) by (1) and (3), even where (D) vanishes for dense support.
No positive power of this nontorsion ratio can be a rational unit.
Its powered height is at most $2q\mu/d$, so one integer $q\le Cd$ working at all primes costs at most $4C\mu$ in twice the height.

For squarefree absolute polynomial discriminant the missing prime two costs at most $(\log 2)/n$ and the field discriminant divides the polynomial discriminant by the squared index formula.
The lattice bound for $r_2$ complex places gives $\sqrt{|\Delta|}\ge(\pi/4)^{r_2}n^n/n!$.
Using $2r_2\le n$ and integral comparison for $\log(n!)$ yields $S(T)\ge2+\log(\pi/4)-o(1)$ as claimed.

### Source evidence and limits

The cited local source inspections suffice for the stated uses.
I used the recorded editions and checked the applications, including the local comparison argument, without a fresh inspection of the original papers or a new proof audit of the general height theorem or the classification inputs behind the block theorem.
For C995 v1, C995 v2 and C971 v1 the text before assessment history with LF endings and one final newline reproduces the respective digests in R2840, R2849 and R2629.
The fixed-record pencil list of v2 supplies context only.
For the conditional comparison in C1022 v9 the local term is $-j_v$ at negative truncated valuation and nonnegative otherwise, and $2h_2\le2h+\log 2$ gives the stated $\kappa$.
The global premise in Ope26w remains unverified here.
The review establishes the obstruction at the indicated input interfaces without resolving the unrestricted Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C995 v3 Spectral question](../../claims/Yin_C_G0995_v3.md#origin) | I distinguished the conditional height test from the arithmetic obstruction. |
| [Finding](#finding) | [C995 v3 Uniform bounds](../../claims/Yin_C_G0995_v3.md#statement) | I checked all hypotheses, normalizations, quantifiers and conclusions (A) through (E). |
| [Finding](#finding) | [C995 v3 Local rules](../../claims/Yin_C_G0995_v3.md#local) | I checked the representatives, power rule, local comparison, averages and (B), including (4) through (6). |
| [Finding](#finding) | [C995 v3 Torsion quotients](../../claims/Yin_C_G0995_v3.md#torsion) | I checked both ramified families, order four and the strict threshold for the class size. |
| [Finding](#finding) | [C995 v3 Supported permutations](../../claims/Yin_C_G0995_v3.md#action) | I checked survival over the solvable closure, signs, fixed classes and the multiplier height. |
| [Finding](#finding) | [C995 v3 Clearing denominators](../../claims/Yin_C_G0995_v3.md#descent) | I checked descent of representatives, both denominator choices and the uniform constants in (C). |
| [Finding](#finding) | [C995 v3 Three positions](../../claims/Yin_C_G0995_v3.md#triples) | I checked the prime-dependent cycle, the fixed gcd, ordered triple counts and integration in (D). |
| [Finding](#finding) | [C995 v3 Simple discriminant primes](../../claims/Yin_C_G0995_v3.md#simple) | I checked the collision, branch residues, four-position bound and losses in (A). |
| [Finding](#finding) | [C995 v3 Oriented ratios](../../claims/Yin_C_G0995_v3.md#pairs) | I checked equality at the threshold, common signs, exact ordered counts and (E). |
| [Finding](#finding) | [C995 v3 Consequences](../../claims/Yin_C_G0995_v3.md#scope) | I checked the squarefree estimate, dense blocks and the common power condition. |
| [Finding](#finding) | [C995 v1 Relative cost](../../claims/Yin_C_G0995_v1.md#statement) | I matched the exceptional field and monomial classes at $K=E$. |
| [Finding](#finding) | [C995 v1 Relative actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked pure lifts and survival over finite normal subfields of $\mathcal S$. |
| [Finding](#finding) | [C995 v1 Fixed space](../../claims/Yin_C_G0995_v1.md#classes) | I checked (2) for nontorsion radicals and exclusion of $cy$ from $\mathcal S$. |
| [Finding](#finding) | [C995 v1 Class product](../../claims/Yin_C_G0995_v1.md#compression) | I checked the finite orbit over $E$ and the height identity in (7). |
| [Finding](#finding) | [C995 v1 Double differences](../../claims/Yin_C_G0995_v1.md#differences) | I checked the field of the unit and the height bounds after cancelling the multiplier. |
| [Finding](#finding) | [C995 v2 Pencil hypotheses](../../claims/Yin_C_G0995_v2.md#statement) | I compared the fixed record and the two restricted torsion products. |
| [Finding](#finding) | [C995 v2 Range of the list](../../claims/Yin_C_G0995_v2.md#limits) | I checked the dependence on the record for context only. |
| [Finding](#finding) | [C971 v1 Relative descent](../../claims/Yin_C_G0971_v1.md#statement) | I matched the finite Galois base, supported action and zero fixed component. |
| [Finding](#finding) | [C971 v1 Actual representatives](../../claims/Yin_C_G0971_v1.md#stabilizers) | I checked both stabilizer adjustments and torsion removal in (3) and (4). |
| [Finding](#finding) | [C971 v1 Least denominator](../../claims/Yin_C_G0971_v1.md#oriented) | I checked the transport, norm and joint degree estimates for $s$ in (1). |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked minimization through the same degree, reciprocity and preservation of power degrees. |
| [Finding](#finding) | [C345 v264 Compression](../../claims/Yin_C_G0345_v264.md#labels) | I checked the two roots per label and independence of distinct labels. |
| [Finding](#finding) | [C345 v268 Primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) | I matched the minimal block and uniform degree hypotheses used in v270. |
| [Finding](#finding) | [C345 v269 Classical exclusions](../../claims/Yin_C_G0345_v269.md#statement) | I matched the three excluded types at the same ceiling in v270. |
| [Finding](#finding) | [C345 v270 Canonical partition](../../claims/Yin_C_G0345_v270.md#statement) | I matched the compressed degree and independent natural alternating actions. |
| [Finding](#finding) | [C345 v270 Block kernel](../../claims/Yin_C_G0345_v270.md#partition) | I checked the exclusion of linked factors and the single-block case. |
| [Finding](#finding) | [C345 v270 Rank bound](../../claims/Yin_C_G0345_v270.md#rank) | I checked independence after omitting a label in each block. |
| [Finding](#finding) | [C345 v274 Signed alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I matched reciprocal units without torsion quotients and the least-degree condition. |
| [Finding](#finding) | [C345 v274 Supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the sign kernel and transport of the two half orbits. |
| [Finding](#finding) | [C345 v274 Half products](../../claims/Yin_C_G0345_v274.md#fields) | I checked their degrees, heights and the full set of relations. |
| [Finding](#finding) | [C901 v84 Coordinate models](../../claims/Yin_C_G0901_v84.md#modules) | I matched the signed basis and the quotient by block constants. |
| [Finding](#finding) | [C904 v281 Pure permutations](../../claims/Yin_C_G0904_v281.md#action) | I checked the fourth power of a lift and removal of the even signs. |
| [Finding](#finding) | [C901 v150 Block estimate](../../claims/Yin_C_G0901_v150.md#statement) | I checked the unrestricted bound (2) at label multiplicity two. |
| [Finding](#finding) | [C901 v150 Plane curves](../../claims/Yin_C_G0901_v150.md#curve) | I checked the degree argument for independent coordinates in both applications. |
| [Finding](#finding) | [C1022 v8 Local basis](../../claims/Yin_C_G1022_v8.md#local) | I checked the completion, power basis and trace dual in (7) and (8). |
| [Finding](#finding) | [C1022 v9 Conditional threshold](../../claims/Yin_C_G1022_v9.md#charge) | I checked the local chart and the conditional conversion in (3). |
| [Finding](#finding) | [C1022 v9 First-order rule](../../claims/Yin_C_G1022_v9.md#chain) | I checked (4) for a unit denominator in the square-zero extension. |
| [Finding](#finding) | [C1022 v9 Trace map](../../claims/Yin_C_G1022_v9.md#lift) | I used the derivative formula at a unit without assuming its trace has zero charge. |
| [Finding](#finding) | [C345 v970 Discriminant bound](../../claims/Yin_C_G0345_v970.md#selection) | I checked the signature term and its limit for the degree $n$ trace field. |
| [Finding](#finding) | [C345 v383 Lattice volume](../../claims/Yin_C_G0345_v383.md#subfields) | I checked the covolume and norm argument behind the discriminant estimate. |
| [Finding](#finding) | [L467 v1 Cyclotomic comparison](../../ledger/Yin_L_G0467_v1.md#spectral-unit-tests) | I compared the odd prime and dyadic charges with the earlier calculations. |
| [Finding](#finding) | [Den09 U001 Haar mean](../literature/Den09/Yin_U001.md#mahler-measure) | I used the natural logarithm and probability normalization of v1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading term and zero roots. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the circle boundary on pages 3–4. |
| [Finding](#finding) | [BGH21 U001 Heights](../literature/BGH21/Yin_U001.md#normalization) | I matched the local degrees and the finite terms for nonintegral multipliers in v5, Section 2. |
| [Finding](#finding) | [Smy08 U001 Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I matched primitive minimal polynomials, degree factors and the zero height case. |
| [Finding](#finding) | [Smy08 U003 Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I used the polynomial convention of Section 9 for the monic trace polynomial. |
| [Finding](#finding) | [Smy71 U001 Inspection scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded coverage of the nonreciprocal theorem on pages 169–175. |
| [Finding](#finding) | [Smy71 U001 Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the eventual record class. |
| [Finding](#finding) | [Ope26w U001 Local ring](../literature/Ope26w/Yin_U001.md#first-order-ring) | I checked the evaluation kernel, units and algebraic lift on pages 8 and 10 of the 14 December 2026 edition. |
| [Finding](#finding) | [Ope26w U001 Spectral test](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | I matched the first inequality of Theorem 1.1 at a nonrational point for context. |
| [Finding](#finding) | [Ope26w U001 Global premise](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked the limits of the recorded conditional deduction. |
| [Finding](#finding) | [JT26b U001 Local differential](../literature/JT26b/Yin_U001.md#jt26b-u001) | I matched the local rules of v1, Lemmas 3.1 through 3.3, at the stated valuation scale. |
| [Finding](#finding) | [JT26b U001 Spectral derivative](../literature/JT26b/Yin_U001.md#comparison) | I checked the unramified lifts and the unit calculation for Lemma 4.2 on page 9. |
| [Finding](#finding) | [JT26b U001 Global sum](../literature/JT26b/Yin_U001.md#global) | I checked the weights, field independence and support from Section 3.2 on page 8. |
| [Finding](#finding) | [The26b U001 Degree sum](../literature/The26b/Yin_U001.md#the26b-u001) | I used Tag 09E8 for all places of a finite separable number field. |
| [Finding](#finding) | [ND26 U002 Local lifting](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I matched the cited complete valuation ring and simple residue root conditions. |
| [Finding](#finding) | [AV12 U001 Height estimate](../literature/AV12/Yin_U001.md#av12-u001) | I checked the hypotheses, height and constants of published Theorem 1.1 on page 357. |
| [Finding](#finding) | [AV12 U001 Projective closure](../literature/AV12/Yin_U001.md#degree-of-definition) | I checked the set-theoretic degree bound in Definition 2.1(iii) on page 360. |
| [Finding](#finding) | [R2840 v1 Relative products](Yin_R_G2840_v1.md#finding) | I matched the prior coverage of actions, compression and differences in C995 v1. |
| [Finding](#finding) | [R2849 v1 Pencil review](Yin_R_G2849_v1.md#finding) | I checked the recorded scope of the comparison with C995 v2. |
| [Finding](#finding) | [R2629 v1 Descent review](Yin_R_G2629_v1.md#finding) | I matched the original coverage of the stabilizers and least denominator in C971 v1. |
| [Finding](#finding) | [R1890 v1 Record reduction](Yin_R_G1890_v1.md#finding) | I checked the prior coverage of (9) in C933 v35. |
| [Finding](#finding) | [R562 v268 Primitive actions](Yin_R_G0562_v268.md#finding) | I used the reviewed alternatives for minimal blocks at bounded measure. |
| [Finding](#finding) | [R562 v269 Classical actions](Yin_R_G0562_v269.md#finding) | I used the reviewed exclusion for the primitive inputs of C345 v270. |
| [Finding](#finding) | [R562 v270 Independent blocks](Yin_R_G0562_v270.md#finding) | I checked the coverage of the partition, supported factors and rank. |
| [Finding](#finding) | [R562 v274 Orientation review](Yin_R_G0562_v274.md#finding) | I checked the coverage of the signs, canonical halves and their products. |
| [Finding](#finding) | [R562 v1210 Two-root estimate](Yin_R_G0562_v1210.md#finding) | I checked the coverage of the general block bound and curve argument. |
| [Finding](#finding) | [R3215 v1 Spectral conventions](Yin_R_G3215_v1.md#finding) | I checked the recorded local rule and conditional conversion in C1022 v9. |
| [Finding](#finding) | [R3216 v1 Trace derivative](Yin_R_G3216_v1.md#finding) | I compared the local chart and unit calculation in C1022 v9. |
| [Finding](#finding) | [R3218 v1 Local fields](Yin_R_G3218_v1.md#finding) | I checked the coverage of the completion and different in C1022 v8. |
| [Finding](#finding) | [R3219 v1 Trace duality](Yin_R_G3219_v1.md#finding) | I compared the local power basis and derivative argument in C1022 v8. |
| [Finding](#finding) | [R2194 v1 Signature estimate](Yin_R_G2194_v1.md#finding) | I checked the prior application of the lattice calculation to general discriminants. |
