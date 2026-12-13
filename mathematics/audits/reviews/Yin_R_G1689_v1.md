---
author: Yin
---

# Independent review of scale-dependent Euler interpolation in C917 v105

## Finding

**I recommend acceptance of (2), its converse and both tail assertions at the stated scope.**
I found no mathematical gap or unresolved necessary premise in the [fixed candidate](../../claims/Yin_C_G0917_v105.md#statement), including (1) and (3)–(8).
The larger band cost leaves enough shifts to obtain a period.
The last pairing uses a separate cutoff of bounded frequency ratio, which is essential to the contradiction.

At 2026-12-13T07:35 UTC I reached this finding for Yin, the human record author, on lines 1–238 of Yin_C_G0917_v105.md, 17,534 bytes, SHA-256 `5A2B2D430B6EC5515542648811051B5156FC51DDBDD6C0B54A89368ED30AE9E0`.
I worked as a separate Codex reviewer outside proof development and repair, with the fixed text, checking instructions, rules and mathematical inputs, without proposer discussion.
I reconstructed the proof and checked the dependency arguments, primary estimates and parameter substitutions before consulting the earlier R findings identified below.
This is a whole-proof mathematical review, without proof-assistant verification or an adoption decision.

### Independent choices of measures and the three extensions

A density \(\sum_{n=1}^m(n/m)y_nz^n\) gives feasibility at every integer \(m\).
Scalar multiplication gives absolute homogeneity, and adding arbitrarily close approximants scale by scale before maximizing gives subadditivity.
At \(m=n\) variation dominates \(|y_n|\), so only the zero list has norm zero.
When \(W_H(y)>0\) one can choose each needed measure with variation at most \(2W_H(y)\), even if some individual infima vanish.
When it is zero, all data and all chosen measures can be zero.
No attainment or compatibility of the infima enters.

For the comparison with [v90 (1)](../../claims/Yin_C_G0917_v90.md#statement), multiply its measure coefficients by the sampled truncated positive part at scale \(m\).
The jump of the derivative at the corner contributes finite variation, so the absolute second differences sum to \(O(1/m)\) by the integral of the successive derivative differences.
The resulting kernel is \(O(\min(m,1/(m\|x\|^2)))\), of bounded integral by splitting at \(1/m\).
The symbol vanishes at zero, so no prescribed mean is needed.
If the error has octave norm at most \(C\), the squared norm of its weighted prefix is at most \(C^2\sum_{j\ge0}4^{-j}=4C^2/3\).
Its analytic density thus costs \(O(C)\) in variation.
This proves sufficiency of the old hypothesis directly.

For (3), put \(r_j=\lfloor m2^{-j}\rfloor\) and \(T_j=m2^{-j}\).
At \(1\le n\le m\) the sum of symbols through \(j=J\) is \(1-\chi(2^{J+1}n/m)\), equal to one for the last \(J\) with \(T_J\ge1\).
Every nonzero summand with \(j>0\) has \(n\le r_j\), so multiplication by \(r_j/m\) converts the prescribed \(ny_n/r_j\) to \(ny_n/m\).
Only the top term can introduce frequencies above \(m\).
All symbols kill nonpositive frequencies and the same two differences give a uniform bound on the \(L^1\) norms of their kernels.
Since \(\sum r_j/m\le2\), the asserted analytic extension follows.
For real input the average of \(P(z)\) and \(\overline{P(\bar z)}\) preserves the prescribed coefficients and does not increase the norm.

For a band through \(H\), the partition based at \(H\) meets \(O(k)\) pieces since each positive piece is within fixed factors of its scale.
On each such piece \(r_j/n=(r_j/T_j)/(n/T_j)\) with \(T_j=H2^{-j}\) and \(r_j=\lfloor T_j\rfloor\).
The denominator stays away from zero and the rescaled product has bounded derivatives through order two, including its value.
The kernel bound at scale \(T_j\) therefore applies uniformly, also for the last nonempty piece.
On the top piece every integer above \(H\) is killed by the band itself.
Reflecting by \(z\mapsto z^{-1}\) costs at most a second copy even for complex data.
For \(D_l\) pull back the symbol to \(n\mapsto\psi(ln)\) and substitute \(z^l\) in the result.
This preserves the derivative bounds in the new scale, uses only \(n\le H/l\), costs at most two extra octaves and preserves the boundary norm.
Expansion of \(K_Z\) now costs \(\prod_{p\le Z}(1+1/p)\ll\log(2Z)\), giving (4).

The last extension at real \(T\) uses only \(\sigma_{\lfloor T\rfloor}\).
The band times \(\lfloor T\rfloor/n\) has the same uniform kernel estimate, including \(1\le T<2\).
Here coefficients above \(T\) are free, even when \(T=H\).
This differs from the exact band in (4), whose integer support must stay inside the available list.

### Columns, the earlier octave and the sieves

Fix \(C\) and take a putative sequence with \(A\to\infty\).
The maximum exists because each finite list gives finitely many distinct octaves.
A column starting at \(i\le T\) has squared norm on \(I_T\) at most \(\sum_{l>T/(2i)}l^{-2}\ll i/T\), also for a subset of its harmonics.
Summation below \(T/D\) gives \(O(A D^{-1/2}\sum_{j\ge0}2^{-j/2})\).
Inverting \(J\) gives weight \(d^{-1}\sum_{l\mid d}\mu_{\rm M}(l)=\mathbf1_{d=1}\) in the composition.
The inverse through \(l\le A^6\) costs \(O_C(L)\) since \(|y_n|\le C\).
In the rest, \(D\le d<2D\) consumes at most \(A\) at indices \(n/d\in I_{n/D}\) whenever any occur.
Using \(\tau(d)\le2\sqrt d\) and \(D=2^j A^6\) gives \(O(A^{-2})\).
Discarding columns through \(T/A^4\) costs \(O(1/A)\).
The remaining \(O(L)\) octaves have squared input norm \(O_C(AL^2)\) by the entry bound, and the dilation weights through \(A^4\) sum to \(O(L)\).
This proves (5).

For the last extension at \(T_0\), every occupied \(i>T_0/2\) through \(T_0\) contributes only its first harmonic there.
An integer at \(T_0/2\) belongs to the earlier list.
On the two relevant octaves the old columns cost \(O(1/A)\) and the other \(s_1\) earlier entries cost \(O_C(L\sqrt{s_1})\) before the \(O(L)\) harmonic sum.
Thus the error on the whole half-line \(n\le T_0\) has norm \(O_C(L^2\sqrt{1+s_1})\), with no separate \(x\) term.

Write \(D=\lceil L^{12}\rceil\), \(b_j=(1+s_1)D^{j+1}\) and use the signed block averages \(P_j\) of [v90](../../claims/Yin_C_G0917_v90.md#interior).
They have supremum at most one and \(L^2\) norm \(b_j^{-1/2}\).
Keeping the mean and doubling the strictly negative spectrum of \(|P_k|\) gives real part \(|P_k|\) and squared norm at most \(2/b_k\).
Exponentiating the negative sum over later blocks preserves nonpositive spectrum by Poisson approximation and the unit Lipschitz bound of \(\exp(-z)\) on the right half-plane.
Hence \(\|T_j-1\|_2\le\sqrt{2/b_{j+1}}/(1-D^{-1/2})\) with a successor, and the last factor is one.
Concavity gives \(t(1-e^{-1})\le1-e^{-t}\) on \([0,1]\), so telescoping bounds \(\|\sum P_j T_j\|_\infty\) by \((1-e^{-1})^{-1}\).

The conjugated undamped test averages integer magnitudes at least one with error \(O_C(L^2/\sqrt D)\).
The difference sees no frequency above the end of its block, hence at most \(2b_j\) main entries.
Its error is \(O_C(L/\sqrt D+L^2/D)\), uniformly, irrespective of the free coefficients.
Each full block thus contributes real part at least \(1/2\) eventually.
The \(L^1\) bound on the extension gives \(r=O_C(1)\) full blocks.
Even for \(r=0\) the occupied count at \(T_0\) is at least a constant times \(A/L\) and at most \(2(1+s_1)D^{r+1}\).
Covering the earlier interval by \(O(L)\) octaves gives (6) with \(A/L^{O_C(1)}\le s\le A\), \(T\ge s\) and \(2T\le H\).

Cancellation in \(K_ZJ\) retains precisely the harmonics with no prime divisor at most \(Z\), including one.
At \(Z=A^6\) all other surviving columns on \(I_U\) start below \(U/Z\).
Thus the replacement by the exact tapered \(e\) costs \(O(\sqrt L\,A^{-2})\) in \(L^2\) across the \(O(L)\) octaves, including reflection.
The lower edge may be below one.
By (4) the real even polynomial has \(L^1\) norm \(O_C(L^2)\), zero mean and absolute coefficient sum \(O(AL)\).

I checked [v89 (6)](../../claims/Yin_C_G0917_v89.md#witnesses) at \(q=2\).
The density bounds the \(X_2\) norm and averaging rotations contracts it.
The random restrictions give multiplier \(t^j\) for \(j\) failed conditions.
Truncating at \(m=\lceil10\log_2(2+\sum|b_n|)\rceil\) loses at most \(2^{-m}\sum|b_n|\le1\) for \(0\le t\le1/2\).
With \(t=(1-\cos\theta)/4\) the second derivative at zero recovers one quarter of the single-failure list.
Summing the cosine coefficient bounds times squared frequencies costs \(O_C(L^2 m^3)=O_C(L^5)\).
For \(r>0\) private witnesses the signed sums are distinct modulo the collection of powers since neither \(n_i\) nor \(2n_i\) vanishes at its own odd prime power.
Only the linear terms of the cosine product pair with this list.
At \(\lambda=r^{-1/2}\) its supremum is at most \((1+\lambda^2)^{r/2}\le e^{1/2}\), which also bounds the coefficient \(\ell^2\) norm by Parseval.
Evenness and the chosen signs give pairing modulus \(\lambda\sum_i|b_{n_i}|\ge\sqrt r\) on the plateau.
Thus \(r\ll_C L^{10}\).

Eventually \(y_0<R<Y<B\), \(10^5 B^2<A^2\) and \(T/B^3\to\infty\).
For \(T/(10^5 B^2)\le n\le3T/2\), the part \(l>A^4\) costs \(O(A^{-3})\) by dyadic summation.
Every remaining nontrivial contribution has \(T/A^6\le n/l\le3T/(2y_0)<T/3\).
In a maximal coprime subfamily the full \(p\)-power of \(n\) fails at its own quotient and divides the others.
Each selected divisor has \(O(L)\) prime factors.
Their union has size \(O_C(L^{11})\) and meets every contributing divisor, also vacuously for an empty family.
Each prime costs \(O(L/p)\) in reciprocal weight.
Including (5) gives \(O_C(A^{-3}+L^{13}/Z)\), below \(L^{-70}\) at \(Z=y_0\) and \(e^{-80X}\) at \(Z=Y\) eventually since \(\log L=o(X)\).
The global bound on the uncut \(\tau\) is \(O_C(\log(2Y))=O_C(X)\) directly from the product.

### The larger norm and the finite group

The wide band has \(O(1+\log B)=O(X^2)\) octaves.
Equation (4) gives \(2\|U\|_1\le M=C_1X^2\log(2L)\) with \(C_1\) sufficiently large depending on \(C\).
A dilation sees \(I_{T/l}\) or the empty set on one octave, so (5) gives \(\|U\|_2\ll_C X\log(2L)\sqrt A\,L^2\ll_C\sqrt A\,L^4\).
The plateau includes \(S_0\) and (7) gives the required \(7/8\).

Pairing with the polynomial of matching phases and interpolating \(L^{4/3}\) halfway between \(L^1\) and \(L^2\) gives
\[
 E(S_0)\ge (7/8)^4s^3/(M^2D_0^2)\ge s^3/K_0,
 \qquad K_0=4M^2D_0^2+2,
\]
since the fourth moment of the phase sum is at most the ordered energy.
Only [v208 through (3)](../../claims/Yin_C_G0147_v208.md#energy) is required.
Sums of multiplicity below \(s/(2K_0)\) lose at most \(s^3/(2K_0)\).
The remaining graph has density at least \(\xi=1/(2K_0)\) and at most \(2K_0s\) edge sums.
For a random right neighborhood of size \(b\), the expected \(b^2\) is at least \(\xi^2s^2\), and the expected count of ordered pairs there with fewer than \(\xi^2s/100\) common neighbors is at most \(\xi^2s^2/100\).
Subtracting 50 times this count gives a neighborhood with \(b\ge\xi s/\sqrt2\) and at most \(b^2/50\) bad pairs.
Pruning vertices with more than \(b/4\) bad partners leaves at least \(b/2\) vertices.
Any two survivors have at least \(b/2\) common good partners in the original neighborhood, hence \(\gg\xi^5s^3\) four-edge walks.
The alternating sum of edge sums gives the endpoint difference and the four sums determine the walk given the first endpoint.
Taking one pair per difference gives \(|A_0-A_0|\ll K_0^9s\).
For a nonempty \(Z\subseteq-A_0\) minimizing \(q=|Z+A_0|/|Z|\), an overlap of size \(t\) in a new translate already covers at least \(qt\) points after adding \(A_0\).
Summing increments gives \(|A_0+A_0|\le|Z+A_0+A_0|\le q^2|Z|\) with \(q\ll K_0^{10}\).
This verifies the exponent 20 without assuming a coefficient gap outside \(S_0\).

By (6) and (8), \(D_0,K_0,K_1\le L^{O_C(1)}\), so \(\ell=\log(2K_1)\ll_C\log L\) and \(\log|A_0|=L-O_C(\log L)\).
Fix \(U\) before choosing a sufficiently large prime \(p_0>8T\).
The transfer by centered representatives preserves frequencies and pair sums.
The finite transform is \(p_0^{-1}U(e^{-2\pi i j/p_0})\), so Riemann sums and the factor two in (8) give \(\|u\|_\infty\le\|u\|_{A(G)}\le M\).
Here \(u\) is the transferred cutoff, distinct from the uncut list \(u_n\).

I checked [San20 v5](../literature/San20/Yin_U001.md#local-regularity) with the following substitutions.

* Haar doubling equals cardinality doubling.
  Proposition 8.1 gives the density lower bound for every probability on the first scale.
  Put \(w=T/(10^6B^3)\).
  The interval system is the single character of width \(w/p_0\).
  At radius \(a\) the quarter interval has \(2\lceil a/4\rceil-1\ge\max(1,a/4)\) points and its differences lie in the half interval.
  By Lemma 2.4 the difference cover is bounded by the ordinary quarter-scale cover, of size \(O(1)\) at relative scales and \(O(B^3)\) for \([0,T]\) at scale one.
  This includes singleton intervals.
  Lemmas 2.4(ii), 3.5 and 3.7(i) give \(d_0=\max(1,\dim\mathcal B^0)\ll\ell^3\log^4(2\ell)\) and initial log cover \(O(\ell^3\log^4(2\ell)+\log B)\).
  Shrinking preserves the density estimate.
* In Proposition 7.1 use \(p_*=\lceil500X\rceil\), \(\delta=\kappa=1/(128M)\), \(M\ge1\).
  The translated error is at most \(1/128\).
  Lemma 4.2 with \(\eta=2\kappa\) gives oscillation at most \(1/64\) for \(v=u*\rho\) on every shift in \(W=\mathcal B'_\kappa\).
  Thus the error against \(v(n)\) is at most \(3/128<1/32\).
  Only the testing probability \(\nu\) in v90 needs support on \(W\).
* The increment of the log cover at scale one is \(O(Md_0\log(2Md_0)+p_*M^3\log^3(2p_*M^2))\).
  Lemma 3.8(i) adds at most \((d_0+O(p_*M^2\log^2(2M)))\log(4/\kappa)\).
  Since \(\ell\ll_C M\) and all logarithms in the increments are \(O_C(\log(2L))\), writing \(F=\log(2L)\) gives
  \[
     \log\mathcal C^\Delta(A_0;W)
     \ll_C \log B+M^4 F^5+XM^3 F^3
     \ll_C X^2+X^8 F^9+X^7 F^6=o(L).
  \]
  Indeed \(X^8=L^{2/5}\).
  Ordinary covering is dominated by difference covering, giving \(|W|\ge\exp(L-o(L))\) with symmetric lifts of size less than \(w\).

### Rounding and the positive interval

The positive gcd \(h\) exists because there is a nonzero lift.
Counting multiples gives \(J_0=\lfloor T/(100h)\rfloor\ge10^6B^3(|W|-1)/200-1\ge\exp(L-o(L))\).
This dominates any fixed powers of \(B,R,L\) multiplied together.
Every shift of \(I^*=[T/(1000B),4T/3]\) by \(W\) stays on the plateau of (7) without wraparound.
The smoothed values are real.
Some support point attains error at most \(1/32\), so \(v(n)\) is within \(1/32+L^{-70}<1/16\) of a unique integer \(\beta(n)\).
A differing shifted integer forces error above \(1/8\), giving exceptional probability at most \(4^{-p_*}\).
Two rounded values at eligible endpoints separated by a shift differ by at most \(2/16+1/64<1\).

The reflected testing law is admissible in v90 (11).
Its density lower bound exceeds \(4^{-p_*}\) because \(\ell\log(2\ell)=o(X)\).
A translate attaining this bound meets \(A_0\subset(T/2,T]\), with center within \(w\) of \(A_0\), hence in \(I'=[T/(500B),6T/5]\).
Every member of \(A_0\) is occupied, so the probability of meeting it exceeds the exception bound and forces a nonzero rounded value.
For two points of \(I'\) congruent modulo \(h\), symmetry and Bézout express their difference as a finite sum of shifts.
Moving towards the target whenever away from it is possible by the sign of the remaining sum.
Any overshoot is bounded by \(w\), less than both margins to \(I^*\).
The rounded values agree along the path.
Every residue occurs in \(I'\), giving a nonzero \(\alpha\) of period \(h\), with \(\|\alpha\|_\infty\ll_C L\) by matching shifted entries, hence \(\|\alpha\|_\infty\le L^3\) eventually.

For \(m\ge T/(300Bh)\) consecutive terms of step \(h\) in \(I'\), translation changes at most \(2w/h\) terms in symmetric difference and preserves the periodic values.
Averaging the exception bound therefore costs at most \(4^{-p_*}+600/(10^6B^2)\) in proportion, even for translated endpoints outside \(I'\).
Multiplying by \(2L^3\) gives \(o(e^{-80X})\), so (7) yields both errors \(L^{-69}\) and \(e^{-79X}\) in v90 (15).
For \(0\le x<h\), \(1\le d\le R\) and \(J_0<j\le2J_0\),
\[
 T/101<T/100<dx+jh\le(2J_0+R)h<T/30
\]
eventually.
At \(d=1\) these progressions are disjoint over \(x\), and each nonzero residue gives at least \(J_0/2\) occupied entries.
A bounded number of octaves covers them, so \(1\le|S_\alpha|\ll A/J_0\) and \(\log|S_\alpha|\le L\).

### Primitive pairing and the last norm

For squarefree \(2\le d\le R\) with primes above \(y_0\) and \(2^{\omega(d)}\le L^4\), use the **uncut** lists in [v90 (17)](../../claims/Yin_C_G0917_v90.md#recovery).
Inverting the intermediate factors gives \(u_n=\sum_{k\in\mathcal K}(D_k\tau)_n/k\) coefficientwise, using only divisors of \(n\), where \(\mathcal K\) allows all powers of primes in \((y_0,Y]\).
Because \(d\in\mathcal K\), division by \(d\) bijects its multiples in this set with the whole set.
Their full contribution is \(d^{-1}D_d u\) before truncation.
On the complement \(B^{-1/\log Y}=e^{-100X}\) and \(p^{1/\log Y}\le\exp(1)\) for \(p\le Y\).
Expanding the log product with summable quadratic remainder gives a reciprocal tail \(O(e^{-100X}(\log Y)^{\exp(1)})\).
The error times \(d\) is \(O_C(d^2 X e^{-100X}(\log Y)^{\exp(1)})=o(1)\).

In each contributing class of \(j\bmod k\), \(k\le B\), the quotients \((dx+jh)/k\) have step \(h\), even for \((h,k)>1\).
They lie in \([T/(101B),T/30]\subset I'\) and each class has at least \(\lfloor J_0/k\rfloor\ge T/(100Bh)-2\ge T/(300Bh)\) terms.
For \(d\nmid k\), replacing \(\tau\) by \(\alpha\) costs at most \(d e^{-79X}\) before weighting since the relative class sizes sum to at most one.
The result is \(k\)-periodic before multiplication by the Ramanujan sum.
Every primitive character along such a class has ratio of order \(d/(d,k)>1\), giving zero mean over the common period.
At most \(dk\) residual terms of size \(dL^3\) remain.
After weighting and summing, the error times \(d\) is \(O(d^2 e^{-79X}\log Y+L^3 d^3 B/J_0)=o(1)\) uniformly.

For the regrouped term take classes modulo \(d\).
The Chinese remainder theorem gives \(c_d(j)=\prod_{p\mid d}(p\mathbf1_{p\mid j}-1)\) with mean modulus \(\prod_{p\mid d}2(1-1/p)\le L^4\).
Thus inside the \(1/d\) factor the first error in (15) costs at most \((1+d/J_0)L^{-65}\), and completing the periodic mean costs \(O(L^3d^2/J_0)\).
For \(d_1=(d,h)\), \(d_2=d/d_1\), squarefreeness gives \((d_2,h)=1\).
The contributing residues are \(j=d_2i\), with \(c_d(d_2i)=\varphi(d_2)c_{d_1}(i)\).
Writing \(i=\sum_{p\mid d_1}(d_1/p)i_p\bmod d_1\) gives independent uniform coordinates and shifts \(i_ph/p\).
Averaging the translations by \(i_ph/p\) with weight \(p\mathbf1_{i_p=0}-1\) gives the operator \(I-P_p\).
Hence
\[
 T_d(x)=\frac{\varphi(d_2)}{d\,d_2}\,Q_d\alpha(x)+o(1/d),
 \qquad Q_d=\prod_{p\mid d_1}(I-P_p),
\]
including \(d_1=1\), \(d_2=1\) and higher prime powers in \(h\).

The order-\(p\) subgroups for primes dividing \(h\) form a direct sum since multiplication by the other primes isolates each component.
For a uniform point of \(S_\alpha\), keep the coset label as well as the coordinates.
Conditional on that label and the other coordinates, the \(p\)-coordinate is uniform on the \(k_p\) points of its fiber.
Factoring the joint probability into successive conditional probabilities and using concavity under mixing gives \(\sum_{p\mid h}\mathbb E\log k_p\le\log|S_\alpha|\).
Thus at most \(L^{11}\) expectations exceed \(L^{-10}\), independently of the earlier prime cover.
For the remaining \(p\mid h\), \(p>y_0\), counting measure gives
\[
 \|P_p\alpha\|_2^2=\langle P_p\alpha,\alpha\rangle
 \le L^6 |S_\alpha|(p^{-1}+L^{-10}/\log2)
 \ll L^{-4}\|\alpha\|_2^2
\]
by bounding the probability of \(k_p\ge2\).
The subgroup averages are commuting orthogonal projections.
In telescoping \(I-Q_d\), each term projects onto the part of \({\rm ran}\,P_p\) in the preceding kernels.
For orders avoiding the excluded primes this gives \(\langle Q_d\alpha,\alpha\rangle\ge(1-O(\omega(d)L^{-4}))\|\alpha\|_2^2\) with \(\omega(d)\le X/\log 2\).
Integrality gives \(\|\alpha\|_1\le\|\alpha\|_2^2\), so some \(x_d\in S_\alpha\) has \(|Q_d\alpha(x_d)|\ge1-o(1)\).
Since \(\varphi(d_2)/d_2\ge1-\omega(d)/y_0\), we have \(|T_d(x_d)|\ge1/(2d)\) uniformly, also for \(h=1\).

Splitting off prime factors at most \(y_0\) from the harmonic sum through \(R\) leaves reciprocal mass \(\gg X/\log y_0\).
The squares and excluded primes cost \(O((1+X)(1+L^{11})/y_0)=o(1)\).
Summing squarefree divisors first bounds the loss from \(2^{\omega(d)}>L^4\) by \((1+X)^2/L^4=o(1)\).
Removing one leaves \(\gg X/\log L\).
All tested frequencies lie on the plateau of \(U_0\), whose positive support lies in \([T/200,T/20]\) and meets a bounded number of octaves.
Equation (4) at \(Z=y_0\) therefore gives \(\|U_0\|_1\ll_C\log(2L)\).

At a circle point \(z=e^{2\pi i t}\), inserting the coefficients yields the phase \(z^{-dx_d}\) times the normalized shifted geometric sums at \(a/d-ht\).
The shift preserves modulus and there is no factor \(h\).
Distinct reduced fractions have circle separation at least \(R^{-2}\), so at most one satisfies \(\|a/d-ht\|<1/(2R^2)\).
Its kernel costs at most one and each of the other \(O(R^2)\) kernels costs \(O(R^2/J_0)\).
Taking absolute values and integrating gives
\[
 X/\log L\ll\sum_{d\in\mathcal D}|T_d(x_d)|
 \le(1+O(R^4/J_0))\|U_0\|_1\ll_C\log(2L),
\]
impossible since \(X/(\log L)^2\to\infty\).
Using the long-band bound \(M\) here would lose this contradiction.

### Converse, endpoint and scope

The full column estimate gives \(\|Je|_{I_T}\|_2\ll A\) for every \(1\le T\le H\).
The weighted analytic prefix then has \(L^2\) norm \(O(A)\) by the same \(4^{-j}\) sum, hence \(L^1\) norm \(O(A)\), proving the converse.
For the zero extension, \(\sum_{l>H/i}l^{-2}\ll i/H\) gives tail norm \(O(A)\) by summing \(A2^{-j/2}\).
Combining with (2) gives the bound depending only on \(C\).
The arguments include \(H=1\), empty contributions and \(A=0\).
Only the proof by contradiction uses large \(A\), and it yields no numerical threshold.

Taking unit entries at powers of two gives octave mass at most one and unbounded total support as \(H\) grows.
The conclusion supplies neither a uniformly bounded common unweighted interpolant nor a global support bound.
The proof uses no orbit assumption or conclusion from v90.
It supplies no decision on the [unrestricted Mahler question](../../tasks/Yin_T_G0002_v1.md#contract) or on any subsequent use of v105.

### Source completeness and prior coverage

I found no unresolved source requirement for these uses.
I checked the following primary passages locally and accept the external estimates at statement and application scope with the indicated internal checks.
I did not audit the complete external proofs.

* [Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one and exponent three gives \(\sum_{p\le Z}1/p=\log\log Z+O(1)\) by partial summation, since the integrated error converges.
  This supplies the leading coefficient one for the tilted product too.
  The ordinary product agrees with [Wil74, p. 353, (1.1) and p. 356, Theorem 1](../literature/Wil74/Yin_U001.md#prime-product) at modulus one.
* [JKS24, arXiv v2, pp. 11–13](../../literature/pdf/JKS24.pdf#page=11), Notation 2.7 and Lemmas 2.8–2.11, give the damping method.
  The phase in Lemma 2.11(1) lacks the factor two of Notation 2.7.
  The local reversed construction proves the spectral assertion in the consistent circle convention.
  [Tao08 v3, pp. 13–16](../../literature/pdf/Tao08--arxiv-v3.pdf#page=13), Lemma 5.1 and the proof of Theorem 5.2, identify the neighborhood and popular sums with counting measure and equal sets.
  The explicit powers above come from the local proof.
* For Sanders I checked arXiv:1610.07092v5, pp. 1, 5–7, 10–12, 15, 22 and 27, and selected internal estimates against [R1516](Yin_R_G1516_v1.md#source-checks-and-limits) and [R1517](Yin_R_G1517_v1.md#finding).
  On pp. 25–27 the nested Fourier increments have relative masses summing to at most one, so their squares sum to at most one.
  There are \(O(1/\delta)\) increments and the pre-dilation dimension times \(O(\log(2/\delta))\) per step in (7.6) fits the quoted cost for \(\kappa=\delta\).
  The large-\(M\) substitution uses no near-integer iteration.
* In Sanders's notation on pp. 31–34, using \(K^{2r_{i+1}}\) in the numerator logarithm defining \(m_i\) bounds (8.5) without a lower growth assumption.
  The logarithmic cost in (8.4) is \(O(s^2 r_{i+1}^3\log^3(2K))\) using \(|A+S_i|/|A|\le K^{2r_i+1}\).
  The costs sum geometrically.
  Iterating \(\log(2L_{i+1})\le\log2+\sqrt{\log(2L_i)}\) bounds the final two logarithms for \(r\asymp\log(2\log(2K))\).
  This gives \(m\asymp sr\log(2K)\) and even \(K^{6(m^2+1)r}\) costs \(O(m^3/s)\) in the logarithm.
  The complement estimate on p. 35 uses \(m_G(lX)\) in the threshold on p. 34 in place of the printed \(m_G((l+1)X)\).
  Lemma 5.4 then applies to \((l-1)X,X\) at ratio at most \(3/2\), and \(\sqrt{3\epsilon}/2<1/(512d)\) for \(\epsilon=2^{-18}/d^2\) gives the needed inclusion in (8.6).
  Averaging after (8.8) uses \(J+1\) scales.
  The translate on pp. 29–30 need not lie in the smaller Bohr set, but the restriction argument on p. 37 uses only \(\mu(S)>0\) and \(\mu_S*\widetilde{\mu_S}\le\mu(S)^{-2}\mu*\widetilde\mu\) for that set.
  Containment in \((2r+2)(A-A)\subseteq4r(A-A)\) gives the required density with loss at most \(K^{8r+1}\).
  These qualifications preserve the exponents in the application.

For attribution I used the recorded checks in R1516–1517 of Pet12 v3, Proposition 2.1, pp. 5–6, with second set \(A_0\), and Theorem 1.2, p. 2, with equal sets for the growth estimates.
I used [R1527](Yin_R_G1527_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#source-completeness-earlier-findings-and-limits) for the identifications of the locally derived Ramanujan and conditional entropy formulas with Tot12b v2, p. 1, (1)–(2) and MT10 v2, p. 1, (2) on each coset.
I did not reopen those three originals.
The references are registered, including the additions mentioned in the earlier findings.

After the independent checks I compared the relevant bindings and estimates in [R1636](Yin_R_G1636_v1.md#finding), [R1637](Yin_R_G1637_v1.md#finding), [R1638](Yin_R_G1638_v1.md#finding), R1544, R1516–1517, [R1526](Yin_R_G1526_v1.md#finding) and R1527.
The current v89 and v25 proof bodies and the v211 working variant reproduce the respective R1637, R1544 and R1527 digests.
The current v208 and San20 unit match the updated inputs of R1517, and v210 matches the full file in R1544.
Removing only the repeated window qualification at v90 line 518 in memory from lines 1–530 reproduces R1638's 30,870-byte digest.
All used v90 passages precede that change.
The separate root, discriminant, divergence and height dependencies of its orbit application play no role here.
No earlier verdict covers the new interpolation or its enlarged losses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v105 statement](../../claims/Yin_C_G0917_v105.md#statement) | All quantifiers of (1)–(2), sufficiency of v90 (1), converse, both tail bounds and limitations. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Complex measures, independent infima, unrestricted coefficients, probability normalization and all norm axioms. |
| [Finding](#finding) | [v105 extensions](../../claims/Yin_C_G0917_v105.md#bands) | Weighted analytic extension (3), real coefficients, exact band, dilation, (4) and free upper frequencies at real endpoints. |
| [Finding](#finding) | [v105 earlier indices](../../claims/Yin_C_G0917_v105.md#indices) | Columns, inversion, (5), maximal octave, full half-line error, damping with the chosen blocks and (6). |
| [Finding](#finding) | [v105 sieves](../../claims/Yin_C_G0917_v105.md#sieves) | Taper, two norms, revised witness and prime counts, all thresholds and uniform estimates (7). |
| [Finding](#finding) | [v105 smoothing](../../claims/Yin_C_G0917_v105.md#larger-band) | Both norms (8), extraction, transfer, interval system, probability supports, dimension, covering losses and cardinality. |
| [Finding](#finding) | [v105 conclusion](../../claims/Yin_C_G0917_v105.md#finish) | Entire imported period and character arguments with the new inputs, final fixed band, contradiction, converse, tail and scope. |
| [Finding](#finding) | [v90 comparison](../../claims/Yin_C_G0917_v90.md#statement) | Original interpolation hypothesis (1) and the octave conclusion of (2) as comparison only. |
| [Finding](#finding) | [v90 cutoffs](../../claims/Yin_C_G0917_v90.md#bands) | Sampled kernels, dilation, column estimates, inversion and (5) with the new coefficient control. |
| [Finding](#finding) | [v90 occupation](../../claims/Yin_C_G0917_v90.md#interior) | One-sided test in (6)–(7) with no separate error list and the new endpoint polynomial. |
| [Finding](#finding) | [v90 cutoffs at primes](../../claims/Yin_C_G0917_v90.md#sieve) | Identity (8), plateau and support, prime selection and (9) with the increased cost. |
| [Finding](#finding) | [v90 controlled shifts](../../claims/Yin_C_G0917_v90.md#smoothing) | Substitution in (10)–(13), prime group, density, intersection, both probabilities and every norm-dependent loss. |
| [Finding](#finding) | [v90 period](../../claims/Yin_C_G0917_v90.md#period) | Symmetric integer lifts, positive intervals, rounding, gcd path, nonzero value, progressions, boundary loss and (14)–(16). |
| [Finding](#finding) | [v90 primitive characters](../../claims/Yin_C_G0917_v90.md#recovery) | All of (17), uncut identity, tail, divisibility classes, uniform errors, period completion and projections. |
| [Finding](#finding) | [v90 short band](../../claims/Yin_C_G0917_v90.md#contradiction) | Entropy, exceptional primes, reciprocal sum, projection lower bound, signs, shifted kernels and contradiction. |
| [Finding](#finding) | [v90 tail](../../claims/Yin_C_G0917_v90.md#tail) | Column calculation in lines 451–452 at the endpoint only. |
| [Finding](#finding) | [v88 definitions](../../claims/Yin_C_G0917_v88.md#notation) | Positive indices, real octaves, inverse weights and extension by zero. |
| [Finding](#finding) | [v88 prime estimates](../../claims/Yin_C_G0917_v88.md#harmonic) | Product at the usual cutoff, with no additional primes. |
| [Finding](#finding) | [v89 convention](../../claims/Yin_C_G0917_v89.md#conventions) | Probability circle, Fourier sign and reflection. |
| [Finding](#finding) | [v89 list norm](../../claims/Yin_C_G0917_v89.md#norm) | Polynomial density, rotation projections and complex test (5) at exponent two. |
| [Finding](#finding) | [v89 private witnesses](../../claims/Yin_C_G0917_v89.md#witnesses) | Full proof of (6) at exponent two with the enlarged first norm and finite absolute coefficient sum. |
| [Finding](#finding) | [v89 sieve identity](../../claims/Yin_C_G0917_v89.md#stability) | Prime product and (7) on the prefix only. |
| [Finding](#finding) | [v25 kernels](../../claims/Yin_C_G0917_v25.md#interpolation) | Second differences after (7) for a continuous symbol with a corner. |
| [Finding](#finding) | [C909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Divisor convention and composition on positive prefixes only. |
| [Finding](#finding) | [C147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Reciprocal prime sum with leading coefficient one in the proof of (3). |
| [Finding](#finding) | [C147 v151](../../claims/Yin_C_G0147_v151.md#prime-towers) | Primitive sum convention only. |
| [Finding](#finding) | [C147 v208](../../claims/Yin_C_G0147_v208.md#energy) | Phase pairing, graph selection, walk count and minimal growth through (3) without the global gap. |
| [Finding](#finding) | [C147 v210 blocks](../../claims/Yin_C_G0147_v210.md#occupancy) | Construction after (12), signs, one-sided spectrum, norm estimates, last and incomplete blocks. |
| [Finding](#finding) | [C147 v210 prime cover](../../claims/Yin_C_G0147_v210.md#sieve) | Full valuations and maximal coprime subfamily only. |
| [Finding](#finding) | [C147 v211 parameters](../../claims/Yin_C_G0147_v211.md#inputs) | Original (2)–(3) for comparison with the changed parameters and different lists. |
| [Finding](#finding) | [C147 v211 sampling](../../claims/Yin_C_G0147_v211.md#energy) | Energy interface and normalized sampling for a fixed polynomial. |
| [Finding](#finding) | [C147 v211 smoothing](../../claims/Yin_C_G0147_v211.md#smoothing) | Difference covering, interval intersection, dimensions and translation estimates with the actual new scales. |
| [Finding](#finding) | [C147 v211 rounding](../../claims/Yin_C_G0147_v211.md#period) | Shift path and averaging argument adapted to positive intervals. |
| [Finding](#finding) | [C147 v211 arithmetic](../../claims/Yin_C_G0147_v211.md#ramanujan) | Geometric inversion, tilted bound and primitive means in (13)–(15) with shifted progressions. |
| [Finding](#finding) | [C147 v211 fibers](../../claims/Yin_C_G0147_v211.md#fibers) | Cosets, conditional entropy, exclusions, commuting projections and representative selection. |
| [Finding](#finding) | [C147 v211 summation](../../claims/Yin_C_G0147_v211.md#summation) | Reciprocal losses and kernel separation (19)–(20) on the new final band. |
| [Finding](#finding) | [C288 v1](../../claims/Yin_C_G0288_v1.md#argument) | Finite conditional entropy calculation (5) only. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, modulus one and exponent three for partial summation. |
| [Finding](#finding) | [Wil74](../literature/Wil74/Yin_U001.md#prime-product) | Product theorem at modulus one, also (1.1) on p. 353. |
| [Finding](#finding) | [San20 normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | V5 p. 1, averaged transform and counting measure on the dual. |
| [Finding](#finding) | [San20 local estimates](../literature/San20/Yin_U001.md#local-regularity) | V5 Propositions 8.1 and 7.1, Lemmas 2.4, 3.5, 3.7(i), 3.8(i), 4.2 and selected internal checks above. |
| [Finding](#finding) | [JKS24](../../literature/pdf/JKS24.pdf#page=11) | V2 pp. 11–13, Notation 2.7 and Lemmas 2.8–2.11 as construction provenance. |
| [Finding](#finding) | [Tao08](../../literature/pdf/Tao08--arxiv-v3.pdf#page=13) | V3 Lemma 5.1 and proof of Theorem 5.2, neighborhood and popular sums as attribution. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Task context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison with the unrestricted question only. |
