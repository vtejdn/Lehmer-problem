---
author: Yin
---

# Moving targets at two dyadic powers and the determinant criterion

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T20:44 UTC I found the [fixed proof](../../claims/Yin_C_G0917_v22.md#statement) mathematically sound and recommend acceptance at its stated scope.
This covers (1)–(6), the Euler equivalence, arbitrary finite cancellation and the **sufficiency** of (7) and its four-cost variant.
Neither upper bound is proved.
The last example has a limitation explained below.
This finding makes no adoption and gives no completion verdict on the [common contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).

Yin is the record author.
I am a separate Codex reviewer with no role in the development or repair and received no proposer discussion, defense or earlier verdict on this candidate.
The requested and initially verified SHA-256 is `77FE8D491BD8A0A354B9B3E36F2C9CD47153D1205B6ED43F7099AD04DAB10003`.
The working file changed before my first full reading to SHA-256 `E66D3179D3379D8038FD7497ED113C4F96AF57CA0EB4E17165B31D72591017FE`.
I formed my first findings from that text and the actual mathematical inputs before consulting the earlier dependency reviews.
On detecting the change I reversed only the candidate's intervening patch in memory and verified the requested digest.
I read the recovered text, compared both versions in full and rechecked the three affected passages.
All candidate line numbers and bindings refer to the requested 12,546 bytes, 216 lines.
The three differences specify the subject of line 36, explain field generality after line 110 and expand lines 178–179.
They clarify the same mathematics under the readings checked below.

### Measures and the scaled coefficient (lines 16–100)

The [probability integral](../literature/Den09/Yin_U001.md#mahler-measure) uses natural logarithms and total measure.
By [Hayman, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001), for a nonzero polynomial starting with \(x_lz^l\) the mean at depth \(s\) is \(\log|x_l|-ls\) plus the nonnegative interior zero sum after removing \(z^l\).
Boundary zeros have integrable logarithms and zero weight.
A pair maximum has integrable logarithm by comparison with a nonzero entry and a constant upper bound.
Both means are nonincreasing with depth by subharmonicity.
The mean of \(\log|\sigma x_l|\) over all embeddings is the log absolute norm divided by the field degree, hence nonnegative for a nonzero algebraic integer.
Every embedding repeats equally often under extension.
Nonzero products add costs, monomials \(z^l\) cost zero and identically zero forms are omitted throughout.

Line 36 concerns \(F_j\) in line 35.
Its coefficients are integral symmetric functions of the full conjugate list, hence rational integers.
The twist multiplies the coefficient of degree \(i\) by \(\xi^i\), giving a coefficient in \(\mathcal O_K\) that need not be rational.
Each base \(\beta^j\) contributes \(j\log^+|\beta|\), so both versions have measure \(j\mu\) in every embedding.
An embedding extends to any required splitting field and sends torsion bases to torsion bases, preserving their zero costs.
The estimate averages simultaneous conjugates of all coefficients and \(\xi\).

In [G0917 v5, (1)](../../claims/Yin_C_G0917_v5.md#coefficient) take \(F=Y^\sigma(e^{-1/g}z)\), \(G=X^\sigma(e^{-1/g}z)\).
Constant terms are one and injectivity preserves \(g\), so the coefficient of \(G-F\) at \(g\) is \(e^{-1}\sigma c\).
The first inequality works with different degrees, including a constant polynomial, since zero bases change neither reflected factors nor logarithms.
For \(M'=m(F)+m(G)\), the two differentiated boundary factors together cost at most \(e^{M'}\) after division by \(g\), by Parseval and the weights \(1-2j/g\).
The remaining Fejér weights \(1-j/g\) come from the nonnegative kernel \(\left|\sum_{j=0}^{g-1}e^{ijt}\right|^2/g\) of mean one.
The positive Fourier coefficients of the log-modulus difference are half the analytic coefficients, also for circle roots by square summability of \(1/k\).
Its absolute integral is \(2h_{1/g}-M'\), giving \(1+4h_{1/g}-2M'\) after division by \(e^{M'}\).
Here \(M'\ge0\) by the constants and \(\mathbb E M'\le M\) by radial monotonicity and product additivity.
The geometric mean of the scaled left side is \(e^{-1}N_K(c)e^{-\mathbb E M'}\), at least the left side of (4).
This proves (4) by arithmetic-geometric averaging before any denominator clearing.

### The two triples and the cost of clearing (lines 102–130)

After the common monomial is removed, each cleared row is integral, obeys the sum relation and is nonzero at zero.
The minor is \(d_1d_2UV(X-Y)\ne0\) of order \(J=g+k\ge1\) with \(k\) computed after removal.
Two vanishing row sums would force a zero minor.
I checked [G0917 v20, (5)](../../claims/Yin_C_G0917_v20.md#determinant) through its [order split](../../claims/Yin_C_G0917_v20.md#orders).
Although its rotation application uses a cyclotomic field, the comparison works for any number field.
The arithmetic lower bounds use the nonzero integral norms of first coefficients, including the first determinant coefficient.
There are finitely many embeddings for each input and all estimates use their uniform mean.
No Galois action on the field is required.

For the two fixed target triples, [the disk inequality](../../claims/Yin_C_G0917_v20.md#ahlfors) counts distinct interior preimages with coefficient one after division of spherical area by \(4\pi\).
Nonconstant meromorphic maps past the closed disk have isolated finite fibers there, are open and orientation preserving with branching, and have finite spherical boundary length.
For \(S\le n+k_0 L\), Cauchy–Schwarz gives \(L^2\le8\pi^2rS'(r)\).
Integrating where \(S(d)>n\) costs at most \(8\pi^2k_0^2/\log(1+\eta)\) beyond \(n\).
Constant maps have zero area.
Common zeros add their smaller order to the Riesz measure of the log Euclidean norm.
A preimage of \(0,\infty,1\) after cancellation still forces a zero of a cross-product or of the minor.
The [local argument](../../claims/Yin_C_G0917_v20.md#local) controls both row potentials using the third value \(-1\) and row zeros.
The Green kernel on the inner quarter disk is bounded above by \(\log(8d/|z-w|)\) with integral \(O(d^2)\).
At a point of bounded combined loss each row has two entries at least half its maximum, so a cross-product of distinct indices controls the product of the row norms up to a factor eight.
Jensen on the disk of radius \(2d\) there gives weight at least \(\log(8/5)\) on the original disk.
This saves one determinant count, leaving two in (9).

In the [radial integration](../../claims/Yin_C_G0917_v20.md#radial), the substitution \(z^h\) multiplies orders by \(h\) and divides each nonzero root depth by \(h\) with \(h\) lifts.
At \(s/h\) both weighted counts and \(Js\) are preserved with the substituted order.
Uniform convergence to the nonzero constant vectors on the inner disk bounds the central tail via (13), and common atoms cost at most the ordinary Jensen sums.
The two disk weights (15)–(16) compare areas at depth \(s\) to counts at \(s/2\) by nonnegative integration.
The integral of the constant over centers of depth \(t\le16/J\) costs \(O_\eta(1+\log(1/(Js)))\).
For deeper centers with a zero of any \(X_l\) in \(4E_c\), the row zero count in \(64E_c\) covers that cost.
On the others the Poisson majorant works for complex coefficients and common boundary zeros by reflection and the same logarithmic boundary limit.
By Jensen and the norms of the constant terms, the angular and embedding mean of the sum of the nonnegative losses is at most \(W(s)\).
Thus the bad fraction is bounded by \(\min(1,16W(s)/(Jt))\), costing \(O_\eta(1+\log(2+W(s)))\) even at \(W(s)=0\).
On good disks the Harnack factor three leaves decay exponent \(9/32-\eta>1/4\) in units of \(Jt\).
Cauchy's estimate then gives \(O(e^{-Jt/2})\) in area, integrable against \(dt/t\) from \(16/J\).

The proportional nonzero constant rows give equal orders truncated at \(J\), by division by a shared nonvanishing coordinate.
A coordinate of order at least \(J/2\) is high in both rows.
For a nonzero high entry, the remaining coordinate vanishes at preimages of the third value of the row quotient, namely \(-1\) for the pair \(1,2\) and \(1\) for the other pairs.
This gives (12) with \(\kappa=0\), so absorbing the logarithm bounds the row pair at \(s=1/J\).
An identically zero high entry leaves just the other entry's mean, bounded above by its boundary mean.
The full row maximum costs at most an extra \(\log 2\) by the sum relation.
Otherwise at most one coordinate has positive order and each pair loses order \(r_{ij}<J/2\) upon normalization.
The common minor gives three bounds (18), each with error at most \(\log2+1/2\) since \((J-r_{ij})s/2\le1/2\) and its first coefficient has nonnegative mean logarithm.
Averaging supplies the divisor three.
With \(\eta=1/1024\), \(\delta=(1+\eta)\eta\), the ratio from (15)–(16) gives coefficient at most
\[
 \frac23\frac{(1+\eta)^5(1+\delta)^2}{(1-\eta)^2(1-\delta)^3}<\frac34
\]
on \(W(s/2)\).
Absorbing \(W(s)/8\) for the logarithmic error leaves a factor below \(6/7\).
For each fixed input the remainder tends to zero since \(W(0)<\infty\), and \(\sum_{j\ge0}(6/7)^j(1+j\log2)\) is an absolute constant.
Each averaged normalized pair is nonnegative, and restoring its monomial subtracts \(r_{ij}/J\).
This verifies the absolute comparison including \(J=1\).

Write \(\ell=\log(d_1d_2)\), \(w=\sum_i\mathcal M_K(W_i)\) and let \(R\) denote the right side of (3) without its implicit constant.
Clearing adds \(\log d_i\) for each nonzero entry and zero for a zero entry.
Thus the six costs sum to at most \(S\), and \(w\ge-\ell\) since \(d_iW_i\) is integral.
Consequently \(R\ge1\) and \(2R-(1+S)=1+M+w+\ell\ge1\).
Since \(J\ge g\), the mean at \(1/g\) is bounded above by that at \(1/J\).
Factoring out \(d_1d_2UV\) almost everywhere, including when there are shared circle zeros, gives
\[
 \mathbb E h_{1/J}(X,Y)
 =\mathbb E h_{1/J}(d_1d_2 UVX,d_1d_2 UVY)-\ell-\mathbb E m_{1/J}(UV).
\]
Jensen at the first nonzero coefficient of \(UV\) bounds the last two terms together by \(-\ell+k/J\le1\).
If \(C_0\) is the absolute comparison constant in v20, (4) therefore gives
\[
 N_K(c)e^{-M}\le e(5+8C_0)R .
\]
This accounts for the two logarithms of the denominator product in (3) with no exponential loss.

### Compatibility and the surviving coefficient (lines 38–56 and 132–186)

The full power polynomial for \(2a\) is obtained from the one for \(a\) by squaring every root.
In the monic coefficient vector, entry \(x_i\) transforms by an integral polynomial \(x_i^2+2Q_i(x)\) by symmetric functions modulo two.
The map fixes integer vectors modulo two and gains one digit on inputs congruent modulo \(2^s\), \(s\ge1\).
Starting at \(P\), the initial congruence and \(t\) further steps give \(2^{t+1}=2a\) even with repeated residues.
Reversal preserves the congruence.
Equivalently the companion matrix in MP10 has prime two and exponent parameter \(t+1\).

Since \(F_b(0)=1\), division is integral in the formal series ring, giving \(1+2azD\).
For \(a>1\) the scaled coefficient \((2a)^m\binom{1/a}{m}\) has valuation \(m-v_2(m!)\ge1\) at two for \(m\ge1\), since every \(1-\ell a\) in that product is odd.
Each degree uses finitely many terms.
At odd primes the constant-one root recursion divides by the unit \(a\).
Uniqueness over \(\mathbb Q\) identifies the roots at all primes, giving \(G\in1+z\mathbb Z[[z]]\).
This is the witness-one specialization, applied to the inverse of \(U_{t+1}/U_t\) in G0858 v4.
For \(a=1\) the quotient itself works and (1) is automatic.

In (1) the four independent polynomial powers suffice by taking the same ratio of their constant-one roots.
Even if an \(a\)-th polynomial root is initially taken over a splitting field, normalizing its constant term to one preserves its \(a\)-th power.
It is then a product of torsion factors with integral coefficients there, and recursion puts those coefficients in \(K\).
Both denominators are formal units.
No inversion of \(U\) or \(V\) at zero is needed.
Substitution gives exactly
\[
 X/Y=\frac{A_a B_b}{B_a A_b}\frac{F_a}{F_b}\frac{F_b^\xi}{F_a^\xi}
     =\bigl(HG/G(\xi z)\bigr)^a .
\]
The series inside the power is a constant-one integral unit over \(\mathcal O_K\).

Since \(\mu>0\), the largest conjugate modulus \(\rho\) exceeds one.
At a denominator root of modulus \(\rho^{-b}<\rho^{-a}<1\), neither the torsion factors nor \(F_a\) can cancel.
Cancellation by \(F_b^\xi\) would give \(\beta^b=\xi{\beta'}^b\) for distinct conjugates, contradicting full degree at \(b\,\operatorname{ord}(\xi)\).
This uses the exclusion of \(\xi=1\).
The quotient is therefore nonconstant even with common factors.
If its indicated root starts with \(1+\gamma z^g+\cdots\), then \(X-Y=Y((HG/G(\xi z))^a-1)\) starts with \(a\gamma z^g\) because \(Y(0)=1\).
Hence \(c=a\gamma\) for \(0\ne\gamma\in\mathcal O_K\) and \(N_K(c)=aN_K(\gamma)\ge a\), with no lower bound required at one embedding.
Now \(M=2(a+b)\mu\), \(d_1=d_2=1\), so (2) holds with \(C_1=2e(5+8C_0)\).
For \(a\mu\le C\) the four costs sum to at least \(a e^{-6C}/C_1-1-3C\).

For \(D\in1+z\mathbb Z[[z]]\), successively removing \((1-z^m)^{e_m}\) determines \(e_m\) as minus the residual coefficient in degree \(m\).
Negative exponents preserve integrality and only finitely many factors matter in each degree.
The root in (1) then has rational coefficients by recursion and lies coefficientwise in \(\mathcal O_K\cap\mathbb Q=\mathbb Z\).
Uniqueness of the Euler expansion makes its exponents multiply by \(a\), and division of all exponents proves the converse.
This test requires the full order.
For example, for \(a\ge2\) dyadic, \(((1-z)/(1+z))^{a/2}\equiv1\bmod a\) by repeated squaring, yet its second Euler exponent is \(-a/2\).

Writing \(Q=D_+/D_-\) for the truncation gives \(Q\equiv G\bmod z^{m+1}\) and \(H=Q(\xi z)/Q(z)\).
Each rotated binomial splits into permitted torsion factors, and all four products lie in \(\mathcal O_K[z]\).
Thus (1) holds exactly and \(HG/G(\xi z)\equiv1\bmod z^{m+1}\), including the empty truncation.
The pole argument ensures a later discrepancy regardless of how long the cancellation lasts.

### Determinant and scope of the criterion (lines 188–216)

For \(\xi=-1\) the stated choices give \(H=B/A\), \(X-Y=-D_{A,B}\), \(T_a=0\) and \(T_b=D_{A,B}\).
The pole survives for either or both products equal to one, equal products, shared factors, unequal degrees and any leading cancellation.
Thus \(D_{A,B}\) is nonzero even though its constant term vanishes.
The two multipliers cost \(2a\mu\) together and the zero form costs zero.
Before absorbing constants the bound is
\[
 a e^{-6a\mu}\le C_1\bigl(1+5a\mu+m(D_{A,B})\bigr).
\]
In particular (6) is uniform over both products.

If the gap fails, remove zero roots and factor inputs with \(0<m(f)<\min(\log2,\log\theta)\), where \(\theta>1\) solves \(\theta^3-\theta-1=0\).
Content, leading and nonzero constant coefficient moduli of the relevant factors are bounded by the multiplicative measure, so the content and endpoints are units.
A positive-measure irreducible factor exists and gives a nontorsion unit of no greater measure.
For a degree drop at \(n\), put \(L=\mathbb Q(\alpha^n)\), \(e_0=[\mathbb Q(\alpha):L]>1\), \(\gamma=N_{\mathbb Q(\alpha)/L}\alpha\) and \(f_0=[L:\mathbb Q(\gamma)]\).
The \(e_0\) extensions of each embedding of \(L\) give equal moduli of \(\alpha\).
Multiplying them and counting the \(f_0\) repetitions gives \(m(\gamma)=m(\alpha)/f_0>0\) on minima and degree divided by \(e_0f_0\).
The norm stays a unit, so strict degree descent terminates at the all-power condition.
Smyth's strict threshold gives reciprocity at the endpoint, which is neither zero nor one.
Applying this descent termwise to positive measures tending to zero produces the required sequence.

For each fixed \(u>0\), eventually \(\mu<u\), so the preceding dyadic integer gives \(a\mu/2<u\) while \(a\mu\ge u\), with \(a\to\infty\).
Hence
\[
 \inf_{A,B}m(D_{A,B})\ \ge\ a e^{-12u}/C_1-1-10u .
\]
The set contains the choice \(A=B=1\), and passing to the infimum requires no minimizer.
The uniform lower bound excludes (7) on every infinite subsequence of such a sequence.
The four-cost estimate with \(C=2u\) does the same under all hypotheses of (2).
This proves the two sufficient implications without assuming the existence of shrinking minima or giving either required upper bound.

**Limit of the last example.**
The unrestricted choices \(F_j^\xi,-F_j\) do annihilate each form at combined cost \(2j\mu\).
Their ratio change actually equals \((G(\xi z)/G(z))^a\).
They leave the torsion-product class and make \(X=Y\) if their signs are absorbed into \(U=1,V=-1\).
Thus the example alone does not isolate a failure of (1).
Line 216 is valid as a statement about the coefficient argument.
For \(a>1\), take the compatible truncation through degree one and multiply \(A_a\) alone by \(1-z\).
All factors are still torsion, but now \(X/Y=1-z+O(z^2)\), so \(c=-1\) and \(N_K(c)<a\).
Thus dropping (1) loses the uniform coefficient guarantee.
These examples leave open whether (2) holds for all torsion products without (1).

### Source completeness and prior evidence

I found no unresolved source premise at the scope used.
I used the recorded primary-source inspections at statement, normalization and applicability depth, without a new audit of the original proofs or proof-assistant verification.
For the disk comparison I accept Ahlfors (1935), §21, (B₁), p. 181, with the finite disk formulations in Zhang v1, Theorem A, pp. 3–4 and Lin, Chen and Zhang v2, Definition 1.1 and Theorem 1.3, pp. 2–3, as identified in [G0917 v20](../../claims/Yin_C_G0917_v20.md#ahlfors).
The [disk potential](../../claims/Yin_C_G0345_v904.md#area) uses Cherry and Eremenko v2, §3, Theorems 3.1–3.2, pp. 4–5 with \(2dd^c=\Delta/(2\pi)\) in measure notation.
For the reciprocal implication I accept [Smyth 1971, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), also [Smyth 2008, §5.1, (15)](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number).
[Mazur and Petrenko, Theorem 1.1(ii), p. 184](../../claims/Yin_C_G0345_v206.md#congruence) and [Pomerat and Straub v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](../../claims/Yin_C_G0858_v4.md#root-test) identify steps also proved locally.
The matching estimate, the Salem discrepancy theorem, Hankel estimates and any positive gap are unnecessary as premises.

After checking the premises I compared the corresponding parts of [R1514](Yin_R_G1514_v1.md#finding), [R1162](Yin_R_G1162_v1.md#finding), [R1503](Yin_R_G1503_v1.md#finding), [R1473](Yin_R_G1473_v1.md#finding), [R1497](Yin_R_G1497_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), the [matrix](Yin_R_G0562_v206.md#uniform-radical-bound), [digit](Yin_R_G0562_v1967.md#finding) and [Euler](Yin_R_G0562_v1869.md#finding) findings and the [norm descent self-review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding).
The v20 proof before its assessment reproduces the R1514 digest.
I checked the actual G0858 v4 extraction and its use here directly, without assuming byte identity with the earlier R1497 input.
No prior verdict supplies the new compatibility or determinant conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Moving targets](../../claims/Yin_C_G0917_v22.md#statement) | All hypotheses, (1)–(2), independent powers, averaged costs, uniformity and the bounded window. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0917_v22.md#comparison) | Entire proof of (3)–(4), unequal degrees, arbitrary number fields, all shifts, zero forms and denominator losses. |
| [Finding](#finding) | [Compatibility](../../claims/Yin_C_G0917_v22.md#power) | Full modulus, root, (5), surviving poles, first coefficient, norm and deduction of (2). |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Both directions over integral rational coefficients and finite cancellation for every allowed rotation. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0917_v22.md#criterion) | All products, (6), conditional (7), reduction, four-cost variant and the scope of the final example. |
| [Finding](#finding) | [Cost convention](../../claims/Yin_C_G0917_v20.md#statement) | Common multipliers, field mean, extension and zero convention. |
| [Finding](#finding) | [First discrepancy](../../claims/Yin_C_G0917_v5.md#coefficient) | Proof of the first bound of (1), scaling and validity with zero bases. |
| [Finding](#finding) | [Two triples](../../claims/Yin_C_G0917_v20.md#determinant) | Jensen signs and (5) with the cleared integral rows over any number field. |
| [Finding](#finding) | [Spherical area](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), common atoms, disk hypotheses, count and normalization. |
| [Finding](#finding) | [Local choice](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9), normalization and the two remaining determinant counts. |
| [Finding](#finding) | [Radial comparison](../../claims/Yin_C_G0917_v20.md#radial) | (10)–(12) in the two applications and independence of the contraction coefficient. |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), power substitution, weights and return to the original radius. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), integration and loss factors. |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | (17), denominator zeros, mean loss, bad fraction and good disk decay. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0917_v20.md#orders) | High and zero entries, low orders, (18), absorption and uniform iteration. |
| [Finding](#finding) | [Green potential](../../claims/Yin_C_G0345_v904.md#area) | Disk kernel, Riesz normalization and integral bound only. |
| [Finding](#finding) | [Majorization](../../claims/Yin_C_G0147_v199.md#separation) | Common harmonic denominator after scaling, including complex coefficients. |
| [Finding](#finding) | [Powering and reduction](../../claims/Yin_C_G0911_v1.md#digits) | Full polynomial congruence (3), unit selection, descent and reciprocity. |
| [Finding](#finding) | [Coefficient map](../../claims/Yin_C_G0904_v244.md#digits) | Squaring lifts positive congruence depth by one. |
| [Finding](#finding) | [Matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Integral companion matrix at exponent parameter \(t+1\), including reversal. |
| [Finding](#finding) | [Root test](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one for dyadic orders above one and integrality at the other primes. |
| [Finding](#finding) | [Dyadic construction](../../claims/Yin_C_G0858_v4.md#construction) | Adjacent levels, reversal convention and inversion of the integral ratio root. |
| [Finding](#finding) | [Euler recursion](../../claims/Yin_C_G0904_v176.md#integrality) | Successive factor removal for a constant-one integral series only. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | (17)–(19), degree decrease and preservation of units and positive total measure up to division. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability convention and one-variable product formula. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula with initial monomials removed and circle zeros allowed. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-u002) | Section 5.1, (15) for the descended nontorsion units. |
| [Finding](#finding) | [Primary threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Theorem on p. 169 at strict multiplicative measure below \(\theta\). |
