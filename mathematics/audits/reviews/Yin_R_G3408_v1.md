---
author: Yin
---

# Joint height after cancellation of auxiliary poles in C1036 v7

## Finding

At 2027-01-01T18:34 UTC I independently reviewed the entire working [C1036 v7](../../claims/Yin_C_G1036_v7.md#statement) for Sheng Yin.
The SHA-256 digest of the complete file was `72ABCEF165D4D3AB1630825DE2319777004863DFC1AB048D4C993B63569C9EC3`.
I was the delegated reviewer in a separate context and took no part in developing the proof.
I read the candidate and the mathematical passages of its fixed inputs with their assessment histories excluded.
I formed my initial findings before inspecting the relevant decisions, earlier findings and source evidence.
I received no development discussion or author defense.

I found no mathematical gap in (1)–(5) or in the stated application to shrinking strict records.
The lower bound covers every permitted numerator, coefficient field and retained submultiset, with a threshold on \(s\) independent of \(N\).
The conclusion concerns the specified auxiliary poles.
This review makes no Task determination.

### Orbit values and the principal part

In C1036 v4 take the singleton prime set and its full subset with \(\epsilon=e^{-2d\mu}/4\).
The matrix is invertible at the good prime by interpolation first in the second coordinate and then in the first.
For a starting precision \(u\) divisible by \(n\), the rank-\(\ell\) integral projector makes the index \(p^{u\ell}\), smaller than the number of points in the box of side \(p^{u\ell/n}\) including both endpoints.
Matching the surplus orders gives exact orders in the quotient at every prime, while matching coefficients modulo the determinant square times the surplus norm clears the possible denominators in interpolation.
Matching the normalized complex values controls the coefficient error through the inverse matrix.
If the starting precisions are multiples of \(n\) spaced more than a prescribed threshold apart, their selected positive difference \(s\) exceeds that threshold.

The bound \(e^{(d+m-2)\mu}\) on every evaluated monomial puts all \(u_\lambda/C\) in the closed disk of radius \(1/4\) about one.
Galois invariance makes the coefficients of \(A\) and the product of the values rational algebraic integers, and conjugate pairing makes the product positive.
The exact orders of this rational product at the chosen embeddings determine it as \(p^{s\ell}=M\).
The lower bound \(3C/4-1\ge C/2\) holds for \(C\ge4\), and for \(C=2,3\) \(\|F_0-C\|_1<1\) forces \(F_0=C\) and \(|r_\lambda|=C-1\ge R\).
Division in \(\mathbb Z[U]\) at \(U=1\) and \(\alpha^{-1}\in\mathbb Z[\alpha]\) give the asserted correction.
Substituting \(U=1+w\) gives the coefficient \(a/M\) because \(D_N(\alpha)=M\).
The integral denominator has unit leading coefficient \(\alpha^{-1-nN}\), so every finite norm of \(f_{a,N}\) equals \(|a|_v\le1\).

### Heights over the full field

Take a common field \(E\) containing the coefficients, \(\alpha,\beta\), the individual poles, the radicals and all \(N\)-th roots of unity.
At \(v\mid q\) the logarithm is \(-f_v\operatorname{ord}_v(z)\log q\), which weights the valuation normalized at \(q\) by \(e_v f_v\).
In an extension \(E'/E\) the relative products \(e_{w/v}f_{w/v}\) sum over \(w\mid v\) to \([E':E]\), also the multiplicity of each complex embedding.
Each local log maximum, log ratio and positive part scales by the relative local degree, preserving the normalized sums even for fractional coefficients.
The ideal norm identity of C904 v275 (16) applied to a quotient gives the product formula with both complex embeddings counted in each pair.

Reduction after scaling by maximal coefficients proves finite multiplicativity in the Laurent domain.
The circle logarithms are integrable by the root formula, so factoring out the denominator gives (6) almost everywhere under the integral.
The product formula gives zero on scalars, monomials have zero cost and each linear factor contributes the absolute height of its root.
Consequently every common factor has nonnegative cost, and a Bézout identity preserves coprimality upon extending the field.
This proves the presentation inequality and gives (7), including \(Q=1\), repeated poles and arbitrary Laurent orders at zero and infinity.

With \(H=f\cdot(U-1)Q\), evaluation gives \(H(\alpha)=(a/M)\beta Q(\alpha)\).
At every finite place \(|H(\alpha)|_v\le\|f\|_v\|Q\|_v\) since \(\alpha\) is a unit.
Each factor \(\max(1,|\xi|_v)/|\alpha-\xi|_v\) is at least one, so taking positive parts preserves the required bound.
Coprimality gives the normalized finite sum \(\sum_{q\mid M}\operatorname{ord}_q(M)\log q=Y\) for \(a/M\), and the inverse of \(\beta\) costs at most \(h(\beta)\).
The product formula gives \(-d_E^{-1}\sum_v\log|\alpha-\xi|_v=\mathbb E_\sigma\log|\sigma\alpha-\sigma\xi|\).
Adding the finite positive part for \(\xi\) gives exactly \(h(\xi)+E_\alpha(\xi)\), with the sign in (8).

### Cyclotomic descent and the remaining exponent

For sufficiently large \(s\), all conjugates of \(r\) have modulus at least \(R>1\) and \(k\le n\).
Over \(K'=K(\mu_N)\) the splitting group of \(Z^N-r\) acts faithfully on \(\eta\) by the subgroup \(\mu_{h_1}\) of \(\mu_N\).
Thus \(h_1\mid N\), \(y=\eta^{h_1}\in K'\) and \(y^t=r\).
The faithful action on \(\mu_N\) makes \(\Gamma\) abelian.
Commutation gives \(z_\tau^{c_\sigma-1}=z_\sigma^{c_\tau-1}\), precisely the equality making \(y^{c_\sigma-1}/z_\sigma\) fixed by every \(\tau\).
Bézout combination with \(r\) gives \(z\in K^\times\) with \(z^t=r^g\), including \(t=1\).
Every action exponent is one modulo \(g\), so \(\mu_g\subset K\).
The cyclotomic degree bound and \(\varphi(g)^2/g\ge1/2\) give \(g\le2n^2\), since only the prime power \(2^1\) contributes a factor below one.
This argument needs no primitivity assumption on a unit.

The monic equation for \(r^g\) composed with \(X^t\) proves integrality of \(z\).
All its conjugates have modulus greater than one, hence \(k h(z)=\log|\mathrm N_{K/\mathbb Q}z|\ge\log2\), even if \(z\) generates a proper subfield.
Using \(t h(z)=g h(r)\) and \(h(r)\le2s\log p\) gives \(t\le4n^3s\log p/\log2\).
Consequently \(j=\operatorname{ord}_p(t)\le s/2\) eventually with \(n,p\) fixed.

Transitivity carries the chosen pair into \(J\), producing a place of \(K\) with \(v(r-1)=s\) and \(v(z)=0\).
Raising \(z\) to \(p^{f_0}-1\) gives depth at least \(1/e\).
Each of the next \(n\) powers by \(p\) increases depth by at least \(1/e\) since \(\min(1+w,pw)-w\ge1/e\) at depth \(w\ge1/e\).
For \(b=(p^{f_0}-1)p^n\le p^{2n}\) the resulting depth is at least \((n+1)/e>1/(p-1)\), including at \(p=2\).
The prime-to-\(p\) part of \(t\) preserves this depth and each further power by \(p\) adds exactly one by unique minimality of the linear term.
All differences are nonzero by the complex moduli.
Thus \(v(z^b-1)=v(r^{gb}-1)-j\ge s/2\).
This single prime contributes at least \(e f_0 s\log p/(2k)\) to the inverse height.
Comparing with \(\log2+2bgs\log p/t\) for \(s\log p\ge4n\log2\) gives \(t\le8nbg\le16n^3p^{2n}\).
The threshold on \(s\) is uniform in the radical and in \(N\).

### Cancellation and the two examples

Replacing the denominator in the archimedean ratio by \(|\sigma\xi|\) bounds it above by \(|1-(\sigma\eta)^{-1}|\).
The upper bound after taking logarithms depends only on \(\eta\), so equal extension multiplicities allow its computation in \(K'(\eta)\).
Above each embedding of \(K'\) the \(h_1\) images form one coset of \(\mu_{h_1}\).
The product of the corresponding differences is \(1-(\sigma y)^{-1}\).
The mean is at most \((t/N)\log(1+R^{-1/t})\le (B/N)R^{-1/B}\).
This uses conjugates of one number even if only one pole survives.
Counting at most \(nN\) occurrences with multiplicity proves (4) after arbitrary cancellation, including complete removal of the auxiliary poles.

Minimizing the distance along a ray gives the lower bound \(|z||\theta|/\pi\) in (13).
Integration gives \(a_0\) for \(a_0\le1\) and \(1+\log a_0\le a_0\) otherwise.
The product in the split estimate is \(R^{(n-1)/2}|f_{1,N}|\ge |f_{1,N}|\).
The angle after powering remains uniform for every positive radius, so each of the \(n+1\) terms integrates to at most \(R^{-1/2}\).
The same estimate with unit target and numerator bounds \(I(1/(U-1))\) by one.

Each auxiliary factor contributes \(-N\log|\sigma\alpha|+N\log^+(|\sigma\alpha||\sigma r_\lambda|^{1/N})\), the maximum in (14).
The constant numerator is coprime to \(G_N\), and scaling both entries by \(1/M\) changes the two sums by \(-Y\) and \(Y\).
For \(N=1\), the product for \(D_1/M\) has perturbations bounded by \(4(1+e^\mu)/(3C)\) since the negative root logarithms have total magnitude \(\mu\).
The logarithmic bound in (15) follows by doubling this bound and summing, giving \(\mathcal M(D_1)=Y+o(1)\).
For \(a=1\) equation (3) makes the remaining integral tend to zero.
For \(a=M-1\) the positive part is Lipschitz with constant one, so the error relative to \(I(1/(U-1))\) is at most the bound in (15) plus \(|\log(1-1/M)|\), even with circle singularities on a null set.
This proves both asymptotics at fixed data.

### Strict records and source scope

The coefficient bound at the ceiling \(\log2\) in C933 v35 includes the leading coefficient and gives attainment through each degree.
Strict decreases below that ceiling exclude removable zeros, nonunit leading or constant coefficients and factors of smaller degree with positive measure.
Under failure of the gap this yields the required sequence with \(d\to\infty\).
In C1036 v3 the weights scale together with precision, so the maximizing orbit can be chosen at precision one.
Its positive total weight gives a good prime with \(|I_p|=\ell>0\) by distinct reduction.
After fixing these data, unbounded spacings allow all four errors to tend to zero and \(Y\) to exceed both \(d\) and any prescribed finite threshold on each record.
Both rational coefficients have height \(Y\), and \(h(\beta)=o(Y)\) gives the claimed relative lower bound.
The precision is selectable, (3)–(4) allow subsequent choice of \(N\), and (5) uses \(N=1\).
Preserving the tuple preserves \(A\) and all auxiliary poles.

I found the source identifications adequate for the uses checked.
I used the cited local inspections at their recorded editions and depths without rereading the external originals or independently auditing their proofs.
Den09 supplies the Haar convention, and its audit derives the root formula from Hay59 after removing zeros at zero and allowing boundary zeros.
Smy08 supplies the degree normalization \(h(\alpha)=\mu/d\).
BGH21 supplies the valuation convention, and the Mil22 passages apply in characteristic zero to the splitting fields and the individual primitive \(g\)-th root.
I checked the earlier decisions and review evidence only at the interfaces below.
The adaptations from C904 v330 and C345 v336 are justified locally.
The comparisons with C1036 v5 and v6 and C1028 v22 supply no additional premise or conclusion about other pole sets.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1036 v7 question](../../claims/Yin_C_G1036_v7.md#origin) | I checked the scope of the comparison between integral savings and joint height. |
| [Finding](#finding) | [C1036 v7 statement](../../claims/Yin_C_G1036_v7.md#statement) | I checked the definitions, hypotheses, quantifiers and all assertions (1)–(5). |
| [Finding](#finding) | [Orbit values](../../claims/Yin_C_G1036_v7.md#values) | I checked the product, small values of \(C\), integral correction, principal part and finite norms. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G1036_v7.md#places) | I checked field changes, cancellation, evaluation at a unit and (6)–(8). |
| [Finding](#finding) | [Cyclotomic descent](../../claims/Yin_C_G1036_v7.md#descent) | I checked both Galois actions, the fixed elements, (9) and the bound on the greatest common divisor. |
| [Finding](#finding) | [Remaining exponent](../../claims/Yin_C_G1036_v7.md#precision) | I checked the norm, valuation growth at every residue characteristic, (10)–(11) and the uniform constant. |
| [Finding](#finding) | [Retained poles](../../claims/Yin_C_G1036_v7.md#poles) | I checked the average in (12) for each occurrence and the multiplicity bound giving (4). |
| [Finding](#finding) | [Circle estimates](../../claims/Yin_C_G1036_v7.md#circle) | I checked (13)–(15), the power substitution, scaling and the two examples in (5). |
| [Finding](#finding) | [Record application](../../claims/Yin_C_G1036_v7.md#limits) | I checked the order of selection, rates, tuple invariance and restrictions on the pole set. |
| [Finding](#finding) | [C1036 v4 interpolation](../../claims/Yin_C_G1036_v4.md#statement) | I specialized (2) to one good prime and the stated coefficient tolerance. |
| [Finding](#finding) | [C1036 v4 coordinates](../../claims/Yin_C_G1036_v4.md#matrix) | I checked interpolation and the determinant condition for integrality. |
| [Finding](#finding) | [C1036 v4 projector](../../claims/Yin_C_G1036_v4.md#single) | I checked the local index and nonzero representatives for starting precisions. |
| [Finding](#finding) | [C1036 v4 finite matching](../../claims/Yin_C_G1036_v4.md#finite) | I checked cancellation of the surplus orders and the congruence at determinant primes. |
| [Finding](#finding) | [C1036 v4 spacings](../../claims/Yin_C_G1036_v4.md#infinite) | I checked simultaneous coefficient control and arbitrarily large positive differences divisible by the orbit size. |
| [Finding](#finding) | [C1036 v3 weights](../../claims/Yin_C_G1036_v3.md#statement) | I checked the positive maximizing weight in (1)–(2) and the identification of the graph. |
| [Finding](#finding) | [C1036 v3 local test](../../claims/Yin_C_G1036_v3.md#local) | I checked the distinct residue permutation and the congruence (8) used to bound excluded pairs. |
| [Finding](#finding) | [C1036 v3 prime sum](../../claims/Yin_C_G1036_v3.md#primes) | I checked the discriminant loss, omitted pairs and positivity of the weighted mean. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the strict decreases in (9) for the full integer polynomial class. |
| [Finding](#finding) | [C904 v313 conventions](../../claims/Yin_C_G0904_v313.md#statement) | I checked the pair definition in (1) over arbitrary coefficient fields. |
| [Finding](#finding) | [C904 v313 heights](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula, cancellation and the one-variable instance of (7). |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the embedding weights and norm formula (16) with ramification. |
| [Finding](#finding) | [C904 v330 evaluation](../../claims/Yin_C_G0904_v330.md#residues) | I compared the unit evaluation step with the local argument for a pole in the coordinate \(w\). |
| [Finding](#finding) | [C345 v336 commutation](../../claims/Yin_C_G0345_v336.md#descent) | I checked the fixed quotient calculation used here for a nonunit radicand. |
| [Finding](#finding) | [C1036 v5 comparison](../../claims/Yin_C_G1036_v5.md#statement) | I checked the role of the coefficient budget in the introductory comparison. |
| [Finding](#finding) | [C1036 v6 comparison](../../claims/Yin_C_G1036_v6.md#statement) | I checked the scope of the savings at identical orbit values. |
| [Finding](#finding) | [C1036 v6 kernel](../../claims/Yin_C_G1036_v6.md#approximation) | I checked why adding a kernel element preserves each value used to construct the denominator. |
| [Finding](#finding) | [C1028 v22 comparison](../../claims/Yin_C_G1028_v22.md#statement) | I checked the broader pole allowance and the separate external qualification solely for context. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the Haar probability convention to arXiv v1, Section 1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with multiplicities, leading coefficient and monomial shifts. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) and the boundary argument in the TIFR electronic edition, Part I, Section 1.2, pp. 3–4. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the height and degree factors in arXiv v2, Sections 1–4, pp. 322–327. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked integer orders, residue norms and absolute height weights in arXiv v5, Section 2, p. 4. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the recorded statements on separability, fixed fields and orbits in the Kea Books edition, pp. 31, 37, 42 and 44–46. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the use over the rationals of Lemma 5.9 and Theorem 5.10 in the Kea Books edition, pp. 83–84. |
| [Finding](#finding) | [C1036 v4 decision](../../claims/Yin_C_G1036_v4.md#decision-integral-interpolation-at-variable-precision) | I confirmed the selection of the exact interpolation result at variable precision. |
| [Finding](#finding) | [C1036 v3 decision](../../claims/Yin_C_G1036_v3.md#decision-subsets-of-good-primes-and-the-width) | I confirmed the selection covering the good prime weight. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed the selection of the strict record argument. |
| [Finding](#finding) | [C904 v313 decision](../../claims/Yin_C_G0904_v313.md#decision-whole-blocks) | I confirmed the selection of the local height identities. |
| [Finding](#finding) | [C904 v275 decision](../../claims/Yin_C_G0904_v275.md#decision-valuation-layers-of-exchanged-denominators) | I confirmed the selection covering the local degree count. |
| [Finding](#finding) | [R3395 v1](Yin_R_G3395_v1.md#finding) | I checked the independent coverage of interpolation, exact orders and spacings. |
| [Finding](#finding) | [R3397 v1](Yin_R_G3397_v1.md#finding) | I checked the independent coverage of the congruences, complex matching and unbounded spacings. |
| [Finding](#finding) | [R3389 v1](Yin_R_G3389_v1.md#finding) | I checked the independent coverage of the good prime and excluded pair estimates. |
| [Finding](#finding) | [R3394 v1](Yin_R_G3394_v1.md#finding) | I checked the independent coverage of the weighted maximum on strict records. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of attainment and descent to irreducible unit records. |
| [Finding](#finding) | [R2875 v1](Yin_R_G2875_v1.md#finding) | I checked the independent coverage of field extension and cancellation in C904 v313. |
| [Finding](#finding) | [R2203 v1](Yin_R_G2203_v1.md#finding) | I checked the independent coverage of the embedding multiplicities in C904 v275. |
