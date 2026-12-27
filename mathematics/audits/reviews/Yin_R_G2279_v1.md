---
author: Yin
---

# Independent review of the factor bound and the obstruction for all approximating pairs

## Finding

At 2026-12-27T08:17 UTC I found no mathematical gap in the full argument of [C345 v985](../../claims/Yin_C_G0345_v985.md#statement), including the alternative joint height hypothesis, the specialization (3) and the limit (5).
I reviewed the working file with SHA-256 `53810B619EEE2B295893A57F570B9768734D1B18BEC205EEDC1FE4488399907D`.
This finding covers that intermediate result only.
On any hypothetical shrinking record sequence, (5) excludes a uniformly bounded measure sum for pairs from (4).
The existence of such a sequence remains undecided.

I acted as a separate Codex reviewer for Sheng Yin in a fresh context and took no part in developing or repairing the proof.
I received the fixed input, the scope and points to check, the human requirements and the main agent's startup information.
I formed my first findings from the candidate and the relevant mathematical passages of its local inputs before consulting the selected input decisions, source inspection records and applicable prior findings.
I used no development dialogue, author defense, drafts or prior verdict on this candidate.

### Cancellation and the height bound

All logarithms are natural and the circle has mass one.
The one-variable root product gives additivity, nonnegativity on nonzero integer polynomials and $m(C)\ge\log|C(0)|$ when $C(0)\ne0$.
Finite multiplicities at circle zeros cause integrable logarithmic singularities.
Gauss's lemma gives integral quotients on removing a primitive representative of the rational gcd.
Removing common scalar content still leaves integer polynomials and subtracts the same measure from each.
Cancellation removes the minimum of the two multiplicities of every primitive irreducible, so each specified factor survives on exactly one side.

In (1) every divisor removed has nonzero constant coefficient, hence is invertible in $\mathbb Q[z]/(z^n)$.
The reduced integral pair retains the agreement and a common nonzero integer constant $a$.
For its degrees $r,t$ the normalized pair has constant terms one, no common root and measure sum $M=m(X)+m(Y)-2\log|a|\le H$, with both measures nonnegative.
The resultant has modulus $|\operatorname{Res}(X,Y)|/|a|^{r+t}$ after normalization, so the loss $b$ in v961 satisfies $b\le (r+t)\log|a|/N\le 2\log|a|\le H$.
The same homogeneity holds for one constant member, and two constants leave no factor to test.
For example, $X=2+z^N$ and $Y=2+2z^N$ agree to order $N$ and have normalized resultant of modulus $2^{-N}$, so the loss can be positive.
Applying v961 (1) to $X/a,Y/a$ with degree bound $N$, order $n$ and approximant $1/1$ gives $h(X,Y)\le C_\delta(1+M+b)+\log|a|$ for the reduced pair.
This bound depends only on $H,\delta$.

In the alternative case the identity $h(GX,GY)=m(G)+h(X,Y)$ follows by factoring the maximum almost everywhere.
It permits cancellation also when both inputs vanish at zero, since $m(z)=0$.
For example, $X=z(2z-1)^2$ and $Y=z^2(2z-1)$ reduce to $2z-1$ and $z$, with the nonmonic factor retained.
A single upper bound for both cases is obtained by taking the maximum of $H$ and the preceding uniform estimate.

### Separation of supports and evaluation

Choose an integer $L\ge2$ bounding both sums of absolute coefficients in C147 v199 (2) for this common upper bound.
That result applies to nonzero integral pairs with arbitrary constant terms and gives $UY=VX$ even if the presentation has common factors.
Integrality bounds the size of the union of supports by $2L$.
A group with extremes $p,q$ contributes to both products only in $[p,q+N]$.
The next group starts strictly beyond $q+N$.
A gap equal to $N$ has to stay inside the group because the intervals could meet at an endpoint.
Thus equality holds separately for each group, and vanishing of one member forces the other to vanish, contradicting the nonempty support there.
Dividing both by $z^p$ gives degrees at most $q-p\le(2L-1)N$.
Coprimality in $\mathbb Q[z]$ now forces $X$ to divide the shifted part of $U$ and $Y$ to divide the shifted part of $V$.
This works for every surviving factor on either side, with the same $L$.

Take any such $P$ with $m(P)>0$ and any root $\alpha$.
The constant term condition excludes zero and the height formula for a primitive minimal polynomial gives $h_{\rm abs}(\alpha)=m(P)/d>0$, including the leading coefficient contribution.
In particular $\alpha$ has infinite multiplicative order.
The corresponding shifted polynomial cannot be a monomial since it vanishes at $\alpha$.
Its support gives $2\le s\le L$ distinct powers with nonzero rational coefficients in a vanishing relation.
Their relative heights satisfy
$$
 h_{\rm abs}(\alpha^{b_i}/\alpha^{b_1})
 = |b_i-b_1|\,m(P)/d \le 2LN\,m(P)/d .
$$
Here positive powers scale all local logarithms and inversion preserves height by the product formula.
If the upper bound were below $\eta_L$ in v300 (1), a nonzero power of $\alpha$ would be torsion by (2) there.
Consequently $c(H,\delta)=\eta_L/(2L)$ works, including equality at the threshold.
Equal multiplicities would remove the factor entirely from the reduced quotient.

### Rational approximations and all integral solutions

For (3), $PD$ and $A$ have equal nonzero constant term by the positive contact order, and $P$ occurs only in $PD$ even if $P$ divides $D$.
The sum of their measures is at most $1+H$.
With $N=\lceil(1+K)d\rceil\le(K+2)d$ both degrees fit and $n\ge\delta N/(K+2)$.
Hence $\eta=c(1+H,\delta/(K+2))/(K+2)$ suffices.
For a rational pair the bounds must hold on the actual integral normalization used, since a common scalar of modulus different from one changes both measures.

The $2m+1$ coefficient equations in (4) have a nontrivial rational kernel on the space of $2m+2$ coefficients, and clearing denominators gives an integral solution.
For any nonzero solution, $D=0$ would force $A=0$ by degree.
Since $P(0)=1$, the product $PD$ has the same order at zero $b\le m$ as $D$, which forces $A$ to have that order too.
Division by $z^b$ preserves both measures, makes the denominator nonzero at zero and preserves agreement modulo $z^{2m+1-b}$ with $2m+1-b\ge m+1$.
The new numerator has degree at most $m-b<d$, so it is indivisible by $P$.
This proves applicability of (3) with $K=1,\delta=1/2$ for every such pair under any fixed measure budget once $m(P)\le1$.

If the infima failed to tend to infinity, some subsequence would have infima bounded by a finite $B\ge0$.
Choose one pair on each of those indices with sum at most $B+1$.
The common positive lower bound $\eta(1,B+1,1/2)$ contradicts $0<m(P)\to0$.
This argument needs neither attainment nor uniqueness of a solution.
The dimension count supplies existence alone.

Under failure of the unrestricted gap, the coefficient bound $2\binom ji$ at measure at most $\log 2$ gives attainment of the positive minima up to each degree.
Infinitely many strict decreases then occur.
Below $\log 2$, a strict decrease forces a unit leading coefficient and excludes a zero root and every proper factorization by additivity and nonnegativity.
After a sign change the minimizer is monic.
Eventually Smyth's strict threshold gives reciprocity, hence constant coefficient one and even degree by inverse pairing without roots at $\pm1$.
This is the precise use of the records in v953.
The argument supplies no Task verdict.

### Input evidence and limits

I checked v961 (1) for coprime complex polynomials and compared [R2167](Yin_R_G2167_v1.md#finding) and [R2168](Yin_R_G2168_v1.md#finding).
The [root evaluations](../../claims/Yin_C_G0917_v87.md#arithmetic) give the resultant with its actual degrees and the [energy inequality](../../claims/Yin_C_G0917_v87.md#energy) allows constant entries.
The [radius estimate](../../claims/Yin_C_G0345_v956.md#radius), [radial estimates](../../claims/Yin_C_G0345_v956.md#radial), [kernel bound](../../claims/Yin_C_G0345_v956.md#scale) and [continuation](../../claims/Yin_C_G0345_v956.md#propagation) allow the two losses proportional to the unknown height to be absorbed with parameters depending only on the agreement fraction.
In v199 the first surviving integer coefficient gives separation even with zero initial coefficients.
The finite choice of thresholds precedes the choice of shifts, and the truncation and rounding errors together are strictly below the separation, as checked against [R1473](Yin_R_G1473_v1.md#finding).
For v300 I checked the [phase argument](../../claims/Yin_C_G0345_v300.md#phase) against [R562 v300](Yin_R_G0562_v300.md#sparse-small-height-relations-review).
Under negation the pair quotients eventually avoid every fixed finite subgroup, and the full embedding average pushes forward uniformly to their conjugates.
The bounded phase test in Bilu's Theorem 1.1 therefore sends the off-diagonal entries to zero while the normalized rational coefficients keep diagonal mass at least one.
The relative height bound drives the radii to one in probability, so the bounded phase sum would have second moment tending to zero.

I found the recorded source evidence sufficient for these uses.
I used Den09 v1 for the logarithmic integral and Smy08 v2 for the degree conversion, which avoids the normalization issue flagged in Den09.
The resultant above is the ordinary resultant of the two actual polynomials, outside the separate minimal-polynomial multiplicity issue in Smy08.
I used the centered Jensen formula in Hay59 and the factorization passage in Hun74, III.6, printed pages 162–164, as checked in [R1932](Yin_R_G1932_v1.md#finding).
I compared [R2112](Yin_R_G2112_v1.md#finding) and [R1890](Yin_R_G1890_v1.md#finding) for the strict record reduction only.
The source checks use the local inspections at their recorded scope, including Bilu's published statement and Smyth's strict inequality on printed page 169.
I did not reopen the external originals or re-audit their proofs.
The earlier degree criterion and L493 supply context only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v985 question](../../claims/Yin_C_G0345_v985.md#origin) | I checked the roles of the earlier degree criterion and dimension count. |
| [Finding](#finding) | [C345 v985 statement](../../claims/Yin_C_G0345_v985.md#statement) | I checked (1)–(3), both height hypotheses, unequal multiplicities and uniformity for each degree. |
| [Finding](#finding) | [C345 v985 contact](../../claims/Yin_C_G0345_v985.md#contact) | I checked integral cancellation, nonunit scaling, the actual resultant and both height bounds. |
| [Finding](#finding) | [C345 v985 span](../../claims/Yin_C_G0345_v985.md#span) | I checked the strict splitting rule, disjoint product intervals, the common shift and divisibility on both sides. |
| [Finding](#finding) | [C345 v985 evaluation](../../claims/Yin_C_G0345_v985.md#evaluation) | I checked the relative heights, strict threshold, factor bound and the substitution for (3). |
| [Finding](#finding) | [C345 v985 automatic pairs](../../claims/Yin_C_G0345_v985.md#automatic) | I checked existence, every nonzero pair, removal of its order, the infimum in (5) and the record application. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the circle probability integral, natural logarithms, multiplicities and monomial invariance. |
| [Finding](#finding) | [C934 v1](../../claims/Yin_C_G0934_v1.md#identity) | I checked the use of Gauss's lemma before localization for primitive integral divisors and their cofactors. |
| [Finding](#finding) | [C345 v961](../../claims/Yin_C_G0345_v961.md#statement) | I checked (1) for the normalized coprime pair, the approximant one and the resultant penalty with degree bound $N$. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | I checked (2) for arbitrary nonzero integer polynomials and a possibly unreduced short presentation. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the finite places and division by the degree of the primitive minimal polynomial. |
| [Finding](#finding) | [C345 v300](../../claims/Yin_C_G0345_v300.md#statement) | I checked (1)–(2) for up to $L$ powers, nonzero rational coefficients and heights relative to one term. |
| [Finding](#finding) | [C345 v953](../../claims/Yin_C_G0345_v953.md#rotations) | I checked the class of shrinking strict records in the opening of this application. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, irreducibility, reciprocity and parity at strict decreases tending to zero. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold for a monic irreducible minimizer with positive measure. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked the dimension-one strictness, height, orbit measure and bounded test used in v300. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered formula (1.2) with integrable boundary zeros for the normalized inputs. |
| [Finding](#finding) | [L493 v1](../../ledger/Yin_L_G0493_v1.md#question) | I verified the dimension count for (4) directly and used the ledger only for context. |
| [Finding](#finding) | [C345 v984](../../claims/Yin_C_G0345_v984.md#short) | I checked the earlier use of a negligible denominator measure for comparison only. |
