---
author: Yin
---

# Independent review of the reciprocal rational family and cut estimates in C0855 v15

<a id="finding"></a>
## Whole-proof finding

**I recommend a proved assessment of the [full statement](../../claims/Yin_C_G0855_v15.md#statement), including (23)–(25), the disk and trace conclusions and all three separate divergences in (33).**
I found no mathematical gap or unresolved necessary premise at this scope.
This finding makes no adoption or Task decision.

At 2026-12-13T14:16 UTC I reached this finding for Yin, the human record author, as a separate Codex reviewer outside proof development and repair.
I received the fixed input and checking scope without proposer discussion, defense or a prior verdict on it.
I checked the argument and the mathematical inputs at their uses and formed my findings before consulting the earlier project reviews compared below.
The input is the working file `mathematics/claims/Yin_C_G0855_v15.md`, lines 1–516, 35,063 bytes, SHA-256 `486710F30AEB8C0CE97C591301FCDE44739A0F03A3C21D095ACD9FDB3C090833`.
The supplied integration base `8196dd7cdcf9fcaafd216f5902d4206947414ea6` identifies the checkout separately from these candidate bytes.

### Realizing the prefix and avoiding forced equalities

Fix all the stage data, including the prescribed \(J\).
The right side of (26) at \(s=0\) specifies half the logarithm of \((1+\xi_0z^J)/V\) through \(J\) as a germ, even when \(1+\xi_0 z^J\) has zeros in the disk.
Exponentiating the truncated logarithm gives a zero-free entire function of constant term one, with a positive minimum modulus on the closed unit disk.
A Taylor section of order at least \(J\) with smaller uniform error therefore has the required nonvanishing and logarithmic coefficients.
Choose \(d_0=2q+1\) so that both \(q-1>J\) and \(d_0-\deg O>J\).

For real \(O\) the quotient \(z^{d_0}O(1/z)/O(z)\) has \(d_0-\deg O\) zeros at zero and the remaining zeros at the reciprocal conjugates of the roots of \(O\).
It is a finite Blaschke product up to phase.
Each zero \(\alpha\) contributes \((1-|\alpha|^2)/|z-\alpha|^2\) of mean one to the argument derivative in radians.
There are exactly \(d_0\) simple preimages of \(-1\), exhausting the degree of the reciprocal completion.
The endpoint coefficients are one and the reflected term starts after \(J\).
This use of the phase calculation of C0921 v1 works in odd degree.
Reciprocity forces \(-1\), and simplicity and conjugate pairing exclude \(+1\).

After removing \(1+z\), each nonreal pair gives the factor \(z(z+z^{-1}-x)\) with \(-2<x<2\).
The perturbation of the trace polynomial by \(ux+v\) first affects the completion at degree at least \(q-1\).
Small real perturbations keep a root in each of \(q\) disjoint sign-changing intervals, exhausting the degree with simple roots.
Varying the constant moves an individual root, and adding a small multiple of \(x-x_1\) fixes \(x_1\) while moving \(x_2\ne x_1\).
In either case the movable root varies over an interval by simplicity.
For different trace roots, fixing one angle allows only finitely many values of the other angle at which the powers could agree.
Within a pair the relevant nontrivial exponents are differences or sums of the tested exponents, including \(2a\) at the same power.
Equality with an image of \(-1\) also gives a finite set.
These finitely many closed conditions have empty interior, so they can be avoided simultaneously.
Only the labeled \(-1,-1\) comparison at equal parity must then be omitted for distinct powers.

The first \(J\) Taylor coefficients specified by exponentiating (26) vary continuously from the perturbed completion, and their reflected positions are disjoint.
For small \(s\) the simple roots persist, with reciprocal conjugation fixing each nearby root by uniqueness in its neighborhood.
The odd block still contains \(-1\), and the finitely many nonzero comparison distances have a common positive lower bound.
This constructs a block of fixed degree before \(s=\varepsilon^2/n\) is chosen.

### Simultaneous comparisons and the degree

With \(Q=\binom H2\), \(0<\tau\le1/(4Q)\) suffices for the asserted probability density.
Every positive support frequency contains just one auxiliary prime.
If \(aj,bj\) are both supported for \(a<b\), the auxiliary prime dividing \(aj\) divides \(j\) and the two frequencies must be the two members of that same block.
Their coefficients are opposite, even when several blocks have the same frequency ratio.
The circle log distance has mean zero and Fourier coefficients \(-1/(2|j|)\) for \(j\ne0\), by the square-summable radial limit.
Pairing the two signs gives \(-\sum_{j>0}\widehat w(aj)\widehat w(bj)/j\), with nonnegative terms and contribution \(\tau^2/(4r_{a,b})\) at \(j=r_{a,b}\).
The density has finite Fourier support.

Evenness gives four equal expectations per ordered pair of distinct sample indices.
All second moments for such pairs are bounded by integrability of the squared circle logarithm against bounded densities.
There are \(O_H(m_1^3)\) intersecting pairs of pairs and all disjoint covariances vanish.
The other comparisons cost \(O_H(m_1)\) in expected absolute log by the nonzero multipliers \(a\pm b\) or \(2a\).
Thus the variance divided by \(m_1^4\) and the expected remaining cost divided by \(m_1^2\) tend to zero.
The ordered sum for the discriminant already counts each unordered pair twice.
Thus (27) holds simultaneously on one draw of the whole block with probability tending to one, with \(c_H>0\) and some finite \(C_H\ge1\).

The interval \([4Lm_0,16Lm_0]\) has endpoint ratio four and hence contains two consecutive powers of two.
They cannot both fail the residue test since their difference is a power of two and \(L\) is an odd prime.
Since \((L,H!)=1\), the prescribed class of \(m_1\) occurs for every sufficiently large \(L\).
Writing \(b_0=(d_0+1)/2\), I get
\[
 Lm_1-b_0\le 2Lm_0-b_0\le N\le15Lm_0-b_0,\qquad
 N\equiv1\bmod H!,\qquad (N,L)=1 .
\]
Thus \(N,L>J\) eventually and each is coprime to every tested power.
Substitution gives \(n=2^{k-1}-1,\ d=2^k\asymp Lm_1\).
The seed now depends only on deterministic data.
Both new factors preserve the prefix, and the interval for \(\phi\) exists since only finitely many angles modulo one are excluded.

Powering permutes the grid over a powered parameter.
Equal size \(L\) gives absolute binomial resultant \(|u-v|^L\) and absolute discriminant \(L^L\) for each unit parameter.
Thus the last block contributes at least \(c_H Lm_1^2\) in the mixed logarithm and at least
\[
 Lm_1(2\log L-C_Hm_1)\ge(2-2C_H\lambda)Lm_1\log L>Lm_1\log L
\]
in the log discriminant.
For the size \(N\) polygons the parameter separations give respectively a lower bound \(-O_H(N)\) and the value \(2N\log N+O_H(N)\).
For unequal sizes the \(L\)-th powers of the \(N\) roots over \(u\) exhaust the \(N\) roots over \(u^L\), giving \(|u^L-v^N|\).
Conditioning on \(\phi\) leaves a bounded density for each multiplied sample angle, since multiplication averages the density over the fibers.
The seed comparisons against binomials use a deterministic unit point and either such a density or that of the powered \(\phi\).
The expected total negative part is \(O_{H,d_0}(m_1+1)\), including both orientations and doubled discriminant terms.
The chance of exceeding \(Lm_1\) tends to zero.
This event bound and (27) suffice together without independence between comparisons.

After the indicated omission the seed costs are bounded.
The mixed lower bound in (28) follows, and the discriminant coefficient relative to \(n\log n\) is at least
\[
 \frac{2N+Lm_1}{d_0+2N+2Lm_1}-o(1)\ge 3/4-o(1)
\]
since \(m_1\asymp\log L\) and \(\log N,\log L\sim\log n\).
The high probability bounds in particular exclude all unintended coincidences.
This step uses the frequency and polygon calculations of C0910 v5–v6 and C0917 v118.
Their comparisons concern unsplit polygons, so the diagonal terms created by splitting still have to be charged.

### Splitting and rational realization

The leading scales in \(A(e^s z)A(e^{-s}z)\) cancel, and reversal interchanges the scaled factors up to those scales.
On the circle \(A(e^{-s}z)=e^{-ns}z^n\overline{A(e^s z)}\).
The strict negative sign of the centered \(P^0\) follows since \(A\) has only circle roots and \(z+z^{-1}\le2<2\cosh\varepsilon\).
The logarithmic coefficients of the scaled blocks add with multiplier \(2\cosh(js)\), giving exactly the desired prefix after multiplying by \(V\).
For \(0<s<\varepsilon\) there are \(n+1\) roots on either side of the circle, all simple, and the sole largest is \(e^\varepsilon\).
Their total positive log radius is \(\varepsilon+ns=\varepsilon+\varepsilon^2\).

Expanding the squared distance gives (29).
The discriminants of the two scaled copies have opposite scaling exponents \(\pm as n(n-1)\).
The cross resultant has \(n\) diagonal factors \(2\sinh(as)\), and its ordered off-diagonal factors dominate the absolute discriminant on the circle.
Squaring this cross resultant gives (30), with leading coefficient at least \(4(3/4)-2=1\) since \(\log(2\sinh(as))=-\log n+O_{\varepsilon,H}(1)\).
For two distinct powers the four factors \(e^{(x+y)/2}\) multiply to one for each pair of labels.
Every nonomitted pair therefore contributes at least the fourth power of its unsplit distance.
An omitted coincidence contributes at least \(s^4\) in the product because \(2|\sinh((x-y)/2)|\ge|x-y|\ge s\).
For \((a,b)=(1,3)\) the four absolute differences of log radii are \(2s,2s,4s,4s\), giving exactly \(16\sinh^2(s)\sinh^2(2s)\).
The loss is at most \(4\log(1/s)=O_\varepsilon(\log n)\).
All real-pair separations needed for each discriminant or mixed comparison are bounded below at fixed \(\varepsilon,H\) since \(Hs\to0\).
Their total negative log cost is \(O_{\varepsilon,H}(n+1)\).
Thus the discriminant logarithms are positive and the normalized mixed logarithms grow at least as a positive multiple of \(m_1\) minus a bounded term.

At this fixed degree take disjoint root disks of radii less than \(n^{-4}\), decreasing them for the strict depth inequalities and separation from the circle.
On their boundaries sufficiently small coefficient perturbations are smaller in modulus than \(P^0\), so Rouché preserves one root in each.
Conjugation keeps the distinguished root real and positive.
The centered sign has a strict margin by compactness, the measure has margin \(\varepsilon^2\) on both sides, and the finitely many powered comparisons are continuous.
The paired rounding errors are at most \(1/\ell\) and the central error at most \(2/\ell\).
The position \(J<d/4\) is free and the prescribed open interval excludes every integer.
Hence every sufficiently large prime works after the degree and \(R(d)\) are fixed, and the denominator is exactly \(\ell\).

In \(\mathbb Z_{(2)}\) every interior pair contributes zero modulo four at one, as does the center.
The polynomial \(\ell^dP(1+z/\ell)\) has constant \(\ell^dP(1)\equiv2\bmod4\), is monic, and gains \(\ell^{d-j}\) at coefficient \(j<d\) of \(P(1+z)\), enough for integrality.
Modulo two it is \(1+(1+z)^d=z^d\), so monic Eisenstein at two proves irreducibility.
For every \(j\ge1\), Galois transitivity on the separable roots carries each power fiber bijectively to every other.
The largest modulus gives a singleton fiber, so all \(d\) images are distinct conjugates and the field inclusion is equality.
This checks the argument at C0855 v14 lines 80–82 directly with multiple exterior roots.
It requires no simultaneous openness for infinitely many powers.
The centered symbol after multiplication by \(\ell\) has integral Laurent coefficients, and symmetry gives the strict trace positivity including both endpoints.

### A uniform measure on each cut

The \(N_0-4=4n\) shallow centers are equidistributed in the limit at fixed stage data.
Every powered polygon is a full grid, whose average for a continuous circle function converges uniformly in the initial phase by the Riemann sum estimate.
The fixed seed has vanishing proportion.
The radial displacements and the effect of the allowed root errors under the finitely many powers tend uniformly to zero on a common compact annulus.
This verifies the weak limit also when the prime, phases and perturbation vary with the degree.

For \(S\) the discriminant product in the candidate exceeds one by (24), and the root formula gives \(m(S)=(a+b)\mu\).
Here is the arithmetic scope of DC5.
Two segments entering the same nearest neighbor with lengths \(r\ge t\) have angle with cosine at most \(t/(2r)\) by the distance lower bound \(r\) between their other endpoints.
There are at most six incoming segments, hence undirected degree at most seven.
An edge meets at most twelve others, so thirteen matchings suffice, with each undirected edge charged at most twice.
In one matching \(E\) of distances below one, disjoint divided differences divide the Vandermonde determinant by the corresponding product up to sign.
An ordinary row at \(u\) costs at most \(\sqrt{N_0}\max(1,|u|)^{N_0-1}\) in Euclidean norm.
A difference row costs at most \(N_0^{3/2}\max(1,|u|,|v|)^{N_0-1}\) by the geometric sum.
Bounding determinant volume by the product of row norms gives
\[
 1\le|\operatorname{disc}S|^{1/2}
 \le \prod_{E}|u-v|\,N_0^{N_0/2+|E|}\exp(2(N_0-1)m(S)).
\]
Since \(|E|\le N_0/2\), the two factors thirteen and two give exactly the safe constants 26 and 52 in (31).
The first inequality is the only arithmetic requirement in this argument.

For each shallow center \(z_j\), \(r_j=\min(1,\delta_j)/(8N_0)\) is strictly smaller than its distance to any other root.
Any missing positive radius through \(r_j\) would give a disjoint circle with total index one.
Radius zero occurs by inclusion.
The distance map on the compact intersection is thus onto the closed interval.
Lifting atomic approximations to its uniform probability and passing to a weakly convergent subsequence gives the required lift, without any path assumption.
The reverse triangle inequality bounds its positive log potential at every point by the centered interval average
\[
 \frac{2}{r_j}\int_0^{r_j/2}\log(1/t)\,dt=\log(2/r_j)+1,
\]
since centering maximizes the integral of the symmetric decreasing kernel.
In particular the lifts have no atoms.
For two different centers the relative distance loss is at most \(1/(4N_0)\), so the energy increase is at most \(1/(2N_0)\).

The full ordered center energy omitting the diagonal is \(-\log|\operatorname{disc} S|\le0\).
There are at most \(8N_0\) deleted terms, each bounded below by the negative logarithm of the common upper distance bound.
The remaining sum is therefore bounded above by \(O_{\varepsilon,H}(N_0)\).
The self energies cost at most \((N_0-4)(\log(16N_0)+1)\) plus (31).
After division by \((N_0-4)^2\) and inclusion of the displacement error this proves (32).
The supports approach the unit circle uniformly, which gives the log moment bound and preserves the weak limit independently of \(K\) and of the lifts.

For large degree \(3\varepsilon/4<g<2\varepsilon\), and \(e^{bg}-e^{ag}\ge g\).
The shallow moduli tend to one, and \(b\ge2\).
The disk used for \(\nu_1\) is isolated and lies in the annulus
\[
 e^{\varepsilon/2}\le |z|\le R_1=e^{2H\varepsilon}+\varepsilon/16
\]
since \(e^{3\varepsilon/2}-e^{\varepsilon/2}\ge\varepsilon\).
The same radius argument applies through \(\varepsilon/16\).
One common upper bound for both self energies there is \(B_1=1+\log(32/\varepsilon)+\log R_1\).
On this fixed annulus the potential of \(\nu_0\) tends uniformly to \(-\log|z|\) by separation, a finite net and the circle mean identity.
Writing \(l_i=\int\log|z|\,d\nu_i\), the two mutual energies are \(-l_1+o(1)\) and \((-l_1+l_0)/2+o(1)\).
Here \(l_0=o(1)\) and \(l_1\ge\varepsilon/2\), so both are eventually at most \(-\varepsilon/8\).

For \(t=\varepsilon/(16B_1)<1/2\), the mutual coefficient \(2t(1-t)\) is at least \(t\).
The quadratic cost is \(t^2B_1=t\varepsilon/16\).
Allowing \(t\varepsilon/32\) for the upper error from \(\nu_0\) gives (25) with \(c=t\varepsilon/32=\varepsilon^2/(512B_1)\).
All thresholds can be imposed before choosing the prime, taking a maximum over the finite power list.
Only the threshold needs the other stage data.

### Exterior domains, the disk and the trace

The parity condition is realizable, for example by joining the roots in pairs by polygonal paths avoiding zero.
An avoiding loop has equal indices at the two ends of each path.
The expected logarithm of the absolute Vandermonde for \(k\) independent samples is \(-k(k-1)I(\nu)/2\), so the capacity convention gives \(\log\operatorname{cap}K\ge-I(\nu)\).
Filling preserves each maximal Vandermonde product by moving one coordinate at a time from a bounded complementary domain to its boundary in the original compact set by maximum modulus.
This works for arbitrarily many holes.
A single-valued square root on the unbounded complement excludes simple zeros and poles there and forces even winding of the radicand along every loop there.
The signs of the simple orders agree modulo two, and the pole of \(\sqrt S\) at infinity is allowed.
Thus (25) applies on the filling.
Only the ordinary capacity conclusion transfers back by this equality.

For the v9 disk condition, each power has \(d/2\) roots outside and \(d/2\) inside.
The disk is connected and disjoint from every allowed loop, so all \(d\) interior indices are the index at zero.
Replacing the correction \(-d\operatorname{ind}_\gamma 0\) by their sum changes the parity test by \(2d\operatorname{ind}_\gamma 0\).
The filling contains all labels, hence every competitor has log capacity at least \(c\), and so does the infimum.

Reciprocal pairing at every power gives a symmetric Laurent polynomial after centering.
The recurrence \(D_0=2,\ D_1=x,\ D_{j+1}=xD_j-D_{j-1}\) represents \(z^j+z^{-j}\) at \(x=J_1(z)\).
The resulting \(R_a\) has degree \(d/2\) and avoids \([-2,2]\) because there are no circle roots.
Away from \(\pm1\) the trace map is locally invertible, so (24) gives simple, disjoint trace lists.
For the filled trace cut \(E\), \(J_1^{-1}(E)\) is compact away from zero since \(|J_1|\to\infty\) at both ends.
Pulling back the branch and multiplying by \(z^{d/2}\) gives the radical of \(S\) on the punctured complement.
For the quotient the powers of \(z\) cancel, with the same parity condition.
Loops meeting zero can be moved off it in a small disk disjoint from the cut and all roots.

The weighted kernel is invariant under simultaneous inversion.
The set \(J_1^{-1}(E)\) is invariant under \(j(z)=1/z\), so the symmetrized probability stays on this set.
The positive potential bounds at fixed degree and compact supports away from zero give absolute log integrability for the mixed product with \(j_*\nu\), and inversion gives it for the second self product.
For the mass-zero difference the constant in the Gaussian representation of v7 cancels, each Gaussian has nonnegative quadratic form by its monomial expansion, and the absolute logarithm dominates the truncations.
Hence \(W(\nu')=W(\nu)-I(\nu-j_*\nu)/4\le-c\).
The inversion-invariant average has zero log moment.
Expanding the trace difference gives the two kernels at \(w\) and \(1/w\) plus \(\log|z|\) in the reciprocal-distance logarithm.
Both integrals are finite and equal after averaging.
Thus \(I((J_1)_*\nu')=2I(\nu')\le-2c\), giving the asserted \(2c\) on the original trace cut after filling invariance.

### Linked differences and the full reflected list

One can take arbitrarily large common multiples for \(J_i\), then strictly increasing degrees meeting every stage threshold and finally the primes.
The range for growing \(p\) is nonempty for any fixed positive \(M_0\), for example by taking the largest prime at most \(\varepsilon^{-1/2}\) eventually.
In every sequence under consideration \(\mu/\varepsilon\to1\).
Since \(p\le M_0/\mu\) and \(H\ge4/\varepsilon^2\), eventually \(3\le p\le H\) and \(p\mid J\).
With \(L_\mu=\log(1/\mu)\),
\[
 2pN_*\le(4L_\mu+2M_0)/\mu=o(J).
\]
Thus \(2N_*<J/p\) and \(2N_*\le\lceil c_0d/p\rceil\) eventually for each fixed \(c_0>0\).

Cancel common cyclotomic factors only for expressing \(A_1/A_2\).
Divisor inversion gives finite integral \(c_j\) and the constant term fixes the sign, including the empty quotient.
Keep all factors in the actual difference.
Since \(F_1=P\), formal logarithmic differentiation gives zero power sums below \(J\) and sum \(-J\xi\) at \(J\).
This includes the first \(h\) sums.
Hence \(F_p\) starts after its constant with \(p\xi z^{J/p}\).
The correction in \(U/V_1\) has binomial exponents \(pc_j-(D_pc)_j\).
A first occupied \(j<J/p\) gives coefficient \(-pc_j\), and otherwise the first discrepancy is \(p(\xi-c_{J/p})\) at \(J/p\).
All possible substituted terms at that first index use earlier indices.
Multiplication by \(V_1\) preserves the first discrepancy, giving modulus at least \(p/3\) for every choice, even with common factors.

At positive frequency \(j\) a linear factor \(1-\gamma z\) contributes \(-(\gamma^\flat)^j/(2j)\) to the Fourier coefficients of its log modulus, where \(\gamma^\flat=\gamma/\max(1,|\gamma|)^2\).
This follows by the power series, the square-summable boundary limit and reflection for exterior bases.
On the prefix through \(2N_*\) both raw power sums vanish, so subtracting the exterior correction gives exactly \(x=K_pJ_{\rm div}c-r\) with the signs at lines 443–446.
Only exterior \(\beta\) enter \(r\).
This differs from the one-exterior-root formula of C0917 v118.

In fact \(n^{-2}=o(\varepsilon^2)\) and \(g/\mu=1+O(\varepsilon)\).
At \(j=N_*\), \(pj\mu\in[2L_\mu,2L_\mu+M_0]\), hence \(pjg=2L_\mu+O(1)\).
The \(e^g\) contribution is \(\gg 1/(\mu L_\mu)\) since \(jg=pjg/p\) and \(e^{jg}=o(e^{pjg})\).
The remaining exterior depths \(u\) sum to at most \(\varepsilon^2+n^{-2}\), so even the largest has \(pju=O(\varepsilon\log(1/\varepsilon))=o(1)\).
The absolute difference for a single power \(k\) is \(2\sinh(ku)\), and dividing the two such bounds by \(pj\) costs \(O(u)\).
All shallow terms together therefore cost \(O(\varepsilon^2)\) regardless of angles.
Conjugation makes the sum real, giving \(r_{N_*}\to+\infty\).

### The two transfers through twice the crossing index

Choose \(M_0<\widetilde M<(\log2)/8\).
For C0917 v110 the list consists of the occurrences \((\beta^p,+1/p),(\beta,-1/p)\) for every exterior \(\beta\), with no auxiliary list.
Conjugation preserves it and each negative occurrence has the required positive image.
With \(b=p,\ \mathcal Q=\{p\},\ A_0=1\) the prime budget is exact.
Total depth before weighting or cancellation is \((p+1)\mu\le\widetilde M\) eventually, including at the upper endpoint \(p\mu=M_0\).
The integer list is \(c\) through \(2N\) for \(1\le N\le N_*\).
For both implications the constants depend only on the fixed cost and these budgets.
For \(p\ge b_0\) and \(\log p\ge2A\) the trimmed range through \(2N(1-A/\log p)\) contains \(N\) even if \(N=1\).

Write \(w=J_{\rm div}c-K_pJ_{\rm div}c\).
Its harmonics are precisely \(l\) divisible by \(p\), so through \(2N\) all sources \(i\) satisfy \(i\le2N/p<N\).
Each unit column has squared norm at most \(\sum_{l\ge p}l^{-2}\le1/(p-1)\).
A symmetric polynomial density and Parseval give a single real even interpolant of cost at most \(\sqrt{2/(p-1)}\sum_{i<N}|c_i|\).
On \(I_T=(T/2,T]\cap\mathbb N\) a column needs \(i\le T/p\) and its squared norm is at most \(4i/T\) by summing over \(l>T/(2i)\).
Grouping sources by successive halvings of \(T/p\) bounds the octave norm by \(2p^{-1/2}/(1-2^{-1/2})\) times the largest earlier octave mass.
For each separate weighted prefix, squared weights cost at most \(\sum_{k\ge0}4^{-k}=4/3\) over successive halves.
Taking polynomial densities proves the stated local bound, with zero cost for an empty earlier range.
This verifies v111 (8) directly on \(c\), with no integrality assumption on \(P\).

Suppose first \(W_{2N_*}(x)\le C_0\) along a subsequence.
Take the constants for v110 (3) at \(C_0+1\).
At the first integer \(N\) with octave mass above \(K\), each earlier real octave \(I_T\) lies in \(I_{\lfloor T\rfloor}\).
Thus \(W_{2N}(w)=O(K/\sqrt p)=o(1)\).
Restriction and the triangle inequality give \(W_{2N}(J_{\rm div}c-r)\le C_0+1\), excluding that crossing by (3).
At \(N_*\), retained divisors in \([2^j,2^{j+1})\) use sources in \(I_{N_*/2^j}\), so the coefficient of \(K_pJ_{\rm div}c\) has modulus at most \(\sum_{j\ge0}2^{-j}K=2K\).
The test at \(m=N_*\) gives \(|x_{N_*}|\le C_0\), contradicting the growth of \(r_{N_*}\).
Monotonicity transfers the divergence to the larger horizon independently of the correction degrees.

For the other contradiction let \(D=U-V_1\) and assume \(m(D)/p\le C_0\).
At the first total mass crossing of \(B_*\), or \(N_*\) if none, the mass strictly before \(N\) is at most \(B_*\).
Integrality gives at most \(B_*+1\) occupied sources through \(N\), whatever the last coefficient.
Since \(N<J/p\), only \(i,pi\) from these sources can contribute to the integral Euler prefix, so \(1+t_N\le3+2B_*\).
The actual measure sum is \((p+1)\mu\) since all substituted torsion terms have measure zero.
Removing the initial monomial and using Jensen gives \(0\le Z_D=m(D)-\log|[z^{\operatorname{ord}_0D}]D|\le m(D)\) by the first coefficient bound for \(p\ge3\).
These are the hypotheses of the complex version of v24 (1), including zero occupied indices.
With \(h_s=h_s(U,V_1)\) this gives \(h_{1/N}/p\ll C_0+(1+\widetilde M)(3+2B_*)^2/p\) as at lines 488–491.

I checked in v24 that the weighted count away from zero charges \(Z_D\) only once across the selected centers, and common zero orders cost at most the measure sum.
For the doubled disk the spherical length bound \(L(r)^2\le8\pi^2 r S'(r)\) and \(S(r)\le n+kL(r)\) with distinct interior preimages on the larger disk give the additive constant \(8\pi^2 k^2/\log2\) by integrating \(S'/(S-n)^2\) when the inner area exceeds \(n\).
The terminal gap requires agreement only through \(N\).
At an occupied position \(j\le N\) scaling retains at least \(e^{-1}\) of its discrepancy.
The first coefficient estimate of C0917 v5 bounds the next absolute exponent by \(e^{1+M}(1+4h+4W_{\rm prev}\log2)\), where \(M\) is the measure sum in v24, \(h=h_{1/N}\) and \(W_{\rm prev}\) is the sum of the earlier absolute exponents.
Consequently the logarithm of the accumulated absolute size costs \(O((1+t_N)(1+M)+\log(2+h))\).
Absorbing the term proportional to \((1+t_N)\log(2+h)\) leaves the quadratic cost in \(1+t_N\) independently of the size of the crossing coefficient.

For \(s'=1/N\) the radial log ratio times \(-2/p\) is real even with integral norm \(2(2h_{s'}-m_{s'}(U)-m_{s'}(V_1))/p\le4h_{s'}/p\) by the constant terms.
Undoing the damping multiplies frequency \(j\) by \(e^{s'j}\).
In v26 (4) the correction to subtract for depth \(u>0\) integrates over \([-u,-u+2\min(s',u)]\), including \(u=s'\).
The upper endpoint is at most \(s'\), with total length over all labels at most \(2\widetilde M\).
Nonpositive parameters use Poisson probabilities, allowing a point mass at zero parameter.
For \(0\le v\le s'\) a fixed even smooth cutoff equal to one on \([-2,2]\) times \(e^{vN|t|}\) has uniformly bounded derivative variation.
Two differences bound its sampled kernel by \(O(\min(N,1/(N\|\theta\|^2)))\), hence uniformly in integral norm.
Translation and conjugate pairing supply real even symmetry.
This proves the claimed single interpolant through \(2N\) for the actual rational pair at cost \(O((h_{s'}+\widetilde M)/p)\).

For each fixed \(B_*\) the term depending on it divided by \(p\) is eventually at most one.
Choose the resulting common \(C_1\) first, then \(B_*>K\) for v110 (2) at \(C_1+1\), then take \(p\) large for this fixed choice.
The earlier mass gives cost \(O(B_*/\sqrt p)\) for \(w\), so a single measure interpolates \(x+w=J_{\rm div}c-r\) at the required cost.
This excludes a crossing even at \(N_*\).
Now \(N=N_*\), the retained divisor sum has modulus at most \(B_*\), and \(|x_{N_*}|\le C_1\), again impossible.
All costs are eventually finite and nonnegative for each correction.
Along a bounded subsequence for any one infimum, choose corrections with cost at most that infimum plus one.
Each contradiction therefore applies separately.

### Prior findings, source completeness and scope

I compared the phase and polygon steps with [R1178](Yin_R_G1178_v1.md#finding), [R1237](Yin_R_G1237_v1.md#finding), [R1241](Yin_R_G1241_v1.md#finding) and [R1707](Yin_R_G1707_v1.md#finding).
The proof of C0917 v118 through line 349 matches the digest in R1707.
Its rational seed with circle roots and its single-exterior discrepancy would not justify the new root signature, parity exception or aggregate shallow contribution.
The field argument agrees with [R1779](Yin_R_G1779_v1.md#finding), and the elementary Laurent recurrence with [R1582](Yin_R_G1582_v1.md#finding).
The proof uses neither the measure bounds for the integral examples of C0855 v14 nor the specialization theorem of C0917 v58.

For separation and capacity I compared [R1086 v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole), [v4](Yin_R_G1086_v4.md#exterior-salem-cut-whole), [R1530](Yin_R_G1530_v1.md#finding) and [R1540](Yin_R_G1540_v1.md#finding).
I checked the underlying arguments on the current texts, including the use of (24) in place of the integer discriminant and the lift from a compact set in place of a graph path.
Neither a Salem discrepancy estimate nor an upper bound on the number of complementary domains is needed.
C0855 v10 and [R1775](Yin_R_G1775_v1.md#finding) supply the weighted convention and the radial comparison only.
Their two-expansion arithmetic argument for integral inputs is not applied.

I compared the coordinates, radial and harmonic calculations with [R1383](Yin_R_G1383_v1.md#finding), [R1543](Yin_R_G1543_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding) and [R1693](Yin_R_G1693_v1.md#finding).
The proof bodies of C0917 v24 and v26 through lines 246 and 612 match the digests in R1543 and R1545 respectively.
For v111 I checked (8) itself and the earlier-mass qualification in R1693.
A bounded number of occupied indices alone would not control the omitted columns.
The first crossing of a total mass bound in v15 supplies exactly the needed estimate.

For both finite implications of v110 I rely on [R1692](Yin_R_G1692_v1.md#finding) together with the additional check in R1693 of the clarified lines 196–197.
The current proof through line 211 matches that latter digest.
I followed both uses through the underlying arguments with empty additional list.
In the single-measure proof the fixed-rank bounds in v95 precede smoothing and the choice of approximation degree.
The local proof in v106 requires the shallow bound, the column estimate and the forward implication of v105 (2).
The corrected density agrees through \(m-d_m\) because multiplication by the conjugate Fejér polynomial lowers frequencies by at most \(d_m\).
Taking \(m=\min(2t,N_B)\) and multiplying by \(m/t\le2\) restores each weighted prefix through \(N_B-d_{N_B}\).

In both translations the initial occupied position \(N\) has nonzero coefficient.
With \(D_0=N/\log b\) the translated horizon is \(o(N)\) and its ratio to \(D_0\) tends to infinity along the supposed failures.
At the original cutoff \(Nu_j\ge(\log b)/2\) the Blaschke denominator has at most \(2\widetilde M D_0\) zeros and the meromorphic witness has total pole mass at most \(\widetilde M\).
The contour estimate uses the unweighted depth atoms of the retained labels, while the residues count them with signs and multiplicity.
For the single prime the product sum in v110 (4) is \((1-1/p)^{-2}\).
The angular exclusion applies at \(L=v_-N/R\) for \(1\le R=o(D_0)\), and at \(L=v_-\log b\) for \(R=D_0,\ v_->1\).
For \(v_+<1\) the allowed replacement cutoff between \(v_+\) and one excludes those poles.
This matches v40 (4), with one mass bound independent of the fixed multiple and the starting index allowed to depend on it.
I retain the underlying independent coverage of [R1544](Yin_R_G1544_v1.md#finding), [R1562](Yin_R_G1562_v1.md#finding), [R1648](Yin_R_G1648_v1.md#finding), [R1689](Yin_R_G1689_v1.md#finding) and [R1690](Yin_R_G1690_v1.md#finding) at those interfaces.
I did not re-audit every transitive proof.

I found adequate source identification and accept the established inputs at the recorded statement, normalization and application scopes.
I used the source records below and the cited reviews' primary passage inspections.
For transitivity I used Hungerford V.1.6, V.3.8 and the proof of V.3.11 at the [scope checked in R1779](Yin_R_G1779_v1.md#source-completeness-and-scope).
For capacity and the mass-zero sign I used Dim19 §3, pp. 12–13, Saf10 Theorem 1.9 and FMT24 Remark 3 following Corollary 5 at the [scope recorded in R1540](Yin_R_G1540_v1.md#source-completeness-and-limits).
For the three-value input I used Ahl35 §21 (B₁), p. 181, and §26, pp. 188–189, as checked in R1543.
I found no outstanding substantive attribution issue here.
I did not re-audit the original external proofs, determine priority or perform proof-assistant verification.

The degree can additionally exceed \(i\varepsilon_i^{-2}\log(1/\varepsilon_i)\), so \(E_2(P_i)\ge g_i^2\) gives the claimed divergent ratio.
This is compatible with the necessary growth for integral inputs in v10.
No fixed fraction of the degree is guaranteed for the prefix.
The leading coefficient of \(\ell P\) is \(\ell\) and its coefficient at \(J\) is prime to \(\ell\), proving primitivity and the total log cost \(\log\ell+\mu\).
Thus the rational family gives neither alternative of the [common contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).
Finally (33) keeps all frequencies.
The projected test of C0917 v136 and v138 imposes zero on multiples of \(p\) and uses a restricted integer list.
The conditional hypotheses checked in [R1732](Yin_R_G1732_v1.md#finding) and [R1734](Yin_R_G1734_v1.md#finding) are distinct.
In particular the proof imposes no condition \(p\nmid N_*\), and the bound on \(x\) used in the contradiction concerns the full prefix.
The coexistence asked about at line 516 remains undecided by this proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Family](../../claims/Yin_C_G0855_v15.md#statement) | All quantifiers, normalizations, (23)–(24), simultaneous existence, prime order and sequence consequences. |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_G0855_v15.md#cut-statement) | All compact sets, both energies in (25), constant dependence and the exterior qualification. |
| [Finding](#finding) | [Odd block](../../claims/Yin_C_G0855_v15.md#seed) | Full proof of (26), parity, two real parameters, degree, stability and uniform separations. |
| [Finding](#finding) | [Polygons](../../claims/Yin_C_G0855_v15.md#polygons) | Density, moments, (27), both degree choices, congruences, independence and prefix. |
| [Finding](#finding) | [Margins](../../claims/Yin_C_G0855_v15.md#separation) | All terms of (28), the omitted pair, common event and coefficient three quarters. |
| [Finding](#finding) | [Radial splitting](../../claims/Yin_C_G0855_v15.md#split) | Sign, measure, prefix, (29)–(30), four distances, example, missing pair and normalization by degree. |
| [Finding](#finding) | [Prime mesh](../../claims/Yin_C_G0855_v15.md#mesh) | Simultaneous perturbation, radii, strict inequalities, least denominator, Eisenstein and every power field. |
| [Finding](#finding) | [Shallow centers](../../claims/Yin_C_G0855_v15.md#bulk) | Convergence, full discriminant, (31), compact lifts, potential bounds and all errors in (32). |
| [Finding](#finding) | [Mixture](../../claims/Yin_C_G0855_v15.md#mixture) | Isolated disk, both mutual kernels, errors, common probability and uniform constant in (25). |
| [Finding](#finding) | [Capacity and trace](../../claims/Yin_C_G0855_v15.md#trace) | Filling, both radicals, disk parity and infimum, trace realizability, inversion, finiteness and factor two. |
| [Finding](#finding) | [Linked statement](../../claims/Yin_C_G0855_v15.md#linked) | Stage sequences, prime window, corrections, norms, both horizons and three infima in (33). |
| [Finding](#finding) | [Discrepancy](../../claims/Yin_C_G0855_v15.md#depths) | Prefix, first coefficient, reflection, distinguished and aggregate shallow bounds with ceilings. |
| [Finding](#finding) | [Transfers](../../claims/Yin_C_G0855_v15.md#interpolation) | Both v110 implications, v111 columns, complex v24 and real v26, crossings, constants and separate infima. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0855_v15.md#scope) | Degree choice, squared depths, primitive normalization, projection and remaining integer question. |
| [Finding](#finding) | [C0921 v1](../../claims/Yin_C_G0921_v1.md#realization) | Circle phase and stability at simple roots only, with odd degree checked here. |
| [Finding](#finding) | [C0910 v5 sampling](../../claims/Yin_C_G0910_v5.md#energy) | Kernel coefficients, signs and moment estimates. |
| [Finding](#finding) | [C0910 v5 polygons](../../claims/Yin_C_G0910_v5.md#blocks) | Binomial comparisons, discriminants and cross terms at coprime sizes. |
| [Finding](#finding) | [C0910 v6 frequencies](../../claims/Yin_C_G0910_v6.md#frequency) | Two-frequency proof of (2) for the full power list. |
| [Finding](#finding) | [C0910 v6 comparisons](../../claims/Yin_C_G0910_v6.md#amplification) | Simultaneous sampling and comparison calculations before rational realization. |
| [Finding](#finding) | [C0917 v118](../../claims/Yin_C_G0917_v118.md#statement) | Earlier family and prime windows for comparison, including the different radial signature. |
| [Finding](#finding) | [C0917 v118 seed](../../claims/Yin_C_G0917_v118.md#seed) | Logarithmic germ and reciprocal completion method. |
| [Finding](#finding) | [C0917 v118 amplification](../../claims/Yin_C_G0917_v118.md#amplification) | Random block (6), congruence method and simultaneous comparisons with the changed degree and seed. |
| [Finding](#finding) | [C0917 v118 mesh](../../claims/Yin_C_G0917_v118.md#perturbation) | Paired rounding, localization at two, translation and all-power degree argument. |
| [Finding](#finding) | [C0917 v118 corrections](../../claims/Yin_C_G0917_v118.md#linked) | Formula (1), positive Fourier convention and independent cyclotomic products. |
| [Finding](#finding) | [C0917 v118 prefix](../../claims/Yin_C_G0917_v118.md#final-prefix) | First discrepancy (8) for every linked pair and openness in fixed degree. |
| [Finding](#finding) | [C0917 v118 local norm](../../claims/Yin_C_G0917_v118.md#local) | Shorter cutoff and octave crossing, with the single exterior term replaced in v15. |
| [Finding](#finding) | [C0917 v118 difference](../../claims/Yin_C_G0917_v118.md#difference) | Adjusted Jensen input, support count, rational transfer and order of choices. |
| [Finding](#finding) | [C0855 v14](../../claims/Yin_C_G0855_v14.md#root) | Equal power fibers from transitivity and uniqueness of the maximum modulus only. |
| [Finding](#finding) | [C0855 v2](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Capacity as transfinite diameter for plane compact sets. |
| [Finding](#finding) | [C0855 v4 capacity](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Vandermonde expectation for a finite-energy probability. |
| [Finding](#finding) | [C0855 v4 DC5](../../claims/Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) | Matching proof with the absolute Vandermonde bound supplied by (24). |
| [Finding](#finding) | [C0855 v4 DC6–DC8](../../claims/Yin_C_G0855_v4.md#local-measures-on-an-actual-cut) | Pairwise displacement estimate only, with radial lifts checked separately. |
| [Finding](#finding) | [C0855 v5](../../claims/Yin_C_G0855_v5.md#argument) | Filling equality by successive maxima, including arbitrary compact sets. |
| [Finding](#finding) | [C0855 v7](../../claims/Yin_C_G0855_v7.md#energy) | Energy sign and Gaussian argument for absolutely integrable mass-zero differences. |
| [Finding](#finding) | [C0855 v9 disk](../../claims/Yin_C_G0855_v9.md#statement) | Exterior labels, corrected winding and capacity infimum only. |
| [Finding](#finding) | [C0855 v9 lifting](../../claims/Yin_C_G0855_v9.md#power) | Probability lift under continuous surjection of compact sets. |
| [Finding](#finding) | [C0855 v10 weight](../../claims/Yin_C_G0855_v10.md#cuts) | Two-expansion kernel and sufficient whole-cut condition only. |
| [Finding](#finding) | [C0855 v10 radial bound](../../claims/Yin_C_G0855_v10.md#statement) | Definition of squared depth and comparison with (1)–(2) for integral inputs only. |
| [Finding](#finding) | [C0917 v58](../../claims/Yin_C_G0917_v58.md#units) | Symmetric Laurent recurrence on the trace interval only. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite signed coordinates after cancellation, normalization and Fourier identity. |
| [Finding](#finding) | [C0917 v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex measures, weights, restriction, triangle inequality and pointwise control. |
| [Finding](#finding) | [C0917 v111](../../claims/Yin_C_G0917_v111.md#missing) | Both column bounds (8) and both interpolants on the actual prefix at one prime. |
| [Finding](#finding) | [C0917 v110 tests](../../claims/Yin_C_G0917_v110.md#statement) | Both trimmed finite implications (2) and (3), different hypotheses and uniformity. |
| [Finding](#finding) | [C0917 v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | All signed occurrences, depth and prime budget (1) at the common prime. |
| [Finding](#finding) | [C0917 v110 total mass](../../claims/Yin_C_G0917_v110.md#single) | Fixed ranks, smoothing, spacing and translation with empty extra list. |
| [Finding](#finding) | [C0917 v110 octaves](../../claims/Yin_C_G0917_v110.md#local) | Local extension, correction, earlier crossing and translation with no count restriction. |
| [Finding](#finding) | [C0917 v24](../../claims/Yin_C_G0917_v24.md#statement) | Complex form of (1) for the actual pair, finite integral prefix, arbitrary multiplicities and zero support. |
| [Finding](#finding) | [C0917 v24 disk input](../../claims/Yin_C_G0917_v24.md#area) | Spherical normalization, doubled disk, cancellation and Jensen weights. |
| [Finding](#finding) | [C0917 v24 constants](../../claims/Yin_C_G0917_v24.md#conclusion) | Support dependence in (10), discrepancy recursion and both absorptions. |
| [Finding](#finding) | [C0917 v26](../../claims/Yin_C_G0917_v26.md#reflection) | Linear factor identity (2) and radial transfer (3)–(4) for real rational polynomials through twice the endpoint. |
| [Finding](#finding) | [C0917 v136](../../claims/Yin_C_G0917_v136.md#statement) | Definitions of projected list and prescribed zeros, for comparison only. |
| [Finding](#finding) | [C0917 v138](../../claims/Yin_C_G0917_v138.md#statement) | Conditional joint hypotheses (1) only, distinct from (33). |
| [Finding](#finding) | [C0917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | First bound of (1) on the scaled discrepancies in v24, allowing zero bases. |
| [Finding](#finding) | [C0917 v20](../../claims/Yin_C_G0917_v20.md#ahlfors) | Disk area and boundary length calculation at the three values used in v24. |
| [Finding](#finding) | [C0917 v24 disks](../../claims/Yin_C_G0917_v24.md#disks) | Integrated weights and count on the selected union. |
| [Finding](#finding) | [C0917 v24 gaps](../../claims/Yin_C_G0917_v24.md#gaps) | Agreement through the terminal prefix and comparisons between occupied indices. |
| [Finding](#finding) | [C0917 v24 residual area](../../claims/Yin_C_G0917_v24.md#models) | Binomial estimate with either sign entering (10). |
| [Finding](#finding) | [C0917 v25](../../claims/Yin_C_G0917_v25.md#interpolation) | Two differences for cutoff kernels and finite real even interpolation inside v95. |
| [Finding](#finding) | [C0917 v25 stability](../../claims/Yin_C_G0917_v25.md#approximation) | Fixed tolerance before the rank-dependent approximation in v95. |
| [Finding](#finding) | [C0917 v34](../../claims/Yin_C_G0917_v34.md#contour) | Contour estimate for retained labels using unweighted depth atoms. |
| [Finding](#finding) | [C0917 v40](../../claims/Yin_C_G0917_v40.md#statement) | Hypotheses and quantifiers of (4) in both translations with empty additional list. |
| [Finding](#finding) | [C0917 v95 initial indices](../../claims/Yin_C_G0917_v95.md#cutoff) | Shallow terms and fixed-rank bounds in the single-measure proof. |
| [Finding](#finding) | [C0917 v95 smoothing](../../claims/Yin_C_G0917_v95.md#smoothing) | Quarter bound independent of each fixed occupied rank. |
| [Finding](#finding) | [C0917 v95 spacing](../../claims/Yin_C_G0917_v95.md#spacing) | Fejér approximation and ranks within a fixed multiple of the translation scale. |
| [Finding](#finding) | [C0917 v95 translation](../../claims/Yin_C_G0917_v95.md#translation) | Single-measure witnesses and scale restrictions used in v110. |
| [Finding](#finding) | [C0917 v105 implication](../../claims/Yin_C_G0917_v105.md#statement) | Forward (2) for the shortened integer list in v106. |
| [Finding](#finding) | [C0917 v105 extension](../../claims/Yin_C_G0917_v105.md#bands) | Weighted analytic extension (3) at each separate endpoint. |
| [Finding](#finding) | [C0917 v105 columns](../../claims/Yin_C_G0917_v105.md#indices) | Quadratic octave estimates by successive halvings. |
| [Finding](#finding) | [C0917 v106 bounds](../../claims/Yin_C_G0917_v106.md#bounds) | Derivative coefficients and earlier mass at the local crossing. |
| [Finding](#finding) | [C0917 v106 shortening](../../claims/Yin_C_G0917_v106.md#removal) | Exact corrected density, weights and endpoint. |
| [Finding](#finding) | [C0917 v106 crossings](../../claims/Yin_C_G0917_v106.md#spacing) | Earlier crossing independent of the larger fixed threshold. |
| [Finding](#finding) | [C0917 v106 translation](../../claims/Yin_C_G0917_v106.md#transfer) | Local witnesses and pole restrictions as used in v110. |
| [Finding](#finding) | [C0917 v110 angular input](../../claims/Yin_C_G0917_v110.md#angle) | Derivative input and integer count without an auxiliary list. |
| [Finding](#finding) | [C0917 v110 iteration](../../claims/Yin_C_G0917_v110.md#iteration) | Common prime case of the exceptional sets and growth of depth. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total logarithm, probability arclength and root multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I §1.2 (1.2), centered Jensen after removing a monomial and at boundary zeros. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | arXiv v2 p. 14 (7.3), boundary phase derivative with multiplicities. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, pp. 83–84, strict disk inequality and simple root counts. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Theorem 4.1, pp. 3–4, on the integral translate at two. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic divisor factorization, p. 3, for the finite coordinates. |
| [Finding](#finding) | [Mas12](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Problem 7(a), p. 2, attribution for the initial Newton identities computed here. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive Poisson probability used in the radial Fourier transfer. |
