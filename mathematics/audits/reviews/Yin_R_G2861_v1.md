---
author: Yin
---
# Rational divisors of conjugate denominators and whole pole classes

## Finding

At 2026-12-30T10:42 UTC I found **no mathematical gap** in either conclusion of [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) at the input scopes below.
I reviewed the entire working file at SHA-256 `4A1D2B0780B9118070A93CF2C8C832E9826C20A13AB3C41E60F1A2675E1B14BE`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed target, mathematical questions, Task context and startup facts without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable decisions, source evidence and independent findings.
This is an intermediate proof review and gives no Task verdict.

### Heights and the conjugate product

The joint height is taken on the given pair, including any common factors.
At infinity the log maximum is bounded above and its negative part is controlled by that of either nonzero member.
Under a finite extension of number fields each embedding repeats with the relative degree, counting both members of a complex pair.
At a prime above $\mathfrak p$ the minimum coefficient order scales by the ramification index and the log norm by the residue degree.
The sum of the products of these two indices over the primes above $\mathfrak p$ equals the relative degree.
This checks the normalization of both heights and, by the product formula, invariance under common scalar multiplication.
Restricting to a nonzero subvector decreases or preserves every local maximum.

C904 v284 (1)–(3) applies over the original field with $L=N(H)$, allowing Laurent exponents and common factors.
Its specialization only needs an upper bound $H+1$ from continuous truncation at the finitely many embeddings.
Injectivity on the support and on the lifted product exponents preserves the finite maxima and recovers the identity in all variables.
Thus $FV=GU$ holds with $\#U+\#V\le L$ and $h_{\rm coeff}(U,V)\le L(H+1)$ uniformly in the field degree.

Writing $F/G=A/D$ in lowest terms gives $AV=DU$.
Factorization in the polynomial ring localized at the variables gives $D\mid V$.
In one variable each nonzero root of a divisor of $G$ disjoint from $F$ retains its full required multiplicity in $D$, which verifies the stated case of (1).
Take a splitting field over $\mathbb Q$ containing the coefficients, their conjugates and the quotient in (1).
Each embedding extends to an automorphism there, since it can be extended one algebraic generator at a time and the field is normal.
Hence $P\mid V_{\ast}$ and $\#V_{\ast}\le L^a\le s$ even with repeated embeddings.
At each archimedean place the coefficient maximum of the product is at most $L^a$ times the product of the maxima.
The ultrametric inequality removes the factor $L^a$ at each finite prime.
Permuting places preserves each conjugate height, so summation gives $h_{\rm coeff}(V_{\ast})\le a(L(H+1)+\log L)\le B$ in (4) even after collisions.

### Rational rows and the gap in every dimension

For rank $p$ every maximal minor is bounded locally by the product of the row maxima with a factor $p!$ only at infinity.
This gives (5) for the nonzero vector of minors.
The Galois group preserves the span of all conjugates, and projection to the chosen pivot coordinates is bijective there.
The unique inverse images of the coordinate vectors are therefore rational.
After multiplication by the pivot determinant each such row consists of signed maximal minors and zeros, so (5) bounds its projective height.
Its primitive integral representative has finite maxima one and at most $l$ terms, proving (6).
In particular $1\le p\le l\le s$ gives $\log\ell(W_i)\le\log s+\log(s!)+sB$.

Every conjugate is divisible by the same rational $P$, so the divisibility holds throughout the span.
For a rational row the quotient is unique and Galois fixed.
Write this quotient as a rational scalar times a primitive integer Laurent polynomial.
The product of the two primitive factors stays nonzero modulo every prime because each Laurent ring over a prime field is a domain.
Integrality of the row forces the scalar to be integral.
This checks the multivariate use of Gauss's lemma and completes (2).

Take the integer length bound $M=\max(2,\lceil s\,s!\exp(sB)\rceil)$ for the parent $W_i$.
Remove the full multiplicities of cyclotomic factors in primitive characters from both $P$ and $W_i$.
Prime by prime in the rational Laurent ring, the primitive remainder of $P$ divides $W_i^\circ$.
The removed primitive factors have measure zero by Haar projection to the circle, and a primitive Laurent unit also has measure zero.
For a nonunit remainder C345 v1004 (2) gives the positive bound $\delta_M$ for this divisor in every dimension.
This proves (3) without requiring any length estimate for $P$ itself.

### The common box in one variable

A common monomial shift preserves the height and all orders away from zero.
For each embedding the analytic denominator of C904 v284 has constant term $e^{L_\sigma}$ and its log modulus majorizes both polynomial log moduli by Poisson extension.
Integration on circles increasing to the boundary bounds each Taylor square sum by one.
The single averaged mass therefore has total at most two, regardless of the number of embeddings.
C147 v310 (1)–(2) with $\tau=c e^{-4H}$ supplies a common nonempty $S$ and an absolute exterior sum constant $C$ for every set of at most $2s_0$ indices.
For fixed $0<c\le1/2$ the bound $\lceil2/\tau\rceil\ll e^{4H}$ controls $n$ and $\log(2R)$, and $s_0\le(2R+1)^n$ gives $\log(2s_0)\ll e^{8H}$.

Select the first independent rows over $k$ before analytic division.
All prefix ranks survive embedding, so earlier terms in the divided row lie in the span of the earlier retained rows.
The triangular transformation scales every maximal minor on those $p$ retained rows by $e^{-pL_\sigma}$ after embedding.
The finite determinant bound and product formula give mean log modulus at least $-pT(F,G)$ for each fixed nonzero transformed minor.
At full column rank $p=2s_0$, at least $s_0$ retained indices lie outside $S$.
The sum of their mean squared row norms over any chosen $s_0$ of them is at most $C\tau s_0$, since each mean equals $w(i-S)$.
Each other mean is at most two.
The row determinant bound and concavity over embeddings and the selected indices give an upper bound of $-2s_0H+\frac{s_0}{2}\log(2Cc)<-2s_0H$ once $2Cc<1$, contradicting the lower bound even at $H=0$.
With $p<2s_0$, signed minors on a column basis and one extra column give a nonzero relation on all rows.
Distinct shifts and the domain property force both $U$ and $V$ to be nonzero.
The divided columns have norms at most one, so the finite estimate and the archimedean column bound give $h_{\rm coeff}(U,V)\le pT(F,G)\le2s_0H$ for the selected signed minors.
This step uses the actual one-variable height throughout.

### Orders, selections and the quantitative bound

Apply (6) to $U$ and $V$ separately.
Each span has the same minimum order at $\alpha$ in either generating list, since vanishing to order at least $t$ is a linear condition after adjoining $\alpha$.
All embeddings of $k$ occur in the two conjugate lists.
No pairing of the rational rows is needed.

Write $x_\sigma=\operatorname{ord}_\alpha U^\sigma$ and $y_\sigma=\operatorname{ord}_\alpha V^\sigma$.
The identity gives $y_\sigma-x_\sigma=d_\sigma$ at each embedding, including any common multiplier of the presentation.
Such a multiplier can shift the two orders by an embedding-dependent amount, so the minimizing embeddings may differ.
Taking the embedding minimizing $x_\sigma$ in $y_\sigma\le x_\sigma+b(\alpha)$ gives $v\le u+b(\alpha)$.
If $a(\alpha)>0$, every $y_\sigma\ge x_\sigma+a(\alpha)$ and hence $v\ge u+a(\alpha)$.
For $a(\alpha)=0$ the lower bound follows from the positive part alone.
This proves (9), including $j=0$ when $b=0$ even if the zero orders vary.
Galois action simultaneously permutes the points and embeddings, so the extremal multiplicities and the invariant pole classes define the asserted primitive integer polynomials.

Both lists have $p,l\le s_0$ in (6), so every row has logarithmic length at most $H_0=\log s_0+\log(s_0!)+2s_0^2H$.
Subtracting the common translation and choosing one box preimage per exponent recovers every translated row under the same specialization, with unchanged length and orders at nonzero points.
Positive $j$ excludes a singleton image and forces $g\ne0$.
Using $\log(s_0!)\le s_0\log s_0$ gives $\log(2+H_0)\ll e^{8H}$ and hence $Z=n\log(2nR(1+H_0))\ll e^{12H}$.
The function $\log(2+Z)/Z$ decreases for $Z>0$.
Choose an absolute $C_1\ge1$ with $Z\le C_1e^{12H}$.
Since $\log(2+C_1e^{12H})\gg1+H$, cubing gives $(\log(2+Z)/Z)^3\gg(1+H)^3e^{-36H}$ uniformly for $H\ge0$.

For the concatenated list $j=(v-u)_+$ is a function of its full order vector and vanishes on the zero vector.
C147 v303 (2) permits any nonnegative integral weights on these complete classes, with positive weight required on a realized class and no cost for the list size.
Under invariance (9) gives exactly the common pole order.
Assigning $a_j$ to every class of positive order $j$ and zero to all other classes selects precisely $P_{\ast}$ in (7), with the primitive normalization preserved by Gauss's lemma.
Nonconstancy ensures a positive weight occurs.

For (8) use weight $j$ itself.
A point with $a>0$ ensures nonconstancy, and $j\le b$ gives divisibility into $P_{\max}$ with integral quotient.
The quotient has nonnegative total logarithmic measure by the circle formula, including the leading coefficient.
For primitive integral $G$ defined over $\mathbb Q$, $b(\alpha)\le\operatorname{ord}_\alpha G$ at each indicated point, proving the upper comparison after a monomial shift.
If $G=PC$ as in (10), disjointness of $F$ from the entire root set of $P$ survives every embedding.
Separability and the cyclotomic cofactor give $P_1=P$, so (7) applies.
For $F=P/(X-\alpha)$ and $G=P$ in degree greater than one the only pole at each embedding is its image of $\alpha$.
Every point is missed by some embedding, so $a$ vanishes everywhere and the hypothesis of (8) fails.

### Evidence and limits

The mathematical bodies of C904 v279 and v284, C345 v1004 and C147 v310 and v303 through their final prose newlines match the SHA-256 digests in R2213, R2221, R2347, R2554 and R2544 respectively.
I used their selected proved decisions and independent findings at the indicated interfaces.
The local Mil22 and Hun74 inspections support the field and content statements, and I checked the Laurent extension directly.
I found no unresolved source requirement for these uses at the recorded depth.
I did not re-audit the original books or all upstream proofs.

Only (3) uses the bounded length theorem and its reliance on the first assertion of ND26, Hexagon 2612.05226v1, Theorem A over $\mathbb Q$.
The two-step Witt input there retains the reported external kernel checks and correspondence between the export and the pinned Ser26 source.
The local traversal checks references, and I performed no compilation or kernel checks.
The proof of (7)–(10) uses the common shifts and the independent simultaneous order estimate.
It supplies no bound for an arbitrary subcollection within one order class.
Existence of such bounded presentations for unrestricted shrinking records remains outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0904_v309.md#origin) | I checked the role of a complete rational divisor and the field degree question. |
| [Finding](#finding) | [Rational divisor](../../claims/Yin_C_G0904_v309.md#statement) | I checked (1)–(3), both height conventions, the quantifiers and the one-variable sufficient condition. |
| [Finding](#finding) | [Conjugate product](../../claims/Yin_C_G0904_v309.md#sparse) | I checked reduced divisibility and (4) with collisions and repetitions. |
| [Finding](#finding) | [Rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5)–(6), integral descent, the length bound and the use of the divisor theorem. |
| [Finding](#finding) | [Pole classes](../../claims/Yin_C_G0904_v309.md#orders) | I checked the hypotheses, primitive products and separate conclusions (7) and (8). |
| [Finding](#finding) | [Common box](../../claims/Yin_C_G0904_v309.md#box) | I checked the shift costs, determinant inequalities and short relation over the given field. |
| [Finding](#finding) | [Order minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked both inequalities in (9) with varying common factors and absent poles. |
| [Finding](#finding) | [Class selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the common lift, absolute constants, both selections, (10) and the moving pole example. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I used (1)–(3) for the uncancelled pair, the same field and the stated value of $L$. |
| [Finding](#finding) | [C904 v284 initial rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the analytic denominator and (4)–(5) at the actual one-variable height. |
| [Finding](#finding) | [C904 v284 relations](../../claims/Yin_C_G0904_v284.md#translates) | I checked the signed minors and collection of both types of columns. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | I checked how the one-variable presentation returns to the original Laurent ring. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I used the place weights and projective normalization in (1). |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I used Propositions 2.7 and 3.2 and Theorem 3.10 for the finite Galois field and its fixed field. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for content and its reduction modulo primes in the Laurent setting. |
| [Finding](#finding) | [C345 v1004](../../claims/Yin_C_G0345_v1004.md#statement) | I used (2) for the primitive divisor remaining after removal of all torsion factors. |
| [Finding](#finding) | [C345 v1004 source](../../claims/Yin_C_G0345_v1004.md#source) | I checked the precise scope inherited by (3) from Theorem A. |
| [Finding](#finding) | [C345 v1004 measure](../../claims/Yin_C_G0345_v1004.md#measure) | I checked the dimension-independent positive gap and the primitive unit case. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I used (1)–(2) for the averaged mass and every permitted retained index set. |
| [Finding](#finding) | [C147 v303](../../claims/Yin_C_G0147_v303.md#statement) | I used (2) for the common box, specialized lengths and nonempty selections of complete order classes. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I checked the inherited statement on page 2 for fixed rational equations and torsion removal after specialization. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the inherited export correspondence and external verification limits. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | I checked the prior evidence for the normalization of C904 v279. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked coverage of the presentation, row bounds and multivariate lifting. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I checked coverage of the divisor gap and its combined source evidence. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked coverage of the common shift set and absolute constants. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I checked coverage of the absolute bound for weighted selections. |
