---
author: Yin
---

# Independent review of cut polynomials with one exceptional edge

## Finding

At 2026-12-31T09:45 UTC I completed an isolated independent review for Sheng Yin of the entire working [C1015 v1](../../claims/Yin_C_G1015_v1.md#statement) with SHA-256 `5F0291C47DA43F9CBDD899B187636C29DDA34C59388550958827C12D6BDAE878`.
I found no mathematical gap in the stated conclusions and no missing source support for the steps used.
I was the reviewing agent in a fresh context and had no role in developing the proof.
The assignment supplied the fixed candidate, the review scope and the surrounding project status.
I formed my initial findings from the candidate and the relevant mathematical sections of C980 v9, Den09-U001 and Hay59-U001 before consulting the selected interval decision and the pertinent part of R2690.
I then compared the source passages with the actual uses.
I received no proof development dialogue or defense of this candidate.

### The graph and the measure

Each original edge has its own two incidences, and the added edge has two more even when the terminals are already adjacent.
For real $t$ with $|t|\le1$, the constant $1+tx$ is nonzero for $|x|<1$ and dominates $t+x$ in modulus by the displayed difference of squares.
Multiplying the latter term by $y$ with $|y|<1$ gives strict domination, including at both endpoint weights.
For fixed remaining disk variables, setting the two contracted variables to zero gives $\alpha\ne0$.
When $\delta\ne0$, the diagonal quadratic has both roots outside the open disk, so $|\alpha/\delta|\ge1$.
This proves the contraction even at equality, and $\delta=0$ leaves the nonzero constant.
Each contraction retains exactly the choices with equal selection bits on its two groups of incidences.
Induction leaves one bit per vertex, including vertices with a single incidence, since connectivity and the distinct terminals exclude isolated vertices.
Thus each original crossing edge contributes its own factor and the added edge contributes $s$ exactly on $\mathcal B$.
In particular, an existing terminal edge contributes its original weight as well.
Positive vertex weights map the open disk into itself and make the empty and full sets the unique extreme terms.
Complementation pairs weights summing to $N$ even when several sets contribute at the same exponent.
This gives reciprocity for every real parameter and, with disk nonvanishing, all the asserted circle zeros for $|s|\le1$.

The centered Jensen formula applies to $F$ and $D_0F$ since both are analytic across the closed disk and have nonzero constant term.
Adding the interior corrections to $\log|c|+\sum_i\log|\alpha_i|$ retains the leading coefficient and exactly the exterior logarithms, with multiplicity.
Boundary zeros have integrable logarithms and contribute zero.
Consequently monicity gives nonnegativity, and $B(1)>0$ follows already from the singleton $\{u\}$.
The strict sign condition gives $F(1)<0$, while $F$ tends to positive infinity on the positive real axis, forcing an exterior root.

For $\mu=m(F)>0$, C980 v9 applies with $P=F$, $V=B$ and endpoints $a_0=\lambda-1$, $b_0=\lambda+1$.
The target is real monic reciprocal of degree $N\ge2$, and the nonzero real direction has zero constant term and degree below $N$ because every separating set is nonempty and proper.
Both endpoints are positive and $t-\lambda$ runs through the full closed interval $[-1,1]$.
I rechecked the upper estimate directly in the cited slit argument.
The segment omission excludes common interior zeros, the inverse chart is regular at infinity, and the disk map takes zero to zero since $B(0)=0$ and $F(0)=1$.
The inverse is unramified over the value zero, so the subsequent disk automorphism gives exactly the interior zeros of $F$ with their orders.
The normalized finite Blaschke product has value $e^{-\mu}$ at zero by reciprocity and modulus tending uniformly to one on circles approaching the boundary.
The maximum principle on these circles bounds the holomorphically extended quotient by one, hence $(\sqrt{b_0}-\sqrt{a_0})/(\sqrt{b_0}+\sqrt{a_0})\le e^{-\mu}$.
This gives the ratio bound in (2) of C980 v9 without any simplicity or integrality assumption.
Cross multiplication gives $(\lambda+1)(\cosh\mu-1)\le(\lambda-1)(\cosh\mu+1)$, equivalently $\cosh\mu\le\lambda$.
The case $\mu=0$ satisfies the upper bound directly.

### The arithmetic for arbitrary vertex weights

All counts now concern the original simple regular bipartite graph.
Each color class has size $e/r\ge r$, so $n\ge4$ and $e\ge2r$.
Toggling $L$ reverses every edge status and the separation condition, so (3) bounds every nonseparating cut by $e-r$.
Connectivity leaves just $L,R$ with cut size $e$.
Integrality gives rational $\lambda$ by evaluation at one.
At $j=w(L)$ the maximum cut occurs twice exactly when $j=N/2$.
In that case complementation pairs every summand within its own class at this exponent without fixed points, preserving the cut size.
Thus division by $h=2$ takes place on whole pairs, and with either choice of $h$ one gets $b^r\mid U$ and $W\equiv a^e\pmod b$.
For $p\mid b$, the loss $v_p(h)\le1$ in $b^eF_j/h$ leaves valuation at least $r v_p(b)$, even for $p=2$.
Subtracting from $U$ and dividing by the unit $W$ proves (4) for $\lambda$, including zero.

At $j_0$ any contributing set meeting a nonterminal is a singleton, since the nonterminal alone already has weight at least $j_0$.
The remaining possibilities are a terminal singleton and the two terminals together, with the latter cutting $2r-2\epsilon$ original edges.
This accounts for all ties in (8), and $\lambda q^r$ is integral at every $p\mid b$.
If $I=1$ and $r>2\epsilon$, the pair term has strictly lower valuation than both other terms and forces a nonintegral coefficient.
The only allowed pair case is $r=2,\epsilon=1$, when the pair contributes the same $q^r$ as a nonterminal singleton.
It follows prime by prime that $b^r\mid H+I$, where $1\le H+I\le n-1$ and $I=0$ for $r\ge3$.
The argument allows every ordering of the vertex weights and all ties.

### The equal weight obstruction

Substitution by a common positive power preserves the separate coefficients of the unit weight polynomial.
The singleton coefficient gives $b^r\mid n-2$ by (4), whence $k=2\lambda q^r$ is an ordinary integer.
Of the $2(n-2)$ separating pairs, exactly $2(r-\epsilon)$ are edges.
The original terminal pair itself belongs to $\mathcal A$ and is among the $nr/2$ adjacent pairs precisely when $\epsilon=1$.
Changing the cut size from $2r$ to $2r-2$ on the adjacent pairs gives (10).
In $2b^{2r}F_2$ the parameter terms combine to $-2k b^r a^{r-2}[a^2(n-2)+(b^2-a^2)(r-\epsilon)]$.
They vanish modulo $b^r$ even for $r=2$.
Substituting $n\equiv2$ in the rest and cancelling only the unit $a^{2r-2}$ gives $D=2[(t+1)a^2-tb^2]$ with $t=r-2\epsilon$.

For $t=0$ this is positive, and for $t>0$ equality to zero would require consecutive positive squares by reduction of both fractions.
The strict bound $|D|<2rb^2$ follows from $-rb^2<a^2-t(b^2-a^2)<b^2$.
Thus $b^{r-2}<2r$ and $b^2\mid2(t+1)$, which exclude $r\ge6$ by doubling from $16>12$.
For $r=2,4$ the candidates $6,2$ and $10,6$ have no nontrivial square divisor.
For $r=3,5$ the candidates $8,4$ and $12,8$ force $b=2,a=1$.
In the order $\epsilon=0,1$ I get $D=-28,-16$ for $r=5$ and $D=-16,-4$ for $r=3$.
Only the nonadjacent cubic case survives divisibility by $2^r$.
Here $k=\lambda/4$ and (4) give $\lambda\in8\mathbb Z$.
Substituting in (10) gives $128F_2=n^2+4n-28-4\lambda(n+7)$.
For $n=2+8l$ the first three terms sum to $-16+64l+64l^2$, so the right side is $16$ modulo $32$, impossible for integral $F_2$.

### The prescribed parameter and the example

Toggling $v$ changes a cut by $r-2l\ge-r$, so each corresponding nonseparating term at one is bounded above by $q^{-r}$ times the separating term.
A neighbor $x\ne u$ exists by simplicity and $r\ge2$, and $\{v,x\}$ separates the terminals with $l<r$.
This gives strictness in the sum regardless of the vertex weights.
For $a=b-1$ and $r/b\to0$, one has $b\to\infty$ and $0<\log\lambda\le r/(b-1)\to0$, so the positive measures tend to zero over the rationals.

Both exponents $c(S)$ on $\mathcal A$ and $c(S)-r$ on $\mathcal B$ lie in $[0,e-r]$.
Clearing $b^{e-r}$ at each weight gives the two signed sums in (5), so their simultaneous divisibility is equivalent to integrality.
Since $e-r>0$, reduction modulo $b$ retains only the top exponent, with unit $a^{e-r}$ on both sides.
Toggling $L$ gives exactly the positive terms indexed by separating minimum cuts, and $L,R$ give the negative terms, proving (6) even for coincident weights and composite $b$.
If all these minimum cuts isolate a terminal, their edge sets are terminal stars since each terminal has degree $r$.
Two subsets defining the same edge cut differ by a set with empty cut, so connectivity gives exactly the two terminal singletons and their complements.
These four sets are distinct and evaluation at one forces $b\mid2$.

For $K_{r,r}$ the cut count $rh-2i(h-i)$ is $r$ for $h=1$ and at least $rh/2\ge r$ for $2\le h\le r$ after complementation.
Already at $r=2$ one has $2r-1<2^r$, and doubling preserves the inequality.
Thus $n-1<b^r$ excludes integrality for every real parameter and every allowed weight assignment.
For $b=r^3$ the measures tend to zero from above, yet clearing denominators costs $\log D_0$ with $D_0\ge2$, giving total measure strictly greater than $\log 2$.

### Source evidence and limits

I checked Rue10, arXiv 0811.1327v1, Example 7(a) on pages 7–8, Lemma A1 on pages 12–13 and Remark A4 on page 14.
The real pair factors have $b_U=1$ and $a_U=t$ in the disk range, and A4 gives the diagonal proof and the attribution to Asano.
The candidate proves the disk case locally and handles repeated incidences and vertex powers explicitly.
The use of $-\lambda<-1$ occurs through the shifted interval and the sign test.
I checked Den09, arXiv 0905.0604v1, Section 1, pages 1–2, for Haar probability and Hay59, TIFR electronic edition, Part I, Section 1.2, pages 1–4, for the centered corollary (1.2) and the boundary argument.
The root sum is the deduction recorded in Den09-U001, with the signs fixed by the centered corollary and the boundary error tending to zero as $\rho|\log\rho|\to0$.
The normalized height assertion in Den09 and the defective general display identified in Hay59-U001 play no role.
I verified the applicable interval decision and R2690 coverage only for the upper estimate and its normalization.
The remaining parts of C980 v9 and the full external works lie outside this review.
The first reduction (6) is necessary, and existence of integral shrinking sequences with unequal weights under (5) remains unresolved here.
This finding covers the intermediate claim alone and makes no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1015_v1.md#statement) | I checked the graph hypotheses, the parameter ranges, the measure convention and all conclusions (1) through (6). |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1015_v1.md#origin) | I checked the roles of the contraction and interval estimate in the construction. |
| [Finding](#finding) | [Vertex contraction](../../claims/Yin_C_G1015_v1.md#circle) | I checked both endpoints, parallel incidences, the added edge, vertex powers and reciprocity. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G1015_v1.md#measure) | I checked Jensen normalization, strict positivity and the shifted interval estimate. |
| [Finding](#finding) | [Largest cut](../../claims/Yin_C_G1015_v1.md#largest) | I checked the two extreme cuts, complementary pairs and the valuation bound at every denominator prime. |
| [Finding](#finding) | [First weights](../../claims/Yin_C_G1015_v1.md#weights) | I checked all possible ties in (8), the adjacent case of degree two and both size restrictions. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G1015_v1.md#pairs) | I checked the substitution, integrality of $k$, counts and reduction to (11). |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G1015_v1.md#residues) | I checked the strict bounds, every small degree and the last congruence modulo 32. |
| [Finding](#finding) | [Strict sign](../../claims/Yin_C_G1015_v1.md#sign) | I checked the strict summand and convergence for the rational family. |
| [Finding](#finding) | [Congruences](../../claims/Yin_C_G1015_v1.md#congruence) | I checked equivalence in (5), necessity in (6) and the terminal star count. |
| [Finding](#finding) | [Complete bipartite graphs](../../claims/Yin_C_G1015_v1.md#example) | I checked the minimum cut, the obstruction for arbitrary weights and the total cost of clearing denominators. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1015_v1.md#limits) | I checked the limits of the arithmetic exclusions and the remaining unequal weight question. |
| [Finding](#finding) | [Interval theorem](../../claims/Yin_C_G0980_v9.md#interval) | I checked the real upper bound in (2) under (1), allowing multiple roots. |
| [Finding](#finding) | [Slit argument](../../claims/Yin_C_G0980_v9.md#slit) | I checked the inverse map, pole handling, zero orders, finite product and ratio inequality. |
| [Finding](#finding) | [Interval decision](../../claims/Yin_C_G0980_v9.md#decision-interval) | I checked the selection of the upper estimate and its stated hypotheses. |
| [Finding](#finding) | [Prior interval review](Yin_R_G2690_v1.md#finding) | I checked the recorded independent coverage of the disk estimate and normalization after forming my findings. |
| [Finding](#finding) | [Haar measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral and natural logarithm in Den09 v1, Section 1. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local root sum, boundary contributions and leading coefficient. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the analytic hypotheses, signs and boundary treatment in Part I, Section 1.2, (1.2). |
| [Finding](#finding) | [Real pair weights](../../literature/pdf/Rue10--arxiv-v1.pdf#page=8) | I checked Example 7(a) on pages 7–8 for the real specialization. |
| [Finding](#finding) | [Asano contraction](../../literature/pdf/Rue10--arxiv-v1.pdf#page=12) | I checked the contraction statement of Lemma A1 on pages 12–13. |
| [Finding](#finding) | [Disk case](../../literature/pdf/Rue10--arxiv-v1.pdf#page=14) | I checked the diagonal argument and attribution in Remark A4. |
