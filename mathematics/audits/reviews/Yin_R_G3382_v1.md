---
author: Yin
---

# Independent review of the discriminants in C1035 v1

## Finding

I found no mathematical gap in (1)–(6) at the stated scope of the external inputs.
The simultaneous approximation and the bounds (11) hold independently of (13).
The simple prime estimate, the independent signs and the discriminant and quotient conclusions use (13) with the verification assumptions specified below.
This finding concerns one common anchor on a hypothetical sequence of strict records and makes no Task decision.

I completed this review for Sheng Yin at 2027-01-01T17:25 UTC as a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the argument.
I checked the entire working [candidate](../../claims/Yin_C_G1035_v1.md#statement), all 429 lines and 25,488 bytes, at SHA-256 `6CB6B580317527C4AF17851F4758D220F8CDE0E7B43C9EDB0326BF7895F8C72B`.
I first examined the candidate and the relevant mathematical arguments in its cited Claims with assessment histories withheld.
I formed my initial findings before consulting the fixed input decisions, source inspections and earlier review findings.
I received no development dialogue or author defense.
The mathematical prefixes of C933 v35 and C944 v5 through bytes 27,255 and 21,891 respectively match the digests in R1890 and R2358.

### The records and the common embeddings

The Haar integral after removing the zero roots has Jensen correction $\log(1/|\beta|)$ for each interior root, zero correction at a circle root and an integrable boundary logarithm.
Adding the correction to the logarithm of the absolute constant term retains $\log|a|$ and precisely the positive root logarithms.
For the primitive integer minimal polynomial with positive leading coefficient, division by its degree gives the absolute height.

At bounded degree the coefficient bounds $2\binom ji$ at measure at most $\log 2$ give attainment and force $d\to\infty$ when the positive minima shrink.
Failure of the full gap would give infinitely many strict drops.
Below $\log 2$ the extreme nonzero coefficients have modulus one, a zero root is removable and a factorization into positive degrees gives a smaller-degree positive competitor.
Thus the roots are conjugate nontorsion units, and eventually $e^\mu$ lies below Smyth's strict threshold for reciprocity.
The exceptional constant case of the coefficient lemma is absent from that theorem's application.
For $K=\mathbb Q(\alpha)$ and $B=\mathbb Q(\alpha^n)$ all extensions of a given embedding of $B$ give the same modulus on $\alpha$.
Consequently $\gamma=\mathrm N_{K/B}\alpha$ has total measure $\mu/[B:\mathbb Q(\gamma)]>0$, impossible at lower degree.
This proves distinctness of the powered roots for every $n\ge1$, including a varying $N$.

Bilu's theorem applies in dimension one since proper subgroups are finite and $h(\alpha)=\mu/d\to0$.
The bound $|\alpha_i|\le e^\mu<2$ makes the truncation at $\log 3$ exact, and the continuous test supported in $|1-w|<1/4$ has a fixed positive Haar mean.
The orbit and its probability weights are the same for any anchor, and each embedding extends to $E$ equally often.
Thus $Y\sim\kappa N$ with $\kappa>0$ and the good fraction has an absolute positive lower bound.
Each height error in (7) divided by $Y$ is $O(\mu/d+1/N)$.
This excludes $X_i=0,-4$ eventually, and evenness of $N$ places a square root of $X_i$ in $L$.
The monic quadratic with constant coefficient one gives inverse integral roots and its discriminant $X_iD_i$ gives the claimed field.
For a unit the mean absolute log modulus is twice its height, and the trace comparison loses at most $\log 2$.
On the same good embeddings for every label one has $|\sigma X_i|\le 2^{-N}$, so either root is within $2\cdot 2^{-N/2}$ of one.
For instance $c=(\log 2)/(4\kappa)$ works eventually in (3).

### Changing fields and removing prime divisors

At a prime over $p$, the local degree $ef$ multiplies the normalized order $\operatorname{ord}/e$, giving the weight $f\log p/n_F$ per unit of integer order.
In a relative extension $\log\mathrm N\mathfrak q=f(\mathfrak q/\mathfrak p)\log\mathrm N\mathfrak p$ and $\sum_{\mathfrak q\mid\mathfrak p}ef=[F:B]$ by the local ranks, proving (8).
The same weights give the finite part of the reciprocal height in (12), also for elements with denominators.
The trace dual of the base extended to the upper ring lies in the upper trace dual, by transitivity and integrality of relative traces.
Inversion of ideals and (8) therefore give $\delta_F\ge\delta_B$.
The norm of the different and its primewise lower bound in (9) allow wild ramification.

In C944 v5 the local inclusion of the basis module in its generated fractional ideal contributes an integral index squared.
The trace determinant of the fractional ideal contains the square of its norm, and the finite projective sum supplies the negative logarithm of that norm per absolute degree.
The determinant bound with row length at most $\sqrt b$ times the maximum gives $\log b$ after squaring and normalization.
For the power basis the maximum is $\max(1,|\xi|_v)^{b-1}$ at every place, also for $b=1$.
Thus adjoining each original root costs at most $B_d=\log d+2\mu$ over any base.
This gives $n_{K_i}\le d^2$, $\delta_{K_i}\le2B_d$ and cost at most $dB_d$ both from $\mathbb Q$ to $L$ and from $\mathbb Q(z)$ to $L(z)$.
The ratio $dB_d/Y$ tends to zero by the stipulated lower growth of $N$.

For $w_i=-X_i/4$ in $K_i$, the excluded values zero and one are impossible, and $w_i-1=-D_i/4$.
Both heights are $Y+O(N\mu/d+1)$.
Only primes of $t$ or two can support $w_i$, with total weight at most $h(t)+\log 2$ by the integral norm bound and (8).
With $A=32^{18}$, for every fixed integer $R\ge4$ the estimate (13) therefore gives
$$
0\le \max_{\alpha,i}\frac{\mathcal E_{K_i}(w_i)}Y
\ll \frac{1+O(\mu/d+1/N)}R+
\frac{R^3+R^A((1+2\log d)^A+2B_d)}Y .
$$
The second term tends to zero since the exponent is fixed and $(1+2\log d)^A=o(d)$.
The absolute implied constant permits sending $R$ to infinity after taking the upper limit.
Subtracting the excess gives weight $Y+o(Y)$ for the positive orders.
Orders at least two cost at most the excess by (12), and the dyadic loss is at most $\log 2$.
Away from two the order of $w_i-1$ equals the order of $D_i$, proving (14) uniformly.

Over $T_i$ the lifted order is exactly the relative index $e$.
For $e>1$ the lost weight $e\ell_L$ is at most twice the contribution of the absolute different since the absolute index is at least $e$.
The total loss per label is at most $2\delta_L=o(Y)$.
At a shared odd prime both $X_i$ and $X_j$ reduce to the unit $-4$, so cancellation of $t^N$ is valid.
The difference $(\alpha_i/\alpha_j)^N-1$ is an algebraic integer since both roots are units, and it is nonzero by power preservation.
For each $i$ summing the norm bounds over all other labels costs at most $2N\mu+d\log 2$, whose ratio to $Y$ is $O(\mu+d/N)=o(1)$.
Thus (4) gives simultaneously nonempty disjoint sets for all late records.

### Signs, discriminants and quotients

A prime in $S_i$ detects each square class product involving $i$ by odd order.
In the induction on the square roots, distinct basis monomials have distinct lists of signs.
A square root of the next radicand in the preceding field would be a common eigenvector for those signs and hence a scalar multiple of one monomial, contradicting independence.
Each step doubles the degree and extends every earlier sign choice.
The coefficient comparison identifies $I(z)$ with the union of the occurring subsets.
Every sign pattern fixing $z$ fixes each occurring monomial, so the fixed field theorem for the characteristic zero splitting field over $M=L(z)$ puts each of them in $M$.
This also covers a lone product of many square roots with a large stabilizer.

For each active $i$ and every prime of $M$ above $S_i$, an occurring product containing $i$ has twice its order equal to the relative index $e$.
This forces even $e$ and absolute different exponent at least $e-1\ge e/2$.
Formula (8) gives one half of the base weight after summing over all primes above it.
Disjointness prevents repeated contributions even when several products contain $i$.
For the opposite inequality the integral order with basis $1,u_i$ over each intermediate field $B$ has absolute trace blocks $2T,2TC$.
Their determinant in absolute value is $|\operatorname{disc}B|^2|\mathrm N_{B/\mathbb Q}(4D_i)|$.
Division by the square of the integral index can only decrease this value, and division of the logarithm by $2n_B$ gives (18), including the dyadic cost.

Let $r$ be the maximum over anchors and labels of the absolute deviations from $Y$ of $\ell_L(S_i)$ and $\log4+h(D_i)$.
Then $r=o(Y)$.
By (19) the error for $\delta_M-\delta_L$ is at most $sr/2+dB_d$, and (11) bounds the additional absolute error for $\delta_{\mathbb Q(z)}$ by $dB_d$.
Division by $sY$ gives uniform convergence for $1\le s\le d$ without any dependence on the coefficients of $z$.
For $s=0$ only the constant monomial can occur, including the zero element, and monotonicity applies inside $L$.

Each of the two relevant flips inverts its own quadratic unit, which differs from both signs of one.
Thus the quotient has exactly two active indices and is a unit different from one.
The three original roots and two quadratics give the upper degree $4d^3$, also when the anchor repeats a label.
The identity $z/(\epsilon_i z)=y_i^2$ gives $2h(y_i)\le2h(z)$, and subadditivity supplies the upper bound.
On the common good set the denominator has modulus at least $1-e^{-cY}$, so the negative logarithm contributes at least $cY-\log4$ there.
Equal extension counts preserve the mean on restriction to $\mathbb Q(z)$.
For fixed $R$ the degree term in (13) is $o(Y)$ while the discriminant term divided by $Y$ tends to $R^A$.
This precludes the limiting contradiction of C1034 at this scale, even after extending the field.
With two anchors the congruence in the final section is valid since both factors in the denominator are local units.
The bound $Nh((1-a)/(1-b))=O(N)$ alone permits a loss of order $Y$ even for one pair, so the separation estimate stays confined to a common anchor.

### Source evidence and limits

I found the indicated source evidence sufficient at the claimed depth.
I used the local inspections for the integral, height, reciprocity, equidistribution, different and fixed field statements and R1890 for the Mil96 attribution.
The sign induction and the order determinant are explicit in the candidate.
I used these source records without reopening the original documents or auditing Bilu's proof.

ND26 Theorem 2.1 counts each prime with positive order of $w-1$ once and multiplies the full discriminant term by $R^A$.
The ND26 and Ser26 U001 digests and the R2334 digest agree with the inputs recorded in R2337.
The substitute covering bound has logarithm $O(h+1+\log n_F+\delta_F)$, sufficient for the auxiliary height without the sharper attribution on page 7.
Writing $V=R^{32}$ for the source size, the range uses two rounds, depth two, unit modulus, width $27\le32$ and threshold $T=R^A((1+\log n_F)^A+\delta_F)$.
For bounded $R$ or $h<T$ the elementary excess bound $h+\log2$ suffices.
Otherwise an absolute lower cutoff on $R$ allows $H=Rh$ and $H/V^2=h/R^{63}\le h$.
The two tests use one prime beyond the cutoff and a common point and valuation sets fixed before choosing the test polynomials.
The first decay and the strict weight bound force the first coordinate to have modulus at most one on the second set, where the second family clears the constant one.
The resulting contradiction yields the mean bound used for $\mathcal E_F(w)\le6h/R+40R^3(1+\rho_F(w))$ in this range.

I rely on the recorded transcription of the two intermediate Witt declarations at Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, the reported build and external checks, export fidelity, correspondence to that release and the checkers' trusted foundations.
Both declarations lie outside the direct challenge targets.
J218 traces references without type checking.
I performed no new build, export traversal, kernel check or independent proof of Witt vanishing.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1035_v1.md#origin) | I checked which comparisons motivate the common anchor. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1035_v1.md#statement) | I checked the full hypotheses, normalizations, quantifiers and conclusions (1)–(6). |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G1035_v1.md#scale) | I checked record descent, both continuous tests, the heights and simultaneous approximation for either root. |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G1035_v1.md#fields) | I checked (8)–(11) over arbitrary bases, including the field generated by the element. |
| [Finding](#finding) | [Excess](../../claims/Yin_C_G1035_v1.md#excess) | I checked (12)–(14), the support of the scaled power and the order of the two limits. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G1035_v1.md#separation) | I checked the discarded relative indices and the entire sum in (15) for each label. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G1035_v1.md#signs) | I checked independence, every sign change, the stabilizer and (16). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G1035_v1.md#descent) | I checked (17)–(19), the uniform errors for positive support sizes and the zero case. |
| [Finding](#finding) | [Quotients](../../claims/Yin_C_G1035_v1.md#pairs) | I checked all of (6) and the residual discriminant term in (13). |
| [Finding](#finding) | [External inputs](../../claims/Yin_C_G1035_v1.md#sources) | I checked the division of unconditional and qualified results and the evidence behind (13). |
| [Finding](#finding) | [Several anchors](../../claims/Yin_C_G1035_v1.md#limits) | I checked the congruence and the loss of the small error bound for different anchors. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the unchanged individual objective as context only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted polynomial domain with the record hypothesis. |
| [Finding](#finding) | [C1034 v1](../../claims/Yin_C_G1034_v1.md#images) | I compared the two-image construction with simultaneous approximation at one anchor. |
| [Finding](#finding) | [C1028 v22](../../claims/Yin_C_G1028_v22.md#images) | I identified the pair comparison as motivation only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all degree competitors, reciprocity and the norm descent for arbitrary powers. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula, relative local weights and equal extension counts. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree and norm calculation (16) underlying the weights. |
| [Finding](#finding) | [C944 v5](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked the general relative basis inequality (5) with maximum norms. |
| [Finding](#finding) | [C1034 v1](../../claims/Yin_C_G1034_v1.md#field) | I checked the specialization to a power basis over an arbitrary ground field. |
| [Finding](#finding) | [C901 v624](../../claims/Yin_C_G0901_v624.md#excess) | I checked (7) for positive finite orders and both members of every complex pair. |
| [Finding](#finding) | [C933 v27](../../claims/Yin_C_G0933_v27.md#signs) | I checked the basis induction and extension of sign choices. |
| [Finding](#finding) | [C933 v33](../../claims/Yin_C_G0933_v33.md#proof) | I compared the odd valuation step without importing the dyadic splitting or conductor formula. |
| [Finding](#finding) | [C345 v73](../../claims/Yin_C_G0345_v73.md#relative) | I checked the integral index comparison used for a quadratic order. |
| [Finding](#finding) | [C1034 v1](../../claims/Yin_C_G1034_v1.md#excess) | I identified the small discriminant required by the limiting comparison. |
| [Finding](#finding) | [C1028 v7](../../claims/Yin_C_G1028_v7.md#sources) | I checked the verification conditions for the asymmetric estimate alone. |
| [Finding](#finding) | [C1034 v1](../../claims/Yin_C_G1034_v1.md#sources) | I compared the retained scope of the covering and Witt inputs. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and the logarithmic convention in version 1. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction after removing roots at zero and the source of the correction. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the disputed height convention is absent from the candidate. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) with a nonzero center value and integrable circle zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, leading coefficient and degree divisor. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked integer orders, absolute norms and absolute height in the cited version. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the record argument. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked the separate constant endpoint against the recorded theorem scope. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#bil97-u001) | I used the recorded statement inspection of Theorem 1.1 in the published edition. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked strictness, the full orbit measure and bounded continuous tests in dimension one. |
| [Finding](#finding) | [ND26 U002](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the Con26g Theorems 4.8 and 4.13 normalization and primewise lower bound. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the trace dual, absolute different norm and ramification inequality. |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the relative degree factor in the tower identity underlying C944 v5. |
| [Finding](#finding) | [Mil96](../../literature/pdf/Mil96--v4.03.pdf#page=235) | I used R1890 for the attribution to version 4.03, Chapter VII, Appendix A, Theorem A.3, printed page 226. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field statement for the splitting field over the intermediate field. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I matched the record and sign checks and the exponent-two attribution to their stated scope. |
| [Finding](#finding) | [R2358 v1](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I checked the local index, fractional norm sign and row estimate for (5) in C944 v5. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the full Theorem 2.1 statement on page 6, the exponent on page 10 and the absolute constant. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#charts) | I checked the finite step weight and the averaged lower bound in Lemma 2.2. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#approximation) | I checked the sufficient covering substitute and its auxiliary height cost. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#witt) | I checked the two chart families and the order of the tests in Lemma 2.3. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#auxiliary) | I checked the weight bounds for clearing and elimination at the chosen prime. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#conclusion) | I checked the small height case, absolute cutoff and all powers of the integer parameter. |
| [Finding](#finding) | [Ser26 edition](../literature/Ser26/readme.md#edition) | I matched the pinned release and the two declaration locators in the source record. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#parameters) | I checked the numerical specialization and applicability to arbitrary number fields. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#charts) | I checked the degree, width, multiplier and unit modulus hypotheses. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#chain) | I checked the common prime, fixed valuation sets, decay and final vanishing test. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the stated external verification assumptions and the intermediate status of both declarations. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#range-and-input-point) | I checked the number field instance and the range including equality. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#the-two-tests) | I checked the order and weights of both tests at one Witt point. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I compared the selected declaration identifiers and the limits of the external checks. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#simultaneous-approximation-and-the-covering-constant) | I checked the covering argument and the uniform height cost. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#the-two-step-input-and-the-polynomial-criterion) | I checked how the two-step input gives the bound on the first mean. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked that the implied constant is absolute and the dependence on the external checks is preserved. |
| [Finding](#finding) | [J218](../../computations/programs/Yin_J_G0218/readme.md#results) | I compared the reported reachability and expression identifiers at the scope of a reference traversal. |
