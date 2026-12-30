---
author: Yin
---

# Disjoint equal positive sums at exactly the prescribed length

<a id="finding"></a>
## Independent review of the group estimate and its application

At 2026-12-30T01:50 UTC I found the full argument of [C990 v9](../../claims/Yin_C_G0990_v9.md#statement) valid given the block and selection estimates of v8 specified below.
The SHA-256 digest of the candidate before assessment was `C86428D8218804B3A6719C16DE8CA5D1FC588A0248C70CD41949FE99D903BB09`.
I worked for Sheng Yin in an isolated Codex context and took no part in developing or repairing the proof.
I reported my initial findings from the candidate and the necessary mathematical texts before consulting assessments, prior findings, source records or the strategy and Task links.
I received no proposer discussion or defense.
The origin correctly distinguishes the loss of a common intersection in v8 from the directed transition in v2.
I checked the linked research question and its setting without investigating the history of the delegation.
The application assumes a shrinking sequence of strict records throughout and leaves its existence and the Task open.

### A coefficient near half the required size

Fix \(r\ge2\) and allow the abelian group, the weights and the finite set of positions to vary.
In each half of size \(v=\lfloor |V|/2\rfloor\), sums of any fixed size \(j\le s\) inject into the sums of size \(s\) on \(V\) by adding a fixed complement in the other half.
This needs only cancellation and \(v\ge s\) eventually.
For \(k=s/2\), \(u=k/v\) and the displayed choices of \(b,l,q\), both \(b\) and \(l\) tend to infinity, \(bl\sim k\) and \(q/l\sim 1/u\).
In particular \(rl\le q\), and (3) of v8 applies with the same \(K\) since \(bl\le s\).
Its two bounds hold for the same \(h\).
As \(l=o(k)\), \(\log K=o(k)\) and \(b=o(\log(q/l))\), they give \(bh=o(k)\) and \(-\log F_{b(l-h)}=o(k)\).
Thus the selected index \(j_*\) is positive and asymptotic to \(k\).
For \(j\sim k\), the logarithmic loss from replacing \((v)_{rj}\) by \(v^{rj}\) is \(O_r(k^2/v)\).
The expansion \(v\log(1+ru)=rk+O_r(k^2/v)\) and the integral bounds for \(\log(j!)\) leave \(rj(1+\log(k/j))-rk+o(k)=o(k)\), as needed for (4).

### The spectral bound and interpolation

The augmented cardinality coordinate makes balance along the cycle equivalent to equal set sizes and equal sums, even with torsion or repeated weights.
Each advancing position fixes both letters and the other positions have \(r\) choices each.
The resulting \(r^{v-rj}\) choices cancel the factors of \(r\) in (6), including the empty tuple and the case \(r=2\).
For \(|x|\le\pi\) the closest angle to zero modulo \(2\pi\) among the rotated roots of unity is \(x/r\), allowing ties at the endpoints.
The tensor norm bound therefore gives
\[
 |\chi(x)|\le \exp\left(-\frac{vru(1-\cos(x/r))}{(1+ru)^2}\right)
             \le \exp\left(-\frac{kx^2}{2r\pi^2}\right)
\]
when \(ru\le1\), without assuming that the coefficients sum to one.

Fourier inversion at integer nodes follows by integrating the finite sum.
Conjugate symmetry makes \(f\) real on the whole real axis, and the bounded frequency interval allows every derivative under the integral for each fixed input.
Maximizing \(x^h e^{-c_r kx^2}\) gives \((h/(2e c_r k))^{h/2}\).
Fix \(\varepsilon>0\) before choosing \(\eta\) and letting \(k\) grow.
For \(h=\lfloor\eta k/2\rfloor\) integer nodes with \(p_j\le e^{-\varepsilon k}\), the sum of the reciprocals of the absolute Lagrange denominators is at most \(2^{h-1}/(h-1)!\).
The index \(j_*\) from (4) lies in \(J\) and differs from every such node eventually.
The resulting bound on the interpolant at \(j_*\) is at most \(e^{-\varepsilon k}(16e)^{h-1}\le e^{-\varepsilon k/2}\).
With \(Q(z)=\prod_i(z-z_i)\) and \(c=(f(j_*)-P(j_*))/Q(j_*)\), the function \(f-P-cQ\) has \(h+1\) distinct zeros.
Repeated use of Rolle's theorem on their convex hull gives \(|c|\le\sup |f^{(h)}|/h!\), including when \(j_*\) lies outside the span of the chosen nodes.
The bound on the error is then \((2eD_r\eta\sqrt{k/h})^h\le 2^{-h}\) since \(h\ge\eta k/4\) eventually.
Both terms decay exponentially in \(k\) for the fixed \(\eta\), contradicting (4).

Reflection about \(s/2\) pairs integers of \(J\) even for odd \(s\).
The exceptional nodes of the first half and the reflected exceptional nodes of the second half together have size below \(2h<|J|\).
Intersecting the componentwise unions with the two halves recovers the summands uniquely.
The one possible unused position in \(V\) costs \(O_r(s/v)\) in the logarithm of the normalization.
Both logarithms compared after the union are \(rs+o(s)\), giving \(\liminf s^{-1}\log F_s\ge-\varepsilon\) for each fixed \(\varepsilon>0\).
Since \(F_s\le1\), this proves (3), uniformly under the stated uniform hypotheses by selecting a sequence of exceptions if uniformity fails.

### The prescribed length and the common values

The diagonal implies \(w\ge\mu\), so \(p\le t\), \(G\le\log n=o(a)\) eventually and \(tR\le e^{-G/2}G^{1/8}\to0\).
The definition of \(\rho\) gives \(\rho\ge G^{-1/4}\) and \(d\log(2n)/(\rho a)\le\rho\).
Consequently \(\rho a\to\infty\), \(\sqrt G/(\rho a)\le G^{3/4}/a\to0\) and \(1/(\rho\sqrt G)\to0\).
The shortened \(L'\) has the same positive limiting ratio and hence the same prefix and constant \(A\).
In v8 the expected removal is \(o(pm)\) because \(p|H|/n=t\) and \(|B|=o(n)\).
The initial count has mean \(pm\to\infty\) and variance at most \(pm\), so the good event can use a deterministic relative error tending to zero.
On this event the first count of v8 with \(b=\lfloor\sqrt G\rfloor\) gives (8) uniformly, with a single \(j_0\) per \(M\).
It follows that \(s=L-j_0\sim\rho a\) uniformly.

Removing the original tuple costs \(O(a)=o(pm)\) positions.
Since \(U=o(m)\), at most \(2m/U\) intervals suffice, giving a remaining set in one interval of size at least \(pU/4\ge 2s/(tR)\).
Translating the interval to the origin preserves distinct sums because \(\alpha\ne0\).
At each embedding the radius is \(s\max(1,|\sigma\alpha|)^U\).
Cells of width \(1/2\) in each real coordinate, counting both components of a complex place, separate these integers by their norm.
This gives \(\log K\le U\mu+d\log(8s)=o(s)\) since \(R\to\infty\), \(s=O(n)\) and \(d\log(2n)=o(s)\).
The uniform form of (3) applies even though the interval depends on the original tuple.
Using \(|V|-rs\ge |V|/2\) and \(s!\le s^s\) gives (9) with logarithmic cost at most \(rs\log R+o(s)=o(a)\).
With one chosen set \(V\) per tuple, identifying the added positions recovers both tuples.
The multiplicity costs at most \(rs\log(eL/s)=o(a)\), proving (10).

Every retained tuple satisfies all exclusions among all slots and requires \(rL\) distinct successful initial choices.
The survival probability is therefore at most \(p^{rL}\) without any assumption of independence after removal.
The good event has probability tending to one, so averaging (10) gives the claimed lower bound for \(\mu^{rL}N_L^*\).
The internal orderings contribute \((L!)^r\) against \(n^{rL}\) equally likely words.
The normalized logarithmic lower bound is \(A-r\lambda(1-\log\lambda)=-C\).

The unrestricted upper bound of v4 uses the very same \(r,L,n\) and total measure with no parity condition.
Its critical pressure input holds for every finite length at intensity \(\mu\), and rotation followed by the phase grid costs \(o(a)\) in the logarithm.
The moment exponent at \(t_0=r/(r-1)\) gives \((r-1)F(\lambda t_0)=C\) in both branches.
For target sets of size at most \(e^{(\theta-\delta)a}\), the ordered mass exponent of v1 applied to the modulus in v4 has left derivative \(r\delta/t_0^2>0\) at \(t_0\).
This yields the fixed saving in (2) uniformly in the target set, including \(r=2\) and \(\lambda t_0=1\).
The same cell count with size \(L\) and interval length \(m\) bounds the number of common values by \(\exp(\theta a+o(a))\).
Any fixed shortfall in this exponent along a subsequence contradicts (1) by applying (2) to the attained values themselves.

### Evidence and limits

I checked the uses of v8 at SHA-256 `FD7B41B1576DEDE1479093D637D2A6F7BB8CC6000724B3BC09E096A366F367BE` before assessment.
The required inputs are its simultaneous block bounds (3), the interval count (5), the selection estimate (6) and the first length estimate through (7).
The iteration in v8 is unnecessary here.
The retained sunflower statement supplies the fixed-\(r\) bound used there for \(r\ge3\), while for \(r=2\) the common intersection condition is automatic.
This finding leaves the acceptance of v8 and the verification of its underlying external support to the separate review of that input.

I matched the mathematical texts before assessment of C990 v1, v2 and v4 and C933 v35, v88 and v136 to the selected review digests with LF endings.
I used the accepted pressure theorem within its reviewed scope without repeating its proof.
I checked the retained source records for total measure, reciprocity and the classical Lagrange formula.
The latter applies to distinct real nodes and the proof supplies its own remainder estimate.
I did not reopen the original literature, audit the external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0990_v9.md#origin) | Length loss, directed transitions and use of two complementary sizes. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v9.md#statement) | All stated sequences, fixed \(r,\lambda\), exclusions across all slots, (1), (2) and the number of values. |
| [Finding](#finding) | [Group estimate](../../claims/Yin_C_G0990_v9.md#group) | Arbitrary varying abelian groups and weights, padding, block parameters and normalization in (3)–(4). |
| [Finding](#finding) | [Cycle](../../claims/Yin_C_G0990_v9.md#cycle) | Augmentation, pair multiplicities, tensor norm and Gaussian bound on the full frequency interval. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0990_v9.md#interpolation) | Real inversion, derivative bounds, nodal estimate, remainder, parity, combining halves and uniformity. |
| [Finding](#finding) | [Filling](../../claims/Yin_C_G0990_v9.md#fill) | Choice of scales, shortening, uniformity in the mask and original tuple, support and multiplicity in (8)–(10). |
| [Finding](#finding) | [Average](../../claims/Yin_C_G0990_v9.md#average) | Sampling probability, ordering, both exponents and the subsequence argument. |
| [Finding](#finding) | [Research question](../../strategies/Yin_S_G0067.md#length) | Setting of the prescribed-length question on 30 December 2026 only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the origin only. |
| [Finding](#finding) | [Lehmer's problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and distinction from the full objective. |
| [Finding](#finding) | [v8 setting](../../claims/Yin_C_G0990_v8.md#statement) | Shrinking records, scales, exclusions, cost and prefix under shortening. |
| [Finding](#finding) | [v8 blocks](../../claims/Yin_C_G0990_v8.md#blocks) | Ordered disjoint sets and the two simultaneous bounds in (3) as premises. |
| [Finding](#finding) | [v8 first count](../../claims/Yin_C_G0990_v8.md#selection) | Interval count, selection, length loss and (7) for the shortened length as premises. |
| [Finding](#finding) | [v2 directed transition](../../claims/Yin_C_G0990_v2.md#cycle) | Comparison of augmented weights, class balance and the number of pairs. |
| [Finding](#finding) | [v4 statement](../../claims/Yin_C_G0990_v4.md#statement) | Unrestricted equal positive lengths and the uniform target estimate (2). |
| [Finding](#finding) | [v4 upper estimates](../../claims/Yin_C_G0990_v4.md#upper) | Critical intensity, modulus moments, omission exponents and use of the ordered masses. |
| [Finding](#finding) | [v1 ordered masses](../../claims/Yin_C_G0990_v1.md#targets) | The derivative and strict saving for the modulus estimate used in v4. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease, irreducibility, algebraic units and eventual reciprocity. |
| [Finding](#finding) | [Embedding cells](../../claims/Yin_C_G0933_v88.md#cells) | Cell widths and radii on the translated interval and prefix. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0933_v136.md#statement) | Accepted finite-length bound at the critical intensity for monic inputs. |
| [Finding](#finding) | [Sunflowers](../literature/Ope26ad/Yin_U001.md#ope26ad-u001) | Recorded Theorem 1.1 on page 1 for fixed \(r\ge3\) as used by v8, at statement scope only. |
| [Finding](#finding) | [Lagrange formula](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1)–(3.3.2) for distinct real nodes. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithms and conjugate multiplicities. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict inequality on printed page 169 for the eventual irreducible unit. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the retained source evidence. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Prior coverage of strict records in C933 v35. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Prior coverage of the embedding count in C933 v88. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Uniformity over lengths in C933 v136. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Monic inputs and critical intensity in C933 v136. |
| [Finding](#finding) | [R2797](Yin_R_G2797_v1.md#finding) | Prior coverage of ordered masses for C990 v1. |
| [Finding](#finding) | [R2798](Yin_R_G2798_v1.md#finding) | Prior coverage of the directed count for C990 v2. |
| [Finding](#finding) | [R2800](Yin_R_G2800_v1.md#finding) | Prior coverage of the unrestricted upper and target estimates for C990 v4. |
