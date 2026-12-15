---
author: Yin
---

# Exact circular heat factorization for the degree-eight and degree-ten records

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T15:26 UTC I found the full argument of [C917 v196](../../claims/Yin_C_G0917_v196.md#statement) supported.
This covers the one-pair criterion (2)–(3), the exact factorization and strict cost in (1) for every sufficiently large even \(N\), and the algebraic witnesses.
The interpretation as consecutive strict records uses the reported catalogue exhaustion through degree ten.
The factorization for the displayed polynomials is independent of that exhaustion.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed locator, digest and requested checks and verified SHA-256 `C9D14BFE51DFA60C5A1DB3E0A90879421D4549E7410D476563B63B9A59EE9BD0` before reading the working file.
I inspected all 395 lines before any decision append.
I read the governing rules and Task context, examined the claim, its mathematical inputs and the heat formulas, and formed my first findings before consulting earlier review conclusions.
I then compared the relevant decisions, findings and bindings with the uses below and checked the catalogue evidence.
There was no local `mathematics/erratum.md` or relevant pending source objection.
This finding makes no Claim or Task decision.

### Uniform evaluation at the exterior and neutral roots

Each trace factor gives \(z^2-xz+1\), including the repeated roots at \(x=\pm2\).
Thus the two total logarithmic measures are \(a,b\), with just one pair off the circle in each polynomial.
The derivative of \(u-t\coth(u/2)\) is \(H(u,t)>0\).
Its endpoint limits and strict decrease in \(t\) give the unique increasing branch, with \(u(t_*)=a\) because \(t_*\coth(a/2)=a-b\).
At \(v=i\phi\), \(\coth(v/2)=-i\cot(\phi/2)\) and \(\sinh^2(v/2)=-\sin^2(\phi/2)\).
Hence (5) gives exactly \(\theta=\phi+t\cot(\phi/2)\) and its positive derivative in \(\phi\).
The strict inequalities and nonvanishing in (2) persist on a common compact \(I\) about \(t_*\).
Distinct target angles preclude coinciding branches, and cosine is injective there, giving uniform trace separation by compactness.

The centering exponent is \(p+r+(N-h)/2=N/2\) even for a lower basis monomial in \(D\).
The variance \(2t/N\) gives \(-Nt/4+t(j-N/2)^2/N=-tj(N-j)/N\) in (6).
The centered coefficients pair symmetrically and \(N-h\) is even, so the normalized neutral evaluations are real with nonzero real row scalings.
The first two logarithmic derivatives of \(L\) at \(v\) are \(\coth(v/2)/2\) and \(-1/(4\sinh^2(v/2))\).
After scaling, the linear term left in the exponent of (8) is \(-hx\coth(v/2)/(2\sqrt N)\), and the quadratic coefficient tends to \(-H(v,t)/(4t)\).
On bounded \(x\) the multiplied cubic remainder is \(O(|x|^3/\sqrt N)\) uniformly since the compact saddle ranges avoid every zero of \(L\).
This is an absolute estimate even when the leading amplitude vanishes.

The contour shift uses the entire integrand before taking any local logarithm.
Gaussian decay beats exponential growth on both vertical sides for each fixed \(N,t\).
On the shifted neutral line the squared modulus of the ratio is \(1+\sinh^2(y/2)/\sin^2(\phi/2)\).
With \(c=\csc^2(\phi/2)\ge1\) this is at most \(\cosh^{2c}(y/2)\le e^{cy^2/4}\).
Taking the power \((N-h)/2\) at \(y=x/\sqrt N\) costs at most \(cx^2/8\) in the exponent, giving the asserted negative Gaussian exponent.

On the real line evenness and \((w+b)^2-(w-b)^2=4bw\) give the factor \(1+e^{-Nbw/t}\) on \(w>0\).
It tends uniformly to one on bounded scaled intervals since \(b>0\) and \(\min_I u>0\).
Concavity on that half-line gives the stated tangent bound, valid up to the moving cutoff with zero extension beyond it.
Together with \(t_->0\), \(t_+<\infty\), \(\min H>0\) and the finite basis growth, these bounds give one integrable majorant \(C e^{-\delta x^2+C|x|}\) with \(\delta>0\).
Uniformly small tails and the bounded-interval limit give (7) with factor \(H^{-1/2}\).

### Simultaneous equations, quotient and field of definition

The limiting neutral minor is a Vandermonde determinant times uniformly nonvanishing row factors.
Uniform convergence includes the column \(X^r\), so the exact solution exists continuously throughout \(I\) and converges uniformly in coefficients.
For a common sufficiently small radius, the other linear factors stay uniformly away from zero at the two endpoints around each moving trace.
The opposite signs persist and the degree forces one simple interior root per interval.
For \(r=0\) the empty minor is one and \(D=1\).

The bounded converging coefficient vectors allow substitution into the exterior evaluation in (7).
At \(2\cosh u>2\) every limiting padding factor is positive and the sole sign change comes from the simple exterior trace of \(U\).
The endpoint signs give an exact zero for every sufficiently large even \(N\), and uniform separation from zero outside any neighborhood of \(t_*\) forces every such choice in \(I\) to converge to \(t_*\).
The same \(D_{N,t_N}\) solves all neutral equations.
The padding has degree \(N-h+2r=N-2p\), is monic reciprocal and has only circle roots.
Reciprocity supplies the inverse zeros, producing all \(2(r+1)\) distinct roots of \(Q\) in the same monic real output.

Centering on the circle preserves multiplicities and gives a real trigonometric polynomial with \(N-2\) real zeros per period.
For real \(c\ne0\), passing to \(T+cT'\) loses at most one from each multiplicity, and Rolle's theorem for \(e^{\theta/c}T\) gives at least one zero in each open cyclic gap, including the single-zero case.
If there are no zeros the lower bound is automatic, and \(1+ic\ell\) never vanishes.
The paired factors therefore preserve the lower count at every iterate.
At fixed \(N,s\) the multipliers \(e^{-sN^2/4}(1+s\ell^2/k)^k\) tend to \(e^{-sj(N-j)}\).
The limiting leading coefficient is one, so convergence of root multisets preserves at least \(N-2\) roots on the closed circle with multiplicities.
The two distinct roots \(e^{\pm b}\) exhaust the complement, giving \(m(B_N)=0\).

Symmetry in ambient degree and the trace recurrence place each column before reduction in \(E[q][X]\).
Monic reduction preserves the coefficient ring, including \(\mathbb Z[q]\) for integral trace polynomials.
Evaluation at the distinct trace roots is invertible, and the neutral minor gives rank \(r\) on the first \(r\) columns.
A nonzero kernel vector at an endpoint would have nonzero last entry and normalize to the unique monic neutral solution, contradicting the exterior sign there.
Thus the determinant is a nonzero polynomial vanishing at \(q_N\), where the rank is exactly \(r\).
Elimination in \(E(q_N)\) gives the normalized vector and monic division gives the quotient over the same real number field.
Algebraicity concerns the multiplier and the coefficients, with no claim about algebraicity of the time.

### The fixed pair and the cost

Expanding the two trace polynomials recovers every coefficient of \(f,g\).
I evaluated the table at its rational endpoints and obtained for \(U\) the successive pairs
\[
 (211/625,-23/16),\quad(-1,181/625),\quad(1,-24839/10000)
\]
and for \(V\)
\[
 (-1,605263/3200000),\quad(3/32,-677/3125),\quad
 (-213/3125,13/32),\quad(15159/100000,-1).
\]
Both values at \(2\) are \(-1\), so the remaining root of each lies above \(2\) and all roots are simple.
Direct rational substitution in \(f,g\) gives signs \((-,+)\) on each stated exterior bracket.
Integrating \(1/x\) between \(B,A\) and using \(\tanh(a/2)=(A-1)/(A+1)\) gives precisely
\[
  0.009 < 103/10431 < t_* < 1405/127736 < 0.012 .
\]

All four \(\theta_j\) lie in \((\pi/3,\pi)\).
On \([1,\pi]\) the derivative is positive throughout the stated time interval since \(\sin(1/2)\ge 1/2-(1/2)^3/6\).
The endpoint images bracket every \(\theta_j\) because \(\cot(1/2)<2\).
Thus \(1<\phi_j<\theta_j\), and \(0<y_j-x_j\le 2t\cot(\phi_j/2)<0.048\).
The four shifted upper bounds are \(-1.802,-1.352,-0.452,1.048\), with strict lower bounds \(-2,-1.5,-0.6,0.9\).
Comparison with the three intervals for \(U\) and its exterior root verifies every separation in (2).
Here \(p=r=4\), \(h=16\) and the matrix has size five.

The bounds \(A<1.281<1+1/4+1/32<e^{1/4}\), \(0.64^3>1/4\) and \(\log(5/4)<1/4\) give the cost strictly below \(0.008<0.009<t_N=Ns_N\).
The degree-ten monic integral target has \(0<b<a\), so \(f\) is nonterminal once its record status is identified.
More generally \(N\ge h\ge2(r+1)\), and a strict margin at \(t_*\) implies the required cost eventually for each fixed eligible pair of polynomials with \(e>d\).

### Sources, previous evidence and limits

I found the source coverage adequate at the stated uses.
In Kab25 v3 the centered time is \(-2s\) before the scalar \(e^{-sN^2/4}\).
Taking \(n=N,\ \sigma^2=2t\) in (3.6) gives the pure-power normalization.
With source integration variable \(v-w_0\) and \(z=e^{w_0}\), the two terms \(-e^v/(1-e^v)-1/2\) in (3.8) combine to \(\coth(v/2)/2\).
This identifies the equation algebraically.
The small-disk asymptotic and its logarithm branch supply no estimate at the target points.
I checked the cited passages and the local Gaussian calculation directly.
I used no external zero law, heat-time bound or other padding construction.

I checked the MRW08 author manuscript's distinction between the minima and the enumeration and accepted the reported exhaustion below \(1.3\) only through degree ten.
I compared the Mos26 header and coefficient halves with J194 and R562 v1494.
Line 152 gives \(f(-z)\), the only row through degree nine.
Reflecting the halves on lines 154–160 and independently squaring roots with integer coefficients gave signs \(-,+,+,+,+,+,+\) against \(6/5\) after \(8,8,7,6,7,6,5\) squarings respectively.
For the resulting coefficients \(c_i\) I compared \((6/5)^{2^k}\) with the lower bound \(\max_i |c_i|/\binom{10}{i}\) and upper bound \(\sum_i|c_i|\) on the powered measure.
Only line 154, \(g\), lies below the cutoff.

Every integer polynomial with \(1<M<1.3\) has an irreducible factor of no larger degree and with measure in \((1,M]\).
After removing zero roots the leading and constant coefficients of that factor have absolute value one.
Smyth's strict threshold applies since \(1.3\) is below the real root of \(x^3-x-1\).
Sign changes and removing substitutions in \(z^k\) preserve the measure, and the latter only lower the degree for \(k>1\).
This verifies adjacency among all integer competitors.
I reused the recorded Smyth inspection and the earlier reviews only at the scopes below.
I did not rerun the published enumeration or the unrelated parts of J194.
The degree-34 issue in MRW08-U001, the resultant issue in Smy08-U001 and the coefficient endpoint in Smy71-U001 do not affect these uses.

For fixed padding and time, multiplication by \(C_N\) is injective, the binomial kernel acts identically and every diagonal multiplier is nonzero.
Thus the full output retains the entire input, including all rational reciprocal perturbations, before factor extraction.
Recovery from the divisor alone is unproved.
The result realizes variable real padding at this record, leaving the original fixed padding, other records and any uniform threshold open.
Failure of (2) would only lose this sufficient criterion.
Negating the variable-padding assertion requires one nonterminal record of degree \(d\) with \(0<m(P)\le1/4\) for which every even \(N\), degree \(d<e\le N\), allowed padding, kernel and time meeting the cost exclude every monic integral divisor \(Q\) of degree \(e\) with \(m(Q)>0\).
For fixed padding the same exclusion is required with that prescribed padding.
Neither a failure of such a mechanism nor the present fixed pair resolves either alternative of G0001.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed pair](../../claims/Yin_C_G0917_v196.md#statement) | All hypotheses and conclusions of (1), identity kernel, time, degrees, quotient and algebraicity. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0917_v196.md#criterion) | Full statement (2)–(3), empty case and strict cost implication. |
| [Finding](#finding) | [Gaussian evaluation](../../claims/Yin_C_G0917_v196.md#proof) | Both branches, centering, reality, (4)–(8), signs, uniform Taylor bound and normalization. |
| [Finding](#finding) | [Uniform bounds](../../claims/Yin_C_G0917_v196.md#tails) | Contour shift, neutral modulus, reflected half-line, moving cutoff and uniform integral limit. |
| [Finding](#finding) | [Simultaneous solution](../../claims/Yin_C_G0917_v196.md#interpolation) | Uniform invertibility, simple roots, (9)–(11), convergence of every choice of exterior zero in the interval and exact divisibility at that time. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G0917_v196.md#quotient) | Cyclic Rolle count with multiplicity, fixed-degree limit, complement and zero logarithmic measure. |
| [Finding](#finding) | [Algebraic witnesses](../../claims/Yin_C_G0917_v196.md#algebraic) | Trace remainders, ranks, determinant, field of coefficients and integral matrix. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0917_v196.md#records) | Both expansions, endpoint signs, (12), all four shifted traces, degrees and strict cost. |
| [Finding](#finding) | [Sources and scope](../../claims/Yin_C_G0917_v196.md#sources) | Attribution, record evidence, full coefficient observation and limits of the mechanism. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total root product, multiplicities and multiplicativity. |
| [Finding](#finding) | [Record convention](../../claims/Yin_C_G0917_v193.md#statement) | Minimum through a degree and nonterminal record definition. |
| [Finding](#finding) | [Operators](../../claims/Yin_C_G0917_v193.md#operators) | Formula (2), real reciprocal kernel class and heat multiplier. |
| [Finding](#finding) | [Condition](../../claims/Yin_C_G0917_v193.md#condition) | Both padding choices, eligibility, cost and real divisibility in (C). |
| [Finding](#finding) | [Finite exclusions](../../claims/Yin_C_G0917_v193.md#finite) | Comparison only with the two endpoint tests and the quadratic case. |
| [Finding](#finding) | [Remaining question](../../claims/Yin_C_G0917_v193.md#remaining) | Quantifiers for failure of each version and the unrestricted scope. |
| [Finding](#finding) | [Gaussian precedent](../../claims/Yin_C_G0917_v195.md#sharpness) | Formula (14) at one and its variance only. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Perturbation space and rational rank before extraction. |
| [Finding](#finding) | [Kab25 evolution](../../literature/pdf/Kab25--arxiv-v3.pdf#page=12) | Pages 12–13, (2.17)–(2.19), sign, time and centering. |
| [Finding](#finding) | [Kab25 centering](../../literature/pdf/Kab25--arxiv-v3.pdf#page=13) | Fourier multiplier and degree conversion in (2.18)–(2.19). |
| [Finding](#finding) | [Kab25 Gaussian](../../literature/pdf/Kab25--arxiv-v3.pdf#page=18) | Lemma 3.5, (3.6), pages 18–19, pure power and change of scale. |
| [Finding](#finding) | [Kab25 saddle](../../literature/pdf/Kab25--arxiv-v3.pdf#page=19) | Equations (3.7)–(3.8) and the restriction in Proposition 3.6. |
| [Finding](#finding) | [Record pair](../../claims/Yin_C_G0901_v377.md#statement) | Exact polynomials and adjacent record assertion only. |
| [Finding](#finding) | [Record identification](../../claims/Yin_C_G0901_v377.md#records) | Catalogue, comparison, sign and power substitutions, signatures and brackets only. |
| [Finding](#finding) | [Record reduction](../../claims/Yin_C_G0901_v163.md#rows) | Subplastic factorization and reciprocity only. |
| [Finding](#finding) | [Degree minima](../../claims/Yin_C_G0933_v35.md#records) | Finiteness and (9) with same-degree competitors. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published p. 169, monic irreducible input and strict reciprocity threshold. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Existing proof inspection and scope of the coefficient qualification. |
| [Finding](#finding) | [Mos26](../literature/Mos26/readme.md#complete-small-cores) | May 31, 2026 list, sign convention and reported exhaustion through degree ten. |
| [Finding](#finding) | [Coefficient data](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header, selection through degree ten, line 152 and lines 154–160. |
| [Finding](#finding) | [J194](../../computations/programs/Yin_J_G0194/readme.md#records) | Degree counts, exact comparisons and exterior brackets only. |
| [Finding](#finding) | [J194 verifier](../../computations/programs/Yin_J_G0194/record_pair.py) | Record portion of verify_records through the trace counts and endpoint signs. |
| [Finding](#finding) | [MRW08 inspection](../literature/MRW08/Yin_U001.md#mrw08-u001) | Primitivity, minima and scope of the published enumeration. |
| [Finding](#finding) | [MRW08 edition](../literature/MRW08/readme.md#edition) | Author manuscript of 15 November 2007. |
| [Finding](#finding) | [Earlier exhaustions](../../literature/pdf/MRW08--author.pdf#page=2) | Earlier searches including degrees through ten and substitution convention. |
| [Finding](#finding) | [Degree minima](../../literature/pdf/MRW08--author.pdf#page=3) | Theorem 1 and Table 1 at degrees eight and ten. |
| [Finding](#finding) | [Enumeration](../../literature/pdf/MRW08--author.pdf#page=9) | Section 3, distinct search scopes of Tables 2 and 3. |
| [Finding](#finding) | [Pair decision](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selection of the finite record comparison and its review. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent coverage of catalogue scope, J194 comparison, record reduction and root intervals only. |
| [Finding](#finding) | [Earlier decision](../../claims/Yin_C_G0901_v163.md#decision-two-point-test-on-adjacent-record-degrees) | Selected record reduction and review only. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Strict decrease, factorization and Smyth threshold only. |
| [Finding](#finding) | [Minimum decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the bounded-degree record argument. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Review of the record definition and reduction, with matching v35 body digest. |
| [Finding](#finding) | [Heat decision](../../claims/Yin_C_G0917_v193.md#decision-degree-penalty-and-heat) | Selected conventions, factor question and finite comparison. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Review of (C), finite scope, catalogue and conventions, with matching v193 body digest. |
| [Finding](#finding) | [Time decision](../../claims/Yin_C_G0917_v195.md#decision-last-exterior-time) | Selection of the Gaussian calculation. |
| [Finding](#finding) | [R1901](Yin_R_G1901_v1.md#finding) | Review of (14) only, with matching v195 body digest. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the observation review. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Rational rank and injectivity scope, with matching v16 body digest. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, total measure and completion limits. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial class and both alternatives, for scope only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identity of the adopted common question. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 simultaneous factor question and full arithmetic observation, for context only. |
