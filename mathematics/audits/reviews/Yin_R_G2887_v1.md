---
author: Yin
---

# Independent review of block divisibility and common characters at several lengths

## Finding

At 2026-12-30T13:20 UTC I found no mathematical gap in (2), (3) or (4) of [C1001 v4](../../claims/Yin_C_G1001_v4.md#statement) under their stated hypotheses.
I checked the entire working candidate with SHA-256 `9AA8B5AB464032AEA8F8858BE0BF29A4D62A60707F926A379D1017369893260C`, including the argument in (5)–(19) and the scope of the final sufficient test.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, questions and Task context without proposer dialogue, a defense or a prior review of v4.
I formed my initial findings from the candidate and the mathematical inputs with assessment histories withheld.
I then checked the relevant decisions, earlier findings, source evidence and the exact passages placed after historical decisions in older files.
This finding covers the intermediate Claim only.

### The two orders and the sign of the reading

Inversion moves \(\alpha\) and fixes \(t\), and the quadratic over \(\mathbb Q(t)\) gives extension degree two.
Each trace represents exactly one reciprocal pair.
For a nonreal pair of conjugate traces the quotients by the corresponding \(\delta_i\) are conjugates even if the choices of roots reverse one sign.
A real trace gives one real line, including an imaginary coordinate on the unit circle.
Thus the real metric has dimension \(g\) and counts each selected embedding once.
The recurrence starting at \(1,t\) for \((\alpha^k-\alpha^{-k})/\delta\) gives monic polynomials of degrees \(k-1\).
Since \(p_d=1\), the \(e_h\) are a unit triangular basis change from \(\delta t^{h-1}\).

The ordered difference expands as twice the difference between the mixed sum \(\sum_{j<i}U_jW_i\alpha^{i-j}\) and its image under the inversion automorphism, since \(W(\alpha^{-1})U(\alpha)=0\) and \(W_jU_j=0\).
A partial translate of \(P\) gives \(b_h=\sum_{k>h}p_k\alpha^{k-h}\) as in v1.
The identity \(\iota b_h=-p_h-b_{d-h}\) pairs the two lags \(h,d-h\) with the same \(e_h\), counting \(g\) once.
Writing \(Q=W/P\), the reduction of \(\sum_jU_jq_{j-h}\) modulo two is \(Q(1)-[X^h]P(X)Q(X)Q(X^{-1})\).
The full shifted support lies in the word and the coefficient is symmetric about \(g\).
This gives even paired sums and proves the formula for \(Z_r\) in \(\Lambda'\) for every \(r\ge d\), including \(Q=0\).
The last dual period is \(2m\) because \(e_g/2\) belongs to \(\Lambda'\).
The independent signs given \(W\) therefore give the cosine angle \(\pi a\cdot v_j/m\).

In (5) the bilateral recurrence is the pairing with \(\alpha^hP(\alpha^{-1})-\alpha^{-h}P(\alpha)\).
Negative lags contribute \(-\sum_{k=1}^{d-h}p_{h+k}u_k\) for \(g<h<d\), leaving \(a_{d-h}\) on the positive side.
For \(1\le h\le g\) reciprocity gives \(a_h\), and at \(h=d\) the omitted lag zero vanishes.
This proves the series identity and hence (6) by multiplication, with the central term occurring once at every length.

The original index stays attached to each matrix factor, so the two first superdiagonal sums are invariant under reordering.
Moving \(j\) from after the block to before it changes the contribution of \(i\) to \(2Z\) by \(\epsilon_j W_i(\alpha^{i-j}-\alpha^{j-i})\), regardless of the numerical order of the indices.
This gives the minus sign in (7).
Adjacent swaps add elements of \(\Lambda\) to \(2Z\), so changing the lift by \(m(\Lambda')^*\) preserves the squared phase.
The corresponding unsquared ratio uses a fixed lift and half the exponent.
The factor \(-\epsilon_j\) is invertible modulo \(m\), and subtracting the block origin from the \(d\) separate probe positions preserves consecutiveness.
Appending common letters translates both endpoints by the same prescribed element before the comparison and leaves the original probability laws untouched.

### The trace tests and the discriminant deficit

For the trace order the pairing of the proposed dual vector with \(\delta b(t)\) gives the coefficient of \(X^{g-1}\) in \(fb\bmod S\).
Reversing one monomial list makes the matrix triangular with diagonal one, proving exhaustion of the dual.
The real Gram matrix uses equal weights \(|\delta_i|^2\) on conjugate traces.
This gives \((\operatorname{vol}\Lambda)^2=|P(1)P(-1)|\,|\operatorname{disc}S|\).
At each root \(P'(\beta_i)=\beta_i^{g-1}\delta_i S'(t_i)\).
The inverse root reverses the sign of \(\delta_i\) and cancels the radial factor in the derivative product.
Hence the volume is \(D^g\), the product of the dual denominators is \(\Delta^g\) in modulus and the paired contributions in (8) are \((\beta_i^\ell-\beta_i^{-\ell})f(t_i)/(\delta_i S'(t_i))\).
Their sum is real, with no extra factor of two.

Interpolation at the distinct roots of \(P\) identifies \(\operatorname{Tr}(G(\alpha)/P'(\alpha))\) with the coefficient of \(X^{d-1}\) in \(G\bmod P\).
As for \(S\), the reversed power pairing is unimodular.
This part of C304 needs only distinct roots and works on the order \(O\) even at circle roots.
Multiplication by \(\alpha^{j_0+g-1}\) is an integral automorphism since \(p_0=1\), so every integer starting position gives a basis of \(O\).
The tested element is \(f(t)B(\alpha^{-1})\), which proves (9) over every modulus without dividing by \(f(t)\) modulo \(m\).
A multiple of \(P\), including zero, gives zero at the inverse root.

If \(P\nmid B\), irreducibility at the inverse root gives \(B(\alpha^{-1})\ne0\) and (1) gives \(f(t)\ne0\).
Thus the norm of their product in (9) has modulus at least \(m^d\).
The weighted geometric mean gives \(|N_{F_0/\mathbb Q}f(t)|^{1/g}\le\lambda m\Delta/L_N\).
The norm from \(F\) squares this subfield norm before taking the \(d\)-th root, giving (10) since inversion permutes the embeddings.
The \(d\) translates of \(B\) fit in \(d+s\) coefficients even for \(s=0\).
Expansion in minors and Cauchy–Schwarz bound \(|\det(VY)|\) by the product of the two Gram volumes.
The square Vandermonde contributes \(\Delta^{d/2}\) and all the radial factors together contribute at most \(e^{(d+s-1)\mu}\).
These are the determinant and total measure normalizations in (11).

Reciprocity gives \(\sum_\beta|\log|\beta||=2\mu\) over all roots.
The lag estimate of v1 therefore gives \(L_N\gg d^2/\sqrt{1+2d\mu}\), with inverse pairs giving exactly the determinant convention here.
Before the exponential in (11), the ratio to (10) is bounded by a constant times \(\sqrt{(d+s)(s+1)\Delta(1+2d\mu)}/d^2\).
Using \(s+1\le d+s\) gives (12) with the factor \(e^{-\eta/2}\).
C933 v233 uses the absolute discriminant itself in \(E(P)=\log d-d^{-1}\log|\operatorname{disc}P|=\eta\).
Its (1) covers all the stated irreducible units independently of power degrees.
Consequently \(\log(1/\mu)=o(\eta)\) and \(\log(1+\eta)=o(\eta)\).
For fixed \(0<c<1/2\) the remaining exponential decay \(e^{-(1/2-c)\eta+\mu}\) dominates the entire prefactor uniformly in the block, lift, starting index and modulus.
This proves (2).

### Keeping a common set of lengths

The endpoint count uses real cells of width one and complex squares of side \(1/\sqrt2\).
A nonzero difference inside a half-open cell would have absolute norm below one.
The centered binary radius at \(\beta\) is at most \(r\max(1,|\beta|)^{r-1}/2\), giving the support bound \((4r)^d e^{(r-1)\mu}\) with complex places counted twice.
The affine change to signs preserves cardinality.
Thus \(-\log p(r)\le d\log(4r)+(r-1)\mu=o(r)\) uniformly on the interval.

Before conditioning, the fair bits have pair mean \(1/4\).
The decreasing sequences in the lag sum give \(S_r(b)\ge r\sum_{k=1}^{r-1}b^{2k}\), also for \(b=1\).
Each position accounts for at most four times the sum on the right without the factor \(r\), counting both orientations and both sides.
This gives the deletion bound and conditional martingale increments of modulus at most \(2/r\) about the midpoint of the two bit choices.
The exponential estimate at \(v=\pm r\varepsilon/4\) gives the exponent \(-r\varepsilon^2/8\).
It survives division by \(p(r)\) uniformly for fixed \(\varepsilon>0\).
Boundedness of the normalized sum and \(h/N=o(1)\) give (14), including the geometric mean since each relative error is uniformly small.

The real linear extension in (15) allows a phase on a single word.
Pairing the two independent words on each endpoint gives precisely the squared modulus with the factor \(1/(4m)\) in the individual phase.
The last letter adds \(\epsilon\alpha^r\iota(e)\), so each signed update is translation composed with a phase multiplication.
Their average contracts the norm and \(p(r)\phi_{m,r}\ge p(N)\phi_{m,N}\ge0\).
An identical independent tail has probability \(2^{-(N-r)}\), yielding (16) with the stated direction.
The exponent loss is at most \(h\log 2\le g/4\).

For the finite moment in v1, the absolute value of a tilted cosine square adds \(\sinh^2(tu_i/2)\) to the zero-tilt integrand factor.
Comparing quadratic coefficients gives the single deletion bound with factor \(1/2\), also for complex coefficients by adding real and imaginary parts.
Omitting \(j\) and forcing its digit to vanish supplies a second factor \(1/2\), giving exactly the conditional two-hole probabilities.
At a hole \(j\), the identity \(\beta^jW(\beta^{-1})=0\) gives \(-\sum_{i>j}W_i\beta^{j-i}=\sum_{i<j}W_i\beta^{j-i}\), and inversion handles exterior roots.
Averaging over the common signs kills the cross terms and gives \(\mathbb E_r|Z_r(\beta)|^2\le T_{r,\beta}/4\).
Thus the real trace divided by \(g\) for the operator in (17) is at most \(1+4/4+5/4+o(1)=13/4+o(1)\).
The power \(1/(2g)\) in \(L_A/L_N\) gives the square root of the geometric mean of these eigenvalues.
The same sign average gives (18) since reducing each integer reading to a centered representative can only decrease its square.
The shorter lengths have mean quadratic cost at most four fifths of the threshold, so at least \(h/5\) qualify for each lift and \(N\) qualifies separately.

For Gaussian summation the lattice \(MA^{-1/2}\Lambda\) has covolume \((MD/L_A)^g\) and dual frequencies \(A^{1/2}w/M\).
The shift \(A^{-1/2}Z_N\) gives the required positive phase, with parameter \(\lambda^2\).
Finite support and Gaussian decay justify averaging.
Pairing opposite points retains the full centered sum, and convexity gives the factor \(e^{-g/2}\) since \(\pi\lambda^2=2\) and \(\mathbb E_N\langle Z_N,A^{-1}Z_N\rangle\) is at most \(g/4\).
At scale \(\sqrt2\lambda\) the prefactor grows by \(2^{g/2}\) while the primal terms decrease weakly.
Relative to the retained lower bound the two costs are at most \(e^{-(\pi-1-\log 2)g/2}\) and \(e^{-g/4}\).
Each remaining weighted bias is at most one, giving (19).
Using \(22/7\) and \(2.72\) for the upper bounds on \(\pi\) and \(e\) gives \(43687/9724>2.11^2\) as a lower bound on the limit inferior of the squared base in (19).

A nonzero dual difference at the same index has weighted length at least \(M\sqrt g\,L_N/\Delta\), eventually exceeding the diameter in the \(K_N\) metric.
After removal of zero, the same estimate for a single lift gives \(m\ge L_N/(\lambda\Delta)\to\infty\) at every halving.
The stopping modulus is therefore even and some coordinate is odd.
Both the bias and the set of qualifying lengths depend on \(w/m\).
Multiplication back by \(M/m\) recovers the initial class even in the final coordinate of period \(2M\), ensuring distinctness at a common stop.
Since \(1\le\Delta\), \(D\le\sqrt{2\Delta}e^{\mu/d}\) and \(L_N/\Delta\to\infty\), the initial scale \(L_N/D\) diverges.
The inequalities \(D\ge1\) and \(L_N\le N\) leave \(O(\log d)\) possible stops.
The strict margin \(15.8<16\) and (14) transfer the upper endpoint to every length, and the lower endpoint follows from \(\lambda<1\).
There are at most \(2^h\) subsets of shorter lengths.
Since \(1+20(0.04)+190(0.04)^2>2\), we have \(2^{1+1/20}<2.08<2.11\).
Thus one joint choice of modulus and subset retains at least \(2^g\) distinct new indices eventually, and \(1+h/5\ge g/100\).
This gives (3) for separate conditional laws.

### Conditional variance and the boundary of the test

The integer discriminant and (13) give \(\eta\le\log d\) and \(\mu^{-1}=O((\log d)^3)\).
Hence \(H=O(d(\log d)^4)\) and exactly \(q=d-\lceil H/d\rceil=d-o(d)\) blocks qualify.
Given the stipulated digits and \(I\), membership in \(I\cap J\) is fixed and the remaining digits of \(W,W'\) are conditionally independent copies of the same random vector under the return law.
The suffix can remain dependent on the preceding block in each draw.
Only the digits of \(A_I\) survive subtraction of the prefix readings at \(j\in I\cap J\).
Centering in \([-1/2,1/2)\) resolves both ties identically.
Squared distance modulo one is bounded by the ordinary squared difference of the centered readings, whose conditional mean is twice their conditional variance.
Bounding this by twice the second moment and averaging the disjoint blocks costs at most \(2N\mathbb E_N B_{m,N}(a)/(qm^2)\).
This is at most \(4g/(\pi q)=2/\pi+o(1)\), uniformly for all indices satisfying just the mean bound at \(N\).

The divisibility observation in the last paragraph uses the additional lift condition (1) of the proposed test.
The translated difference has degree at most \(H-1\) when nonzero and coefficients of modulus at most two, so all \(d\) readings in \(I\) allow (2) with \(c=1/4\).
For example, the zero index satisfies the mean bound.
Every nonzero representative of this index belongs to \(m\Lambda^*\) and violates (1) eventually by weighted separation.
The sum in (4) samples only \(I\cap J\).
At the common modulus in (3) at least \(2^g\) eligible indices have expectation strictly below \(0.7\) eventually.
This contradicts the proposed exception count on any subsequence where the lower bound holds.
The proof leaves that lower bound, including control of exact divisibility and small nonzero residues, open.

### Earlier evidence and source scope

I matched the mathematical bodies of C1001 v1, v2 and v3, C933 v233 and v35 and C345 v917 to the hashes in R2876, R2877, R2882, R2817, R1890 and R1583 respectively, using LF and one final newline before assessment history.
I checked the selected decisions and used the findings only at the interfaces below.
In particular the v3 decision covers the conditional implication from its prediction test.
The prediction estimate itself supplies no premise here.
I used C933 v233 (1) at its reviewed scope, without a new recursive audit of its supporting determinant estimates.

The source evidence is adequate for these uses.
Den09, arXiv v1, §1, pages 1–2, gives the total natural logarithm with multiplicities and leading coefficient.
The questioned height normalization is unused.
The Gaussian formula has a local proof by periodization and the scalar transform, with the attribution to Tao09, §3, Exercises 41 and 54 recorded in R1583.
The prime count in the deficit input uses Ked07, spring 2007, Theorem 4 on page 3 at modulus one, where exponent two gives an error smaller than the main term on \((y,2y]\).
I relied on retained source inspections without a new audit of external originals.

For the comparison with the common contract, the coefficient bound \(2\binom ji\) at degree \(j\) and multiplicative measure at most two gives attainment of every bounded-degree minimum.
A failure of the gap forces infinitely many strict drops to zero.
Below \(\log 2\) the extreme coefficients have modulus one after excluding a removable zero root, and additivity excludes a proper factorization by a smaller-degree positive competitor.
After sign normalization the minimizer meets the published Smy71 threshold on page 169 since its root is an algebraic integer other than zero or one and \(e^\mu<\theta_0\) eventually.
This gives reciprocity, and exclusion of \(1,-1\) gives even degree.
For \(L=\mathbb Q(\alpha^n)\) the extensions of each embedding of \(L\) have equal modulus on \(\alpha\), giving \(\mu=[L:\mathbb Q(\gamma)]m(\gamma)\) for \(\gamma=N_{F/L}\alpha\).
A proper subfield would give a lower-degree unit with positive measure at most \(\mu\), contradicting the strict drop even at equality.
Consequently the squared conjugates remain distinct with total measure \(2\mu\) and the original polynomial is a better competitor of the same degree.
This confirms the limit on the use of strict minimality in v4.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1001 v4 statement](../../claims/Yin_C_G1001_v4.md#statement) | I checked the sequence, laws, lift condition and all quantifiers of (2)–(4). |
| [Finding](#finding) | [C1001 v4 context](../../claims/Yin_C_G1001_v4.md#origin) | I distinguished the earlier mathematical inputs and open prediction test from the new assertions. |
| [Finding](#finding) | [C1001 v4 lag coefficients](../../claims/Yin_C_G1001_v4.md#lags) | I checked the signed recurrence, the single middle lag, the formal quotient and invariance modulo \(m\). |
| [Finding](#finding) | [C1001 v4 products](../../claims/Yin_C_G1001_v4.md#order) | I checked the fixed exponents, both endpoints, the sign and factor in (7), the squared phases and the deterministic extension. |
| [Finding](#finding) | [C1001 v4 traces](../../claims/Yin_C_G1001_v4.md#trace) | I checked both embeddings, the unimodular pairing and (9) for every integer starting position. |
| [Finding](#finding) | [C1001 v4 norm estimates](../../claims/Yin_C_G1001_v4.md#norm) | I checked (10)–(13), the zero block and uniformity for each fixed admissible constant. |
| [Finding](#finding) | [C1001 v4 conditional weights](../../claims/Yin_C_G1001_v4.md#weights) | I checked both orientations, deletion, concentration and the uniform relative errors in (14). |
| [Finding](#finding) | [C1001 v4 shorter lengths](../../claims/Yin_C_G1001_v4.md#tails) | I checked the single-word phases, contraction, return comparison and the exponential loss in (15)–(16). |
| [Finding](#finding) | [C1001 v4 second moments](../../claims/Yin_C_G1001_v4.md#choice) | I checked the real trace, determinant cost and number of qualifying lengths in (17)–(18). |
| [Finding](#finding) | [C1001 v4 Gaussian mass](../../claims/Yin_C_G1001_v4.md#mass) | I checked the two scales, the changed threshold, the numerical margin in (19) and distinctness. |
| [Finding](#finding) | [C1001 v4 common subset](../../claims/Yin_C_G1001_v4.md#descent) | I checked preservation under division, both modulus bounds, recovery of the original class and the joint count. |
| [Finding](#finding) | [C1001 v4 resampling](../../claims/Yin_C_G1001_v4.md#variance) | I checked the conditional law, fixed indicators, centering, block count and uniform bound in (4). |
| [Finding](#finding) | [C1001 v4 strict records](../../claims/Yin_C_G1001_v4.md#limits) | I checked the subsequence and exception quantifiers and the extra hypotheses for exact divisibility. |
| [Finding](#finding) | [C1001 v1 word laws](../../claims/Yin_C_G1001_v1.md#statement) | The finite definitions and (1) apply for every length used here. |
| [Finding](#finding) | [C1001 v1 endpoint count](../../claims/Yin_C_G1001_v1.md#endpoints) | I checked the support estimate, matrix convention and mixed sum identity. |
| [Finding](#finding) | [C1001 v1 order basis](../../claims/Yin_C_G1001_v1.md#basis) | I checked the partial translates and inversion formula underlying the signed coordinates. |
| [Finding](#finding) | [C1001 v1 paired coefficients](../../claims/Yin_C_G1001_v1.md#parity) | I checked symmetry modulo two including the central coordinate. |
| [Finding](#finding) | [C1001 v1 trace field](../../claims/Yin_C_G1001_v1.md#packing) | I used only the quadratic extension and real dimension. |
| [Finding](#finding) | [C1001 v1 quotient](../../claims/Yin_C_G1001_v1.md#holes) | I checked the coefficient identity directly at arbitrary length without using its probabilistic frequency bound. |
| [Finding](#finding) | [C1001 v1 finite moment](../../claims/Yin_C_G1001_v1.md#moment) | I checked the two deletion factors and (11) at all selected embeddings. |
| [Finding](#finding) | [C1001 v1 root moduli](../../claims/Yin_C_G1001_v1.md#radii) | I checked (12)–(13) at length equal to the squared degree. |
| [Finding](#finding) | [C1001 v2 characters](../../claims/Yin_C_G1001_v2.md#statement) | I matched the mixed periods, centered residues and meaning of new indices. |
| [Finding](#finding) | [C1001 v2 real lattice](../../claims/Yin_C_G1001_v2.md#coordinates) | I checked the real space, basis, extension of index two and the length-independent derivation of (4). |
| [Finding](#finding) | [C1001 v2 dual lattice](../../claims/Yin_C_G1001_v2.md#discriminant) | I checked (5)–(9), the volume, the numerator parameterization and weighted separation. |
| [Finding](#finding) | [C1001 v2 localization](../../claims/Yin_C_G1001_v2.md#localization) | I checked (10)–(12) for a positive operator dominating the weight and recomputed the two losses. |
| [Finding](#finding) | [C1001 v2 one length](../../claims/Yin_C_G1001_v2.md#new) | I compared the moment inequality and the recovery of indices at a common stopping modulus. |
| [Finding](#finding) | [C1001 v3 first difference](../../claims/Yin_C_G1001_v3.md#phase) | I checked the role of the signed coordinate estimate as background. |
| [Finding](#finding) | [C1001 v3 squares](../../claims/Yin_C_G1001_v3.md#limits) | I checked degree preservation, the doubled measure and the competing polynomial. |
| [Finding](#finding) | [C1001 v3 prediction test](../../claims/Yin_C_G1001_v3.md#test) | I distinguished the proposed bound (9) from its conditional consequence. |
| [Finding](#finding) | [C1001 v3 decision](../../claims/Yin_C_G1001_v3.md#decision-conditional-predictions) | I checked the scope selected for the earlier estimate and test. |
| [Finding](#finding) | [C304 v1 interpolation](../../claims/Yin_C_G0304_v1.md#canonical-trace-defect) | Only the coefficient calculation in (2)–(3) is used, with distinct roots sufficient. |
| [Finding](#finding) | [C933 v233 deficit](../../claims/Yin_C_G0933_v233.md#statement) | I matched (1) to the normalized deficit for all small positive measures of irreducible units. |
| [Finding](#finding) | [C933 v233 uniformity](../../claims/Yin_C_G0933_v233.md#induction) | I checked the absolute thresholds and inclusion of all power degrees in the reviewed estimate. |
| [Finding](#finding) | [C345 v917 Gaussian identity](../../claims/Yin_C_G0345_v917.md#gaussian) | I checked (3) on the real span with the translated lattice and dual scaling. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and the degree of every power. |
| [Finding](#finding) | [C281 v1 support](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | The real and complex cell counts give the constant in the endpoint bound. |
| [Finding](#finding) | [C419 v1 moment](../../claims/Yin_C_G0419_v1.md#original-endpoint-conditioned-exponential-moments) | I checked the original digit law and the tilted product before bounding the deletion terms. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities and possible equality of measures in (17)–(19). |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total measure for the comparison with strict records. |
| [Finding](#finding) | [Den09 U001 conventions](../literature/Den09/Yin_U001.md#mahler-measure) | I used the one-variable natural logarithm in arXiv v1, §1, pages 1–2. |
| [Finding](#finding) | [Smy08 U001 conventions](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the root product, constants and additivity used in the minimum argument. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the published theorem on page 169. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection of pages 169–175 and the unused constant-function endpoint. |
| [Finding](#finding) | [Ked07 U001 prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the statement-level prime count at modulus one in the deficit input. |
| [Finding](#finding) | [JT26 U001 conventions](../literature/JT26/Yin_U001.md#polynomial-conventions) | I matched the monic product convention in the reviewed discriminant argument. |
| [Finding](#finding) | [Tao09 Gaussian attribution](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | The retained attribution identifies §3, Exercise 41 for the scalar transform. |
| [Finding](#finding) | [R2876](Yin_R_G2876_v1.md#finding) | I checked the prior coverage of v1 for the endpoint law, parity, moments and root estimates. |
| [Finding](#finding) | [R2877](Yin_R_G2877_v1.md#finding) | I checked the prior coverage of v2 for the real lattice, separation, Gaussian comparison and descent. |
| [Finding](#finding) | [R2882](Yin_R_G2882_v1.md#finding) | I checked the scope of the v3 comparison, squaring argument and conditional prediction test. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I used the independent coverage of C933 v233 (1) with arbitrary power degrees and absolute constants. |
| [Finding](#finding) | [R1583](Yin_R_G1583_v1.md#finding) | I checked the Gaussian phase, covolume and the recorded attribution to Tao09, §3, Exercise 54. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of the record and power argument alone. |
| [Finding](#finding) | [R543](Yin_R_G0543_v1.md#current-trace-defect-finding) | I checked the scope of the C304 self-review for interpolation and the trace dual. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | I checked the C281 self-review at the norm cell estimate. |
| [Finding](#finding) | [R639](Yin_R_G0639_v1.md#isolated-conditional-gaussian-whole-finding) | I checked the independent coverage of the original finite digit expansion in C419. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the C231 self-review at the relative norm identity. |

## Addendum on the lift condition

At 2026-12-30T13:23 UTC I independently rechecked the [last application of (2) to (4)](../../claims/Yin_C_G1001_v4.md#limits) in C1001 v4 at SHA-256 `7A1984B53479F882243C3E11D7DBA1606C3C655BA8A08F5ADE7C1B4E223E9A01`.
Restoring the two original sentences in place of the three revised sentences in memory reproduced SHA-256 `9AA8B5AB464032AEA8F8858BE0BF29A4D62A60707F926A379D1017369893260C`.
This verifies that the change is confined to that passage.

For a lift satisfying (1), the translated block difference has coefficients of modulus at most two and, when nonzero, degree at most \(H-1\le d\eta/(4\mu)\).
Thus (2) with \(c=1/4\) applies to all \(d\) consecutive readings in \(I\).
The zero index satisfies the mean hypothesis of (4) with zero cost.
Every representative lies in \(m(\Lambda')^*\subseteq m\Lambda^*\), so all its lag readings vanish modulo \(m\) for every block, and weighted separation excludes every nonzero representative from (1) eventually.
The clarification agrees with the [original finding](#finding), which remains applicable in full to the revised candidate with the same bindings.
I found no gap in the revised passage.
The proposed lower bound on strict records remains open.
