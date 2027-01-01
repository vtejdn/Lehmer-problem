---
author: Yin
---

# Independent review of the three Taylor completion tests in C1025 v6

## Finding

I found no mathematical gap in (2), (5), (7) or (8) under the quantifiers in [C1025 v6](../../claims/Yin_C_G1025_v6.md#statement).
The two divergences concern different sets of integral choices.
The minimum normalized determinant cost diverges over all roundings of the specified real monomial lift in its shift basis.
The unit test excludes bounded joint height for every simultaneous algebraic integer lift of the other residue, even with no degree bound.
Its determinant conclusion uses the degree cap.
This review covers the whole intermediate proof and makes no Task assessment.

Sheng Yin is the human author of this record.
I completed the review at 2027-01-01T11:13 UTC as a separately delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1025_v6.md` at SHA-256 `806121B3A7F774FB191C96441CEB23F1C8B0AFE7234C34D137384D919C2E1348`.
I received the fixed target, review questions, mathematical objective and delegation facts.
I formed my first findings from the candidate and the relevant mathematical bodies of its inputs with assessment histories withheld.
I then checked the fixed input decisions, review evidence and cited source passages in the local audits.
I used no development dialogue or author defense.

### The cost at the prescribed length

Here \(\ell=d^5\), \(s=\ell/2\), \(u=s-d/2\), \(L=\ell+1\) and \(N=2\ell+d\).
The total measure includes the logarithm of the absolute leading coefficient and counts every root with multiplicity.
Removing powers of \(X\) costs zero on the circle, and \(X^{-1}=-(P-1)/X\bmod P\) gives integral Laurent reduction.
The quotient in \(Y=R_0+PJ_0\) occupies exactly the available indices \(0,\ldots,\ell-d\), allowing zero padding.
Since \(P(0)=1\), the Taylor series of \(R_0/P\) is integral and adding \(J_0\) translates each of those coordinates independently.
For the monomial, \(c_j=p_{j-s}+[X^j]J\) with the added term zero past \(2u=\ell-d\).
The symmetry in (2) concerns the added coefficients.
In the ascending basis the entry in row \(i\), column \(j\) is \(c_{i-j}\), with zeros above the diagonal.

At one embedding the positive continuous boundary norm admits the analytic normalization of C904 v338 at scale one.
Radial Cauchy–Schwarz and orthogonality give the contraction since the modulus of the normalizing function tends uniformly to the boundary norm.
Truncation gives \(L_N(P/O)[I_N\ \ A_N]\) by multiplication modulo \(X^N\).
Its product with its adjoint is bounded by the identity, so \(e^{-2Nh_2}\det(I_N+A_NA_N^*)\le1\).
The determinant is unchanged on replacing \(A_NA_N^*\) by \(A_N^*A_N\).
This gives \(q_N\le Nh_2\) for the actual real coefficients without an arithmetic hypothesis.

For the integral comparison in C904 v343 take \(D=P\), degree \(d\), and \(N-d-\ell=\ell\).
The first \(\ell\) full shifts of the pair vanish on the last \(\ell\) rows of the \(P\) part and the last \(d\) rows of the \(Y\) part.
Reversing both orders on the complementary square matrix gives the shifts of \(Y\) followed by those of \(P\).
Monic reduction gives determinant \(\prod_{P(\gamma)=0}Y(\gamma)\), including when \(\deg Y<\ell\).
Keeping these rows in the Gram expansion retains the squared modulus of the resultant times the Gram determinant of the full shifts.
Each successive squared distance is at least \(e^{2h_2}\) by the monic root formula applied to the shift combination and concavity of the logarithm.
The resultant has modulus one at every embedding for both prescribed residues.
Thus averaging gives \(T\le Q_N/\ell\), and \(h_2\le h+\frac12\log 2\) gives the other side of (9) with \(N/\ell=2+d/\ell\).
The finite coefficient maximum is one at each prime by monicity and integrality.
All embeddings of a common field count equally, and extension duplicates each embedding equally.
This calculation keeps the denominator \(P\) and charges one simultaneous coefficient choice.

### The symmetric real construction

At \(\gamma=r\omega\) the two arguments in its own kernel are \(r,r^{-1}\), so \(V(\gamma)=1\).
Cauchy–Schwarz gives \(A_M(r)A_M(r^{-1})\ge1\).
Conjugation and inversion separately permute the factors by the conjugate root, and \(db(M-1)\sim d^5/10<s\).
Consequently \(X^sV\) is real and symmetric at nominal degree \(2s\).
Vanishing of the difference from \(X^s\) at all simple roots gives divisibility, and reversing at \(2s\) cancels the reciprocal factor \(P\) to give the stated reversal of \(J\).

On the circle each kernel lies in \([0,1]\), so \(0\le V\le1\) and \(V^2\le\sum_\gamma K_\gamma\).
Full-circle orthogonality bounds the integral by \(d/M=O(\log d/d^2)\).
Off the arcs each kernel is at most \(4^{-b}\) and each linear factor has modulus at least \(2/M\), also for roots off the circle.
The logarithm of the ratio bound is at most \((3-10\log4)d\log d+\log d\), below \(-d\log d\) eventually.
For a set of mass \(\delta\), integrating \(\log(\pi/|\theta|)\) on the centered arc gives \(\delta(1+\log(1/\delta))\) per root.
The union has mass at most \(2d/M\), so the total exceptional contribution is \(O(d^2\log M/M)=O((\log d)^2/d)\) without a separation assumption.
The logarithmic singularities are integrable, which justifies subtracting \(\mu\) almost everywhere and proves (2).

### Fixed family and coefficient coordinates

Expanding \(t^5f(t+t^{-1})\) gives the ascending list \((1,1,0,-1,-1,-1,-1,-1,0,1,1)\).
It gives \(P_0(1)=-1\), \(P_0(-1)=1\) and \(\|P\|_2=3\).
I recomputed all ten integer endpoint values in the isolation table and obtained the displayed values.
Modulo two both linear tests give one and the remainder modulo the irreducible quadratic is \(x\), excluding every proper factorization of the quintic.
The four negative conjugates of \(x_5^2-4\) in the totally real quintic field exclude a square.
Thus \([K:\mathbb Q]=10\), with one exterior root \(11/10<\alpha<2\), its inverse and four neutral pairs.

A factor of degree \(0<j<p\) over \(K\) of \(t^p-\alpha\) gives a product \(w\) satisfying \(w^p=\alpha^j\).
Coprimality of \(j,p\) produces a \(p\)-th root of \(\alpha\) in \(K\).
Its monic integral minimal polynomial has degree at most ten and coefficient sum at most \(3^{10}\) by the conjugate bounds.
Only finitely many roots occur and each can work for at most one exponent.
This proves eventual irreducibility of \(P_0(X^p)\) by the degree product.
The power map preserves probability arclength, so the control family always has \(\mu=\log\alpha\).

The apparent singularity at \(-1\) in \(B\) is removable and the residue at each root \(r\) is \(r^5/((1+r)P_0'(r))=b_r\).
Decay at infinity eliminates the polynomial part.
Inversion gives \(B(1/t)=tB(t)\), which recovers \(H\) with the single constant \(H(-1)\).
The outer expansion starts at zero with a minus sign and the inner expansion starts at exponent \(-1\) with a plus sign.
Their finite remainders have powers \(n+1\) and \(n\), respectively, even on the neutral boundary where only a rational identity is needed.
Multiplication by \(t^{-5}P_0\) gives a degree-nine quotient shifted by \(n-4\) or \(-n-5\).
Reflection interchanges the two intervals and all remaining scalar powers have modulus at most one.
Since \(s=p(n+5)\), the two intervals become positions \(0,p,\ldots,9p\) and \(2s-9p,2s-8p,\ldots,2s\).
This gives symmetry and bounded coefficient sum for \(Y(G_n)\), hence \(q_N=O(\ell)\).
The same upper comparison gives \(Q_N/\ell=O(1)\) for \(X^s\).

With \(a=b=d+1\) the end blocks of the multiple are disjoint ascending copies of \(P\).
The middle positions are \(a,\ldots,a+L-1\), and \(a+b\le L/d^2\) eventually.
At threshold \(d^2\) the common divisor \(PC\) of C986 v25 must divide \(P\) itself, forcing \(C=1\).
The shifts \(X^iP\) for \(0\le i\le L-d-1\) have norm three and give a full integral basis by monic division.
Subtracting the reference multiple and removing \(X^a\) leaves \(Y(G_n)-X^s\).
Its quotient by \(P\) has entry \(-[t^j]G_n\) at \(i=p(n+j)\) for every \(-n\le j\le n\), including both endpoints \(0,2pn\) and the center \(pn\).
The quotient \(-X^{pn}G_n(X^p)\) has zero coefficients at all intervening indices and the list has length \(L-d=2pn+1\).
Negation exchanges floor and ceiling and fixes the unique choice at every integral entry after the sign is restored.
Adding \(X^s\) back to the middle gives exactly \(Y(\widehat G)\) for the full set \(\mathcal C_n\), including arbitrary dependence between choices.
Each rounded coefficient stays bounded, giving coefficient sum \(O(n+1)\) after convolution.

### Oscillation and eventual periodicity

For fixed \(i\ge0\), the entry of \(t^nG_n\) at \(i\) uses the negative index \(-(n-i)\) eventually.
The two real contributions decay and the neutral power is \(\beta_a^{-n-1}\beta_a^i\), giving (12) along one phase subsequence for all fixed \(i\).
Sending any selected \(\beta_a\) to \(\alpha\) sends its omitted inverse to \(\alpha^{-1}\).
Every other selected root retains modulus one, so even a relation with a root of unity on the right forces each exponent to vanish.
Every nonconstant character therefore has vanishing mean along every progression of positive step, including every tail.
The product of the four binomial kernels has constant term at least \((2m+1)^{-4}\), exceeding the exponential bound outside any missed box for large fixed \(m\).
This gives density, and independent variation of the four real parts gives the entire interval \([-A,A]\).
Differentiating the trace expression at \(\beta_1\) gives the factor \(\sqrt{4-x_1^2}\) times the four root separations.
I checked the upper bounds \(0.338\) and \(0.666\) by squaring and the product \(0.666\cdot0.419\cdot1.303\cdot2.801\cdot3.914<4.1\).
Thus the first pair alone gives \(A>10000/6929>1\).

If the minimum in (5) failed to diverge, a bounded subsequence would supply one rounding at each chosen prime.
Dividing the numerator identity by \(P\) and using the power map gives
\[
 I(t^n\widehat G)\le\log2+I(1/P_0)+h(Y(\widehat G),P)-\mu .
\]
This is bounded by (9) and integrability at the fixed circle zeros.
For \(Z_n=t^n\widehat G\ne0\), the pair \((Z_n,1)\) over \(\mathbb Q\) has precisely this \(I(Z_n)\) as joint height.
C904 v284 gives \(Z_nV_n=U_n\) over the same field with uniformly bounded term count and joint projective height.
The common shift making \(\operatorname{ord}_0 V_n=0\) leaves \(U_n\) polynomial since \(Z_n\) is polynomial.
Joint primitive normalization bounds every integer coefficient and preserves the identity.
The pair \((0,1)\) handles the zero case.

All three lists have coefficients in fixed finite sets.
On a diagonal subsequence the limits \(U,V\) have finite support by the uniform term counts and \(V(0)\ne0\).
Each product coefficient is a finite sum, giving \(ZV=U\) as formal series.
Beyond \(\deg U\) the last \(\deg V\) entries determine the next one.
Only finitely many states occur, and \(U=0\) or constant \(V\) gives a zero tail directly.
On a residue class of the resulting period, \(|[t^i]Z-f_i^*|\le1\) traps a dense tail in a closed interval of length two.
This contradicts \(2A>2\) and proves (5) uniformly.

### Unit residue and real interpolation

Here \(v_0=x_5-2\in(0.026,0.027)\), \(\alpha v_0<1\) and \(2-x_a>1\) for the four neutral pairs.
A rational logarithm would give \(v_0^m=\alpha^j\) with \(m>0\), impossible at a neutral conjugate.
Density in every tail of the fractional parts therefore gives (6) because \(1<2^{1/11}<11/10<\alpha\).
The argument below allows every sequence in (6) and every prime choice \(p\ge e^k\).

Both \(t\) and \(t-1\) are units modulo \(P_0\) by the two evaluations at zero and one.
The substitution repeats every root \(p\) times, so the absolute resultant of the prescribed residue is one.
Its modulus above a neutral root exceeds one, ruling out all signed monomials, including negative powers.
At \(a=(2k+1)p\) the negative low block ends at \(2kp<a\), and the last block begins at \(a+L\).
Moving the negative block to the other side gives \(Y\equiv X^{-a}(X^p-1)^{2k}=t^{-k-1}v(t)^k\bmod P\).
The low block costs exactly \(4^k\) in coefficient sum.
The two fixed integral multiplication matrices cost at most \(\exp(O(k))\) for \(k+1\) and \(k\) applications.
Substitution preserves coefficient sum and puts the reduced degree at most \(9p<d\), so uniqueness follows by monic division.
Since \(k\le\log p\), these costs are polynomial in \(d\) and \(a+b\le L/d^2\) eventually.

The cardinal polynomials \(E_r\) give the prescribed values, and the neutral peak equals one at its own node.
Conjugate pairing gives real coefficients, the degree is at most \(p(9+k^4)\le\ell\), and the binomial factors have coefficient sum one.
The absolute values at the real nodes are bounded by \(\alpha(\alpha v_0)^k\) and those at the neutral nodes by \(4^k\).
In the \(t\) variable the eight removed arcs have total mass \(O(k^{-3/2})\).
Off them the peak bound is \(e^{-200k/\pi^2}\), overcoming \(4^k\), and the eight neutral distances give \(|P_0|\gg k^{-12}\) since the two real distances have fixed positive lower bounds.
On the arcs the positive logarithms of numerator and reciprocal denominator cost \(O(k^{-1/2})\) and \(O(k^{-3/2}\log k)\) respectively.
The power map preserves these integrals, giving (7) by the same upper comparison.

### Descent and the exact quotient at the exterior root

Failure of divergence of the first infimum in (8) would give actual lifts of uniformly bounded height on a subsequence by allowing an additive error of one.
No degree restriction enters this step.
C904 v284 applies to \((Y,P)\) before cancellation and gives \(YV=PU\) with uniform bounds on term count and projective height, independent of the field and the exponents.
For either pair of joint height at most \(H\), divide both entries at each embedding by the analytic function for their boundary log maximum.
The embedding mean of the sum of the two squared Taylor norms is then at most two.
The translate lemma uses at most \(\lceil2/\epsilon\rceil\) disjoint mass increments, each greater than \(\epsilon\), and leaves at least a quarter of the retained rows under full column rank with mean squared norm at most \(\epsilon\).
For \(\epsilon=e^{-16(H+2)}\) the resulting mean log determinant per row is at most \(\frac18\log\epsilon+\frac12\log2<-(H+1)\), contradicting the product formula bound.
Signed maximal minors give the relation over the input field and jointly bound the two coefficient lists.

Nonvanishing of \(Y\) on every simple root forces \(P\mid V\) even over a splitting field.
The largest \(r\) with \(P^r\mid V\) is the minimum order there and is below the term count of \(V\) by the Vandermonde matrix of the exponents for powers of \(X\,d/dX\).
The identity \(PU-S_kV=(Y-S_k)V\) gives the second condition of (14), with \(S_k\) evaluated at \(X^p\).
Clearing Laurent powers costs no divisibility since \(P(0)=1\).

The two divisibilities are rational linear conditions on one concatenated vector, allowing coincident exponents in different entries of the pair.
Every conjugate satisfies them.
The pivot projection on the rank \(b\) conjugate span is bijective, so its normalized rows are Galois fixed.
Their entries are ratios of signed minors with a common pivot denominator.
Local determinant bounds cost \(b!\) only at infinity, giving logarithmic coefficient sum at most \(\log m+bB_0+\log(b!)\) for each primitive integer row.
The excluded subspace \(P^{r+1}\mid V\) cannot contain all these rows since it misses the original vector.
The selected row preserves (14), which is all that is used after descent.

The direct sum over \(X^j\) for \(0\le j<p\) respects multiplication by Laurent polynomials in \(t=X^p\).
For a component with \(P_0^{r+1}\nmid V_j\), (14) first forces \(P_0^{r-1}\mid U_j\).
Dividing the congruence by \(P_0^r\) leaves exactly one modulus \(P_0\).
Rationality and irreducibility make \((V_j/P_0^r)(\alpha)\ne0\), and the nonzero right side forces exact order \(r-1\) in \(U_j\).
The numerator over denominator in (15) therefore equals \(\alpha^{-k-1}v_0^k\).

The bounded integer lists permit simultaneous subsequences with fixed \(r\), term counts and ordered coefficients even when \(j\) varies.
Each adjacent gap can then be fixed or made to diverge.
In a sum of the resulting fixed blocks, division by the shift power of the last block nonzero at \(\alpha>1\) would leave a nonzero limit if the whole sum vanished.
Hence every block is divisible by \(P_0\) whenever a division is required.
Successive exact divisions keep the same shifts, and the final two evaluations are dominated by their respective last nonvanishing blocks.
Their ratio is \(c\alpha^{m_k}(1+o(1))\) with fixed \(c\in K^\times\).
After multiplication by \(\alpha^{k+1-\lfloor k\log_\alpha v_0\rfloor}\), the positive finite limit in (6) forces a bounded integer exponent and hence a constant one on a subsequence.
Membership of \(2^{1/11}\) in \(K\) would give a rational determinant \(a\) with \(11\operatorname{ord}_2(a)=10\).
This contradiction proves the unrestricted height assertion, and (9) transfers it to the degree-bounded determinant infimum.

### Scope and source evidence

In (2) the normalized real cost \(q_N/\ell\) tends to zero along shrinking measures.
For a simultaneous integral monomial lift, every conjugate has the whole simple nontorsion pole orbit.
C904 v343 (8) applies with \(A=Q_N/\ell\), so a bounded subsequence would force \(\mu\gg(1+A)^3e^{-36A}\) bounded away from zero.
Its strict record criterion permits the length and field to vary and requires bounded cost on an infinite subsequence of each shrinking record sequence.
Both controls here have fixed positive measure and their roots drop from degree \(10p\) to ten upon taking the \(p\)-th power.
The unrestricted monomial construction on shrinking records remains open.

I checked the cited local source evidence for the actual uses and found no outstanding source gap at those interfaces.
Den09 supplies the normalized integral, and the explicit root sum follows from the centered formula in Hay59 with the boundary correction zero.
I used the full-circle convention of Sha23, the monic product convention recorded for JT26 and only the exact first polynomial of McM02 Table 6.
The primitive product lemma of Hun74 over \(\mathbb Z\) gives the monic factor assertions after clearing contents.
The splitting field statements of Mil22 apply in characteristic zero to the irreducible \(P_0\) and to the Galois closure for the pivot rows.
I used the recorded inspections without a new reading of the external originals or independent inspection of their proofs.

I checked the cited project inputs at the uses below, with the selected earlier findings consulted after the initial review.
The mathematical texts preceding the appended decisions of C904 v284, v309, v313, v338 and v343 agree with their respective review hashes using LF and one final newline.
The corresponding comparison for C147 v203 did not reproduce the hash in [R1480](Yin_R_G1480_v1.md#finding).
I checked its current translate argument directly, including the cover by two translates in each coordinate, the resulting size ratio at one scale and the disjoint increments outside the previous box.
This use needs only a mass of total at most two.
The historical byte match for that input remains unverified.
I used the earlier proofs at their checked interfaces without repeating their full upstream audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1025_v6.md#origin) | I checked the roles of the two block results and the fixed-polynomial approximation. |
| [Finding](#finding) | [Three tests](../../claims/Yin_C_G1025_v6.md#statement) | I checked (1) through (8), including the coefficient domains, quantifiers, length and normalization. |
| [Finding](#finding) | [Taylor costs](../../claims/Yin_C_G1025_v6.md#costs) | I checked the free diagonals, resultant and both comparisons in (9). |
| [Finding](#finding) | [Symmetric peaks](../../claims/Yin_C_G1025_v6.md#peaks) | I checked interpolation, reversal, support, coefficient norm and the uniform logarithmic error. |
| [Finding](#finding) | [Control family](../../claims/Yin_C_G1025_v6.md#roots) | I verified the quintic, all isolation values, field degrees and the fixed measure. |
| [Finding](#finding) | [Two intervals](../../claims/Yin_C_G1025_v6.md#symmetry) | I checked both geometric remainders in (11), the reflection in (10) and the bounded costs. |
| [Finding](#finding) | [Rounding coordinates](../../claims/Yin_C_G1025_v6.md#cell) | I checked both blocks, the reference solution, all shift coordinates, signs and forced zeros. |
| [Finding](#finding) | [Limiting values](../../claims/Yin_C_G1025_v6.md#oscillation) | I checked (12), density on every progression and the strict amplitude bound. |
| [Finding](#finding) | [Periodic limit](../../claims/Yin_C_G1025_v6.md#periodicity) | I checked the height transfer, primitive pair, diagonal limits and uniform contradiction. |
| [Finding](#finding) | [Unit remainder](../../claims/Yin_C_G1025_v6.md#unit) | I checked (6), the unit and resultant, exclusion of monomials, block sign and reduced cost. |
| [Finding](#finding) | [Real unit lift](../../claims/Yin_C_G1025_v6.md#interpolation) | I checked each node, degree, coefficient sum and both integral estimates for (7). |
| [Finding](#finding) | [Rational descent](../../claims/Yin_C_G1025_v6.md#descent) | I checked (13), the joint row bound and preservation of both divisibilities and the exclusion in (14). |
| [Finding](#finding) | [Fixed blocks](../../claims/Yin_C_G1025_v6.md#patterns) | I checked the component, exact divisions, quotient in (15), subsequences and degree obstruction. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1025_v6.md#limits) | I checked the shrinking-measure implication, the fixed positive measure controls and the remaining question. |
| [Finding](#finding) | [L470 v1](../../ledger/Yin_L_G0470_v1.md#real) | I checked the fixed-polynomial real approximation as motivation only. |
| [Finding](#finding) | [C1025 v3 division](../../claims/Yin_C_G1025_v3.md#division) | I checked the low and reversed high quotient prescriptions at the two ends. |
| [Finding](#finding) | [C1025 v4 statement](../../claims/Yin_C_G1025_v4.md#statement) | I matched both sets of block lengths and the ascending order in the free window. |
| [Finding](#finding) | [C1025 v4 quotient](../../claims/Yin_C_G1025_v4.md#quotient) | I checked the cancellation of the common measure term as motivation. |
| [Finding](#finding) | [C1025 v4 basis](../../claims/Yin_C_G1025_v4.md#basis) | I checked the shift basis against the norm bound and the reference solution convention. |
| [Finding](#finding) | [C986 v25 statement](../../claims/Yin_C_G0986_v25.md#statement) | I applied the divisibility test at length \(L\) and threshold \(d^2\). |
| [Finding](#finding) | [C986 v25 selection](../../claims/Yin_C_G0986_v25.md#selection) | I checked that the initial cofactor one already precludes a selected factor. |
| [Finding](#finding) | [C904 v343 statement](../../claims/Yin_C_G0904_v343.md#statement) | I checked (1) through (4), the centering in (7) and the bound in (8) with the actual degrees. |
| [Finding](#finding) | [C904 v343 graph](../../claims/Yin_C_G0904_v343.md#graph) | I checked triangular multiplication and the complex Gram convention. |
| [Finding](#finding) | [C904 v343 upper](../../claims/Yin_C_G0904_v343.md#upper) | I checked the initial section contraction at one embedding. |
| [Finding](#finding) | [C904 v343 complement](../../claims/Yin_C_G0904_v343.md#complement) | I checked the complementary resultant and the surviving number of shifts. |
| [Finding](#finding) | [C904 v343 tail](../../claims/Yin_C_G0904_v343.md#tail) | I checked the precise last free index and integrality of all subsequent coefficients. |
| [Finding](#finding) | [C904 v343 shift](../../claims/Yin_C_G0904_v343.md#shift) | I checked the shift of the reciprocal series and the symmetry of the additions. |
| [Finding](#finding) | [C904 v343 records](../../claims/Yin_C_G0904_v343.md#records) | I checked the full orbit hypothesis and the simultaneous subsequence criterion. |
| [Finding](#finding) | [C904 v338 compression](../../claims/Yin_C_G0904_v338.md#compression) | I checked the analytic exponential and contraction at scale one. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked (7), finite maxima and the extension weights for both heights. |
| [Finding](#finding) | [C345 v674 discrepancy](../../claims/Yin_C_G0345_v674.md#discrepancy) | I checked only the independence argument with one member of each neutral pair. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | I matched (1) and (2) to both pairs and checked uniformity in field and degree. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the first independent rows and the projective and product formula bounds. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the common finite set and the signed minors producing the same-field relation. |
| [Finding](#finding) | [C147 v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | I verified (2) for the averaged mass in the sparse presentation. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5) and (6) for the concatenated vector and all possible ranks. |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#orders) | I checked the common simple pole class in (7) used by C904 v343. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the common shifts and uniform height ceiling for that pole estimate. |
| [Finding](#finding) | [C904 v309 minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked the equality of the pole orders across embeddings in (9). |
| [Finding](#finding) | [C904 v309 shortening](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the selection of the full orbit and the implication (10). |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I matched the mass and retained row count in the pole estimate to (2). |
| [Finding](#finding) | [C147 v303 statement](../../claims/Yin_C_G0147_v303.md#statement) | I checked the specialization and nonempty class selection required in (2). |
| [Finding](#finding) | [Den09 mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv 0905.0604v1, Section 1. |
| [Finding](#finding) | [Den09 root-formula-scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction for Laurent monomials, leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR electronic edition, Part I, Section 1.2, (1.2), including boundary zeros. |
| [Finding](#finding) | [JT26 polynomial-conventions](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product normalization recorded for arXiv 2610.33631v1, Section 2. |
| [Finding](#finding) | [Sha23 fourier-scope](../literature/Sha23/readme.md#fourier-scope) | I used the full circle at the top of page 97 for coefficient orthogonality. |
| [Finding](#finding) | [McM02 small-canonical-spectrum](../literature/McM02/Yin_U002.md#small-canonical-spectrum) | I matched the coefficients to the first row of the published Table 6 on page 180. |
| [Finding](#finding) | [Hun74 primitive-products](../literature/Hun74/readme.md#primitive-products) | I checked the content argument from Lemma III.6.11 on pages 162–163 over the integers. |
| [Finding](#finding) | [Mil22 finite-splitting-field](../literature/Mil22/readme.md#finite-splitting-field) | I used Theorem 3.10 and Remark 3.14 on pages 44–46 of the 2022 edition at statement scope. |
| [Finding](#finding) | [R2961 v1](Yin_R_G2961_v1.md#finding) | I checked coverage of the finite comparison, centered additions and record quantifiers. |
| [Finding](#finding) | [R2946 v1](Yin_R_G2946_v1.md#finding) | I checked coverage of the analytic normalization at one embedding. |
| [Finding](#finding) | [R2875 v1](Yin_R_G2875_v1.md#finding) | I checked coverage of the local degree and projective height conventions. |
| [Finding](#finding) | [R2221 v1](Yin_R_G2221_v1.md#finding) | I checked coverage of the common shifts and uniform sparse pair over the original field. |
| [Finding](#finding) | [R2861 v1](Yin_R_G2861_v1.md#finding) | I checked coverage of pivot descent and the one-variable pole bound. |
| [Finding](#finding) | [R1480 v1](Yin_R_G1480_v1.md#finding) | I compared the translate argument without assuming a match to the historical file hash. |
| [Finding](#finding) | [R2554 v1](Yin_R_G2554_v1.md#finding) | I checked coverage of the shift estimate used for the full pole orbit. |
| [Finding](#finding) | [R2544 v1](Yin_R_G2544_v1.md#finding) | I checked coverage of the lower bound for a realized order class. |
