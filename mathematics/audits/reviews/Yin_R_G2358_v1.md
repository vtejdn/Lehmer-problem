---
author: Yin
---

# Relative ramification with varying ground fields and projective coefficients

## Finding

I found no mathematical gap in the passage from the specified steps of C944 v1 to (2) and (3) of C944 v5 under (1).
The estimate concerns the single orbit over \(K\) of the specified nontorsion simple root with no nonempty proper vanishing subsum.
I used fixed \(t\), primitive exponents, \(N\to\infty\), \(\log e+\delta_K=O(\log N)\), \(h_1(c)=o(\log N)\) and \(d\gg N/(\log N)^5\).
I checked the entire v5 argument, taking the unchanged steps of v1 as inputs under the separate review arrangement.
This finding covers the intermediate claim alone.

I made this independent review for Sheng Yin at `2026-12-27T18:44` UTC as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing either proof.
I read the mathematical bodies of v5, v1 and C940 v1 with assessment histories withheld and checked the relevant original ND26 passages before forming my initial findings.
Only then did I consult the input decision, source inspections and earlier findings identified below.
I used no development dialogue or author defense.

The entire working file Yin_C_G0944_v5.md had SHA-256 `438D9D74E7204718385F38CACF3F7B26E433361E93F1A1554C813A990899C044`.
The C944 v1 text I used had SHA-256 `69a19bc7e9dfee6aef1c82cd93b77c699bfe0c2b33a06b154455de5622d13e65` and contained no assessment history.
I used its proof from the line estimate through the product formula and the local discriminant calculation, with the changes checked below.
Its cyclotomic theorem alone would require hypotheses absent here.

### Normalization, directions and labels

After division by \(c_0\), the coordinate \(1\) gives \(a_v=\log A_v(c)\ge0\) at every place, and the product formula preserves \(h_1(c)\).
In particular \(h(c_j)\le h_1(c)\) for each rescaled coefficient.
At every place of \(L\) the upper block divided by \(z^{a_*}\), where \(a_*\) is its least exponent, has modulus at most \(A_v(c)\max(1,|z|_v)^{-\Delta}\), by the lower block when \(|z|_v>1\).
It is nonzero and \(\Delta\ge N/(t-1)\), giving \(Nh(z)\le(t-1)h_1(c)\).
This accounts for both the finite coefficients and the varying infinite sums in the gap argument.
The root is nonzero, \(R(z^u)=zP'(z)\ne0\) and \(d\le N\).

For the simplex, the exponent range is \(N\), the monomial degree bound in v1 is one and \(q=1\).
The lattice product is comparable to \(N\) in fixed dimension, so some \(\ell_i\) exceeds the cutoff eventually.
The complementary rows give a kernel of covolume at most the product of their lengths, hence the reduced short basis has lengths bounded by a fixed power of \(\log N\).
It spans the directions \(u,h_i\) for retained \(i\) over the integers.
Some short derivative is nonzero since \(R(z^u)\ne0\).
The two plane coordinates have character inverses and \(BC\asymp_t N/\ell_i\), including the empty row set when \(t=3\).
These facts use primitivity and the fixed support and allow short relations on \(u\).

The distinct powers give the invertible binomial evaluation matrix in orders zero through \(t-1\).
At a critical point the transverse derivative is nonzero, so the graph has contact order \(2\le j_r<t\) and its derivative has order \(j_r-1\).
This gives isolation.
The pair \((\sigma,\alpha)\) determines the embedding of \(L\), and the stabilizer of \((\sigma,r)\) fixes exactly the generated field \(E_r=\sigma(K)(r)\) pointwise.
The orbit of the pair therefore counts all \([E_r:\mathbb Q]\) embeddings, including coincident coefficient vectors with distinct base labels.
No normality of \(K\) is used.

### The two projections and the field term in (4)

Clearing monomials preserves the torus intersection and uses no scalar denominator.
For \(m_1,m_2\) the two degrees in \(y\) and \(D\) the common divisor, the Sylvester kernel over \(K(x)\) gives rank \(h_0=m_1+m_2-\deg_y D>0\), including \(m_2=0\).
At \(k\) isolated points above one \(x\), \(D\) is nonzero and the specialized quotients cannot both vanish identically.
Their common zeros give \(k\) independent value conditions in degrees below \(h_0\), since a nonzero quotient has degree at most \(h_0\) and thus \(k\le h_0\).
The rank drops by at least \(k\), so any nonzero minor of generic rank vanishes there to order at least \(k\).
This proves the count \(O_t(BC)\) per embedding and works in both projections.

For the chosen minor the finite coefficient norm is bounded by \(A_v(c)^{h_0}\) by the ultrametric inequality and the integral frequency multipliers.
The infinite sum is at most \(h_0!(N A_v(c))^{h_0}\).
Consequently \(h_1(W)\le h_0 h_1(c)+h_0\log N+\log(h_0!)=O_t(C\log N)\).
Over a splitting field the sum of the heights of all roots with multiplicity is bounded by \(h_1(W)\), since the finite Gauss norm factors exactly, Jensen bounds the infinite contribution and the leading coefficient cancels globally.
The bound includes roots on the unit circle, and a nonzero constant gives an empty sum.
Each conjugate minor has this same height.
Summing separately gives \(O_t(eC\log N)\) for \(x\) and \(O_t(eB\log N)\) for \(y\).
This replaces the integral product and divisibility argument of v1.
The monomial bounds for \(r_k\) and the integer multipliers of size \(N^{O_t(1)}\) for \(A_i,L_r\) then give the claimed evaluation sums with the coefficient cost \(h_1(c)\) per point.

For (5), localize at a prime of \(k\) and compare the span of the basis over the local integers with the fractional ideal \(\mathfrak a\) in the product of extension fields.
The inclusion of the former in the latter multiplies the trace discriminant by an integral square.
Multiplication by a local generator of the ideal has determinant equal to its norm, also when the ideal has negative prime exponents.
Thus
\[
 \log|\mathrm N_{k/\mathbb Q}\Delta|-2\log\mathrm N_{E/\mathbb Q}\mathfrak a
 \ \ge\ \log\mathrm N_{k/\mathbb Q}\mathfrak d_{E/k}
 \ =\ [E:\mathbb Q](\delta_E-\delta_k).
\]
Each of the \(b\) rows above a base embedding costs at most \(\sqrt b\max_j|\tau\lambda_j|\) in Hadamard's inequality.
The finite sum with local degree weights before division is \(-\log\mathrm N\mathfrak a\), with the sign required by this display.
This gives (5) with \(\log b\) and coefficient two on the projective height, including \(b=1\).

The monomial spanning argument of v1 uses the infinite field \(k\), coprime quotients and bounded bidegrees.
The coordinate shifts avoid finitely many projections and leading zeros, and the common multiplier after degree reduction recovers a span by the original monomials.
Its selected basis over \(k\) has nonnegative exponents bounded by \(O_t(B),O_t(C)\), so its projective height is \(O_t(Bh(x)+Ch(y))\).
All \(b\) conjugates over \(k\) occur at a single base embedding, giving \(b\ll_t M_i\).
The contribution of \(\delta_k=\delta_K\) is paid once per point in (4), hence costs \(O(eM_i\log N)\).
This step removes the need for the extra powers of a root of unity in v1.

### Uniform excess and excluded primes

Write \(l=\log N\).
For \(S_r\ne1\), apply (2.1) to the nonzero \(S_r\) in the actual field \(E_r\) at \(U=\lceil l^6\rceil\).
The height sum is \(O(eN l)\) since \(S_r=r^{v_i}\), and the radical sum is \(O(eM_i l)\) since every nonunit occurs in some coordinate.
Here \(\log[E_r:\mathbb Q]=\log e+\log b=O(l)\) and the discriminants enter through their sum in (4).
The terms after substitution are bounded by
\[
 O\!\left(eN/l^5+eM_i(l^{19}+l^{7C_*}+l^{6C_*+1})\right).
\]
In particular the factor \(U^{C_*}\) multiplies the discriminant term.
The cutoff \(10(C_*+10)\) absorbs all three powers, uniformly for the bounded number of indices.
Primes over \(p\le t\) cost \(O_t(1)\) per label in normalized weight.
Ramified primes cost at most \(\delta_{E_r}\) by the primewise different bound.
Every excluded nonunit among the coefficients, coordinates and two evaluations costs at most twice its height, counting both zeros and poles.
This proves (6) even at primes ramified in the base.
The case \(S_r=1\) uses \(L_r\) directly.

### Local changes of scale

At a finite place fix a coefficient of maximal modulus for each \((\sigma,p)\), breaking ties by index.
Then \(v(b_v)=-a_v\), so \(v(X/b_v)=v(X)+a_v\) and \(v^+(X/b_v)\le v^+(X)+a_v\).
The nonzero short derivatives and proper subsums before this local division have heights \(O_t(1+h_1(c)+\log\log N)\) by the coordinate bounds and the short integer multipliers.
There are boundedly many such terms, and each set of nonzero evaluations is preserved by embeddings.
The absolute coordinate valuations sum to twice the corresponding heights times \(ed\).
The finite factorial cost is \(ed\log(t!)\), and the infinite short basis cost is \(O_t(ed(1+\log\log N))\).
Since each base embedding has \(d\) extensions, the sum of \(a_v\) over all pairs is \(ed h_1(c)\).
This proves (7) for the locally scaled finite errors and the actual infinite coefficient sums.

We have \(v^+(R)\le v^+(\widetilde R)\).
Only \(v(\widetilde R)>E\) needs the implicit equation.
An integral expansion of the short directions forces some \(v(\widetilde A_i(\beta))\le E\).
The exponents occupy at least two classes modulo every prime since their gcd is one and they include zero.
The integral interpolation selecting a class gives a nonzero scaled proper subsum, so an integral combination of Taylor coefficients through order \(t-1\) has valuation at most \(E\).
The constant coefficient is zero.

In \(f=\lambda\widetilde F(\beta(1+Z)^u(1+Y)^{h_i})\) the inverse largest monomial ensures integrality of all terms, including negative binomial powers.
We have \(|v(\lambda)|\le E\) and \(0\le v(a)\le2E\) for \(a=f_Y(0,0)\).
The unit derivative is the one in \(f(a^2w,ay)/a^2\), whose linear \(y\) coefficient is one.
Subtracting the implicit identity factors \(f(a^2w,0)\) by the integral series \(\phi=ay(w)\) with integral quotient.
The low coefficient therefore persists up to \(O_t(E)\) in valuation and differentiation costs at most \(v(t!)\).
Thus \(\phi'\) is integral with \(\phi'(0)=-a\lambda\widetilde R(\beta)\ne0\) and the coefficient bound of C940 through order \(t-2\).
Its conclusion holds also for \(E=0\) by exhausting the open disc with closed discs of smaller radius.

Each counted zero gives the same critical equations, with multiplicity \(j_r-1\) and \(v(T_r/\alpha-1),v(S_r-1)\ge v(w)>\Lambda E\).
The monomial moduli at \(r\) still equal the initial ones.
For \(S_r\ne1\) the linear transverse term dominates because \(v(S_r-1)>v(a)\), and cancellation of the common scalar gives \(v(P(T_r))=v(A_i(r))+v(S_r-1)\) in the original normalization.
For \(S_r=1\) the centre has order \(j_r\ge2\) and differs from the simple root.

### From good contacts to the relative different

At a good contact of order one the normalized coefficients are units, so \(a_v=0\).
The completion \(U\) of \(E_r\) is unramified over \(\mathbb Q_p\) and contains the corresponding completion of \(\sigma K\).
Both \(T_r\) and \(\alpha\) are units.
The translated polynomial has constant term of order one and unit leading coefficient, and its reduction has order exactly \(j=j_r\) at zero since \(L_r\) is a unit.
Hensel lifting gives the Eisenstein factor of degree \(j\) containing \(\alpha/T_r-1\).
The complementary factor is a unit there.
The displacement has valuation \((\log p)/j\), and \(p>t>j\) makes the leading derivative term strictly dominant.
The chain rule introduces only unit factors, giving \(v(R(\beta))=(j-1)(\log p)/j\).

Put \(W=\mathbb Q_p(\sigma K,\alpha)\).
The compositum \(UW=U(\alpha)\) is unramified over \(W\) by base change, so \(W\) has absolute index \(j\).
The base completion has index one.
Transitivity of the trace dual gives \(\mathfrak D_L=\mathfrak D_{L/K}\mathfrak D_K\mathcal O_L\), and the base different exponent here is zero.
Thus the tame absolute exponent \(j-1\) belongs entirely to the relative different.
Over a prime \(\mathfrak P\) of \(L\) of absolute residue degree \(f\), at most \(jf\) embeddings contribute after removing each good pair once, even with multiple assignments.
The total is at most \((j-1)\log\mathrm N\mathfrak P\).
Summing these bounds uses at most \(ed(\delta_L-\delta_K)\), with coefficient one.
Other primes over the same \(p\) may have ramification in \(K\).

### The remaining finite sum

For fixed \(i,\sigma,r,p\) the assigned embeddings have distinct root values and each displacement occurs with bounded multiplicity in the zero sum.
Translation by one preserves the Gauss norm in both directions.
After removing the zero of order \(m'\) at the centre, factorization gives the positive valuation sum as the constant term valuation minus the minimum coefficient valuation.
Both terms shift equally under the common division by \(b_v\).
In the original coefficients the extra cost follows from
\[
 -\min_j\{v(c_j)+a_jv(T_r)\}\le a_v+N|v(T_r)|
                   \le a_v+\sum_k|v(r_k)|,
\]
since \(v(S_r)=0\).
The centre uses the transverse identity or \(L_r\), according to \(S_r\ne1\) or \(S_r=1\).

The additional \(a_v\) occurs once per group up to bounded multiplicity.
Summing it over an entire orbit and the finite places costs at most \([E_r:\mathbb Q]h_1(c)\) by restriction of the place weights and nonnegativity at infinity.
This gives \(O_t(eM_i h_1(c))\) for each \(i\).
For a remaining positive order \(k'\) of \(S_r-1\), the bound \(k'\le2(k'-1)_++\mathbf1_{\rm bad}\) holds because every good first order pair has been removed.
Over a prime of index \(e'\) and residue degree \(f'\), the \(e'f'\) embeddings convert its valuation to \(k'\log\mathrm N\mathfrak p\).
The full orbit supplies exactly the degree factor multiplying the normalized sums in (6).
The other absolute and positive valuations are covered by (4) in the same way.
These estimates and (7) prove (8).

### Infinite places and the conclusion

The local \(E\) includes \(1+\log 2+a_v+\log(1+\max_l\|p_l\|_2)\).
The gap interpolation on the nodes \(a_j/N\) costs a constant depending only on \(t\), and its nonzero subsum has modulus at least \(\exp(-E)\).
When \(R/N\) is small, expansion of a nonzero short derivative in the longitudinal and transverse directions gives a transverse derivative of modulus at least \(\exp(-C_0E)\) as in v1.
Since the embedded coefficient sum is \(\exp(a_v)\) and the monomial moduli are at most \(\exp(E)\), the function and its first two derivatives on the unit bidisc are bounded by \(\exp(O_t(E))\).
The contraction and Cauchy estimates therefore give the same graph bounds and low coefficient of \(\phi'\).
At logarithmic radius \(l'\ge C_3E\) the normalized Taylor tail is \(O_t(\exp(O_t(E)-l'))\), so the circle estimate, Rouché count and Jensen inequality of v1 are uniform even for \(a_v\) much larger than \(\log N\).

At the first radius the logarithms giving \(w\) allow \(O(1+\ell_i/(\log N)^{10})\) choices per label.
For each choice the first \(t\) derivatives starting at order zero of the exponential sum cannot all vanish by the distinct frequencies.
Normalizing by their maximum bounds the solution on radius four through the bounded differential system.
Cauchy gives a value of modulus at least \(1/(t-1)!\) in the unit disc and Jensen then gives \(O_t(1)\) possible zeros there.
The point and the two parameters determine \(\alpha^u\), hence \(\alpha\) by primitivity and the embedding by its label.
This bounds the exceptional count by \(O_t(eN/(\log N)^{10})\), so the second radius costs only \(O_t(eN/(\log N)^9)\) beyond the summed \(E\) terms.

At \(l'=C_5(E+\log N)\) the increment satisfies \(|\xi|\le\exp(-l'/2)\).
For \(S_r\ne1\) the transverse derivative \(A_i(r)\) has modulus \(\gg_t\exp(-C_0E)/N\), so the quadratic error divided by the linear term is \(O_t(N^3\exp(O_t(E)-l'/2))\).
A single sufficiently large \(C_5\) gives the lower bound \(|P(T_r)|\ge|A_i(r)||S_r-1|/2\).
The same choice makes \(0<|\alpha/T_r-1|<N^{-3}\) and dominates \(N^3\exp(O_t(E))\) by \(\exp(l')\), as needed to compare the two Jensen weights.
For \(S_r=1\) simplicity excludes the centre and division by \(Z^{j_r}\) leaves \(L_r\).

On \(|Z|=N^{-2}\) the bounds on \(h_i\) and \(N|S_r-1|=o(1)\) keep both monomial perturbations bounded.
Division at the centre costs at most \(2t\log N\).
The boundary therefore adds only \(a_v\) to the coordinate and logarithmic costs of v1.
For each base embedding there are \(O_t(M_i)\) labels and the group counts each displacement with bounded multiplicity.
Thus this extra sum is \(O_t(eM_i h_1(c))\), since the finite part of the normalized coefficient height is nonnegative.
The centre losses sum by (4) and the archimedean part of (6), proving (9).

The product formula applies to the single global nonzero \(R(z^u)\) after \(c_0=1\).
The infinite log sum equals the signed finite valuation sum, which is bounded above by (8) and below by \(ed\log N\) minus (9).
After division by \(ed\) the remaining \(N/(d(\log N)^5)\) is \(O(1)\) even at the degree threshold.
This proves (2).
For the relative minimal polynomial \(H\), irreducibility, separability and \(H(0)\ne0\) give the hypotheses of (4.4).
For its primitive local multiple the complementary truncations are integral in every component and their basis determinant is the leading coefficient to power \(d-1\).
The resulting discriminant divisibility gives \(D_K(H)\ge e^{-1}\log\mathrm N_{K/\mathbb Q}\mathfrak d_{L/K}=d(\delta_L-\delta_K)\).
Since \(h_1(c)=o(\log N)\), this gives (3) with the claimed normalization.

### Source evidence and limits

I checked the cited passages in Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, Hexagon 2612.05226v1, printed and PDF pp. 5–6 and 10–22, including the displayed parameter and exponent in (2.1) and its proof.
The original file had SHA-256 `9712d0fcc9d569c512357e4f819a7bf4f7b240ad8be50bbd30ab02fab02d78c7`.
The proof of v5 uses the local comparison on p. 22 and the method of §3 with the stated changes.
The fixed input hypotheses of Theorems 3.1 and 4.1 supply no varying-field conclusion here.
The one-variable Jensen identity suffices for the projected roots, independently of the height normalization issue in Den09.

I used (2.1) at the scope of ND26 U001 and R2337, including the substitute covering bound and the Ser26 transcription for the pinned release.
The Witt input relies on correspondence with the reported build, export and external checker results.
I did not reprove Witt vanishing, compile Lean, repeat kernel checks or independently audit all of §2.
For the different I used the trace calculation and the Conrad evidence identified in ND26 U002.
The sharper covering attribution and the Serre proposition locator in ND26 remain unchecked here.
The direct C940 calculation supplies the closed-disc step independently of the disputed lecture arguments.
I found the source evidence adequate for these uses at the stated depth.
The claim gives no verification of (1) or of the simple root and subsum conditions for general integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 v5 statement](../../claims/Yin_C_G0944_v5.md#statement) | I checked (1), the uniform estimate (2) and the relative normalization in (3). |
| [Finding](#finding) | [C944 v5 motivation](../../claims/Yin_C_G0944_v5.md#origin) | I checked the roles of the base discriminant and finite coefficient height. |
| [Finding](#finding) | [C944 v5 labels](../../claims/Yin_C_G0944_v5.md#labels) | I checked the gap, the primitive simplex, isolation and orbit sizes. |
| [Finding](#finding) | [C944 v5 minor](../../claims/Yin_C_G0944_v5.md#minor) | I checked multiplicities and both projective height bounds in (4). |
| [Finding](#finding) | [C944 v5 basis](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) for fractional ideals and its sum over the labelled fields. |
| [Finding](#finding) | [C944 v5 excess](../../claims/Yin_C_G0944_v5.md#excess) | I checked the uniform substitution and all bad primes in (6). |
| [Finding](#finding) | [C944 v5 local scaling](../../claims/Yin_C_G0944_v5.md#places) | I checked (7), the implicit equation and cancellation in the contact identity. |
| [Finding](#finding) | [C944 v5 finite charges](../../claims/Yin_C_G0944_v5.md#contacts) | I checked the relative tame exponent and the remaining groups in (8). |
| [Finding](#finding) | [C944 v5 infinite charges](../../claims/Yin_C_G0944_v5.md#infinite) | I checked both radii, (9), the product formula and the deduction of (2) and (3). |
| [Finding](#finding) | [C944 v5 scope](../../claims/Yin_C_G0944_v5.md#limits) | I checked the hypotheses that remain necessary inputs to this argument. |
| [Finding](#finding) | [C944 v1 statement](../../claims/Yin_C_G0944_v1.md#statement) | I identified the coefficient and field restrictions of the original estimate (1). |
| [Finding](#finding) | [C944 v1 line](../../claims/Yin_C_G0944_v1.md#line) | I checked the gap and the local weights over the chosen orbit. |
| [Finding](#finding) | [C944 v1 directions](../../claims/Yin_C_G0944_v1.md#lattice) | I checked the cutoff, saturation, transverse directions and short basis. |
| [Finding](#finding) | [C944 v1 critical points](../../claims/Yin_C_G0944_v1.md#critical) | I checked isolation, contact orders and stabilizers with base labels. |
| [Finding](#finding) | [C944 v1 projections](../../claims/Yin_C_G0944_v1.md#minor) | I checked the bidegrees and rank drop retained over a field. |
| [Finding](#finding) | [C944 v1 monomials](../../claims/Yin_C_G0944_v1.md#fields) | I checked the spanning argument up to selection of a basis over the ground field. |
| [Finding](#finding) | [C944 v1 excess](../../claims/Yin_C_G0944_v1.md#excess) | I checked the orbit weights and the exclusions for a good prime. |
| [Finding](#finding) | [C944 v1 local error](../../claims/Yin_C_G0944_v1.md#local) | I checked the changes in (8) and the two interpolations in (9) and (10). |
| [Finding](#finding) | [C944 v1 implicit series](../../claims/Yin_C_G0944_v1.md#finite) | I checked the coefficient hypotheses of (11) and the dominance in (12). |
| [Finding](#finding) | [C944 v1 good contacts](../../claims/Yin_C_G0944_v1.md#tame) | I checked (13), Hensel lifting, the index and the single derivative charge. |
| [Finding](#finding) | [C944 v1 Gauss norm](../../claims/Yin_C_G0944_v1.md#groups) | I checked the minimum coefficient valuation and the orbit sum leading to (14). |
| [Finding](#finding) | [C944 v1 complex estimate](../../claims/Yin_C_G0944_v1.md#complex) | I checked the effect of the local coefficient size throughout (15) and (16). |
| [Finding](#finding) | [C944 v1 first radius](../../claims/Yin_C_G0944_v1.md#radii) | I checked the frequency normalization and reconstruction used in (17). |
| [Finding](#finding) | [C944 v1 second radius](../../claims/Yin_C_G0944_v1.md#jensen) | I checked the centre estimate and the revised boundary cost in (18). |
| [Finding](#finding) | [C944 v1 product formula](../../claims/Yin_C_G0944_v1.md#product) | I checked the signed finite sum for the original derivative. |
| [Finding](#finding) | [C944 v1 local discriminant](../../claims/Yin_C_G0944_v1.md#tower) | I used the local lattice comparison and the norm identity for the relative different. |
| [Finding](#finding) | [C940 v1 hypotheses](../../claims/Yin_C_G0940_v1.md#statement) | I checked the local series conditions (2) for the scaled derivative. |
| [Finding](#finding) | [C940 v1 estimate](../../claims/Yin_C_G0940_v1.md#application) | I checked the strict threshold, multiplicities and zero error case in (3). |
| [Finding](#finding) | [C940 v1 decision](../../claims/Yin_C_G0940_v1.md#decision-closed-disc-formula) | I confirmed the adopted result requires the series construction as input to (3). |
| [Finding](#finding) | [ND26 U001 inequality](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the quantifiers, weights and all three terms of (2.1). |
| [Finding](#finding) | [ND26 U001 covering](../literature/ND26/Yin_U001.md#approximation) | I identified the substitute bound used for the uniform auxiliary height. |
| [Finding](#finding) | [ND26 U001 Witt input](../literature/ND26/Yin_U001.md#witt) | I checked the scope of the two-step input used in Lemma 2.3. |
| [Finding](#finding) | [ND26 U001 range](../literature/ND26/Yin_U001.md#conclusion) | I checked the absolute cutoff and the stated evidence limit. |
| [Finding](#finding) | [ND26 U002 edition](../literature/ND26/Yin_U002.md#nd26-u002) | I compared the fixed equation argument on pp. 11–20 with the v5 extension. |
| [Finding](#finding) | [ND26 U002 conventions](../literature/ND26/Yin_U002.md#nd26-u002-statement) | I checked heights, logarithmic discriminants and normalized excess. |
| [Finding](#finding) | [ND26 U002 gap](../literature/ND26/Yin_U002.md#nd26-u002-simple) | I used only the gap calculation and the root derivative identity. |
| [Finding](#finding) | [ND26 U002 coordinates](../literature/ND26/Yin_U002.md#nd26-u002-curves) | I checked the two integral directions, the graph and its order. |
| [Finding](#finding) | [ND26 U002 elimination](../literature/ND26/Yin_U002.md#nd26-u002-heights) | I compared the projections and the original rational basis estimate. |
| [Finding](#finding) | [ND26 U002 substitution](../literature/ND26/Yin_U002.md#nd26-u002-excess) | I checked the powers of the logarithm for the varying critical fields. |
| [Finding](#finding) | [ND26 U002 local coefficients](../literature/ND26/Yin_U002.md#nd26-u002-local) | I compared (3.6)–(3.9) with the two modified local errors. |
| [Finding](#finding) | [ND26 U002 finite series](../literature/ND26/Yin_U002.md#nd26-u002-finite) | I checked the scalars and local orders used in (3.11) and (3.12). |
| [Finding](#finding) | [ND26 U002 grouping](../literature/ND26/Yin_U002.md#nd26-u002-tame) | I checked the single charge and the unnormalized prime sum. |
| [Finding](#finding) | [ND26 U002 different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the lower bound and tame equality at a single prime. |
| [Finding](#finding) | [ND26 U002 base change](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the Hensel and compositum arguments for the completion of the labelled root field. |
| [Finding](#finding) | [ND26 U002 local inequality](../literature/ND26/Yin_U002.md#nd26-u002-infinity) | I checked the dependence on the local error in (3.14). |
| [Finding](#finding) | [ND26 U002 two radii](../literature/ND26/Yin_U002.md#nd26-u002-discs) | I compared the two counts and the boundary term with the varying coefficient sum. |
| [Finding](#finding) | [ND26 U003 normalization](../literature/ND26/Yin_U003.md#nd26-u003-statement) | I checked the finite Gauss norm functional and scalar invariance. |
| [Finding](#finding) | [ND26 U003 comparison](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked (4.4) for the relative minimal polynomial at every finite place. |
| [Finding](#finding) | [ND26 U003 tower](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I used the exact identity with both logarithms multiplied by the relative degree. |
| [Finding](#finding) | [Ser26 U001 range](../literature/Ser26/Yin_U001.md#parameters) | I checked that the transcribed numerical range permits varying degrees. |
| [Finding](#finding) | [Ser26 U001 quantifiers](../literature/Ser26/Yin_U001.md#chain) | I identified the two tests with the valuation sets chosen before the polynomials. |
| [Finding](#finding) | [Ser26 U001 limits](../literature/Ser26/Yin_U001.md#verification) | I retained the dependence on the pinned source and reported external checks. |
| [Finding](#finding) | [Den09 U001 Jensen formula](../literature/Den09/Yin_U001.md#mahler-measure) | I used the one-variable root formula including unit circle zeros. |
| [Finding](#finding) | [Den09 U001 height](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the questioned degree convention plays no role. |
| [Finding](#finding) | [LLL82 U001 lengths](../literature/LLL82/Yin_U001.md#reduction) | I checked the product bound from the diagonal inequalities in (1.7). |
| [Finding](#finding) | [LLL82 U001 basis](../literature/LLL82/Yin_U001.md#complexity) | I used existence of a reduced basis for the integral Gram matrix. |
| [Finding](#finding) | [Con26g U001 trace dual](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the norm of the different and the primewise tame exponent. |
| [Finding](#finding) | [R2336 v1 finding](Yin_R_G2336_v1.md#finding) | I compared the C940 application and its boundary case with the earlier review. |
| [Finding](#finding) | [R2337 v1 finding](Yin_R_G2337_v1.md#finding) | I checked the prior scope of (2.1), its covering substitute and its Witt reliance. |
| [Finding](#finding) | [R2340 v1 finding](Yin_R_G2340_v1.md#finding) | I checked the fixed source scope and the limits of the closed-disc and ramification evidence. |
