---
author: Yin
---

# Common divisibility and coefficient length for small divided derivatives

## Finding

At 2027-01-01T22:57 UTC I found no mathematical gap in the full statement and argument of [C933 v257](../../claims/Yin_C_G0933_v257.md#statement), including (1) through (8) and the concluding discussion of division.
This finding covers the 17,415-byte working file with SHA-256 `B20642E6078279FFF007B378B8A64BE5B755D7BCB5A35B1A989F55DA446AF1E7`.
The conclusions concern the specified shrinking strict records, with the extra dyadic hypothesis for (4).
I make no Claim adoption or Task decision.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The assignment supplied the fixed candidate, the objective, the scope and the points to test.
I first formed findings from the candidate and the relevant mathematical texts of the cited Claims, excluding assessment histories and selectors.
For C230 I isolated the cited determinant proof separately because it follows the history in that file.
I then checked the selected input decisions, cited findings and local source evidence at the uses below.
I used no proposer dialogue or defenses.

### Records and scales

The circle integral uses Haar probability and the natural logarithm.
After removing the monomial at zero, Jensen's interior corrections cancel exactly the negative root logarithms in the constant term, and boundary zeros have integrable logarithms.
This leaves the full leading coefficient term and no division by degree.
The coefficient bounds at measure at most $\log 2$ give finiteness in each bounded degree.
A strict minimum below $\log 2$ excludes a zero root and any factorization into positive degrees, since some lower-degree integral factor would have positive measure at most $\mu$.
The nonzero constant coefficient has modulus at most $e^\mu<2$, so the root is a unit.
It is nontorsion by positivity, and eventually $e^\mu$ lies strictly below the Smyth threshold in v35.
Reciprocity then gives even degree because inversion has no fixed root.

For $K=\mathbb Q(\alpha)$ and $L=\mathbb Q(\alpha^q)$, extensions of each embedding of $L$ give the same modulus on $\alpha$.
Consequently $\gamma=N_{K/L}\alpha$ satisfies $[L:\mathbb Q(\gamma)]m(P_\gamma)=\mu$, where $P_\gamma$ is its minimal polynomial.
A proper $L$ would violate the strict decrease even if $m(P_\gamma)=\mu$.
Thus every powered orbit has size $d$ and measure $q\mu$, so distinct exponents give coprime monic irreducibles.
Their product satisfies every hypothesis of v245 (1), with $0<\lambda\le1$ eventually and no restriction on $s$.
This gives $E\to\infty$, while the nonzero integer discriminant gives $E\le\log n$.
Hence $\log n/\sqrt E\ge\sqrt{\log n}\to\infty$, even rounding is harmless, $k=o(\log n)$ and $kE/\log n\sim\sqrt E$.
In particular $t=kE/2-(\log n)/2-\log 2\sim kE/2$ is eventually positive.

### Covolumes and the count

For $l=k-a$ the free integral coordinates are precisely the $nl$ coefficients of $H$ in $A=T^aH$ by monic division.
For an ordering $x_1,\ldots,x_n$ of the nodes I checked the normalized determinant in C230 (2) using the monic basis $(X-x_i)^h\prod_{j<i}(X-x_j)^l$ for $0\le h<l$ in node order.
Its degrees run consecutively from zero, its values and divided derivatives below order $l$ vanish at earlier nodes, and each diagonal entry is $\prod_{j<i}(x_i-x_j)^l$.
This gives absolute determinant $\Delta(T)^{l^2/2}$ with no factorials.
Multiplication by $T^a$ shifts the first possible order to $a$ and multiplies the determinant by $\prod_x|T'(x)|^{al}=\Delta(T)^{al}$.
Each conjugate pair contributes a factor $1/2$ at each retained order on passage to real and imaginary parts.
With $b$ such pairs, scaling the rows gives
$$
 V_a=2^{-bl}\Delta(T)^{l(k+a)/2}n^{-nl(k+a-1)/2}
     =2^{-bl}\big(\sqrt n\,e^{-(k+a)E/2}\big)^{nl}.
$$
At $a=0$ invertibility and bounded coordinates imply finiteness.

Each real interval has length $R$ and each disk has area $\pi R^2/4$.
Integrating the translate count over one fundamental cell and dividing by its volume gives mean $R^{nl}(\pi/4)^{bl}/V_a=(\pi/2)^{bl}2^{nl}e^{nlaE/2}$.
A translate attaining at least this mean gives that many distinct differences from one fixed point, with complex moduli at most $R$ by the triangle inequality.
All lower orders vanish automatically.
Taking $a=l=k/2$ gives (2) and supplies a nonzero witness even after accounting for the zero difference.

### Separate minima and the signed quadratic form

Every member is divisible by the product $C$ because each capped order is a lower bound and monic division preserves integrality.
The caps give precisely the gcd with $T^k$.
For each $r_i<k$ a separate minimizer $A_i$ exists, and $D_i=A_i/C$ is integral and coprime to $F_i$.
The first surviving divided derivative at a root $x$ of $F_i$ is $F_i'(x)^{r_i}D_i(x)\prod_{h\ne i}F_h(x)^{r_h}$, also for $r_i=0$.
The product of the $D_i(x)$ is a nonzero integer by the multiplication determinant modulo $F_i$.
The upper bound on the derivative product is $e^{-dt}n^{dr_i}$.
Taking logarithms therefore gives $(Mr)_i\ge dt$ with the negative cross logarithms in the candidate.
The case $r_i=0$ would in fact contradict $R<1$.
At $r_i=k$ the subsequent multiplier is zero, so no order-$k$ constraint or common minimizer is needed.

The two orientations of each cross pair give $\mathbf1^\top M\mathbf1=nE$.
Every cross resultant has modulus at least one, so replacing a signed vector $z$ by $|z|$ can only decrease the form.
For $w(x)=|z_i|$ on the $i$th orbit both weighted sums of $s_x=\log|x|$ with weights $w$ and $w^2$ vanish by the unit constant terms.
I checked v236 (10) directly at depth $v=1/n$.
For each positive integer $h$, the kernel $e^{-h|s-t|}$ is the Gram kernel of the functions $\sqrt{2h}\,e^{-h(s-u)}\mathbf1_{u\le s}$ in the variable $u$.
Angular phases preserve positivity and the factors $e^{-2vh}/h$ give absolute convergence.
For $b_0=e^{-2v}$ and $\xi=e^{-|s_x-s_y|+{\rm i}(\arg x-\arg y)}$, the inequality $|1-b_0\xi|^2\ge b_0|1-\xi|^2$ bounds the off-diagonal kernel above by $v+\max(s_x,s_y)-\log|x-y|$.
The linear part of this maximum sums to $(\sum w)\sum ws_x-\sum w^2s_x=0$ off the diagonal.
The diagonal costs at most $\log(2n)\sum w^2$, leaving $\log 2$ per squared weight after subtraction of the $\log n$ term.
The remaining mass cost is at most $n\|z\|_\infty^2$, and the half-sum of weighted radial differences is at most $n\|z\|_\infty^2\sum_x|s_x|=2n\lambda\|z\|_\infty^2$.
This proves the lower bound (7) for arbitrary signs without a lower bound on any orbit fraction.

Multiplying (6) by $k-r_i$ and summing gives $t(kn-\deg C)\le(k\mathbf1-r)^\top Mr$.
Symmetry makes the right side $nk^2E/4-z^\top Mz$ for $z=r-k\mathbf1/2$.
Since $\|z\|_\infty\le k/2$, (7) gives the first inequality of (3) with the stated plus signs.
Dividing by $tkn$ bounds the missing fraction by $1/2+o(1)$.
Multiplication by $C$ injects the rational space of cofactors of degree below $kn-\deg C$ into the ambient space, and its image contains every witness.
This proves the dimension bound for the whole family.

### First window and the remaining scope

The example with $s=\lfloor\mu^{-1/8}\rfloor$ uses $\sum_{i=1}^s(2i-1)=s^2$ and $2^J\le\mu^{-1/2}$, so $\lambda\le\mu^{1/4}$.
The least $j_*$ with $2^{j_*}\mu\ge1$ is positive and gives $1\le m(F_*)<2$.
This is the window required by C147 v258 Theorem 1.
The prescribed exponent in $W_p=F_*G^p$ is one, extra copies are allowed, and (1) there places no upper bound on $D=1+p\deg G/d$.
Each distinct odd part $u_i$ contributes its own maximum, at least $(J+1)p^2v_i^2$ by choosing level $J$.
Only the prescribed factor needs the window condition.
Coefficient convolution gives $h\le\log\ell(F_*)+p\log\ell(G)$.
After division by $p^2$, the product $Dh/p^2$ has upper limit at most $(\deg G/d)\log\ell(G)$ for fixed record, list and $G$.
This proves (8) even for a nonzero constant $G$, when all $v_i$ vanish.

For $C\mid G$, Cauchy–Schwarz gives $\sum_i v_i^2\ge(\deg C)^2/(sd^2)\ge(1/4-o(1))sk^2$.
The restriction $\deg G<ksd$ gives the constant $1/12$ in (4).
For $C'\mid C$ the sum of retained exponents loses at most $\eta sk$, so the same asymptotic estimate holds uniformly over the stated choices of $C'$ and $G$.
Clearing denominators and removing content preserve rational divisibility, which gives integral divisibility by the monic $C$.
The bound thus applies to every nonzero integer combination and its primitive part.

For a witness of exact order $r$, reducing the quotient modulo $F$ preserves its nonzero value $A^{[r]}(x)/F'(x)^r$.
Equality of the two principal ideals makes the ratio a unit in $K=\mathbb Q(x)$.
Its embedding logarithms sum to zero, so half their absolute sum equals their positive sum, with each conjugate counted $[K:\mathbb Q(\beta)]$ times.
The minimal polynomial has degree at most $d$, making a strictly positive value below $\mu$ impossible by the record definition.
The count supplies no such pair and gives no coefficient bound of type (4) after an arbitrary substantial removal of the divisor.
The unrestricted gap remains outside this finding.

### Scope of the evidence

I found the local source evidence sufficient for the conventions, Jensen formula and known-result attributions used here.
I used the recorded inspections at the cited editions without a new audit of the original source proofs.
The translation argument is proved in the candidate itself.
For v35, v245, v236 and C147 v258 the mathematical bodies before the assessment sections with one terminal line feed match the hashes in R1890, R2921, R2908 and R2082 respectively.
I relied on the reviewed fixed results at the indicated interfaces and checked their application here without recursively reviewing all their earlier inputs.
R515 records a self-review of C230, and I independently checked the determinant used above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v257 purpose](../../claims/Yin_C_G0933_v257.md#origin) | I checked the proposed connection between small derivatives and the cost of integral combinations as motivation. |
| [Finding](#finding) | [C933 v257 statement](../../claims/Yin_C_G0933_v257.md#statement) | I checked the total measure, varying parameters, all quantifiers in (1) through (4) and the permitted divisor loss. |
| [Finding](#finding) | [Powered orbits](../../claims/Yin_C_G0933_v257.md#powers) | I checked the record hypotheses, degree identities, discriminant deficit and scales of the parameters. |
| [Finding](#finding) | [Lattice count](../../claims/Yin_C_G0933_v257.md#supply) | I checked the triangular map, real covolumes in (5), finiteness and the translate count for (2). |
| [Finding](#finding) | [Minimum orders](../../claims/Yin_C_G0933_v257.md#orders) | I checked the common integral divisor, separate minimizing witnesses, resultant products and (6). |
| [Finding](#finding) | [Degree and span](../../claims/Yin_C_G0933_v257.md#degree) | I checked the radial bound for signed vectors, the capped rows, completion of the square and (3). |
| [Finding](#finding) | [Dyadic powers](../../claims/Yin_C_G0933_v257.md#dyadic) | I checked the growing example, window, limit in (8), both parts of (4), uniform loss and primitive parts. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0933_v257.md#limits) | I checked the quotient values, ideal equality, unit formula and limits on extraction. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), the record reduction, norm descent for every power and the repeated embedding count. |
| [Finding](#finding) | [C933 v245](../../claims/Yin_C_G0933_v245.md#statement) | I used (1) for the full squarefree product with positive total measure at most one. |
| [Finding](#finding) | [C230 v1](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | I checked (2) for arbitrary distinct nodes with equal multiplicity after transposition. |
| [Finding](#finding) | [C933 v236 weights](../../claims/Yin_C_G0933_v236.md#split) | I checked the ordered sum and the squared weight convention used in (10). |
| [Finding](#finding) | [C933 v236 radial inequality](../../claims/Yin_C_G0933_v236.md#radii) | I checked (10) at reciprocal degree with both vanishing moments and nonnegative orbit weights. |
| [Finding](#finding) | [C147 v258 Theorem 1](../../claims/Yin_C_G0147_v258.md#statement) | I checked (1) for prescribed multiplicity one, additional copies and unrestricted degree ratio at the first entry. |
| [Finding](#finding) | [C147 v258 odd parts](../../claims/Yin_C_G0147_v258.md#proof) | I checked the common cancellation, summation of separate maxima and coefficient normalization used in (8). |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm convention in arXiv v1, Section 1. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR edition, Part I, Section 1.2, (1.2), for the centered formula and boundary zeros. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 used through the record reduction in v35. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the conversion of the monic absolute discriminant in arXiv v2, Section 9, to the ordered product. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the divided derivatives and Lemma 4 in the Russian original on pages 416 and 417. |
| [Finding](#finding) | [Fuk19 edition](../literature/Fuk19/readme.md#edition) | I checked the attribution of the volume argument to the Spring 2019 notes, Section 1.3, pages 10 and 11. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic resultant and coefficient length conventions in arXiv v1, Section 2. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I verified independent coverage of strict records and preservation of degree under all powers. |
| [Finding](#finding) | [R2921](Yin_R_G2921_v1.md#finding) | I verified independent coverage of the uniform deficit without a condition on power collisions. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-finite-confluent-finding) | I verified the self-review scope for the normalized determinant in C230. |
| [Finding](#finding) | [R2908](Yin_R_G2908_v1.md#finding) | I verified independent coverage of the kernel bound on a single list and the diagonal correction. |
| [Finding](#finding) | [R2082](Yin_R_G2082_v1.md#finding) | I verified independent coverage of the first window, odd-part sum, extra copies and unrestricted degree in Theorem 1. |
