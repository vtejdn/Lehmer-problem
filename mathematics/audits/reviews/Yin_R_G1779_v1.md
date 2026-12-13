---
author: Yin
---

# Independent whole-proof review of the positive irreducible family in C0855 v14

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of the full [v14 statement](../../claims/Yin_C_G0855_v14.md#statement) with its proof through the final comparison.**
I found no mathematical gap or unresolved necessary input.
The estimates hold along the stated powers of two, and the field assertion holds for every root and every positive integer exponent.
This finding makes no adoption or Task decision.

At 2026-12-13T14:13 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I had no role in proof development or repair and received the fixed candidate and review instructions without proposer discussion, defense or a prior verdict.
I reviewed lines 1–121 of `mathematics/claims/Yin_C_G0855_v14.md`, 6,992 bytes, SHA-256 `2DB9357B92EE1646C6A5B51D0CBDE3E0804653A71D77627E92F4020F2F272B05`.
The digest identifies the working input separately from the supplied integration base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I checked the mathematical premises and formed my findings before comparing the relevant passages and bindings of [R1582](Yin_R_G1582_v1.md#finding), [R1707](Yin_R_G1707_v1.md#finding), [R1775](Yin_R_G1775_v1.md#finding) and [R1583](Yin_R_G1583_v1.md#finding).
Those comparisons concern the trace recurrence, power fibers, radial normalization and square-root convention respectively.
No prior verdict supplies a proof step here.

### The family, positivity and translation

Since \(D_j^*=z^{1-j}D_j\), multiplying the two summands by \(-z^n\) gives exactly (21), including the minus sign and the exponent \(n-2\).
The second term occupies degrees \(n-2\) through \(n+2\), strictly inside \([0,2n]\).
The first has both end coefficients one, and symmetry of the integral Laurent coefficients about zero gives reciprocity about degree \(n\).
In particular \([z^{\pm n}]Q_n=-1\).
On the circle the star is conjugation, the first weight lies in \([2,6]\), and a common zero would be both an \(n\)-th and a third root of unity other than one.
This is impossible for \(n=2^k\), and \(D_j(1)=j\).
Strict positivity thus excludes all circle roots.
For \(x=z+z^{-1}\), the paired powers \(S_j=z^j+z^{-j}\) satisfy \(S_0=2,\ S_1=x,\ S_{j+1}=xS_j-S_{j-1}\).
The constant Laurent coefficient is kept separately.
This proves the integral trace representation and both directions of the positivity equivalence since \(x\) ranges over all of \([-2,2]\).
Only this identity from C0917 v58 is used.

In \(\mathbb F_2[z]\), cancellation of \(1+z\) in \((1+z)D_n=1+z^n=(1+z)^n\) gives the asserted power.
The first weight in the ordinary polynomial reduces to \((1+z)^2\) and the other term vanishes.
Thus \(P_n(1+z)\) is monic with reduction \(z^{2n}\), and its constant is \(-2n^2-6\cdot9\equiv2\bmod4\).
Monic Eisenstein at two applies, and the inverse translation preserves irreducibility over \(\mathbb Q\).
In a Laurent factorization one can shift each factor to lowest exponent zero.
Since \(P_n(0)=1\), this would give an ordinary factorization of \(P_n\) up to sign, so \(Q_n\) is irreducible in \(\mathbb Q[z,z^{-1}]\) as well.

### Separation, convergence and transfer to powers

On \(|z|=1/2\) the quadratic has modulus at least \(2-1-1/4=3/4\).
The geometric sum gives \(|D_n|\ge(1-2^{-n})/(3/2)\), while \(|D_3|\le7/4\).
At \(n=8\) the two comparison bounds are \(21675/65536\) and \(147/512\), with positive difference \(2859/65536\).
The lower bound increases and the upper bound decreases with \(n\).
Both polynomials are entire, the \(D_n\) zeros lie on the unit circle, and only \(a=2-\sqrt3\) of the two simple quadratic roots lies inside the comparison disk.
Rouché counts one zero with multiplicity and strict dominance excludes boundary zeros.
The signs at zero and at \(a\) put that zero \(s_n\) in \((0,a)\).
Reciprocity therefore gives the sole root of modulus above two, \(s_n^{-1}>a^{-1}=2+\sqrt3\).
Uniqueness of the largest modulus does not require uniqueness among all exterior roots.

On every \(|z|\le r<1\), \(D_n-(1-z)^{-1}=-z^n/(1-z)\) tends uniformly to zero and the perturbation is bounded by \(6r^{n-2}(1+r+r^2)^2\).
The limit is holomorphic there and bounded away from zero on each sufficiently small circle about \(a\) and each fixed circle \(1/2<r<1\) about zero.
On the former take the entire closed disk inside \(|z|<1/2\).
Rouché then gives \(s_n\to a\) and hence \(s_n^{-1}\to a^{-1}\).
On the latter it leaves just \(s_n\) inside eventually, with no boundary root.
Every root other than the distinguished pair then has modulus in \((r,1/r)\), proving uniformity as \(r\uparrow1\).
In the unnormalized sum of squared positive log radii from v10, the largest root alone gives \(2nE_2(P_n)\ge 2n\log^2(2+\sqrt3)\to\infty\).

For any two roots the identification of their simple fields via \(\mathbb Q[z]/(P_n)\) fixes the coefficients of \(P_n\).
It extends to an automorphism of the splitting field, which is generated by the roots over either simple field.
The \(2n\) roots are distinct in characteristic zero.
For each fixed integer \(j\ge1\) the automorphism carries the fiber over one \(j\)-th power bijectively to the fiber over the other.
If \(\beta^j=(s_n^{-1})^j\) then \(|\beta|=s_n^{-1}\), hence that fiber is a singleton.
All \(2n\) images are therefore distinct conjugates of any chosen \(\alpha^j\).
Its degree is at least \(2n\) and at most \(2n\) by \(\mathbb Q(\alpha^j)\subseteq\mathbb Q(\alpha)\), so the fields coincide.
This checks the argument of C0917 v118 under the weaker separation available here without importing its perturbation or root signature.

### Total measure and reciprocal mean

Counting pairs with equal indices and with difference one gives \(n\) and \(n-1\).
Thus the central coefficient is \(4n-2(n-1)+6\cdot3=2n+20\).
On the circle \(|P_n|=Q_n\), so \(m(P_n)=\int\log Q_n\,d\nu\) with probability arclength and natural logarithms.
The lower comparison \(Q_n\ge6|D_3|^2\) gives \(m(P_n)\ge\log6+2m(D_3)=\log6\).
The upper comparison follows from \((1-z)D_j=1-z^j\) and \(6\cdot4+6\cdot4=48\), giving \(m(P_n)+2m(1-z)\le\log48\).
Both auxiliary logarithmic measures vanish by the linear-factor Jensen identity, including the unit roots.
The singularities at one and at the two primitive cube roots are integrable logarithms, and \(Q_n\) itself has a positive minimum for each fixed \(n\).
No uniform integrability of \(1/Q_n\) is presumed.

Write \(J=\lfloor n/24\rfloor\) and \(I_j\) for the stated intervals in turns, so \(d\nu=dx\).
For \(1\le j\le J\) each radius is at most \(1/(240n)\), strictly less than half the spacing.
The center differs from \(1/3\) by \((j-\{n/3\})/n\), so throughout \(I_j\) the distance is at most \(2j/n\le1/12\).
Thus \(I_j\subset[1/4,5/12]\) and \(|1-z|^2\ge2\).
The chord bound at \(nx_j\in\mathbb Z\) and at \(3\xi=1\) gives
\[
 |1-z^n|\le(\pi/5)j/n,\qquad |1-z^3|\le12\pi j/n,\qquad
 Q_n\le C(j/n)^2,\quad C=3\pi^2(1/25+144).
\]
The length \(j/(5n^2)\) gives \(\int_{I_j}Q_n^{-1}\,dx\ge1/(5Cj)\).
For \(J\ge1\) the first interval bounds the minimum by \(C/n^2\), and summation gives at least \(\log(J+1)/(5C)\), hence the asserted logarithmic growth.
The interval list is empty for \(n=8,16\), which does not affect either asymptotic estimate.
Indeed for every allowed \(n\) the point \(x=(\lfloor n/3\rfloor+1)/n\) is in \([1/3,1/2]\), with \(z^n=1\) and \(|1-z^3|\le6\pi/n\).
Since \(|1-z|^2\ge3\) there, \(\min Q_n\le72\pi^2/n^2\).
The two finite reciprocal means are positive and can be absorbed in the implied constant.
Finally \(|D_3|^2/Q_n\le1/6\) pointwise, which proves the weighted estimate despite divergence of the unweighted means.

### Coefficients and certificates

The initial coefficients of \(D_n^2\) are \(1,2,3\), and \(n-2>2\).
Multiplying gives \(1,2-4,3-8+1\), hence \(2b_1=-2\) and \(2b_2=-4-b_1^2=-5\) for the unique formal root with \(b_0=1\).
This matches C0345 v917 with \(h=n,\ q_h=-1\) and proves first failure at two without any Gaussian estimate.
At \(-1\), even \(n\) gives \(D_n=0,\ D_3=1\), so \(Q_n=6\) and \(P_n=-6\).
Evaluation sends any integral Laurent polynomial and its star to the same integer there, regardless of width.
Squares modulo three are zero or one, so two squares summing to \(12\) would both vanish modulo three and force \(9\mid12\).
This uses only the endpoint test of L0133 v11.
The identity
\[
 Q_n=2|D_n|^2+|(1-z)D_n|^2+6|D_3|^2
\]
gives integral Hermitian squares by repetition, also for the double.
At \(n=8\) the formulas give \(36,-182,-6\) in the order stated.
As a finite cross-check I also expanded the Laurent products by index differences and the translate by binomial coefficients in exact integer arithmetic for \(n=8,16,32,64\).
The endpoints, initial coefficients, symmetry, central coefficient and translated divisibilities agreed in all four cases.

### Source completeness and scope

I checked the relevant source units and rendered original passages and accept the following established inputs at statement and applicability depth.
I did not re-audit the underlying general proofs.
Con26d, Theorem 4.1, pp. 3–4, is the monic criterion used above.
Sha23, Corollary 7.44, pp. 83–84, uses strict boundary comparison, with the multiplicity convention of Theorem 7.43, p. 81.
Den09, arXiv:0905.0604v1, §1, p. 1, supplies the Haar integral and integrability convention.
For the explicit Jensen identity recorded in Den09-U001 I checked [Smy08, p. 322](../../literature/pdf/Smy08.pdf#page=1), (1)–(2) and the following display.
No degree-normalized height is used.
For the Galois step I checked Hungerford, *Algebra*, retained Hun74, [Theorem V.1.6, p. 234](../../literature/pdf/Hun74.pdf#page=260), [Theorem V.3.8, pp. 260–261](../../literature/pdf/Hun74.pdf#page=286) and the explicit transitivity argument in the [proof of V.3.11, p. 263](../../literature/pdf/Hun74.pdf#page=289).
These locators substantiate the classical inputs invoked in v14.
I found no outstanding source issue affecting this proof.

The Dirichlet example in L0133 v17 supplies provenance only.
The new family satisfies the polynomial hypotheses of v10, but \(m(P_n)\ge\log6\) excludes its shrinking-measure limit.
The family establishes neither a uniform positive gap for all integer polynomials nor arbitrarily small positive measures.
This review covers neither later versions nor completion of [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) or its [adopted common contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v14 statement](../../claims/Yin_C_G0855_v14.md#statement) | Entire family, hypotheses, (21)–(22), roots, fields and both certificate conclusions. |
| [Finding](#finding) | [v14 positivity and irreducibility](../../claims/Yin_C_G0855_v14.md#integrality) | Centering, symmetry, trace, strict positivity, translation and Eisenstein. |
| [Finding](#finding) | [v14 roots](../../claims/Yin_C_G0855_v14.md#root) | Strict constants, all disk counts, both limits, radial contribution and every positive integer power. |
| [Finding](#finding) | [v14 means](../../claims/Yin_C_G0855_v14.md#means) | Coefficient, both logarithmic bounds, singularities, intervals, minimum and reciprocal integral. |
| [Finding](#finding) | [v14 certificates](../../claims/Yin_C_G0855_v14.md#certificates) | First failure, unrestricted widths, example, further squares, weighted mean and scope through line 121. |
| [Finding](#finding) | [C0855 v10](../../claims/Yin_C_G0855_v10.md#statement) | Polynomial domain, total squared positive log radii and shrinking regime only. |
| [Finding](#finding) | [C0917 v58](../../claims/Yin_C_G0917_v58.md#units) | Integral symmetric Laurent recurrence and trace range only. |
| [Finding](#finding) | [C0917 v118](../../claims/Yin_C_G0917_v118.md#perturbation) | Power fibers and degree argument with a unique largest modulus. |
| [Finding](#finding) | [C0345 v917 convention](../../claims/Yin_C_G0345_v917.md#statement) | Signed centering and constant-one branch only. |
| [Finding](#finding) | [C0345 v917 recurrence](../../claims/Yin_C_G0345_v917.md#root) | Initial formal coefficient recursion only. |
| [Finding](#finding) | [L0133 v11](../../ledger/Yin_L_G0133_v11.md#endpoint-two-square-obstruction) | Endpoint evaluation for integral Laurent squares only. |
| [Finding](#finding) | [L0133 v17](../../ledger/Yin_L_G0133_v17.md#positive-dirichlet-bounded-measure-control) | Construction comparison only. |
| [Finding](#finding) | [Con26d-U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion at two. |
| [Finding](#finding) | [Sha23-U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparison with multiplicities. |
| [Finding](#finding) | [Den09-U001](../literature/Den09/Yin_U001.md#mahler-measure) | Probability measure, natural logs, integrability and monomial invariance. |
| [Finding](#finding) | [Smy08-U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | One-variable Jensen identity including unit roots. |
| [Finding](#finding) | [Hun74 simple fields](../../literature/pdf/Hun74.pdf#page=260) | V.1.6, quotient and degree. |
| [Finding](#finding) | [Hun74 extension](../../literature/pdf/Hun74.pdf#page=286) | V.3.8, extension of the root-field identification to the splitting field. |
| [Finding](#finding) | [Hun74 transitivity](../../literature/pdf/Hun74.pdf#page=289) | V.3.11 proof, conjugating any two roots of a separable irreducible factor. |
