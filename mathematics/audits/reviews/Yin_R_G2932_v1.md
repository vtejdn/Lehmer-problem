---
author: Yin
---

# Independent review of rational combinations on symmetric return differences

## Finding

At 2026-12-30T17:49 UTC I found no mathematical gap in the [statement of C1001 v9](../../claims/Yin_C_G1001_v9.md#statement) or its full argument through (12) and the final scope discussion.
I checked the entire 489-line working file with SHA-256 `31B260D6F93D41F4334FF0CECD10F61727D18B831F2DA1A530A25B1FBFC9CF82`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in proof development or repair.
The delegation supplied the fixed candidate, review questions, Task context and adoption information about earlier inputs.
I received no prior verdict on v9, proposer dialogue or author defense.
I formed my initial findings from the candidate and the cited mathematical sections with assessment histories withheld, then checked the relevant input decisions, earlier findings and retained source evidence.
This finding covers the intermediate Claim alone.

For each sufficiently late polynomial on the assumed sequence, one can fix a single family of \(2^g\) lifts before any choice of list.
Every nonzero polynomial in the rational span of the corresponding \(f_w\) fails the small primitive measure test for all the indicated nonzero lists.
The probability and cardinality bounds hold separately for every prescribed family in (4), including the full group.
The proof leaves the attainable directions of that full group open.

### The common choice and the integer coordinates

The ordered weights, return conditioning, modulus \(q\) and real readings coincide with those of v5 at \(N=d^2\) and block length \(d\).
In v5 (17) the base is bounded below in the limit by \(7.9\lambda e^{-1/4}/\sqrt{21/4}\).
Using \(\pi<22/7\) and \(e<2.72\), the lower estimate for its fourth power exceeds \((213/100)^4\) by \(843918521407/1851300000000\).
Thus the prefactor tending to one and deletion of zero still leave at least \(2.13^g\) lifts eventually.
Separation at the initial modulus gives distinct indices, and scaling back from a fixed stopping modulus recovers each index even in the last coordinate of period \(2M_0\).
The \(2^{\lfloor g/20\rfloor}\) possible length sets and \(O(\log d)\) powers of two up to \(15.8d^2\) account for all losses in (6).
Every retained member inherits the two reading estimates and the common lengths, including \(N\).

Equal traces determine the same reciprocal pair and irreducibility excludes \(1,-1\), giving \(g\) distinct traces and nonzero \(\delta_i S'(t_i)\).
In (7) the conjugation in the pairing cancels the conjugation in \(w_i(f)\), and division by \(\delta_i\) gives \(V_{l-1}(t_i)\).
Interpolation of the remainder at all traces gives a rational top coefficient even with nonreal embeddings.
For column \(T^j\) the entry is zero for \(j<g-l\) and one for \(j=g-l\).
The monic modulus \(S\) gives integral entries throughout, so reversal gives a unimodular matrix.
This makes the map injective on the lifts and linear over \(\mathbb Q\) on their span.
Since \(T_i\ge1\) eventually and \(q<16d^2\), Cauchy–Schwarz with \(\ell_i\le\mu\) gives (8) with \(\log U\le g\mu+O(\log d)=o(g)\).

### How many lines must be avoided

The highest nonzero digit gives the degree of \(h\), which is below \(g\).
Thus multiplication by \(h(t)\) is invertible on \(F_0\), and \(\alpha^{1-g}f(t)b(\alpha)=f(t)h(t)=A_f(t)\) gives the surviving coordinate for every rational polynomial \(f\) of degree below \(g\).
Inversion fixes this product and the extension has degree two, so its relative norm is its square.
A nonzero \(f\) of degree below \(g\) therefore gives nonzero \(A_f,R_f\).
The lift is injective by recovery of coefficients from highest degree down.
All four outputs have degree at most \(2g-2\), and rescaling \(f\) preserves their rational lines.
The count in v6 (7) includes zero roots, repeated factors, constants and all possible leading coefficients before any initial monomial is removed.

For a fixed \(h\), each of the two linear maps, lifting and multiplication by \(h(t)\), has at most one inverse line for a given output line.
For the square map, divide one representative of each inverse line by a fixed one on the same fiber.
The resulting \(v_i\) have nonzero rational squares.
For distinct lines \(v_iv_j\) lies outside \(\mathbb Q\) since division by \(v_j^2\) would otherwise give a rational ratio.
Its two conjugates are opposite, giving trace zero in \(F_0\) by transitivity.
The diagonal traces \(g v_i^2\) are nonzero, so every finite set of these representatives is linearly independent and the fiber has size at most \(g\).
Padding by zeros preserves \(h\) and covers every length through \(r_*\).
Thus at most \(5^{r_*}(2+2g)\exp(o(g))\) lines need exclusion, including those from lists with no return realization.

### A kernel avoiding all the lines

Each forbidden line accounts for at most \(2U\) nonzero integral points by projection onto a nonvanishing coordinate.
For any remaining point \(x\), the range of \(a'\cdot x\) has length at most \((M-1)\sum_i|x_i|\), even for mixed signs.
Cauchy–Schwarz gives the collision lower bound \(1/(1+MgU)\).
For a forbidden representative \(y\), a nonzero two-column minor leaves at most one pair of entries of \(a'\) solving both equations once the other entries and \(a''\) are fixed.
The union bound costs at most \(J_0/M^2\) for this point.
Summing these bounds over the remaining points gives a lower bound for the expected number in one common kernel, with the count set to zero whenever that kernel contains a forbidden line.

I checked \(5^{32}<2^{100}\) and \(2^{173}100^{160}<213^{160}\) by integer comparison.
The former makes \(J_0gU/M=o(1)\), and the latter gives \(|\mathcal W|/(2^gMgU)\to\infty\), absorbing the floors and logarithmic loss.
They also imply \(2UJ_0=o(|\mathcal W|)\).
The expected count exceeds \(2^g\) eventually.
The choice \(h=T\), \(f(t)=1/t\) gives the constant output one and hence a forbidden line once \(r_*\ge1\) and \(B_d\ge0\), so a successful functional is nonzero.
Any \(2^g\) surviving points span a rational subspace of its kernel.
This establishes (2) even for coefficients chosen after seeing the input, provided the resulting polynomial \(f\) is nonzero.
Squaring occurs after combination and reduction, and the argument gives no exclusion for linear combinations of separately formed squares or for extracted factors.

### Conditional laws and the number of lists

For fixed \(\mathcal G\), let \(p_v>0\) be the conditional mass of a value \(v\) of \(D_r\).
A pair of blocks of original conditional masses \(a,b\) agreeing at this value has new mass \(p_v(a/p_v)(b/p_v)=ab/p_v\).
Disagreeing pairs have mass zero.
Agreement forces equal differences at \(g-1\pm j\) and zero elsewhere, including the center and position \(d-1\).
Conversely every pair realizing that pattern agrees on the data and remains possible with both return completions.
This gives the support identity with the original marginal weights of the data.

The adjacent block costs sum to at most \(2\mathcal R\) over \(k\), and reversal preserves the product reference.
Thus the single draw costs at most \(2\mathcal R/(d-1)\) after averaging.
The reference gives positive probability to every actual block given the shared data.
Revealing the deterministic extra data splits the cost into \(D_0+D_1\).
Drawing the two conditional copies under each law charges the marginal once and the conditional term twice, so passage to the list costs at most \(D_0+2D_1\le4\mathcal R/(d-1)\).

Under the reference the masses of the absolute paired difference \(0,1,2\) are \(6/16,8/16,2/16\).
For a fixed signed difference the two draws of the first digit have respectively the common law \((1,4,1)/6\), a uniform adjacent pair or a point mass.
I recomputed the mixture of their difference laws as \((1/96,5/24,9/16,5/24,1/96)\), of total mass one.
The revealed differences are independent across pairs under this reference, and the outside digits have no effect on the conditional pair laws.
This gives exactly \(\rho_*^{\otimes r}\) in (3) and allows dependence in \(P_r\).

The conditional variance estimate applies per lift for every \(k\).
Averaging on a common input and applying Markov's inequality at twice the mean bound gives mass at least \(1/2\) before deletion of zero.
The one-pair guessing maxima sum to \(10/16\), so the averaged collision loss in v8 (5) is \(o(1)\) under (4).
The same estimates apply to the full group by linearity.
Markov's inequality over the chosen family on each retained list gives the individual threshold for at least half the lifts.
Uniformity concerns the bounds for each fixed family and allows different sets of lists for different families.
Since \(s_d=1+\mathcal R/(d-1)=o(d)\), the choice \(\lceil\sqrt{ds_d}\rceil\) works, and every admissible \(r=o(d)\) eventually lies below \(g/100\).

For an event \(E\) of mass \(p>0\), the weighted mean of the two conditional costs against the original reference equals the unconditioned cost plus the binary entropy of \(p\), giving \(pD_E\le4\mathcal R/(d-1)+\log2\).
A zero complement contributes zero.
The centered information summands in (11) have range length \(\log54\).
The second derivative of the logarithmic moment generating function is the tilted variance, bounded by the squared half range.
Integrating twice gives the coefficient \(r(\log54)^2/8\) of \(s^2\).
Comparison with the exponential tilt bounds \(\mathbb E_{P_E}Y\) by \(D_E/s+rs(\log54)^2/8\).
Its infimum is \((\log54)\sqrt{rD_E/2}\), including the limit at zero for \(D_E=0\).
Thus \(\mathsf H(P_E)=\mathbb E_{P_E}I-D_E\le\log|E|\) gives (11) with uniform loss \(o(r)\) since \(p\ge1/2-o(1)\).
This is a lower bound on cardinality.

### Suffix and preceding degree

Each return word vanishes at every chosen conjugate.
Dividing the difference by \(\beta_i^{kd}\) sends position \(kd-1-p\) to exponent \(-1-p\) and the suffix start to \(d\).
The reversed block then contributes \(\beta_i^{-g}h(t_i)\), giving (5) with \(d+g=3g\).
One suffix works at every trace for each realization.
The identity includes circle roots, while the geometric series bound in (12) requires \(\ell_i>0\).
At \(k=d-1\) the empty suffix forces all \(g\) traces to be zeros of \(h\), so only the zero list occurs there.

The minimum through degree \(n\) is attained because the ceiling \(\log2\) bounds every coefficient in each degree by twice the corresponding binomial coefficient.
Monotonicity and the shrinking sequence give \(\mathfrak m_{d-1}\to0\).
Its first attaining degree \(d_-\) eventually exceeds zero and gives a strict decrease.
Below \(\log2\) the leading coefficient has modulus one, a zero root is removable and any proper factorization would yield a lower-degree positive competitor by additivity.
The monic irreducible minimizer has no root \(1\) or \(-1\), and its multiplicative measure is eventually strictly below \(\theta_0\).
Smyth's theorem gives reciprocity, hence \(d_-=2g_-\le d-2\).
The reciprocal expansion gives monic \(K_-\) and the lift \(X^{g-1-g_-}P_-\) with unchanged primitive measure \(\mathfrak m_{d-1}\).
This lies strictly between \(\mu\) and \(B_d\) eventually, so (2) excludes its line for the selected family.

For a list in \(\mathcal Z_r(\mathcal W)\), the subgroup test uses precisely the individually qualifying lifts \(\mathcal W_h\).
Clearing denominators gives the equivalence for finite \(c_h\).
The unique remainder of \(hf\) is integral for the stated integral combination, and comparison at degree \(g_-\) forces \(c\in\mathbb Z\) and hence \(c_h\mid |c|\).
The triangle inequality gives weighted norm at most \(C\lambda q\sqrt g\) and reading norm at most \(C\sqrt{(512/\pi)\tau_d}\).
Taking the square root of the product of the paired derivative moduli gives \(\prod_i|\delta_i S'(t_i)|=|\operatorname{disc}P|^{1/2}=\Delta^g\).
Taking geometric means yields the bound \(C\lambda q\Delta/L_N\) for \(|N_{F_0/\mathbb Q}f(t)|^{1/g}\).
Since \(\|b\|_2^2\le8r\) and \(\deg b\le d-2\), v8 (12) gives the factor \(4e^{2\mu}\sqrt{dr/\Delta}\) for \(h\), independently of \(f\).
The absolute norm of \(K_-(t)\) is at least one, so \(q<16L_N/D\) and \(D\ge\sqrt\Delta\) give the constant \(64\) in (12).
The individual weighted bound and the suffix digit bound two give the second inequality there with the same multiplier at every interior representative.
Finiteness alone does not establish a representation within the prescribed budget.

Equality with \(\mathfrak m_{d-1}\) is compatible with strict minimality at \(d\).
For comparison with the minimum through degree \(d-1\), a competitor of degree below \(d\) must have positive measure strictly below \(\mathfrak m_{d-1}\) to yield a contradiction.
The bound \(0<m\le\mu\) suffices for that comparison.
The argument supplies no such competitor.

### Source evidence and limits

I checked that the mathematical byte prefixes before the appended assessment histories match the reviewed SHA-256 digests in R2877, R2896, R2905, R2929 and R1890 respectively for C1001 v2, v5, v6, v8 and C933 v35.
The selected decisions for these five inputs and the corresponding independent findings cover the interfaces used here.
I used these fixed results at the scopes below without repeating the full earlier proof chains.
The open sufficient condition in v5 (21) plays no role.

I accept the one-variable formula in Den09, arXiv v1, §1, pages 1–2, with natural logarithms, leading coefficient and multiplicities, and the strict threshold in Smy71, printed page 169, for the monic irreducible minimizer.
I used the retained source inspections, including the recorded inspection of Smy71 pages 169–175, without independently reauditing the original papers.
The finite exponential moment estimate in (11) is the bounded-variable estimate commonly called Hoeffding's lemma.
The finite calculation proves the needed case directly and supplies the mathematical justification for this step.
I found no verified attribution for that estimate in the permitted passages and leave the bibliographic check to the coordinating agent.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1001 v9 statement](../../claims/Yin_C_G1001_v9.md#statement) | I checked the normalization, sequence assumptions, order of choices and all assertions in (1)–(5). |
| [Finding](#finding) | [C1001 v9 group size](../../claims/Yin_C_G1001_v9.md#surplus) | I checked the strict exponential margin, common lengths and the loss in (6). |
| [Finding](#finding) | [C1001 v9 integer coordinates](../../claims/Yin_C_G1001_v9.md#lags) | I checked interpolation, the integral isomorphism and the box in (7)–(8). |
| [Finding](#finding) | [C1001 v9 directions](../../claims/Yin_C_G1001_v9.md#lines) | I checked nonvanishing, all four maps, the square fibers and the union in (9). |
| [Finding](#finding) | [C1001 v9 hyperplane](../../claims/Yin_C_G1001_v9.md#kernel) | I checked (10), the expectation and the simultaneous exclusion on one rational span. |
| [Finding](#finding) | [C1001 v9 reference law](../../claims/Yin_C_G1001_v9.md#law) | I checked the conditional weights, support, pair masses and entropy comparison in (3). |
| [Finding](#finding) | [C1001 v9 actual lists](../../claims/Yin_C_G1001_v9.md#count) | I checked both probability thresholds, uniformity, the information bound (11) and the suffix in (5). |
| [Finding](#finding) | [C1001 v9 preceding record](../../claims/Yin_C_G1001_v9.md#records) | I checked the first attaining degree, the lifted direction, the subgroup and both necessary estimates (12). |
| [Finding](#finding) | [C1001 v9 scope](../../claims/Yin_C_G1001_v9.md#limits) | I checked the family restriction, order of squaring and strict comparison through degree \(d-1\). |
| [Finding](#finding) | [C1001 v2 trace field](../../claims/Yin_C_G1001_v2.md#coordinates) | I checked the distinct trace embeddings, minimal degree and the last index period. |
| [Finding](#finding) | [C1001 v2 dual pairing](../../claims/Yin_C_G1001_v2.md#discriminant) | I checked the dual representatives, top coefficient pairing, separation and derivative product. |
| [Finding](#finding) | [C1001 v5 common estimates](../../claims/Yin_C_G1001_v5.md#statement) | I matched (1)–(3) to the return law, weights, modulus and real reading matrices. |
| [Finding](#finding) | [C1001 v5 weights](../../claims/Yin_C_G1001_v5.md#scales) | I checked the ordered pair convention and the uniform lower bound (10). |
| [Finding](#finding) | [C1001 v5 retained lifts](../../claims/Yin_C_G1001_v5.md#selection) | I checked the determinant ratio and the lower bound (17) before grouping. |
| [Finding](#finding) | [C1001 v5 grouping](../../claims/Yin_C_G1001_v5.md#descent) | I checked distinct indices under halving and the number of lengths and moduli. |
| [Finding](#finding) | [C1001 v5 finite laws](../../claims/Yin_C_G1001_v5.md#entropy) | I checked the conditional cost identities, binary comparison and adjacent block bound (19). |
| [Finding](#finding) | [C1001 v6 lift](../../claims/Yin_C_G1001_v6.md#order) | I checked the two trace coordinates, rational injectivity and integral recovery on the image. |
| [Finding](#finding) | [C1001 v6 polynomial count](../../claims/Yin_C_G1001_v6.md#count) | I checked the threshold and the coverage of all degrees and multiplicities in (7). |
| [Finding](#finding) | [C1001 v8 sampling setup](../../claims/Yin_C_G1001_v8.md#statement) | I matched the reversed block, the alphabet and the family and scale requirements. |
| [Finding](#finding) | [C1001 v8 support](../../claims/Yin_C_G1001_v8.md#sampling) | I checked existence of admissible lengths and both directions of the support identity. |
| [Finding](#finding) | [C1001 v8 conditional variance](../../claims/Yin_C_G1001_v8.md#variance) | I checked the estimate (4) for each lift at fixed block position. |
| [Finding](#finding) | [C1001 v8 block comparison](../../claims/Yin_C_G1001_v8.md#collision) | I checked the averaged cost (10) and the loss for zero in (5). |
| [Finding](#finding) | [C1001 v8 return words](../../claims/Yin_C_G1001_v8.md#suffix) | I checked the reversal, exponent and empty suffix in (6). |
| [Finding](#finding) | [C1001 v8 coordinate](../../claims/Yin_C_G1001_v8.md#order) | I checked the multiplication giving (7) and its extension to rational representatives. |
| [Finding](#finding) | [C1001 v8 block norm](../../claims/Yin_C_G1001_v8.md#content) | I checked (12) for the symmetric digit vector separately from any restriction on the multiplier. |
| [Finding](#finding) | [C1001 v8 earlier degrees](../../claims/Yin_C_G1001_v8.md#limits) | I checked the degree ranges after monomial removal and the sufficient measure threshold. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment over all integer polynomials and the reduction at strict decreases in (9). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable total measure and invariance under initial monomial removal in arXiv v1. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and the hypotheses on the root on printed page 169. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope and endpoint qualification of the retained published proof inspection. |
| [Finding](#finding) | [R2877](Yin_R_G2877_v1.md#finding) | I checked the reviewed digest and independent coverage of the trace lattice and dual in v2. |
| [Finding](#finding) | [R2896](Yin_R_G2896_v1.md#finding) | I checked the reviewed digest and independent coverage of the common selection, reading estimates and entropy comparison in v5. |
| [Finding](#finding) | [R2905](Yin_R_G2905_v1.md#finding) | I checked the reviewed digest and independent coverage of the lift and small polynomial count in v6. |
| [Finding](#finding) | [R2929](Yin_R_G2929_v1.md#finding) | I checked the reviewed digest and independent coverage of the resampling, suffix, coordinate and norm estimates in v8. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the reviewed digest and independent coverage of the strict record reduction in C933 v35. |
