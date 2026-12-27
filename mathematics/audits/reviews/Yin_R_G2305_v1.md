---
author: Yin
---

# Independent review of the transfer from finite Gram determinants to logarithmic means

## Finding

At 2026-12-27T11:37 UTC I found no mathematical gap in (1) through (9) of [C933 v180](../../claims/Yin_C_G0933_v180.md#statement).
The deductions (10) and (11) are valid given the first bound of v178 (A), and (12) is valid given v178 (1) under the stated smallness hypothesis on the short determinant.
These conclusions include the stated finite cost versions of (10) and (12).
I checked the arithmetic implications conditionally and make no assessment of the proof of v178 or of Task completion.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed inputs, the original question, the review limits and the main agent's startup information.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld, without proposer discussion, prior verdicts or defenses.
I then compared the relevant decisions and findings for v35, v169, v176 and v177 and the cited source evidence with the uses below.

I checked all 14,347 bytes of `mathematics/claims/Yin_C_G0933_v180.md` at SHA-256 `2EC1F7A5E5F524A3416CF109490A64FC362F3210FB9119E613E1CC357A7F3B98`.
The arithmetic input was `mathematics/claims/Yin_C_G0933_v178.md` at SHA-256 `EEFDC7F45247511A64CD709D9BE39318490CE226C860CC99201BC7BEB4D74E53`.
The original 29,896 bytes of v178 still matched that digest after the file grew during review.
I used only the specified mathematical interfaces of those bytes and excluded all later additions and the separate review.

### A single positive density and the displacement estimate

Reality and reciprocity pair every exterior occurrence with an occurrence at its inverse conjugate.
The constant term excludes zero, and reflection gives identical interior pairs of total depth \(2\mu\) together with the original circle singletons.
Conjugation matches the groups even with repetitions.
In the constrained minimization of v176 a positive common displacement gives a finite competitor, the series gives \(A\ge0\), and the linear cost bounds all displacements on a sublevel set.
At a circle limit the diagonal term diverges while every other term is bounded below by \(-\log 2\).
Thus compactness gives a minimum with all points interior, including when \(\mu=0\).

The coordinate derivative is \(d+t-\sum_j H_{ij}\), counting both occurrences on the diagonal.
Tied coordinates have equal derivatives by equality of the points or by conjugation of the full list.
The row sum is at most \(d+t\) and equals it for \(s_i>0\).
A nearest point \(b_i\) to \(z\) gives \(|1-\bar b_j b_i|\le2|z-b_j|\), hence \(K_{b_j}(z)\le4H_{ij}\).
Each kernel is continuous, strictly positive and of Haar mean one.
Their average has supremum at most \(4(1+t/d)\) and a positive minimum for each fixed list.
Fixing the minimizer for \(P,t\) fixes this probability density simultaneously for every \(s\), family, choice of weights, exponent and admissible observation length.

In the series for \(H_{ij}-1\), weighting the rows by \(s_i\) gives \(t\sigma=2\operatorname{Re}\sum_{m\ge1}\overline{v_m}u_m\).
All series here converge absolutely for the fixed interior list.
Summing \(\sum_{m\ge1}m x^m=x/(1-x)^2\) at \(x=\bar b_i b_j\) before taking moduli gives the denominator \(|1-x|^2\).
Since \(0\le s_j\le0.04\), one has \(s_j|x|\le1-e^{-2s_j}\le1-|x|^2\).
This bounds \(\sum m|v_m|^2\) by \(\sum_{i,j}s_i H_{ij}=(d+t)\sigma\) at the original minimum.
Cauchy–Schwarz with \(\sum |u_m|^2/m=dA\) gives \(t^2\sigma^2\le4dA(d+t)\sigma\).
For positive \(\sigma\) the resulting coefficient \(4(1+d/t)\) in the bound for \(t\sigma/d\) is at most \(4.04\), and at zero the bound follows from \(A\ge0\).

### Both sides of the finite determinant estimate

For a degree \(d\) monic polynomial the remainder matrix has the form \([I_d\ C_0]\).
The shift columns are the block column with blocks \(-C_0,I_{s-d}\) times a unit upper triangular matrix, since the remainders vanish and the bottom block is triangular by monicity.
Their Gram determinant is \(\det(I+C_0^*C_0)=\det(I+C_0C_0^*)\) by block elimination.
This verifies the conventions of v169 and v178, including \(\gamma_s=\log\Gamma_s\) and the empty determinant.

For distinct interior points \(V_s\) has rank \(d\) and annihilates the shift columns of \(N_b\).
The orthogonal projection in v180 therefore has the stated range and \(V_s B=V_d\).
Projecting the first \(d\) columns of the unit triangular concatenation leaves its determinant unchanged and splits the squared volume into \(D_s(N_b)\) and \(|\det V_d|^2/\det(V_sV_s^*)\).
The infinite geometric matrix exceeds the finite one in positive semidefinite order by a convergent sum of outer products.
Conjugating by the inverse square root of the finite matrix gives eigenvalues at least one, justifying determinant comparison.

After clearing all denominators, alternation forces both Vandermonde factors, which exhaust the degree bound \(d-1\) in each variable.
In the geometric expansion the least surviving total row degree is \(d(d-1)/2\), and summing the permutations of \(0,\ldots,d-1\) gives the two Vandermonde determinants in the same order.
The clearing factor has constant term one, fixing the multiplier and sign.
The specialized product in the denominator has positive diagonal factors and conjugate off-diagonal pairs, so its logarithm is \(-dA\).
This yields (5), and continuity of the shift Gram determinant and the energy extends the bound across collisions without division by a vanishing Vandermonde.

On the circle \(|P|=e^\mu|D_w|\) and \(|D_b|=|N_b|\).
With \(r=e^{-s_i}\) and \(v=\bar w_i z\), the difference \(|1-rv|^2-r|1-v|^2=(1-r)(1-r|v|^2)\) is nonnegative.
Integrating squared moduli after multiplication by any polynomial of degree below \(s-d\) compares the Gram forms by the factor \(e^{2\mu+\sigma}\), raised to \(s-d\) in the determinant.
For the descending orthogonalization at shift \(j\), factoring out \(X^j\) leaves exactly the multipliers \(W(0)=1\) of degree below \(s-d-j\).
Reversing \(W\) gives a monic polynomial of equal boundary modulus, so \(m(W)\ge0\).
The circle formula and concavity give \(\log\|PW\|_2\ge\mu+m(W)\), including boundary zeros.
Multiplying squared distances gives the lower factor \(e^{2(s-d)\mu}\).
Subtracting its logarithm and dividing by \(d\) proves the remaining bounds in (1), with \(\gamma_d=0\).

### Products, entropy and finite observations

Shifting \(F_j\) by a Laurent monomial preserves \(J\) since \(\prod_i|\beta_i|=1\), and gives an ordinary polynomial \(G_j\) of degree \(n_j=\operatorname{span}(F_j)\).
For an exterior occurrence, \(|G_j^\#(1/\bar\beta_i)|=|G_j(\beta_i)|/|\beta_i|^{n_j}\), and on the circle \(|G_j^\#|=|G_j|=|F_j|\).
The pointwise evaluation bound of v177 follows from the interior Poisson majorant applied at \(rw_i\) to the polynomial dilated by \(1/r\), then at \(rz\) to its reversal, with \(r=e^{-s_i/2}<1\).
The boundary factor is \(r^{-n_j}\) and the two kernels compose to evaluation of the Poisson extension at \(r^2w_i=b_i\).
At \(s_i=0\) the point is already interior and the ordinary majorant applies.
The majorant follows by reflecting interior factors, since \(|1-\bar a x|^2-|x-a|^2=(1-|x|^2)(1-|a|^2)\).
Circle zeros contribute locally integrable logarithms and the kernels used in the integrations are bounded for each fixed positive displacement.

Thus (8) of v177 charges \(n_j\mu/d+n_j\sigma/(2d)\) against \(\log J(F_j)/d\).
The mean of \(\log|D_b|\) under the same density is \(d^{-1}\sum_{i,j}\log|1-\bar b_i b_j|=-A\) by the Poisson formula.
The factor comparison bounds the mean of \(\log|P|\) above by \(\mu+\sigma/2-A\).
Subtracting after averaging the numerators gives precisely (2), including zero weights and span zero.
Positivity of every \(J(F_j)\) makes \(R\) finite, and \(Y\) is finite and positive almost everywhere with integrable logarithm.
The finite set of exceptional zeros of the numerators and denominator has Haar measure zero.

By (1), \(\gamma_s\le(1+5(s-d)/t)A\).
Substitution of \(\sigma\le5dA/t\) in (2) leaves \((1-5(n+d)/(2t))A\) in addition to \(U\).
Under \(t\ge5(n+d)/2\) the multiplier \(1-5(n+d)/(2t)\) is nonnegative, so replacing \(A\) by the corresponding lower bound in terms of \(\gamma_s\) proves (6) even at equality.
Concavity for \(Y^p/\phi\) gives \(p\log\|Y\|_p\ge p\int\phi\log Y\,d\nu-E\) whenever the moment is finite.
The bound \(E\le\log\|\phi\|_\infty\) gives (3) for every finite \(p>0\), including \(p<1\).
An infinite moment satisfies the inequality directly, and the essential supremum dominates the weighted geometric mean.

For (4) I checked the unrestricted span estimate (9) of v177 throughout its range (5).
The positive definite real shift Gram matrix gives squared evaluation norm \(L\rho_L\) by duality, with \(L-d\) columns and normalization \(1/L\).
Thus each nonzero \(F_j\) has strictly positive finite cost.
For the displaced polynomial the reversed length \(L\) truncations of \(g=Q/D_b\), \(\deg Q<d\), annihilate the \(L-d\) shifts since they extract coefficients of \(Q\) at indices \(d,\ldots,L-1\).
Reality of \(D_b\) and recovery of \(Q\) from the first \(d\) coefficients give exactly the full orthogonal complement.

The normalized geometric kernels multiplied by the preceding Blaschke factors form an orthonormal basis by evaluation at each successive zero, including repetitions.
Their squared moduli sum to \(\sum K_{b_i}\), with maximum \(M\le4(d+t)\le L/64\).
Differentiating \(\Theta\overline{zg}\) on the circle and using its analytic reversed numerator gives the moment bound \(\sum_{j\ge0}(j+1)|g_j|^2\le M\|g\|_2^2\).
The shifted Taylor tail has numerator of degree below \(d\) over \(D_b\) and squared norm at most \((M/L)\|g\|_2^2\).
For \(x=M/L\) the complementary squared evaluation norm divided by \(L\) is at most \(x(1+\sqrt x)^2/(1-x)<1/2\), unchanged under reversal with conjugated argument.
Subtracting from the full evaluation norm squared \(L\) and using the factor comparison gives \(\rho_L\ge e^{-2\mu-\sigma}/(2|D_b|^2)\).
Concavity for \(|F_j/D_b|^2/\phi\) now gives v177 (9).
Taking the weighted half sum costs \((E+\log 2)/2\) and \((n+d)\sigma/(2d)\), yielding (4) with the constant \(8\) and only the stated mean span constraint.

### Growth and the variable exponent

When \(n/s\) is bounded and \(t/s\to\infty\), both lower restrictions on \(t\) hold eventually and \(a=1-O((s+n)/t)\).
Thus the lower bound in (7) gives \(a\gamma_s\ge(1-o(1))T\), even if \(\gamma_s/T\) is unbounded.
For finite varying \(p\), the hypothesis implies \(pT\to\infty\) because \(\log(2s/d)\ge\log 2\).
With \(t=s\exp(\sqrt{pT})\) the entropy loss divided by \(T\) is bounded by
\[
 \frac{\log(8s/d)}{pT}+\frac1{\sqrt{pT}}\longrightarrow0 .
\]
For fixed finite \(p>0\) the choice with \(\sqrt T\) gives the same limit by (7), and at infinity the loss vanishes.
The weighted logarithmic mean needs only (6) and \(t/s\to\infty\).
For \(L/s\to\infty\) the minimum of \(s\exp(\sqrt T)\) and \(L/512\) still has diverging ratio to \(s\), and the logarithmic cost in (4) is \(O(\log(2s/d)+\sqrt T)=o(T)\).
These estimates are uniform at the stated scales for a fixed bound on \(n/s\).
For integral nonmultiples and integral irreducible \(P\), the shifted polynomial has a nonzero integral resultant with monic \(P\), so every \(J(F_j)\ge1\) and \(R\ge0\).

### The arithmetic implications

On shrinking strict records, a zero root or a positive-measure factor of smaller degree would give a lower-degree competitor.
The leading coefficient and the modulus of the constant coefficient equal one eventually by the root formula below \(\log 2\).
Additivity and nonnegativity on integral factors therefore give irreducibility.
Smyth's strict threshold gives reciprocity on this tail, and inversion has no fixed root because irreducibility and positive measure exclude \(1\) and \(-1\).
For \(K=\mathbb Q(\alpha)\) and \(D=\mathbb Q(\alpha^e)\), all extensions of an embedding of \(D\) send \(\alpha\) to the same modulus.
Consequently \(m(P)=[D:\mathbb Q(\eta)]m(\eta)\) for \(\eta=\mathrm N_{K/D}\alpha\), with the measure on the right taken on its minimal polynomial.
A proper subfield would give a lower-degree algebraic integer of positive measure at most \(\mu\), contradicting strict decrease even at equality.

For all inputs of the arithmetic section, the unchanged degree gives \(d\) distinct powered conjugates and the same field.
Each list of powered conjugates consists of algebraic integers in inverse pairs, with monic irreducible reciprocal polynomial of constant term one and total measure \(q\mu\).
No circle-root exclusion enters this step.
With even \(k\sim(2B)^{1/3}\), the lengths are integral, \(\mu k^3\to2\) and \(p_S\sim S\log S\sim k^2\log k\).
Thus \(H/d=(k+S)p_S\sim k^4\log k/2\), \(\mu H/d\sim\tau\), and \(\log(2H/d)\sim4\log k=o(\tau)\).
For varying \(p\) at \(s=H,T=\tau\), the ratio \(p\tau/\log(2H/d)\sim pk/4\) diverges under the stated hypothesis.

Given v178 (A), (8) now gives (10) since \(\mu=o(\tau)\), retaining \(-n\mu/d\) and the full \(R\).
Equation (9) gives its finite version when \(L/H\to\infty\).
For \(n\le(1-\epsilon)H\) the span loss is at most \((1-\epsilon+o(1))\tau\), proving the integral consequence.
For \(p=c/k\) the separate choice \(t=H\log k\) gives \(a\to1\) and entropy loss \((4/c+o(1))\tau\), proving (11) even if \(1-4/c\le0\).
In the comparison of lengths, Voutier gives \(k=O(\log(3d))\) for the nonzero nontorsion root of degree \(d\ge2\).
The bounded-degree coefficient bound forces \(d\to\infty\), so \(H=o(d\log^{10}(3d))\).
For example, \(L=\lceil d\log^6(3d)\rceil\) satisfies \(L/H\to\infty\) and \(L=o(d\log^{10}(3d))\).
The comparison concerns the sufficient length in the cited two-interval estimate and asserts no optimality for that estimate.

For (12) take \(0<\epsilon<1\), since a smaller fixed tolerance covers any larger one.
Under \(\gamma_{d+\ell}(P)=o(\tau)\), v178 (1) with tolerance \(\epsilon/2\) excludes only \(o(S)\) primes from the lower bound \((2-\epsilon/2)\tau\).
The exceptional set depends only on the determinants and the tolerance.
At \(s=N,t=N\log k\), uniformly for \(n_q\le N\), we have \(a=1-O(1/\log k)\) and loss \(O(\log k)/p=o(\tau)\).
Also \((1+n_q/d)q\mu\le\mu H/d+p_S\mu=(1+o(1))\tau\) since \(p_S\mu=O(\log k/k)\).
The margin \(\epsilon\tau/2\) absorbs the remaining errors for every allowed family on every retained prime.
For the finite costs, capping \(t\) at \(L/512\) keeps \(t/N\to\infty\) and the logarithmic loss \(O(\log k)\) when \(L/N\to\infty\).
The same exceptional set works, with a density chosen separately for each \(P_q\).

### Source evidence and limits

The mathematical bodies of v35, v169, v176 and v177 through one terminal newline match the SHA-256 values in R1890, R2294, R2301 and R2302 respectively.
I checked the selected decisions and the independent findings at the record, determinant, minimization and evaluation interfaces.
The later GR13b source note cited in the v177 decision identifies the finite basis with multiplicities in the author copy, Section 2.8, equations (2.17) and (2.18) and Theorem 2.11 on pages 9 and 10.

I used the recorded source inspections without reopening the original papers.
Den09, arXiv:0905.0604v1, Section 1, pages 1–2 supplies the total natural logarithm on Haar probability and the one-variable root formula, including circle zeros.
The height issue recorded there does not enter this normalization.
JT26, arXiv:2610.33631v1, Section 2 supplies the resultant convention made explicit in U001.
I used the inspected Smy71 theorem on printed page 169 at \(e^\mu<\theta_0\) for the nonzero algebraic integer distinct from one.
For the size of the last prime, Ked07, Spring 2007, Theorem 4 on page 3 at modulus one gives the prime number theorem by taking the error exponent greater than one.
For the length comparison, Vou96, arXiv:1211.3110v1, Corollary 2 on page 4 gives \(\mu=d\,h(\alpha)>2/\log^3(3d)\).
I accepted these last two results at the recorded statement scope.

The determinant of the geometric series in the proof of (5) is a form of the classical Cauchy determinant identity.
I verified the full calculation locally.
A precise source locator for that attribution remains to be checked outside the supplied citations.
The estimates give necessary lower bounds and leave open the matching upper comparison on a common sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v180 method](../../claims/Yin_C_G0933_v180.md#origin) | I checked how the comparison uses a common density and which deductions need arithmetic growth. |
| [Finding](#finding) | [v180 statement](../../claims/Yin_C_G0933_v180.md#statement) | I checked all hypotheses and quantifiers in (1) through (4), the weighted data, positivity and both length conditions. |
| [Finding](#finding) | [v180 displacement](../../claims/Yin_C_G0933_v180.md#weights) | I checked the row identity, the weighted square sum at the minimizer, the factor five and the zero displacement case. |
| [Finding](#finding) | [v180 interior determinant](../../claims/Yin_C_G0933_v180.md#series) | I checked the projection, both Vandermonde factors, the infinite matrix bound and the limit at repeated points in (5). |
| [Finding](#finding) | [v180 shift determinant](../../claims/Yin_C_G0933_v180.md#finite) | I checked the squared comparison, descending residuals, reversal and the empty determinant. |
| [Finding](#finding) | [v180 common density](../../claims/Yin_C_G0933_v180.md#transfer) | I checked (2), (6), the moment and essential supremum estimates and the averaged finite costs. |
| [Finding](#finding) | [v180 growth](../../claims/Yin_C_G0933_v180.md#growth) | I checked (7) through (9), variable exponents, uniformity in mean span and the integral resultant floor. |
| [Finding](#finding) | [v180 powers](../../claims/Yin_C_G0933_v180.md#records) | I checked (10) through (12) conditionally, including the two observation scales and the exceptional set. |
| [Finding](#finding) | [v176 displaced list](../../claims/Yin_C_G0933_v176.md#statement) | I matched the groups, total depth, constrained minimum, Poisson normalization and bounds in (2). |
| [Finding](#finding) | [v176 stationarity](../../claims/Yin_C_G0933_v176.md#minimum) | I checked existence, equality on the positive rows, the logarithmic series and the nearest point bound. |
| [Finding](#finding) | [v176 series estimate](../../claims/Yin_C_G0933_v176.md#charge) | I checked the order of summation and the estimate with the minimizing points and all indices. |
| [Finding](#finding) | [v169 Gram convention](../../claims/Yin_C_G0933_v169.md#gram) | I matched the remainder determinant and the normalization of \(\log\Gamma_s\). |
| [Finding](#finding) | [v169 evaluation rows](../../claims/Yin_C_G0933_v169.md#rows) | I checked the Vandermonde quotient for distinct points and its use before the continuity argument. |
| [Finding](#finding) | [v177 inverse Gram form](../../claims/Yin_C_G0933_v177.md#statement) | I matched the shift count, complex input, positive kernel and division by the full length. |
| [Finding](#finding) | [v177 Poisson estimate](../../claims/Yin_C_G0933_v177.md#evaluation) | I checked both displacement cases of (3), the reversal and integrability of the logarithms. |
| [Finding](#finding) | [v177 dual norm](../../claims/Yin_C_G0933_v177.md#upper) | I checked (4) for complex coefficient vectors and a real Gram matrix. |
| [Finding](#finding) | [v177 displaced comparison](../../claims/Yin_C_G0933_v177.md#complement) | I checked (5) and (6), the factor inequality and the full reversed complement. |
| [Finding](#finding) | [v177 moment estimate](../../claims/Yin_C_G0933_v177.md#trace) | I checked the orthonormal basis with repetitions and the sign and weights in the differentiated reversal. |
| [Finding](#finding) | [v177 evaluation after truncation](../../claims/Yin_C_G0933_v177.md#truncate) | I checked the shifted tail and the lower kernel bound for every allowed displacement parameter. |
| [Finding](#finding) | [v177 arbitrary span](../../claims/Yin_C_G0933_v177.md#product) | I checked (8) and (9) with individual spans, the same density, the entropy sign and the factor two. |
| [Finding](#finding) | [v178 arithmetic hypotheses](../../claims/Yin_C_G0933_v178.md#statement) | I matched the assumptions, parameters and conditional use of (A) and (1) at the supplied digest. |
| [Finding](#finding) | [v178 power normalization](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the degree, conjugates, total measure and equality of the two determinants. |
| [Finding](#finding) | [v178 prime scales](../../claims/Yin_C_G0933_v178.md#primes) | I checked the size of the last prime and the exceptional set implication at half the requested tolerance. |
| [Finding](#finding) | [v178 length comparison](../../claims/Yin_C_G0933_v178.md#intervals) | I checked the height normalization and comparison with the sufficient length for the two intervals. |
| [Finding](#finding) | [v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the tail assumptions, irreducibility, reciprocity and the field norm argument for every positive exponent. |
| [Finding](#finding) | [v66 remainder coordinates](../../claims/Yin_C_G0933_v66.md#gram) | I matched the monic kernel basis and the number of shift columns. |
| [Finding](#finding) | [v128 rational model](../../claims/Yin_C_G0933_v128.md#model) | I checked the coefficient norm for rational functions analytic on the closed disk. |
| [Finding](#finding) | [v128 reversal](../../claims/Yin_C_G0933_v128.md#reversal) | I checked the padded numerator of the conjugate reversal. |
| [Finding](#finding) | [v172 Poisson formula](../../claims/Yin_C_G0933_v172.md#fibers) | I checked the factor mean and the derivative of each Blaschke factor. |
| [Finding](#finding) | [C345 v956 majorant](../../claims/Yin_C_G0345_v956.md#radial) | I checked the reflected factors and removal of powers of the variable. |
| [Finding](#finding) | [C917 v5 circle logarithm](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked applicability of the logarithmic expansion up to a circle zero. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the extension counts and measure identity in (17) and (18). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms, Haar probability, the total root formula and integrable circle zeros. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention with multiplicities for the shifted integral numerators. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and positive reciprocity for the records. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope and the endpoint qualification for the coefficient lemma. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used only the prime count at modulus one to check the last prime scale. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the comparison with the earlier observation length. |
| [Finding](#finding) | [GR13b basis attribution](../literature/GR13b/readme.md#finite-basis) | I checked the source identification for the repeated points in the v177 basis. |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selected argument and evidence for the strict record reduction. |
| [Finding](#finding) | [R1890 finding](Yin_R_G1890_v1.md#finding) | I matched the reviewed body, relationship and coverage of the strict minimum and degree descent. |
| [Finding](#finding) | [v169 decision](../../claims/Yin_C_G0933_v169.md#decision-signed-tails) | I checked the selected argument and evidence for the determinant conventions. |
| [Finding](#finding) | [R2294 finding](Yin_R_G2294_v1.md#finding) | I matched the reviewed body, relationship and coverage of the Gram normalization and evaluation rows. |
| [Finding](#finding) | [v176 decision](../../claims/Yin_C_G0933_v176.md#decision-balanced-displacements) | I checked the selected argument and evidence for the constrained minimum and weighted series. |
| [Finding](#finding) | [R2301 finding](Yin_R_G2301_v1.md#finding) | I matched the reviewed body, relationship and coverage of the tied derivatives and the complex series estimate. |
| [Finding](#finding) | [v177 decision](../../claims/Yin_C_G0933_v177.md#decision-finite-displaced-evaluation) | I checked the selected argument and evidence for the range of the evaluation estimates. |
| [Finding](#finding) | [R2302 finding](Yin_R_G2302_v1.md#finding) | I matched the reviewed body, relationship and coverage of the kernel bound and the unrestricted span in (9). |
