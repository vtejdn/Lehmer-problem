---
author: Yin
---

# Independent review of the sparse coefficient change estimate in C941 v1

## Finding

At 2026-12-27T18:10 UTC I found no mathematical gap in (1) through (4) of [C941 v1](../../claims/Yin_C_G0941_v1.md#statement) under the stated hypotheses.
The bound in (1) is uniform in both degrees and the positive content of the difference.
The conclusions for strict records hold on the stated hypothetical shrinking sequences.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I checked the complete working file `mathematics/claims/Yin_C_G0941_v1.md` at SHA-256 `5936C4AE93FF88BAAC524CF8A659155980F41D503BAB98C6F4E052BDE9A5F6F4`.
I first read the candidate and the relevant mathematical arguments of its cited inputs with assessment histories and selectors withheld.
I formed my findings before consulting the applicable input decisions, earlier findings and source inspections.
I used no development dialogue or author defense.
This review covers the intermediate proof and its input interfaces and makes no Task determination.

### The circle estimate

Since \(P\) is nonconstant, \(D\ge1\), and \(Q=P+cC\) has degree at most \(D\) even if leading terms cancel.
For each nonzero \(T\) of degree at most \(D\), the two sums in [C345 v901](../../claims/Yin_C_G0345_v901.md#boundary) give
\[
  2zT'/T=\deg T-U_o+\overline{U_i}
\]
off the boundary poles.
A circle root belongs to \(U_o\), and a zero root contributes one to \(U_i\).
Each \(1+U/D\) has real part at least one in the disk and on the regular boundary, with no interior pole.
The root formula applied to numerator and denominator gives mean logarithm \(\log(1+U(0)/D)\le\log2\), including boundary singularities.
Since \(|1+U/D|\ge\max(1,|U|/D)\), the triangle inequality gives the cost \(\log(3/2)+2\log2=\log6\) for the normalized first derivative.

For nonconstant \(T\), the leading term survives every iteration of \(L\).
Off the finite set of zeros of the iterates, each ratio through order \(r\) is a partial product of the same \(r\) successive ratios.
The product of their maxima with one bounds all partial products simultaneously.
This proves (5) with \(r\) costs, using the factorization of [C345 v902](../../claims/Yin_C_G0345_v902.md#derivatives) with \(k=r+1\).
The explicit constant comes from v901.
Constants have \(M_T=1\), including a constant \(Q\) or \(C\).

Substitution of \(Q=P+cC\) gives the three identities for \(W_j\), with the factor \(1/c\le1\) on the pair \(P,Q\).
After omitting a polynomial of largest modulus, each of the two terms for index \(j\) costs at most the product of the remaining moduli times \(M_PM_QM_C\).
This gives \(2r\) after summation.
Writing \(B=\max(|P|,|Q|,|C|)\), we have \(\log^+|P|\le\log B+\log^-|C|\) since \(B\ge |P|\) and \(B\ge |C|\).
Integration gives (6) with the term \(-m(W)\) and with \(m(C)+\int\log^-|C|\,d\nu=H(C)\).
All discarded circle zeros form a finite set and the logarithmic singularities are integrable.

### Extreme terms and gaps

For \(n\le D/2\), either \(D=a_s\) and \(a_1\ge D/2\), or \(D=d_P\) and the two nonnegative distances \(a_1,d_P-a_s\) sum to at least \(D/2\).
At each of \(a_1\) and \(d_P+a_s\) there is only one possible pair of exponents.
Their multipliers in \(W_1\) are \(a_1/D\) and \((a_s-d_P)/D\).
Integrality and \(P(0)=1\) give modulus at least \(1/4\) at one end, even if the other coefficient vanishes.
At the upper end the nonzero term is leading, and at the lower end removal of the initial power and reversal give the same root bound.
This proves \(m(W_1)\ge-\log4\) also at \(n=D/2\), for a monomial and for a constant change.

For \(n>D/2\) the \(n\) roots of \(T=z^{-a_1}C\) are nonzero.
A multiplicity at least \(s\) would annihilate all \(s\) Euler evaluations of orders zero through \(s-1\).
Invertibility of the Vandermonde matrix on the distinct exponents would force every nonzero entry \(c_h\alpha^{a_h}\) to vanish.
Thus the multiplicity is at most \(s-1\).
The first prefix never vanishes there, and rational coefficients and the tie rule fix the choice on an entire conjugacy class.

If \(i\) is the first index with \(g_i\ge x\), each root counted by \(N(x)\) is a zero of \(C_i\), and \(a_i-a_1\le(i-1)Dx\) since all earlier gaps are smaller.
This gives no such roots for \(i=1\) and otherwise costs at most \((s-1)(i-1)Dx\) with multiplicity.
If there is no such gap, summing all gaps bounds \(n\) by \((s-1)Dx\).
Integrating \(\min(n,s^2De^{-t})\) from zero to infinity gives \(n\log(s^2D/n)+n\), proving (7).
For the displayed even \(N\) example, the middle prefix \(1+z\) vanishes at the double root \(-1\), and the first gap remains available.

### Interpolation, resultants and phases

A block crossing the cut has endpoint distance at least \(g_i\) even when nodes on either side are very close together.
The endpoint weights in the recursion select the correct shorter block, and their sum at every shared node is one.
On a crossing block the two linear factors have coefficient length at most two each, so each increase of the degree bound by one costs at most \(4/g_i\) in length.
The constant blocks, including the zero block, satisfy the initial bounds.
Since \(L\) acts by \(a_h/D\) on each monomial, \(p_i(L)C=C_i\).
At \(\alpha\) the constant coefficient of \(p_i\) multiplies zero, and coprimality gives \(P(\alpha)\ne0\).
Thus the positive maximum of the \(|W_j(\alpha)|\) controls the chosen prefix product with total logarithmic loss at most \(nE_s\).

Removing the initial monomial preserves primitivity and leading coefficient.
For \(B_\lambda=P C_{i_\lambda}\), the nonzero integer Sylvester determinant has modulus
\[
  A_\lambda^{\deg B_\lambda}
  \prod_{F_\lambda(\alpha)=0}|B_\lambda(\alpha)|.
\]
As \(A_\lambda\ge1\) and \(\deg B_\lambda\le2D\), the product is at least \(A_\lambda^{-2D}\).
Taking the \(e_\lambda\)-th power counts every occurrence and gives the combined denominator \(A^{2D}\).
This proves (9) for nonmonic and repeated factors without requiring a single prefix to work on all classes.

For each root separately fix one maximizing coordinate and condition on all other phases.
The conditional logarithmic mean is \(\log\max(|u|,|v|)\) for \(v\ne0\), including the integrable circle zero at equality.
For \(v=0\) the logarithm is \(\log|u|\).
The positive part is bounded by \(\log^+(\sum_j |W_j(\alpha)|)\), so the lower bound \(\log|u|\) on the conditional mean bounds the integral of the negative part uniformly in the remaining phases.
Summing the expectations of the finite list, with repetitions, gives a single choice attaining at least the lower bound on the sum of logarithms.
This proves (10) and excludes every common root of \(T,W\).

The resultant with this complex \(W\) needs only the product formula.
With \(d_W\) its actual degree, reversal costs the residual factor \(A^{2D-d_W}\), and bounding \(T\) at the \(d_W\) roots of \(W\) costs \(\ell(C)^{d_W}\) times their radial factors.
Together with \(|w|^n\) the radial factors give \(\exp(nm(W))\).
This proves (11) under any leading cancellation.
The empty product also gives the formula for a nonzero constant.
Here \(W_j(0)=0\) for every \(j\), so any nonzero combination has positive degree.

### The numerical bound

In the long span case \(2D/n<4\), and \(E_s\le4s\log(2s)\) follows from \(1+\log2\le2\log(2s)\) for \(s\ge2\).
In the short span case \(\log4\le4s\log(2s)\) for every \(s\ge1\).
Since \(\ell(C)\ge1\), either bound gives \(-m(W)\le4s\log(2s)+4\log\ell(C)\).
Also \(r\le s\), so \(\log(2r)\le s\log(2s)\), and \(6^3=216<256=2^8\) gives \(3r\log6\le8s\log(2s)\) even at \(s=1\).
Using \(H(C)\le\log\ell(C)\) in (6) gives \(4+1+8=13\) and \(4+1=5\) in (1).

### Strict records and all substitutions

The minimum through degree \(d\) allows same-degree competitors, and strict decrease rules out any lower-degree positive competitor of measure at most \(\mu\).
Removal of a zero root and factorization over the integers therefore give a nonzero constant term and irreducibility.
The root product gives \(|R(0)|\le e^\mu<2\) eventually.
Smyth's strict multiplicative threshold applies to a root of this monic irreducible polynomial since \(e^\mu\) tends to one and positive measure excludes the roots \(1,-1\).
Reciprocity gives \(R(0)=1\) and inverse pairing gives even degree.

For \(K=\mathbb Q(\alpha)\) and \(L_0=\mathbb Q(\alpha^j)\) with \(j\ge1\), the extensions of any embedding of \(L_0\) give the same modulus on \(\alpha\).
Thus the unit \(\gamma=N_{K/L_0}(\alpha)\) satisfies \(\mu=[L_0:\mathbb Q(\gamma)]m(\gamma)\).
A proper \(L_0\) contradicts strict decrease, even if \(m(\gamma)=\mu\).
This verifies the all-power degree assumption and excludes torsion quotients of distinct conjugates.

For [C933 v183, (18)](../../claims/Yin_C_G0933_v183.md#separation) the span parameter is one, \(F=1\) has span zero and \(J(1)=1\).
The lower bound concerns \(R\) itself.
With \(k\sim(2/\mu)^{1/3}\) even, the supporting estimate in v181 gives \(G=\gamma_{2d}\ge k/1024\) eventually.
At \(t=200d\), v180 gives \(\sigma\le A/40\), \(G\le A+\sigma\) and density bound \(804\) in its notation.
Thus the unsmoothed gain \(A-\sigma/2-\mu\) exceeds a fixed positive multiple of \(k\) eventually.
The smoothing error in v183 is \(O(d/m)\) for this input and can be made smaller than half that gain with \(m=\lceil C d/k\rceil\) for a sufficiently large absolute \(C\).
The upper bound \(C_1\int\log^-|R|\,d\nu\) for the left side of (17) gives (18) and hence (12), since \(H(R)-\mu=\int\log^-|R|\,d\nu\).

If \(\alpha=\xi y^j\) in the unit group with \(\xi\) torsion and \(j>1\), summing over embeddings gives \(\mu=j[K:\mathbb Q(y)]m(y)\).
This contradicts minimality even when \(\mathbb Q(y)=K\), proving primitivity modulo torsion.
For \(\beta^a=\alpha\), put \(E=\mathbb Q(\beta)\), which contains \(K\), and \(e=[E:K]\).
Both \(\beta\) and its inverse are integral.
The norm equation in the free unit group is \(a[N_{E/K}\beta]=e[\alpha]\).
A basis coordinate taking \([\alpha]\) to one gives \(a\mid e\), and \(X^a-\alpha\) gives \(e\le a\).
This verifies the untwisted specialization for every \(a\ge1\), so the annihilator \(R(X^a)\) of degree \(ad\) is irreducible.
Monicity makes integer nondivisibility sufficient for coprimality over \(\mathbb Q\).

Haar invariance gives \(H(P)-m(P)=H(R)-\mu\) independently of \(a\).
Subtracting \(m(P)\) in (1) now proves (2) simultaneously for all the stated \(a,Q\).
After absorbing any fixed ceiling on \(m(Q)\) into half the lower bound, dividing by 13 suffices for (3).
The polynomial \(P+uz^b\) is nonzero and a nonmultiple of \(P\), since \(P\) is nonconstant and \(P(0)=1\).
The primitive change is \(\pm z^b\), so absorbing \(13\log2\) gives (4) uniformly, including \(b=0\), cancellation of the constant or leading term, and arbitrary nonzero integer \(u\).

### Scope and source evidence

The comparison with C345 v900 concerns bounded span and bounded count of nonzero roots off the circle, with arbitrary coefficient heights.
Its analytic inequality (3) also requires sufficiently many circle roots in terms of that bound.
For instance \(A=1+Mz,\ B=-M,\ k=1\) gives \(A+z^kB=1\) and an integral of the log maximum at least \(\log M\) for integers \(M>1\).
Thus the threshold matters when interpreting the earlier lower estimate.
C917 v240 counts occupied Taylor positions before a cutoff.
Neither comparison enters (1).
The new bound concerns the whole polynomial \(Q\), requires coprimality for the nonvanishing step and leaves changes of large support or primitive length open.

I checked the cited local source inspections for Den09 v1, Section 1, JT26 v1, Section 2, and Hay59, Part I, Section 1.2.
I used the total natural logarithm, the full leading coefficient in the resultant and the centered Jensen formula (1.2) with the separate zero-center case above.
The source qualifications about normalized height in Den09 and the electronic display in Hay59 do not affect these uses.
I also checked the threshold on printed page 169 of Smy71 and the degree condition in Vou96, Corollary 2, at the retained statement level.
The latter gives \(k=O(\log(3d))\) for the nonzero nontorsion root of degree \(d\ge2\).
I found the source evidence adequate for these uses and did not re-audit the original literature proofs.

I checked the selected support at the fixed versions used here.
R2307 checks v183 (18) conditional on v181 (7), which R2306 covers separately.
The mathematical bodies of C933 v180, v181 and v183 through one terminal newline match the digests in R2305, R2306 and R2307 respectively.
The v181 digest also matches the input identified in R2307.
I relied on that reviewed support for the underlying determinant estimates and checked their application here.
The current full file and the mathematical body of C345 v901 through one terminal newline each differ in digest from the working file recorded in R1490.
I independently verified the current boundary calculation above and make no claim of byte identity with that earlier file.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and method](../../claims/Yin_C_G0941_v1.md#origin) | I checked the two comparisons and the roles of the prefixes and normalized derivatives. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0941_v1.md#statement) | I checked the conventions, quantifiers and all four conclusions, including uniformity in the content and the power. |
| [Finding](#finding) | [Three pairs](../../claims/Yin_C_G0941_v1.md#derivatives) | I checked the constant in (5), the three identities, the maximal modulus choice and (6). |
| [Finding](#finding) | [Extreme terms and gaps](../../claims/Yin_C_G0941_v1.md#gaps) | I checked both span ranges, conjugacy, multiplicities and the integral count in (7). |
| [Finding](#finding) | [Prefix interpolation](../../claims/Yin_C_G0941_v1.md#prefix) | I checked the recursion, length and degree bounds in (8) and the loss summed over all roots. |
| [Finding](#finding) | [Integral resultants](../../claims/Yin_C_G0941_v1.md#norms) | I checked classwise nonvanishing, all leading coefficients and the repeated factor exponents in (9). |
| [Finding](#finding) | [Common phases](../../claims/Yin_C_G0941_v1.md#phases) | I checked integrability, simultaneous selection, the actual degree in (11) and both constants in (1). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0941_v1.md#records) | I checked (12), primitivity, irreducibility for every substitution and the deductions of (2) through (4). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0941_v1.md#limits) | I checked the sequence assumption, total measure, common roots and the remaining ranges of changes. |
| [Finding](#finding) | [C345 v900](../../claims/Yin_C_G0345_v900.md#gap) | I checked the height freedom and the additional circle root threshold in the comparison with (3). |
| [Finding](#finding) | [C917 v240](../../claims/Yin_C_G0917_v240.md#statement) | I checked what the support in the Taylor estimate (1) counts. |
| [Finding](#finding) | [C345 v901](../../claims/Yin_C_G0345_v901.md#boundary) | I verified (10) directly with both root classes and the explicit logarithmic cost. |
| [Finding](#finding) | [C345 v902](../../claims/Yin_C_G0345_v902.md#derivatives) | I checked the derivative normalization and the successive product used in (6). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithm, root formula and circle singularities. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the arbitrary leading coefficient, multiplicities and absolute reversal for complex polynomials. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered mean and boundary zero convention for the linear polynomial in one phase. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all degree competitors, reciprocity and the norm descent for powers. |
| [Finding](#finding) | [C933 v183 definitions](../../claims/Yin_C_G0933_v183.md#statement) | I matched the polynomial hypotheses and the Gram normalization. |
| [Finding](#finding) | [C933 v183 notation](../../claims/Yin_C_G0933_v183.md#approximation) | I matched the definition of the excess at twice the degree. |
| [Finding](#finding) | [C933 v183 smoothing](../../claims/Yin_C_G0933_v183.md#smoothing) | I checked the error in (14) for the constant and for the record. |
| [Finding](#finding) | [C933 v183 sequence](../../claims/Yin_C_G0933_v183.md#records) | I matched the even parameter, power degrees and lower bound on the Gram excess. |
| [Finding](#finding) | [C933 v183 separation](../../claims/Yin_C_G0933_v183.md#separation) | I checked (17) and (18) for the constant one with span parameter one. |
| [Finding](#finding) | [C147 v270](../../claims/Yin_C_G0147_v270.md#radicals) | I checked the strict record primitivity argument using every embedding of the unit field. |
| [Finding](#finding) | [C345 v336 hypotheses](../../claims/Yin_C_G0345_v336.md#statement) | I matched the unit and conjugacy hypotheses with numerator and twist one. |
| [Finding](#finding) | [C345 v336 norm](../../claims/Yin_C_G0345_v336.md#norm) | I checked the norm divisibility and degree equality for arbitrary positive denominator. |
| [Finding](#finding) | [C933 v180 density](../../claims/Yin_C_G0933_v180.md#statement) | I matched (1) and (2) at twice the degree for the single constant numerator. |
| [Finding](#finding) | [C933 v180 penalty](../../claims/Yin_C_G0933_v180.md#weights) | I checked the displacement bound at the chosen parameter. |
| [Finding](#finding) | [C933 v180 determinant](../../claims/Yin_C_G0933_v180.md#finite) | I checked the normalization of the upper comparison at twice the degree. |
| [Finding](#finding) | [C933 v180 quotient](../../claims/Yin_C_G0933_v180.md#transfer) | I checked the sign and size of the denominator cost at span zero. |
| [Finding](#finding) | [C933 v181 hypotheses](../../claims/Yin_C_G0933_v181.md#statement) | I checked the shrinking sequence, predictor and parameter in (7). |
| [Finding](#finding) | [C933 v181 growth](../../claims/Yin_C_G0933_v181.md#linear) | I checked how (7) supplies the lower bound used in v183. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and the scope of the retained source inspection. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked strictness and the passage from the multiplicative measure to reciprocity. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the total measure normalization and the degree estimate used for the cutoff. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | I compared the boundary calculation at its stated scope and checked the digest limitation. |
| [Finding](#finding) | [R1493](Yin_R_G1493_v1.md#finding) | I checked the coverage of the partial products and constant case in v902. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the scope of the strict minimum and degree descent review. |
| [Finding](#finding) | [R2094](Yin_R_G2094_v1.md#finding) | I checked the coverage of primitivity through the original degree. |
| [Finding](#finding) | [R562 v336](Yin_R_G0562_v336.md#cyclotomic-radical-compression-review) | I checked the recorded norm and internal twist calculation. |
| [Finding](#finding) | [R2305](Yin_R_G2305_v1.md#finding) | I checked the independent coverage of v180 (1) and (2). |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I checked the separate review of v181 (7) at the input used in R2307. |
| [Finding](#finding) | [R2307](Yin_R_G2307_v1.md#finding) | I checked the conditional scope of the separation finding and its use of v181. |
