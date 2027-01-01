---
author: Yin
---

# Independent review of the radial cuts for an integral cubic

## Finding

At 2027-01-01T15:59 UTC I completed this isolated mathematical review for Sheng Yin of the entire [working candidate C1033 v2](../../claims/Yin_C_G1033_v2.md#statement), lines 1–438, with SHA-256 `653CFFED890EFDC7405A232EBAC5376B5A0677633FB43CC3A2F4FFCE56A04C1A`.
I find the statement and all its consequences proved under the stated hypotheses, with no unresolved mathematical or source gap at the interfaces used.
The exclusion for one exterior root holds for every positive measure in this class.
The estimates for several cubics depend on their actual meridians.
This finding leaves adoption to the responsible author and gives no Task verdict.

I was a separate Codex reviewer with no role in developing or repairing the proof.
I received the fixed input, scope and review instructions without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the applicable input decisions, source evidence, earlier findings and version comparisons.
I used no other working candidate of C1033.

### Measure and scope

The probability integral uses natural logarithms.
After removing the monomial at zero, Jensen's interior correction cancels the negative root logarithms in the constant term and leaves the leading coefficient contribution intact.
A boundary zero has an integrable logarithm and contributes zero to the correction.
This gives the stated total measure with multiplicity, including the constant case.

In C933 v35 the coefficient bounds at multiplicative measure at most two give attainment at each degree bound.
A strict drop below $\log 2$ forces the minimizing degree, content one, unit extreme coefficients and absence of a zero root.
A factor of smaller degree and positive measure would contradict the drop by additivity.
After the monic sign choice, Smyth's strict threshold gives reciprocity eventually on a shrinking sequence, hence constant coefficient one.
For any degree drop to $L=\mathbb Q(x^n)$, the extensions of each embedding of $L$ have the same modulus on $x$.
For each embedding $\tau$ of $L$, the relative norm $\gamma$ therefore satisfies $\sum_{\sigma\mid\tau}\log^+|\sigma x|=\log^+|\tau\gamma|$.
Thus $m(P)=[L:\mathbb Q(\gamma)]m(\gamma)$, so even equality of the measures gives a smaller-degree positive competitor.
This checks the application to records without assuming existence of a cubic on them.

### Integral germs and branching

Full powered degree prevents repetitions within each list.
An intersection would identify the two conjugacy classes, impossible since their maximum moduli are $R^2$ and $R^4$ with $R>1$.
Symmetry gives integer coefficients.
For the congruence, apply the power sums to the list of products of conjugates over subsets of each fixed size.
Its elementary symmetric functions $e_i$ are rational algebraic integers by symmetry, and the fourth power sum minus the second is
$$
e_1^4-e_1^2-4e_1^2e_2+2(e_2^2+e_2)+4e_1e_3-4e_4.
$$
The difference $e_1^4-e_1^2$ is divisible by four and $e_2^2+e_2$ is even, also for short lists with missing $e_i$ set to zero.
Reversing the polynomials preserves the coefficient congruence and their constant terms agree.

Both recursions for $J$ and $Z$ have unit coefficient on the new unknown and zero constant solution.
Squaring $P_2(1+2J)$ gives $D_0$.
Division by $Y-2Z$ leaves the asserted quadratic, and its two roots differ by $2T$.
At $2Z$ the derivative is $12Z^2-U$ with constant term $-1$.
The discriminant and $T(0)=1$ therefore give $T=BS/(U-12Z^2)$ and the ordered product $-2BS$.
This verifies every integrality assertion, including the two failed halvings by their odd constant terms.

At zero the three distinct roots give unique analytic germs.
A finite triple root would be zero by the vanishing trace and would give a common zero of $U,W$.
At a double root the simple root splits off by the implicit function theorem.
The derivative of the cubic at the simple root contributes a unit square to the discriminant.
The quadratic discriminant therefore has order $2\operatorname{ord}B+\operatorname{ord}D_0$, with the last term equal to zero or one.
A nonvanishing analytic factor has a square root on a small disk.
Thus even order gives two distinct analytic germs through the crossing, and odd order gives one exchange, including common zeros of $B$ and $D_0$.
Monicity precludes a finite pole.

### Continuation and the least cuts

Away from the odd zeros, matching by analytic germs determines the permutation across overlaps even at equal values.
Subdividing a path and then a homotopy in these neighborhoods proves path lifting and homotopy invariance for the labels.
The offset approaches on a fixed side deform into one another in a sector containing no other branch direction.
Complex conjugation fixes the original labels and inverts the reflected local circuit, which preserves its transposition.

Inversion gives the open disk of radius $1/\rho$, interpreted as the finite plane at $\rho=0$.
Slitting outwards from each first branch point gives a domain contracted to zero by radial scaling.
At the first remaining branch point of a slit in the open disk, transport along the chosen approach conjugates the local circuit to the based meridian.
Fixing the germ therefore gives invariance under the whole punctured-disk fundamental group.
For a polynomial expression the monic root bounds give removability as well.
The outward-slit neighborhood is connected, so equality on the approach side identifies the extension on both sides by analytic identity.
Overlapping neighborhoods propagate that agreement along every compact part of the next open interval.
Induction crosses exactly the initial fixed points and explains side independence up to the first moving point.

If a proposed finite radial union leaves that moving point exposed, the approach can be narrowed past every other direction and the small circuit placed in the open complement.
On its own inverted ray any additional slit must start farther out.
The resulting nontrivial continuation contradicts single-valuedness.
A point on or inside the original closed disk already belongs to the union.
This proves both directions for every allowed radius, with no condition at $X=\infty$.

A common fixed label would consequently yield an entire root.
The equation bounds its growth by a polynomial, so Cauchy estimates truncate its integral Taylor series, contradicting irreducibility over $\mathbb Q(X)$.
Two distinct transpositions generate $S_3$, so each label moves.
The identity $Y_iY_j=Y_k^2-U$ gives the same stabilizer as $Y_k$ since opposite roots would force the third root to vanish identically.
Swapping the two terms negates their difference and swapping either with the third changes the difference by a nonzero germ.
The alternating product changes sign.
Two distinct stabilizing transpositions would fix a polynomial expression under the whole group, yielding an entire function of polynomial growth by the same continuation, hence a polynomial.

### Hankel determinants and capacity

For the shifted series the source index is $(0,h-1)$ over $\mathbb Q$.
In the local proof, nonsingularity of the leading Hankel matrix of size $n$ determines the lower coefficients of the monic $Q$.
Vanishing of all subsequent moments against $Q$ would give a constant-coefficient recurrence for the shifted series and rationality of $F$.
For the first nonzero index $q$ the mixed degrees against $Q$ are at most $q-1$.
In the second block the degree against $Q$ is at most $n+i+j$, with leading coefficient one.
Column reversal gives a triangular block with diagonal $\mathcal L(QX^q)\ne0$.
The basis change is unit triangular and the argument starts at $n=0$, so the nonzero integer determinants occur at unbounded sizes.

Deforming to a large positive circle extracts $f_{j+1}$.
Expansion of the two monomial determinants gives the squared Vandermonde and $h!$ equal integrals after permutation.
The contour density can be put in one family after parametrization.
For a fixed contour, the length and supremum term contributes $O(h)$ to the logarithm and $\log(h!)=O(h\log h)$.
The exponent of the finite diameter is $h(h-1)$.
Dividing by $h^2$ along the nonzero sizes gives capacity at least one.
For the exterior map $\phi$, the map $\phi(Rw)$ gives the image curve capacity $R\operatorname{cap}K$.
Filling that Jordan curve preserves each finite Vandermonde maximum by the maximum principle in each variable.
Taking $R$ down to one after the determinant limit is legitimate.
For the decreasing disk radii, compactness of the maximizing tuples works separately for each tuple size before passing to the infimum of finite diameters.
This proves the lower bound even for $H_0$.

The Joukowski image interval has length $2+e^v+e^{-v}=4\cosh^2(v/2)$ at unit radius.
For the common disk the individual Green deficits are nonnegative, and at every union boundary point at least one equals the full disk Green function.
The difference of their sum and the union deficit is harmonic across infinity, giving the required upper comparison there.
Boundary regularity follows locally by comparison with the disk or a segment through the point.
The positive part of $t+\log|p|$ includes the contracting endpoints that emerge as the disk shrinks.
Integration of $\tanh u\le u$ gives the cost at most $v^2/4$.
If $b=0$ then $a=0$ and small positive $t$ gives a contradiction, also for an empty selection.
The minimizing nonnegative $t$ is $(2-a)_+/k$, giving (2).

### Three sheets and the positive ray

Before counting sheets, the two powers give $2d$ points with depth sum $(2+4)\mu=6\mu$ and squared depth sum $(2^2+4^2)E_2=20E_2$.
Each transposition moves only two labels, hence the aggregate bounds $4d,12\mu,40E_2$.
These give the common-parameter quadratic $-3t+dt^2+6\mu t+10E_2$.
With separate minimization, Cauchy–Schwarz gives $(6-12\mu)_+^2\le160dE_2$, yielding $9/40$.

A nonreal root with a real indicated power would collide with its conjugate.
A real exterior root supplies two distinct positive exterior points.
Take the two largest positive exterior points from all real roots and order their inverses as $\xi_1<\xi_2$.
They are the first two positive branch points, so simplicity and $D_0(0)=1$ give $D_0<0$ between them.
Away from zeros of $B$ the negative discriminant gives exactly one real root.
At an intervening zero of $B$ or either endpoint the simple root is real by conjugation and stays simple and real locally.
On every adjacent portion of the open interval it agrees with the unique real root.
Thus the sheet reaching the simple root at the first point crosses both, even through intervening double collisions.
Earlier crossings also preserve analytic labels.

Only the real exterior root of largest modulus could give depths greater than $4r_2$, and any such points would occur among the first two.
There is at most one remaining selected point on that ray.
Together with the case of no real exterior root this gives $b_s\le20E_{\rm nr}+16r_2^2$.
Using $k_s\le2d$ and $a_s\le6\mu$ in (2) gives the second inequality of (3) after division by four.
A sole exterior root must be real and forces $b_s=0$ for this sheet at any $\mu$.
When the exterior roots consist of a nonreal conjugate pair the reflected exchanges have equal fixed labels within each power, and equality across the two powers would likewise force a zero exterior contribution on one sheet.

### Angular estimate

The compacts carry finite-energy length measures.
In the negative-log convention the equilibrium minimum follows from the expected Vandermonde bound and capped energies of maximizing tuples with diagonal cost $M/h$ at cap $M$.
First variation gives the mutual lower bound against every finite-energy probability on the compact.
Restriction and lower semicontinuity bound the equilibrium potential above by its minimum energy on its support.
The nearest-support comparison of C855 v7 bounds the local excess by the mass of a shrinking ball times $\log 2$, which vanishes by atomlessness.
The maximum principle extends the upper bound and gives equality in the mutual energies used here.
The circle mean gives $I(\lambda)=0$ and finite pairing with $\nu$.
The common compact lower bound on the kernel now gives absolute integrability of all the pairings.

The Gaussian representation in C855 v7 is nonnegative on mass-zero differences because its constant cancels and the Gaussian series gives squares.
Its truncations are dominated by the absolute logarithm.
Consequently the energies $l-c$ and $l$ of the two differences from $\omega$ give $I(\nu-\lambda)\le4l$ by Cauchy–Schwarz.
For the Dirichlet identity, radial probability smoothing averages the logarithmic kernel to at most itself by the circle mean, with a uniform lower bound on the compact difference set.
The diagonal has zero variation-product mass, so the mixed smoothed energies converge by domination.
For smooth zero-mass charges the potential and gradient decay as $O(|z|^{-1})$ and $O(|z|^{-2})$.
Integration by parts has no boundary term at infinity, and the mixed identities make the gradients Cauchy in $L^2$ with the distributional limit.
This checks the factor $2\pi$ in the energy identity and $1/(2\pi)$ in the test bound.
The smoothed compact Lipschitz tests converge uniformly and their gradient norms are bounded by the original norm.

The minimum defining $\delta$ is bounded and $1$-Lipschitz.
On a selected ray its offset makes the test zero all the way to the endpoint, including an endpoint inside the circle.
The support stays away from zero and infinity.
In logarithmic coordinates the area factor cancels the gradient factor, leaving a strip of width $2\delta$ on which the squared derivatives sum to $1+|\delta'|^2\le2$ almost everywhere.
Thus the normalized gradient cost is at most $4M$ and the pairing is $-M$.
It follows that $M^2\le16lM$, including $M=0$, and $16l\le4b$.
The integral of the nearest angular distance on a gap is $g_j^2/4$ before normalization, also for a single gap of length $2\pi$.
Nonnegative offsets can only increase the distance, proving (4).

### Simultaneous cubics

Each meridian acts on the tuple by $v\mapsto2c_p-v$, preserving the affine span.
Every coordinate has at least two fixed labels among the meridians, so $1\le r\le2d-1$.
The base-three digits distinguish all tuples, including when cubics repeat.
With the same integer polynomial $Q$ for all fibers, only $v_*$ contributes a nonzero constant.
The affine identity permutes the sums, fixing the whole marked germ exactly for $c_p\in L$ and changing its constant otherwise.
Some center lies outside $L$ by definition of the span.
Thus the marked germ is integral and nonrational, and the polynomial-expression continuation and both capacity estimates apply to $A_L$.
A proper affine span of the exterior labels would lie in a hyperplane with $b=0$.

The first $r$ centers span dimension at most $r-1$ even with repetitions or tied depths.
A hyperplane through them leaves at most $2d-r$ selectable points.
For $w=w_{r+1}$ the squared tail is bounded by $w(6\mu-rw)\le9\mu^2/r$.
Using $a\le6\mu<2$ gives $r(2-6\mu)^2\le9(2d-r)\mu^2$.
Bounding $2d-r$ by $2d$ yields the second bound of (5).
The argument gives no construction of the cubics and no guarantee of large rank.

### Source evidence and version limits

I checked the selected decisions of the cited C versions at the passages used.
I accept the classical capacity conventions at the recorded Dim19 v1 scope, the Jensen formula at the Hay59 electronic edition scope and the strict record threshold at the Smy71 inspection scope.
The congruence, recurrence, contour expansion and energy calculations above check the local uses directly.
The For19 comparison identifies Andréief's formula.
I used the local source records and the specified inspection evidence without a fresh audit of the original papers.
The analytic arguments require neither the absence of unit-circle roots nor a second Laurent expansion.

I reproduced the SHA-256 values in R1530 v1, R1775 v1 and R1890 v1 from the respective LF proof prefixes ending with a single newline before the assessment history.
For C855 v7 I restored the heading “Statement” in memory.
For C855 v10 I omitted only current lines 129–131 and 161 in memory.
These comparisons leave the energy and test passages intact.
The C933 v35 prefix matched directly.
Earlier findings cover their own inputs only.
The present finding is confined to the specified working hash and gives necessary conditions for the assumed identity and irreducibility.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1033_v2.md#origin) | The slit obstruction assumes the polynomial identity throughout. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1033_v2.md#statement) | The review covers all hypotheses, normalizations, selections and conclusions (2)–(5). |
| [Finding](#finding) | [Germs](../../claims/Yin_C_G1033_v2.md#germs) | The recursions give the asserted integral germs and signs in (6). |
| [Finding](#finding) | [Meridians](../../claims/Yin_C_G1033_v2.md#paths) | Continuation through crossings gives least cuts for every radius and the stated group and stabilizers. |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G1033_v2.md#capacity) | The recurrence and contour bound give the lower estimate, and the slit comparison gives the optimized upper estimate. |
| [Finding](#finding) | [Positive ray](../../claims/Yin_C_G1033_v2.md#real) | The sheet counts and the real crossings give (3) and the one-root exclusion. |
| [Finding](#finding) | [Angles](../../claims/Yin_C_G1033_v2.md#angles) | All pairings in (7), the radial offsets and the normalized gap constants agree. |
| [Finding](#finding) | [Several cubics](../../claims/Yin_C_G1033_v2.md#joint) | The separating germ gives the prescribed hyperplane cut, exterior span and both rank bounds. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1033_v2.md#limits) | The source scope, three hash comparisons, conjugate-pair example and stated limits agree. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | The full measure and quantifiers delimit this intermediate finding. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | The Haar probability and natural logarithm agree with arXiv:0905.0604v1, Section 1. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | The local deduction retains the leading coefficient, multiplicity and circle zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula (1.2) and boundary terms in Part I, Section 1.2, pages 3–4 apply after removing the monomial. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict minima in (9) give eventual reciprocity and preservation of degree for every power. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold on printed page 169 applies to the monic irreducible minimizer. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | The inspection of pages 169–175 identifies the unused constant endpoint. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | The embedding fibers in (17)–(19) give the unit norm, multiplicity and degree drop. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | The norm identity in the record argument has self-review coverage here. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | The reviewed prefix matches C933 v35 and covers the record reduction. |
| [Finding](#finding) | [Records in R1890](Yin_R_G1890_v1.md#records-and-the-variable-rank) | The strict decrease argument includes equality of the two measures. |
| [Finding](#finding) | [C858 v1](../../claims/Yin_C_G0858_v1.md#all-place-hankel-budget) | The powered-root setting and shifted determinant agree with the cited argument. |
| [Finding](#finding) | [C858 separation](../../claims/Yin_C_G0858_v1.md#the-actual-return-to-the-original-gap-is-still-missing) | The noncollision argument applies to the unrotated squares and fourth powers. |
| [Finding](#finding) | [C860 v2](../../claims/Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | The monic input and reversal meet Dim19 v1, Lemma 2.1, pages 3–4. |
| [Finding](#finding) | [R1076 v2](Yin_R_G1076_v2.md#mask-depth-whole) | The source inspection includes the subset-product argument modulo four. |
| [Finding](#finding) | [C858 Hankel criterion](../../claims/Yin_C_G0858_v1.md#preparation-and-exact-remaining-inputs) | The field and shift match BNZ22 v3, Section 2.2, Corollary 2.3. |
| [Finding](#finding) | [R1074 v1](Yin_R_G1074_v1.md#hankel-all-place-whole) | The BNZ22 inspection on pages 4–6 covers the exact leading minor convention. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | The finite integral identity is credited to arXiv:1806.10411v1, page 2, (1.7). |
| [Finding](#finding) | [C855 v2 conventions](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Transfinite diameter and the normalized exterior coefficient agree with Dim19 v1, Section 3. |
| [Finding](#finding) | [C855 v2 argument](../../claims/Yin_C_G0855_v2.md#argument) | The applications use SC1–SC2, SC6–SC7 and the integral germ before SC9. |
| [Finding](#finding) | [One slit](../../claims/Yin_C_G0855_v2.md#a-disk-and-one-radial-slit) | The Joukowski normalization includes zero slit length. |
| [Finding](#finding) | [Common disk](../../claims/Yin_C_G0855_v2.md#the-common-disk-makes-the-logarithmic-comparison-valid) | The Green comparison holds at the boundary and across infinity. |
| [Finding](#finding) | [Contour bound](../../claims/Yin_C_G0855_v2.md#the-capacity-bound-applies-to-the-same-shifted-hankel-determinants) | The squared Vandermonde, factorial and exterior-map limit apply to the shifted moments. |
| [Finding](#finding) | [Integral radical](../../claims/Yin_C_G0855_v2.md#return-to-the-integral-original-input-and-the-finite-place-budget) | The germ before SC9 has the required constant-one sign. |
| [Finding](#finding) | [R1086 v1 sources](Yin_R_G1086_v1.md#original-source-checks-and-limits) | The Dim19 v1 inspection covers the congruence and classical capacity conventions at the stated depth. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | The earlier finding covers the common disk, determinant and square root. |
| [Finding](#finding) | [C855 v6](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence) | The fixed-size maximizing tuples give the order of the two limits in AC4. |
| [Finding](#finding) | [R1086 v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole) | The AC4 review covers the general compact continuity argument. |
| [Finding](#finding) | [C855 v7](../../claims/Yin_C_G0855_v7.md#energy) | The Gaussian sign, equilibrium minimum and finite-energy pairings in (5) apply. |
| [Finding](#finding) | [R1530 v1](Yin_R_G1530_v1.md#finding) | The restored heading gives the recorded digest with the energy proof unchanged. |
| [Finding](#finding) | [C345 v172](../../claims/Yin_C_G0345_v172.md#disk) | The mass-zero Dirichlet normalization and the two differences from equilibrium agree with (7). |
| [Finding](#finding) | [R562 v172](Yin_R_G0562_v172.md#finding) | The disk argument checks the signs of both energies. |
| [Finding](#finding) | [C855 v10](../../claims/Yin_C_G0855_v10.md#cover) | The test inequality applies to compactly supported finite-energy differences of zero mass. |
| [Finding](#finding) | [R1775 v1](Yin_R_G1775_v1.md#finding) | The reviewed prefix matches after removal of the comparison lines and preserves the test inequality. |
| [Finding](#finding) | [Smoothing in R1775](Yin_R_G1775_v1.md#the-cover-and-the-constants) | The mixed regularizations give the distributional limit and the compact Lipschitz approximation applies. |
| [Finding](#finding) | [Sources in R1775](Yin_R_G1775_v1.md#sources-and-limits-of-reuse) | The cited passages identify the capacity, signed energy and Andréief comparisons. |
