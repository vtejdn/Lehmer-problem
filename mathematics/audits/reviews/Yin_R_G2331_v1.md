---
author: Yin
---

# Independent review of the cost and number of returns between powers of a strict record

## Finding

At 2026-12-27T15:20 UTC I found the full argument of [C345 v996](../../claims/Yin_C_G0345_v996.md#statement) valid under its stated hypotheses.
The SHA-256 of the entire working candidate was `0807AB52F7725DDDD3030BA95418C12E0736A36F0E41583FA3EA150C2361DFD6`.
This finding covers (1) through (7), the fixed and growing budgets and the explicit return for even exponents.
The result restricts returns on a hypothetical sequence of shrinking strict records.
The count supplies no construction exceeding its upper bound and leaves the unrestricted gap question open.

Sheng Yin is the human record author.
I reviewed the candidate as a separate agent for Yin in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, the original question and the requested checks without proposer dialogue or defenses.
The records passage of C933 v35 names a self-review of an earlier norm calculation.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then compared the selected decisions, the relevant prior findings and the cited source evidence with the uses below.
This review makes no adoption or Task decision.

### Records and the two possible values

At bounded degree and bounded measure the root formula bounds each coefficient, so positive measures tending to zero force $d\to\infty$.
Below $\log 2$ a minimizer has unit leading coefficient up to sign, and removing a zero root or selecting a proper positive-measure factor would violate the strict decrease.
The nonzero constant coefficient also has modulus one.
Smyth's theorem eventually gives reciprocity, and inversion has no fixed root since $\mu>0$ and $P$ is irreducible.
Thus $d$ is even and the monic normalization has $P(0)=1$.

For $K=\mathbb Q(\alpha)$ and $F=\mathbb Q(\alpha^i)$, the extensions of any embedding of $F$ to $K$ give the same modulus on $\alpha$.
The sum of the positive parts of their logarithms equals the positive part of the logarithm of the modulus of the image of $\gamma=N_{K/F}\alpha$.
Hence $\mu=[F:\mathbb Q(\gamma)]m(\gamma)$, and a proper $F$ would yield a lower-degree integral competitor of measure in $(0,\mu]$.
This holds for every $i\ge1$ at the same record.
The $d$ distinct powered conjugates still pair by inversion, giving the asserted monic reciprocal $P_i$ with constant term one and measure $i\mu$.

Coprimality and joint content one fix the reduced rows up to simultaneous sign.
A pole at $x$ gives the nonzero value $U(x)^d$ in the full pullback.
Otherwise vanishing at $x$ is equivalent to $R(x)=\beta^j$ for a conjugate $\beta$ of $\alpha$.
Content removal preserves this test, and the monic minimum $P_q$ divides the primitive polynomial in $\mathbb Z[z]$ by Gauss's lemma.
Additivity gives (1) with a nonnegative cost after removing exactly one copy, even with repeated factors.

The inclusion $\mathbb Q(\beta)=\mathbb Q(\beta^j)\subseteq\mathbb Q(x)=K$ is equality by degree.
For part 1 of C345 v920 the target is $\alpha$ and the selected preimage is $\beta$.
Indeed a polynomial in $\beta$ over $\mathbb Q$ represents $\alpha$ and is nonconstant since $d>1$.
Clearing denominators and dividing the joint content gives an admissible map whose primitive pullback contains the minimum of $\beta$.
Here the relative degree is one, $\beta$ belongs to the splitting field, every power preserves degree and both measures equal $\mu\le1$ eventually.
The large-degree threshold therefore uses the original record and two fixed ceilings independent of $j,q$.
The conclusion $\beta=\xi\alpha^n$ gives $|n|=1$ by the measure formula and $\mu>0$.
Raising to the order of $\xi$ identifies the powers of two conjugates, which forces $\beta=\alpha^{\pm1}$ by degree preservation.

Both values $\alpha^{\pm j}$ suffice by the same evaluation test.
They are distinct by nontorsion, and interchanging the rows preserves the primitive pullback up to sign by reciprocity of $P_j$.
For unrestricted cost, $\alpha^j\in\mathbb Q(x)$ has a polynomial representative in $x$ which is nonconstant because $\alpha^j$ has degree $d$.

### Error, length and uniqueness

The hypothesis $q\mu=o(d)$ gives $D\to\infty$ and $0<q\mu/d<1/(2D)$.
In C345 v995 (2) the source is $P_j$, so $D_j\ge D$ and the complete normalized measure is $M_j=b_j(R)+q\mu/d$.
The theorem permits unbounded $j\mu$ and arbitrary map degree.
For fixed $H$ its cutoff holds eventually, and for (4) it suffices to take $c_0<a/2$.
Since $1+M_j\le2(1+H)$ eventually, an absolute $C_1\ge2C$ absorbs the length multiplier in (6).
Also $\log(2\sqrt{D_j})\le\log D_j$ for $D_j\ge4$, and $u^{-1/2}\log u$ decreases for $u>e^2$.
These give (6) at $D$ with no loss in the power or logarithm.
Choosing $c_0 C_1<1/4$ gives $\log L\ll(\log D)^{1/4}$ throughout (4), so the error is $o(1)$.

For every $t\mid q$, substitution by $z^{q/t}$ preserves nonzero relations and their length, giving $\lambda(x)\ge\lambda(\alpha^t)$.
C345 v208 applies to the nontorsion unit at every such exponent by the field equalities.
Its two inverse estimates give (7), with $\log\lambda(x)\gg\log\log q$ and also $\log\lambda(x)\gg\log p$ for $p\mid q$ tending to infinity.
The respective bounds $\log L\ll(\log\log q)^{1/4}$ and $\log L\ll(\log p)^{1/4}$ give $\lambda(x)>2L^4$ eventually, as does fixed $L$.

Each nonzero short row has length at most $L$, so neither can vanish at $x$, even with a common polynomial multiplier.
Cross multiplication for two presentations of the same oriented value gives a relation of length at most $2L^2$, hence a polynomial identity.
The embedding sending $\alpha$ to $\alpha^{-1}$ sends $x$ to $x^{-1}$ and the value to its inverse.
Thus $A(z)A(1/z)-B(z)B(1/z)$ vanishes at $x$ and has length at most $2L^2$ after a monomial shift.
It vanishes identically.
This proves the reciprocal identity and uniqueness for the positive orientation.
Inversion now gives exactly two maps whenever the inclusive budget is attained, and equal cost makes both minimizers.
For any larger fixed budget the same two maps exhaust it eventually, uniformly over the indices admitted at the smaller fixed budget.

### Height and fixed budgets

Reversal exchanges the valuations at $F,F^*$ and forces zero valuation at every fixed factor other than the separately treated monomial.
For $F^*(z)=\pm z^{\deg F}F(1/z)$, the quotient $F/F^*$ has product one with its value at $1/z$.
The residual rational scalar therefore squares to one.
Separating the signed powers of $z$ and of the quotients gives coprime primitive rows by Gauss's lemma.
They have equal modulus on the circle, so the normalized height is exactly $\sum_F |v_F|m(F)$, using $m(F^*)=m(F)$.
A signed monomial alone would give $j\equiv0\bmod q$ by nontorsion.

Every monic member of a two-element orbit has a nonzero algebraic integer root different from one, and Smyth gives $m(F)\ge\log\vartheta$.
A nonmonic member has $m(F)\ge\log2>\log\vartheta$.
Subtraction of $q\mu/d$ in (6) gives precisely the sign and $O_H(D^{-1/2}\log D)$ error of (2).
For fixed $H$, the integer norm is positive and at most $(H+o(1))/\log\vartheta<r_H+1$ eventually, including $H=r_H\log\vartheta$.
This covers $H=0$ and the whole empty range $H<\log\vartheta$.

Use the positive orientation at every index and adjoin the function one at zero.
Equal vectors leave a signed monomial quotient, so evaluation forces equal residues.
For a progression modulo $q$, each second difference has weight at most four and transfers to a monomial identity by $\lambda(x)>2L^4$.
Its vector second difference is zero even when residues repeat or the progression crosses zero.
For $n\ge1$ the first step is a nonzero integer vector, so the endpoint distance is at least $n$ and at most $2r_H$.
The case $n=0$ is immediate.

At a prime $p\mid q$ above the stated absolute power of $2L$, the floor defining $s$ gives $s\ge\log p/(24\log L)\ge1$ and $p^{1/s}\le L^{24}$.
The prime estimate gives $\lambda(\alpha^p)>2p^{1/6}\ge2L^{2s}$ after choosing the absolute threshold large enough.
Two equal sums modulo $p$ of $s$ basis indices transfer with weight at most $2s$, so their factor vectors have equal sums and independence identifies the subsets.
Thus $(m_0/s)^s\le\binom{m_0}{s}\le p$ for $m_0\ge s$, and $m_0\le s p^{1/s}$ also for $m_0<s$.
For fixed $H$ this is $O_H(\log p)$.
At most $r_Hm_0$ coordinates support the span, giving the asserted count by padding signed coordinate sums to length $r_H$ when $r_H\ge1$.
For bounded prime factors, multiplying them with multiplicity up to the first divisor $t\ge T_L$ gives $t\le YT_L$ and injectivity modulo $t$ once $\lambda(\alpha^t)>2L^2$ for all $t\ge T_L$.
Smaller $q$ have the trivial bound $q<T_L$.
Taking $Y=(2L)^C$ covers the remaining case of (3).

### Growing budgets, the divisor obstruction and parity

The inclusion $E(H)\cup\{0\}\subseteq E_L(q)$ uses the nonvanishing denominators and the chosen orientation.
In the prime range $\log L\ll(\log p)^{1/4}$ ensures $p\ge(2L)^C$ eventually.
C345 v994 (4) bounds the logarithm of the count including zero by $O((\log p)^{1/2}+(\log p)^{1/4}\log\log(3p))=o(\log p)$.
In the general range, a prime with $\log p\ge\sqrt{\log q}$ also satisfies that threshold since $\log L\ll(\log\log q)^{1/4}$.
The resulting logarithmic bound is $o(\log q)$.
Otherwise the first divisor product reaching $\sqrt{\log q}$ on the logarithmic scale has $\sqrt{\log q}\le\log t\le2\sqrt{\log q}$.
Then (7) at $t$ gives $\log\lambda(\alpha^t)\gg\log\log q$, so transfer with weight two gives at most $t=q^{o(1)}$ residues.

For $g=\gcd(q,j)$, the polynomial $A(z^{q/g})-z^{j/g}B(z^{q/g})$ vanishes at $\alpha^g$.
Its supports are disjoint modulo $q/g$ since $0<j<q$, so it is nonzero and has length at most $L$.
This proves the fixed bound on $g$ by C345 v208 (1).
At the proposed bound in (5), $g\le q$ puts the budget within (4), and $\log L\ll(\log\log g)^{1/4}$ contradicts $\log\lambda(\alpha^g)\gg\log\log g$.
For a growing prime $p\mid g$, use $\lambda(\alpha^g)\ge\lambda(\alpha^p)$ and $\log L\ll(\log p)^{1/4}$ instead.
The contradictions exclude equality as well and use the same $c_0$.

For even $q$ and $j=q/2$, the decomposition $P_j(w)=A(w^2)+wB(w^2)$ has $A(0)=1$.
A nonzero common zero would produce two distinct opposite roots with equal squares, and $B=0$ identically would do the same since $P_j$ has a nonzero root.
Degree preservation at $q$ precludes both cases.
As $x=y^2$ and $P_j(y)=0$, a zero of $B(x)$ would also be a zero of $A(x)$.
Thus $-A/B$ takes $x$ to $y$, is nonconstant by the degree of $y$ and gives a return with $g=q/2$.
The lower bound applies to this map and every other return there.
At prime $q$ and $j=1$ the divisor is one, so this argument gives no divergence at that index.

### Evidence and limits

I checked the fixed decisions and compared the record and orbit arguments with [R1890](Yin_R_G1890_v1.md#finding) and [R2303](Yin_R_G2303_v1.md#finding).
The current text of v919 before the assessment sections did not reproduce the candidate digest in [R1610](Yin_R_G1610_v1.md#finding).
I verified the current pullback definition and its normalization directly, including the uniqueness of the reduced pair up to sign and the exclusion of poles.
The invoked selection, length, transfer and approximation results agree at the used interfaces with [R1611](Yin_R_G1611_v1.md#finding), [R562 v208](Yin_R_G0562_v208.md#short-power-exponent), [R2329](Yin_R_G2329_v1.md#finding) and [R2330](Yin_R_G2330_v1.md#finding).
I used those results as established inputs at their fixed scopes without independently reauditing their entire transitive proofs.

I found the local source evidence sufficient for both direct uses.
I accept Den09, arXiv:0905.0604v1, §1, pp. 1–2, for the total natural logarithmic measure with probability arclength and the leading coefficient included.
The questioned normalized height sentence is unused.
I accept Smy71, published edition, printed p. 169, at the nonreciprocal theorem verified in the inspection of pp. 169–175.
The coefficient lemma endpoint qualification in that unit does not affect the theorem.
I checked the cited source units and their applicability without reopening the original publications or independently auditing their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v996 statement](../../claims/Yin_C_G0345_v996.md#statement) | I checked the return definition, the cost of one removed copy and all fixed and growing budget conclusions. |
| [Finding](#finding) | [Orientation](../../claims/Yin_C_G0345_v996.md#orientation) | I checked the pole test, the selected conjugate at the original degree, both signs and the converse. |
| [Finding](#finding) | [Short presentation](../../claims/Yin_C_G0345_v996.md#short) | I checked (6) and (7), evaluation before cancellation, uniqueness, inversion, attainment and uniform divergence. |
| [Finding](#finding) | [Factor count](../../claims/Yin_C_G0345_v996.md#factors) | I checked the height identity, the integer cutoff, progressions, rank and the fixed counts. |
| [Finding](#finding) | [Growing ranges](../../claims/Yin_C_G0345_v996.md#growth) | I checked both divisor choices, the two counts in (4) and the strict inequalities in (5). |
| [Finding](#finding) | [Adjacent return](../../claims/Yin_C_G0345_v996.md#adjacent) | I checked the parity decomposition, coprimality, the sign of the map and the remaining limitation at prime exponents. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strictness against all integer polynomials, reciprocity and the norm descent for every power. |
| [Finding](#finding) | [C933 v178 powers](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the powered fields, distinct conjugates, total measure and growth of the degree. |
| [Finding](#finding) | [C345 v919 pullback](../../claims/Yin_C_G0345_v919.md#pullback) | I checked the jointly primitive reduced rows, primitive part, evaluation and multiplicities. |
| [Finding](#finding) | [C345 v920 selection](../../claims/Yin_C_G0345_v920.md#selection) | I checked part 1 with the record as target, the chosen conjugate as preimage and both ceilings one. |
| [Finding](#finding) | [C345 v995 comparison](../../claims/Yin_C_G0345_v995.md#statement) | I checked (2) for the complete primitive pullback of the powered source and its absolute error and length constants. |
| [Finding](#finding) | [C345 v208 length](../../claims/Yin_C_G0345_v208.md#statement) | I checked (1) and (2) at the original exponent, its divisors and the growing prime divisors. |
| [Finding](#finding) | [C345 v994 bounds](../../claims/Yin_C_G0345_v994.md#statement) | I checked the hypotheses for the short representations, the bounded-prime count, the prime estimate and the gcd bound. |
| [Finding](#finding) | [C345 v994 transfer](../../claims/Yin_C_G0345_v994.md#transfer) | I checked injectivity, cross multiplication, reversal and the disjoint residue classes at the gcd. |
| [Finding](#finding) | [C345 v994 coordinates](../../claims/Yin_C_G0345_v994.md#coordinates) | I checked signed valuations, the monomial ambiguity and injectivity after orientation. |
| [Finding](#finding) | [C345 v994 rank](../../claims/Yin_C_G0345_v994.md#rank) | I checked subset sums and second differences with the norm bound obtained from actual height. |
| [Finding](#finding) | [C345 v994 divisors](../../claims/Yin_C_G0345_v994.md#divisors) | I checked the floor in the choice of subset size, uniform prime threshold and bounded divisor products. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalization, root formula and integrability used in additivity and reversal. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold and exceptional roots for record reciprocity and both members of a nonreciprocal pair. |
