---
author: Yin
---

# Independent review of the polynomial quotient of a trace lift times its cyclic inverse

## Finding

At 2026-12-30T12:48 UTC I found **no mathematical gap** in [C992 v13](../../claims/Yin_C_G0992_v13.md#statement) through (15), the subsequent exclusions and the stated limits, at the input scopes below.
I reviewed the entire working file at SHA-256 `232FBC9A3EDC52484813650B617E9D016766A4A43ACEB0EEED03A0182D453BB0`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, mathematical objective, startup facts and review questions without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories withheld.
I then checked the applicable fixed decisions, prior findings, bindings and local source evidence.
This finding concerns the intermediate Claim only and makes no Task decision.

### Product and the two circle integrals

The constant coefficient of $Q/P$ is $d=t_0$, and differentiating the reciprocal product gives $t_j$ at each positive index.
Periodicity gives $PE=GQ$ modulo the full ideal $p\mathcal O_L$ by multiplying the power series by $PG$.
The identity $P(ED-GC)=G(DQ-PC)$ in the residue ring proves both directions of (2) because the two leading coefficients are units.
Coefficientwise divisibility of $ED-GC$ by $p$ gives an integral $B$.
For the canonical remainder the terms above degree $T-1$ have coefficients $-C_j$ at $j+T$, giving $pB_j=u_j+u_{j+T}$ and the strict degree bound on a nonzero quotient.
This includes the zero product and $T=1$.
For $B=1$ evaluation gives full support and the unique polynomial of degree less than $T$ representing $p/E$ on the grid.
The minimum criterion in v12 applies after adjoining the grid, taking the auxiliary residue polynomial of v12 to be $E$ over a field containing its coefficients.
Integrality of $x$ and $x/p$ descends to the original field for its elements.

Write $f=E/(pG)$.
Then $C/p=Df-B/G$ and $f=(C/p+B/G)/D$.
The positive logarithm of a product is subadditive and the corresponding sum estimate costs $\log 2$.
Since $m(G)=0$, one has $\mathcal J(1/G)=\mathcal J(G)\le\log 2$.
For $D\ne0$, the difference $\mathcal J(D)-\mathcal J(1/D)$ is the embedding mean of $m(D^\sigma)$, nonnegative by the integral leading coefficient norm including all complex embeddings.
These facts give both inequalities in (3) with the same $2\log 2$.
Zeros and poles cause only integrable logarithmic singularities, and an identically zero summand contributes zero to $\mathcal J$.

### Primitive rows and congruences in the ramified case

Averaging the geometric mean bound on the squared moduli of the $s$ nonzero coefficients gives $2a\ge\log s$ by their integral norms.
The conjugate span has dimension between one and $s$.
For $\deg D<T$, orthogonality on the grid gives the squared coefficient norm at each embedding with weight $1/T$.
The circle supremum of $|D^\sigma|$ is at most $\sqrt{s}\|D^\sigma\|_2$, giving (4) with the maximum truncated below by one.
The example $1+nG$ has grid maximum one and growing norm outside this degree range.

Projection onto any invertible set of pivot columns is an isomorphism of the conjugate row space.
Its inverse on each standard basis vector is fixed under the Galois action by uniqueness, hence rational.
Primitivity expresses $\eta_i$ as an integral linear combination of entries of the adjugate row product.
In a fixed row the pivot for that row contributes $\Delta$, the other pivots give zero and distinct nonpivot positions use distinct replacement minors.
Thus the squared norm of $\sigma(\eta_i)W_i$ is bounded by the sum of squared absolute maximal minors, which equals the Gram determinant.
Successive orthogonal projections bound it by the product of squared row norms.
Composition with each conjugating automorphism permutes the embeddings and each original embedding has the same number of extensions.
Taking logarithms and using the norm of the nonzero integral $\eta_i$ gives (9), with the length bound following from $\sqrt{s}\le e^a$.
If $P\mid D$, every row is divisible by $P$ and monic division gives (6).
Otherwise some primitive row escapes divisibility since the rows span $D$ and monic division has the same remainder after extension of scalars.

For $ka\ge\log p$ the constant $W=p$ and $R=0$ satisfy all of (10), including equality at the threshold.
For $ka<\log p$, (9) and $\|W_i\|_2\ge1$ imply $\eta_i\notin p\mathcal O_F$ for every row, and the same single-minor estimate applies to $\Delta$.
This permits positive valuation at every prime above $p$, as the example $\sqrt p$ shows.
All conjugate congruences and all coefficients outside $I$ retain the full ideal under passage to $F$ and the integral adjugate combination.
Monic division of $WQ$ over $\mathbb Z$ followed by reduction and multiplication by $\eta$ gives quotient $\eta R_0$ and remainder $\eta R_1$.
Uniqueness still holds with zero divisors because every nonzero multiple of the monic divisor has degree at least $d$.
Comparison with $PC_*$ gives $\eta R_1=0$ and $\eta R_0=C_*$ in the residue ring.
A rational integer prime to $p$ is invertible there by Bézout, so annihilation of $\bar\eta\ne0$ by an integer forces that integer to be divisible by $p$.
This proves (11) exactly where needed, on all of $R_1$ and outside $I$ on $R_0$.
Centering gives $\|R/p\|_2^2\le b/4$ even with a tie at $p=2$.
The procedure requires no inversion of either algebraic multiplier modulo a prime or modulo $p$.

### Poles, heights and growth

For the rational $W$ escaping divisibility, irreducibility over $\mathbb Q$ excludes vanishing at any root of $P$, even when the original $D$ vanishes at some of them.
Equation (10) makes $N$ integral and gives $pN(\alpha)=-W(\alpha)\alpha P'(\alpha)\ne0$.
For the second pair, periodicity gives the integral $A_E$ and $pA_E^\sigma(\alpha)=G(\alpha)\alpha P'(\alpha)\ne0$ at every embedding.
Here separability, $P(0)=1$ and exclusion of torsion by irreducibility and positive measure apply to both pairs.
All required poles are simple, with only grid points possible as additional nonzero poles of the second quotient.
The finite joint maxima equal one because the denominators have constant coefficient one.

Reciprocity gives $\Re(zP'/P)=g$ on the regular circle.
For $|\alpha|\le1$ conjugation of the geometric kernel and for $|\alpha|>1$ the identity $z/(z-\alpha)=1-1/(1-z/\alpha)$ give the same sign in $\Im U_0=-g\Im K$.
The reflected parameters have modulus at most one, so the real part of $K$ is positive in the disk and nonnegative on the regular boundary.
For every $q_0=g/p>0$ the asserted majorant follows by squaring.
Centered Jensen on numerator and denominator of $1+q_0K$ gives mean log modulus $\log(1+q_0)$ since the center value is $1+q_0$ and boundary factors have zero radial weight.

Using $Z=g-U_0$, the three terms of $N/P$ are $q_0 W$, $-WU_0/p$ and $-R/p$.
Each modulus and one are bounded by $\max(1,q_0)\max(1,|U_0|/p)(1+|W|^2+|R/p|^2)^{1/2}$, so a factor of three suffices.
Concavity and circle orthogonality give the last cost $\frac12\log(1+e^{2ka}+b/4)$ in (12).
For $A_E/(PG)=f-q_0+U_0/p$ the same comparison costs $H_E+\log3+2\log(1+g/p)$.
Each joint height adds exactly the denominator measure $\mu$ to the positive logarithmic mean of the quotient since $m(G)=0$.

Both pairs have the invariant simple pole class $P_1=P$ in C904 v309 (7).
For $H=K_c+\frac12\log Y$ with $Y\ge1$ this gives
$$
Y^{18}\gg_c\mu^{-1}(1+\log Y)^3 .
$$
Dropping the logarithmic factor first gives $\log Y\ge\frac1{18}\log(1/\mu)-O_c(1)$, so substitution gives both exponents of $L_\mu$.
On the stated selection all $d/2$ inverse pairs occur and C904 v310 (2) gives $\log d\ll_c Y^4$ or $\log d\ll_c Y^6$.
This yields the maximum in $Y(P)$.
The constant in (12) is uniform since $\mu\le1$ eventually, $g/p\le1/(2c)$ and $1+Y\le2Y$.
Taking $Y=e^{2ka}+b/4$ proves (5).
Taking $Y=e^{2H_E}$ gives $H_E\ge\frac12\log Y(P)-O_c(1)$, and the upper bound on $H_E$ in (3) proves (8) even if $P\mid D$.
For $B=1$ the term $\mathcal J(B)$ vanishes.
The two remaining integrals together have the coefficients $1/36$ on $\log(1/\mu)$ and $1/12$ on $\log(1+\log(1/\mu))$, with the additional separate selected lower bound $\frac1{12}\log\log d-O_c(1)$.
Either proposed simultaneous smallness condition contradicts the corresponding bound.

### Scope of the factor input

For any root $\alpha$, monic division identifies vanishing at $\alpha$ with integral divisibility by $P$.
C345 v1004 (3) applies to this nonzero nontorsion number with primitive minimal polynomial $P$ and unrestricted exponents in the multiple.
Indeed a bounded subsequence of lengths would give one fixed length bound for a parent whose nontorsion part contains $P$, contradicting the positive gap for that divisor in (2).
The independent finding R2347 covers this implication and the assembled factorization argument.
I used its coverage of the first assertion of ND26, Hexagon 2612.05226v1, Theorem A on page 2 over $\mathbb Q$.
For each fixed irreducible equation free of torsion factors the finite list allows nonprimitive columns of sufficiently large shortest relation, with torsion removed after specialization.
The inspection of §7 takes the earlier estimates as hypotheses.
R2347 checks how the complementary findings supply those hypotheses, including the replacement for the closed-disc step.
The two-step Witt input retains the reported external kernel checks and correspondence of the export with Ser26 at `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
The recorded local traversal checks references and leaves type checking to the external evidence.
I performed no compilation or kernel checks and used no effective rate for (13).
The common order selection in C904 v309 (7) uses the integer order vectors independently of that factor theorem, as R2861 confirms.

For bounded $a$, both $k$ and $e^{(k+1)a}$ are bounded, so (6) and (13) exclude divisibility eventually and (5) gives (7).
The threshold may depend on the bound for $a$.
Under (14), $k\le U^{1-2\epsilon}$ gives $(k+1)a=O(U^{1-2\epsilon}\log U)=o(U)$.
Hence $(k+1)a<\log\lambda(P)$ eventually and $2ka-\log Y(P)\to-\infty$.
Given nondivisibility only the second comparison is needed with $U=\log Y(P)$.
For degree less than $T$ one may bound $a$ by $h_D$.
At the selected triple logarithm threshold, $2ka=O((\log\log d)^{1-2\epsilon}\log\log\log d)=o(\log\log d)$ and $\log Y(P)\ge\frac16\log\log d$.

### Width, rationality and exclusions

With bounded $h_D$ the small norm case holds eventually for every pivot choice.
The congruence part of (10) works for each primitive row independently of divisibility by $P$.
At a visible root $z$ of multiplicity $m_z$, the leading derivative term in $\bar Q$ has nonzero factor $-zm_z$, giving order $m_z-1$.
Thus every row vanishes at $z$ and the same holds after every rotation since $z^T=1$.
Length is preserved and uniformly bounded, so (13) excludes divisibility by $P$ for all rotated rows at once.

For a rotation $V$, the kernel modulo $p$ consists of multiples of $\bar P/\gcd(\bar P,\bar V)$ modulo $\bar P$, of dimension at least $r$.
Lifting a basis starting with kernel vectors extracts $p^r$ from the determinant because the change of basis is invertible modulo $p$.
Complex evaluation and $|V(\alpha)|\le\ell(V)\max(1,|\alpha|)^{\deg V}$ give the nonzero determinant bound.
Rotating a shifted support to begin at zero bounds the row degree by that support's width.
Among the $s$ cyclic sums of $k$ successive gaps each gap occurs $k$ times.
On an arc of length at least $kT/s$ the interior columns have rank at most $k-1$.
Extending a basis of them to the pivots supplies an added pivot whose normalized row kills the entire interior.
The complementary arc yields degree at most $(1-k/s)T$, including degree zero for $k=s$, proving (15).
The estimate $r\log p/d\to\infty$ makes the subtracted term negligible and rules out full rank on this tail.

At rank one, conjugation scales $D$ by $u$, and uniqueness in the quotient and the degree bounds scale $E$ by $u^{-1}$.
Positive visibility forces a nonzero trace residue in one period by the Vandermonde system.
Its lifted coefficient is a unit at every prime over $p$, so both scalars are congruent to one locally modulo the full power of $p$.
Each integral coefficient difference of $D^\tau-D$ therefore belongs to $p\mathcal O_F$.
A nonzero difference would have mean log modulus at least $\log p$ and at most $\log 2+2h_D$ by the two grid maxima and permutation of embeddings.
This is eventually impossible uniformly in $\tau$, so $D$ and then $E$ are rational.

At arbitrary height v12 (12) gives exactly the inverse visible set as grid zeros at a fixed prime.
The grid retains its size and orders, and $r/K\to0$ gives $0<r<T$ eventually.
A surviving single term has no grid zeros and the zero reduction has all of them.
A binomial must therefore retain both terms and its zero set is a coset of a subgroup of order $r$.
Reciprocity makes this coset invariant under inversion, so its elements have squares in the subgroup.
Every grid point of any represented order then solves $X^{2r}=1$, contradicting $K>2r$ eventually.
The example $D=p,C=0$ satisfies (2) alone and has $e^{2ka}=p^2$.
For the separate derivative test in characteristic $p$, $V(X^p)$ has zero derivative, $u$ is invertible and monic cancellation gives $\bar C=d\bar D-u^{-1}X\bar D'$.
This operates coefficient by coefficient, giving $b\le s\le e^{2a}\le e^{2ka}$ in both claimed exclusions.
Finally the geometric sum has $\mathcal J\le2\log 2$ by the two binomial bounds for numerator and reciprocal denominator.
The support conclusion therefore supplies no lower bound of comparable growth for the circle integral of the original correction.

### Evidence and limits

I matched the seven cited Claim bodies through their final prose newlines to the SHA-256 digests in the corresponding independent findings listed below.
I checked the selected proved decisions and the applicability of those findings at the indicated interfaces.
The cited local source inspections support the normalizations and results used at their recorded depths.
I found no outstanding source issue affecting these uses and did not repeat the external proofs or every upstream proof.
The argument leaves simultaneous control of the two integrals for a suitable inverse open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0992_v13.md#origin) | I checked the same-prime obstruction and the purpose of rational descent. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v13.md#statement) | I checked the hypotheses, quantifiers, normalizations and conclusions (1) through (8) and the additional inverse assertions. |
| [Finding](#finding) | [Product](../../claims/Yin_C_G0992_v13.md#product) | I checked both cancellations, the canonical quotient, the inverse criterion and both directions of (3). |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G0992_v13.md#norms) | I checked the support count, grid orthogonality, (4) and the degree restriction. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0992_v13.md#rows) | I checked pivot uniqueness, primitive scaling, the Gram bound, (9) and both divisibility cases. |
| [Finding](#finding) | [Descent modulo the rational prime](../../claims/Yin_C_G0992_v13.md#modulus) | I checked the threshold split, monic division, (10) and (11) in the presence of ramification. |
| [Finding](#finding) | [Integral numerator](../../claims/Yin_C_G0992_v13.md#poles) | I checked survival of the full orbit, the reflected kernel and all places in (12). |
| [Finding](#finding) | [Record bounds](../../claims/Yin_C_G0992_v13.md#records) | I checked both pole hypotheses, the substitution for the height and every exponent in (5). |
| [Finding](#finding) | [Bounded length](../../claims/Yin_C_G0992_v13.md#length) | I checked the precise scope of (13) and its use in passing from (6) to (7). |
| [Finding](#finding) | [Growing multipliers](../../claims/Yin_C_G0992_v13.md#growth) | I checked the two smallness requirements, (14) and the selected degree scale. |
| [Finding](#finding) | [Circle integrals](../../claims/Yin_C_G0992_v13.md#average) | I checked the second numerator, the height inequality, (8) and both inverse bounds. |
| [Finding](#finding) | [Support width](../../claims/Yin_C_G0992_v13.md#support) | I checked all rotated rows, the determinant, the gap selection, (15) and rank one rationality. |
| [Finding](#finding) | [Exclusions](../../claims/Yin_C_G0992_v13.md#edges) | I checked the grid coset, the constant example and the derivative identity over the full quotient ring. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0992_v13.md#limits) | I checked uniqueness of the residue correction and the bounded integral of the geometric sum. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), eventual irreducibility and reciprocity, and preservation of the degree of every positive power. |
| [Finding](#finding) | [C992 v1 reflected kernel](../../claims/Yin_C_G0992_v1.md#circle) | I checked the boundary identity and the comparison in (10) for every positive scale. |
| [Finding](#finding) | [C992 v10 trace lifts](../../claims/Yin_C_G0992_v10.md#statement) | I checked the arbitrary period, the full coefficient congruences, the integral normalization and the full grid minimum. |
| [Finding](#finding) | [C992 v10 trace residues](../../claims/Yin_C_G0992_v10.md#period) | I checked the Vandermonde criterion, the full local powers and preservation of grid orders. |
| [Finding](#finding) | [C992 v10 visible roots](../../claims/Yin_C_G0992_v10.md#loss) | I checked the uniform divergence after (17) and the fixed parameter limit for the visible fraction. |
| [Finding](#finding) | [C992 v10 trace numerator](../../claims/Yin_C_G0992_v10.md#scope) | I checked the series identity and nonvanishing at every embedded pole. |
| [Finding](#finding) | [C992 v12 grid maximum](../../claims/Yin_C_G0992_v12.md#statement) | I checked the embedding average and the hypotheses of the full support criterion. |
| [Finding](#finding) | [C992 v12 cyclic inverse](../../claims/Yin_C_G0992_v12.md#inverse) | I checked the minimum equivalence and the local orders at the same prime in (12). |
| [Finding](#finding) | [C992 v12 multiplication determinant](../../claims/Yin_C_G0992_v12.md#records) | I checked the kernel and basis argument with the rotated row in place of the period polynomial. |
| [Finding](#finding) | [C904 v309 joint torus height](../../claims/Yin_C_G0904_v309.md#statement) | I checked the normalized finite and archimedean terms for the two pairs as given. |
| [Finding](#finding) | [C904 v309 rational row space](../../claims/Yin_C_G0904_v309.md#descent) | I checked the pivot projection and the primitive representatives in (5) and (6). |
| [Finding](#finding) | [C904 v309 invariant orders](../../claims/Yin_C_G0904_v309.md#orders) | I checked the positive pole multiplicities and the absolute lower bound in (7). |
| [Finding](#finding) | [C904 v309 order selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked selection of a whole pole class and its independence from the bounded length theorem. |
| [Finding](#finding) | [C904 v310 selected records](../../claims/Yin_C_G0904_v310.md#statement) | I checked selection (1) and both alternatives of (2) for the full inverse pair count. |
| [Finding](#finding) | [C345 v1004 least length](../../claims/Yin_C_G0345_v1004.md#statement) | I used only the first divergence in (3) for primitive minimal polynomials. |
| [Finding](#finding) | [C345 v1004 factorization scope](../../claims/Yin_C_G0345_v1004.md#source) | I checked the fixed rational equation, the order of torsion removal and the inherited verification limits. |
| [Finding](#finding) | [C345 v1004 length consequence](../../claims/Yin_C_G0345_v1004.md#poles) | I checked the contradiction from a bounded subsequence using (2). |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm including the leading coefficient in arXiv v1, §1, pages 1–2. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary integrability in the TIFR edition, Part I, §1.2, pages 1–4. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked probability normalization on the finite cyclic group in arXiv v5, §1, pages 1–2. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the finite Galois closure and fixed field in the Kea Books edition, Chapters 2–3. |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | I checked (1) on page 1 of arXiv v3 with the adjoint obtained by conjugation and transposition. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer prime ideal exponents in arXiv v5, §2, page 4. |
| [Finding](#finding) | [ND26](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I matched the first assertion of Theorem A on page 2 of Hexagon 2612.05226v1 over the rationals. |
| [Finding](#finding) | [Ser26](../literature/Ser26/Yin_U001.md#verification) | I checked the pinned source, reported external checks and limits of the export comparison for the two-step input. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked independent coverage of the strict record reduction and relative norm argument in C933 v35. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I checked independent coverage of the normalized kernel comparison in C992 v1. |
| [Finding](#finding) | [R2871](Yin_R_G2871_v1.md#finding) | I checked independent coverage of the periodicity, minimum, visibility estimates and trace numerator in C992 v10. |
| [Finding](#finding) | [R2874](Yin_R_G2874_v1.md#finding) | I checked independent coverage of the inverse, local unit sets and determinant argument in C992 v12. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked independent coverage of C904 v309 (7) and the separate reliance of (3) on factorization. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked independent coverage of the variable height alternatives for selected records in C904 v310. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I checked independent coverage of C345 v1004 (3), the assembled rational factorization input and the stated external verification limits. |
