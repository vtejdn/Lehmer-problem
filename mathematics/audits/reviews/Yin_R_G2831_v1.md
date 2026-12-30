---
author: Yin
---

# Independent review of cyclotomic averages before and after squaring

## Finding

At 2026-12-30T08:07 UTC I found **no mathematical gap** in the whole [working candidate](../../claims/Yin_C_G0993_v1.md#statement), including the uniform forms of (1) and (2) and both examples.
This intermediate review makes no Claim or Task decision.
The result leaves open how a shrinking record could supply the common weights required for a contradiction.

Sheng Yin is the human author of this record.
I reviewed the 554 lines of C993 v1 as a separate Codex agent in a fresh context with no role in proof development or repair.
The 31,167 working bytes had SHA-256 `9813AAC12A7D837899BCE07B7191FFCFC47F9E5428790AA51E7E59E224971639`.
I received the fixed input, scope, requested tests and the main agent's startup information.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then compared the relevant decisions, source evidence and the two cited findings on C345 v961.
I used no development dialogue, drafts, prior assessment of the candidate or author defense.

### Powers and uniformity

The total measure includes the leading coefficient and counts every root with its multiplicity.
For shrinking strict records the ceiling and coefficient bound in C933 v35 give finiteness at each bounded degree.
Below \(\log 2\), strict descent excludes a zero root and both endpoint coefficients have modulus one.
A factorization into positive degrees would give a lower degree factor with positive measure at most the record value.
The threshold in Smy71 applies eventually to the nonzero algebraic integer with positive measure, giving reciprocity and hence even degree since neither fixed point of inversion occurs.
If \(L=\mathbb Q(\alpha^n)\) were proper in \(K=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) would give the same modulus for \(\alpha\).
Thus the unit \(\gamma=N_{K/L}\alpha\) would have positive total measure \(\mu/[L:\mathbb Q(\gamma)]\) in smaller degree, contradicting strict descent even at equality.

For every allowed \(q\), full degree gives exactly the distinct images of \(\alpha^q\), so \(F\) is integral and irreducible with \(m(F)=q\mu\).
In a general reciprocal input the product of the roots is one, forcing even multiplicity at \(-1\) and then at \(1\).
Inversion therefore preserves the powered multiset, including collisions, and the product convention composes under squaring.
Expanding the product counts all labelled subsets in each coefficient, even when products coincide.

In (3) the two radial changes for one pair sum to \(2\sinh s_i\), with \(\sum_i s_i=m_q\).
The nonzero integer discriminant of the powered minimal polynomial permits C345 v108 (3) separately at each power.
After division by \(d\), the reflected sum at fixed order \(\ell\) is \(O_{\ell,M}(\sqrt{\log(2d)/d})\) and the phase replacement costs at most \(2\ell m_q/d\).
Pairing the phases gives the cosine moments with normalization \(1/g\).
Polynomial approximation by the stated binomial variance bound and a finite parameter net give (4) uniformly for \(m_q\le 2M\), including the compact families used in (9).

### Separate positive weights

The recurrence for reciprocal sums recovers an integral monic trace polynomial from \(z^{-g}F(z)\).
Mil22 applies over \(\mathbb Z\) to each symmetric coefficient of \(B\).
The one-pair identity gives the factor \(4\) and the endpoint distance sum is \(4\cosh s_i\), giving both the norm bound and \(B(1)=4^g\) in (5).

For fixed \(\epsilon\), the endpoint intervals in (4) can have limiting mass strictly below \(\epsilon/4\).
The resulting bound on the number of exceptional factors survives all replacements by \(1+w\) and deletion of one factor.
Even a factor with a zero coefficient offers one positive choice.
After fixing these exceptional choices, the good indices fill both adjacent sizes in (7) for large \(g\).
Counting additions and removals gives at least \(n-j+1-m\) and \(j-m\) good choices respectively, both at least \(\epsilon g/4\) in the enlarged range.
The ratio bound therefore survives successive replacements, since the denominator in the replacement ratio is at least \(4\min(d_j,d_{j-1})\).
Taking absolute coefficients of every changed factor gives the majorant \(|t_i-y_i|(1+w)\), yielding relative error \(o(1)\) in (8) when \(m_q\to0\).
Reality then gives strict interior positivity.

The modulus square in (9) has lower bound \(4\min(1,r)\), so the logarithm and its derivative are continuous uniformly on compact positive parameter intervals.
The normalized logarithmic series integrates to zero term by term there.
At \(r=(p/(1-p))^2\) the tilted mean differs from \(j\) by \(o(g)\) uniformly and the variance is at most \(g/4\).
An index within \(\sqrt g\) of the mean has probability at least \(3/(4(g+1))\).
The entire path to \(j\) stays in the enlarged range of (7), costing \(o(g)\) in log probability.
This yields \(g(L(r)-p\log r)=2gH(p)\) as the main term.
At the two fixed endpoint tilts the absolute coefficient estimate costs only \(O_{\epsilon,M}(m_q)\) in the logarithm beyond the bound from \(B^0\).
Every negative coefficient lies in these tails eventually for each fixed \(\epsilon\).
Taking the upper limit first and then sending \(\epsilon\) to zero gives the subexponential bound on total unscaled negative mass uniformly over \(q\le 2Q\).

For \(I=[a,g-a]\cap\mathbb Z\), the two binomials for \(L_i\) have nonnegative lower indices and integer values even at negative upper arguments.
In the endpoint estimate for (10), either numerator binomial is at most \(\binom ga\), leaving the other bounded by its row sum.
Reflection treats the opposite tail.
The entropy chord bounds the extra factor \(2^{\min(i,g-i)}\) by \(e^{gH(i/g)/2}\).
Only negative coefficients move, so the relative change on \(I\) is at most \(\exp(-gH(\delta/2)/2+o(g))\).
All corrected counts are integers, strictly positive on \(I\) and nonnegative elsewhere.
Interpolation at the \(k+1\) nodes preserves the constant moment and every moment through degree \(k\).
The expansion of \(D_j\) uses only \(\binom ju\) with \(u\le\ell\) in degree \(\ell\), so these moments give the required congruence with the unchanged common denominator \(4^g\).

### The common law and the two errors

The 14,934 bytes of C345 v961 through its last mathematical line with a terminating LF match the SHA-256 recorded by both R2167 and R2168.
I relied on their independent coverage of the selected integral comparison at a fixed positive fraction.
Indeed if \(j(C)\ge\xi d\) along exceptions for any fixed \(\xi>0\), the integral pair \(F,C\) has constant terms one, degree bound \(d\), auxiliary pair \(1,1\) of height zero and agreement order \(j(C)\).
Its total input measure is at most \(Q\mu\), eventually strictly below the threshold for that \(\xi\).
The finite binomial quotient cannot have the surviving exterior zero of \(F/C\).
This gives \(j(C)=o(d)\) uniformly over all \(C\) and \(q\le Q\) without varying \(\xi\) in the theorem.

For an exact probability law the coefficient of order \(2j\) in the product at \(z,-z\) isolates \((-1)^j\mathbb E c_j^2\) after the earlier coefficients have become deterministic.
Each other product has one such coefficient and one with known mean since \(2j\le 2h\le k\).
The prescribed mean of \(c_j\) makes its variance zero, forcing every positive atom to agree through \(h\), where \(h/d\to(1-\delta)/4>0\).
The implication from a vanishing square average to pointwise agreement requires positivity.

For signed weights, the sine identity gives orthonormality under the stated probability measure \(\nu\).
In degree \(j=n-2\ell\) the absolute coefficient of \(U_n\) is \(2^j\binom{n-\ell}{j}\), proving (12) also for complex \(V\).
At the first difference integrality gives magnitude at least \(r^j\) after substituting \(\mathrm i rt\).
For each fixed \(0<r<1\) the loss in log norm is bounded by \(\log(d+1)+j\log(2/r)+dH(j/d)=o(d)\) uniformly.

With negative mass at most \(b=e^{-cd}\) the total variation is at most \(1+2b\).
The doubled power has measure \(2q\mu\le 2Q\mu\), and the uncontrolled tails start at \(k+1\) and \(2h+2\ge k+1\) in \(z\).
The coefficient bounds and the geometric sum thus give (14) independently of the size of the support.
On the imaginary axis the products become squared moduli, and mass one gives the cross term \(-2\operatorname{Re}(\overline F R_1)\).
Passing to positive parts adds at most \(b(1+e^{2M})^2(1+r)^{2d}\).
With \(\rho=(1-\delta)/4\), both \(2\log(1+r)<c/2\) and \(\rho\log(1/r)>c+2\log 2\) hold for a sufficiently small fixed \(r\).
Since \(k\ge\rho d\) eventually, the tails contribute \(O_M(e^{-cd})\) even after multiplication by \(F\) in the cross term.
The prescribed coefficient errors cost \(O_{M,r}(b(1+r)^d)\), so the whole positive square average is \(O_{M,r}(e^{-cd/2})\).
Integration contradicts the uniform squared norm lower bound \(e^{-o(d)}\) since the positive parts have mass at least one.
This excludes simultaneous weak upper bounds by \(b\), giving the strict inequality in (2).
Failure of a common threshold for (1) and (2) would give exceptions with \(d\ge n\) and \(Q\mu\le1/n\), covered by the same sequential estimates.

### The two examples

For the three values the moments of orders zero through two are \(1,u_i,u_i^2\), so the trace means before and after squaring are \(t_i,t_i^2-2\).
The three factor types determine the multiplicities uniquely.
Grouping the complex product weights at fixed multiplicities makes \(8^g w_C\) a symmetric integral polynomial in the traces, yielding real signed weights and both full identities in (15).
Reality permits multiplication by the transform at the opposite angle using the same trace list even when individual traces are complex.
This gives (16), and the bounded radial sum changes \(\sum A_i\) by \(O_M(1)\).
The fourth cosine moment gives mean \(1/8+o(1)\), also on the equally spaced torsion grid.
For \(\theta=tg^{-1/4}\) the summed logarithmic remainder is \(O_{M,t}(g^{-1})\), giving (17) uniformly for \(q\mu\le2M\).
The negative mass of ordered products is \(2\varepsilon(1+\varepsilon)\).
The test \(2(1-\cos y)^2\) is bounded by eight and its weighted sum tends to \(3-4(9/10)+(9/10)^{16}<-41/100\) at the chosen \(t\).
At \(\varepsilon\le1/40\) the sum is at least \(-41/100\).
The strict lower bound therefore concerns these collected weights, and the torsion polynomial itself admits a positive point mass.

For \(g=3^b\ge9\), the primitive multiple has leading coefficient \(g^3\), adjacent coefficients \(-2\) at \(g\pm1\) and odd middle coefficient \(-2g^3-g\).
Modulo two its roots have exact order \(3g\).
The valuation \(v_3(4^s-1)=1+v_3(s)\) gives a single orbit of length \(2g\) under squaring, proving irreducibility with degree preserved on reduction.
The sum of absolute coefficient differences from \((1-z^g)^2\) is \(\epsilon+2\lambda\), and \(\epsilon>2\lambda\) excludes circle roots.
Reciprocity gives exactly \(g\) exterior roots.
Equality in the endpoint bound requires \(z+z^{-1}\) positive real with maximal modulus for that radius, forcing \(z>0\).
The strictly increasing function \(\cosh(gs)-\lambda\cosh s\) crosses \(1+\epsilon/2\) once on \(s>0\), giving the unique largest root.
Transitivity would send any distinct conjugates with torsion quotient to two roots of that maximal modulus.
Thus every positive power retains degree \(2g\).
The crossing gives \((gs_0)^2\le(\epsilon+2\lambda)/(1-\lambda)\) and \(0<m(R_g)\le gs_0=O(1/g)\).
The reduced denominator at \(g-1\) is \(g^3\), so the primitive input pays exactly \(3\log g\) more.
Agreement with \(1+z^{2g}\) modulo \(z^{g-1}\) persists in the products at \(z,-z\), sufficient for both intervals at \(q=1\) since \(2h\le k\le g-2\).

### Source evidence and scope

I found no unresolved source issue at the cited interfaces.
I used the recorded Den09 convention, the Smy71 threshold through C933 v35 and the symmetric polynomial theorem of Mil22 over the integers at the recorded statement depth.
I checked the Enc26 approximation formula, the Nat26 interpolation formulas and the RV08 transform convention against the local source notes.
The candidate supplies the approximation, interpolation and signed transform arguments directly.
I checked the generating function and disk in the retained Nat26 HTML at (18.12.10).
I did not re-audit the original source proofs or the full earlier chain behind C345 v961.
The comparisons with C923 and C984 concern the stated subset and norm conventions only.
The positive laws in (1) may vary with the power and furnish no individual orbit representation or common approximate law with all three required bounds.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0993_v1.md#origin) | I checked the scope of the comparison of individual averages with a common law. |
| [Finding](#finding) | [C993 v1](../../claims/Yin_C_G0993_v1.md#statement) | I checked the hypotheses, both coefficient intervals, the uniform quantifiers and both examples. |
| [Finding](#finding) | [Powered roots](../../claims/Yin_C_G0993_v1.md#angles) | I checked the integral polynomial, radial sum and uniform angular limit in (3) and (4). |
| [Finding](#finding) | [Two traces](../../claims/Yin_C_G0993_v1.md#weights) | I checked integrality, the signed identity and the variation bound in (5). |
| [Finding](#finding) | [Adjacent sizes](../../claims/Yin_C_G0993_v1.md#count) | I checked positivity, removal and repeated replacements in (7) and (8), allowing endpoint phases. |
| [Finding](#finding) | [Interior and tails](../../claims/Yin_C_G0993_v1.md#entropy) | I checked the uniform tilt, transfer to the prescribed index and the two limits giving (6). |
| [Finding](#finding) | [Redistribution](../../claims/Yin_C_G0993_v1.md#interpolation) | I checked integer evaluation, the entropy margin and the exact sum and coefficient congruence in (1). |
| [Finding](#finding) | [First difference](../../claims/Yin_C_G0993_v1.md#agreement) | I checked the uniform quantifier in (11) and the zero variance induction for a probability law. |
| [Finding](#finding) | [Coefficient extraction](../../claims/Yin_C_G0993_v1.md#coefficient) | I checked the basis, normalization, coefficient bound and integral lower bound in (12) and (13). |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_G0993_v1.md#errors) | I checked the exponents in (14), the cost of discarding negative weights and the contradiction proving (2). |
| [Finding](#finding) | [Three traces](../../claims/Yin_C_G0993_v1.md#three) | I checked aggregation, both full identities, the complex product limit and the strict mass bound including the torsion grid. |
| [Finding](#finding) | [One denominator prime](../../claims/Yin_C_G0993_v1.md#example) | I checked irreducibility, every power degree, the two measures and the common point mass at power one. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0993_v1.md#limits) | I checked what the identities say about subset sums and the missing common law. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited provenance of the assignment. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the normalization and unrestricted scope for comparison only. |
| [Finding](#finding) | [C923 v1](../../claims/Yin_C_G0923_v1.md#exterior) | I checked the signed sum over all labelled subsets with repeated product values. |
| [Finding](#finding) | [C984 v5](../../claims/Yin_C_G0984_v5.md#statement) | I checked the stated single prime and Laurent monomial comparison only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum in (9), unit and reciprocity conditions and norm descent at every exponent. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the recorded strict threshold on printed page 169 for the record specialization. |
| [Finding](#finding) | [C933 v8](../../claims/Yin_C_G0933_v8.md#powers) | I checked distinct powered conjugates, total measure and the integral trace expansion. |
| [Finding](#finding) | [C345 v108](../../claims/Yin_C_G0345_v108.md#phases) | I checked the discriminant estimate (3) for the integral minimal polynomial at each power. |
| [Finding](#finding) | [C948 v6](../../claims/Yin_C_G0948_v6.md#traces) | I checked the endpoint identity for a powered root and for the rational family. |
| [Finding](#finding) | [C345 v961 comparison](../../claims/Yin_C_G0345_v961.md#statement) | I checked the assumptions and cancellation in (2) at a fixed fraction with both auxiliaries equal to one. |
| [Finding](#finding) | [C345 v961 integral pairs](../../claims/Yin_C_G0345_v961.md#integer) | I checked the integral specialization, strict threshold and finite support conclusion. |
| [Finding](#finding) | [C345 v961 decision](../../claims/Yin_C_G0345_v961.md#decision-quotient-height-from-taylor-agreement) | I checked the exact selected integral conclusion and both reviews supporting it. |
| [Finding](#finding) | [R2167 v1](Yin_R_G2167_v1.md#finding) | I checked the working digest, fixed fraction, order of agreement and arithmetic conclusion against the bindings. |
| [Finding](#finding) | [R2168 v1](Yin_R_G2168_v1.md#finding) | I checked the matching digest, uniformity at a fixed fraction and integral threshold against the bindings. |
| [Finding](#finding) | [C345 v142](../../claims/Yin_C_G0345_v142.md#family) | I checked the order of two modulo powers of three and the use of a unique largest conjugate. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded convention from Section 1 of the first arXiv version for natural logarithms and the leading coefficient. |
| [Finding](#finding) | [Enc26](../literature/Enc26/readme.md#uniform) | I checked the recorded Bernstein approximation on the closed interval in revision 56911. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#symmetric) | I checked the recorded ring and conclusion of Theorem 5.36 on page 100 of the Kea Books edition. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked the recorded distinct node formulas (3.3.1) and (3.3.2) for evaluation outside the nodes. |
| [Finding](#finding) | [Nat26 generating function](../../literature/pdf/Nat26/section-18-12-20261103.html#E10) | I checked the retained HTML formula (18.12.10) and the disk of convergence in DLMF 1.2.8. |
| [Finding](#finding) | [RV08](../literature/RV08/readme.md#edition) | I checked the recorded sign convention in Section 4.2, Lemma 4.2 of the second arXiv version. |
