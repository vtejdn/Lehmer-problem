---
author: Yin
---

# Independent review of reciprocal square prediction at every width

## Finding

At 2026-12-27T09:08 UTC I found no mathematical gap in the full argument of [C345 v989](../../claims/Yin_C_G0345_v989.md#statement), including (1)–(12), the example and the stated limits.
I reviewed the working file with SHA-256 `0D674F17DA63327DEA89406BC4B757868683ABA8FC4EDD309442D8F2E1E5B15C`.
The conclusions give necessary conditions on a hypothetical sequence with positive total logarithmic measures tending to zero.
This finding gives no Task verdict.

Sheng Yin is the human record author.
I acted as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed candidate, review instructions and startup facts from the main agent.
I first checked the argument against the mathematical passages available before the assessment histories of its inputs.
While locating the cited sections I also saw headings from linked Task and strategy materials, including unrelated historical outcomes.
I used none of those headings in forming my findings.
After forming them I checked the selected input decisions, the cited proofs placed after the histories in C499, C392 and C209, the relevant source records and the applicable findings.
I used no development dialogue, author defense or draft.

### Prediction and the circle

The weight $W=z^{-d}P^2=|P|^2$ vanishes at only finitely many circle points.
Every nonzero coefficient vector therefore has strictly positive Gram form.
The Toeplitz section of C147 v77 at degree $r$ is $G_{r+1}$ here, with trailing principal block $G_r$.
Fixing the constant coefficient to one and solving on that block gives a real rational minimizer and the Schur complement $c=\Delta_{r+1}/\Delta_r$.
Testing orthogonality against $D-1$ gives the constant Fourier coefficient of $WD$ as $c$.
The next $r$ coefficients vanish, giving the gap at degrees $d+1$ through $N$ in $X$.
The same invertible system determines every $V$ from $V(0)$ and then $U$ is fixed by truncation.
At $r=0$ the denominator is constant and $\Delta_0=1$.
At $r=d$ the two degree caps are half the degree of $P^2$ and the order is $2d+1$.
Writing $s=\deg D$, the actual top degree $2d+s>d$ forces a nonzero tail of degree $d+s-r-1$ after the shift, giving both degree bounds in (1).

Reversal at $2d+r$ leaves exponents $N$ on $A^*$ and zero on $B^*$ with the specified padding.
Eliminating $P^2$ gives $AD^*-B^*D=z^N(A^*D-zBD^*)$.
The degree bound on the left and $A^*(0)D(0)=c$ fix the bracket even when $s<r$.
On multiplying by $P^2$ the two mixed terms cancel since $n=N+1$, yielding (6).
Adding the boundary conjugate $z^{-d}A\overline D$ to $c+zBD^*$ gives $c+|PD|^2$.
Thus the real part of $A^*D$ is at least $c/2$ throughout the closed disk by the minimum principle for harmonic functions.
This excludes every zero of $D$ and $A^*$ there, including at the circle zeros of $P$.
Since $A(0)=1$ and $\deg A=d$, all roots of $A$ are strictly interior.

The root product gives $m(D)=0$, $m(A)=\log c$ and $m(X)=2\mu$.
Strict concavity of the logarithm gives $c>e^{2\mu}$ since the top correlation of $PD$ is the product of its nonzero leading coefficient and its constant coefficient one.
The isolated logarithmic singularities are integrable.
Root separation gives $\gcd(A,D)=1$.
A shared root of $A$ and $P$ would force divisibility over the rationals by irreducibility, then $A=P$ by degree and constant term, contradicting $c>1$.
It follows that $A$ is coprime to $X$ and hence to $B$.

### The two joint heights

Equation (6) gives $|A|\ge\sqrt c\,|P|$ and $A$ never vanishes on the circle.
At a circle zero of $P$ the numerator $X$ itself vanishes, so $|X/A|\le |PD|/\sqrt c$ holds everywhere.
The integral of $\log^+|X/A|$ is $b$.
For $u\ge1$ the maximum of $(\log u)/u^2$ occurs at $\sqrt e$, and $|PD|/\sqrt c$ has squared norm one.
Also $\log^+(|PD|/\sqrt c)\le |PD-1|$ and $\|PD-1\|_2^2=c-1$ by the constant coefficient.
These give both bounds for $b$.
Factoring $D$ out of the maximum gives $h(X,D)=2h(P,1)$.
Replacing $X$ by $A$ with $D$ fixed costs at most $b$ downwards and at most $h(X,A)-m(X)=\log c+b-2\mu$ upwards, by taking the two positive logarithmic ratios almost everywhere.
This verifies (2).
The joint height alternative of v985 applies to $(P,1)$ without any agreement hypothesis.
The degree bound is $d$ and the multiplicities are one and zero.
Any bounded subsequence of $h(P,1)$ would therefore bound $\mu$ away from zero.
The absolute bound for $b$ makes the first divergence in (5) uniform in $r$.

### Determinants and primitive normalization

In the first coefficient matrix the lower right block has entry $(i,j)$ equal to the correlation at $i-j$.
The other diagonal block is the identity and the lower left block vanishes, giving determinant $\Delta_r$.
Multiplication by $D$ modulo $z^n$ has unit diagonal and replaces $z^jP^2$ by $z^jA$ there.
All resulting columns have degree at most $N$.
Removing the constant row and its only contributing column, then shifting down, leaves $d$ columns from $D$ and $r$ from $A$.
The rows of degrees $d+s$ through $d+r-1$ select a triangular block with diagonal $c$.
Thus the absolute determinant is $c^{r-s}|\operatorname{Res}(A,D)|$, with the empty case equal to one at $r=0$.

The first adjugate entry is $\Delta_r$.
For the full adjugate column $v$, division by its positive gcd $g$ gives a primitive integral vector with constant coefficient $\kappa=\Delta_r/g$ even when some entries vanish.
Since $D(0)=1$, every scalar making $D$ integral is an integer and the gcd identity forces it to be divisible by $\kappa$.
Truncation gives integral $\kappa A,\kappa B$, and multiplication by the integral inverse of $P^2$ modulo $z^n$ recovers every coefficient of $\kappa D$ from $\kappa A$.
A common divisor of the coefficients of $\kappa A$ therefore divides all coefficients of $\kappa D$.
Thus both members are primitive and the only jointly primitive integral solutions differ by sign.
Scaling both entries multiplies the padded resultant by $\kappa^{d+r}$ and adds $\log\kappa$ to each measure and once to each joint height.
At the reciprocal of a root of maximal modulus $R>1$, vanishing of $H$ gives $\kappa R\le\sum_{j\ge1}|u_j|\le\sum_{j\ge1}u_j^2=\kappa^2(c-1)$.
The leading coefficient $\kappa c$ is integral, so $\kappa(c-1)\ge2$.

At the roots of $A$ counted with multiplicity, the full factor $c^{2d+r}$ first gives $\Delta_r|\operatorname{Res}(P,A)|^2$.
Substitution of $X=z^n B$ at those roots contributes $c^{-n}$ by their product, leaving $c^{d-1}$, exactly the leading coefficient factor for the padded degree of $B$ in (7).
The second determinant has $d-1$ columns from $A$ and $d$ from $B$ even if $\deg B<d-1$.
The reciprocal of $A^*$ is analytic beyond the closed disk and truncated multiplication has determinant $c^{-(2d-1)}$.
Parseval bounds each transformed column norm by the full boundary norm after division.
Each column in the first group has norm at most one, and (6) bounds each squared norm in the second group by $1-c\|P/A^*\|_2^2\le1-e^{2\mu}/c$ since $m(A^*)=\log c$.
The nonzero integer $\operatorname{Res}(P,\kappa A)$ and the column volume bound therefore give
$$
 \Delta_r\kappa^{-2d}\le
 \Delta_r|\operatorname{Res}(P,A)|^2
 \le c^{2d-1}(1-e^{2\mu}/c)^{d/2}.
$$
Taking the root of order $d$ gives the first lower bound in (3).
Nested trial spaces give $\Delta_r=\prod_{0\le j<r}c_j\ge c^r$, proving the second.

### The moment and the width bounds

In $\operatorname{Re}\int zH'\overline H\,d\nu$ the term with $PzD'$ vanishes by orthogonality.
Reciprocity gives $zP'=dP-z^d\overline{zP'}$ on the circle, so multiplication by $\overline P$ and taking real parts gives $(d/2)|P|^2$ even at zeros.
This proves (8) with the full factor $\kappa^2$.
Bounding the left side by $N\kappa^2(c-1)$ yields $(2N-d)(c-1)\ge d$.

For $s$ shifts, evaluation at the distinct roots has rank $d$ and the shift matrix has a unit triangular last minor of size $s$.
In the complementary minor calculation a right inverse of evaluation adjoined to the shift matrix has absolute determinant $\mathfrak d^{-1/2}$ by that minor and the initial Vandermonde block.
Squaring the complementary identities and summing gives (9), including the empty shift matrix.
The squared row lengths are at most $(d+s)\max(1,|\alpha_i|)^{2(d+s-1)}$.
Their product uses total measure, so $s=r+1$ bounds $c^{r+1}$ and $s=r$ bounds $\kappa$ exactly as in (4).

The coefficient bound $e^\mu\binom di$ gives only finitely many polynomials in bounded degree with bounded measure, forcing $d\to\infty$ on a shrinking sequence.
When $r/(d\log(2d))\to\infty$, both $\log d$ and $\log((N+1)/d)$ are $o((r+1)/d)$ and $N\mu/(r+1)\to0$.
Using $\mathfrak d\ge1$ gives $c\to1$ and then $h(X,A)\to0$ by (2), including the proposed rounded width.
Conversely the moment forces $r/d\to\infty$ if $c\to1$.

### Integral blocks and arbitrary widths

The normal equations are the correlations of $H$ with $z^jP$ for $1\le j\le r$, giving (10).
A zero block of length $d$ propagates in either available direction by $p_0=p_d=1$ until the whole tail vanishes, contradicting $c>1$.
This also covers the single block when $r=0$.
Each disjoint block starting at $1+id$ contributes at least $1+id$ to (8), giving $q(q-1)+2q/d$ after multiplication by $2/d$.
As $t\to\infty$ any subsequence with bounded $\kappa/t$ has $(t-3+1/d)\log c\le2\log\kappa=O(\log t)$ by (3).
Thus $c\to1$ there and $q/t\to1$ proves the unconditional lower limit for $\kappa/t$.

Fix an integer $L\ge2$ large enough for both forms of v332 (1) at degree one in the second variable.
The truncated inverse supplies a competitor for (11) and positive integral squared norms have a least value.
For every such $S$, the order of $PS$ is below $Ld$ and its degree is at least $d$, so both integral rows are nonzero.
A bounded subsequence of squared norms bounds $m(PS)$ by $\mu+\log\|S\|_2$.
The whole polynomial $U+yV$ has row support in $[-d,d]$ and phase zero at substitution exponent $Ld$.
The common row factor adds the same nonnegative measure to both means, so the error bound with $m(PS)$ on the right stays bounded for this fixed $L$.
Logarithmic integrability and the linear root formula in $y$ give the other mean as $h(U,V)$, bounding $m(U)$.
With $a=\operatorname{ord}_0 S=\operatorname{ord}_0 U<d$, division of both $U,S$ by $z^a$ preserves the measures and gives equal nonzero constants.
The new numerator has degree below $d$, so $P$ cannot divide it.
The denominator degree is below $Ld$ and the agreement order after multiplication by $P$ is at least $Ld-a\ge d$.
Thus v985 (3) applies with $K=L$, $\delta=1$ and eventually $\mu\le1$, contradicting shrinking positive measure.
This proves $\lambda(P)\to\infty$.

For a length $Ld$ block starting at $j$, the coefficient at $d\le k<Ld$ reduces by reciprocity to (10) at $j+k-d$, between $1$ and $N-d=r$ inclusive.
The block is nonzero and satisfies (11).
Summing $(1+iLd)\lambda(P)$ over $0\le i<q_L$ in (8) gives (12).
For $t\ge4L$ both $q_L$ and $q_L-1$ are at least $t/(2L)$, proving the claimed lower bound.

For $t<4L$ a bounded subsequence of $\kappa\sqrt c/t$ would bound $2\mu+\log(\kappa^2c)$.
The cleared pair $\kappa X,\kappa A$ has common constant $\kappa$, degree bound $d+N$ and agreement order $N+1\ge(d+N)/2$.
Reciprocity and $\mu>0$ supply an interior root of $P$, so $P$ cannot divide $D$ and the two multiplicities are exactly two and zero.
In v985 (1)–(2) the degree fraction is $1/(1+t)>1/(1+4L)$, a contradiction.
Every infinite subsequence has infinitely many indices in at least one of the two ranges, proving (5).
Bounded $c$ immediately gives $\kappa/t\to\infty$.
For $r\ge(2+\varepsilon)d$ a bounded ratio on a subsequence would bound $\kappa$ and hence $c$ by $c^\varepsilon\le\kappa^2$ if $t$ stayed bounded, or give $c\to1$ along a further subsequence with $t\to\infty$.
Both possibilities contradict (5).

### Example and scope

For a power of two $s$, the translated monic polynomial reduces to $z^{2s}$ modulo two and has constant coefficient $-2$.
Gauss's lemma would give monic integral factors in a proper factorization, both with even constants, which is impossible.
Power substitution preserves the mean, giving $\mu=\log(2+\sqrt3)$.
The correlations $18,-8,1$ yield $s$ blocks of determinant $18^2-8^2=260$ in $G_{2s}$.
The nonzero right side $(8,-1)$ gives $(136,46)/260$ at positions $s,2s$.
Consequently $c=(2340-544+23)/130=1819/130$ and $\kappa=130$ since $23$ is coprime to $130$.

For $r/d$ bounded above and away from zero, (4) gives bounded $c$ under the stated discriminant condition and permits a logarithmic loss in $\log c$ with only integrality.
C147 v84 requires a coprime pair, which excludes $F=G=P$.
For C147 v93 the single row identity $(1-z)P=N_q(z^m)-zD_q(z^m)$ suffices.
At $r\le m-2$ the blocks after multiplication by $D$ are disjoint, and the $q+1$ initial coefficients sum to $q+2$.
By Cauchy–Schwarz their sum of squares is at least $(q+2)^2/(q+1)$ and by Parseval it is at most $4c_r$ since $|1-z|\le2$.
This verifies the single row estimate directly.
Here $r/d\le1/q$ and the allowed $m$ give $\mu\to\log 2$.
In the notation of C917 v81 the choice $L\asymp(\log t)^{1/4}$ gives $H_t/L^2\to\infty$ while the product degree is negligible relative to the width.
Monotonicity transfers divergence to every fixed positive degree multiple for these reducible products of logarithmic measure zero.

The strict record argument uses attainment by coefficient finiteness, irreducibility by additivity at a strict drop and Smyth's strict threshold for reciprocity.
If the unrestricted gap fails, this supplies monic reciprocal irreducible inputs with constant coefficient one.
At $r=d$ the moment forbids convergence to one, and bounded $c$ on shrinking inputs would force $\kappa\to\infty$.
At superlinear widths $\deg D/d\ge(r+1-d)/d\to\infty$ and the degree fraction in v985 tends to zero.
The proof leaves the uniform upper bound at equal degrees and the unrestricted gap undecided.

### Evidence and limits

I found the local source evidence sufficient at the stated interfaces.
I used Den09 v1 for the logarithmic integral and root product, JT26 v1 for the ordinary resultant convention and Smy08 v2 for the discriminant.
For the two main estimates I checked the substitutions against the fixed statements and compared the applicable independent findings in R2279 and R562 v332.
I checked the finite algebra and inequalities above directly, including the interfaces whose selected records in C499, C392 and C209 are self-reviews.
I reused the recorded source inspections and the cited input results at their indicated scopes.
I did not re-audit the original external proofs or the entire transitive chain for Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v989 question](../../claims/Yin_C_G0345_v989.md#origin) | I checked the roles of the half degree equations and the reversal calculation. |
| [Finding](#finding) | [C345 v989 statement](../../claims/Yin_C_G0345_v989.md#statement) | I checked the full hypotheses, normalizations, degree bounds, inequalities and sequence quantifiers in (1)–(5). |
| [Finding](#finding) | [C345 v989 normal equations](../../claims/Yin_C_G0345_v989.md#equations) | I checked uniqueness, both reversals, strict root locations including circle zeros of $P$, coprimality and strict Jensen inequality. |
| [Finding](#finding) | [C345 v989 heights](../../claims/Yin_C_G0345_v989.md#heights) | I checked the two bounds for the excess, both height comparisons and uniform divergence. |
| [Finding](#finding) | [C345 v989 approximation determinant](../../claims/Yin_C_G0345_v989.md#resultant) | I checked the padded determinant, the cofactor gcd, primitive solutions, scaling and the integer lower bound. |
| [Finding](#finding) | [C345 v989 second resultant](../../claims/Yin_C_G0345_v989.md#second) | I checked multiplicities, leading coefficients, the truncated determinant and both lower bounds for the clearing integer. |
| [Finding](#finding) | [C345 v989 moment and volume](../../claims/Yin_C_G0345_v989.md#width) | I checked (8)–(9), the empty section, the logarithmic estimates and the limits in both directions. |
| [Finding](#finding) | [C345 v989 integral blocks](../../claims/Yin_C_G0345_v989.md#blocks) | I checked propagation, both block lengths, the minimum in (11), the uniform comparison and all endpoints in (12). |
| [Finding](#finding) | [C345 v989 integral costs](../../claims/Yin_C_G0345_v989.md#integral) | I checked the cleared pair, the degree fraction, the two ranges of widths and both consequences for the scalar. |
| [Finding](#finding) | [C345 v989 example](../../claims/Yin_C_G0345_v989.md#example) | I checked irreducibility, the measure, the block determinant, the predictor and the least denominator. |
| [Finding](#finding) | [C345 v989 scope](../../claims/Yin_C_G0345_v989.md#limits) | I checked the discriminant qualification, both prediction comparisons, strict records and the remaining limitations. |
| [Finding](#finding) | [L493 v1](../../ledger/Yin_L_G0493_v1.md#question) | I compared the homogeneous equations before cancellation at degree twice the cap. |
| [Finding](#finding) | [L493 v2](../../ledger/Yin_L_G0493_v2.md#question) | I checked how the bracket calculation changes for unequal padding and rational coefficients. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithm, leading coefficient, Haar probability and integrability at zeros in the v1 conventions. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the ordinary resultant product with actual degrees and multiplicities in Section 2 of v1. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic specialization of the discriminant formula in Section 9 of v2. |
| [Finding](#finding) | [C147 v77](../../claims/Yin_C_G0147_v77.md#determinant) | I checked (1) with predictor degree $r$ and Gram size $r+1$, including degree zero. |
| [Finding](#finding) | [C499 v1](../../claims/Yin_C_G0499_v1.md#primitive-two-boundary-normalization) | I checked the exterior root conclusion for the finite optimizer at the shifted index. |
| [Finding](#finding) | [C392 v1](../../claims/Yin_C_G0392_v1.md#primitive-prediction-normalizer) | I checked the inverse column, complete cofactor gcd, constant predictor and strict root exclusion. |
| [Finding](#finding) | [C912 v10](../../claims/Yin_C_G0912_v10.md#prediction) | I checked the integral house estimate with exponent one and the actual clearing integer. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#sylvester) | I checked the column order and triangular multiplication, with padding and the sharper second group estimate supplied in v989. |
| [Finding](#finding) | [C209 v1 kernel](../../claims/Yin_C_G0209_v1.md#argument) | I checked the integral shift basis and its Gram equality in Section 2 for every number of shifts. |
| [Finding](#finding) | [C209 v1 evaluation](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | I checked the arbitrary width root determinant and the full row length bound in (2). |
| [Finding](#finding) | [C147 v228](../../claims/Yin_C_G0147_v228.md#proof) | I checked the complementary minor argument of (5) with distinct roots and rectangular evaluation. |
| [Finding](#finding) | [C345 v983](../../claims/Yin_C_G0345_v983.md#roots) | I compared the square of the volume in (9) at twice the degree. |
| [Finding](#finding) | [C345 v985 factor estimates](../../claims/Yin_C_G0345_v985.md#statement) | I checked the joint alternative on $(P,1)$, (3) on the divided block and (1)–(2) on the cleared pair. |
| [Finding](#finding) | [C345 v985 agreement](../../claims/Yin_C_G0345_v985.md#contact) | I checked how cancellation and normalization preserve the needed bounds and multiplicity differences. |
| [Finding](#finding) | [C345 v985 span](../../claims/Yin_C_G0345_v985.md#span) | I checked how the bound on the joint height gives a bounded number of terms in proportional span. |
| [Finding](#finding) | [C345 v985 evaluation](../../claims/Yin_C_G0345_v985.md#evaluation) | I checked the dependence on the degree fraction and the parameters in (3). |
| [Finding](#finding) | [C345 v332 comparison](../../claims/Yin_C_G0345_v332.md#statement) | I checked (1) for integral rows at degree one in the second variable at a sufficiently large fixed ratio and phase zero. |
| [Finding](#finding) | [C345 v332 common content](../../claims/Yin_C_G0345_v332.md#comparison) | I checked absorption with the diagonal mean on the right and reinsertion of the full row gcd. |
| [Finding](#finding) | [C934 v1](../../claims/Yin_C_G0934_v1.md#identity) | I checked the use of Gauss's lemma for monic integral factorization through the Hun74 reference in this passage. |
| [Finding](#finding) | [C147 v84 assumptions](../../claims/Yin_C_G0147_v84.md#energy) | I checked the joint weight, the coprimality hypothesis and the resultant parameter. |
| [Finding](#finding) | [C147 v84 linear bound](../../claims/Yin_C_G0147_v84.md#section) | I checked why (2)–(3) for the paired weight do not apply with identical rows. |
| [Finding](#finding) | [C147 v84 Salem example](../../claims/Yin_C_G0147_v84.md#salem) | I checked that (5) concerns relative convergence for the paired prediction. |
| [Finding](#finding) | [C147 v93 Salem family](../../claims/Yin_C_G0147_v93.md#family) | I checked the admissible multiples, the middle identity of (1) and the uniform limit of the measure. |
| [Finding](#finding) | [C147 v93 weights](../../claims/Yin_C_G0147_v93.md#powers) | I identified the single summand used from the paired weight at exponent one. |
| [Finding](#finding) | [C147 v93 blocks](../../claims/Yin_C_G0147_v93.md#prediction) | I checked the single row contribution in (3) through the last disjoint width. |
| [Finding](#finding) | [C917 v81 grids](../../claims/Yin_C_G0917_v81.md#grids) | I checked the constant term, squarefreeness and degree of the primitive product. |
| [Finding](#finding) | [C917 v81 consecutive orders](../../claims/Yin_C_G0917_v81.md#block) | I checked the parameters of (2) yielding divergence at widths growing faster than the degree. |
| [Finding](#finding) | [C917 v81 primitive nodes](../../claims/Yin_C_G0917_v81.md#arcs) | I checked that the layer with unit numerator in the displacement retains primitive nodes. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict degree drops, monic irreducibility and reciprocity needed to obtain shrinking inputs. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the Kronecker convention used for monic factors with unit constant term in the Salem comparison. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and inspection scope for the record reduction. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 and the exclusions of zero and one. |
| [Finding](#finding) | [R2279](Yin_R_G2279_v1.md#finding) | I checked the existing coverage of all three uses of v985, including the unequal multiplicities and uniform constants. |
| [Finding](#finding) | [R562 v332](Yin_R_G0562_v332.md#primitive-relative-band-gap-review) | I checked the existing coverage of the diagonal estimate and common factor in v332. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | I checked the recorded inspection of the Hun74 factorization passages. |
| [Finding](#finding) | [R1346](Yin_R_G1346_v1.md#finding) | I checked the existing coverage of the Salem family and disjoint coefficient intervals. |
| [Finding](#finding) | [R1614](Yin_R_G1614_v1.md#finding) | I checked the coverage of the primitive grid bound and the resolved comparison used there. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the prior coverage of the strict record reduction and its source boundary. |
