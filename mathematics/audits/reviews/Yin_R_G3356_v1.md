---
author: Yin
---

# Independent review of simultaneous pivots for overlapping power intervals

## Finding

I found no mathematical gap in the full [C1031 v2 statement](../../claims/Yin_C_G1031_v2.md#statement) or its argument at the stated hypotheses.
The loss and error bounds in (2), the geometric bound on $D_+(a)/2$ in (3), the dyadic divergence of $C_{\rm mis}/R$ and all of (4) hold without the global comparison.
The first inequality of (3) and its two general positivity consequences use the balanced rational case of Theorem 2.1 with the printed reflection signs.
The argument uses no global comparison on the algebraic marks.
This finding covers the intermediate claim only and gives no Task verdict.

I completed this initial independent review for Sheng Yin at 2027-01-01T15:43 UTC as a separate Codex agent with no role in proof development.
I reviewed the entire working file `mathematics/claims/Yin_C_G1031_v2.md` at SHA-256 `FD3CFFC5C521693D6FD443ABD92D3EAFC9D1CEA4D0861100834C771B7083F741`.
I formed my initial findings from the candidate and the cited mathematical arguments, definitions and formulas before consulting assessment histories or prior project findings.
I received no proposer discussion or author defense.
I then checked the relevant input decisions, the retained norm argument following its history, prior evidence for those inputs and the scope of the source inspections.
I used the supplied delegation and the common contract solely to identify the question and normalization.

### Records and the comparison forms

Removing zeros at the origin preserves the circle mean.
Centered Jensen adds the interior corrections to the logarithm of the remaining constant term, giving $\log|c|+\sum_j\log^+|z_j|$ with multiplicities and integrable circle zeros.
This uses the Haar probability convention of Den09 and the centered formula (1.2) in Hay59.
Only the absolute height divides the primitive total measure by degree.

The coefficient bounds at multiplicative measure at most two give finiteness in bounded degree, hence $d\to\infty$.
Below $\log 2$ both extreme coefficients have modulus one after strict minimality excludes zero roots, and a proper factorization would give a lower-degree positive competitor.
The strict Smy71 threshold applies eventually to the nontorsion algebraic integer.
For $K=\mathbb Q(\alpha)$ and $L=\mathbb Q(\alpha^n)$, the extensions of each embedding of $L$ have a common modulus on $\alpha$.
Thus $\gamma=N_{K/L}\alpha$ satisfies $\mu=[L:\mathbb Q(\gamma)]m(\gamma)$, so a proper $L$ contradicts the strict record even at equality of measures.
Inversion and a rational sign preserve the generated field.

Each mark has orbit size $d$ by full degree, and their distinct heights $nh$ make these orbits disjoint.
Each line therefore receives mass at most $R/d$.
If all conjugations fixed a mark, all conjugates of $\alpha$ would be real.
The mean of $|t_j|$ for $t_j=\log|\alpha_j|$ is $2h$, and $|\alpha_j^2-1|\le 2|t_j|e^{2|t_j|}$ would bound the normalized log of a nonzero integer norm by $\log(4h)+4h<0$ eventually.
This gives positive reflection also on the diagonal blocks, uniformly in the labels.
The unit product and $1+|x|^2\ge 2|x|$ give the projective height floor $b_0$.
With $\sum_{v\mid p}n_v=1$, the total gain equals $C^0(a)/2-\mathcal L$, giving (1).

### One column for all remaining evaluations

At zero weights unimodularity gives $\mathcal A^2$, and the order-one quotient reads only the primitive row's value.
Lemma 2.2 permits increasing slots for the weighted sum.
On a free kernel a minimum output on a basis divides every output in the valuation ring, and lifting the ratios leaves a single column to multiply by the kernel generator.
In an adjacent exchange the normalized minors have the same weighted valuation at either slot after truncation at the contact by the reduction formula on p. 10.
Thus the two orders give the same total and common kernel.
Individual pivots can depend on the order.
For $j<i$, (2.5) gives $\nu_v(\theta_{s_i}\xi_{s_j})=\log p$ and $dR(p^{s_i}u)=p^{-s_i}dR(u)$, so each scalar pair contributes $t_i$ once.
This also covers negative slot indices.
With zero or one slot both contact and pivot sums vanish.

The same compatible lift of $\alpha$ gives (5) at every later slot, with the integer sign fixed by Frobenius even at two.
Equality of the signed normalized exponents gives equality of the factors $X_i/\epsilon_{n_i}$ by applying a common Frobenius power.
Conversely equality up to sign at a later evaluation forces equality of the exponents by nontorsion.
Thus the choices of centers, removals and pairs can be made uniformly over $v\mid p$.
The auxiliary signs may vary with $p,u$ on the prescribed finite partitions, with one choice across the places over $p$.
They must agree at equal $n_i p^{-s_i}$, including when the orientations differ.

The finite geometric tail gives $\sum_{j>i}t_j<t_i$ even at two.
Modulo $p$ the product $Q_i$ therefore divides $p-\xi_{s_i}$ by tilt valuation.
Lifting this single quotient yields $\xi_{s_i}=pU_i-Q_iV$.
At any remaining slot the left side has valuation $\log p$, so the evaluation of $U_i$ is a unit and the unit criterion applies.
Multiplication by $U_i$ is invertible simultaneously on all later images.
In (8) each chosen column admits a common representative in $K_i$ agreeing coordinatewise at the current and every later slot.
If its current reading vanishes, this representative lies in $K_{i+1}$ before the replacement by (7).

After suppressing $\Delta p^b$, addition takes $X$ as center when $k=0$ and keeps the center value when $X=C$.
The test column $p^ke_1$ costs $kt_i$, and $\xi_{s_i}p^ke_1,v_X$ vanish at the current reading and supply the later images of $p^{k+1}e_1,v_X$.
For the dyadic flip with $k=1$, $v_X-v_C$ lies in $p\mathcal A e_1$, so changing center preserves the module and the common pending $\rho$.
For $k\ge2$ in the dyadic opposite case, $X-C=pU$ with $U=-C$ a unit.
The second column in the proof reads $p^k-p^k=0$, and the first supplies $pv_C$ later, allowing recovery of $p^ke_1$ since $k-1\ge1$.
This costs $t_i$ and leaves $pL_{k-1}(C)$.
Every other removal has $k\ge1$ and uses $p^kv_X=p^kv_C-p^kF_i e_1$ together with the later image of $pv_C$.
These supply $pF_iL_{k-1}(C)$, charging the current valuation of $F_i$ and carrying it in $\Delta$ at all later readings.
Retaining the center when $k\ge2$ and discarding it when $k=1$ preserves the induction.

### Counting contacts and charging the differences

The common factor contributes $b_lt_l+p^{-s_l}\nu_v(\theta_{s_l}\Delta)$, accounting for the paired slots and the differences introduced strictly before $l$.
Adding the current difference once when $l\in J$ gives (9).
The pending slots share one auxiliary sign because they have the same $\rho$.
On addition their $k_l$ signs all agree with $\sigma_l$, accounting for $d_l=k_l$.
If a removal pairs opposite auxiliary signs, no pending slot matches $\sigma_l$ and $d_l=0$.
If it pairs equal auxiliary signs, all $k_l$ pending slots match and $k_l-d_l\ge1$ because $d_l=1$ at a removal requires $k_l\ge2$.
Each old opposite-sign pair supplies exactly one match.
Each equal-sign pair formed at $i$ can create a deficit of at most one match per later slot, with total cost below its own saving $t_i$.
No saving is spent twice, which proves (10).

For a removal in $J$, the removed pending slot $j$ and the center $c$ share $\rho$, even after a dyadic flip.
In (11) the exponent can use $j$ and the sign must use $c$.
At equal exponents the only surviving case in $J$ is opposite signs at an odd prime, giving valuation zero.
Otherwise the exponent difference $e$ stays nonzero for every $l\ge i$, and $\epsilon_{n_i}\epsilon_{n_c}\alpha^e$ is a nontorsion unit.
Thus each factor survives every required evaluation, including all readings after the paired slots leave the pending set.
For $q=p^{s_l-s_j}$ and $n=n_j$, the ratio of the two unsigned exponents is $(p^{s_j}u/n)/(p^{s_i}u/n_i)\le T$.
Consequently $|e|\le(T+1)qn$, and $p^{s_l}u\in qI_n\cap I_{n_l}$ forces $qn\le TN$.

The unit in (12) is common to all places over $p$ and has height $|e|h$.
For the auxiliary polynomial in C345 v730 the degree is $\ell(\ell^2-1)/6$ and the unit-circle Vandermonde bound is $\ell^{\ell/2}$.
The reversed polynomial gives the exterior bound, and the product formula divided by $\ell(\ell-1)/2$ gives $\log\ell/(\ell-1)+(\ell+1)|e|h/3$.
The factor of order one has coefficient one and all remaining finite deficits are nonnegative.
Restricting to $v\mid p$ and taking the infimum proves (12) by monotonicity.

At fixed $p,q,n,z=p^{s_l}u$ the half-open base interval determines $s_l,u$, and $q$ determines $s_j$.
The slot $j$ is removed at most once, so even repeated labels and $n_l=n$ give multiplicity at most one.
The scale at the evaluating slot gives $p^{-s_l}dR(u)=dR(z)$ and total mass at most $R'_n/q$.
Finite partitions and the bound on $qn$ justify summation.
Subtracting the integrated (10) from the scalar sum yields $\mathcal L\ge W-\mathcal E$.

For $0<x\le1$, $\ell=1+\lceil x^{-2/3}\rceil$ gives $\ell\le3x^{-2/3}$ and $(\ell+1)x/3\le4x^{1/3}/3$.
The logarithmic term costs at most $(\log3+2)x^{1/3}$, giving the constant five.
For $x>1$ the choice $\ell=2$ gives $\log2+x$.
Enlarging the sum to all positive integers through $Y=TN/n$ costs at most $5((T+1)nh)^{1/3}3Y^{1/3}+(T+1)nhY$ by integral comparison.
This is $15Z^{1/3}+Z$, proving the second bound of (2).

### Balanced rational comparison

Reciprocal length equals $R$-mass.
On an exact overlap the normalized position of $1/z$ in the reciprocal interval for $n$ depends only on $z/n$.
Splitting at one common fraction throughout a single component therefore preserves every required equality of signs and achieves half mass, with no split needed at exact balance.
The resulting $f$ satisfies $C^0(f)=C^0(a)-2W$, giving (13).

The two rational lines have zero heights and attain the allowed half mass.
Their separate scalar sums minus $C^0(a)/2$ equal $C^0(f)/2$.
The difference sign is the product of the signs and the reflection sign is its negative.
Only here is the rational hypothesis needed to obtain $C^0(f)\le C(f)-D_+(f)$.
The Laplace integral for $1/(s+t)$ gives $D_+(f)\ge0$ by absolute integrability on the compact reciprocal support away from zero.

Subdivision preserves the original form, and across different labels the new coefficient is at most $1/2$.
Inside a split label the change from $-1/2$ to $1/2$ costs exactly $R'_n[-\lambda\log\lambda-(1-\lambda)\log(1-\lambda)]$ by integrating $1/(s+t)$ from the common endpoint.
This is at most $R'_n\log2$ by concavity.
Since only one component is split, (13) bounds the total gain by $C_P(a)/2+b_0R_{\max}+\mathcal E$.
Subtracting this from the height sum plus $(C_P(a)+D_+(a))/2$ gives the first bound of (3) with the height floor.
On each reciprocal square the mean of $s+t$ is $l_n+h_n$, so the mean of its inverse is at least $1/(l_n+h_n)$.
Multiplying by $(R'_n)^2/8$ and summing gives $(T-1)R/(8(T+1))$ with nonnegative cross terms.
For $1+\delta\le T\le T_0$ and $Nh\to0$, $Z\to0$ and the square bound divided by $R$ stays positive uniformly.
For $Z\to0$ and $\limsup R_{\max}/R<1$, the component term divided by $R$ stays positive uniformly.
In both cases (2) gives $\mathcal E/R\to0$.
When $T\to1$ and $R_{\max}/R\to1$, these two explicit lower estimates can both vanish after that division.

### The dyadic example

The tiles fill $[1,X)$ with $X=2N$ and $R=1-1/X$.
The overlap for $q\le X$ is $[q,X)$, so its mass is $1/q-1/X$.
All contacts at two align and every odd-prime contact is mismatched.
For example at $N=8$ the powers of two contribute $11\log2/16$.
At three the masses for $q=3,9$ are $13/48,7/144$, and every larger odd prime contributes only at exponent one or has zero mass.
Thus the alternating signs give $C_{\rm mis}-W=7\log3/144$ here.

For all such $X$, subtracting the contact formula from $\log(X!)/X$ leaves the sum of $\Lambda(q)(1-\{X/q\})/X$ over $q\le X$.
The central binomial coefficient bounds each dyadic block $(m,2m]$ by $2m\log2$ since its floor difference is nonnegative everywhere and one on that block.
Summing gives at most $2X\log2$ for the unweighted sum of $\Lambda$.
Integral comparison for $\log(X!)$ now gives (14).
Removing at most $\log2$ for the prime two proves $C_{\rm mis}/R\to\infty$.
Constant signs at two and $(-1)^{s_i}$ elsewhere are compatible and capture every odd-prime first power.
The omitted higher powers cost at most $\sum_{m\ge2}\log m/(m(m-1))$, giving the stated finite $B_*$ after including two.

For the cutoff $N_*$ the retained slots form an initial segment in increasing order for each $p,u$.
Using identical marks there preserves every earlier pivot.
At an appended slot $i$ the first coordinate column times $\prod_{j<i}\xi_{s_j}$ has weighted valuation $(i-1)t_i$ by (2.5), exactly the added scalar contact.
This includes an empty initial segment and proves $\mathcal L\ge\mathcal L_*$ after integration.
Here $Z_*=6N_*h\le6$ and the truncated mass is at most one.
The loss is therefore at least $\log(2N_*)-1-2\log2-B_*-15\cdot6^{1/3}-6$.
Using $C_P(a)/2\ge-\Gamma_0/4$, $C^0(a)\le\log(2N)$ and $2N_*\ge\min(N,h^{-1})$ gives the subtracted constant $\Gamma_0/4+1+(5/2)\log2+B_*+15\cdot6^{1/3}+6$ in (4).
The main term equals $\min(\log N,\log(1/(Nh^2)))/2$, which diverges under both stated limits.

### Source coverage and limits

I found the cited source evidence adequate for these uses.
I checked the cited passages on pp. 7–11 of the local Ope26w PDF of 14 December 2026, including the rendered coefficients on p. 9, at SHA-256 `CEB103A5340739235684658F612F1EEEBAE88FFA1BA492C72710CF0FD58598B1`.
I accept the stated Fontaine ring properties and checked the value-layer use of Lemma 2.2, including its order convention.
The earlier literature inspections supply the other normalization and reciprocity inputs at their recorded scopes.
I did not re-audit the underlying foundational proofs or the global proof in Parts II–IV.
The argument treats value readings at zero weights with the identity metric and leaves higher layers, optimized flags and metrics outside its conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1031_v2.md#statement) | I checked all quantifiers, (2)–(4), the two positivity regimes and the dyadic limits. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1031_v2.md#origin) | I checked the comparison with the compatible chains and the earlier mismatched contact cost. |
| [Finding](#finding) | [Data](../../claims/Yin_C_G1031_v2.md#data) | I checked the records, normalizations, marks, slot weights, (1) and the precise rational assumption. |
| [Finding](#finding) | [Kernel factors](../../claims/Yin_C_G1031_v2.md#columns) | I checked the compatible lifts and the simultaneous congruence in (5)–(7). |
| [Finding](#finding) | [Common submodule](../../claims/Yin_C_G1031_v2.md#pairing) | I checked (8), all transitions, the center rule and common choices over each prime. |
| [Finding](#finding) | [Contact counts](../../claims/Yin_C_G1031_v2.md#count) | I checked the pivot charges and the use of each pair saving in (9)–(10). |
| [Finding](#finding) | [Difference factors](../../claims/Yin_C_G1031_v2.md#errors) | I checked (11)–(12), nonvanishing, injectivity, the weighted integrals and both constants in (2). |
| [Finding](#finding) | [Component split](../../claims/Yin_C_G1031_v2.md#balance) | I checked balancing, (13), the signs, entropy cost, square bound and positivity deductions. |
| [Finding](#finding) | [Dyadic intervals](../../claims/Yin_C_G1031_v2.md#dyadic) | I checked (14), the parity choice, the prefix comparison, the absolute constant and divergence in (4). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1031_v2.md#scope) | I checked the simultaneous degeneration of the explicit lower estimates and the stated restrictions. |
| [Finding](#finding) | [C1031 v1 decision](../../claims/Yin_C_G1031_v1.md#decision-conditional-interval-comparison) | I checked the conditional scope of the predecessor and the first rational class used here. |
| [Finding](#finding) | [C1031 v1 definitions](../../claims/Yin_C_G1031_v1.md#input) | I checked the weighted gains and the normalization of both kernels in (1). |
| [Finding](#finding) | [C1031 v1 statement](../../claims/Yin_C_G1031_v1.md#statement) | I checked the mismatch definition and the comparison with the earlier order-one bound (3). |
| [Finding](#finding) | [C1031 v1 marks](../../claims/Yin_C_G1031_v1.md#marks) | I checked the orbit sizes, nonreal conjugate and sign on the whole square. |
| [Finding](#finding) | [C1031 v1 signs](../../claims/Yin_C_G1031_v1.md#signs) | I checked the balanced scalar identity, rational hypothesis and integral of squares in (9). |
| [Finding](#finding) | [C1031 v1 sum](../../claims/Yin_C_G1031_v1.md#sum) | I checked (20) for nontorsion units of either sign. |
| [Finding](#finding) | [C1031 v1 limits](../../claims/Yin_C_G1031_v1.md#limits) | I checked the distinction between compatible order-one tests and the remaining restrictions. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), finite attainment, strict decrease, the unit property, reciprocity and full degree. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the relative norm identity and multiplicity in (17)–(19) as used by C933. |
| [Finding](#finding) | [C345 v730 estimate](../../claims/Yin_C_G0345_v730.md#statement) | I checked the hypotheses, local degrees and order-one coefficient in (1). |
| [Finding](#finding) | [C345 v730 proof](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the degree, determinant bound and product formula giving the complete finite-place estimate. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in v1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and zeros at the origin. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zero convention on printed pp. 3–4. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked absolute local weights and the valuation conversion. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial convention and division by degree. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on p. 169 used by C933. |
| [Finding](#finding) | [Smy71 U001 evidence](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope and irrelevance of the constant endpoint to the record argument. |
| [Finding](#finding) | [Ope26w edition](../literature/Ope26w/readme.md#edition) | I matched the dated edition and printed page numbers to the local PDF. |
| [Finding](#finding) | [Ope26w U001 definitions](../literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) | I checked the local data, weighted pivot sum, stability and printed theorem signs. |
| [Finding](#finding) | [Ope26w U001 limits](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked the scope of Lemma 2.2 and the outstanding global proof. |
| [Finding](#finding) | [Ope26w p. 7](../../literature/pdf/Ope26w.pdf#page=7) | I checked the finite places, projective height and allowed equality in stability. |
| [Finding](#finding) | [Ope26w p. 8](../../literature/pdf/Ope26w.pdf#page=8) | I checked the evaluations, kernel generators, common input, order-one quotient and (2.1)–(2.2). |
| [Finding](#finding) | [Ope26w p. 9](../../literature/pdf/Ope26w.pdf#page=9) | I checked (2.3)–(2.4), the statement of Theorem 2.1 and the subdivision identity. |
| [Finding](#finding) | [Ope26w p. 10](../../literature/pdf/Ope26w.pdf#page=10) | I checked unit detection, contact (2.5), pivot existence and the adjacent exchange in Lemma 2.2. |
| [Finding](#finding) | [Ope26w p. 11](../../literature/pdf/Ope26w.pdf#page=11) | I checked order independence of the weighted sum and the scalar calculation. |
| [Finding](#finding) | [L467 v1 chains](../../ledger/Yin_L_G0467_v1.md#spectral-unit-tests) | I checked the common annihilating column on compatible unit chains as context. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the full polynomial domain and total measure convention for context. |
| [Finding](#finding) | [R3346 v1](Yin_R_G3346_v1.md#finding) | I compared the prior checks of the rational signs and power marks in C1031 v1. |
| [Finding](#finding) | [R3347 v1](Yin_R_G3347_v1.md#finding) | I compared the prior checks of the first rational comparison and the orbit argument. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of strict records in C933 v35. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the earlier self-review of the relative norm descent only. |
| [Finding](#finding) | [R562 v870](Yin_R_G0562_v870.md#finding) | I checked the prior coverage of the cyclotomic inequality in C345 v730. |
