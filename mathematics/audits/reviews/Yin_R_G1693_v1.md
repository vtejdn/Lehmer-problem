---
author: Yin
---

# Independent whole-proof review of full prime normalization in C0917 v111

## Finding

**I recommend acceptance of (2), (3) and both forms of (5) at the stated scales.**
I found no mathematical gap or unresolved necessary premise in the [fixed proof](../../claims/Yin_C_G0917_v111.md#statement).
The small error at fixed occupied rank in the overview requires the bound on earlier mass proved under the contradiction hypothesis.
I specify this qualification below.
This finding makes no adoption or Task decision.

At 2026-12-13T08:09 UTC I reached this finding for Yin, the human record author, as a separate Codex reviewer outside proof development and repair.
I received the fixed input and checking instructions without proposer discussion or defense.
I formed my findings from the candidate and the relevant mathematical arguments before consulting prior project findings, including the separate review of v110.
I inspected all 283 lines of `mathematics/claims/Yin_C_G0917_v111.md`, 16,066 bytes, SHA-256 `6968A18BBED790626537F915A8E5DCFD70D4B51813DAFE48AF0DE11ABCE608A5`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working input independently of that base.

### Products, integrality and the compressed identity

Allow the minimum and degree to vary along the sequence.
The coefficients of each \(F_t\) are rational by symmetry and algebraic integers by monicity, hence integers.
All bases are nonzero.
Thus each full \(F_t\) has degree \(d\) even after collisions, constant one and total log measure \(t\mu\) by the root formula.
For a cyclotomic factor of order \(m\), substitution of \(z^l\) gives the product over orders \(e\) satisfying \(e/\gcd(e,l)=m\), since the zeros are simple and of precisely those orders.
Normalization at zero includes \(1-z\).
All such factors have measure zero, with boundary zeros allowed.
Before cancellation the sum and difference of the two measures are consequently \(j\mu\prod_{q\mid j}(1+1/q)\) and \(j\mu\prod_{q\mid j}(1-1/q)\).
The latter is positive, so every difference tested is nonzero.
With no correction the degree sum is \(2^{|\mathcal Q|}d\).

At each finite prime \(s\),
\[
 v_s(h)=\mathbf1_{s\in\mathcal Q\setminus\mathcal L},\qquad
 v_s(b)=v_s(j)-v_s(h)\ge\mathbf1_{s\in\mathcal L}.
\]
Thus every \(h/l\) for \(l\mid h\) and every \(b/l\) for \(l\mid R_1\) is integral, including at the primes removed from \(j\).
The recursion of [v22](../../claims/Yin_C_G0917_v22.md#euler) applies to both \(F_1\) and \(A/B\) since division by a constant-one integral series preserves integrality.
At order \(i\) the exponent is minus the first remaining coefficient there.
All products are locally finite in formal degree.

The identity \(t_m=\sum_{i\mid m}i f_i\) gives
\[
 \frac1{jn}\sum_{l\mid R}\mu_{\rm M}(l)t_{jn/l}
 =\sum_{v\mid jn}\frac{f_{jn/v}}v\sum_{l\mid(v,R)}\mu_{\rm M}(l)
 =\sum_{\substack{v\mid n\\(v,R)=1}}\frac{f_{j(n/v)}}v .
\]
Indeed \(v=jn/i\), so \(i\mid jn/l\) exactly when \(l\mid v\).
A surviving \(v\) is coprime to \(j\) and therefore divides \(n\).
Since \(D_lD_t=D_{lt}\), the last expression is \((K_{\mathcal Q}J f^{(j)})_n\).
The required denominator of the trace sum is \(bn\), introducing \(h=j/b\).
In the correction the coefficient comes from degree \(n/l\) only for \(l\mid n\).
After division by \(b\) it gives \(\mu_{\rm M}(l)(Jc)_{n/l}/l\).
Consequently the compressed integer list is exactly \(a=hK_{\mathcal Q\setminus\mathcal L}f^{(j)}+c\) and the negative normalized logarithm is \(K_{\mathcal L}Ja\).
Commutation and the unit diagonal of \(J\) give the actual quotient exponents \(bK_{\mathcal L}a\).
The finite-place check concerns these exponents and \(a\).
Neither integrality of all logarithmic coefficients nor an integral \(b\)-th root is used.

For \(n>0\) the Fourier coefficient of \(\log|1-\gamma z|\) on probability arclength is \(-(\gamma^\flat)^n/(2n)\).
The radial series converges in \(L^2\) for a circle base, and an exterior base contributes the reflected base \(1/\bar\gamma\) plus a constant in the logarithm.
Reflection commutes with positive powers.
This proves (6) and the second equality of (7), with
\[
 r_n=\frac1{bn}\sum_{|\gamma|>1}\epsilon_\gamma
             (\gamma^n-\bar\gamma^{-n}),\qquad
 \gamma=\beta^{j/l},\quad \epsilon_\gamma=\mu_{\rm M}(l)
\]
on the original occurrences.
Conjugation preserves signs and makes the data real.
The **unweighted** sum of depths equals the measure sum in (4), without dividing by \(b\).
For a negative sign every prime \(q\mid l\) gives a positive occurrence at divisor \(l/q\) by taking the \(q\)-th power.
The full choice set satisfies \(\sum_{q\in\mathcal Q}\log q=\log R\le A_0\log b\).

Positive signed depth forces some exterior base \(\gamma\) with nonzero net multiplicity \(d_\gamma\).
In \(\sum_{n\ge1}nr_n z^n\) its contribution has residue \(-d_\gamma/(b\gamma)\) at \(1/\gamma\).
The reflected poles lie outside the disk and distinct exterior bases give distinct points.
Bounded \(r_n\) would give convergence throughout the open disk, which is impossible.
At each fixed input \(x_n\) is bounded by the integrable logarithm, so (7) excludes bounded \(y\) since \(K_{\mathcal L}\) is then a finite bounded sum of dilations.
Finite support of \(a\) would give bounded \(y\).
This reasoning needs no uniform lower bound on the signed depth.

### Omitted harmonics and the local contradiction

Expanding \(K_{\mathcal L}J\) leaves a harmonic \(l\) with coefficient \(1/l\) exactly for \((l,R_1)=1\).
Thus the omitted harmonics in \(w\) occur once each, and \(y-r=x+w\).
For finite \(P_0>2\), the squared norm per unit column is at most \(\sum_{l\ge P_0}l^{-2}\le1/(P_0-1)\).
On \(I_T\) a surviving column requires \(i\le T/P_0\), and its squared norm is at most \(4i/T\) by the tail beyond \(T/(2i)\).
For \(T\le2N\) this uses only \(i<N\).
Summing column norms gives the first bound of (8).
Grouping \(i\) in the octaves ending at \(2^{-k}T/P_0\) gives the second with constant at most \(2/(1-2^{-1/2})\).
Octaves with endpoint below one are empty.
The empty prime set gives zero, and (4) eventually excludes finite \(P_0\le2\).

Even reflection of the coefficients through \(2N\) costs at most \(\sqrt2\) times their quadratic norm in variation by Parseval.
For the separate weighted polynomials the squared loss relative to the maximal squared octave norm is at most \(\sum_{k\ge0}4^{-k}=4/3\).
These estimates require no bound on a sum of reciprocal primes.

If either infimum fails to diverge, take a subsequence with bounded infimum and choose corrections within one of that infimum at each input.
For the local case take \(A,K\) from v110 (3) at \(C+1,M_0,A_0\).
If no octave exceeded \(K\), summing the same column bound for \(J\) from \(T\) downwards would bound \(y_n\), contradicting the pole.
At the first integer crossing \(N\), all preceding real endpoints are covered by taking integer parts.
Hence \(W_{2N}(w)\ll K/\sqrt{P_0}=o(1)\), even for \(N=1\).
The separate infima give the triangle inequality by adding approximants at each scale.
Applying v110 (3) to \(Ja-r\) with \(H=2N\) bounds the very octave \(I_N\) as soon as \(\log b\ge2A\) and \(b\ge b_0\).
This contradiction uses only an octave bound.

For the finite cutoff write \(D=\deg U+\deg W\) for the actual pair.
At \(m>H\) the low part uses the measure at \(H\) with multiplier \((H/m)\chi(n/H)\), so unspecified higher coefficients disappear.
For a high part \((1-\chi(n/H))\lambda^n/n\), the positive bands at \(L=2^kH\) have symbols
\[
 L^{-1}\frac{\chi(t/2)-\chi(t)}{t},\qquad t=n/L>0,
\]
extended by zero at nonpositive \(t\).
They telescope to the cutoff tail for \(\lambda=1\).
Rotation by the phase of \(\lambda\) and Poisson convolution at radius \(|\lambda|\) give the bound for \(0<|\lambda|\le1\), using the identity convolution at radius one.
The zero base contributes nothing.
Two sampled differences bound each kernel integral by \(O(1/L)\), and a compact cutoff of \(t_+\) at \(m\) implements \(n/m\) with uniformly bounded integral.
For \(m\le H\) use the original tests.
Counting every occurrence with absolute weight \(1/b\) gives \(\sup_m W_m(x)\ll W_H(x)+D/(bH)\).
Since \(D>0\), \(H=\lceil cD/b\rceil\) gives error at most \(1/c\) inside this bound, uniformly in the corrections.
Only the tail calculation of v106 is needed here.

### Radial bound, coefficient extraction and reduction

Assume \(m(U-W)/b\le C\) and fix a rank \(T\) before taking limits.
At its index \(N\), each occupied index through \(N\) of the actual exponent list is \(li\) with \(l\mid R_1\) and \(a_i\ne0\).
Thus \(t_N\le T2^{|\mathcal L|}\), with overlap or cancellation harmless.
For nonempty \(\mathcal L\), \(2^{|\mathcal L|}\le b^{\log 2/\log P_0}\) by \(R_1\mid b\), and for the empty set it equals one.
The integer estimate [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) therefore gives
\[
 h_{1/N}(U,W)/b
 \ll C+(1+M_0)(1+T2^{|\mathcal L|})^2/b
 =O(C)+o_T(1).
\]
Its cost uses the difference of this pair.
After removing the initial monomial the first coefficient is a nonzero integer, so subtracting its log modulus from the measure only improves the bound.
There is no denominator loss or degree factor.

I checked the coefficient step within this radial input as well.
After earlier binomial factors are cleared, the discrepancy at each occupied \(r\le N\) is \(-d_r e^{-r/N}\) on scaling, where \(d_r\) is the corresponding Euler exponent.
The scaled measure sum \(M'\) lies in \([0,M_0]\), the binomials add zero, and the scaled log maximum \(H'\) is at most \(h_{1/N}+W_{\rm prev}\log2\) for earlier absolute exponent sum \(W_{\rm prev}\).
In [v5 (1)](../../claims/Yin_C_G0917_v5.md#coefficient) the two Blaschke derivative terms together cost \(e^{M'}\) after division by \(r\), by the weights \(1-2j/r\) and Cauchy–Schwarz.
Fejér averaging bounds the remaining multiplier by \(e^{M'}\), and twice the absolute log difference integrates to \(2(2H'-M')\).
Padding by zero bases changes none of this.
Since \(e^{-r/N}\ge e^{-1}\), this gives
\[
 |d_r|\le e^{1+M_0}(1+4h_{1/N}+4W_{\rm prev}\log2).
\]
It yields the logarithmic bound on total multiplicity in v24, whose \((1+t_N)\log(2+h_{1/N})\) loss is absorbed with a quadratic cost in \(1+t_N\).
The estimate is uniform even at \(r=N\) and for unequal degrees.

For \(s=1/N\) the function \(-2b^{-1}\log|(U/W)(e^{-s}z)|\) has boundary \(L^1\) norm
\(2(2h_s-m_s(U)-m_s(W))/b\le4h_s/b\).
Undoing the damping through \(2N\) uses the even symbol \(e^{|t|}\chi_0(t)\) from [v26 (2)–(4)](../../claims/Yin_C_G0917_v26.md#reflection).
The exterior correction to subtract has integration intervals \([-u,-u+2\min(s,u)]\) at depth \(u\), including \(u=s\).
Their total length is at most \(2M_0\) and the upper endpoints are at most \(s\).
Negative parameters use Poisson probabilities, positive ones the same cutoff with exponent parameter at most one.
The sampled kernels have bounded integral by the second-difference estimate, including the corner at zero.
This supplies a real even interpolant of \(x\) of variation at most one fixed \(C_1\) eventually for each fixed \(T\).
The threshold may depend on \(T\).

For the rank induction set \(V_0=\sum_{i<N}|a_i|\).
Adding \(w\) through \(2N\) and deleting earlier \(J\)-columns costs \(O(V_0/\sqrt{P_0}+V_0)\), since a unit column with its reflection has squared norm \(2\sum_{l\ge1}l^{-2}\).
The residual \(y'\) vanishes below \(N\) and has \(y'_N=a_N\).
At \(S=\{j:Nu_j\ge(\log b)/10\}\) in the exterior indexing of v95, the omitted terms cost at most \(2M_0b^{-9/10}\) by integrating the two Poisson modulations, with combined variation at most \(2u_j e^{Nu_j}/b\) per omitted label.
Absorb them into the interpolant \(\tau\) so \(y'=\widehat\tau+r_S\) through \(N\).
Write \(D_j=(1-\gamma_j z)/(1-\bar\gamma_j^{-1}z)\) and \(D_S=\prod_{j\in S}D_j\).
The multiplier in line 251 is normalized by \(D_S(0)=1\), with boundary modulus \(e^{\sum_S u_j}\le e^{M_0}\).
This distinction matters for the leading coefficient.

With the cutoff \(\eta\) of [v95 (4)](../../claims/Yin_C_G0917_v95.md#cutoff), the function
\[
 D_S\left(\sum_{n>0}\frac nN\eta(n/N)\widehat\tau(n)z^n
       -\frac1N\sum_{j\in S}\frac{\epsilon_j}b\frac{zD_j'}{D_j}\right)
\]
is analytic past the closed disk.
The negative derivative adds \((n/N)r_{S,n}\) before multiplication.
Each boundary log derivative is a Poisson kernel of integral one, so their scaled cost is at most \(|S|/(bN)\le10M_0/(b\log b)\).
The measure term costs \(O(\|\tau\|_{\rm TV})\) by the truncated positive-part kernel.
All lower coefficients vanish, giving exactly \(a_N\) at \(N\), of modulus \(O_{M_0}(1+C_1+V_0)\).
This calculation uses no correspondence of signs.
Starting with \(V_0=0\) proves bounded mass at every fixed rank.

**Qualification to line 53.**
Small total error through twice the last index uses this mass bound.
Rank alone would fail even for the formal lists with \(\mathcal L=\{p\}\), \(a_1=p\), \(a_p=1\) and zero between them.
Then \(w_p=1\) at rank two.
Such a prefix can be prescribed by adjusting \(c\) with signed binomials, without any guarantee of bounded difference cost.
In the actual contradiction (8) now gives \(o_T(1)\) in variation, so the common bound for v110 (2) is \(C_1+1\) for every fixed \(T\).
Choose \(T\) above its \(K\), then take \(b\) sufficiently large for that rank and \(\log b\ge2A\).
The conclusion through \(N\) contradicts mass at least \(T\).

For any other integral presentation, factor out the gcd with constant one.
The entries are primitive and unique factorization over \(\mathbb Z[z]\) gives the same reduced pair with this normalization.
The common factor has nonnegative measure and adds that measure to the log measure of the reduced difference.
Apply the radial and reflection estimates to the reduced pair, whose measure sum can only decrease.
Keep the **original labelled list** for the power condition, since cancelled terms contribute zero together to \(r\), and the quotient fixes \(x\) and the formal logarithm while the original construction still supplies \(a,y\).
No power correspondence in the reduced factorization is needed.
The finite tail estimate can independently use the roots of any actual pair.

### The two inputs from v110

I checked [v110](../../claims/Yin_C_G0917_v110.md#statement), lines 1–210, 13,667 bytes, SHA-256 `CB9923152B582C3B6549AE6B0F785A809A878A389907746937931DC9613D88F2`, including how the proof replaces the common power in v95 and v106.
The [independent finding R1692](Yin_R_G1692_v1.md#finding) covers that same proof.
At 2026-12-13T08:13 UTC I also checked the [selected version](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps), whose proof through line 211 has SHA-256 `3A0BF468B3DBB36CDB56DA7F3E8723A4E85CF454E016B4BD1486F8B8198D3FC9`.
Replacing just lines 196–197 in memory by the earlier line 196 reproduces the initial digest.
The added wording identifies the shallow interpolation, column estimate and full forward implication already used in the linked proof and checked below.
Here the additional list is empty.
Both applications have \(b\ge3\) eventually and use the same fixed \(M_0,A_0\).
The constants depend only on these bounds and the relevant interpolation cost.

For the variable primes, the reciprocal sum with weight \(1+\Omega(m)\) over their products equals
\(\prod_q(1-1/q)^{-1}(1+\sum_q1/(q-1))\) by geometric summation.
Through \(\log^2(3b)\) the product and the parenthesis are each \(O(\log\log(3b))\) by the prime product bound and the harmonic sum.
Above that cutoff there are at most \(A_0\log b/\log 2\) primes, so both the logarithm of the remaining product and the additional sum are \(O_{A_0}(1/\log(3b))\).
The total is \(o(\log b)\).

At the derivative threshold \(Nu_j\ge(\log b)/2\) the retained count is at most \(2M_0N/\log b\).
The zero-constant polynomial matching the weighted coefficients makes the apparent pole at zero removable in v110.
The unsigned normalized product clears all poles and gives boundary cost at most \(C'+2M_0/(b\log b)\).
The v34 contour uses the unweighted depth atoms of the retained list.
At maximal density at most \(D\), their \(O(D)\) nearby factors cost \(O(D\log(2/\rho))\) in the negative log modulus on a common radius by averaging, and the distant factors cost \(O(D)\) by the Poisson estimate.
Avoiding finitely many radii costs nothing.
Multiplying the contour integral of \(z^{N-1}W\) in v110 by \(-bN/(2\pi\mathrm i)\) gives the signed integer count including coincidences, since \(V/z\) integrates to zero there.

For \(L\ge(1+\varepsilon)\log b\) put \(\beta=\varepsilon/(1+\varepsilon)\).
With \(k=\Omega(m)\), \(\rho_k=\rho_* /(k+1)^2\) and \(D_m=\beta mL/(16C_3\log(2/\rho_k))\), one has \(D_m\gg L\) since \(m\ge2^k\).
The inverse threshold \(1/D_m\) costs \(O((1+k)/(mL))\).
The bad pullback under \(x\mapsto mx\) is counted once per integer, regardless of the path.
For \(y=Nu_j\ge L\), \(mL\le2y\), the two losses in v110 (6) are at most \(\beta y/8\) each against \(\log b-y\le-\beta y\).
The count is \(O(y^2e^{-3\beta y/4})<1\) for large \(b\).
A positive occurrence thus forces a negative one inside.
Its indicated prime increases depth relative to the starting occurrence by at least \(2(1-d_k)\ge3/2\), and a negative start goes straight to its positive power.
The product bound \(\prod_k(1-d_k)^{-1}\le2\) keeps \(y\ge mL/2\) and the angular ratio at most \(2B+1\).
Indefinite growth is impossible at fixed \(N\).
This gives exceptional length \(O((\log\log(3b))^2/L)\).

I checked the following two distinct ways to obtain the derivative polynomial and use this bound.

* For v110 (2), the fixed-rank estimate in v95 gives \(W_T\) and hence bounded interpolation of \(r\) through \(P=n_T\).
  The retained dyadic counts satisfy \(\sum_m J_m/m\le20M_0/\log b\), and the omitted bands telescope at cost \(O(M_0(1+\log b)^2b^{-9/10})\).
  The commutator therefore vanishes in measure by the weak maximal estimate at fixed \(T\).
  The \(O(W_T)\) quadratic bound on smoothed \(Ja\) gives vanishing integral on the exceptional set.
  This permits a rank-independent variation bound for v25 (7) through \(P/4\).
  After removing that quarter the remaining columns have at most three harmonics and total absolute coefficient sum at most \(2W_T\).
  The Fejér error after normalization is bounded per frequency by \(2W_T\|p_0\|_\infty\sqrt{J_P/(d+1)}\).
  Fix the tolerance of v25 (9) first and then take \(d=C_TJ_P\), which is eventually at most \(P/2\).
  The resulting common mass bound \(K_*\) through \(P-d\) forces \(P-d<N=n_{K_*+1}\) for fixed \(T>K_*\).
  Hence \(P\le2N\) eventually and \(n_T-N=O_T(N/\log b)\).
  At \(P=N\) it also forces \(J_N\ge1\).
  At \(N\), removal of shallow terms costs at most \(2M_0/\sqrt b\), giving the required derivative polynomial after cutoff.
* For v110 (3), v106 also needs the shallow estimate, the column bound and the forward implication of v105 (2), as noted in R1692.
  At a first crossing \(m=N_B\) erase \(a_m\) before estimating the weighted polynomial \(Y_m^-\) of the earlier columns.
  This gives \(\|Y_m^-\|_2=O(B)\), so (2) of v106 bounds \(|a_m|\le\|P_m\|_1+e^{M_0}\|Y_m^-\|_2\).
  Its corrected density differs from \(Y_m\) by \(e^{-2M_m}\bar Q_d(P_m-DY_m)\), giving exact agreement through \(m-d\).
  Taking \(d=\lceil(1+B)^2\rceil J_m\) keeps the cost bounded independently of \(B\).
  The choice \(m=\min(2t,N_B)\) with factor \(m/t\le2\) gives all earlier weighted tests through \(N_B-d_{N_B}\).
  Thus v105 (2) supplies a common \(K_0\).
  For fixed \(B>K_0\), \(N_B-d_{N_B}<N=N_{K_0}\le N_B\) forces \(J_{N_B}\ge1\) and \(N_B-N=O_B(N/\log b)\).
  The part of \(I_{N_B}\) below \(N\) has mass at most \(K_0\), so mass from \(N\) through \(N_B\) exceeds \(B-K_0\), even if the endpoints coincide.
  At the earlier crossing subtracting the observed and shallow derivative polynomials from \(Y_N\) gives the bounded extension for the retained terms.

In each proof the retained count forces \(D_0=N/\log b\ge1\) eventually since \(10M_0<1\), using \(N/N_B\to1\) in the second.
The failing prefix has \((H-N)/D_0\to\infty\).
With \(h'=\min(H-N,\lfloor\sqrt{ND_0}\rfloor)\), the translated data have \(h'/D_0\to\infty,\ h'/N\to0\).
Deleting earlier columns leaves only first harmonics through \(N+h'-1<2N\).
The derivative factor becomes \(1+j/N\) at translated order \(j\), with nonzero integral constant.
At threshold \(\alpha\log b\), \(0<\alpha<1\), omitted variation is at most \(2M_0b^{\alpha(1+h'/N)-1}=o(1)\).
The original \(\alpha=1/2\) gives real Taylor data, bounded analytic numerator norm, inner denominator with at most \(2M_0D_0\) zeros and value at zero at least \(e^{-M_0}\) in modulus.
Actual poles are at most simple and have total depth at most \(M_0<(\log2)/8\).

For a rectangle \(0<v_-\le\Re s\le v_+\), \(|\Im s|\le T_0\), a lifted pole at scale \(R'\) requires \(R'u_j\ge v_-\) and angular distance in turns at most \(T_0u_j/(2\pi v_-)\).
For every \(1\le R'=o(D_0)\) on any subsequence use \(L=v_-N/R'\).
At \(R'=D_0\) above the line use \(L=v_-\log b\) with \(v_->1\).
Both give vanishing probability.
Below the line one may choose \(v_+<\alpha<1\) separately, keeping the translated data unchanged.
This meets [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement) even for bounded \(D_0\).
With original numerator bound \(H_*\), its \(2(1+H_*)e^{26H_*}\) is independent of the fixed multiple of \(D_0\).
Writing this bound as \(L_*\), take \(T>K_*+L_*\) or \(B>K_0+L_*\), respectively.
Then choose a fixed multiple to contain the entire interval through \(n_T\) or \(N_B\) strictly below the translated endpoint.
The first interval contains at least \(T-K_*\) occupied integers and the second has mass greater than \(B-K_0\), both impossible.

### Prime powers and limits

A failing subsequence has a further subsequence with \(p\to\infty\) or one fixed \(p\).
For \(p\to\infty\), take \(b=j,\ \mathcal L=\{p\}\).
The correction in (5) is precisely \((A/B)^j(B(z^p)/A(z^p))^{j/p}\), giving the two actual terms of (3).
The uncorrected degree sum is \(2d\), so use \(c/2\) in the finite cutoff.
This includes \(k=1\).
For fixed \(p\), take \(b=j/p\to\infty,\ \mathcal L=\varnothing\).
Now the two cyclotomic products are \(A^pB(z^p)\) and \(B^pA(z^p)\) raised to \(b\).
They form a subclass of the allowed pairs.
In either case \(A_0=1\) works eventually and the measure bound is exactly (1).
In the fixed case both the normalized log measure and the uncorrected list from (6) must be divided by \(p\).
Homogeneity of \(W_H\) and the parameter \(c/(2p)\) give exactly \(H=\lceil cd/j\rceil\).
The general examples \(b=j\) at growing least prime and \(b=j/R\) for the empty set retain all of (4), including \(b\to\infty\).

The comparisons with [v41 (3)](../../claims/Yin_C_G0917_v41.md#statement) at \(a=j/p\to\infty\) and [v26 (20)](../../claims/Yin_C_G0917_v26.md#primes) in its concentrated fixed window are accurate.
Neither supplies a premise here.
This argument gives no conclusion for arbitrary unsubstituted \(j\)-th powers of corrections at growing primes.
In a hypothetical shrinking family, \(u\le p\mu\le2u\) implies \(p\to\infty\) and \((p+1)\mu\le3u<M_0\).
Thus the proposed \(O(p)\) upper bound would contradict (2) on that subsequence.
The proof gives neither that upper bound nor existence of such a family and leaves the [unrestricted disjunction](../../tasks/Yin_T_G0002_v1.md#contract) open.

### Dependency evidence and source completeness

I found adequate identification and support for the necessary mathematical inputs.
I used prior independent coverage at the unchanged scopes below, without extending any earlier verdict to v111.

* The proof bodies of v24, v25, v26, v40, v105 and v106 reproduce the respective digests in [R1543](Yin_R_G1543_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1562](Yin_R_G1562_v1.md#finding), [R1689](Yin_R_G1689_v1.md#finding) and [R1690](Yin_R_G1690_v1.md#finding).
  For [R1557](Yin_R_G1557_v1.md#finding), [R1636](Yin_R_G1636_v1.md#finding) and [R1648](Yin_R_G1648_v1.md#finding) I reproduced the reviewed digests in memory by reversing only the retained-set clarification at v34 line 155, the two attribution lines at v88 lines 84 and 276, and the links at v95 lines 84 and 340 respectively.
  I checked the current v22 recursion directly and compared [R1522](Yin_R_G1522_v1.md#finding).
* I used [Den09](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for probability normalization and centered Jensen including boundary roots.
  For primitive reduction I used Hun74 III.6.11 and III.6.14, pp. 162–164, at the [recorded algebra scope](Yin_R_G1560_v1.md#scope-and-source-completeness).
  For v24 I used R1543's Ahlfors §21 and §26 inspection for normalized spherical area and distinct interior preimages on doubled disks.
  The conformal change, common atoms, integrated counts and gap comparison charge \(m(U-W)\) once, irrespective of the degree or gap lengths.
  My scaled coefficient check agrees with [R1162](Yin_R_G1162_v1.md#finding) and R1543.
* For v110 I used the [modulus-one product](../literature/Wil74/Yin_U001.md#prime-product), the [disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution), [finite Blaschke derivative](../literature/GMR18/Yin_U001.md#gmr18-u001) and [oriented count](../literature/Sha23/Yin_U001.md#sha23-u001).
  I retain R1544 and R1689 for the underlying finite interpolation arguments, including their [Sanders v5](../literature/San20/Yin_U001.md#local-regularity) qualifications.
  In v105 the enlarged cost \(O_C(X^8\log^9(2L))=o(L)\) with \(X=L^{1/20}\) still leaves exponentially many shifts.
  The final fixed band costs only \(O_C(\log(2L))\), contradicting the lower bound of order \(X/\log L\).
* I used R1562 for the underlying Laurent and limit arguments of v40.
  The first discrepancy uses v39 (7) only at earlier orders because \(\partial Q_i\) has zero constant.
  The later zero-face step uses v39 (6) with smaller-scale exclusion alone.
  In v38 the scaled Bézout identity has right side \(\pi^h\) in the valuation ring.
  Since the independently parametrized denominator has nonzero reduction, one can divide the other factor by \(\pi\) successively \(h\) times, retaining the integer content test.
  The v37 lift average \(1/(2\pi R_i)\) cancels the \(2\pi\) in the zero count, so the strict pole budget enters v36 without a degree or angular factor.
  There [Smyth's threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) and [Dim19 Theorem 1](../literature/Smy08/Yin_U001.md#smy08-house) apply to the indicated extreme coefficient minimum, giving \(d\log(\operatorname{house})/2\ge(\log2)/8\) in the remaining reciprocal case.
  The length bound then uses [JKS24 Theorem 1.1(i)](../literature/JKS24/Yin_U001.md#jks24-u001) with ordered integer frequencies, constant \(1/26\) and denominator \(k+1\).

I accept the external inputs at their recorded statement and application scopes.
I did not re-audit entire external proofs, determine priority or perform proof-assistant verification.
For adoption the actual v110 (2) and (3) and their different uses must both be retained.
The common-power statements of v95 and v106 alone would leave the mixed-prime case unsupported.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v111 prime powers](../../claims/Yin_C_G0917_v111.md#statement) | All of (1)–(3), quantifiers, fixed and growing primes, permitted corrections and scope of the overview. |
| [Finding](#finding) | [v111 mixed products](../../claims/Yin_C_G0917_v111.md#data) | Definitions and both assertions of (5) under (4), other presentations, finite cutoff, (6) and both examples. |
| [Finding](#finding) | [v111 integral list](../../claims/Yin_C_G0917_v111.md#identity) | All of (7), inclusion and exclusion, correction exponents at each prime, reflection, depth, power assignment, survival and infinite support. |
| [Finding](#finding) | [v111 omitted harmonics](../../claims/Yin_C_G0917_v111.md#missing) | Both bounds of (8), support, real endpoints, empty set, Parseval and separate weights. |
| [Finding](#finding) | [v111 local divergence](../../claims/Yin_C_G0917_v111.md#local) | Infimum, first crossing, v110 (3), finite-degree estimate and cancellation. |
| [Finding](#finding) | [v111 difference divergence](../../claims/Yin_C_G0917_v111.md#radial) | Euler count, v24 and v26 constants, rank induction by v95 (4), v110 (2), choice of rank and all integral presentations. |
| [Finding](#finding) | [v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Subsequences, substituted products, both normalization and ceiling changes, conditional upper bound and remaining question. |
| [Finding](#finding) | [v110 signed-list estimates](../../claims/Yin_C_G0917_v110.md#statement) | Both implications at fixed cost and depth with no auxiliary list, integer endpoint and uniform trimmed range. |
| [Finding](#finding) | [v110 prime choices](../../claims/Yin_C_G0917_v110.md#powers) | Logarithmic budget on the entire set, repeated occurrences and distinct choices for negative signs. |
| [Finding](#finding) | [v110 product sum](../../claims/Yin_C_G0917_v110.md#weight) | Geometric moments and the uniform small and large prime estimates in (4). |
| [Finding](#finding) | [v110 derivative input](../../claims/Yin_C_G0917_v110.md#angle) | Angular bound (5), signed contour count (6), unweighted depth atoms and denominator normalization. |
| [Finding](#finding) | [v110 variable prime iteration](../../claims/Yin_C_G0917_v110.md#iteration) | Thresholds, count per product, both starting signs, aperture, depth gain and vanishing exceptional length. |
| [Finding](#finding) | [v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Proof of (2) using empty additional list, fixed ranks, spacing and the altered pole test. |
| [Finding](#finding) | [v110 separate measures](../../claims/Yin_C_G0917_v110.md#local) | Proof of (3) including the inputs clarified at lines 196–197, earlier crossing, translation and uniformity. |
| [Finding](#finding) | [v22 formal recursion](../../claims/Yin_C_G0917_v22.md#euler) | Constant-one integral series, successive factor removal, finite determination and uniqueness. |
| [Finding](#finding) | [v25 full powers](../../claims/Yin_C_G0917_v25.md#mixed) | Power conventions, divisor signs and uncancelled measure sum only. |
| [Finding](#finding) | [v88 dilation operators](../../claims/Yin_C_G0917_v88.md#cyclic) | Commutation and harmonic restriction by the finite prime product. |
| [Finding](#finding) | [v26 reflected logarithms](../../claims/Yin_C_G0917_v26.md#reflection) | All uses of (2)–(4) for arbitrary integral pairs, radial correction, symmetry, boundary roots and cost through twice the endpoint. |
| [Finding](#finding) | [v105 local norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex measures at integer scales, variation, Fourier sign, homogeneity and pointwise bound. |
| [Finding](#finding) | [v105 column estimate](../../claims/Yin_C_G0917_v105.md#indices) | Quadratic norm on real octaves, subsets of harmonics and sums over earlier columns. |
| [Finding](#finding) | [v106 smooth tail](../../claims/Yin_C_G0917_v106.md#application) | Lines 339–356 for any reflected weighted list by linearity, with the actual degrees and the original tests through the cutoff. |
| [Finding](#finding) | [v24 radial estimate](../../claims/Yin_C_G0917_v24.md#statement) | Integer (1) at every occupied rank for the actual pair and the reduced pair, with absolute constants. |
| [Finding](#finding) | [v24 radial absorption](../../claims/Yin_C_G0917_v24.md#conclusion) | All scaled first discrepancies, coefficient sizes, logarithmic losses and uniformity in multiplicity. |
| [Finding](#finding) | [v5 first coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality of (1) with zero padding, scaled radii, leading order and Fejér weights. |
| [Finding](#finding) | [v95 rank estimate](../../claims/Yin_C_G0917_v95.md#cutoff) | Equations (3)–(5) with no extra list, no need for a common power, shallow cost, derivative sign, constant one and induction. |
| [Finding](#finding) | [v41 earlier normalization](../../claims/Yin_C_G0917_v41.md#statement) | Comparison only with (3) when the smaller power tends to infinity. |
| [Finding](#finding) | [v26 earlier corrections](../../claims/Yin_C_G0917_v26.md#primes) | Comparison only with the concentration and window hypotheses of (20). |
| [Finding](#finding) | [v88 prime product](../../claims/Yin_C_G0917_v88.md#harmonic) | Ordinary inverse prime product at a real threshold in v110. |
| [Finding](#finding) | [v34 contour selection](../../claims/Yin_C_G0917_v34.md#contour) | Maximal density, retained occurrences, near and far factors and radius selection before any power rule. |
| [Finding](#finding) | [v25 interpolation and kernels](../../claims/Yin_C_G0917_v25.md#interpolation) | Finite implication (7) for the first quarter and the second-difference bound for both types of cutoff. |
| [Finding](#finding) | [v25 stable interpolation](../../claims/Yin_C_G0917_v25.md#approximation) | Equation (9) at a cost fixed before the rank-dependent approximation. |
| [Finding](#finding) | [v95 first quarter](../../claims/Yin_C_G0917_v95.md#smoothing) | Dyadic sum, commutator and variation bound at fixed rank with empty auxiliary list. |
| [Finding](#finding) | [v95 earlier ranks](../../claims/Yin_C_G0917_v95.md#spacing) | Fejér error, uniform tolerance and separation (9)–(11) in the single-list case. |
| [Finding](#finding) | [v95 translation](../../claims/Yin_C_G0917_v95.md#translation) | Removal of earlier columns and witness conditions with the angular input of v110. |
| [Finding](#finding) | [v105 integer octave implication](../../claims/Yin_C_G0917_v105.md#statement) | Full forward bound (2) for the corrected shortened prefix in v106 as used by v110. |
| [Finding](#finding) | [v105 weighted extension](../../claims/Yin_C_G0917_v105.md#bands) | Equation (3), positive-band kernels and bounded integral after summing rescaled measures. |
| [Finding](#finding) | [v106 first crossing](../../claims/Yin_C_G0917_v106.md#bounds) | Shallow terms, cleared polynomial and crossing coefficient in (2)–(3) with zero additional depth. |
| [Finding](#finding) | [v106 corrected measures](../../claims/Yin_C_G0917_v106.md#removal) | Exact agreement through the trimmed endpoint and application of v105 (2). |
| [Finding](#finding) | [v106 two crossings](../../claims/Yin_C_G0917_v106.md#spacing) | Orders, admissible scale and excess mass including coincident endpoints. |
| [Finding](#finding) | [v106 local translation](../../claims/Yin_C_G0917_v106.md#transfer) | Earlier columns, derivative weighting, original and replacement witnesses with v110 (5). |
| [Finding](#finding) | [v40 derivative transfer](../../claims/Yin_C_G0917_v40.md#statement) | Conditions for (4) at both translations, all subsequences, bounded scales, mass, degree and rectangles. |
| [Finding](#finding) | [v40 uniform constant](../../claims/Yin_C_G0917_v40.md#limit) | Original numerator in (9), zero face, separate pole and boundary inputs and strict threshold. |
| [Finding](#finding) | [v38 valuation scaling](../../claims/Yin_C_G0917_v38.md#coprime) | Primitive denominator, Bézout scaling and successive reductions in the zero-face input. |
| [Finding](#finding) | [v37 pole scaling](../../claims/Yin_C_G0917_v37.md#lifts) | All periodic lifts, probability normalization and depth bound in (7). |
| [Finding](#finding) | [v36 threshold](../../claims/Yin_C_G0917_v36.md#arithmetic) | Degree and house conversion at the strict bound in (6). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithmic measure, boundary integrability and the univariate root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen after removal of the initial monomial and on scaled circles with boundary roots. |
| [Finding](#finding) | [Wil74 U001](../literature/Wil74/Yin_U001.md#prime-product) | Theorem 1 at fixed modulus and class one. |
| [Finding](#finding) | [GMR18 U001](../literature/GMR18/Yin_U001.md#gmr18-u001) | Finite normalized product log derivative, repetitions and constant rescaling. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel mass, positivity and reproduction for continuous harmonic components. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#sha23-u001) | Oriented count on circles avoiding the labelled points. |
