---
author: Yin
---

# Independent review of trace lifts and collision entropy in C933 v18

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T11:52 UTC I found the [complete candidate](../../claims/Yin_C_G0933_v18.md#statement) mathematically supported, including the [independence and finite collision assertions](../../claims/Yin_C_G0933_v18.md#selection).
For each fixed \(P\in\mathscr P\) and fixed \(0<\theta\le1\), the lower limit of \(h_{N,\mathcal R}(2M)/\sqrt{M/g}\) is at least \(\sqrt{3\theta}\log 2\), uniformly over the stated lengths and retained sets.
The result uses Ope26u at the external scope specified below.
I found no blocking mathematical defect or outstanding source identification for these uses.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development summary or author defense.
I received the fixed locator, digest, scope and requested tests.
Before opening the candidate I verified SHA-256 `5C4BDAB2B11EE342ED998F3DC400128C726F3DD06A1A72A0B5500CF0D4844C19` for the working file of 23,293 bytes, lines 1–400 before any decision append.
I read the applicable rules and Task context, examined the statement, proof, necessary mathematical arguments and source formulas, and formed my first findings before consulting prior project verdicts.
I then compared the selected dependency decisions, findings, bindings and further source evidence with the uses below.
There was no local `mathematics/erratum.md`.
This review makes no Claim or Task decision.

### Arithmetic data and prime weights

Monicity and reciprocity give units, and irreducibility with \(\mu>0\) excludes torsion.
At each positive power the images of the \(d\) roots exhaust the conjugates of that power and remain distinct by hypothesis.
The inverse pairs therefore remain distinct, with neither member fixed by inversion.
Pairing the full product gives \(X^gQ_e(X+X^{-1})\), and the monic trace recurrence gives integral coefficients independently of the orientation of the pairs.
The quadratic equation over the trace field and the degree \(g\) of \(Q\) force \([F:\mathbb Q]=g\).
The threshold \(d_0\) is the one in v14 at measure ceiling one.
Its block size condition is consistent since the torsion classes are singletons and the block count is \(O(\log^{212}(3d))\) on \(g\) labels.
No triple independence of conjugate labels is needed here.

For dyadic \(N\), translating \(X^{N/2}+1\) by one gives a monic Eisenstein polynomial at two.
The nonreal primitive root has degree two over its real trace field, so the trace has degree \(N/4\).
When this exceeds \(g\), the exact value \(Q(t_N)\) recovers \(Q\) in the power basis and hence \(P\).
The value includes its whole rational coordinate vector, equivalent for equality to the primitive orbit by Galois conjugation.
With zero prefix and \(m_N=1\) alone, C910 v16 gives rank \(\min(g,\varphi(N)/2)=g\).
The proof uses the entire polynomial and makes no recovery claim for the entropy alone.

The v2 simple ideal weight applies at every sufficiently large \(n\), including mixed orders, since \(\kappa=1\) requires only \(n\ge d^2\).
A torsion quotient of distinct conjugates would identify two images at its order.
Thus \(\alpha\beta\) is nontorsion for every root outside the inverse pair, by comparison with \(\alpha^{-1}\).
This verifies the product exclusion in v4 with \(N=k=n,\ q=1,\ \xi=\eta=1\).
The normalized minimum of two orders is invariant under field extension by the relative \(ef\) sum.
For the argument by contradiction in (4), one prime of \(E\) over each counted prime of \(K\) suffices.
The residue inclusion preserves order, and failure of (4) charges this prime to some other root with minimum valuation at least one.
Different primes of \(K\) give different charges in \(E\), even over the same rational prime.
The log norm can only increase, so the change of denominators costs exactly \([E:K]\) in the upper bound.
With \(P\) fixed, the resulting finite sum is \(o_P(nh(\alpha))\), impossible against \(S_n\sim\varphi(n)h(\alpha)\) when \(\varphi(n)/n\ge c>0\).

For the original dyadic order, v6 applies with \(q=k=2,\ b=1,\ \kappa=1\) since the square has full degree and \(2d=o(\varphi(N))\).
After discarding the ideals dividing \(P_2'(\alpha^2)\), where \(P_2\) is the minimal polynomial of \(\alpha^2\), each surviving trace accounts for two degree-one ideals or one degree-two ideal.
The derivative norm bounds the discarded weight and v2 squeezes the ideal weight between the simple and full cyclotomic weights.
Thus the weight counting all labels is asymptotic to \(\varphi(N)\mu/2=N\mu/4\).
In v14 two labels at one prime force simultaneous divisibility for \(\alpha\) and a conjugate outside its inverse pair under a common reduction.
The same v4 estimate absorbs the cost of deleting all such primes since there are at most \(g\) labels per prime and \([E:\mathbb Q]\) is fixed.
This proves the required \(W_N^\circ=N\mu/4+o_P(N)\).
The proof never applies v14 (3) with growing support.

### A single set of indices and independence at each length

Multiplying \(a+1\) by any power of two preserves its prime divisors for odd \(a\).
Fix \(c>0\) and suppose \(\varphi(a+1)/(a+1)\ge c\).
Once \(a+1\) exceeds the threshold for (4) at \(c\), every multiple \(2^j(a+1)\) passes the same test.
The squarefree expansion for \(m/\varphi(m)\) gives mean at most \(\prod_{p\le X}(1+1/(p(p-1)))\le e\) up to \(X\), using \(\lfloor X/r\rfloor\le X/r\) and the telescoping majorant.
The omitted fraction among odd indices has upper limit at most \(2ec\), including the negligible exclusion of one.
Letting \(c\downarrow0\) proves the stated density for a single \(\mathcal A\), without interchanging an infinite intersection and a density limit.

The trace recurrence puts each lift in \(\mathcal O_F\).
Vanishing would yield \(\delta\alpha^{La}=\beta^L\) by the quadratic trace identity and inversion symmetry.
Squaring contradicts \(2La\,h(\alpha)>2Lh(\beta)\).
The assignments \(a+1\) for the selected plus signs and \(2(a+1)\) for all selected minus signs are injective in disjoint residue classes \(2,0\bmod4\).
For each fixed dyadic \(L\), the required order \(Lt\) is among the good multiples, and the residue \(x=\bar\alpha^L\) has order \(t\), also for \(L=1\).
Even order forces odd characteristic and \(x^{t/2}=-1\).
Both assignments give \(\delta x^a=x^{-1}\), so the factor for the pair containing \(\alpha\) vanishes at this prime.

For any earlier vanishing lift, raising \(\gamma x^b=\bar\beta^L\) to \(t\) removes the sign and forces \(\beta=\alpha^{\pm1}\) by (4).
For a plus index neither \(b-1\) nor \(b+1\) is zero modulo \(t\), since both lie strictly between zero and \(t\).
For a minus index both lie strictly between zero and \(t/2\), excluding \(t/2\bmod t\).
Here \(b\ge3\) and the order comparison is on the assignments, even for two signs of the same parent.
At the largest assignment with nonzero exponent the valuation of the relation is that exponent times a positive integer.
This excludes every nontrivial finite integral relation separately at each length.

### Reduction, norm and distance

At a rational trace Frobenius fixes the inverse pair, so \(p\equiv\pm1\bmod N\) and every primitive trace lies in \(\mathbb F_p\).
For a single label all nonidentity evaluations are nonzero.
The determinant in v14 is nonzero by nontorsion and divisible by every contributing prime, giving finiteness.
Reducing the full factorization and precomposing by a Galois automorphism realizes either prescribed \(z_p\) as the image of \(\alpha\), including the nonsplit case and repeated roots modulo \(p\).

With quotient conductor \(2M\), the exponents are \(b+2Mj\) for \(0\le j<L\).
They are odd, distinct modulo \(N\) and cannot coincide up to opposite signs since \(b\not\equiv-b\bmod 2M\).
They give all \(L\) roots of \(Y^L=w=z_p^{Lb}\).
Each of the \(2g\) linear factors contributes \((-1)^{L-1}(w-\bar\beta^L)\), retaining all multiplicities.
The signs cancel in the numerator, and division by \(((-1)^{L-1}w)^g\) leaves \(\tau_L Q_L(w+w^{-1})\).
This gives a single evaluation when \(L=1\).
Since \(z_p^{LM}=-1\), replacing \(a\) by \(M-a\) negates the trace.
The two disjoint ranges of children distinguish both signs and all parents, while \(M-1\) remains available outside the selection.

Cancellation preserves a collision because every coordinate is a unit.
Independence gives \(D\ne0\) even if one remaining product is empty.
For each \(p\in\mathcal R\), the common reduction sends \(D\) to zero, so the restricted prime of \(F\) divides \((D)\).
It follows that \(p\mid |N_{F/\mathbb Q}D|\), which suffices once per distinct rational prime for (5).
For \(r_i=\max(|x_i|,|x_i|^{-1})\) the contribution of an inverse pair to the total measure is \(\log r_i\).
At embedding \(i\) each trace difference is bounded by \(4r_i^{La}r_j^L\), hence each lift by \(4^g r_i^{gLa}e^{L\mu}\).
Taking the two separate maxima \(S,k'\) and counting all \(g\) embeddings, including both members of complex pairs, gives
\[
 \log|N_{F/\mathbb Q}D|
 \le g\log2+gL\mu S+g(L\mu+g\log4)k'.
\]
Thus (3) holds without an asymptotic restriction or a bound on the number of factors.

Since \(N=2LM\ge2M\), the relative weight error tends uniformly to zero over the lengths for fixed \(\mu>0\).
For \(a\le B\sqrt M\), division by \(gL\mu\) leaves at most \(\log2/\mu+(1+g\log4/\mu)k'=O_{P,B}(\sqrt M)\) beyond \(S\).
With \(W(\mathcal R)\ge\theta W_N^\circ\) we obtain
\[
 S\ge (1-o_P(1))\frac{\theta M}{2g}-O_{P,B}(\sqrt M).
\]
This gives (6) for fixed \(\theta>0\), uniformly even for sets chosen separately at each \(M,L\).
The finite bound also covers empty support, which is eventually impossible under the stated weight condition.

### Collision entropy and limits

The two lists have respective densities \(1/2,1/4\) among all positive integers and weighted sums \(T^2/4+O(T),T^2/8+O(T)\) before omissions.
Omitting \(o_P(T)\) indices loses \(o_P(T^2)\) weight, also in the second list.
At the prescribed cutoff, \(k/\sqrt{M/g}\to(1-\varepsilon)\sqrt{3\theta}\) and \(W\sim2(1-\varepsilon)^2\theta M/g\).
The cutoff is eventually below \(M/2\) and always below \(4\sqrt M\).
Within one product and one integer weight class, cancellation leaves equal weights, so the distance is twice the maximum in (6).
Thus one common lower bound \(d_M\sim\theta M/g\) works for every such class.

In a class of size \(r\), a coordinate present in \(u\) subsets separates \(u(r-u)\le r^2/4\) unordered pairs.
Summing with the coordinate weights gives \(r(r-1)d_M/2\le r^2 W/4\).
The ratio \(W/(2d_M)\) tends to \((1-\varepsilon)^2<1\), giving the claimed bounded class size also for \(r=1\).
The \(W+1=O(M)\) classes cost only \(O_\varepsilon(\log M)\) in entropy.
Conditioning on the complementary bits leaves \(2^k\) equally likely selected subsets and translates their product distribution by a group element.
Averaging preserves the atom bound, and the two independent draws have collision probability \(\sum_y p_y^2\le\max_y p_y\).
Taking the uniform lower limit first and then \(\varepsilon\downarrow0\) gives (1).
The full set with \(\theta=1\) gives (2).
No limit uniform in varying \(P\) or vanishing \(\theta\) follows.

Dividing the lower bound by \(M/2\) gives a quantity tending to zero, leaving the limit of the normalized entropy undetermined.
It supplies no summable upper bound for the losses \((2h_N(M)-h_N(2M))/(2D_M)\).
For a fixed dyadic \(L_*\), failure of the simultaneous assertion in v14 (5) is equivalent to the existence of one \(P\in\mathscr P\) such that for every \(A>0,\ 0<\eta<1\), every sufficiently large dyadic \(N\) has some dyadic \(8\le M\le N/(2L_*)\) with \(C_N(2M)>\exp(A M^{1-\eta})C_N(M)^2\).
The threshold for \(N\) may depend on the constants.
The bounds in v18 settle neither direction for the remaining \(L_*>2\).
Even witnesses for every fixed terminal length would defeat that sufficient mechanism alone.
Neither a uniform positive gap nor arbitrarily small positive total measures for integer polynomials are established.

### Source completeness and prior coverage

I checked the Ope26u solution declaration and definitions for relative Theorem B, family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, against the inspected equal-field formulation.
Taking identical fields gives ratio degree one and zero relative charge.
The constant precedes the fields, the projective height divides by the degree once and the radical counts unequal orders once per prime ideal.
The triple polynomial is one.
In v2 the unit twists therefore charge precisely the prime divisors of their differences from one.
The extra cyclotomic factors have negligible total degree relative to \(\varphi(n)\) and the uniform field cost is negligible before decreasing the fixed error parameter.
The lower bound \(2R_K-L_K-\log n\) then retains simple ideals of exact order.

For four terms v4 needs avoidance of the fixed exceptional polynomial.
The rational inverse on the indicated open set ensures a nonzero pullback.
The monomial exclusion and the edge interpolation with \(\nu<1\) rule out its fixed factors by the triple inequality.
The orders \(t,t,s,s\) give radical cost at most \(s+t-2\min(s,t)\), while the signed archimedean norm gives height at least \(L_X+H-G\).
This leaves \((1+2\varepsilon)G\le2\varepsilon H+o(H)\) for fixed \(\varepsilon\), so the upper limit of \(G/H\) vanishes as \(\varepsilon\downarrow0\).
I accept the theorem at the recorded external scope using the existing comparison evidence, without a new kernel replay or a full audit of its proof.

The v2, v4, v6, v8, v9 and v14 prefixes through lines 192, 496, 263, 446, 490 and 551 match the digests in R1812, R1818, R1817, R1822, R1848 and R1857 respectively.
The same check matched C910 v16 through line 239 to R1668, C147 v215 through line 395 to R1816 and Ope26u U001 to R1812 and R1818.
I used this coverage only at the interfaces below.
I checked the current trace degree directly, without transferring R1565 to a later text.
The classical inputs are accepted at statement and applicability scope.
I checked Sut21c directly for principal ideals, multiplicativity and residue degrees.
The Que08 log matches the local double count after repeating each coordinate \(a\) times.
ASV10 requires a primitive root modulo the odd prime \(2n+1\) for its order theorem.
Its partition products supply comparison only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed candidate](../../claims/Yin_C_G0933_v18.md) | Entire specified working text through line 400, including the opening comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v18.md#statement) | Class, normalization, observation, indices, group elements, probabilities and uniform bounds (1)–(2). |
| [Finding](#finding) | [Lifts and collision](../../claims/Yin_C_G0933_v18.md#selection) | One set of odd indices, both signs, independence for each length and finite (3). |
| [Finding](#finding) | [Auxiliary orders](../../claims/Yin_C_G0933_v18.md#proof) | All sufficiently large even orders in the stated totient range, simultaneous exclusion (4) and ideal normalizations. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0933_v18.md#density) | All dyadic multiples at once, squarefree expansion, exceptional fraction and order of limits. |
| [Finding](#finding) | [Independence](../../claims/Yin_C_G0933_v18.md#independence) | Integrality, nonvanishing, injective assignments, valuation separation and arbitrary signed exponents. |
| [Finding](#finding) | [Original primes](../../claims/Yin_C_G0933_v18.md#reduction) | Common map, full fiber at quotient conductor \(2M\), signs, child indices and remaining bit. |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0933_v18.md#norm) | Nonzero difference, (5), embeddings, all constants of (3) and uniform passage to (6). |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0933_v18.md#entropy) | Cutoff, both sums in (7), distance, atom estimate, conditioning and uniform lower limit. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0933_v18.md#inputs) | Actual proof dependencies, external scope, prior evidence and comparison only. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v18.md#limits) | Separate lengths, normalized lower bound, doubling losses and exact failure quantifiers. |
| [Finding](#finding) | [v14 decision](../../claims/Yin_C_G0933_v14.md#decision-bounded-fiber-relations) | Adoption of the label weight, common reductions and exact product with R1857. |
| [Finding](#finding) | [v14 primes](../../claims/Yin_C_G0933_v14.md#statement) | Class and threshold, definition of a single label, (1)–(2) and the fixed-support scope of (3). |
| [Finding](#finding) | [v14 reductions](../../claims/Yin_C_G0933_v14.md#proof) | Frobenius, finiteness and nonzero coordinates for nonidentity classes. |
| [Finding](#finding) | [v14 deletion](../../claims/Yin_C_G0933_v14.md#deletion) | One reduction per prime, normalized common divisors and the asymptotic after deleting all multiple labels. |
| [Finding](#finding) | [v14 products](../../claims/Yin_C_G0933_v14.md#fibers) | Equations (9)–(10) with \(2M\) replacing the quotient conductor and all inverse pairs included. |
| [Finding](#finding) | [v14 criterion](../../claims/Yin_C_G0933_v14.md#criterion) | Subset law at \(2M\), simultaneous (5) and quantifiers for fixed terminal length. |
| [Finding](#finding) | [v14 losses](../../claims/Yin_C_G0933_v14.md#transfer) | Identity (15) and the summability requirement in (16) for comparison. |
| [Finding](#finding) | [v14 obstruction](../../claims/Yin_C_G0933_v14.md#obstruction) | Strict violation in (17), dependence of parameters and scope of the two failed lengths. |
| [Finding](#finding) | [v14 comparison](../../claims/Yin_C_G0933_v14.md#inspiration) | Gauss period argument as motivation only. |
| [Finding](#finding) | [v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Adopted simple primitive estimate with R1812. |
| [Finding](#finding) | [v2 weight](../../claims/Yin_C_G0933_v2.md#statement) | Equation (1) for the original unit at \(\kappa=1\) including orders with odd prime factors. |
| [Finding](#finding) | [v2 triples](../../claims/Yin_C_G0933_v2.md#inputs) | Uniform constant and unit specialization in (3). |
| [Finding](#finding) | [v2 size](../../claims/Yin_C_G0933_v2.md#size) | Scale and cumulative divisor errors in (4)–(5) at fixed positive height. |
| [Finding](#finding) | [v2 twists](../../claims/Yin_C_G0933_v2.md#twists) | Cyclotomic degree ratio, field cost and radical descent. |
| [Finding](#finding) | [v2 transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Negligible excess and fixed error parameter before the limit. |
| [Finding](#finding) | [v2 simple ideals](../../claims/Yin_C_G0933_v2.md#simple) | Multiplicity one, excluded characteristics and exact residue order. |
| [Finding](#finding) | [v4 decision](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Adopted common ideal estimate with R1818. |
| [Finding](#finding) | [v4 gcd](../../claims/Yin_C_G0933_v4.md#statement) | Equation (1) at \(q=1\) with nontorsion product checked for each required conjugate. |
| [Finding](#finding) | [v4 conventions](../../claims/Yin_C_G0933_v4.md#weights) | Invariant normalized minima, height, radical and equal-field inequality (5). |
| [Finding](#finding) | [v4 field cost](../../claims/Yin_C_G0933_v4.md#cost) | Growth of \(H\), discriminant cost and archimedean norm upper bounds. |
| [Finding](#finding) | [v4 monomials](../../claims/Yin_C_G0933_v4.md#binomials) | Degree preservation and exclusion of fixed monomial values. |
| [Finding](#finding) | [v4 curves](../../claims/Yin_C_G0933_v4.md#curves) | Edge coordinates, nonzero specialization and height comparison (10). |
| [Finding](#finding) | [v4 interpolation](../../claims/Yin_C_G0933_v4.md#fiber) | Dimension loss, nonvanishing, radical coefficient below one and triple contradiction. |
| [Finding](#finding) | [v4 four terms](../../claims/Yin_C_G0933_v4.md#four-terms) | Nonzero pullback, signed height lower bound, orders and limiting common divisor estimate. |
| [Finding](#finding) | [v6 decision](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Selection of the trace count used in v14 with R1817. |
| [Finding](#finding) | [v6 hypotheses](../../claims/Yin_C_G0933_v6.md#statement) | Power-preserving square and derivative discriminant bound. |
| [Finding](#finding) | [v6 labels](../../claims/Yin_C_G0933_v6.md#labels) | Equations (3)–(4) for all rational traces of dyadic order with \(b=1\). |
| [Finding](#finding) | [v6 exceptional ideals](../../claims/Yin_C_G0933_v6.md#collision) | Dyadic Frobenius and derivative divisibility for discarded ideals. |
| [Finding](#finding) | [v6 multiplicities](../../claims/Yin_C_G0933_v6.md#count) | Equation (9), split and nonsplit counting in (10), and fixed derivative loss. |
| [Finding](#finding) | [v8 decision](../../claims/Yin_C_G0933_v8.md#decision-selection-on-trace-labels) | Selection of the power calculation with R1822. |
| [Finding](#finding) | [v8 notation](../../claims/Yin_C_G0933_v8.md#statement) | Full powers, degree hypotheses and integral trace recurrence. |
| [Finding](#finding) | [v8 traces](../../claims/Yin_C_G0933_v8.md#powers) | All \(e\ge1\), inverse pairs, degree and integral \(Q_e\). |
| [Finding](#finding) | [v9 decision](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | R1848 coverage of the trace observation only. |
| [Finding](#finding) | [v9 observation](../../claims/Yin_C_G0933_v9.md#transfer) | Exact value at the original degree, independently of the two signature powers. |
| [Finding](#finding) | [v9 field](../../claims/Yin_C_G0933_v9.md#proof) | Conductor convention, real degree and inverse classes. |
| [Finding](#finding) | [v9 recovery](../../claims/Yin_C_G0933_v9.md#support) | Triangular integral coordinates and recovery for \(N/4>g\). |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of (2) with R1668. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal original degree and all-power hypothesis. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | All rational coordinates and dimension \(g\) of the perturbation space. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) for zero prefix and a single primitive orbit. |
| [Finding](#finding) | [C147 v215 decision](../../claims/Yin_C_G0147_v215.md#decision-compatible-cyclic-units) | R1816 coverage of the unmodified full powers. |
| [Finding](#finding) | [C147 v215 identity](../../claims/Yin_C_G0147_v215.md#statement) | Product over the entire preimage set for the original polynomial. |
| [Finding](#finding) | [C147 v215 indexing](../../claims/Yin_C_G0147_v215.md#powers) | Composition of preimages for comparison, with the finite-field formula checked in v14. |
| [Finding](#finding) | [C917 v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Scope of the field calculation after source clarification. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Degree of the primitive root and its real trace at half-conductor \(N/2\). |
| [Finding](#finding) | [C917 v49 decision](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Selection of the field argument with R1573. |
| [Finding](#finding) | [C917 v49 field](../../claims/Yin_C_G0917_v49.md#field) | Real basis by conjugation, used only for the trace coordinates. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Prior coverage of the label and block definitions behind \(d_0\). |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton torsion classes for the present units. |
| [Finding](#finding) | [C345 v264 blocks](../../claims/Yin_C_G0345_v264.md#block) | Size bound (2) at measure ceiling one for context. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Scope of the threshold imported by v14. |
| [Finding](#finding) | [C345 v270 threshold](../../claims/Yin_C_G0345_v270.md#statement) | Block count for sufficiently large degree at bounded measure. |
| [Finding](#finding) | [C345 v270 size](../../claims/Yin_C_G0345_v270.md#partition) | Growth ensuring block size at least four, without using the group action in v18. |
| [Finding](#finding) | [Smy08 edition](../literature/Smy08/Yin_U001.md#smy08-u001) | Author version and inspection limits for the normalization. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total log measure, absolute height, local powers and embedding multiplicities. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization, degree and integral coefficients in v2. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 at the actual degree of a nontorsion unit in v2 and v4. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 for the monic dyadic translate at two. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer prime orders and absolute norms only. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for the degree sum and Tags 09EC–09ED for the Frobenius use in v6. |
| [Finding](#finding) | [Sut21c](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, pp. 4–5, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 for norms and extensions. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision and distinction between specification and solution. |
| [Finding](#finding) | [Ope26u specialization](../literature/Ope26u/Yin_U001.md#equal-field) | Relative degree one, uniform cost and exceptional polynomial quantifiers. |
| [Finding](#finding) | [Ope26u normalization](../literature/Ope26u/Yin_U001.md#normalization) | Height, finite minima, radical and unit triple. |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#evidence) | Reported comparison and limits of acceptance for this theorem. |
| [Finding](#finding) | [Ope26u solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, theorem statement and proof-term interface only. |
| [Finding](#finding) | [Ope26u inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, ratio field, polynomial and order of choices. |
| [Finding](#finding) | [Ope26u field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and vanishing relative charge. |
| [Finding](#finding) | [Ope26u discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, single absolute degree divisor. |
| [Finding](#finding) | [Ope26u radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, tuple normalization and unequal valuation indicator. |
| [Finding](#finding) | [Que08 attribution](../literature/Que08/readme.md#plotkin-selected-attribution) | Identified 21 January entry and statement-only scope. |
| [Finding](#finding) | [Que08 log](../../literature/pdf/Que08/lectureLog.html) | 21 January 2008, 10:00–11:00, binary Plotkin inequality and double counting. |
| [Finding](#finding) | [ASV10 theorem](../../literature/pdf/ASV10--arxiv-v1.pdf#page=2) | Preprint v1, pp. 2–3, (1) and Theorem 1, primitive-root hypothesis for comparison. |
| [Finding](#finding) | [ASV10 products](../../literature/pdf/ASV10--arxiv-v1.pdf#page=4) | Preprint v1, pp. 4–5, (3)–(6), partition products and degree test only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identification of Smy08, The26b, Sut21c, Ope26u, Que08 and the ASV10 preprint. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent v2 (1), triple normalization and recorded external checks. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent v4 (1), product exclusion, exceptional equation, four-term comparison and source scope. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | Independent v6 derivative deletion and label weights in (3)–(4). |
| [Finding](#finding) | [R1857](Yin_R_G1857_v1.md#finding) | Independent v14 prime weights, common reductions, full product and limits of the doubling argument. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | Independent v8 full powers and trace degrees. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 dyadic degree, basis and rank at the original degree. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent C910 v16 rank formula and rational coordinates. |
| [Finding](#finding) | [R1816](Yin_R_G1816_v1.md#finding) | Independent C147 v215 full-power product convention only. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier C917 v42 field coverage and limits of the earlier text. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Direct field and basis checks at the two half-conductor conventions. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Compression and block size behind the definition of the class only. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Bounded-measure threshold and block count, with other group conclusions unused. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the selected assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted positive gap. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives and boundary of completion. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain the full arithmetic observation. |
| [Finding](#finding) | [S4](../../strategies/Yin_S_G0004.md#arithmetic-resultant-route) | Arithmetic route and Task association only. |
