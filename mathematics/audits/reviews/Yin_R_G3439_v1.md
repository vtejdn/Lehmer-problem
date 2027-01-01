---
author: Yin
---

# Consecutive central Toeplitz determinants and scalar congruences in C933 v252

## Finding

At 2027-01-01T19:52 UTC I found the full argument of C933 v252 valid at its stated intermediate scope.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I checked the 23,480 working bytes of `mathematics/claims/Yin_C_G0933_v252.md` with SHA-256 `148E97B1CCB9590FB57C545306F3120BE6813529322E8413E4D4C33298080DB1`.
I received the fixed input, scope and review instructions without development dialogue or a defense.
I formed my initial findings from the candidate and the relevant mathematical bodies available before the assessment sections.
I then checked the applicable input decisions, review evidence and cited source passages, including the precise order criterion placed after the history in C251 v1.
This finding covers the stated results, both constructions and the application to small measure.
It makes no Task determination.

### Complementary minors and the extremal interval

Reciprocity gives $p_j=p_{d-j}=(-1)^j e_j$ on the full root list with multiplicities.
In each determinant term the row and column offsets cancel in the sign exponent, leaving $bn$.
For (8) I used row indices $b,\ldots,b+n-1$ and column indices $0,\ldots,n-1$ of the unit lower triangular coefficient matrix.
Moving the first $b$ coordinate vectors past the $n$ coefficient columns costs $bn$ transpositions.
After left multiplication by the inverse, the remaining rows are $n,\ldots,n+b-1$ and the remaining columns of the inverse are $0,\ldots,b-1$.
Reversing those columns changes $h_{n+i-j}$ to $h_{n+1-b+i+j}$ and adds $\binom b2$ to the sign exponent.
The convolution inverse has unit diagonal even over a residue ring.
For (9) the initial exponents $0,\ldots,d-1$ give the required zeros and final one, and $x^{j-1}P(x)=0$ gives precisely the inverse series recursion by reciprocity.
The smallest index in $H_b(n)$ is $n+1-b\ge1-d$, and the row relations below start at $N-r\ge1-d$.

The two matching deletions in (10) shift the center by $-1$ and $1$, the two crossed deletions preserve it, and the middle minor is $H_{r-1}(n)$.
The crossed border signs cancel in their product.
Perturbing the middle square by a formal variable proves the identity over the rational function field before specialization, including over finite fields.
The empty middle gives the ordinary order two identity.
For the least vanishing order $r+1>1$, a nonzero $H_r$ forces both neighbors nonzero by (10), propagating through both exterior centers $N-1,N+M$.
The first $r$ rows have pivot determinant $H_r(n-1)$ and the overlap has determinant $H_r(n)$.
Thus the same monic relation holds on every row start from $N-r$ to $N+M-1$, giving exactly $M+r$ equations.
Order one gives the same count with $A=1$.

The class $x$ is invertible because $p_0=1$, so $\deg A<d$ and monicity of $A$ imply that $B$ is nonzero.
For $j=\deg B$, multiplication by $x^{d-1-j}$ exposes its leading coefficient without reduction.
Consequently $d-1-j\ge M+r$, excluding $M=d$ and yielding $r<L$ and $j\le L-1-r$ when $M=d-L$.
Conversely $j_0=\max(0,b-1-r-u)$ leaves room for all $r+1$ columns.
Their moment offsets start at $\max(0,u+1-b+r)$ and end at $\max(b-1,u+r)\le M+r-1$ since $M\ge b$.
Since $\deg B\le L-1-r$, these offsets keep the product with $B$ below degree $d-1$, giving a vanishing column combination with last coefficient one.
This verifies both implications through $L=b$, including $b=1$, and uses the entire quotient in every characteristic.
For $L=1$ the remainder is a nonzero scalar, and $X^d+1$ at $N=1$ attains the run of $d-1$ zeros.

### Primitive reduction and denominators

At each prime the surviving extreme coefficients are equal and nonzero by symmetry and primitivity.
For $h>0$ the surviving polynomial is $cX^{b-h}Q$ with $Q$ monic reciprocal of degree $2h$, so $D_n(F)$ reduces to $c^nD_n(Q)$ with center $h$ on the right.
At $h=0$ the determinant is $c^n$.
This proves (3) prime by prime, including the exclusion of an all-zero list.
Minimality of $a$ makes $aP$ primitive since any common prime would divide its leading coefficient $a$ and could be canceled.
For $p\mid a$ the two ends disappear, so $2h\le d-2$ and some determinant of $aP$ in the stated window is a unit.
The identity $-v_p(D_n(P))/n=v_p(a)-v_p(D_n(aP))/n$ gives equality there and the upper bound everywhere, with zero determinants contributing $-\infty$.
For $p\nmid a$ all determinants are integral at $p$ and the maximum with zero gives zero.
The prescribed reduction in C1038 v3 gives the identity matrix for every size after scaling, hence valuation $-nJ$ before scaling.

In the rational example with coefficients $p^{-1}$ at indices $1,d-1$, the smallest occupied distance is $b-1$.
For $n\le2b-3$ a middle row reaches only $\lfloor n/2\rfloor\le b-2$, so all $w-1$ tests at $N=1$ miss that denominator.
For $b=1$ one freely chosen central coefficient rules out zero tests.
This proves uniform optimality.
The primitive polynomial has total measure $\log a+m(P)$, retaining the entire contribution $\sum_p v_p(a)\log p$.

### Scalar depth and the first example

Monic division makes the power basis free after every reduction, so the nonconstant remainder coordinates test scalarity exactly.
A scalar representing a unit must itself be a unit, as reduction modulo $p$ also shows.
With $r=0$ the converse column argument gives a zero column of the Hankel matrix modulo every $p^k$ with $k\le e_p$.
Equation (8) transfers divisibility to the original determinant.
The field tests over $\mathbb F_p$ and $\mathbb Q$ give respectively the positive and infinite equivalences in (5).
Only the original power basis enters this argument.

In (6) the nonconstant part of the remainder is $q(X+X^{d-1})$.
A middle row vanishes through size $2b-3$, and the two triangular blocks give absolute determinant $q^{2b-2}$ at size $2b-2$.
On $2b-1$ vertices the step $b-1$ is coprime to the cycle length.
Transpositions cannot cover this odd set, and every longer cycle uses the whole graph, also for $b=2$.
Both orientations have positive sign and each uses exactly $(2b-1)-(b-1)=b$ edges at distance $b-1$.
The gcd is therefore $q^b\gcd(q^{b-2},2)=q^b$ for odd $q$.

### The multiplier and the exact quadratic loss

For the low part of $PV$ the power left after division by $q^j$ is $q^{2\max(i-j,0)}$ at each available index $i$.
The reflected part has a factor $q^{d-2j}$ for $j<b$ and duplicates the low part at $b$.
Thus the reduced equations are the product coefficients through $2s-1$ with the central one doubled, followed by $c_su_s'+1$.
For odd $s$ the initial polynomials have degree $s$, product $1-Y^{2s}$ and $c_1=2$, $c_s=1$.
The hypothesis $p\nmid 2s$ makes this product squarefree and the doubling invertible.
The two lists give a solution modulo $p$ and both $c_1$ and $c_s$ are units there.
A vector in the kernel of the linearization satisfies $BU_0+C_0W=0$, so coprimality gives $C_0\mid B$.
Since $\deg B\le s=\deg C_0$, $B(0)=0$ and $C_0(0)=1$, this forces $B=0$ and then $W=0$.
The equal dimensions give a unique correction modulo $p$ at each stage.
The error from nonlinear increments is divisible by $p^{2k}$, which suffices through modulus $p^{a_0J}$.
Reflection gives every interior coefficient in (11), and changing representatives modulo $q^J$ preserves these equations.

For $2s+1\le n\le d-1$ the chosen $h$ satisfies $0\le h\le b-s-1$ and $h+2s\le n-1$.
The input column has a one at $h+s$ and its image samples only indices $b-h-s$ through $b+n-1-h-s$ in $[1,d-1]$.
Replacing that column by the combination preserves the determinant and proves the required divisibility.
For smaller sizes the minimum distance $s-1$ gives a zero middle row up to $2s-3$.
With $k$ positive displacements, their sum is bounded by the difference of the largest and smallest $k$ index sums, namely $k(n-k)$.
The opposite displacements have equal total magnitude, and $k(n-k)\le\lfloor n^2/4\rfloor$.
An entry at distance $l$ in this range is divisible by $q^{b-l}$ from the two reflected coefficient lists.
Hence the minimum guaranteed exponent $nb-2\lfloor n^2/4\rfloor$ at sizes $2s-2,2s-1,2s$ is respectively $J,J+1,J$.
At the first size the triangular blocks have diagonal $q^sc_s$, giving valuation $a_0s(2s-2)$ exactly.
The coefficient $qc_1$ attains the minimum nonconstant valuation $a_0$.
This proves $g_p/e_p=2s(s-1)=(b^2-1)/2$.
Taking $s=2pk+1$ makes $g_p/(be_p)$ unbounded even at fixed odd $p$.

### Roots and degrees

In (7) coprimality with $\ell$ permits all the required coefficient choices modulo $\ell q^J$.
Once the higher coefficients are fixed, $T=-qc_1$ can exceed the sum of the absolute values of the coefficients of $G$ and force $P(2)<0$.
In (6) the sum is two and $q(2^{d-1}+2)>2^d+1$ for $q\ge3$.
The real circle expression has alternating signs at the $b$ sampling points because the term $-2T\cos((b-1)\theta)$ dominates.
Each of the $b-1$ open upper arcs therefore contributes a root.
Their conjugates and the real pair $\lambda,\lambda^{-1}$ with $\lambda>2$ bring the count to $d$ distinct roots.

For a torsion root $\zeta$ every conjugate of $\zeta+\zeta^{d-1}$ has modulus at most $\sum_i\lvert [X^i]G\rvert/T<1$.
Its integral norm forces $\zeta^{d-2}=-1$.
The equation $\zeta^d=-1$ holds directly in (6) and modulo $\ell$ in (7).
Division by the unit $\zeta^{d-2}$ then gives $\zeta^2=1$, impossible since $d-2$ is even and the latter quotient is a nonzero ring of odd characteristic.
Each monic rational factor is integral with unit constant term, so the factor containing $\lambda$ must contain its inverse.
Any other factor would give only unit-circle roots whose power polynomials have bounded integral coefficients, forcing repetition and torsion.
This proves irreducibility.
For each positive power the conjugate product has rational coefficients and all its roots satisfy the minimal polynomial of $\lambda^j$.
The unique exterior root has multiplicity one, so that minimal polynomial occurs exactly once and has degree $d$.

### Application and source scope

For a common prime the support of $X^{t-r}A-B$ lies in $[0,L-1-r]$ and $[t-r,t]$.
The blocks are disjoint since $t\ge d$, and the monic high term survives.
Divisibility by the whole monic reduction gives gcd degree $d$ including multiplicities.
The irreducible nontorsion unit hypothesis therefore permits C904 v49 (6) with block count two, $w=L-1$, $\eta=1$ and $D=t\le(C+1)d$.
This gives $m(P)L(1+\log_p(L+1))^3\gg_C1$ uniformly in the prime.
At a strict decrease, a zero root is removable and a proper factor of positive measure would be a lower-degree competitor by additivity.
Thus a monic record of positive measure is irreducible and nontorsion.
Along shrinking records we eventually have $m(P)<\log\theta_0$, so Smyth's strict threshold gives reciprocity and the absence of roots $\pm1$ gives even degree.
For $e_p>0$ take $L=1$ and use $1+\log_p2\le2$.
Any bounded subsequence of $N/d$ would give a positive uniform lower bound there, contradicting shrinking measure.
The denominator test supplies no general common prime, and the two families have $m(P)=\log\lambda>\log 2$.
The bound for $g_p/(be_p)$ on shrinking records and a general quadratic upper bound remain open in this argument.

I checked the source uses against the cited local inspections and reused the recorded reviews only at the input interfaces bound below.
Den09 supplies the natural logarithm and probability normalization.
Hay59 (1.2) applies at radius one since the constant term is nonzero, and its boundary treatment permits unit-circle zeros.
Adding the interior corrections to the logarithm of the constant term yields the root sum with multiplicities.
HL04 supplies context for condensation, and the finite interval and complementary minor calculations were checked directly.
Smy08 identifies the torsion criterion used for a monic factor with nonzero constant term.
I found no unresolved source premise in these uses.
This review includes no fresh inspection of the original editions or independent re-audit of the full proofs behind the accepted inputs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v252 context](../../claims/Yin_C_G0933_v252.md#origin) | I checked the comparison with the product criterion and the scope of the depth question. |
| [Finding](#finding) | [C933 v252 statement](../../claims/Yin_C_G0933_v252.md#statement) | I checked all hypotheses, quantifiers, endpoints and assertions (1) through (7). |
| [Finding](#finding) | [Complementary minors](../../claims/Yin_C_G0933_v252.md#moments) | I verified both signs, the indices of the inverse and the remainder functional in (8) and (9). |
| [Finding](#finding) | [Finite interval](../../claims/Yin_C_G0933_v252.md#interval) | I checked (10), both directions of (2), scalarity and the sharp nonvanishing length. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0933_v252.md#denominator) | I checked the surviving center, primitivity, exact valuations and uniform optimality. |
| [Finding](#finding) | [Prime powers](../../claims/Yin_C_G0933_v252.md#depth) | I checked the congruence implications, infinite depth and both nonzero determinants in (6). |
| [Finding](#finding) | [Multiplier](../../claims/Yin_C_G0933_v252.md#lift) | I checked the integral equations, central factor two, invertible derivative and precision in (11). |
| [Finding](#finding) | [Quadratic loss](../../claims/Yin_C_G0933_v252.md#loss) | I checked all support endpoints, displacement bounds and the equality witness for (7). |
| [Finding](#finding) | [Root structure](../../claims/Yin_C_G0933_v252.md#roots) | I checked both choices of coefficients, root counts, torsion exclusion, irreducibility and all power degrees. |
| [Finding](#finding) | [Small measure](../../claims/Yin_C_G0933_v252.md#limits) | I checked the full overlap, uniform constant, record quantifiers and remaining limitations. |
| [Finding](#finding) | [Joint problem](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total logarithmic normalization for context only. |
| [Finding](#finding) | [C910 v18](../../claims/Yin_C_G0910_v18.md#statement) | I compared the prefix, measure ceiling and discriminant floor in (1). |
| [Finding](#finding) | [C933 v65](../../claims/Yin_C_G0933_v65.md#statement) | I checked the elementary symmetric determinant in (2) and the fixed record scope of the prime estimates. |
| [Finding](#finding) | [C933 v65 condensation](../../claims/Yin_C_G0933_v65.md#condensation) | I checked the sign change from (21) upon passing to Hankel order. |
| [Finding](#finding) | [C931 v9](../../claims/Yin_C_G0931_v9.md#recurrence) | I checked the deletion and overlapping row argument in and after (6) at the finite endpoints used here. |
| [Finding](#finding) | [C1038 v3](../../claims/Yin_C_G1038_v3.md#statement) | I used only the prescribed central reduction (1) to test the denominator formula. |
| [Finding](#finding) | [R3424](Yin_R_G3424_v1.md#finding) | I checked the existing coverage of the central reduction and its unit numerator. |
| [Finding](#finding) | [C251 v1](../../claims/Yin_C_G0251_v1.md#scalar-period-multiplier-order) | I compared (2) at the original order in the nontorsion irreducible case modulo a prime. |
| [Finding](#finding) | [C904 v49 assumptions](../../claims/Yin_C_G0904_v49.md#statement) | I checked the unit, height, width and multiplicity conventions for the modular estimate. |
| [Finding](#finding) | [C904 v49 blocks](../../claims/Yin_C_G0904_v49.md#blocks) | I checked the substitution of two intervals with full overlap into (6), including width zero. |
| [Finding](#finding) | [C904 v49 selection](../../claims/Yin_C_G0904_v49.md#decision-growing-support-in-progressions) | I checked the selected proof and review for the modular bound and its block consequence. |
| [Finding](#finding) | [R562 v1676](Yin_R_G0562_v1676.md#finding) | I checked the recorded coverage of the uniform block bound and repeated residue factors. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), strict decrease, eventual irreducibility and the reciprocal reduction. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the adoption of the strict record argument and its threshold input. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of the strict record reduction. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published 1971 inspection and the coefficient lemma qualification. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the recorded strict threshold from printed page 169 for the eventual record class. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the inspection of arXiv v1, Section 1, pages 1–2, for probability arclength and natural logarithms. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction retaining the leading coefficient and boundary roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition inspection of Part I, Section 1.2, pages 3–4, for (1.2) and its boundary convention. |
| [Finding](#finding) | [HL04](../literature/HL04/readme.md#recurrence) | I checked the recorded arXiv v4 comparison to Theorem 1.8 and (2.8) on pages 4 and 6–7. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the arXiv v2 inspection of Kronecker’s criterion on page 322 at the irreducible factor scope. |
