---
author: Yin
---

# Independent whole-proof review of the restricted counts and logarithmic house bound in C0917 v133

<a id="finding"></a>
## Finding on the fixed candidate

**I recommend acceptance of the [statement of v133](../../claims/Yin_C_G0917_v133.md#statement) and its full argument at the stated scope.**
I found no remaining mathematical gap or unresolved necessary input.
In particular, (14) supplies positive mass on exactly the set needed for the estimate at lines 312–329.
The first moment on that set proves both transfers in (4) with their respective hypotheses.
The argument for (18) uses the count for the retained list and does not require (3).
This finding makes no Claim assessment or Task decision.

I reached this finding at 2026-12-13T10:34 UTC as a separate Codex reviewer for Sheng Yin, the human record author.
I checked the entire working file Yin_C_G0917_v133.md, lines 1–506, SHA-256 `A61C2838171CDA077970AF4881A77F63C8547BEFA38E96A235744DF0095F9C70`.
I took no part in development or repair and had no proposer discussion.
I received the fixed candidate and checking instructions.
Its introduction names an earlier objection.
I reconstructed the proof and the required mathematical premises and formed my own findings before opening earlier project reviews.
I then compared the earlier objection, the two proof texts and the relevant prior coverage described below.
My verdict rests on the fresh checks below.

### Data, scales and constants

The cutoff retains a nonempty conjugation-invariant list with the same maximum \(g\), including ties at the maximum.
Occurrences at depth exactly \(h\) are omitted.
Only the retained list needs the arc cover.
All divisors in the phases use the original argument at the integer power \(an/d\), including for negative real bases and when \(d\nmid n\).
Reduction of a powered angle modulo \(2\pi\) is legitimate for locating the arcs but need not commute with the subsequent division.

The multiplier bound gives \(G\le g^\delta\), \(L\ge\delta\log(1/g)\), \(\log a=O_\delta(L)\) and \(B=L+\log(2T)\).
Throughout the preliminary range \(T/L\to\infty,\ T\le L^{3/2}\), we have \(N=e^LT\), \(Y<D<X_1<\sqrt X\) eventually and \(\log Y\asymp\log D\asymp\log L\).
The budget on \(\log M\) and (2) are separate assumptions.
For bounded \(\omega(a)\), the prime cost is \(O(Y)+\omega(a)\log D=o(L)\) and \(\mathcal H_a(D)\le A/D\).
For \(h=0\) the omitted mass vanishes.
The suggested cutoff when \(\mu\to0\) gives \(\mu_0e^{2aNh}J(a)\le\sqrt\mu J(a)\), sufficient for bounded \(\omega(a)\) subject to the remaining cover.

In [v123](../../claims/Yin_C_G0917_v123.md#rows), the difference between \(1-b+b\log b\) and \(2b\log(1+y)-y^2\) decreases strictly from positive to negative.
The two derivatives in \(b\) are \(\log b\) and \(2\log(1+y)\), since \(b=y(1+y)\).
I checked opposite signs, respectively positive and negative, at \(y=0.35530405613,0.35530405614\).
For each logarithm of \(t=b,1+y\), I summed the first 40 odd powers \(2z^{2j+1}/(2j+1)\) with \(z=(t-1)/(t+1)\) in rational arithmetic.
The remaining absolute error is at most \(2|z|^{81}/(81(1-z^2))\).
The difference has magnitude above \(10^{-11}\) at both endpoints, with error below \(2\cdot10^{-39}\).
This gives \(b\simeq0.481545028,\ \eta\simeq0.166563277,\ 1-\eta/2\simeq0.91671836\).
All exponent identities use the exact crossing.

### The common step and coefficients in v124

I checked [v124 (1)–(2)](../../claims/Yin_C_G0917_v124.md#statement) with the full set \(I\) of v133.
Dividing each of at most \(m\) circles into \(\lceil e^{4\sigma L}\rceil\) arcs gives a common \(q_0\) bounded by the number of product boxes.
For \(q=Mq_0\), the budget gives \(q\le e^{L/4}\) since \(4m\sigma+\sigma/2<1/4\).
The residuals after subtracting multiples of \(2\pi M\) are bounded by \(2\pi M e^{-4\sigma L}+qB_0/N\le e^{-3\sigma L}\).
Uniqueness of the nearest multiple at the first step yields opposite residuals on conjugate pairs and zero residual on a real label.
For every \(d\mid M\), divisibility of \(an\) by \(d\) survives the shift and the removed phase is integral in turns after division by \(d\).
Also \(qH^2=o(N)\).

The integral in v124 (4) with prefactor \(1/a\) gives the correct denominator \(a(n+qs)\) at integer shifts.
The conjugations make its Taylor coefficients real.
On the disk of radius \(e^{\sigma L}\) the extra exponential cost is \(e^{o(1)}\) since \(qG\le e^{-3L/4}\).
Summing lengths gives \(2M_0(1+\log D)e^{T+o(1)}\).
The Taylor tail through argument \(H^2\) has geometric ratio at most \(e^{-(\sigma-2h_0)L}\), with \((\sigma-2h_0)Lk\ge8T\).
Thus the error is \(O(e^{-3T})\), uniformly in the number of labels.

Among the first \(\lfloor b_0N\rfloor+1\) center tuples, a box of side \(\pi/12\) contains at least \(b_0 N/24^m\) tuples.
Differences from the first index are distinct and the arc error adds at most \(b_0B_0\le\pi/12\).
Deleting differences below \(cN\) for \(c=b_0/(4\cdot24^m)\) and selecting one of the fixed intervals in v124 leaves \(\gg N\) aligned indices in one interval \(\mathcal J\).
The bounds \(2\sigma\le\alpha_i\le1+O_m(1/L)\) follow from the residual and the floor on \(\Lambda_i\).
A maximal depth gives \(2/3\le B_*\le1/\sigma\).
Hence (5) there contains \(\gg k\) integer orders each \(\gg k\) and at most \(k\), even for arbitrarily slow divergence of \(T/L\).

For these orders, taking the maximum of \((n/N)t_i-(\alpha_i-h_0)jL/T\) gives absolute value at most \(\zeta x_0\) by testing a maximizer of \(B_*\) for the lower bound.
Depths \(t_i<\sigma/4\) give values below \(-\sigma x_0/2\), so their mass relative to \(M_j(n)\) per label is at most \(e^{-\sigma x_0T/3}\).
On \(E\) the floor is inactive and the sum \(\mathcal M_j(n)\) differs from the maximum in logarithm by at most \(\log(4M_0/(\sigma g))=O(L)\).
After scaling by \(an j!\), integration by parts for \(d=1\) gives relative endpoint and derivative errors at most \(e^{-2nU_i}\) and \(jq/(n|\lambda_i|)\le j/(nU_i)=O(1/L)\) on \(E\).
For \(d>1\) the cost relative to each leading mass is at most \(d^{-j}\), summable to \(o(1)\).
Off \(E\) the interval lengths bound the total relative error by \(O(na\mu_I e^{-\sigma x_0T/3})=o(1)\).
This verifies v124 (7) for unbounded multiplicities without paying their number in the errors.

The probability weights have \(\bar t'=T\operatorname{Var}_p t\) and \(\sum_i|p_i'|\le T\sqrt{\operatorname{Var}_p t}\).
Integration gives variance integral at most \(1/T\) and variation at most \(\sqrt T\).
On cells of width \(1/N\) including the last one, each pair weight changes by a factor at most \(e^{2G}\), giving the discrete bound.
Between different components, summation by parts on the **whole interval** costs \(O((1+B_0+\sqrt T)/L^{7/8})=o(1)\) per normalized arc pair.
Within a component the actual residual difference equals \(q\Delta_{il}\), since both tend to zero and agree modulo \(2\pi\).
The squared difference of the unit directions raised to \(j\), summed with the within-component pair weights and averaged over starts with denominator \(N\), costs
\(O(j^2/T+j^2L^{7/4}/T^2)=O(T/L^2+L^{-1/4})=o(1)\).
On aligned indices each original phase difference has cosine at least \(1/2\).
The component masses have squared sum at least \(1/m\), and the direction error is negligible by Cauchy–Schwarz.
Keeping nonnegative component squares elsewhere proves the positive mean square.

Since \(|S_j|\le1\), this supplies \(\gg Nk\) successful pairs and thus \(\gg N\) starts each with \(\gg k\) orders.
The log error from \(-j\log H\) is at most \(\zeta x_0T+o(T)\), including \(\log(an)\), \(\log(j!)\) and the mass normalization.
It is below \(j\log H/2\) since \(Lj\ge2x_0T/3,\ x_0\ge c,\ \zeta=h_0/100\).
This gives the required weight \(\rho_1 k^2\) with \(\rho_1>0\) fixed.
Neither an unrestricted divisor estimate nor a bounded-list density theorem enters this input.

### The two restricted averages and their constants

For [v115 (2)](../../claims/Yin_C_G0917_v115.md#mean), orthogonality with an extra unit phase bounds every prescribed difference by the zero-difference moment.
The induction starts at \(s=k\) with defect \(K=k(k+1)/2\).
For \(Z=X^{1/k}\ge(2k)^{20}\) the contribution of each prime to the central binomial coefficient at \(m=\lfloor Z/2\rfloor\) is at most \(2m\), by the floor differences in factorial valuations.
The lower bound \(4^m/(2m+1)\) thus gives at least \(Z/(3\log Z)\) primes through \(Z\), leaving more than \(2k^3\) above \(\sqrt Z\).
Their product exceeds \(X^{k(k-1)/2}\), so every tuple with at least \(k\) distinct entries has a good choice of positions and prime.
Squaring the covering bound costs at most \((1+2k^3(s+k)^k)^2\).
The exceptional class costs \(k^{2(s+k)}X^{2k-2}\), admissible since the inductive exponent starts at \(2k\) and increases.

In the other classes the \(p^{2s-1}\) convexity cost and \(p\) residues give \(p^{2s}\).
Translation by the common residue gives the \(k\) congruences modulo \(p^j\).
There are at most \(p^{k(k-1)/2}\) lifts of their right sides to modulus \(p^k\).
Newton's identities modulo \(p>k\) determine the residues up to permutation, and the Jacobian determinant is a signed Vandermonde times \(k!\), invertible at those distinct residues.
Each ordering therefore lifts uniquely digit by digit.
The representatives cost at most \((2X/p^k)^k\).
The remaining tuples after division by \(p\) have a fixed power-sum difference on an interval of length at most \(\lceil X/p\rceil\), because translating equal-length tuples acts triangularly on their differences.
Together the powers of \(p\) give \(p^{2s+k(k-1)/2-k^2-(2s-K+\Delta_s)}=p^{-\Delta_s}\).
This yields the factor \(1-1/(2k)\) in the defect.
The small range needs only the fixed threshold \((2k)^{20kK}\) in the maximum for the constant.
After \(\lceil 2k\log(1/\xi)\rceil\) increments the defect is at most \(\xi K\le \xi k^2\).
Each increment costs at most \(\exp(O_\xi(k^2\log(2k)))\) in the large range.
With \(\xi=\rho_1/24\) this gives the stated exponential cost and \(k\le s\le C_s k^2\) for a fixed \(C_s\).

In v133 the first convexity step costs \(U_0^{-2s}\) after expansion.
The second uses weights summing to one, so the normalization after expansion is exactly \((U_0 V_0)^{-2s}\).
The constant coefficient cancels.
For fixed \(w\) the sum with \(R_{\mathcal V}\) is nonnegative even at \(w\) outside the support of \(R_{\mathcal U}\).
This permits filling the entire first box with the moment bound.
Only after summing the unit-step progressions and taking absolute values may one enlarge the second box.
Both restricted counts are bounded by the unrestricted prescribed-difference count.
Thus the only cost relative to the unrestricted prefactor is at most \((2r_0)^{4s}\).

For \(\alpha=|a_j(n)|\) in the prescribed window, the \(O(1+V_j\alpha)\) nearest-integer groups each contribute \(O(V_j+\alpha^{-1}\log(2V_j))\) by spacing on each side.
Dividing by \((2V_j+1)^2\), the endpoint powers are bounded by \(H^{-j/2}\) times logarithmic factors since \(V_j=sH^j\) and \(s\ll_{\rho_1}\log H\).
The saving \(H^{-j/3}\) is uniform up to \(j=k\).
Thus the exponent after canceling \(2K\) is \((2\xi-\rho_1/3)k^2=-\rho_1 k^2/4\).
The remaining log costs \(O_{\rho_1}(k^3\log(2k)+k^2\log(2r_0))\) are \(o(k^2\log H)\).
This leaves an exponent of \(-\rho_1 k^2/8\) on \(H\) before taking the \(4s^2\)-th root.

In particular \(\log I_0\le-\rho_1\log H/(32C_s^2k^2)\) when \(I_0>0\).
Eventually \(k\le11T/(\sigma L)\) and \(\log H\ge h_0L/2\).
One can use \(c_2=\rho_1h_0\sigma^2/(64\cdot121 C_s^2)\) in (8).
Taking \(c_*<\sigma\sqrt{h_0/2}/11\) enforces \(k\le\sqrt{\log H}\) in both ranges.
The first range gives \(\mathcal E\le e^{-c_2/c_*^2}\), and the second gives \(\mathcal E\le L^{-c_2/c_*^2}\).
We may impose \(c_2/c_*^2\ge12\) and the fixed quarter tolerance below simultaneously.
The unrestricted preliminary endpoint \(T=L^{3/2}\) alone would not ensure the degree condition.

### The weighted lower bound on actual outputs

Partial summation as in [v123](../../claims/Yin_C_G0917_v123.md#means) gives reciprocal prime mass \(O(1)\) on \((Y,D]\) and \(V+O(\log(2V))\) on \((D,X_1]\).
The total above \(Y\) from prime divisors of any one \(j\le\max(2N,q)\) is at most \(\log j/(Y\log Y)=O(1/\sqrt{\log L})\).
This verifies (9)–(10) and the loss of \(o(N)\) starts before weighting.
There remain \(\gg N\) starts with the same step.
For each one, \(l=n+quv\) is in \([cN,2N]\) and avoids every prime above \(Y\) dividing \(q\).

For a sieving prime, \(q\) is invertible and the number of ordered pairs giving the required product is \(p-1\) for a nonzero product or \(2p-1\) for zero.
Thus \(r_p=p^{-1}-p^{-2}+\mathbf1_{p\mid n}/p\).
The last term sums to \(o(1)\) uniformly in the start.
Both log products in (11) have quadratic error \(O(\sum_{p>Y}p^{-2})=o(1)\).
This gives a main mass comparable to \(W\) and an absolute expansion bounded by a constant times \(W^{-1}\), including \(z=1\) when the exclusions in \(w_0\) still apply.

Distinct prime moduli give independent uniform residues in each coordinate of a uniform residue pair modulo their product.
Each actual marginal has total absolute error \(O(r_0/H)\), hence the pair has this same order of error.
Conditioning on each admissible pair of classes uses (8) with its actual probability, proving (12) without a factor for the number of pairs.
For all subsets through size \(K_0+1\), \(\log R_0=O(L/\log^2 L)=o(\log H)\).
The different subsets have different integer products, so their accumulated endpoint error is \(O(R_0^2/H)=o(L^{-20})\).
This includes the empty subset.

For \(j>K_0\) successes the absolute truncation error is \(\binom{j-1}{K_0}\le\binom j{K_0+1}\), and otherwise it vanishes.
Averaging this identity first over the auxiliary events and then over \(u,v\) bounds the error even with the phase, using the untwisted estimate in (12).
The factorial bound costs at most \(L^{-40\log(20/e)}\), where \(40\log(20/e)>79\), apart from the endpoint error.
The same truncation at the model probabilities proves (13).
For \(z=b\) the ratio of the twisted bound to the mass is \(O(L^{-12}W^{-2}+L^{-20}W^{-1})=o(1)\).
For \(z=1\) the two product bounds are fixed independently of \(T\), so reducing \(c_*\) makes this ratio at most \(1/4\) eventually.

If the fraction of weight at distance at least \(1/6\) is \(f\), the normalized real part is at least \(1/2-3f/2\), hence \(f\ge1/6\).
The Taylor error is eventually below \(1/42\).
For a fixed output and pair, the start must be \(l-quv\).
Thus the multiplicity is at most \(H^2\) even if many products coincide, canceling the averaging denominator.
The distance for the retained sum and the weight now depend only on \(l\).
All contributing triples give \(l\in\mathcal G_q\), proving (14) with that restriction.

### The divisor transfer and the two projections

For the uniform means in v123 (7), the harmonic Euler product has a bounded higher-power contribution because \(e^{1/4}/2<1\) and \(\sum_p p^{-2}<\infty\).
In \(\sum_{p^r\le x} r f(p^r)\log p\), the first powers cost \(O(x)\) and the higher powers cost \(O((1+\log x)^2x^{1/2+1/(4\log 2)})=O(x)\).
Extracting each exact prime power in the sum with \(\log n\), dropping coprimality by positivity and splitting at \(\sqrt x\) gives the ordinary bound with constants uniform in the weights.
For \(t\ge\sqrt X\) all primes of \(\mathcal P\) are included, so the change in the prime exponent is exactly \(\log W\).
The inequality \(w(vj)\le w(j)\) holds also at repeated primes.
Taking \(t=X/v\) for \(v\le\sqrt X\) and counting multiples directly otherwise proves (15).

On \(l\in\mathcal G_q\) with \(w_0(l)>0\), consider a prime \(p\) of a squarefree \(d\mid al,\ d\le D\).
If \(p\le Y\) or \(p\mid a\), it lies in \(M\).
Otherwise it divides \(l\).
For \(p\mid q\) this violates \(\mathcal G_q\), and for \(p\nmid q\) it violates \(w_0(l)>0\) because \(p\in\mathcal P_0\).
Thus \(d\mid M\), including at the upper endpoint \(D\).
This exhausts the small divisors with nonzero Möbius coefficient.
The rows of zero weight contribute nothing.

Integration gives a bound \(2\mu_I e^{2T/d}/d\) at \(l\le2N\).
On the surviving tail \(d>D\) it is at most \(2e\mu_I/d\).
Put \(\ell=\gcd(d,r)\) and \(v=d/\ell\).
Then \(v\mid l,\ (v,a)=1\) even if \(a,l\) share prime powers.
In particular the sum in lines 321–325 is bounded by
\[
 2e\mu_I\sum_{\ell\mid r}\frac1\ell
            \sum_{v>D/\ell}\frac1v\sum_{\substack{l\le X\\v\mid l}}w(l).
\]
Here the enlargement is on a nonnegative majorant with \(d>D\) already imposed.
Up to \(\sqrt X\) the inner two sums cost \(O(XW\min(1,\ell/D))\), covering also \(\ell>D\) and \(v=1\) when allowed.
Above \(\sqrt X\) the cost is \(O(\sqrt X)\).
Relative to \(NW\) the loss is
\[
 O\left(\mu_I\mathcal H_a(D)+\frac{\mu_I J(a)}{\sqrt X W}\right)=o(1)
\]
by (2), \(J(a)\le 1+\log a\), \(W^{-1}=L^{1-z+o(1)}\) and \(\mu_I\le M_0\).
This step permits growing \(\omega(a)\) under the actual hypotheses.

The omitted depths have a separate all-row bound with multiplier \(2\mu_0e^{2aNh}J(a)\) times \(\sum_{v\mid l}1/v\).
By (15) the latter sum has total \(w\)-weighted cost \(O(XW+\sqrt X)\).
Thus (3) suffices for the full list.
For the additional angular comparison the signed log radii of a unit sum to zero.
Their absolute sum is \(2\mu\), giving error at most \(2j\mu\) at frequency \(j\) by \(1-e^{-x}\le x\).
Inverting at \(al\) gives the same majorant with multiplier \(2\mu J(a)\).
This is a transfer of the full-list count when that multiplier tends to zero, with its preceding full-list hypotheses.
The discriminant estimates continue to use reflection.

Add the applicable absolute errors before rounding.
On the rows in (14) the \(w_0\)-weight where the sum exceeds \(1/14\) is at most 14 times its weighted first moment, hence \(o(NW)\).
The function \(|\rho(x)|=\operatorname{dist}(x,\mathbb Z)\) is one-Lipschitz even at a tie.
The remaining distance is at least \(1/7-1/14=1/14\).
The retained mass is still \(\gg NW\) under \(w_0\), hence also under \(w\) on those very rows.
At \(z=1\) this proves the first count.
No comparison of an \(o(N)\) exceptional population with the smaller restricted population is needed.

### All cutoffs and the population of restricted indices

For \(z=b\), the reciprocal masses up to \(D\) and from \(X_1\) to \(X\) are \(O(\log(2V))\) in total.
The primes above \(D\) dividing \(q\) cost \(o(1)\).
This gives both centers in lines 352–360 uniformly down to \(t=1\).
The first exponential weight counts each prime \(p\le t\) with its full multiplicity in \(l\), and the second counts distinct prime divisors in \(\mathcal P\).
Both meet the cap \(e^{s/4}\) at \(p^s\).
After centering, the extra exponents in v123 (7) are \((e^u-1-u)S(t)\) and \((e^{-u}-1+u)S_1\).
Both are at most \(C_1u^2 V\) with \(C_1\) absolute.
This proves (16) for the full positive sums without conditioning on a successful phase.

The specified \(\gamma\) gives \(u\le1/4\) eventually and \(C\gamma/2-C_1\gamma^2>0\).
The loss at \(O(1+V)\) successive grid points remains \(o(NW)\) since \((1+V)e^{-c_C\sqrt V}\to0\).
For an intermediate real \(t\), use monotonicity of \(\Omega(l;t)\) toward the next point.
The deterministic allowance changes by at most \(b\), which together with \(O(\log(2V))\) fits within \((C/2)V^{3/4}\) for each fixed \(C>0\).
This proves all the upper restrictions and \(\omega_{\mathcal P}(l)\ge bV-CV^{3/4}\) outside that exceptional weight.
Division by the resulting maximum \(b^{bV-CV^{3/4}}\) per surviving row gives exponent \(b-1-b\log b=-\eta\) up to \(o(1)\).
This establishes the second count for the same \(c\) and threshold as above.
The assertion is for each fixed \(C>0\), with no estimate claimed uniformly down to \(C=0\).

For the population alone the single positive base with \(g=e^{-L}\) meets every hypothesis at \(a=1,h=0,T=L^{3/2}/\log L\).
Indeed \(T/L\to\infty\) and \(T\sqrt{\log L}/L^{3/2}\to0\).
The scale \(e^LL^{3/2}/\log L\) is continuous and eventually strictly increasing to infinity.
Conversely the restriction at \(X\) gives the indicated majorant for the membership indicator by \(b^{\Omega(l)}B^{-b\log b+o(1)}\).
Its sum is \(O(XB^{b-1-b\log b+o(1)})\).
Thus the required population is available at the selected \(c\) without presupposing it in the lower count.

I also checked the use of [v123's abstract example](../../claims/Yin_C_G0917_v123.md#sharpness).
The two squared contributions have exponents \(y^2-2b\log(1+y)\) and \(b-1-b\log b\), both \(-\eta\), by the harmonic and ordinary means respectively.
The squarefree signs agree, with local factors \(1+y\) at exponents one and two and 2 thereafter.
The indicator supplies \(N\) when \(\omega(n)<bV\), so \(|g_n|\ge1/2\) in either case.
Scaling through length \(4|g_n|\ge2\) covers complete periods of at least half the total length, giving probability at least \(3/10\) for distance at least \(1/5\).
One common scalar works for one prescribed weighting, in particular the indicator of the supplied population.
This comparison concerns arbitrary real data and establishes no polynomial realization.

### The upper count and the actual degree

Start with the reversal of a monic integer polynomial.
If the remaining series at step \(j\) begins \(1+c_j z^j+O(z^{j+1})\), division by \((1-z^j)^{-c_j}\) removes that term and gives the integral Euler exponent \(f_j=-c_j\).
This works in each finite order, including for negative exponents.
Logarithmic differentiation gives \(t_j=\sum_{i\mid j}i f_i\).
At \(j=an\), the inverted difference of ordinary and reflected traces is \(R_{\rm all}(n)\).
Thus \(g_{an}=f_{an}-R_{\rm all}(n)\) in v123 notation, giving precisely \(\rho(-R_{\rm all}(n))\), with the sign inside the rounding and the tie value \(-1/2\).
A prescribed integral prefix alone cannot do this at arbitrary indices.
For \(1+z^l/2+z^{2l}\) with \(l\) beyond that prefix, both roots in \(z^l\) have modulus one.
The exterior difference vanishes while the primitive coefficient at \(l\) is \(-1/2\).

For any real list the same squarefree split as above gives the first identity of [v123 (4)](../../claims/Yin_C_G0917_v123.md#statement).
After dropping the coprimality in an upper bound and using \(n\ge cN\), Cauchy–Schwarz costs \((acN)^{-1}\sqrt{E_a(X)}(\sum jA_j^2)^{1/2}\).
Here \(A_j\) counts the multiples of \(j\) in the restricted set.
I checked the required estimate for that second factor in both ranges.

* For \(j\le\sqrt X\), the total count at \(X\) allows \(y^{\Omega(j)+\Omega(l)}B^{-b\log y+o(1)}\) on the multiple \(jl\).
  The ordinary mean in \(l\) costs \(B^{y-1}\) relative to \(X/j\).
  The harmonic mean in \(j\) after squaring costs \(B^{y^2}\).
  The exponent \(y^2+2y-2-2b\log y\) equals \(-\eta\) by the crossing relation.
* For \(j>\sqrt X\), set \(x=X/j,\ u=\sqrt b,\ v=y/u,\ T'=\log(2x)\).
  The constraints at \(X,x\) supply \(u^{\Omega(j)}v^{\Omega(j;x)}\) and \(y^{\Omega(l)}\) since \(l\le x\).
  This gives v123 (8), including \(x=1\).
  In a bin \(T_0\le T'<2T_0\) the local cutoff can decrease to \(e^{T_0}/2\) in the upper bound since \(v<1\).
  The \(O(1+T_0)\) dyadic intervals give harmonic cost \(O(B^{b-1}T_0^{1+y^2-b})\) using prime weights \(y^2\) below that cutoff and \(b\) above it.
  This includes \(T_0=\log2\) and the last partial bin.
  The combined powers are \(b-1-2b\log u=-\eta\) on \(B\) and \(1+y^2-b+2(y-1-b\log v)=0\) on \(T_0\).
  Summing \(O(1+V)\) bins costs \(B^{o(1)}\).

Hence \(\sum jA_j^2\ll X^2 B^{-\eta+o(1)}\), with the fixed \(C\) allowance absorbed by \(e^{O_C(V^{3/4})}\).
Since \(|\rho(g_j)|\le|g_j|\), the full count under (3) implies
\[
 N B^{-\eta-o(1)}\ll a^{-1}\sqrt{E_a(X)} B^{-\eta/2+o(1)}.
\]
This proves (5) with \(a^2\), without distinctness or a bound on \(\omega(a)\).

For [v123 (9)–(10)](../../claims/Yin_C_G0917_v123.md#products), distinctness for each \(i=a/\ell\) gives a full orbit of size \(d\) with monic integer minimum and total log measure \(i\mu\).
The house of the \(i\)-th power is \((e^g)^i\), strictly increasing in the positive integer \(i\), so distinct powers here have disjoint orbits.
All absolute discriminants and mixed resultants used are at least one.
For \(\rho_0=e^{-1/R}\) and a product \(z\) of one reflected value and the conjugate of another,
\[
 |1-\rho_0 z|^2-\rho_0|1-z|^2=(1-\rho_0)(1-\rho_0|z|^2)\ge0.
\]
The remaining folded distance dominates the normalized original distance by the disk identity on the same side and equality on opposite sides.
The absolutely convergent log series gives the real Gram matrix since reflection commutes with powers and the lists are conjugation invariant.
The \(d\) diagonal terms cost at most \(d\log(1/(1-\rho_0))\).
For a single list the other \(d(d-1)\) terms give the log discriminant with negative sign and normalization \(2(d-1)i\mu\).
Between lists the \(d^2\) terms give the negative log resultant and \((i+j)d\mu\).
Each compared pair costs \(1/(2R)\) from smoothing.

Grouping by Möbius sign before applying upper bounds costs a factor two in squared norm and leaves only same-sign mixed terms, counted twice.
The cutoff costs \(e\) since \(\rho_0^k\ge e^{-1}\) through \(X\).
At \(R=\max(Ad,X)\) the inverse-radius terms inside v123 (10) total at most \(A^2d^2/(2R)\le Ad/2\).
The diagonal logarithms cost at most \(Ad\log(2R)\) and the measure terms at most \(2Ad\,a\mu J(a)\) since \(\sum_i i=aJ(a)\).
Thus (17) holds even with variable \(A\), using \(aN=T/g\).

For (6), bounded \(\omega(a)\) and \(a\mu=O(\log(2d))\) reduce the upper bound to \(O(d(\log(2d)+B))\).
An infinite subsequence with \(N\ge d\) would force \(N^2 B^{-\eta-o(1)}\ll NB\), impossible since \(B=\log(2N)\) and \(N\to\infty\).
Hence \(N<d\) eventually and \(d\to\infty\).
When \(g>d^{-1/3}\), \(g\sqrt d>d^{1/6}\) suffices.
Otherwise \((\delta/3)\log d\le L\le B\le\log(2d)\) eventually.
Now \(T=L^{3/2+o(1)}\) within the second range gives \(g^2d\ge(\log d)^{2-\eta-o(1)}\), proving (6) also at the split point.

For real exterior roots take \(a=1,h=0\), two zero-radius arcs and \(T=L^{3/2}/\log L\).
The original minimum is separable, the standing measure bound suffices and the number of occurrences need not be fixed.
The additional lower bound on \(\mu/g\) would imply \(\mu\ge(\log d)^{1-\eta/2-\gamma-o(1)}\), divergent for the stated strict inequality.
At bounded degree each coefficient is bounded by the corresponding binomial coefficient times \(e^\mu\), leaving only finitely many integer polynomials at bounded measure.

For the \(\Delta_1\) assertion I checked [C0147 v119 (3)](../../claims/Yin_C_G0147_v119.md#polygon) at its own scope of distinct complex roots.
In the Poisson minorant the terms through \(j=n\) cancel, leaving nonnegative \(f_n\) supported through \(d-2\), with \(1-f_0=O_d(\rho^{d-1})\) at zero.
Integration and positive Poisson extension preserve the boundary inequality.
Subtracting the ordered diagonal uses \(\sum_i|w_i|^{2n}\le d\).
Equality for the regular polygon fixes the constant at \(-d\log d\) by the product of the derivative moduli of \(z^d-1\).
For \(q'=d-n\ge2\) the last \(\lceil q'/2\rceil\) triangular weights carry a fraction at least \((q')^2/(8d^2)\), increased by the tilt.
On \(\rho=e^{-t/n},\ 1\le t\le2\), they have \(j-n\ge q'/3\), giving another factor \(\gg q'/d\) and integration mass \(1/(2n)\).
This gives the cubic weight in (3).
At \(a=1,\ X\le d/4\) the weight is at least \(27/64\) and \(X\le d-2\) eventually.
Thus \(E_1(X)\ll\Delta_1\) with an absolute constant, without an all-power hypothesis.

### The shallow remainder without (3)

Replacing the reflected contributions of the omitted labels by the original ones preserves reality and gives \(\widetilde s_{\lambda j}=s_{\lambda j}+B_{\lambda,j}\).
The ordinary trace minus this modified list contains exactly the differences on \(I\).
The same integer Euler exponents now identify its rounding with \(\theta^I\).
The lower count on \(I\) and v123 (4) for arbitrary real lists give (5) for \(\widetilde E_a\).
Only the original reflected energy will be bounded by v123 (5).

For each \(\lambda=a/\ell\), normalize the product of ordered original distances by the two radial factors per pair.
Its logarithm is \(\log|\operatorname{disc}P_{[\lambda]}|-2(d-1)\lambda\mu\).
Each same-side pair contributes a disk ratio of modulus at most one multiplying \(|1-w_i\bar w_l|\), and a mixed pair needs no ratio.
For fixed other points the product of the latter moduli is the modulus of a polynomial in the varying point, up to a constant and conjugation of individual factors.
Maximizing successively on the boundary and squaring the Vandermonde bound gives at most \(d^d\) for the ordered product.
Retaining only the ratios of distinct omitted exterior labels therefore gives
\(\sum_{i\ne l}\mathcal G_{il}\le\Delta_\lambda\).
The powered roots are distinct, and reflection is injective on the exterior.
An interior label with the same folded value introduces neither a singularity nor an extra factor of two.

Since \(v_i\le ah\to0\), the numerator in \(1-e^{-2\mathcal G_{il}}\) is \(\gg v_iv_l\).
The denominator is at most \((v_i+v_l)^2+x_{il}^2\) by expanding its square.
Using \(1-e^{-2\mathcal G_{il}}\le2\mathcal G_{il}\) bounds the off-diagonal part of (19) by a constant times \((4a^2h^2+Y_1^{-2})\Delta_\lambda\).
The diagonal costs at most \(\lambda^2 h\mu_0\).
This also covers coinciding arguments at distinct depths and the empty omitted list.

For \(F(t)=\chi(t/Y_1)e^{tb'}\), the support gives \(|tb'|\le4Y_1ah\).
The second derivative has integral of its absolute value \(O(Y_1^{-1}e^{4Y_1ah}(1+Y_1ah)^2)\).
Integrating twice over unit increments bounds the sum of absolute second differences by the same order.
Thus multiplication by \((1-e^{\mathrm i x})^2\), together with the trivial estimate at small circular distance, gives the stated kernel bound, including \(x=0\).

Write the summand as \(j|B_{\lambda,j}/j|^2\) and bound \(j\) by \(Y_1\) before extending the integral expression to all integers, using the integral itself at zero.
Nonnegativity of the cutoff permits this majorization.
In the expanded square the real exponents add, giving \(|t+t'|\le2ah\), while the phases subtract.
The area \(4v_i v_l\) and the kernel give a bound by a constant times
\[
 Y_1^2 e^{4Y_1ah}(1+Y_1ah)^2
 \sum_{i,l}\frac{v_i v_l}{1+Y_1^2x_{il}^2}.
\]
Applying (19) gives lines 493–495 with the fourth power as stated.
Finally
\[
 \widetilde E_a(Y_1)\le 2E_a(Y_1)
       +2A\sum_\lambda\sum_{1\le j\le Y_1}\frac{|B_{\lambda,j}|^2}{j}.
\]
The bound \(\Delta_\lambda\le d\log d+2da\mu\) and bounded \(A\) prove (18).

If \(aNh=O(1)\), the outside factor is bounded and the diagonal term is \(O(aN\mu_0)\), negligible relative to \(a^2N^2B^{-\eta-o(1)}\) since \(\mu_0\le M_0\).
The argument from (17) then applies under the other assumptions in line 436, even with substantial omitted mass.
For \(a=1\) and the specified \(\alpha>1/2\), \(N=d^{\alpha+o(1)}\).
Under \(Nh\le\kappa\log N\) the exponential costs at most \(N^{8\kappa}\), the fourth power is \(N^{o(1)}\) and the diagonal term is \(O(N\log N)\).
For fixed \(8\kappa<\min(1,2-1/\alpha)\) the resulting exponent \(8\kappa+\max(1,1/\alpha)\) is strictly below two, contradicting (18).
There is no endpoint conclusion from this comparison.

The arc cover is used both in constructing the common step and in the mean square.
The actual frequency scale in the closing limitation is \(aN=T/g\).
For variable \(a\), a comparison with \(N^2\) alone would miss the multiplier in (5).
Even one exterior root need not give a contradiction from these estimates when \(d\) is much larger than \((aN)^2\).
The result settles neither alternative of the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Earlier evidence and source completeness

After the independent assessment I compared [R1722](Yin_R_G1722_v1.md#finding) with the [failed v125 argument](../../claims/Yin_C_G0917_v125.md#tails) and the fixed v133 text.
The first 494 lines of v125 match the SHA-256 recorded there.
In its example \(L=p,\ T=p^{3/2}/\log p,\ a=1\), the center \(2\pi/p\) forces \(p\mid q_0\) while \(Y<p<D\) and \(p\nmid M\).
The rows \(l=p^2 t\) for primes \(t\asymp N/p^2\) in the indicated interval have \(w_0(l)=1\) but \(p\mid l\).
With \(\lfloor1/(2g)\rfloor\) copies of each conjugate, \(g=e^{-p}\), the phases at divisors \(p,t,pt\) are all one.
The missing divisor \(p\) costs \(\gg e^{T/p}/T\) and the two other omitted terms together have the same net sign.
Their number is \(\gg N/(p^2\log N)\), enough to contradict the old unrestricted estimate.
Every such row lies outside \(\mathcal G_q\).
The restriction in lines 204–217, 289–295, 312–329 and 339–340 closes the failed implication and preserves the required mass.
The old objection remains valid for v125.

I compared the matching parts of [R1704](Yin_R_G1704_v1.md#finding), [R1721](Yin_R_G1721_v1.md#finding), [R1720](Yin_R_G1720_v1.md#finding) and [R1372](Yin_R_G1372_v1.md#finding).
The v115 and v124 proof bodies through lines 172 and 306 match their respective reviewed hashes.
I checked the current v123 argument including the express population qualification at lines 287–288.
The [v126 comparison in R1723](Yin_R_G1723_v1.md#finding) concerns a family lacking the required arc cover.
I use no later application to justify any premise.
In particular the [v125 decision](../../claims/Yin_C_G0917_v125.md#decision-failed-unrestricted-divisor-moment) points to the replacement for separate review and supplies no support for its proof.

I found adequate source identification and applicability at the uses checked.
I checked the following passages and accept the established inputs at statement scope.

* [Ked07, Spring 2007, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus and residue one, \(A=3\) and source \(\epsilon=1\), gives the prime upper bound and the dyadic supply used in the comparison.
  Partial summation integrates the error against \(dt/t^2\) at bounded cost and gives \(\sum_{p\le t}1/p=\log\log(3t)+O(1)\) down to \(t=1\).
* [Den09, §1, pp. 1–2 and the one-variable convention](../literature/Den09/Yin_U001.md#mahler-measure) give the Haar probability normalization.
  For the monic minimum the root sum is the total natural logarithm in the contract, including zero contribution from circle roots, with no division by \(d\).
* [Shapiro, Theorem 6.30, p. 53](../../literature/pdf/Sha23.pdf#page=53) applies on the closed Taylor disk for the entire integral, and [Corollary 7.52, p. 88](../../literature/pdf/Sha23.pdf#page=88) applies separately to the disk polynomials, with constants immediate.
  The boundary determinant is the unit-modulus case of [Smy08 (33), p. 336](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation).
* [Hungerford, III.2.26, p. 132](../../literature/pdf/Hun74.pdf#page=158) applies to distinct prime moduli in both variables.
  [Milne, Proposition 4.5, pp. 59–60](../../literature/pdf/Mil22.pdf#page=69) applies to the separable minimum and its distinct powered orbits.
  [Theorem 5.36, p. 100](../../literature/pdf/Mil22.pdf#page=110) over \(\mathbb Z\) gives integrality of symmetric coefficients and the polynomial invariants.

I also checked the method attributions separately.
[EPF26, slide 8](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) gives the simultaneous approximation scale in turns before multiplication by \(M\).
[MV25, Lemma 24.4 and Theorem 24.5, pp. 45–46](../../literature/pdf/MV25.pdf#page=53) give the distinct-residue bound and a comparable mean estimate with \(r=s/k\).
[KMS22 v4, Lemma 2.5, pp. 6–7](https://arxiv.org/pdf/2001.03380v4#page=6) treats product phases with rational approximants.
The proof here uses the direct moment and coefficient estimates.
[Ford, Spring 2023, Lemma 1.4, p. 12](https://ford126.web.illinois.edu/sieve2023.pdf#page=12) gives the truncation identity at the realized count.
[BMT21 v4, p. 2](https://arxiv.org/pdf/1906.12203v4#page=2), [equation (2.1)](https://arxiv.org/pdf/1906.12203v4#page=7) and [equations (2.9)–(2.11)](https://arxiv.org/pdf/1906.12203v4#page=9) identify the crossing and the local divisor-count method with different weights and a prescribed total count.
No external population result or uniformity in variable parameters is imported from those comparisons.
I did not re-audit the external proofs in full, assess priority or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v133 data](../../claims/Yin_C_G0917_v133.md#data) | The two lists, powers, arc cover, modulus budget, growth, (1)–(3) and sample cutoff. |
| [Finding](#finding) | [v133 statement](../../claims/Yin_C_G0917_v133.md#statement) | Both ranges of (4), fixed constants and uniformity, (5)–(6), real exteriors and the measure obstruction. |
| [Finding](#finding) | [v133 residues](../../claims/Yin_C_G0917_v133.md#residues) | Both moment inequalities, complete boxes, geometric factors, losses and simultaneous choices for (7)–(8). |
| [Finding](#finding) | [v133 weights](../../claims/Yin_C_G0917_v133.md#weights) | Prime ranges and weights, (9)–(10), excluded starts, common outputs and every small squarefree divisor. |
| [Finding](#finding) | [v133 sieve](../../claims/Yin_C_G0917_v133.md#sieve) | Local residues, summable errors, both expansions, retained mass, multiplicity and restriction in (11)–(14). |
| [Finding](#finding) | [v133 tails](../../claims/Yin_C_G0917_v133.md#tails) | (15), restricted first moment through tail isolation, omitted depths, angular transfer, combined threshold and first count. |
| [Finding](#finding) | [v133 tilt](../../claims/Yin_C_G0917_v133.md#tilt) | Both estimates in (16), all real cutoffs, exceptional weight, restricted count and both population bounds. |
| [Finding](#finding) | [v133 degree](../../claims/Yin_C_G0917_v133.md#degree) | Polynomial identification, energy (5), (17), actual degree in (6), deficit and finite-prefix limitation. |
| [Finding](#finding) | [v133 shallow](../../claims/Yin_C_G0917_v133.md#shallow) | Modified real list, powered pair losses, kernel, (18)–(19), both growth consequences and closing limitations. |
| [Finding](#finding) | [v124 data](../../claims/Yin_C_G0917_v124.md#data) | Conventions on the retained list, size of M, angle lifts, exact and truncated sums. |
| [Finding](#finding) | [v124 statement](../../claims/Yin_C_G0917_v124.md#statement) | Common step and both conclusions of (2) in the joint limit. |
| [Finding](#finding) | [v124 shifts](../../claims/Yin_C_G0917_v124.md#shifts) | Simultaneous approximation, invariance, integral and Taylor remainder. |
| [Finding](#finding) | [v124 interval](../../claims/Yin_C_G0917_v124.md#interval) | Aligned starts and common orders, including the cutoff and extremal mass. |
| [Finding](#finding) | [v124 normalization](../../claims/Yin_C_G0917_v124.md#normalization) | Leading coefficients, endpoints, small depths and uniform total errors. |
| [Finding](#finding) | [v124 variation](../../claims/Yin_C_G0917_v124.md#variation) | Derivative and variance bounds, including the final discrete cell. |
| [Finding](#finding) | [v124 components](../../claims/Yin_C_G0917_v124.md#components) | Between-component oscillation, within-component directions and lower mean square. |
| [Finding](#finding) | [v124 orders](../../claims/Yin_C_G0917_v124.md#orders) | Successful pairs, real coefficient window, total order weight and further degree condition. |
| [Finding](#finding) | [v115 statement](../../claims/Yin_C_G0917_v115.md#statement) | Coefficient and degree requirements and method comparison. |
| [Finding](#finding) | [v115 mean](../../claims/Yin_C_G0917_v115.md#mean) | Prescribed differences, cover, induction and selected moment in (2). |
| [Finding](#finding) | [v115 lifting](../../claims/Yin_C_G0917_v115.md#lifting) | Residue count, translation and uniform constants, including the small range. |
| [Finding](#finding) | [v115 shifts](../../claims/Yin_C_G0917_v115.md#shifts) | Two averages, nonnegative first enlargement, unit-step sums and saving for qualifying orders. |
| [Finding](#finding) | [v123 rows](../../claims/Yin_C_G0917_v123.md#rows) | Exact crossing, all local restrictions, multiplicities and source comparison. |
| [Finding](#finding) | [v123 powers](../../claims/Yin_C_G0917_v123.md#powers) | Real transform, reflected traces, actual Euler identity, ties and rational control. |
| [Finding](#finding) | [v123 statement](../../claims/Yin_C_G0917_v123.md#statement) | Both parts of (4), reduction (6), threshold count and polynomial assumptions for (5). |
| [Finding](#finding) | [v123 means](../../claims/Yin_C_G0917_v123.md#means) | Prime sums and both cutoff-uniform multiplicative estimates (7). |
| [Finding](#finding) | [v123 divisors](../../claims/Yin_C_G0917_v123.md#divisors) | Both divisor ranges, endpoints, harmonic bins and the exponent in the upper count. |
| [Finding](#finding) | [v123 products](../../claims/Yin_C_G0917_v123.md#products) | Powered orbits, signed Gram estimate (9)–(10), total upper bound and low-frequency alternative. |
| [Finding](#finding) | [v123 sharpness](../../claims/Yin_C_G0917_v123.md#sharpness) | Population needed for the real-list example, energy, signs and scaling for one weighting. |
| [Finding](#finding) | [v114 rounding](../../claims/Yin_C_G0917_v114.md#rounding) | Single rounding at the full index and actual tie convention. |
| [Finding](#finding) | [v120 arithmetic](../../claims/Yin_C_G0917_v120.md#arithmetic) | Change from reflection to angles for unit traces only. |
| [Finding](#finding) | [v120 multiples](../../claims/Yin_C_G0917_v120.md#multiples) | Original phases at integer powers in (2), without the bounded-list tail. |
| [Finding](#finding) | [v120 consequences](../../claims/Yin_C_G0917_v120.md#consequences) | Uncorrected forward divisor relation (3) compared with the direct inverse. |
| [Finding](#finding) | [v119 orders](../../claims/Yin_C_G0917_v119.md#orders) | Earlier maximum and order selection for comparison only. |
| [Finding](#finding) | [v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | Full conjugate list, reversal and reflection conventions. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Integral ordinary trace relation before the specialized operators. |
| [Finding](#finding) | [v22 euler](../../claims/Yin_C_G0917_v22.md#euler) | Successive integral binomial removal at every order. |
| [Finding](#finding) | [v32 energy](../../claims/Yin_C_G0917_v32.md#energy) | Folded distances and radial smoothing for each powered list. |
| [Finding](#finding) | [C0904 v176 integrality](../../claims/Yin_C_G0904_v176.md#integrality) | Constant-one binomial recursion only, applied to the reversal. |
| [Finding](#finding) | [C0909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected and angular projections and the inverse divisor operators. |
| [Finding](#finding) | [C0147 v119 polygon](../../claims/Yin_C_G0147_v119.md#polygon) | Distinct-root minorant proof of (3) and the quarter-degree consequence. |
| [Finding](#finding) | [C0231 v1 powered order index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Full-degree criterion for the indicated powers only. |
| [Finding](#finding) | [C0345 v401 collision](../../claims/Yin_C_G0345_v401.md#collision) | Disk product bound and same-side losses only, with no pairing assumption. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus-one Theorem 4, prime estimates and comparison interval. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total monic logarithmic measure with multiplicity. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Vandermonde estimate at boundary points in (33) only. |
| [Finding](#finding) | [v125 tails](../../claims/Yin_C_G0917_v125.md#tails) | Earlier unrestricted first moment for comparison with the changed summation set only. |
| [Finding](#finding) | [R1722](Yin_R_G1722_v1.md#finding) | Counterexample and condition for closing the earlier objection, checked after the fresh review. |
