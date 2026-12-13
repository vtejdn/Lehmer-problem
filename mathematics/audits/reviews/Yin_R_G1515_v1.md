---
author: Yin
---

# Independent whole-proof review of the cyclotomic parity example

<a id="finding"></a>
## Whole-proof finding on the two omitted values

At 2026-12-12T20:16 UTC I found the full [G0917 v21 candidate](../../claims/Yin_C_G0917_v21.md#statement) valid at its stated scope and recommend acceptance of that proof.
The reviewed working file has SHA256 `CBEF8A83AB777C3B739772D76F849999B78017649DEFFEE9FAF7CBEFAA45663B`.
The first discrepancy and global omissions belong to the cyclotomic example.
The fixed positive-measure product has the stated obstruction at the inherited scale.
I made no adoption decision.

I reviewed for Sheng Yin as a separate agent outside proof development and repair.
I received the fixed candidate and checking instructions without proposer discussion, defenses or prior verdicts.
I formed my findings from the statements, proofs and necessary inputs before comparing the applicable earlier project findings listed below.
This is a mathematical proof review without proof-assistant verification.

### Primes, normalization and first discrepancy

Fix even \(r\ge4\) before taking \(Y\) large.
In [Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) take modulus and residue one, \(A=3\) and \(\epsilon=1\).
Subtracting at the two endpoints counts the primes in the smaller half-open interval \((Y,(1+r^{-2})Y]\).
Its main term is the integral of \(1/\log t\) there, asymptotic to \(r^{-2}Y/\log Y\), with relative error from the two remainders \(O(r^2/\log^2 Y)\).
Choose an integer \(Y\ge r^2\) with more than \(r^3+r^2+r\) primes there.
With \(k<r\) old primes, at most \(k+k^3+k^2\) candidates are old or create equality with an old sum.
New sums \(p+p_i\) are distinct and \(2p=p+p_i\) would reuse a prime.
This proves existence with the diagonal sums included, without a numerical threshold or an asymptotic along arbitrary \(Y\ge r^2\).

[Bel17, Lemma 1, Theorem 7 and the following irreducibility statement, pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001) apply to squarefree odd \(N>2\).
They give the monic integral minimum, with distinct primitive roots.
Inversion pairs the roots without fixed points, giving reciprocity and constant one.
All roots have modulus one, so the total natural logarithmic measure is zero by the [Haar convention](../literature/Den09/Yin_U001.md#mahler-measure) and the [one-variable formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization).
There is no division by degree.

In (2) the exponent at order \(d_T\) is \(\sum_{S\supseteq T}(-1)^{r-|S|}\), zero unless \(T\) is full, when it is one.
The signs from changing \(z^d-1\) to \(1-z^d\) cancel.
For even \(r\) only \(1-z\) and the inverse factor at \(J\) affect degrees through \(J\).
In fact the coefficient at \(J+1\) is \(-1\) since all other primes are odd and larger.
Thus \(A(0)=1,\ b=1,\ u=-1,\ M=-z\) and \(B-MA\) first has coefficient \(+1\) at \(J\), with \(b/J\to0\).
The full support contains 0 and 1, so its differences have gcd one.
Within the rows the differences include \(J+1\) and \(J-1\), whose gcd is two, consistent even with maximal modulus \(d=2\) and effective order \(d/\gcd(d,b)=2\).
Negation changes order \(N\) to \(2N\), so \(P(z)\) and \(P(-z)\) have disjoint roots.
Their invertible linear change to \(A,B\) excludes a common complex zero, and \(A(0)=1\) excludes common content.

### Uniform Fourier bounds

Use \(dx/(2\pi)\) and \(\rho=e^{-1/J}\).
Every \(d_S\) is odd, so the correction cancels the empty factor exactly.
The inverse singleton factors in (2) put the plus sign in the numerator of (3).
In each \(L_i\) the absolutely convergent log series gives coefficient \(e^{-hp_i/J}/h\) at each of the two frequencies \(\pm hp_i\) for odd \(h>0\).
For larger subsets \(d_S/J\ge Y^2/J\ge Y/2\).
Summing geometric majorants bounds the remainder and the discarded singleton tail respectively by
\[
 \frac{2^{r+1}e^{-Y/2}}{1-e^{-Y/2}},\qquad
 \frac{2r e^{-Y}}{1-e^{-1}}.
\]
Both tend uniformly to zero for \(Y\ge r^2\).
For \(1\le h,h'<Y\), equality \(hp_i=h'p_j\) with \(i\ne j\) would give \(p_j\mid h\).
By orthogonality the squared \(L^2\) norm of the truncated sum is therefore at most \(2r\sum_{h\ge1}e^{-2h}=2r/(e^2-1)\).
One may take \(C_0=2\) eventually.

For \(a_n=\phi(n/J)\), only \(O(J)\) second differences occur and each is \(O_\phi(J^{-2})\).
Multiplying the kernel by \((1-e^{ix})^2\) gives the second-difference sum with its Fourier phases.
Integrating the trivial \(O_\phi(J)\) bound up to \(1/J\) and \(O_\phi(1/(Jx^2))\) beyond it on either side of zero gives a uniform kernel norm \(K\ge1\).
Convolution costs at most \(K\) on \(L^1\).
This checks directly the [kernel argument following (13)](../../claims/Yin_C_G0345_v904.md#prefix).

On the entire series only \(+p_i\) survive, since \(p_i/J\in[1,1+r^{-2}]\subset[1,5/4]\), higher odd multiples start at \(3J\) and composite indices exceed \(2J\).
There is no factor two in \(W\).
Its squared norm is at least \(r e^{-5/2}\).
The fourth moment has at most \(r+2r(r-1)\) matching ordered pairs of pairs, all weights at most one.
Applying Hölder with exponents \(3/2,3\) to \(|W|^{2/3}|W|^{4/3}\) gives \(\|W\|_2^3\le\|W\|_1\|W\|_4^2\).
Thus \(c_0=e^{-15/4}/(\sqrt2 K)\) works in (5).
On \(E'_r\) the integral of \(|L|\) is at least \(c_0\sqrt r/2\), so Cauchy–Schwarz gives probability at least \(\eta=(c_0/(2C_0))^2\).

### Displacement, compactness and radial mean

The displacement for \(1-i\pi\) is \(+\pi/J\).
For odd \(h\) the positive phase differs from \(-1\) by at most \(\pi h/r^2\), and the negative phase is its conjugate.
Hence the left side of (6) is at most \(2\pi/(r(e-1))+2\|E\|_\infty\), eventually at most \(c_0\sqrt r/8\).
Each log in the correction has mean zero and positive part at most \(\log 2\).
The correction therefore has norm at most \(4\log 2\) in \(L^1\).
Deleting either large correction at threshold \(c_0\sqrt r/8\) costs at most \(64\log 2/(c_0\sqrt r)\) in total.
All sets are measurable by continuity.
Relative to the sign of \(L(x)\) on the retained set, the first log ratio has that sign with magnitude at least \(3c_0\sqrt r/8\) and the displaced log ratio has opposite sign with magnitude at least \(c_0\sqrt r/4\).
This verifies both \(c=c_0/4\) and \(\delta=\eta/2\) for large \(r\).

The open disk contains no roots of either rotation.
Thus \(R\) and \(1/R\) are holomorphic on the right half-plane.
The spherical automorphism \(t\mapsto(1-t)/(1+t)\) sends \(R\) to \(-B/A\) and \(0,\infty\) to \(1,-1\), including the pole convention at \(R=-1\).
If a spherical subsequence converged, fixing the sign on a further subsequence would force distinct values \(0,\infty\) at the two interior points.
Continuity gives neighborhoods in a finite chart or its reciprocal with ordinary locally uniform convergence there.
The local limits are holomorphic in those charts and agree on overlaps.
Connectedness and the identity theorem therefore make the zero isolated.
On a small closed disk around it the boundary is separated from zero and infinity.
Uniform boundary bounds for the reciprocals then bound their center values by the maximum principle, contradicting (1).
The automorphism and its inverse preserve spherical local uniform convergence.
This works for every choice in \(E_r\).
Removing \(o(1)\) probability still leaves choices, even after deleting fixed arcs about \(1,-1\) of total probability below \(\delta/2\), since \(v_x=e^{ix}\).
It also rules out good sets with arbitrarily small fixed limiting loss as in (9) of the [three-or-more-value comparison](../../claims/Yin_C_G0345_v906.md#charts).

Let \(H(1/J)\) be the mean of \(\log\max(|A|,|B|)\) at radius \(\rho\).
Each individual log modulus of \(P(z)\) and \(P(-z)\) has mean zero by the constant term and zero-free disk.
Taking the maximum adds half the absolute difference to the half-sum.
The two pointwise maxima in the candidate differ by at most a factor two by taking sums and half-sums.
Consequently
\[
 \left|H(1/J)-\tfrac12\|\ell_{r,\cdot}(1)\|_1\right|\le\log 2,
 \qquad
 \left|\|\ell_{r,\cdot}(1)\|_1-\|L\|_1\right|\le4\log2.
\]
Together with (5) these prove the asserted two-sided order \(\sqrt r\) and disprove the two-value extension of the first bound in [v906 (4)](../../claims/Yin_C_G0345_v906.md#models).
No assertion about a further radial limit is needed.

### Full powers and the fixed seed

For any of the monic integral polynomials \(F\) here, triangularizing its integral companion matrix \(T\) over \(\mathbb C\) identifies \(\operatorname{charpoly}(T^a)=F_{[a]}\), with multiplicities even after collisions.
For \(a=p^j t,\ p\nmid t\), apply [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) to \(T^t\) with exponent index \(j+1\).
This gives exactly [G0911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits), \(F_{[pa]}\equiv F_{[a]}\bmod p^{j+1}\), including \(j=0\) and \(p=2\).
I also checked the [matrix proof](../../claims/Yin_C_G0345_v206.md#congruence).
Reduction to nonnegative entries preserves all traces modulo \(p^{j+1}\).
Among based closed walks of length \(p^{j+1}\), every shorter period divides \(p^j\), so the periodic walks are precisely repetitions counted by the shorter trace and the rest have full orbits.
Exterior powers supply every signed principal-minor sum.
Equivalently the [coefficient lift](../../claims/Yin_C_G0904_v244.md#digits) has coordinates \(c_i^p+pH_i(c)\) by symmetric expansion, gaining a digit by binomial expansion at each positive precision.
No degree or nonvanishing hypothesis from the resultant argument is used.

For \(P_r\), multiplication by a unit modulo \(N\) permutes the primitive exponents.
Every \(1\le a<J\) works, whereas at \(a=J\) orders drop to \(N/J\) and roots coalesce.
Distinct conjugates have torsion quotients.
For \(F=QP_r\) the full polynomial is \(Q_{[a]}(P_r)_{[a]}\).
Even below \(J\), \(a>1\) gives \(m(F_{[a]})=a m(Q)>m(F)=m(Q)\) by the root formula.
Thus the exact invariance concerns the cyclotomic factor alone.

For fixed \(Q\) as in v21 write \(D=\log\sum_j|[z^j]Q|\).
[Hay59, Part I §1.2, (1.2), p. 4](../literature/Hay59/Yin_U001.md#hay59-u001) gives each log mean at least \(\log|Q(0)|\ge0\), including circles through zeros with integrable log singularities.
Since the positive parts are bounded by \(D\), the added log ratio has \(L^1\) norm at most \(4D\).
Deleting angles where either added log ratio exceeds \(c\sqrt r/2\) in absolute value costs at most \(16D/(c\sqrt r)\).
Hence \(c/2,\delta/2\) work eventually, with onset depending on \(Q\).
On any compact neighborhood inside the half-plane the radii lie between \(e^{-M/J}\) and \(e^{-m/J}\) for some \(0<m\le M<\infty\).
They eventually avoid all zeros of both fixed rotations, including any on the unit circle.
This suffices for the local disk argument even if the global quotient has zeros or poles.

### What survives for a fixed nontorsion minimum

The candidate specifies no particular \(Q\).
A fixed monic integral minimum of a nonzero nontorsion algebraic integer satisfies the positive-measure hypothesis by [Smy08, p. 322](../literature/Smy08/Yin_U001.md#smy08-height-normalization) at the irreducible scope.
The seed alone cannot give this failure of compactness.
After cancellation its ratio is a fixed continuous rational map of the sphere, and along a subsequence \(e^{ix_r}\to v\) its inputs tend locally uniformly to \(v\) at the growing scale \(J_r\).

For such a seed the roots of \(Q\) cannot meet either cyclotomic orbit.
The product rows are coprime exactly when \(Q(z)\) and \(Q(-z)\) share no root, in particular under degree preservation since opposite conjugates collide on squaring.
For \(J>\deg Q+1\) the product agrees below \(J\) with \(G=(1-z)Q\), with coefficient \(Q(0)\ne0\) at \(J\).
Its support differences have gcd one since they include the prime \(J\) and \(0<\deg G<J\).
The constant is \(Q(0)\), normalizable to one by sign only for a unit.

For a degree-preserving unit normalize the product and \(G\) by that sign.
The polynomial \(G\) has a root at 1 and none at \(-1\), so its odd row is nonzero.
A signed translate of its even row would give a factor \(1\pm z^b\) with odd \(b\).
Its only possible torsion root is 1, forcing \(1-z\) and then an even \(Q\), contrary to degree preservation.
Thus the first discrepancy of \(G\) is finite and already fixes the product's discrepancy for all sufficiently large \(r\).
For instance \(Q=z^2-3z+1\) is irreducible by discriminant 5 and has distinct positive reciprocal roots of different moduli, so all powers preserve degree.
Here \(G=1-4z+4z^2-z^3\) gives \(u=-4\) and zero-model index 1.
The inner root \((3-\sqrt5)/2\) and its negative give a zero and pole of the product ratio on the disk, both attained in the half-plane chart.
This checks why the fixed-seed conclusion is confined to the inherited scale and eventual omission on compact sets.

Thus integral coefficients, coprime parity rows, the full power congruences and global omission of the two specified values together fail to force sequential compactness or a bounded radial mean at order two.
The counterexample with all these properties is cyclotomic.
The positive-measure products are reducible and have fixed total measure.
Neither example decides the degree-preserving nontorsion minimum case, contradicts the higher-order results, or resolves the [unrestricted Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Source completeness and prior findings

I found no unresolved source premise.
I checked the cited passages in the local editions of Ked07, Bel17, Den09 §1, MP10 and Hay59 and the normalization in Smy08 (1)–(2).
I used Hayman's centered corollary with boundary zeros, avoiding the malformed electronic opening display, and Deninger's Haar definition without the height identification.
The elementary analytic inputs also match [Keh25, Proposition 3.57(1), p. 40](../../literature/pdf/Keh25.pdf#page=40) for the stated conjugate exponents and \(2,2\), and [Sha23, Theorems 6.41 and 7.16, pp. 62, 69–70](../../literature/pdf/Sha23.pdf#page=62) and [Corollary 7.52, p. 88](../../literature/pdf/Sha23.pdf#page=88) on the connected chart disks.
I accept these external results at statement and application depth without a full review of their original proofs.

After the independent checks I compared [R1494](Yin_R_G1494_v1.md#finding) and [R1505](Yin_R_G1505_v1.md#finding) for the order, model and comparison, [R1503](Yin_R_G1503_v1.md#finding) for the kernel, and [R0562 v206](Yin_R_G0562_v206.md#uniform-radical-bound), [R1126](Yin_R_G1126_v1.md#finding) and [R0562 v1967](Yin_R_G0562_v1967.md#finding) for the congruence.
[G0147 v27](../../claims/Yin_C_G0147_v27.md#profile) and [R1279](Yin_R_G1279_v1.md#finding) concern separated prime sizes and distributional comparison.
No such limit law, large-order gap, normality theorem or earlier review verdict is a premise here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v21.md#statement) | All quantifiers, arithmetic properties, parity model, maps, (1) and angular sequential conclusion. |
| [Finding](#finding) | [Primes and polynomial](../../claims/Yin_C_G0917_v21.md#primes) | Prime count, selection including diagonals, (2), support, discrepancy, coprimality and disk zeros. |
| [Finding](#finding) | [Logarithms](../../claims/Yin_C_G0917_v21.md#logarithms) | Normalization, signs, convergence, uniform tails, orthogonality and (3)–(4). |
| [Finding](#finding) | [Band](../../claims/Yin_C_G0917_v21.md#band) | Kernel, frequency selection, moments, (5), absolute constants and probability. |
| [Finding](#finding) | [Charts](../../claims/Yin_C_G0917_v21.md#charts) | (6), both corrections, sign and size in (1), spherical limits and regular phases. |
| [Finding](#finding) | [Mean](../../claims/Yin_C_G0917_v21.md#radial) | Both bounds at the first discrepancy and the two-value obstruction. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v21.md#scope) | Full powers, collisions, fixed products, nontorsion seed, inherited scale, eventual omission and limitations. |
| [Finding](#finding) | [Parity convention](../../claims/Yin_C_G0345_v906.md#statement) | Effective order and rotation hypotheses only. |
| [Finding](#finding) | [Models](../../claims/Yin_C_G0345_v906.md#models) | Discrepancy (3) and first radial bound of (4) as comparison. |
| [Finding](#finding) | [Half-plane](../../claims/Yin_C_G0345_v906.md#charts) | Chart, phase and sequential quantifiers of (9) only. |
| [Finding](#finding) | [Separated primes](../../claims/Yin_C_G0147_v27.md#profile) | Comparison of prime scales and scope only. |
| [Finding](#finding) | [Multiplier](../../claims/Yin_C_G0345_v904.md#prefix) | Kernel estimate immediately after (13) for a fixed smooth symbol. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0911_v1.md#digits) | Definition and (3) for monic integral inputs with multiplicity. |
| [Finding](#finding) | [Matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Whole matrix argument applied to the companion power. |
| [Finding](#finding) | [Coefficient argument](../../claims/Yin_C_G0904_v244.md#digits) | Universal congruence and iteration only. |
| [Finding](#finding) | [Prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one, fixed relative width for each r. |
| [Finding](#finding) | [Cyclotomy](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots, factorization, integrality and irreducibility. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and probability Haar convention. |
| [Finding](#finding) | [Root formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Multiplicities, total measure and nonzero nontorsion minimum. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, nonzero constants and boundary zeros. |
