---
author: Yin
---

# Interior roots and prescribed factors of character lifts in C1001 v13

## Finding

At 2026-12-30T20:39 UTC I found no mathematical gap in the [statement of C1001 v13](../../claims/Yin_C_G1001_v13.md#statement), its proof through (18) or its stated limitations.
I checked the entire 488-line working candidate with SHA-256 `959FFC55306DFAF383231609644FCE14D2FC2BC055DC1EEC02FAF5504FF936AA`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The assignment supplied the fixed candidate, review questions, Task context and adoption information about earlier inputs.
I received no prior finding on v13, development dialogue or author defense.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld, then compared the relevant fixed decisions, source evidence and earlier reviews.
For C281 v1 I checked the norm argument directly in v13 and isolated the cited mathematical section following the older file's history before consulting decisions.
This finding covers the intermediate Claim alone.

### Records and actual lists

At a fixed degree bound the competitor \(2\) bounds the search by \(m\le\log 2\), so the coefficient of degree \(n-i\) at degree \(n\) has modulus at most \(2\binom ni\).
Finiteness gives positive attained minima and forces \(d\to\infty\) along the assumed sequence.
Monotonicity then gives both \(\mu_-\to0\) and \(m_*\to0\), since both degree bounds tend to infinity.
Each first attaining degree eventually gives a strict drop below the constant minimum.
Removing a zero root preserves measure, a leading or nonzero constant coefficient of modulus at least two costs at least \(\log 2\), and a proper factorization would yield a lower degree positive competitor.
Thus each monic minimizer in use is irreducible with unit constant coefficient.
Positive measure excludes torsion and the eventual strict Smyth threshold gives reciprocity with constant term one.
The pairs have no fixed points, the interior depths sum to the corresponding total measure and \(\exp(-\mu)\le|\alpha|\le\exp(\mu)\) at every root of \(P\).

The full v10 family uses \(N=d^2\), the first dyadic \(q\ge7.9L_N/D\), every prescribed shorter length and the ordered weights \(T_i\).
Its defining form dominates \(\operatorname{diag}(T_i)\), and its size is at least \(2.13^g\) before \(r\) and the sample are chosen.
The revealed data receive their original probabilities once.
The two conditional draws agree off the paired positions in the reversed block and have equal changes at \(g-1\pm j\).
Revealing the paired differences cannot increase the mean conditional variance, so the bound \((128/\pi)\tau_d\) holds per lift on this law.
Averaging over the fixed family on one sampled list and applying Markov at \((256/\pi)\tau_d\) retains probability at least \(1/2\).
The zero list costs at most \((2\mathcal R/(d-1)+\log 2)/(r\log(8/5))\) by the averaged guessing bound with reference success at most \((5/8)^r\).
This loss tends to zero by \(r\to\infty\) and \(\mathcal R/(d-1)=o(r)\).
On each retained list a second Markov bound at \((512/\pi)\tau_d\) leaves at least half the same family, proving (1).
The generation event of v10 is unnecessary here.

### Trace coordinates and residues

For every nonzero supported list the highest nonzero digit is the leading coefficient of \(h\) since \(H_j\) is monic of degree \(j\).
The degree bound \(r<g\) gives \(h(t)\ne0\).
The additive dual identification gives \(f(t)=\sum_w n_w f_w(t)\ne0\) exactly when \(v\ne0\).
Since \(\beta_1^{1-g}b(\beta_1)=h(t)\), the two integral coordinates are \(A(t)=h(t)f(t)\ne0\) and zero.
All conjugate products are nonzero.
For \(n=\deg A\), the extreme powers of \(F\) are \(g-1\pm n\) with equal nonzero coefficients, coinciding in a single term for \(n=0\).
Thus \(a=g-1-n\), \(\deg F=d-2-a\) and \(\deg B=2n=d-2-2a\).
Removing the initial power and signed content preserves the symmetry about the shifted midpoint and gives \(B(0)\ne0\).

Fix a realizing pair of return words for the list.
Their difference vanishes at every conjugate and is zero on the shared prefix and following block.
After division by \(\beta_i^{pd}\), position \(pd-1-u\) contributes exponent \(-1-u\) and the suffix begins at exponent \(d\).
The block contributes \(\beta_i^{-g}h(t_i)\), giving (10) with \(d+g=3g\) and one polynomial of at most \(N\) digits bounded by two for all \(i\) and all lifts.
An empty suffix forces \(h(t)=0\).
For a single nonzero digit the reverse triangle inequality gives at least \(2|z_j|\sinh(j\ell)\ge2j\ell\).
If \(d\ell/\log d\to\infty\), then \(2d^2\exp(-3g\ell)=o(d^{-1})\) and \(\ell\ge d^{-1}\) eventually, excluding that list even before selecting lifts.

The weight bound \(T_i\ge N^2/(5(1+N\mu))\ge1\) and \(T_i\le N^2\), \(D\ge1\) give \(q<16N\) and \(|v_i|\le16kN\sqrt g\).
At a representative the derivative is \(\beta_i^{g-1}\delta_i S'(t_i)\), and at its inverse it is \(-\beta_i^{1-g}\delta_i S'(t_i)\).
The same powers in \(F\) cancel, so the residues are \(c_i=h(t_i)\overline{v_i}\) and \(-c_i\), including on the circle.
Their moduli are at most \(32kN^2\sqrt g\,|\beta_i|^{3g}\le32kd^5|\beta_i|^{3g}\).
All poles are simple and \(\deg F<d\), giving (11) without a polynomial part.

### Boundary integrals and both orientations

Multiplication by \(u-\beta\) costs at most two on the circle.
For either quotient in (12), square root subadditivity thus gives the stated sum with coefficient \(\sqrt{2\mathcal U_k}\).
The distance bound follows from \(4|\alpha|\sin^2(\theta/2)\le|u-\alpha|^2\), \(|\alpha|\ge1/2\) and \(|\sin(\theta/2)|\ge|\theta|/\pi\).
The normalized integral of \(\sqrt{\pi/|\theta|}\) is two.
Concavity applied to \(1+|Y|^{1/2}\) gives (12) since \(1+16d^{7/2}\sqrt{k}\le(2dk)^5\).
Logarithmic singularities are integrable, and \(m(X-\beta)=0\) gives signed mean \(m(F)-\mu\) for each quotient.
Integrality gives \(m(F)\ge0\), so \(\int\log^-|H|\,d\nu\le10\Lambda_k+\mu\le11\Lambda_k\).
Subtracting the log of the positive content and removing the monomial proves the measure bounds in (2).

For \(s=|\beta|\), \(z=\beta/s\), the substitution \(u=z(s+w)/(1+sw)\) transports probability arclength to the stated Poisson weight by the inverse boundary derivative.
The factor \(u-\gamma\) becomes \(((\beta-\gamma)+(z-s\gamma)w)/(1+sw)\).
The denominator has log mean zero, and the numerator has log mean \(\log\max\{|\beta-\gamma|,|1-\bar\gamma\beta|\}\) since \(|z-s\gamma|=|1-\bar\gamma\beta|\).
Here \(\gamma\ne\beta\) by nonvanishing of \(F(\beta)P_\beta(\beta)\), and the centered formula covers boundary zeros and a constant numerator.
The difference of the two squared distances is \((1-|\beta|^2)(1-|\gamma|^2)\) with the reflected distance first.
This gives exactly \(+G_F-G_{P_\beta}\) in (13), retaining the leading coefficients in \(\log|H(\beta)|\).
The kernel maximum is at most \(4/\ell\) since \(1-\exp(-\ell)\ge\ell/2\) for \(0<\ell\le1\).
Thus the negative contribution costs at most \(44\Lambda_k/\ell\).
Cancellation gives \(H(\beta)=c_i\), hence \(\log|H(\beta)|\le5\Lambda_k-3g\ell\).
The zero of order \(a\) at the origin contributes \(a\ell\), so \(G_F=G_B+a\ell\).
Combining these estimates gives (3) since \(44+5\ell\le50\).

Cyclotomic factors contribute zero to \(G_B\) and \(a=g-1-g_- -\deg C/2\) gives (4).
With one preceding interior root \(\gamma\), the only term for sign \(\epsilon\) has numerator at most two and denominator \(|\beta-\epsilon\gamma|\).
Dropping \(G_{P_\beta}\ge0\) yields (14), uniformly bounded by \(2\exp(-d\ell/2)\) eventually for \(k\le K\) under the depth hypothesis.
At least one distance is at least \(|\gamma|=\exp(-\mu_-)\to1\), excluding that sign even if the two signs use different lists and combinations.
With the decrement, both distances are at least \(\exp(-\mu_-)(\exp(\mu_- -\ell)-1)\ge5\exp(-\mu_-)/(d\log^4(3d))\) because \(\ell\le\mu\).
This exceeds the common upper bound since the depth hypothesis implies \(d\ell/\log d\to\infty\).
For a single current interior root \(\ell=\mu\), the lower bound \(2/\log^3(3d)\) suffices for bounded \(K\).

### Counting the residues of the prescribed substitution

For \(l=\lfloor\sqrt d\rfloor\) the finite determinant estimate applies to monic separable integral \(P\).
The discriminant factor has modulus at least one and the normalized derivative rows cost \(\binom{d+l-1}{i}\) beyond their common square root factor.
Using \(d+l\le2d\) and \(\mu<1\) gives \(l\log\|P\|_{\mathbb T}\le d\log(2d)+2d+l(l-1)\log(2d)/2\).
Division by \(l\ge\sqrt d/2\) gives the claimed \(8\sqrt d\log(2d)\) bound.
Every coefficient of \(P\) is bounded by the circle supremum.
Solving \(b_{i-1}-\alpha b_i=[X^i]P\) downward for \(|\alpha|\le1\) and upward otherwise keeps the multiplier of the preceding value at modulus at most one.
Each of the \(d\) quotient coefficients costs at most \(d\|P\|_{\mathbb T}\).
Summing over the \(d\) residues in (11) at \(k=1\) gives \(32d^5 d^3\|P\|_{\mathbb T}\le V_d\) in (15).

For either sign each root of \(P_*\) has \(j\) distinct nonzero preimages, with the same total positive log modulus as that root.
Even degree preserves the monic leading coefficient under either sign, and \((\epsilon X^j)^{-1}=\epsilon X^{-j}\) gives reciprocal symmetry of \(Q\).
There are no torsion preimages, so inversion acts freely and equality of traces identifies precisely an inverse pair.
Grouping the reciprocal coefficients gives a monic integral \(J\) of degree \(ej\) with \(ej\) distinct roots, even for reducible \(Q\).
The inequalities \(2e\le d^{1/5}\) and \(j\le e+1\) give \(ej\le d^{2/5}<g\) eventually.

For each trace \(s\), the maximum modulus bound for the polynomial \(F_w\) on the closed disk gives \(|A_w(s)|=|\eta_s|^{1-g}|F_w(\eta_s)|\le R_s\).
The depths are invariant under conjugation and sum over all traces to \(m(Q)=m_*\).
Using half-open intervals of length \(1/2\) in each real coordinate gives at most \(4R_s+2\le6R_s\) choices there.
For two entries of one cell the difference has modulus below one at real traces and below \(\sqrt{2}/2\) at each nonreal trace, including its omitted conjugate.
For each monic irreducible factor of \(J\) a nonzero residue difference would therefore give a nonzero algebraic integer of absolute norm less than one.
Vanishing modulo every factor implies divisibility by \(J\) by squarefreeness, with integral quotient by monic division.
Counting complex places twice gives the product \((6V_d)^{ej}\exp((g-1)m_*)\).
Indeed \(\log(6V_d)=\log192+8\log d+8\sqrt d\log(2d)\le20\sqrt d\log(2d)\) for \(d\ge4\).
The log count in (16) is bounded by \(20d^{9/10}\log(2d)+(g-1)m_*=o(g)\) uniformly since \(d^{9/10}\log(2d)=o(g)\) and \(m_*\to0\).

For each fixed list in (1), sign and exponent, the ratio of eligible lifts to cells tends to infinity.
Three distinct lifts in one cell suffice to choose two distinct nonopposite ones.
Swapping the sign words negates the ordered sum and preserves the conditional law, so the real bias is even.
The parity exclusion, all quadratic tests and \(M_b\) are invariant under negation, making \(w_2,-w_1\) distinct eligible lifts on that very list.
Linearity of the fixed remainder map gives \(A=A_{w_2}-A_{w_1}=JU\ne0\) with \(k=2\).
Consequently \(\deg U=g-1-a-ej\ge0\), and \(X^{-a}F=QX^{\deg U}U(T)\).
The last factor has equal nonzero extreme coefficients and degree \(2\deg U\), also for constant \(U\).
Gauss's content formula over \(\mathbb Z\) leaves the monic \(Q\) intact when normalizing the product.
The sign giving \(F_0\) gives the primitive reciprocal \(C\) of positive leading coefficient and degree \(2\deg U=d-2-2a-2ej\).
Thus \(0\le a\le g-1-ej\) and \(m(B)=m_*+m(C)\le11\Lambda_2\) by (2).

### The cofactor for one chosen root

At most \(e\) interior depths of \(P_*\) each exclude at most one integer by \(|j\ell-s|<\ell/3\).
Thus one \(j\le e+1\) works for the chosen \(\beta,P_*\) before the list, sign and pair.
Since \(\min(j\ell,s)\le s\le m_*<1\), the radial difference is at least \(\exp(-1)(1-\exp(-\ell/3))\ge\ell/18\) for both signs.
Over \(\eta^j=\epsilon\gamma\) the products in the Green ratio are \(1-\epsilon\bar\gamma\beta^j\) and \(\beta^j-\epsilon\gamma\).
Exactly the preimages of interior roots contribute, so \(G_Q(\beta)=G_{P_*}(\epsilon\beta^j)\) with at most \(e\) terms bounded by \(\log(36/\ell)\) in (17).

For every pair realizing (6) at that exponent, subtracting (17) from (3) gives the first line of (8) with multiplicities.
By (7), \(50\Lambda_2/\ell=o(d\ell)\) and \(\ell\ge d^{-1/2}\) eventually.
The remaining relative error is at most \(d^{1/5}\log(36\sqrt d)/(2\sqrt d)=o(1)\).
Since \(3g-a=d+1+ej+\deg C/2\), positivity forces an interior root of \(C\).
All such roots are nonzero and the sum of their depths is \(m(C)-\log|C(0)|\le M=m(C)\), retaining the leading coefficient even for nonmonic \(C\).
Thus \(M>0\), and \(\deg C<d\) gives \(M\ge\mu_-\).
Additivity with \(Q\) now gives the remaining bounds in (8).

For depth \(s<\ell/2\) the squared ratio is \(1+(1-|\xi|^2)(1-|\beta|^2)/|\beta-\xi|^2\), maximized at equal arguments.
Its half logarithm is bounded by the integral of \(\coth x\) from \((\ell-s)/2\) to \((\ell+s)/2\).
The integrand is at most \(1+4/\ell\le5/\ell\), so the shallow contribution is at most \(5M/\ell\le55\Lambda_2/\ell\).
Together with the previous errors this gives (18) with \(105\Lambda_2/\ell+e\log(36/\ell)=o(d\ell)\).
At most \(2M/\ell\) deeper roots carry at least \((3g-a)\ell/2\), so one contributes at least \((3g-a)\ell^2/(4M)\).
The numerator is at most two, giving \(|\beta-\xi|\le2\exp(-(3g-a)\ell^2/(4M))\), and \(4M\le44\Lambda_2\) gives the second inequality in (9).
This is a root of the actual quotient after removing one copy of \(Q\), allowing a repeated value and a choice of exponent depending on the chosen root.
There is no simultaneous matching assertion.

### Source evidence and scope

I checked the selected decisions for the cited Claim inputs and the indicated prior findings at their actual interfaces.
The mathematical bodies of v8, v9 and v10 through their final sentence with one final newline reproduce the working hashes in R2929, R2932 and R2939 respectively.
I used their established bounds and checked the applications here.
I checked the local extension of the norm argument to all factors of \(J\) independently of the single-field self-review in R535.

I found the retained source evidence sufficient for the uses below.
Den09 supplies the one-variable log integral with multiplicities, leading coefficient and boundary zeros.
Smy71 applies to the monic irreducible polynomials once \(\exp m\) is below the specified cubic root.
Hay59 supplies the centered real log-modulus formula with integrable boundary zeros, with the electronic display issue addressed in its inspection.
Vou96 gives the strict total-measure inequality for a nonzero nontorsion root of degree \(d\ge2\) at statement scope.
Hun74 applies to the two nonzero integral factors over the unique factorization domain \(\mathbb Z\).
I reused these inspections without a new audit of the originals or of Voutier's determinant and numerical estimates.

After common scalar normalization the lifted coordinates are \(F_0,0\), so common polynomial division by \(X^a C\) yields \(Q,0\).
This recovers measure \(m_*\) already supplied by the assumed sequence.
The whole output retains the cofactor cost in (8) for the selected exponent under (7), and the upper bound in (6) can grow.
The argument supplies neither a unit input nor a short representation of the precise preceding direction.
It gives no smaller positive competitor through degree \(d-1\) and no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1001_v13.md#origin) | I checked which earlier tests motivate the two questions addressed here. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1001_v13.md#statement) | I checked the hypotheses, order of choices, uniformity and conclusions (1)–(9). |
| [Finding](#finding) | [Records and lists](../../claims/Yin_C_G1001_v13.md#inputs) | I checked first attainment, the law in (1), nonvanishing and the exact exponents in (2). |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G1001_v13.md#residues) | I checked (10)–(11), the one-digit exclusion, both derivatives and the bounds on the signed sums. |
| [Finding](#finding) | [Pole cancellation](../../claims/Yin_C_G1001_v13.md#green) | I checked (12)–(13), the linear factor identity, both quotient means and the monomial correction in (3). |
| [Finding](#finding) | [Orientations](../../claims/Yin_C_G1001_v13.md#previous) | I checked (4)–(5) and (14) for both signs with independent choices of lists and lifts. |
| [Finding](#finding) | [Prescribed factor](../../claims/Yin_C_G1001_v13.md#factor) | I checked (15)–(16), the factorwise norm argument, the eligible difference and every normalization in (6). |
| [Finding](#finding) | [Remaining roots](../../claims/Yin_C_G1001_v13.md#cofactor) | I checked (17)–(18), the choice in (7) and the mass and distance bounds (8)–(9) for every qualifying pair. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1001_v13.md#limits) | I checked common division, the retained measure and the dependence on the chosen root. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimum over all integer polynomials and the strict drop argument in (9). |
| [Finding](#finding) | [C1001 v2](../../claims/Yin_C_G1001_v2.md#discriminant) | I checked the dual identification in (6), including complex conjugation and additivity. |
| [Finding](#finding) | [C1001 v5](../../claims/Yin_C_G1001_v5.md#scales) | I checked the ordered weight estimate (10) at the current depths and length. |
| [Finding](#finding) | [C1001 v6 order](../../claims/Yin_C_G1001_v6.md#order) | I checked the two integral summands and the degree convention for remainders. |
| [Finding](#finding) | [C1001 v6 division](../../claims/Yin_C_G1001_v6.md#statement) | I checked the allowed common divisor operation on lifted coordinates. |
| [Finding](#finding) | [C1001 v8 inputs](../../claims/Yin_C_G1001_v8.md#statement) | I checked the block indices, alphabet, weights and revealed data. |
| [Finding](#finding) | [C1001 v8 sampling](../../claims/Yin_C_G1001_v8.md#sampling) | I checked the joint support and original weights of the additional data. |
| [Finding](#finding) | [C1001 v8 variance](../../claims/Yin_C_G1001_v8.md#variance) | I checked the individual mean bound after conditioning on more data. |
| [Finding](#finding) | [C1001 v8 collision](../../claims/Yin_C_G1001_v8.md#collision) | I checked the guessing probability and the averaged zero-list loss. |
| [Finding](#finding) | [C1001 v8 suffix](../../claims/Yin_C_G1001_v8.md#suffix) | I checked the one suffix across all pairs, including the empty case. |
| [Finding](#finding) | [C1001 v8 coordinate](../../claims/Yin_C_G1001_v8.md#order) | I checked the surviving product and its extension by integral linearity. |
| [Finding](#finding) | [C1001 v9 event](../../claims/Yin_C_G1001_v9.md#statement) | I checked the option of using the full family and the list law. |
| [Finding](#finding) | [C1001 v9 probability](../../claims/Yin_C_G1001_v9.md#count) | I checked both thresholds and the explicit subtraction of the collision bound. |
| [Finding](#finding) | [C1001 v9 record](../../claims/Yin_C_G1001_v9.md#records) | I checked the first degree attaining the preceding minimum. |
| [Finding](#finding) | [C1001 v10 family](../../claims/Yin_C_G1001_v10.md#statement) | I checked (1)–(2), all lengths, the initial modulus, negation symmetry and the sampling definitions. |
| [Finding](#finding) | [C1001 v10 eligibility](../../claims/Yin_C_G1001_v10.md#group) | I checked the size and common qualifications of the full family. |
| [Finding](#finding) | [C1001 v10 sampling](../../claims/Yin_C_G1001_v10.md#inputs) | I checked applicability of the full-family estimate before imposing the extra generation event. |
| [Finding](#finding) | [C1001 v11 context](../../claims/Yin_C_G1001_v11.md#statement) | I compared the earlier two-lift test and its list restriction with the scope here. |
| [Finding](#finding) | [C1001 v11 depth](../../claims/Yin_C_G1001_v11.md#drop) | I checked the one-root substitution into the height inequality. |
| [Finding](#finding) | [C1001 v12](../../claims/Yin_C_G1001_v12.md#depth) | I checked the equal-argument and depth estimates as adapted to a cofactor with multiplicities. |
| [Finding](#finding) | [C904 v317](../../claims/Yin_C_G0904_v317.md#poisson) | I checked (9) with the actual disk center and the reflected distance. |
| [Finding](#finding) | [C345 v73 estimate](../../claims/Yin_C_G0345_v73.md#statement) | I checked the finite estimate with the total logarithmic measure and admissible multiplicity. |
| [Finding](#finding) | [C345 v73 determinant](../../claims/Yin_C_G0345_v73.md#determinant) | I checked the determinant and binomial costs for the circle supremum. |
| [Finding](#finding) | [C281 v1](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked the strict norm inequality for equal cells and the real dimensions of complex places. |
| [Finding](#finding) | [R2939](Yin_R_G2939_v1.md#finding) | I checked the v10 coverage of eligibility, size and the use of the v9 probability estimate. |
| [Finding](#finding) | [R2932](Yin_R_G2932_v1.md#finding) | I checked the v9 coverage of the original conditional weights and full-family event. |
| [Finding](#finding) | [R2929](Yin_R_G2929_v1.md#finding) | I checked the v8 coverage of the reversed positions, common suffix and surviving coordinate. |
| [Finding](#finding) | [R2883](Yin_R_G2883_v1.md#poisson-averaging-and-the-exceptional-set) | I checked the transformed numerator, denominator and treatment of boundary zeros. |
| [Finding](#finding) | [R562 v73](Yin_R_G0562_v73.md#endpoint-height-review) | I checked the scope of the normalized derivative and determinant estimates. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | I checked the self-review scope for the original single algebraic integer. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | The inspection of arXiv v1, Section 1, pp. 1–2, gives probability arclength and total log measure. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The recorded theorem on published p. 169 gives the multiplicative threshold used at each strict drop. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published proof inspection on pp. 169–175 and its endpoint qualification. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | The inspection of the TIFR electronic edition, Part I, Section 1.2, pp. 1–4, covers (1.2) and the boundary convention. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | The statement inspection of arXiv v1, Corollary 2, p. 4, covers degree times absolute logarithmic height. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the recorded statement and proof of Lemma III.6.11, pp. 162–163, for multiplicativity of content up to units. |
