---
author: Yin
---

# Independent review of the finite obstruction for digit expansions

## Finding

At 2026-12-31T12:17 UTC I reviewed the entire working version of [C1018 v1](../../claims/Yin_C_G1018_v1.md#statement) for Sheng Yin in a fresh isolated agent context.
The SHA-256 of the file was `B0B2EFAC4D5CBF99771310934D45ECDBD692A740732671C4DB4EB885E00E4CAA`.
I took no part in developing the proof.
The assignment supplied the Task scope, earlier adoption information and the request to compare Ers12.
I formed my initial findings from the candidate and the relevant mathematical arguments before consulting the selected decisions, prior findings and source inspections.
I received no prior verdict or defense of this candidate.

I find no mathematical gap in (1) through (12), the consequences for shrinking strict records or the two controls.
The obstruction concerns the scalar series with the prescribed relation counts.
It gives no conclusion about methods using further dependencies among relations and leaves both alternatives of the unrestricted Task open.
The classical attribution for (6) is identified below.

### The graded quotient and the direction of growth

For each length the map from the word basis to the basis indexed by values has kernel equal to the sum of the coefficient-sum kernels on the fibers.
Subtracting a fixed representative in each fiber spans that kernel over every field, including when the characteristic divides a fiber size.
The values themselves stay in \(\mathbb Q(\alpha)\).
Concatenation preserves equality on either side at fixed length, and a product containing a shorter relation has an outer letter on at least one side.
Removing that letter leaves a relation of degree \(j-1\).
This gives exactly \(VI_{j-1}+I_{j-1}V\), with \(I_0=I_1=0\) by distinctness of the letters.

Within one fiber, cancellation of the first letter uses \(\alpha^b\ne0\), and cancellation of the last uses the common length.
Consequently the generators of this sum are precisely differences along incidences at either end.
All words on one edge are identified, and a path identifies all words in a component.
Each difference has zero sum on each component, so these identifications impose no further relations.
The total sum on the resulting \(c_j(z)\) basis vectors has rank one over every field, proving (5).
For \(a=2\) and \(\ell=d\), independence gives \(q=2^d\), and substitution gives \(G_2(3/(2q))=-1/2+(9/4)(1-H_2/q^2)\).
This checks the strict \(7/9\) threshold without assuming that any particular pair count is attained.

Lifting a basis of each new quotient generates the ideal by induction on degree.
The first-letter decomposition gives \(\dim(I_j/VI_{j-1})=qH_{j-1}-H_j\).
Products with a nonempty prefix vanish there, and \(F_iI_{j-i}\subseteq VI_{j-1}\) for \(i\ge2\).
Thus the direct sum of \(W_i\otimes(F_{j-i}/I_{j-i})\) maps onto that quotient.
Its dimension is an upper bound, giving the nonnegative coefficient \(H_j-qH_{j-1}+\sum_{i=2}^j r_iH_{j-i}\).

For \(G_N(t)\le0\), the base case follows from \(qt\ge1\).
The induction uses \(H_{j-i}\le t^{i-1}H_{j-1}\) in the subtracted terms of (6), so \(H_j\ge(q-R_N(t)/t)H_{j-1}\ge H_{j-1}/t\) through \(N\).
Division by \(q^j\) gives \(p_{j-1}-p_j\) on the left of (6), hence (7) by telescoping and \(0<p_h\le1\).
Fixed padded representatives distinguish words when \(jb\le d\), and distinct letters alone suffice when \(K=1\).
The first possible relation degree is therefore at least \(K+1\).
If \(p_N\le e^{-NL}\), then \(u=qt\ge e^L\) and \(R_N(t)/u\ge u^KR_N(1/q)\).
The threshold in (8) makes this ratio at least one, contradicting \(R_N(t)/u\le1-1/u<1\) even at equality in the threshold.

### The two counts

At a real coordinate \(\lceil4B_\beta\rceil\le8B_\beta\) intervals suffice, with endpoints assigned once.
In a complex pair the two coordinate errors give modulus at most \(\sqrt{2}/2<1\) at both embeddings.
The difference is integral, so a common box forces norm zero.
The two real coordinates of a complex pair contribute two copies of the radial factor, giving exactly \(e^{m\mu}\) in (9).
Choosing an expansion for each letter and padding at the end of each block gives \(H_N\le h_{bN}\) for every subset \(D\).

For (10) the two outputs of the triangle injection recover their sum \(w\), then the chosen \(x_w\) and hence \(y\).
Scaling by \(\alpha^{\ell-r}\) is injective, and independence gives \(|Y|=a^r\) even at \(r=d\).
The differences in the first \(r\) positions translate to enlarged digit intervals since \(n\ge r\).
At each enlargement the current set is still a union of length \(a\) progressions in the direction being enlarged.
That direction is nonzero and has infinite additive order.
In each coset every occupied run has length \(k\ge a\), so its enlarged length is at most \(k(2a-1)/a\).
Merging enlarged runs can only reduce the sum of their lengths.
Dividing by \(|Y|\) gives the factor \(((2a-1)/a^2)^r\), with no uniqueness requirement on the long expansions.

For \(\ell>d\) the iteration starts at \(gN\ge d\) and adds \(\ell-d\) exactly \(N\) times, ending at \(bN\).
For \(\ell\le d\) one has \(g=b\) and \(Qe^{-sL_a}=1\).
Thus (11) and (9) give (1), with the full cost \(\log(Q/q)\) retained for a subset.

### Uniformity and the remaining alphabets

In (2), \(M=Ns\) lies between \(8d\log(2d)/\eta\) and that quantity plus \(d\).
Once \(M\ge d\), the factor \(a^d e^{-M(L_a-L_2)}\) is at most \(3^d\).
Indeed the exponential for \(a\ge3\) is bounded by \((2/a)^M\) or \((8/(3a))^M\), and \(a=2\) gives \(2^d\) for the product.
Using \(gN\le CM\) gives \(d\log(24CM)\le2d\log(2d)\le\eta M/4\) eventually.
Hence \(L=\eta s/2\) works in (8).
For \(\ell\ge d\) we have \(Ks\ge d\), and otherwise \(b=g\le Cs\) and \(K\ge d/(2b)\).
Thus \(KL\ge\eta d/(4C)\) and \(NL\ge4d\log(2d)\), which suffice uniformly since \(N=O_\eta(d\log(2d))\).
Later truncations and the extended limit preserve strict positivity by nonnegativity of the added terms.
If \(\eta>L_2\) the hypotheses are empty, and equality \(\eta=L_2\) forces \(\mu=0\) and \(q=Q\), which the same estimates allow.
For full blocks \(g=s\), and for \(\ell=d\) with \(4d\le b\le8d\) we have \(g=b\le8s\) and \(N=\lceil8\log(2d)/\eta\rceil\).
In the general full alphabet case \(C\mu\le\log(4/3)-\eta\) eventually on any shrinking sequence for fixed \(C\) and \(0<\eta<\log(4/3)\).

For (3), \(x=bN\ge x_0=(8/\delta)d\log(2d)\) gives \(d\log(8x)/x\le d\log(8x_0)/x_0\to\delta/8\).
Thus \(d\log(8x)\), \(d\log a\) and \(\mu x\) each cost at most \(N\log q/4\) eventually, using both size assumptions and \(N\kappa s\ge4d\).
Now \(L=(\log q)/4\) gives \(KL\ge\delta d/8\) and \(NL\ge2d\log(2d)\).
This establishes (8) uniformly in all remaining parameters.
No bound on \(b/\ell\) or distribution assumption on the subset enters.
For instance, on the positive-measure control below one may take \(\delta=2\), \(\kappa=1\), any \(b\ge\ell\), and \(\log a\ge2b/s\).
The first \(s\) powers alone give a subset of size \(a^s\) satisfying (3), including for arbitrarily large \(b/\ell\).
This also tests the hypothesis for full alphabets since \(Q\ge a^s\).

If \(G(t)\le0\), every truncation is nonpositive.
When \(u=qt>2\), the absence of degrees below two in \(R_N\) gives \(R_N(2/q)\le4(u-1)/u^2\le1\).
For \(u\le2\) the original induction already yields \(H_N\ge(q/2)^N\).
Thus both \(t^{-N}\) and \((q/2)^N\) are lower bounds in all cases.
Taking \(N\)-th roots at fixed input removes both polynomial prefactors of (1) and yields (4), including \(q/Q\le2e^{g\mu-sL_a}\).
At \(\ell=b\) the latter is at most \(2e^{-\eta s}\) under the stated smallness assumption.

### Strict records and two letters

The contracts use total natural logarithms with the leading coefficient and multiplicities over all nonzero integer polynomials.
The ceiling from the constant two bounds the degree-\(j\) coefficients by \(2\binom ji\), so a shrinking sequence of strict minima has \(d\to\infty\).
A strict decrease below \(\log2\) forces degree \(d\), monicity up to sign, unit content and a nonzero constant term of modulus one.
Removing a zero root or choosing a positive-measure proper factor would violate the comparison with every lower degree.
Smyth's strict threshold gives reciprocity eventually.
These conclusions preserve the minimum among competitors of the same degree.

If \(E=\mathbb Q(\alpha^b)\) is proper in \(K_0=\mathbb Q(\alpha)\), all extensions of a given embedding of \(E\) have a common modulus on \(\alpha\).
Writing \(\gamma=\mathrm N_{K_0/E}(\alpha)\), for every embedding \(\tau\) of \(E\) this gives \(\sum_{\sigma\mid\tau}\log^+|\sigma\alpha|=\log^+|\tau\gamma|\).
Counting the extensions from \(\mathbb Q(\gamma)\) gives \(m(\gamma)=\mu/[E:\mathbb Q(\gamma)]>0\).
The integral unit \(\gamma\) has degree less than \(d\) and measure at most \(\mu\), which contradicts strict decrease even for equality.
Consequently every \(b\ge1\) preserves the degree and the full powered list gives \(m(\alpha^b)=b\mu\).

At each length the binary encoding is an affine transformation in the number field with nonzero slope \(y-x\).
It preserves every fiber and its incidence graph up to relabeling.
Applying (2) to \(\alpha^b\) with both lengths one therefore uses the same degree threshold for every pair and spacing.
Choosing \(\eta=\log(4/3)\) gives \(b\mu>\log(3/2)\) for any surviving pair, and (4) gives \(b\mu\ge\log(3/2)\) for \(q\ge3\).
No record property of the powered polynomial is required.

### Decoding and the controls

The last nonzero letter difference \(z_i\) is integral and the earlier tail is finite.
For \(R>1\), setting \(w=R^{-b}\) gives \(\min(1,w/(1-w))\le2w\) on both sides of \(1/2\).
The top digit exponent \(\ell-1\) then yields the saving \(R^{-(b-\ell+1)}\).
For \(R\le1\) the direct bound \(a\ell\) suffices.
Taking the norm of \(z_i\) itself gives \(1\le(2a\ell)^d e^{-(b-\ell+1)\mu}\) for a collision, proving the strict exclusion in (12) even for nonunits.
With \(b=2\ell\) the left side of (12) eventually dominates the logarithmic right side at each fixed positive measure.
Then \(G(1/q)=0\), and (9) gives \((\log q)/b\le\mu\) after taking the length limit at that input.
The choices of \(\ell\) can depend on each record, so this example grants no uniform positive rate.

For the first control I checked the use of (1) of C1005 v2 for large multiples of six.
The selected positive root is a unit, and the fixed template \(XG_{2N}\) at exponent \(2N\) gives the degree and positive measure lower bounds for its individual irreducible factor.
The specialization vector \((1,2N)\) has shortest relation of maximum norm \(2N\), so the retained Lawton statement applies even with torus zeros.
The quadratic fiber contributes on \(\cos t>1/2\), and concavity gives \(3m(F)\le\operatorname{arcosh}(1/2+3\sqrt3/(2\pi))<3\log\theta_0\).
The cofactor has nonnegative measure.
The cubic at \(4/3\) equals \(1/27\) and is increasing above one, hence \(\eta=\log(4/3)-\log\theta_0>0\) works with \(C=1\).
This gives actual unbounded degrees testing (2) with measures bounded away from zero.
For \(\ell=b=d\) and \(a=2\), even deleting one of the \(2^d\) letters costs at most \(\log2\) in \(\log(Q/q)\), while the available margin \(d(\log2-\eta-\mu)\) exceeds \(d\log(3/2)\).

For the golden ratio, each replacement preserves value and decreases the number of ones.
At the highest discrepancy \(j\), a zero at \(j\) forces the lower part of a word avoiding \(110\) to have no consecutive ones.
Pairing positions downward from \(j-1\) bounds this part by the finite alternating-power sum, strictly below \(\alpha^{j-1}/(1-\alpha^{-2})=\alpha^j\), also for the empty part at \(j=0\).
This proves uniqueness of the terminal word at fixed length and value.
Telescoping gives the full ideal generated by the nonzero cubic difference, so \(r_3=1\) alone survives and \(1-4/3+8/27=-1/27\).
The other conjugate has modulus below one and the degree is two, outside the uniform large-degree assertion.

### Source evidence and review limits

I checked the local source inspections at their recorded scope.
Den09 v1, Section 1, pages 1–2 supplies the Haar probability normalization.
Hay59, Part I, Section 1.2, pages 3–4, formula (1.2) supplies the centered Jensen calculation including boundary zeros, giving the root sum recorded in Den09 U001.
The finite triangle injection agrees with Tao08 v3, Definition 3.1 and Lemma 3.2 on page 5.
The candidate proves this inequality directly.

Equation (6) is the graded Golod–Shafarevich inequality in Ers12 v1, Section 2.1, Theorem 2.1 and (2.1)–(2.2), pages 5–6, with \(r_1=0\) and the chosen homogeneous lifts as relations.
The candidate gives a direct proof in its growth section, where the Ers12 citation is absent.
The separate [graded comparison](../literature/Ers12/readme.md#graded) supplies the attribution.
The graph computation, truncation estimates and uniform obstructions are checked here from the candidate.

I checked the [record descent](Yin_R_G1890_v1.md#finding) and [control estimates](Yin_R_G3020_v1.md#finding) at the interfaces used above.
The earlier box, cut and last-block arguments supply methods that the candidate rederives with its own hypotheses.
I used the retained theorem statements and fixed input evidence at the indicated scopes without auditing the original publications or repeating the entire upstream proof chains.
This finding covers the specified intermediate Claim only.

### Graded attribution

At 2026-12-31T12:19 UTC I rechecked the [growth section of C1018 v1](../../claims/Yin_C_G1018_v1.md#growth) in the working file with SHA-256 `BF590C906C58AA299C6D587989A23A89B42E97B7F4FEB4D0EAE44DA3C6972758`.
The supplied replacement occurs exactly once.
Reversing it in memory removed 322 bytes and reproduced the reviewed SHA-256 `B0B2EFAC4D5CBF99771310934D45ECDBD692A740732671C4DB4EB885E00E4CAA`.
Reapplying it reproduced the revised file byte for byte.

The new citation agrees with the [local Ers12 v1 comparison](../literature/Ers12/readme.md#graded) that I consulted for the original finding.
That comparison identifies Section 2.1, Theorem 2.1 and (2.1) through (2.2) on pages 5 and 6.
Distinct letters give \(r_1=0\), and lifting bases modulo \(VI_{i-1}+I_{i-1}V\) gives a homogeneous generating family with \(r_i\) relations in degree \(i\).
The coefficientwise lower bound \(H_j-qH_{j-1}+\sum_{i=2}^j r_iH_{j-i}\ge0\) is exactly (6).
The candidate retains its direct dimension argument and uses the survey for attribution.
This resolves the citation omission recorded above for the original digest.
My [full independent finding](#finding) remains valid for the revised digest at the same intermediate scope, with the same mathematical inputs and limits.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1018_v1.md#statement) | I checked all parameters, the two uniform thresholds, the limiting series and the necessary conditions. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_G1018_v1.md#graph) | I checked the homogeneous presentation, the fiber quotient in every characteristic and the pair threshold. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G1018_v1.md#growth) | I checked the dimension inequality, the successive ratios, the normalized sum and the strict test (8). |
| [Finding](#finding) | [Count](../../claims/Yin_C_G1018_v1.md#count) | I checked integrality, real dimensions, complex pairs and the padded word bound. |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G1018_v1.md#overlap) | I checked the triangle injection, run lengths, endpoint cases and both branches of (11). |
| [Finding](#finding) | [Finite bounds](../../claims/Yin_C_G1018_v1.md#finite) | I checked alphabet dependence, rounding, the two exponents and uniformity in all free parameters. |
| [Finding](#finding) | [Subsets](../../claims/Yin_C_G1018_v1.md#subsets) | I checked both growth rates, the limit at fixed input and the uniform binary reduction. |
| [Finding](#finding) | [Decoding](../../claims/Yin_C_G1018_v1.md#decoding) | I checked the norm at the last difference, the strict gap and the order of the limits. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G1018_v1.md#controls) | I checked the cubic comparison and the golden-ratio presentation including the finite-degree limitation. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1018_v1.md#origin) | I distinguished the proposed method and task context from the mathematical premises. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | I checked the unrestricted objective and the limits of an intermediate result. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the full polynomial domain, total measure and uniform alternatives. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minima in (9), all integer competitors and the degree of every power. |
| [Finding](#finding) | [Power descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities in (17)–(19) used for the strict minimum. |
| [Finding](#finding) | [Box method](../../claims/Yin_C_G0345_v560.md#count) | I compared the embedding count at order zero with the full digit ranges in (9). |
| [Finding](#finding) | [Last block](../../claims/Yin_C_G0345_v577.md#block) | I compared division at the last occupied block without assuming the matrix criterion. |
| [Finding](#finding) | [Gap norm](../../claims/Yin_C_G0345_v576.md#norm) | I checked why taking the norm of the top difference removes the earlier unit requirement. |
| [Finding](#finding) | [Control family](../../claims/Yin_C_G1005_v2.md#statement) | I checked the range and the degree and measure conclusions of (1). |
| [Finding](#finding) | [Selected root](../../claims/Yin_C_G1005_v2.md#root) | I checked the positive root and the monic unit hypothesis for the control. |
| [Finding](#finding) | [Control measure](../../claims/Yin_C_G1005_v2.md#measure) | I checked the factor and limiting integral interfaces used for (1). |
| [Finding](#finding) | [Template theorem](../../claims/Yin_C_G0879_v1.md#statement) | I checked the fixed integral template and its positive rational factor. |
| [Finding](#finding) | [Factor estimates](../../claims/Yin_C_G0879_v1.md#factor-bounds) | I checked how the stated moment bounds give linear degree and a positive measure floor. |
| [Finding](#finding) | [Strict integral bound](../../claims/Yin_C_G0345_v306.md#limit) | I checked the quadratic integral and its comparison with the plastic number. |
| [Finding](#finding) | [Normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and normalized Haar measure in Den09 v1. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and boundary roots. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered identity (1.2) and the sign of the interior correction. |
| [Finding](#finding) | [Triangle inequality](../literature/Tao08/readme.md#triangle) | I checked attribution of the finite additive inequality to the revised preprint, Lemma 3.2. |
| [Finding](#finding) | [Graded inequality](../literature/Ers12/readme.md#graded) | I matched (6) to Theorem 2.1 and compared the two direct dimension arguments. |
| [Finding](#finding) | [Specialization](../literature/Den09/Yin_U002.md#den09-u002) | I checked the stated Theorem 14 for the control vector including torus zeros. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the records and the control. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the retained scope for the published 1971 edition. |
| [Finding](#finding) | [Record evidence](Yin_R_G1890_v1.md#finding) | I compared the selected record finding with the degree descent used for two letters. |
| [Finding](#finding) | [Control evidence](Yin_R_G3020_v1.md#finding) | I checked the selected finding at the individual factor estimates in (1). |
