---
author: Yin
---

# Independent review of sparse multiples for coefficient rank two and of integer alternating determinants

## Finding

At 2026-12-26T20:24 UTC I found **no mathematical gap** in [C904 v289](../../claims/Yin_C_G0904_v289.md#statement), including the two separate multipliers over the original number field, the integral translation estimate, the conditional divergence for four rotations and the gap and classification in (12).
The support bound holds for every pair of nonempty finite variable lists under the stated rank and factor hypotheses.
The integral estimate (2) allows a common factor, whereas the classification up to a unimodular change assumes coprimality over \(\mathbb Q\).
This is an intermediate proof review and makes no Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in developing or repairing the proof.
I checked the entire 398-line, 23,149-byte working file `mathematics/claims/Yin_C_G0904_v289.md` at SHA-256 `2BBD6FA53CA381F7A272ABA9BC6AA886CF932F06809D5FECD4E091A7F44C6DC3`.
I received the fixed input, questions to test, human requirements and startup facts.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories withheld, without development dialogue or author defenses.
I then checked the relevant selected decisions, source evidence and prior findings at the interfaces below.

### Measures and the common minor

All circle and torus measures are Haar probabilities and the logarithms are natural.
For a prime over a rational prime \(p\), the local weight \(ef\) times \(-\operatorname{ord}_{\mathfrak p}(x)\log p/e\) gives precisely \(-\operatorname{ord}_{\mathfrak p}(x)\log\mathrm N\mathfrak p\).
Each complex pair contributes twice and the whole sum is divided once by \(D=[K:\mathbb Q]\).
Thus the product formula cancels a scalar, and a monomial shift preserves every local term.
Reduction after division by a maximal coefficient at each finite prime proves multiplicativity of coefficient maxima, since the residue Laurent ring is a domain.
Successive Jensen bounds at a fixed extreme coefficient, after shifting each least exponent to zero and taking the corresponding slice, give nonnegativity in the global sum.
Logarithmic integrability gives additivity at infinity.
Consequently removal of a factor in one group cannot increase the height.
Multiplication in that group is an injection on the span of the coefficient polynomials, so removal preserves rank.

In (3) the changed pair at any embedding has at least one nonzero entry.
The boundary log maximum is integrable even at common zeros.
Exponentiating its analytic Poisson integral with real value at zero gives a zero-free denominator \(O_\sigma\) with \(O_\sigma(0)=e^{L_\sigma}\).
For an interior root \(a\), the identity
\[
 |1-\bar a z|^2-|z-a|^2=(1-|a|^2)(1-|z|^2)
\]
gives the requisite majorization, including \(a=0\).
For a boundary root the log series has square-summable coefficients and gives the boundary logarithm by radial convergence.
Exterior factors have harmonic log modulus.
Positivity of the Poisson kernel therefore bounds both quotients by one in the disk, with a zero entry automatic.
Parseval on increasing radii gives squared coefficient mass at most one for each.
This argument needs no real Taylor coefficients or compatibility between conjugate embeddings.

Averaging the sum of the two masses first gives a single weight \(w\) of mass at most two on the integers.
In the translate construction the box of doubled radius is covered by \(2^\ell\) translates for \(\ell\) generators.
Since \((3/2)^J>2^{d_0}\), some successive ratio is at most \(3/2\).
Every failure of the mass condition captures more than \(\epsilon\) outside the preceding small box, disjointly from all earlier captures.
There are at most \(d_0\) enlargements by \(2J+1\), giving \(|S|\le(4J(2J+1)^{d_0}+1)^{d_0}=N(H)/2\).
The shifts may be made nonnegative by translating both sets together.

Assume the original columns have rank \(p=2|S|\) and take their first \(p\) rank increases.
Every prefix rank survives embedding and right multiplication by the invertible block matrix of column changes.
The full minor \(M\in K^\times\) on these rows gains the factor \((\det A_\sigma)^{|S|}=1\) from the change \(A_\sigma\).
Division by \(O_\sigma\) adds to each scaled row only a combination of earlier rows, themselves spanned by earlier retained rows.
The resulting determinant is exactly \(e^{-pL_\sigma}\sigma M\).
The finite bound \(|M|_{\mathfrak p}\le C_{\mathfrak p}^p\) uses only the original columns, even when \(C_{\mathfrak p}<1\).
Hence
\[
 \frac1D\sum_\sigma\log|e^{-pL_\sigma}\sigma M|
 =-\frac pD\sum_\sigma L_\sigma-\frac1D\sum_{\mathfrak p}\log|M|_{\mathfrak p}
 \ge -pH .
\]
The mean squared norm of row \(i\) is \(w(i-S)\).
At most \(3p/4\) retained rows are exceptional and all means are at most two.
The row determinant bound and concavity give an upper bound per row of
\(\tfrac18\log\epsilon+\tfrac12\log2=-2(H+2)+\tfrac12\log2<-H\).
This contradiction requires no common algebraic choice of the changes.

The original finite matrix consequently has a nonzero kernel vector over \(K\).
Its two groups of entries give \(P v=Q u\), with at most \(2|S|\) terms.
Each output exponent couples all contributions there, including ones from the same side, so a connected component gives an identity on its own.
Distinct shifts and the domain property force both sides to occur in every component.
Along an edge the change of exponent lies in \(\mathcal E-\mathcal E\).
After translating the base vertex to zero, each exponent is a sum along a simple path of at most \(N(H)-1\) edges.
Adding zero differences gives the asserted membership in \(N(H)(\mathcal E-\mathcal E)\).
The determinant argument used only the full square minor under the independence assumption.
It supplies no estimate for the projective height of a kernel vector after arbitrary changes.

### The first difference and logarithmic integrals

For the first bound of C917 v5, let \(M=m(f)+m(g)\) and \(H'=\int\log\max(|f|,|g|)\).
In the reflected factorization, extracting degree \(j\) in the logarithmic derivative identity and dividing by \(j\) gives the coefficient \(c\).
The weights \(1-2i/j\) in the two rational factors have modulus at most one, giving \(e^M\) by Cauchy–Schwarz.
In the remaining term the weights \(1-i/j\), \(0\le i<j\), give the Fejér mean of their product, of norm at most \(e^M\).
The Fourier coefficients of the real log difference at positive frequencies are half the corresponding analytic coefficients, including at circle roots by the radial \(L^2\) limit.
This gives the other term \(2e^M(2H'-M)\), since \(2H'-M=\int|\log|g|-\log|f||\).

If \(c\ne0\), the common perturbation of degree \(L>\max(\deg f,\deg g,j)\) gives equal degrees and leaves this first difference unchanged.
Each perturbed polynomial has constant one and at most \(L+1\) coefficients.
In C904 v276 (5), the translation difference retains a designated coefficient, loses a term and has modulus at most \(8t/\delta\) on an intersection of measure at least \(\delta^2/2\) when the original sublevel measure is \(\delta>0\).
The induction thus gives an exponential lower tail for the logarithm with constants uniform in the perturbation.
The positive parts are uniformly bounded and there is convergence off finitely many zeros.
Truncating below and then removing the truncation gives \(L^1\) convergence of both logarithms and convergence of the absolute difference integral.
This covers unequal degrees, constants, shared roots and degree loss in a slice.
For \(c=0\) the inequality is immediate.
The same tail estimate after rescaling a coefficient applies to every fixed nonzero polynomial in the proof.
Products of independent circles and differences of integrable logarithms justify the quotient identities and iterated integrations below.

### Both corners and the finite terms

The independent monomial shifts make both axial slices nonzero.
For a nonzero corner the scalar normalization makes it one.
Eliminating its row and column leaves rank exactly one.
In the residual matrix the first occupied row and first occupied column meet in a nonzero entry \(\lambda\), since a rank-one matrix is an outer product.
Dividing that column and row by \(\lambda\) gives the unit initial coefficients in (5).

At an embedding, Jensen first in either variable gives \(0\le m(P),m(Q)\le m_0\), and removing the initial powers gives \(m(C),m(D_1)\ge0\).
For \(t=\lambda S(w)\), the constant term of \(g=P+tC\) is one and the initial difference coefficient is \(t\) when nonzero.
Writing \(X=\log|g/P|\) gives
\[
 \int|X|=2\int X_+-m(g)+m(P)
 \le 2(\log2+\log^+|t|+H_1)+m(P).
\]
The right side of (4) is at least one, so taking the positive logarithm is valid.
The factorization \(F=Q g\) gives \(\mathbb E_w m(g)=m_0-m(Q)\).
Concavity yields the displayed bound for \(I_2\), and exchange of the groups gives the bound for \(I_1\).
Substituting \(H_i\le I_i+l_-\) in the two bounds and adding gives, for \(I=I_1+I_2\),
\(I\le4m_0+2\log(1+4(\log2+I+l_-)+2m_0)\).
Absorbing the logarithm and using \(I_1\ge\log|\lambda|+m(C)-m(P)\) proves (6).

Write \(B_f=D^{-1}\sum_{\mathfrak p}\log M_{\mathfrak p}\) and \(b_\pm=D^{-1}\sum_{\mathfrak p}\log^\pm|\lambda|_{\mathfrak p}\).
In both normalizations a coefficient one gives \(M_{\mathfrak p}\ge1\), and
\[
 \mathfrak m(F)=\mathbb E_\sigma m_0+B_f,\qquad
 \mathbb E_\sigma l_-+b_-=\mathbb E_\sigma l_++b_+ .
\]
In (5) the residual coefficients have finite moduli at most \(M_{\mathfrak p}^2\), giving \(b_+\le2B_f\).
At embeddings with \(l_+>0\), (6) has \(l_-=0\).
Thus the mean of \(l_+\) is bounded first, then both negative terms by the product formula, then the means of \(H_i\) by (6).
The finite cost for each pair is at most \(2B_f+b_-\), and the archimedean integrals are \(m(P)+H_1,m(Q)+H_2\).
This gives the two asserted joint height bounds without circularity.

When the corner is zero, \(B,V\) in (7) are independent rows with constant terms zero and one.
The coefficient of \(V\) in each row is read from the initial column \(C\), and the column at \(c\) then recovers \(U\) after division by \(\lambda\).
This verifies the identity over \(K\).
The analytic part only uses the representation with \(U(0)=V(0)=1\) and initial coefficients \(1,\lambda\) of \(C,B\).
Here \(0\le m(C)\le m_0\) while \(\log|\lambda|\le m(B)\le m_0\), allowing negative \(m(B)\).
Jensen on \(U+tC,V+tB\) works for every fixed complex \(t\).
Factoring \(CB\) gives the two bounds in (9), since \(m_0-m(C)-m(B)\) lies between \(-m_0\) and \(m_0+l_-\).

For two copies of \(S\) the slice logarithms have the same term \(\log|C|\), which cancels.
The mean absolute difference costs at most twice \(2Q_++m_0\).
The first coefficient difference is \(S'-S\) and the two measures have mean sum \(2(m_0-m(B))\).
For the other pair the corresponding quantities are \(\lambda(R'-R)\) and \(2(m_0-m(C))\).
A coincident pair costs zero in the positive logarithm.
Applying (4) and concavity in each case costs only one extra \(l_-\) for division by \(\lambda\) in the second case.
In particular
\[
 D_*\le4m_0+3l_-+2\log(1+8Q_++4m_0).
\]

### The two centers

The individual log moments are finite, so averaging over copies gives deterministic centers with the indicated losses of at most one.
Markov's inequality at \(\log L=4(D_*+2)\) bounds each bad probability by \(1/4\).
The events depend on different circle variables.
For \(d_1>4L\) the good intersection has probability at least \(9/16\) and there \(f\ge\log(d_1/2)>0\).
On \(E\) integration in \(w\) gives a lower bound \(-\Pr(E)m(B)\ge-m_0\), and on \(G\) integration in \(z\) gives \(-\Pr(G)m(C)\ge-m_0\).
In adding these integrals the intersection must be subtracted.
Its upper cost is at most \((\log d_1)/16+\log3+D_*+2\) by independence and the two full deviation moments.
The remaining coefficient of \(\log d_1\) is \(9/16-1/16=1/2\).
For \(d_1\le4L\), including zero, \(\log^+d_1\le\log4+4(D_*+2)\).
The same three-term bound on \(f_+\) over the whole space now gives \(Q_+\ll1+m_0+l_-+D_*\).
Substituting in the last logarithmic estimate for \(D_*\) and absorbing proves (11).

With \(t=s_1\), \(S-t\) is centered directly and \(R+t=(R-r_1)+(r_1+s_1)\).
Adding \(m(B)\) and \(m(C)\) to the respective positive log moments gives the two required log maximum integrals.
Both changes are shears of determinant one.
At finite primes the formulas for the original \(U,V\) give the same upper bound \(2B_f+b_-\) as above.
Here \(b_+\le B_f\) and \(l_+\le m_0\), giving \(\mathbb E_\sigma l_-+b_-\le\mathfrak m(F)\).
Thus (3) holds separately on both sides with an absolute linear bound, regardless of the field degree.

### Specialization and lifting

In two variables the pairs in (5) and (7) span the column and row spaces because each decomposition has rank two.
Their supports stay inside the corresponding projections.
A common nonunit of either pair would divide \(F\).
In a Laurent unique factorization domain the reduced denominator of a proportionality factor divides both original entries, so coprimality converts each short pair into a Laurent polynomial multiple.
The two products then cost at most twice the product of the term bounds.

For arbitrary dimensions fix \(N_1\) before choosing the linear forms, using the bound at height \(\mathfrak m(F)+1\).
Indeed \(\log N(H)=O(d_0^2\log(2d_0))\) with \(d_0\le3e^{16(H+2)}\).
For each projection \(\mathcal E\) the two finite injectivity sets contain respectively zero and \(\mathcal E\).
Each nonzero difference to separate gives a nonzero polynomial in the large integer used for the successive powers.
This preserves the entire coefficient matrix up to relabeling and hence all finite maxima and the rank.
A nontrivial character on the full torus has a nonzero frequency in at least one group, so its mean on the two independent image circles eventually vanishes.
Continuous approximation gives weak convergence.
For each of finitely many embeddings the continuous lower truncation of the log modulus has integral decreasing to the desired integral.
Choosing the cutoff first and then the specialization gives the required upper bound, with no uniform convergence rate in the field or the dimension.

The specialized bases after removing their common shifts are related to the images of the original pairs by invertible constant matrices over \(K\).
Apply these matrices upstairs.
Every short exponent lifts inside \(N_1(\mathcal E-\mathcal E)\) since shifts cancel in differences.
The cross product for proportionality has support in \(\mathcal E+N_1(\mathcal E-\mathcal E)\), so a zero image forces every coefficient to vanish.
The first injectivity preserves distinct short terms, and the second proves the identity.
Only the original pairs need be coprime, a property preserved by the inverse constant transformations.
The two multipliers thus belong to the separate Laurent rings over \(K\), even if the specialized pairs acquired factors.
In the two new bases at most four products occur, giving \(4N_1^2\) terms, absorbed in (1) by increasing the absolute constant.
There is no bound here on the heights of the multipliers.

### Integer translation and four rotations

In \(-W/v\) the two axial polynomials are \(V/v,-V/v\), with initial coefficients \(1,-1\).
Using \(U\) on both sides gives exactly (7) with ratios \(vU/V,-vU/V\).
The zero-corner estimates therefore apply without forcing \([z^b]U=0\) or requiring coprimality.
Jensen gives \(\log|v|\le m(V)\le m(W)\), with \(|v|\ge1\).
Conjugation preserves the law of \(x=vU/V\), so the bound for \(t\) also holds for \(\bar t\).
Pointwise \(|x+\Re t|\le\max(|x+t|,|x+\bar t|)\), and the positive log of that maximum is bounded by the sum of the two positive logs.
Division by \(v\) cannot increase the positive log, and rounding \(\Re t/v\) costs at most \(\log(3/2)\).
Adding \(m(V)\) gives (2) since the constant one makes every joint finite maximum one.

For the conditional application take a root \(\alpha\) of a shrinking strict record \(P\) on the tail where \(0<m(P)<\log2\).
Removing a zero root would contradict strict minimality, and the leading and constant coefficients are nonzero integers of modulus at most \(e^{m(P)}<2\).
A proper factorization would give a lower-degree positive competitor, so \(P\) is irreducible and \(\alpha\) is a unit.
If \(L=\mathbb Q(\alpha^n)\subsetneq K=\mathbb Q(\alpha)\), the extensions of each embedding of \(L\) give the same modulus on the unit \(\alpha\).
Their positive logs sum to that of its relative norm \(\gamma\).
Thus the lower-degree unit has \(m(\gamma)=m(P)/[L:\mathbb Q(\gamma)]>0\) and \(m(\gamma)\le m(P)\), a contradiction.
On a shrinking tail the strict Smyth threshold gives reciprocity, and inversion without fixed roots gives even degree \(d\).
The fourth-power test excludes a common root of \(X,Y\) in C345 v953 since the corresponding conjugates would have ratio \(-1\) or \(\pm i\).
For \(i\ne j\), the two orders give the factor \(\zeta^{i-j}+\zeta^{j-i}\), integral for even \(i+j\) and equal to \(\pm\sqrt2\) otherwise.
This gives integral even \(U\) and integral odd \(V\ne0\), with \(U(0)=1\), \(\deg U=2d>\deg V\).
The full product for the two values \(\pm\sqrt2\) has measure \(4m(P)>0\) tending to zero.
A bounded subsequence of the infima in C345 v953 (9) would satisfy the second test of its Theorem 1 by choosing heights at most one above the respective infima.
Its prescribed shape would require \(s\ne0\) by the degrees and then \(b=d\), impossible by parity.
The translations in (2) are among these nonsingular integral changes.
Thus \(m(W)\) diverges along any such sequence, with no assertion that the sequence exists.

### Uniform gap and exact zero

Coprimality over \(\mathbb Q\) rules out two vanishing constants, and nonconstancy of the ratio rules out a zero row after a unimodular change.
Sending the constants to \((g,0)\), \(g>0\), changes \(W\) only by a sign.
Jensen at \(z=0\) gives \(m(W)\ge\log g+m(V)\ge\log g\) for the new pair.
Below \(\log2\) we therefore have \(g=1\), and (2) gives an absolute height bound after a further unimodular shear.

For this pair \(V/U\) is an integral series with reduced denominator \(U\).
In C345 v953 (4), truncating \(O(0)U/O\) starts with one and multiplication through each truncation gives the coefficients of \(O(0)V/O\).
The sum of both squared norms is at most \(2e^{2H_0}\) at every length when the joint height is at most \(H_0\).
Thus C934 v12 (2) on the point torus applies with \(H_0+\tfrac12\log2\).
A single product works for both entries and a signed Laurent unit makes it a monic cyclotomic product \(C\).
Its measure is zero.
If the two integral lengths are at most \(L\), the nonzero \(C(z)C(w)W\) has at most \(K_0=2L^2\) terms, with \(L\) enlarged to an integer.
C345 v163 applies to this entire two-variable polynomial with any content or repeated factors.
Taking \(\delta=\min(\log2,c/(K_0^4\log(2K_0)))\) with its absolute \(c\) proves the stated implication.

For classification it is the identity in C345 v953 (8) that is needed.
Set \(q=m(V)\), \(\Phi(y)=m(U-yV)\) and let \(\nu\) be the law of \(U/V\) on the circle.
Factoring \(V(w)\) from \(W(z,w)\) off finitely many poles and integrating gives
\[
 m(W)=q+\int\Phi\,d\nu .
\]
Integrality gives \(q\ge0\), and the constant term one gives \(\Phi(y)\ge0\) for every complex \(y\).
For \(C(U-yV)\) the constant has modulus one, there are at most \(2L\) terms and its supremum \(M_y\) is at least \(|y|-L\) by a nonzero integer coefficient of \(CV\).
The measurable-set bound in v953 (5) has purely imaginary frequencies and exponent \(1/(2L-1)\), with the monomial case immediate.
It gives \(\Phi(y)\ge\log M_y-O_L(1)\).
The same lower tails and local uniform upper bounds give continuity by truncation, also when a coefficient cancels.
Thus at zero measure \(q=0\) and \(\Phi\) vanishes throughout the bounded support of \(\nu\).
These facts use no prescribed source values, small positive source product, or lower bound on \(b/\deg U\).

A true circle pole would give open arcs of positive mass above arbitrarily large levels.
Coprimality prevents cancellation.
As \(m(V)=0\), its leading coefficient has modulus one and all roots lie in the closed disk.
The first nonzero integer coefficient forces the nonzero roots to have product of moduli at least one.
They would all be on the circle, so \(V=\epsilon z^b\) for \(\epsilon=\pm1\), and the full continuous image is the support.

For \(\deg U\le b\), \(|u_b-\epsilon y|\le1\) on the image by the leading coefficient bound, including zero on a degree drop.
Hence \(|U-u_b z^b|\le1\) on the circle and Parseval leaves only the constant one.
For \(n=\deg U>b\) and every image value \(y\), \(P_y=U-yV\) has leading coefficient \(s=\pm1\) and all roots on the circle by its constant term and zero measure.
The polynomial \(s z^n\overline{P_y(1/\bar z)}\) has the same leading coefficient and roots with multiplicities, so equals \(P_y\).
Subtracting these identities at two distinct image values forces \(n-b=b\).
With \(\gamma=1\) for \(s=1\) and \(\gamma=i\) for \(s=-1\), the relation \(\gamma s=\bar\gamma\) makes \(\gamma(z^{-b}U-u_b)\) real on the circle.
Write \(L(z)=\gamma(z^{-b}U(z)-u_b)\) and let its image interval have midpoint \(c_0\) and length \(\ell>0\).
Every point \(t\) of this interval is \(\gamma(\epsilon y-u_b)\) for an image value \(y\), so \(|L(z)-t|=|P_y(z)|\) on the circle and its mean log is zero.
Average over \(t=c_0+(\ell/4)(w+w^{-1})\) for uniform \(w\) on the circle.
In the opposite order Jensen gives \(\log(\ell/4)\) since the monic quadratic has product of roots one and root sum \(4(L(z)-c_0)/\ell\in[-2,2]\), including double roots at the endpoints.
The bounded positive part and finite iterated mean give integrability of the negative part by Tonelli.
Thus \(\ell=4\).
At the \(2b\) alternating extrema of the extreme frequencies the signed residuals after removing these frequencies and the midpoint are nonpositive and sum to zero by Fourier orthogonality.
All vanish, forcing the residual of degree at most \(b-1\) to vanish identically, also for \(b=1\).
Its constant coefficient gives midpoint zero.
This yields exactly (12), with arbitrary integer middle coefficient.
Conversely the determinant is up to sign \((w^b-z^b)(1-s z^bw^b)\), of measure zero for all three choices of \(s\).
The need for coprimality is visible in \(U=1-z,\ V=z(1-z)\), whose determinant has measure zero but whose common factor persists under every integral basis change.

### Source and review scope

I found the local source evidence sufficient for the uses below.
In particular Hay59, TIFR electronic edition, Part I §1.2, printed pp. 1–4, centered formula (1.2), gives the real log modulus with integrable boundary zeros.
Initial powers are removed before using the center bound.
I used the established results at the scopes recorded in the cited local inputs, without a new audit of the original external proofs or a proof-assistant check.

I checked the selected proved decisions of the six directly cited Claim versions and compared the applicable prior findings with the current arguments.
For C904 v284 and v285, C345 v953, C933 v35 and C934 v12 the bodies before assessment, in UTF-8 with LF through the last prose newline, reproduce the respective earlier review digests.
For C904 v276 the earlier digest is recovered on excluding lines 337–338, outside the sublevel estimate checked here.
I used earlier reviews at the stated input interfaces only.
The present proof gives no uniform bound on the measure of a rank-two relation constructed from an arbitrary input and settles neither alternative for unrestricted total logarithmic Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v289 introduction](../../claims/Yin_C_G0904_v289.md#sparse-multiples-of-polynomials-of-coefficient-rank-two-and-bounded-absolute-mahler-height) | Scope of the rank test, comparison with sparse projections and the alternating example. |
| [Finding](#finding) | [C904 v289 statement](../../claims/Yin_C_G0904_v289.md#statement) | Entire working hash above, all fields and dimensions, factor removal, (1), (2) and the conditional application. |
| [Finding](#finding) | [Infinite places](../../claims/Yin_C_G0904_v289.md#minor) | Independent determinant-one changes, common shifts and minor, finite valuations, kernel over the original field and component support. |
| [Finding](#finding) | [First difference](../../claims/Yin_C_G0904_v289.md#difference) | First bound (4), equal-degree perturbation, logarithmic tails and all slice integrals. |
| [Finding](#finding) | [Nonzero corner](../../claims/Yin_C_G0904_v289.md#corner) | Rank-one residual, the two averaged inequalities, (6), the order of the place estimates and both joint heights. |
| [Finding](#finding) | [Zero corner](../../claims/Yin_C_G0904_v289.md#zero) | Row decomposition, arbitrary normalized representatives, all shifts in (8), (9), both copies and the factor in (10). |
| [Finding](#finding) | [Centers](../../claims/Yin_C_G0904_v289.md#centers) | Exceptional events, intersection sign and probability, (11), opposite translations and finite costs in (3). |
| [Finding](#finding) | [Return to the original supports](../../claims/Yin_C_G0904_v289.md#many) | Two-variable conclusion, simultaneous injectivity, approximation from above, basis changes, lifting and the absolute support bound. |
| [Finding](#finding) | [Integer change](../../claims/Yin_C_G0904_v289.md#determinant) | Scaling and signs, conjugation, rounding, constant term and divergence along shrinking strict records. |
| [Finding](#finding) | [Gap and classification](../../claims/Yin_C_G0904_v289.md#integer-gap) | Unimodular reduction, common completion, absolute threshold, classification and converse for (12). |
| [Finding](#finding) | [C904 v285](../../claims/Yin_C_G0904_v285.md#statement) | Absolute logarithmic height (1), invariances, additivity and nonnegativity. The projection gap is contextual. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | Joint height without cancellation and the uniform count and difference bounds (1)–(3). |
| [Finding](#finding) | [Initial rows](../../claims/Yin_C_G0904_v284.md#rows) | Analytic majorant, prefix ranks, triangular action and the finite minor bound. |
| [Finding](#finding) | [Common translates](../../claims/Yin_C_G0904_v284.md#translates) | Averaged mass, exceptional count, row determinant contradiction and a relation in the given field. |
| [Finding](#finding) | [Components and lifting](../../claims/Yin_C_G0904_v284.md#lifting) | Continuous upper bounds, paths and the two finite sets for injectivity. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | The first inequality of (1) for equal-degree complex polynomials, including its boundary normalization. |
| [Finding](#finding) | [C904 v276](../../claims/Yin_C_G0904_v276.md#sublevel) | The complex sublevel estimate (5), fixed term cap for perturbations and integrability on every finite torus. |
| [Finding](#finding) | [C345 v953](../../claims/Yin_C_G0345_v953.md#statement) | Integral hypotheses, circle normalization and the second test of Theorem 1 for the rotations. |
| [Finding](#finding) | [Common multiplier](../../claims/Yin_C_G0345_v953.md#short) | Equation (4) for a coprime normalized pair and a single measure-zero multiplier. |
| [Finding](#finding) | [Integral changes](../../claims/Yin_C_G0345_v953.md#translate) | The bounded-height branch of the reduction, including a nonunit determinant. |
| [Finding](#finding) | [Image estimates](../../claims/Yin_C_G0345_v953.md#measure) | Bounds (5)–(6) for arbitrary complex levels, continuity and the log moment. |
| [Finding](#finding) | [Determinant identity](../../claims/Yin_C_G0345_v953.md#energy) | The equality and lower bound in (8) separated from the limiting estimate in the pencil argument. |
| [Finding](#finding) | [Zero determinant measure](../../claims/Yin_C_G0345_v953.md#equality) | Exclusion of poles, both degree cases, reversal with both signs and the alternating values. |
| [Finding](#finding) | [Four rotations](../../claims/Yin_C_G0345_v953.md#rotations) | Integral pair, parity, coprimality, positive product measure and the infimum in (9). |
| [Finding](#finding) | [C345 v163](../../claims/Yin_C_G0345_v163.md#statement) | The absolute support gap (1) on the completed integral polynomial in two variables. |
| [Finding](#finding) | [Relative heights](../../claims/Yin_C_G0345_v163.md#fiber) | Finite relative orbit and the bound for a horizontal factor. |
| [Finding](#finding) | [Residue compression](../../claims/Yin_C_G0345_v163.md#compression) | Distinct terms and the width and coprimality inputs for the reverse comparison. |
| [Finding](#finding) | [Support descent](../../claims/Yin_C_G0345_v163.md#induction) | Uniform error absorption and the smaller top row with its content intact. |
| [Finding](#finding) | [Several variables](../../claims/Yin_C_G0345_v163.md#variables) | Separation, uniform negative tails and transfer of the gap to a positive limit. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2), multiplicities, real log modulus, unit-circle zeros and the slice lower bounds. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorization and coefficient norms in the complex case. The integer separation step is unused. |
| [Finding](#finding) | [C147 v203](../../claims/Yin_C_G0147_v203.md#shifts) | Box covering and the disjoint captures in (2) for mass at most two. |
| [Finding](#finding) | [C934 v12](../../claims/Yin_C_G0934_v12.md#statement) | All finite minima for the integral series on the point torus and common product (2). |
| [Finding](#finding) | [Integral pair](../../claims/Yin_C_G0934_v12.md#proof) | Short pair and preservation of the ratio in the Laurent ring. |
| [Finding](#finding) | [Primitive factors](../../claims/Yin_C_G0934_v12.md#projection) | Detection of positive measure, using the identity projection in one variable. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0934_v12.md#relation) | Bounded characters with all twists one and the primitive kernel relation. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0934_v12.md#termination) | Decreasing rank, bounded lengths and removal of the multiplier content. |
| [Finding](#finding) | [C345 v236](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on codimension at least two with all multiplicative twists one. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict minimality, reciprocity, parity and norm descent for powers. |
| [Finding](#finding) | [C345 v172](../../claims/Yin_C_G0345_v172.md#disk) | Energy of a compactly supported signed measure of mass zero for the pencil estimate. |
| [Finding](#finding) | [C855 v7](../../claims/Yin_C_G0855_v7.md#sources) | FMT24 Remark 3 after Corollary 5 and the sign of the kernel. |
| [Finding](#finding) | [C345 v156 grid](../../claims/Yin_C_G0345_v156.md#grid) | Gauss norm on the full fiber and the upper limit for the clipped logarithm. |
| [Finding](#finding) | [Horizontal components](../../claims/Yin_C_G0345_v156.md#horizontal) | Exclusion of finitely many projections for a fixed curve and rational cyclotomic factorization. |
| [Finding](#finding) | [C345 v161](../../claims/Yin_C_G0345_v161.md#statement) | Lower comparison in (1) at a prime greater than the positive width. |
| [Finding](#finding) | [Orbit product](../../claims/Yin_C_G0345_v161.md#norm) | Separation, averaging over all preimages and the binomial case. |
| [Finding](#finding) | [Regularization](../../claims/Yin_C_G0345_v161.md#layers) | Dependence on fiber width in the derivative and integrated sublevel estimate. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total logarithmic measure, monomials and zeros. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Lawton's theorem as reported in Theorem 14, for the fixed polynomial limit in the earlier pencil argument. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Finite local weights and the distinction between absolute height of a number and total measure. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, printed p. 556, for purely imaginary frequencies and the relative length of the sublevel set. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | Version 2, Theorem 2, univariate positive gap for a fixed term bound in the earlier pencil proof. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Published inspection and the scope of the coefficient lemma qualification. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold on a monic irreducible nonzero record. |
| [Finding](#finding) | [AD07 U001](../literature/AD07/Yin_U001.md#theorem-1-3) | Unconditional relative height theorem with the relative degree in the denominator. |
| [Finding](#finding) | [Quadratic base](../literature/AD07/Yin_U001.md#rational-base) | Fixed discriminant five and at most a factor two in relative degree in C345 v163. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#bil97-u001) | Published edition, printed pp. 474–475, scope of Theorem 5.1(a). |
| [Finding](#finding) | [Maximal torsion subvarieties](../literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | Finiteness on a fixed curve other than a torsion translate. |
| [Finding](#finding) | [R2222](Yin_R_G2222_v1.md#finding) | C904 v285 place weights, scalar cancellation and normalized reductions. |
| [Finding](#finding) | [R2223](Yin_R_G2223_v1.md#finding) | C904 v285 field extension, product formula and multiplicativity. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | C904 v284 complex denominator, initial rows, common translates and lifting before the new changes of basis. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | C917 v5 first coefficient inequality with equal degrees and boundary zeros. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | C904 v276 translation induction and integrated lower tails. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | C904 v276 complex coefficient normalization and scope of the separate attribution note. |
| [Finding](#finding) | [R2112](Yin_R_G2112_v1.md#finding) | C345 v953 common multiplier, second height test, determinant identity, continuity, zero classification and rotation limit. |
| [Finding](#finding) | [R562 v163](Yin_R_G0562_v163.md#whole-proof) | C345 v163 relative heights, uniform positive gap and multivariate limit. |
| [Finding](#finding) | [R562 v163 second finding](Yin_R_G0562_v163.md#second-whole-proof) | C345 v163 independent comparison of the reverse error, descent and positive limit. |
| [Finding](#finding) | [R1948](Yin_R_G1948_v1.md#finding) | C934 v12 reduction, common product and coefficient lengths in (2). |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | C933 v35 strict records and the degree-preserving power argument. |
