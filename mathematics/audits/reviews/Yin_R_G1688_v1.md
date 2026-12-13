---
author: Yin
---

# Independent review of powered coefficient heights and primitive triples from two resultants

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T08:02 UTC I completed an independent review for Yin of [C929 v2](../../claims/Yin_C_G0929_v2.md#statement), SHA-256 `B33AD793C837603F728ED7AA4D1BDE39A7265398765276EE88275CA60C4BD0FD`.
I found no mathematical gap in (1)–(8), the finite comparisons, the two controls or the stated conditional implication.
I recommend acceptance at those scopes.
The assertion needed to produce a growing primitive triple with a fixed fractional saving remains open.
This finding makes no Claim or Task decision.

I reviewed the fixed text as a separate Codex agent outside its development, with no proposer discussion.
I worked from the requested checks, the candidate, its actual mathematical inputs, the source passages and J206, forming my findings before consulting the project proof reviews cited below.
I checked the interfaces directly.
The [single-lift degree problem](../../claims/Yin_C_G0929_v1.md#degree-theorem) supplies no premise here.
The [individual normalization](../../tasks/Yin_T_G0001_v1.md#contract) agrees with the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract) after accounting for content.

### Heights, uniformity and coefficient assumptions

Every power of the unit is still integral and nontorsion.
Positivity also follows from [Kronecker's criterion, MV226, §3](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm), since the minimum has nonzero constant term.
Each embedding of the power field extends \(e_n\) times in characteristic zero.
Thus \(P_{[n]}=Q_n^{e_n}\), \(m(P_{[n]})=n\mu\) and \(h(\alpha^n)=m(Q_n)/d_n=n\mu/d\).
I checked [Smy08 v2, pp. 322–323, (2)–(5)](../literature/Smy08/Yin_U001.md#smy08-height-normalization) for the leading coefficient and division by degree.
The [C231 convention](../../claims/Yin_C_G0231_v1.md#mixed-power-resultant-identities) retains all \(d^2\) ordered differences in the stated order, consistent with the [self-review of C231](Yin_R_G0515_v1.md#current-arithmetic-norm-finding).
An equality of conjugate powers at distinct positive exponents would equate their different heights, also the obstruction in [Mig78, Lemma 1, p. 39-04](../../literature/pdf/Mig78.pdf#page=5).

Write \(u=d_n\) and \(b=N\mu/d\).
If \(u\le B\) and \(b\le1\), every coefficient of \(Q_n\) is at most \(2^B e^B\) in modulus since \(m(Q_n)=u h(\alpha^n)\le B\).
The finite integral list has a positive minimum among the positive heights whenever any occur.
Thus \(b\to0\) forces \(\min_{n\le N}d_n\to\infty\), hence \(d\to\infty\).
In fact \(u\ge2\) always, since a rational unit would be \(\pm1\).

For [C345 v73](../../claims/Yin_C_G0345_v73.md#determinant) use the separable \(Q_n\) and \(r=u+k\).
At a maximizing circle point the value is nonzero.
Dividing by the mutual Vandermonde of the \(k\) approaching nodes leaves normalized derivative rows and determinant modulus \(\sqrt{|\operatorname{disc}Q_n|}\,\|Q_n\|_{\mathbb T}^k\).
The discriminant factor is at least one.
The ordinary rows cost at most \(r^{u/2}\exp((r-1)m(Q_n))\) together and the order-\(j\) row costs \(\sqrt r\binom{r-1}{j}\).
The log binomial costs sum to at most \(k^2\log(er/k)\) by monotonicity of \(s\log(er/s)\) up to \(r\).
Dividing the determinant bound by \(ku\) in logarithms, using \(r\le2u\) and \(\|P_{[n]}\|_{\mathbb T}=\|Q_n\|_{\mathbb T}^{e_n}\), gives exactly (1).
This agrees with [R562 v73](Yin_R_G0562_v73.md#endpoint-height-review).
The estimate requires separability only of the minimum.

With \(k=\lceil\tau u\rceil\) the first term is at most \((\log(2u)/u+2b)/\tau\) and \(0\le k/u-\tau<1/u\).
The first term tends uniformly to zero and the second tends uniformly to \(\tau\log(2e/\tau)\).
Circle integration bounds each coefficient, and monicity gives \(\log H_N\ge0\).
Maximizing before letting \(\tau\downarrow0\) gives \(\log H_N=o(d)\).
This includes \(N\le Cd\) when \(\mu\to0^+\).

For (2) use \(u=d\) throughout and put \(L=\log(2e/a)\).
Eventually \(3\le L\le\log(2d)\) since \(a\to0\) and \(a\ge\log(2d)/d\).
Hence \(dt\ge\sqrt d\), \(t\le k/d\le2t<1\), and \(\log(2e/t)=(L+\log L+\log(2e))/2\le L\).
The two terms together are at most \(3\sqrt{aL}\).
At a [strict record](../../claims/Yin_C_G0904_v82.md#records) any degree drop would give a lower-degree unit of positive measure at most \(\mu\) by [C231, (17)–(18)](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent).
Indeed the norm to the power field has \(n\)-th power \((\alpha^n)^{e_n}\), and multiplying the equal moduli in each fiber gives the measure relation with the residual field index.
Strict minimality excludes this.
The stronger [equal-measure norm](../../claims/Yin_C_G0345_v421.md#norm) kills all torsion ratios first, so that every further power generates the projected field and the residual index is one.
I checked the [later decision in v422](../../claims/Yin_C_G0345_v422.md#decision-all-exponents-count-reviewed), [R562 v541](Yin_R_G0562_v541.md#finding) and [R562 v1725](Yin_R_G0562_v1725.md#finding) at this interface.

In (3) the prime sum is exact for each nonzero integer output, including negative values and units.
A monomial has modulus at most \(H_N^k\), so the collected coefficient length accounts for every term even with varying inputs and dimension.
Both regimes require \(\log\ell(F)=o(d)\), with bounded total degree or, under (2), \(k\sqrt{aL}\to0\).
Then any subproduct with exponents within the actual valuations has logarithm \(o(d)\), giving the eventual strict bound for each fixed \(\eta>0\).
An unrestricted scalar such as \(2^d\) at degree zero would already defeat that inference.
For a rational quotient the height is the log maximum after primitive reduction, zero for zero numerator and nonzero denominator.
The tuple bound requires a common nonzero integral representative with every clearing factor charged.
A height bound of order \(o(d)\) by itself leaves open the ratio of the radical logarithm to the smaller height.
In particular, line 110 does not establish existence of unbounded primitive triples with a fixed fractional saving.

### The square, prime powers and determinant cost

Reciprocity pairs distinct inverses, and none of their positive powers is \(1\) or \(-1\).
The trace recursion follows by multiplication by \(x+x^{-1}\).
For \(u=a,a^{-1}\), each \((u-b)(u-b^{-1})\) equals \(u(a+a^{-1}-b-b^{-1})\).
The two prefactors cancel, giving the square with positive sign.
The Galois action permutes the inverse pairs, and the unsquared trace product is an algebraic integer fixed over \(\mathbb Q\).
A zero factor forces equality up to inversion of the two powered roots by the quadratic with given trace and constant one.
Inversion permutes the original conjugates, contradicting the heights already computed.
This proves (4) including diagonal pairs and repeated images.

Write \(n=p^j b_0\) with \(p\nmid b_0\).
The universal coefficient map for \(p\)-th powers has coordinates \(c_i^p+pH_i(c)\) with integral \(H_i\) by symmetry in the formal roots and reduction modulo \(p\).
It fixes integral inputs modulo \(p\) and improves congruences modulo \(p^s\) by one digit for \(s\ge1\), also for \(p=2\).
Starting at \(P_{[b_0]}\) gives one digit and then \(j\) improvements.
This uses only (3) of [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) and the [coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits), as checked in [R1126](Yin_R_G1126_v1.md#finding) and [R562 v1967](Yin_R_G0562_v1967.md#finding).
For attribution I verified [Mazur–Petrenko, MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) with the integral companion of \(P_{[b_0]}\) and exponent parameter \(j+1\).

Evaluation gives \(d\) factors in \(p^{j+1}\) times the algebraic integers.
Reversal costs \((-1)^{d^2}=1\), and the quotient of their product by \(p^{d(j+1)}\) is rational and integral.
Taking the square root halves the valuation.
This proves (5) at all primes, with no restriction on ramification or residue collisions.
The resultant of the minima enters with exponent \(e_ne_{pn}\), avoiding the [multiplicity error in the survey](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity).

[C926 v13](../../claims/Yin_C_G0926_v13.md#comparison) supplies the absolute determinant convention only.
I checked [HR08, p. 12, (2.3)–(2.4)](../../literature/pdf/HR08.pdf#page=12) and [R1627](Yin_R_G1627_v1.md#finding) for the shifted blocks.
In descending order monic division leaves a unit triangular block and the transpose of multiplication by the second polynomial modulo the first.
A root of multiplicity \(a\) supplies \(a\) copies of the evaluation on the diagonal in its local power basis.
Coprimality of distinct primary factors therefore gives the signed root product used here.
At most \((2d)!\) terms of size \(H_{pn}^{2d}\) give (6), with the lower bound from positivity and (5).
The logarithmic cost is \(O(d\log d)+2d\log H_{pn}=o(d^2)\) under \(pn\mu/d\to0\).
No fixed-prime restriction is needed and the determinant has growing degree, outside the bounded-degree consequence of (3).

### Primitive reduction and the radical

For distinct primes at a common exponent the raw gcd is \(G_0^2\), unchanged by including the difference.
After division the prime exponents of the roots are the two opposite positive parts of their valuation difference.
Equal roots give zero difference and are excluded.
Otherwise \(1\le x<y\), \(y\ge2\) and \(\gcd(x,y)=1\) give pairwise coprimality in (7).
For a check with collisions take \(P=X^4-4X^2+1\).
The unit \(\sqrt{2+\sqrt3}\) has degree four since a square root in \(\mathbb Q(\sqrt3)\) would have rational part with square \(1/2\) or \(3/2\).
At \(n=2\) the powered quadratic of trace \(4\) occurs twice, and at \(2p\) the traces for \(p=2,3\) are \(14,52\), each again doubled.
Thus \(U_{2,2}=10^4\), \(U_{3,2}=48^4\) and \(G_0=2^4\).
The valuation at two attains (5) and the gcd removes it entirely.

Since \(\gcd(xy,W)=1\), the radical factors as stated, and \(\gcd(y-x,y+x)\) divides two.
The prime two must count only once if both roots are odd.
Exponentiating the saving gives \(\operatorname{rad}(W)\le y^{2-2\eta}/\operatorname{rad}(xy)\).
Multiplication by the positive factors and substitution of \(W=y^2(1-x^2/y^2)\) give both directions of (8).
Separation of \(x/y\) from one then forces \(W/\operatorname{rad}(W)\gg y^{2\eta}\) for fixed \(\eta\), with no such uniform replacement of the separation factor near one.
For sorted positive coprime summands, \(v-(v-2)_+=\min(v,2)\le2\mathbf1_{v>0}\) at \(v=v_\ell(bc)\).
Hence \(2\log\operatorname{rad}(abc)\ge2\log\operatorname{rad}(a)+2\log c-\log2-E\) using \(b\ge c/2\).
The necessary bound on \(E\) follows with exactly the stated sign and constant, including \(a=1\).

### Exact calibration and J206

I matched the coefficients visually to [McM02, published Table 6, p. 180, row 1](../literature/McM02/Yin_U002.md#small-canonical-spectrum).
Only the input identification is used.
For [C928 v2](../../claims/Yin_C_G0928_v2.md#example) I expanded the lift and checked the seven values in the printed order as
\(-1,3/32,-1,3,-1,-1,3275389/60466176\).
The sign changes give four simple interior traces and one in \((2,73/36)\).
Modulo two the quintic has no linear divisor and remainder \(t\) modulo the unique irreducible quadratic, proving irreducibility.
An interior real embedding makes the quadratic discriminant negative, giving degree ten for the lift.
The only exterior root is \(e^\mu\), with \(2+\mu^2\le2\cosh\mu<2+1/36\).
Every embedding fixing its \(n\)-th power fixes it by uniqueness of the modulus, so the degree stays ten and the full measure at ten is \(10\mu\).
These checks agree with [R1672](Yin_R_G1672_v1.md#finding).

I read the complete [J206 record](../../computations/programs/Yin_J_G0206/readme.md) and [native program](../../computations/programs/Yin_J_G0206/verify.py).
Their respective SHA-256 values were `945A8870D34E0763D34D0F65A7381CBB48561497D39B81AD6FC356871EE09D22` and `DDA35ED1EE781D71EE44F10C2A7CAEF16DF3CB7304DD08778E1540B14FF26428`.
I ran the recorded command and its `-O` variant with Python 3.13.15.
Both returned the stated results.
J206 attributes both algorithms to the same delegate.
The explicit `reproduction` anchor and the heading on lines 27–28 of that record yield the same fragment under the repository checker.
I bind the reproduction instructions through the whole record at its inspected hash and the code separately.
The candidate's links to the methods, radicals and results are unambiguous.

* The binomial indices \(5+k-2j\) check the trace lift against the descending input.
  The reversed-polynomial logarithmic derivative gives the implemented recurrence with the \(k a_k\) term zero past ten.
  The largest required sum index is \(10\cdot3\cdot10=300\).
  The inverse recurrence uses \(T_{nj}\) and checks each division by the coefficient index.
  [Mas12, p. 2, Problem 7(a)](../literature/Mas12/readme.md#newton-identity-selected-attribution) identifies Newton's identities through degree ten.
  The formal derivative supplies the rest.
  Exact rational elimination on the twenty shifted rows preserves the determinant with the tracked swap signs and pivot product.
* The last coordinate in `times_t` multiplies the negated lower coefficients of the monic quintic in ascending order.
  The recurrence and successive shifts thus give the columns for multiplication by \(C_k\).
  The two Kronecker terms access the stored columns by column then row index and include all 25 ordered basis pairs.
  Evaluation on the five simple trace roots diagonalizes these operators.
  Each Euclidean subtraction and swap reverses the determinant sign and decreases the absolute lower entry until zero, including with a negative divisor.
  Squaring the determinant agrees with the first product by (4), which was proved independently of J206.
  The program checks positivity, the prime-power floors, coprimality after reduction and the primitive identity before comparing with the stored expectations.
* Trial division exhausts every divisor through the changing residual square root, tests every returned prime through its own integer square root and reconstructs the inputs.
  The exponents in \(x,y\) are doubled and those of \(y-x,y+x\) added, with each key used once in the radical.
  Explicit exception checks remain active in optimized mode.

Separately I formed the companion \(M\) of the original \(P\) and computed \(\det(M^{pn}\otimes I_{10}-I_{10}\otimes M^n)\) by fraction-free integer elimination with checked divisions.
Diagonalization on the original ten roots identifies these \(100\)-dimensional determinants with the ordered products without trace folding or power-sum reconstruction.
For \(p=2,3\) in order they were \(1024,59049\) at \(n=1\) and \(938995602346130538496,45891493834752897794924555241\) at \(n=10\).
The corresponding square roots are \(32,243\) and \(30643035136,214223000246829\), with respective prime valuations \(5,5\) and \(10,6\).
At \(n=10\) the valuation at three exceeds its guaranteed floor of five.
The gcds are \(1,49\), so the latter square reduction removes \(49^2\).

At \(n=1\), \(y-x=211\) and \(y+x=5^2\cdot11\).
At \(n=10\) I obtained the following factorizations by division and checked primality and exhaustion of \(ABC\).
\[
\begin{aligned}
x&=2^{10}\cdot29\cdot21059,&y&=3^6\cdot9421\cdot636569,\\
y-x&=461\cdot9511\cdot996967,&y+x&=5\cdot109073\cdot8017609.
\end{aligned}
\]
They give exactly the two reduced pairs and both complete prime lists in J206.
The comparisons are \(69630>59049\) and \(420019552458419291860784274372415775787330>19113491809559724196136841\).
Thus each inequality in (8) fails for every allowed \(\eta\) at each tested index.
No inference about other indices or a shrinking sequence follows.

### Rational and reducible controls

For the monic rational input use \(|q|_q=q^{-1}\).
Reduction of two normalized factors gives a nonzero product over the residue field, proving multiplicativity of the coefficient maximum.
The full list therefore raises each finite maximum to the \(n\)-th power.
It is \(q^{Jn}\) at \(q\) and one elsewhere, even when one of the resultant primes equals \(q\).
The leading coefficient after clearing is \(q^{Jn}\) and some coefficient is a \(q\)-unit, so the resulting polynomial is primitive.
Its measure gains exactly \(Jn\log q\) over the powered archimedean sum, at least \(c d\log2\) if \(n\ge c d\).
This verifies the [C928 denominator interface](../../claims/Yin_C_G0928_v2.md#denominator) and the [Gauss norm calculation](../../claims/Yin_C_G0901_v315.md#slopes).
For attribution see [Fab13b v4, §§2.1–2.2.1, pp. 4–5](../../literature/pdf/Fab13b.pdf#page=5) over \(\mathbb C_q\), where a nonzero normalized reduction cannot vanish on the entire residue field.

The full reciprocal input at power one reads all \(g\) free coefficients for \(X^{2g}P(1/X)=P(X)\).
I checked the following two distinct comparisons.

* [C910 v16](../../claims/Yin_C_G0910_v16.md#filters) uses rational affine observations of combined rank below \(g\) at an integral irreducible degree-preserving center.
  A primitive direction in the kernel preserves the data and the perturbation \(Bq^{-j}W\) has exact denominator \(q^j\) for \(q\nmid B\).
  In the line argument with \(s=d-\deg W\) and \(a=v_q(\operatorname{lc}W)\), the drop at \((j-a)/s\) has size \(s\) and reduced denominator \(s\) along the specified progression.
  One factor would then have denominator at most \(q^{d(a+1)}\), leaving finitely many bounded possibilities, each excluded from recurring by coprimality.
  Uniqueness near a simple circle root forces its nearby root to equal its reciprocal conjugate.
  Root continuity preserves the signature, and the finite set of torsion ratios of degree at most \(d^2\) allows simultaneous exclusion of all power collisions on a tail.
  Subsequent functions of the same observations and common parameters agree, as in [R1668](Yin_R_G1668_v1.md#finding).
  This does not cover additional exact measure data or every small-dimensional nonlinear output.
* [C910 v6](../../claims/Yin_C_G0910_v6.md#range) concerns absolute archimedean lower bounds on all distinct powers through \(\mu_j^{-2}\) for nonintegral monic inputs.
  In the [frequency calculation](../../claims/Yin_C_G0910_v6.md#frequency) the prime above \(H\) forces each simultaneous Fourier hit into one opposite-sign block, yielding at least \(\epsilon^2/(4r_{a,b})\).
  For fixed \(H\), square integrability and \(O_H(m^3)\) overlapping covariances preserve the positive \(m^2\) gain simultaneously.
  The coprime polygon blocks multiply it by \(L\) against losses \(O_H(Lm)\) with the seed fixed.
  The [one-prime perturbation](../../claims/Yin_C_G0910_v5.md#arithmetic) keeps the finite strict inequalities and forces trace irreducibility by the coprime valuation denominator.
  The choice \(H=\lceil4/\mu_0^2\rceil\) precedes amplification and \(\mu_j>\mu_0/2\) gives \(\mu_j^{-2}<H\), so the bound \(B_j+\log(2H)\) suffices for the actual range.
  I compared [R1237](Yin_R_G1237_v1.md#finding) and [R1241](Yin_R_G1241_v1.md#finding) at these steps.
  This construction gives no integrality or local floor at the denominator prime.

For \(P_0\Phi_l\), degree adds \(l-1\) and measure adds zero.
Power \(l\) sends all \(l-1\) new roots to one.
No seed root maps to \(-1\), so evaluation at \(-1\) gives \(2^{l-1}\le(d+1)H_l\).
The common root at one kills \(D_{p,l}\) even for \(p=l\).
For order prime to \(p\), permutation of the primitive roots by \(p\) suffices at every \(n\).
The varying-seed identity preserves these multiplicities.
The fixed-seed control is reducible and \(l\mu/d\to m(P_0)>0\), outside the coefficient limit.

### Source scope and conditional conclusion

Bounded degree and bounded measure give a finite coefficient box also for nonmonic integral polynomials.
A zero infimum of positive logarithmic measures forces infinitely many strict drops of the bounded-degree minimum.
Factorization gives an irreducible attaining factor, since all contributions are nonnegative and a positive one cannot be smaller than the minimum.
Below \(\log2\) nontrivial content, a nonunit leading coefficient and a nonzero constant coefficient of modulus at least two are excluded.
Removing monomials and normalizing the sign therefore gives unit minima as in [C901 v80](../../claims/Yin_C_G0901_v80.md#records) and [R562 v1139](Yin_R_G0562_v1139.md#finding).
I checked [Smy08 v2, §5.1, (15), p. 328](../literature/Smy08/Yin_U002.md#smy08-u002) against the [Smy71 theorem, published p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions).
I accept the established statement here, without re-auditing its proof.
The units exclude \(0,1\), and \(e^\mu<\theta_0\) eventually for the real root \(\theta_0>1\) of \(X^3-X-1\), giving reciprocity.

I checked the [11 December 2026 Ope26m preprint, Appendix A, pp. 96–98](../literature/Ope26m/Yin_U001.md#ope26m-u001) at statement and parameter scope.
For positive coprime integers \(a+b=c\) and real \(\varepsilon>0\), Theorem A.1 states
\[
 c\le\max\left\{\operatorname{tow}_6\big(10^{15}(1+\lceil1/\varepsilon\rceil)\big),\ \operatorname{rad}(abc)^{1+\varepsilon}\right\},
\]
with six iterations of \(x\mapsto2^x\).
Its auxiliary prime is chosen arbitrarily large after fixing the integer data, congruent to one modulo four and exceeding \(2E\) for the appendix's own \(E=1000(1+\lceil1/\varepsilon\rceil)\).
This is the [S12 order of choices](../../strategies/Yin_S_G0012.md#calibration-gates) for the proposed comparison.
Those restrictions concern a separate certificate prime and impose no such restriction on \(p,q\) in (4)–(8).

For a fixed saving along the selected subsequence choose one sufficiently small rational \(0<\varepsilon<\eta/(1-\eta)\).
Then \(C=y^2\to\infty\) crosses the fixed threshold, and the conditional inequality forces \(C\le C^{(1+\varepsilon)(1-\eta)}<C\).
The record-dependent primes and powers need no uniform bound for this implication.
The candidate supplies neither the subsequence with the required saving nor a proof of the conditional source input.
I found no missing source premise for the unconditional deductions.
I have not certified the preprint's proof, any formalization, a general certificate construction or completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0929_v2.md#statement) | All hypotheses and conclusions, including uniformity, (1)–(8), the calibration, controls and conditional scope. |
| [Finding](#finding) | [Powered data](../../claims/Yin_C_G0929_v2.md#powered-coefficients) | Original conjugates, total measure, coefficient maximum and ordered resultant. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0929_v2.md#height) | Embedding counts, minimum powered degree, determinant, ceilings, both limits, constants and strict records. |
| [Finding](#finding) | [Expressions](../../claims/Yin_C_G0929_v2.md#expressions) | Integral length and degree hypotheses, actual prime multiplicities, zero values, rational and projective heights. |
| [Finding](#finding) | [Square](../../claims/Yin_C_G0929_v2.md#square) | All trace pairs, integrality, nonvanishing, all primes, multiplicity, Sylvester sign and cost. |
| [Finding](#finding) | [Primitive triple](../../claims/Yin_C_G0929_v2.md#primitive-triple) | Distinct primes, common power, equality exclusion, raw gcd, positive parts and primitivity. |
| [Finding](#finding) | [Radical](../../claims/Yin_C_G0929_v2.md#radical) | Both directions of (8), overlap at two, separation, near equality and sorted excess bound. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0929_v2.md#example) | Polynomial, power degrees, all four resultants, both reductions and every numerical comparison. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0929_v2.md#controls) | Arbitrary single denominator prime, primitive normalization, rank and archimedean comparisons, cyclotomic multiplicities. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0929_v2.md#limits) | Shrinking records, order of choices, threshold, quantifiers and unsupplied arithmetic hypothesis. |
| [Finding](#finding) | [J206 record](../../computations/programs/Yin_J_G0206/readme.md) | Entire record at the hash above, inputs, attribution and Reproduction section including normal and optimized runs. |
| [Finding](#finding) | [J206 scope](../../computations/programs/Yin_J_G0206/readme.md#scope) | The degree-ten input, two primes and two indices only. |
| [Finding](#finding) | [J206 methods](../../computations/programs/Yin_J_G0206/readme.md#methods) | Logarithmic derivative, powered coefficients, two exact determinants and valuation checks. |
| [Finding](#finding) | [J206 radicals](../../computations/programs/Yin_J_G0206/readme.md#radicals) | Trial division, primality, exponent reconstruction and primitive radical. |
| [Finding](#finding) | [J206 results](../../computations/programs/Yin_J_G0206/readme.md#results) | Complete square roots, prime lists, gcds, reduced pairs, radicals and largest entries. |
| [Finding](#finding) | [J206 native code](../../computations/programs/Yin_J_G0206/verify.py) | Entire inspected program at the hash above, inputs, algorithms, checks, expected values and actual output. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#mixed-power-resultant-identities) | Order, sign and full original multiplicity convention. |
| [Finding](#finding) | [C345 v73](../../claims/Yin_C_G0345_v73.md#determinant) | Finite circle estimate for each separable monic integral minimum. |
| [Finding](#finding) | [C904 v82](../../claims/Yin_C_G0904_v82.md#records) | Degree preservation on the original strict record. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient congruence (3) on full lists for every positive exponent. |
| [Finding](#finding) | [C926 v13](../../claims/Yin_C_G0926_v13.md#comparison) | Equal-degree absolute Sylvester determinant convention. |
| [Finding](#finding) | [C928 v2 example](../../claims/Yin_C_G0928_v2.md#example) | Trace lift, irreducibility, degree and strict measure bound. |
| [Finding](#finding) | [C928 v2 denominator](../../claims/Yin_C_G0928_v2.md#denominator) | Local coefficient maximum and exact single-prime denominator. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#filters) | Deficient rational observations and subsequent functions of the same data. |
| [Finding](#finding) | [C910 v6](../../claims/Yin_C_G0910_v6.md#range) | Simultaneous archimedean lower bounds on a growing range with a genuine denominator. |
| [Finding](#finding) | [C901 v80](../../claims/Yin_C_G0901_v80.md#records) | Strict drops and unit minima under gap failure. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height of algebraic numbers and total measure in (2)–(5) of the survey. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-u002) | Section 5.1, (15), for nonreciprocal nonzero algebraic integers. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Original theorem on p. 169 and applicability to shrinking records. |
| [Finding](#finding) | [McM02 U002](../literature/McM02/Yin_U002.md#small-canonical-spectrum) | Published Table 6, row 1, exact input only. |
| [Finding](#finding) | [Ope26m U001](../literature/Ope26m/Yin_U001.md#ope26m-u001) | Appendix A, Theorem A.1, threshold and prime order as a conditional comparison. |
