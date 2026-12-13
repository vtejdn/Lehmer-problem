---
author: Yin
---

# Independent whole-proof review of the prime pairs in C917 v128

## Finding

**I recommend accepting (2), including the version in the selected reduced classes, with the subsequence quantifiers in v128.**
I found no mathematical gap or unresolved necessary source input.
One rectangle works simultaneously for the margin, the residue conditions and the lower bound on the number of good pairs.
The lower bound on the modulus holds on a positive proportion of its allowed pairs.
The multiplier, rectangle, constants and eventual threshold can depend on the extracted sequence.
This finding makes no assessment selection.

At 2026-12-13T10:35 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I checked the entire [working candidate](../../claims/Yin_C_G0917_v128.md#data), lines 1–265, SHA-256 `D7688103BB5B46CF8A15FAD129448916E15986E2338CE09FAAFE18155B47D58F`.
The supplied integrated base was `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I took no part in development or repair and received the fixed input and review instructions without proposer discussion.
I formed my findings from the candidate, the cited mathematical passages and the original prime-counting statement before consulting the source unit and the earlier project findings.
I then compared [R1710](Yin_R_G1710_v1.md#finding) and [R562 v627](Yin_R_G0562_v627.md#finding) at the interfaces below.
Neither supplies the prime-pair conclusion.

### Scales, normalization and comparison

For the full range of \(j\), including \(1\), we have
\[
 Le^{\delta L}\le N\le Le^L,\qquad
 qjg=qL/N\le e^{-3\delta L/4},\qquad
 \frac{\alpha qL}{8N}\le|\lambda_i|
 \le e^{-3\delta L/4}+e^{-3\sigma L}\le e^{-2\sigma L}
\]
eventually.
Thus every phase in (1) is defined, \(B_i\ge2\sigma\), and at a maximal label \(|\lambda_i|\ge g\) gives \(B_i\le1\).
Every increment of \(F\) over distance \(u>0\) lies between \(\alpha u/8\) and \(u\).
The endpoint bounds in lines 50–51 give a unique \(t_0\) with \(t_0-1\ge4\sigma-2h_0\) and \(3-t_0\ge2h_0\).
Thus \(I\subset(1,3)\), and \(|F(t)+2h_0|\le h_0/4\) on \(I\) gives both bounds in line 53.

For fixed \(b\), \(\log H=h_0L/2+o(1)\), \(\log R=\log N-\log b-\log H\), and \(R/H\ge (L/b)e^{(\delta-h_0)L}\).
Both logarithms are comparable to \(L\) with constants depending only on \(\delta,m_0\) once \(L\) is sufficiently large for \(b\).
In particular both scales exceed every fixed power of \(L\) and the two dilated ranges are disjoint eventually.

With \(m=m_0\), [v121's step](../../claims/Yin_C_G0917_v121.md#phases) has the required residuals after absorbing its integer factor into \(l_i\).
Its shift length has logarithm \(h_0L+o(1)\).
Putting \(t=n/N\) gives \(La_i t=jnga_i\) and \(\mathrm e(n\tau_i)=e^{\mathrm ijn\vartheta_i}\), so (1) is precisely the leading sum in [v121 (5)](../../claims/Yin_C_G0917_v121.md#quadratic).
There the normalization is \(2jn/U(n)\), with \(U(n)/(jn)=e^{LF(t)}/(tL)\), and \(q/(n|\lambda_i|)\le8/(\alpha L)\) on \(I\).
The count of integer starts there uses bounded variation for separated angles and two geometric tails for separated real slopes, leaving a nonzero exponential sum on a positive proportion of the maximizing starts.
That count alone gives no prime-pair density.
The integer-start comparison and the old shift length are background only.
The present statement assumes the step bounds and concerns \(S\) itself, even without conjugate pairing.

### Prime counts and the meaning of (4)

I checked Kiran S. Kedlaya's spring 2007 MIT 18.785 lecture, *Error bounds in the prime number theorem in arithmetic progressions*, [Theorem 4 and its definitions, printed and PDF p. 3](../../literature/pdf/Ked07.pdf#page=3), against [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz).
I accept the prime-counting formula for \(\pi\) at the scope used here.
For a positive integer modulus and a coprime class it counts primes up to and including the endpoint.
Taking the source's \(\epsilon=1\) gives (3) for fixed \(A>0\), uniformly in modulus and class, with **absolute** error.
On any remaining bounded range \(x\ge2\) one can enlarge the constant using \(\pi(x;W,u)\le x\).
The proof uses \(A=100\) at large arguments and needs neither a relative estimate for arbitrary moduli nor an effective threshold.
I did not audit the original proof.

For \(X=R,H\) and fixed \(J=[a,d]\) as in the statement, \(\int_{aX}^{dX}dt/\log t=(1+O_J(1/\log X))|J|X/\log X\).
Subtracting endpoint counts costs at most one extra atom for a closed left endpoint.
Multiplication gives exactly the asymptotic in line 96 for each fixed reduced class pair.
For a bounded function, deleting \(p\) changes the normalized mean by at most twice its supremum times the deleted proportion, \(O(L/R+L/H)\), uniformly in \(p\).
Fixed simultaneous congruences give a disjoint union of allowed pairs modulo their common modulus.
Nonunits are eventually absent and any nonempty union of reduced pairs can be averaged by conditioning on each pair.
In particular no independence of two restrictions on the same variable is assumed.

Fixed subdivisions give the uniform probability limit for continuous weights.
Boundary rows and columns have negligible mass by the same single-prime estimate.
For (4) it suffices to sum over finitely many fixed subrectangles and then let the uniform approximation error tend to zero.
Line 110 applies to weights converging uniformly to the continuous weight in (4), as happens below.
No control on arbitrarily shrinking rectangles or arbitrary bounded varying weights is needed.

### Approximation and the large denominators

Write \(P_0=L^{12}\).
Eventually \(RH/(2P_0)\le Q_0\le RH/P_0\).
The box difference gives integers \(k,h\) with \(1\le k\le Q_0\) and \(|k\gamma-h|\le1/Q_0\).
Reducing \(h/k=a/Q\) preserves the error and gives
\[
 |\beta|\le1/(kQ_0)\le1/(QQ_0)\le Q^{-2},\qquad
 |\beta|RH\le 2P_0/Q .
\]
This covers negative frequencies and zero numerators.

For \(Q>P_0\), Cauchy–Schwarz costs \(\sum |u_r|^2=O(R)\) and leaves the squared inner sum over the **entire** integer \(r\)-interval.
The diagonal then costs \(O(R^2H)\).
Each signed difference occurs \(O(H)\) times, and the geometric sum costs \(O(\min(R,\|l\gamma\|^{-1}))\), with the length bound at integers.
For \(0<k\le Q/2\), coprimality gives \(\|k\gamma\|\ge1/Q-k/Q^2\ge1/(2Q)\).
In each block of length \(\lfloor Q/2\rfloor\) the \(k\)-th smallest distance for \(k\ge2\) is at least \((k-1)/(4Q)\) by counting points in an arc about zero.
Thus one point costs \(O(R)\) and the rest cost \(O(Q\log(2Q))\) per block, even if \(Q>H\).
This proves (5) with \(O(1+H/Q)\) blocks.
Since \(\log(2Q)=O(L)\), the four normalized squared terms in line 138 are respectively
\[
 O(L^4/H),\qquad O(L^{-8}),\qquad O(L^5/R),\qquad O(L^{-7}).
\]
The bound holds throughout the stated denominator range.

### Small denominators and conditional averages

For \(Q\le P_0\) the primes exceed \(W=\operatorname{lcm}(Q,w)\le wQ\) eventually.
Reduction of units to any divisor of \(W\) is onto by lifting at each prime power, using \(1\) at absent primes.
The fibers have equal size, so there are \(M=\varphi(W)/\varphi(w)\) compatible classes per variable, even when \(Q,w\) share factors.
Write \(T_X=\int_{XJ}dt/\log t\).
For an initial segment ending at \(z\) in \(XJ\), the class count is
\[
 \frac{1}{\varphi(W)}\int_{aX}^z\frac{dt}{\log t}
       +O(XL^{-100}).
\]
Here \(z\asymp X\), \(\log z\asymp L\) and \(1=o(XL^{-100})\), so the bound is uniform including the endpoints.
The total at modulus \(w\) is \(T_X/\varphi(w)+O(XL^{-100})\asymp X/L\).
After division by that total, each cumulative error relative to mass \(1/M\) times the normalized integral is \(O(L^{-99})+O(L^{-99}/M)\).
Summing the suprema gives \(O(WL^{-99})\), counting the normalization error only once.

With the other variable fixed, integration by parts against each cumulative error costs its supremum times the sum of the endpoint modulus and the total variation of the test function.
The rational character is constant on a pair of residues.
The remaining character has derivative of modulus \(2\pi|\beta|s\) or \(2\pi|\beta|r\), so the factor is \(O(1+|\beta|RH)\) on either interval.
Each replacement integrates the bound against a probability in the other variable.
Together they cost \(O(WL^{-99}(1+2P_0/Q))=O_w(L^{-87})\), also within the coarser \(O_w(L^{-75})\) of lines 154–155.
Here and below constants may depend on the fixed intervals and \(\delta,m_0\).
The resulting product measure separates the residue average from the real integral.
Its rescaled real densities are \(1/|J|+O_J(1/\log X)\) uniformly, so the error from replacing them is \(O(1/L)\) independently of frequency.

For a fixed second unit \(y\) and first class \(u\bmod w\), let \(D_l\) be the reduced denominator of \(ay/Q+l/w\).
The first conditional character mean is
\[
 \frac{\varphi(w)}{w}\sum_{l=0}^{w-1}\mathrm e(-lu/w)
             \frac{\mu_{\rm M}(D_l)}{\varphi(D_l)} .
\]
Indeed expanding the class indicator costs \(1/w\), conditioning multiplies by \(\varphi(w)\), and reduction to \(D_l\mid W\) preserves the uniform law on units.
For a reduced numerator \(k\) modulo \(D\), expansion over \(d\mid D\) gives the unnormalized sum
\(\sum_{d\mid D}\mu_{\rm M}(d)(D/d)\mathbf1_{D/d\mid k}=\mu_{\rm M}(D)\), including \(D=1\).
This checks the precise calculation in [C345 v494, lines 58–61](../../claims/Yin_C_G0345_v494.md#fourth-moment) directly.
Since \((ay,Q)=1\), clearing denominators gives \(Q\mid wD_l\).
If \(D\) has \(k\) distinct prime factors, the \(i\)-th is at least \(i+1\), so \(D/\varphi(D)\le\prod_{i=1}^k((i+1)/i)=k+1\le1+\log_2 D\).
Thus \(Q/w\le D_l\le wQ\) gives \(O_w((1+\log Q)/Q)\) uniformly in \(y\) as \(Q\to\infty\).

If \(Q\) is bounded, \(RH\|Q\gamma\|\le Q|\beta|RH\) and the minimum over the finitely many possible fixed tests tends to infinity.
The constant-density integral in \(x=r/R\) costs \(O(1/(|\beta|RH))\) by evaluating the exponential primitive with \(s/H>1\).
Any subsequence of small denominators has a further subsequence of one of these two types.
Together with (5) this proves (4) without a uniform rate for arbitrarily slow divergence of the fixed tests.

### Stable amplitudes and rational phase classes

Relabel the finite list by position, preserving multiplicities.
One can fix its length and take \(p\) constant or tending to infinity and \(t_0\) convergent along one subsequence.
For each coefficient pair in (6) successively, extract either a finite limit or divergence of its maximum norm with convergence after division by that norm.
Each normalized limit in the divergent case has norm one and at most one zero.
On a closed positive-length interval inside the limiting \(I\) avoiding all such zeros, every divergent difference has fixed sign and tends uniformly to the corresponding infinity.
For each label the maximum in line 192 either tends uniformly to \(+\infty\) or reduces eventually to the maximum of the finite-limit terms, including zero.
This proves the claimed uniform limits, handles exact ties and gives a positive minimum on the interval for each retained limiting amplitude.
The maximum of the limits is one.
Discarding the other labels costs \(o(1)\) uniformly in \(S\) and in its squared modulus since \(|S|\le m_0\).

The countable tests can be diagonalized in \([0,\infty]\).
Two bounded tests with denominators \(d_1,d_2\) give a bounded test for the sum of their differences at \(\operatorname{lcm}(d_1,d_2)\) by the triangle inequality.
This gives transitivity, and symmetry and reflexivity are immediate.
For each member relative to its representative, fix the nearest numerator modulo a witnessing \(d\) and extract a limit of the bounded signed error multiplied by \(N\).
This gives (7) in turns modulo one, simultaneously for all retained labels.
For different groups every fixed test diverges.

Writing \(\Delta_i=\xi_i/N+o(1/N)\), we have
\[
 q\rho_i\equiv(\phi_i-\phi_l)/(2\pi)-q\Delta_i\pmod1,\qquad
 q/N\le e^{-3\delta L/4}/L .
\]
The right side tends to zero and the left lies in a fixed finite subgroup, hence \(q\rho_i\) is eventually integral.
Both small real representatives then give \(\phi_i-\phi_l=2\pi q\Delta_i\) exactly.
The comparable real parts and this difference bound the modulus ratios both ways.
For retained labels (6) stays bounded on a positive-length interval, so its slope converges to a finite \(c_i\) by the coefficient extraction.
Consequently
\(\lambda_i-\lambda_l=(qL/N)(a_i-a_l)+2\pi\mathrm i q\Delta_i=O(q/N)\) and \(\lambda_i/\lambda_l=1+O(1/L)\).
After division by the representative term the exact ratio in (1) is
\[
 e^{L(a_i-a_l)t}(\lambda_i/\lambda_l)^2
        \mathrm e(n\rho_i)\mathrm e(n\Delta_i).
\]
As \(n=Nt\) is integral and \(t\) is bounded, this gives (8) with the stated sign, factor \(2\pi\) and uniform error.

### One multiplier and one rectangle

For \(p\to\infty\), a common denominator over **all** groups is fixed and eventually prime to \(p\).
All rational factors become one and the chosen sum at zero counts its occurrences.
For constant \(p\), take \(b_0\) and \(A\) simultaneously over the groups as in line 237.
If \(A\le a_*=\lfloor\log_p m_0\rfloor\), then \(a=A,v=1\) works, including the trivial modulus.
Otherwise \(B=a_*+1\le A\).
Every frequency modulo \(p^A\) outside \(p^B\mathbb Z/p^A\mathbb Z\) is \(p^av\) for \(a\le a_*\) and a unit \(v\).
Vanishing of all tests in (9) would therefore leave only frequencies divisible by \(p^B\), with either Fourier sign.
Translation by \(p^{A-B}\) fixes each surviving character.
Inversion follows by summing the geometric series over all \(p^A\) characters, so the multiplicity function would be constant on each orbit of size \(p^B\).
An occupied orbit would require at least \(p^B>m_0\) occurrences.
This rules out vanishing even for \(B=A\), \(p=2\), or \(a_*=0\).

Thus \(b=b_0p^a\) has \(v_p(b)=a\le a_*\).
Taking \(r\equiv1,\ s\equiv v\bmod p^A\) gives \(brs\rho_i\equiv p^avu_i/p^A\bmod1\) for every group at once.
Only the chosen group needs a nonzero test.
With these phases fixed, its finite exponential sum is entire and nonzero at zero.
It cannot vanish on a positive-length real interval, so a smaller closed interval of positive length has a positive minimum of its modulus.
For an interior \(t\), the point \((2t/3,3/2)\) belongs to the required open rectangle.
Continuity gives closed positive-length sides about it with the whole product set inside the smaller interval.
Half the distance of that compact product set to the complement of the limiting \(I\) works as \(\epsilon\) eventually by convergence of \(t_0\).

For every allowed pair on this same rectangle \(brs/N=(r/R)(s/H)\).
For labels from different groups and each fixed \(d\),
\[
 RH\|db(\tau_i-\tau_l)\|=b^{-1}N\|(db)(\tau_i-\tau_l)\|\longrightarrow\infty .
\]
Thus (4) applies with the uniformly convergent weight \(A_i(xy)A_l(xy)\).
The remaining unit factors are constant in \(r,s\) and need no limits.
All mixed group terms together are \(o(1)\).
By (8) the chosen group has modulus bounded below throughout the allowed pairs eventually.
The other group squares are nonnegative, giving \(\mathbb E|S(brs)|^2\ge\eta>0\) eventually.
Hence at least \(\eta/(2m_0^2)\) of the pairs have modulus at least \(\sqrt{\eta/2}\).
If the class count is at least \(C RH/L^2\), taking
\(c=\min(\sqrt{\eta/2},C\eta/(2m_0^2))\) proves both uses of \(c\) in (2).
Removing the class restrictions preserves this lower count.
There is no need to bound the prime-to-\(p\) part of \(b\) across different sequences.

### Source completeness and limits

I found the evidence sufficient at the stated scope.
Besides the prime count, I checked the following precise background statements and attributions.
I checked the local calculations above independently of those attributions.

- [EPF26, Lecture 10, PDF p. 8](../../literature/pdf/EPF26.pdf#page=8) gives one-dimensional Dirichlet approximation for a real parameter greater than one, here \(Q_0\), before reduction.
  [Keh25, Proposition 5.3, p. 49](../../literature/pdf/Keh25.pdf#page=49) applies in the finite complex inner product space indexed by the integer \(r\)-interval.
- [Vaughan, Lemma 1 (Vinogradov), (6)–(7), pp. 136–137](../../literature/pdf/Vau77.pdf#page=2) gives the spacing estimate with \(X=2H,Y=R,\alpha=\gamma,q=Q\) and zero shift in (7), under the checked coprimality and inverse-square error.
  The block proof in v128 suffices directly.
  No prime exponential sum theorem or higher-degree estimate from another proof enters (5).
- [Tóth, arXiv:1104.1906v2, (1)–(2), p. 1](https://arxiv.org/pdf/1104.1906#page=1) gives the Ramanujan sum for every positive modulus, here with coprime numerator.
  [Lemmas 2–3, p. 4](https://arxiv.org/pdf/1104.1906#page=4) give congruence compatibility and the unit fiber count for \(n=W\) and \(d=w\) or \(D_l\).
- [Soundararajan, Winter 2007, Basic Fourier Analysis, p. 10](../../literature/pdf/Sou07--author-notes.pdf#page=10) uses the negative sign in the transform and the inverse factor \(1/N\), here \(N=p^A\).
  The direct character calculation works for every such modulus.
  [Shapiro, Theorem 7.16, p. 69](../../literature/pdf/Sha23.pdf#page=69) applies on the connected open plane since an interval of zeros would contain distinct points accumulating there.

These checks concern the indicated passages and applications only.
I did not re-audit the external proofs or perform proof-assistant verification.
The finding covers the fixed prime-pair result and its proof, with no claim about shifted pairs, later applications or completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v128 data](../../claims/Yin_C_G0917_v128.md#data) | Full hypotheses and definitions in (1), scales, nonvanishing, endpoints, interval and normalization. |
| [Finding](#finding) | [v128 statement](../../claims/Yin_C_G0917_v128.md#statement) | All quantifiers and conclusions of (2), the common constants, valuation, margin, distinctness, exclusion and selected reduced classes. |
| [Finding](#finding) | [v128 prime averages](../../claims/Yin_C_G0917_v128.md#prime-averages) | Counts, simultaneous restrictions, deletion of a varying prime, continuous weights, (3) and the precise tests for (4). |
| [Finding](#finding) | [v128 large denominators](../../claims/Yin_C_G0917_v128.md#minor) | Reduced approximation, diagonal, block separation, both lines of (5) and uniform normalized errors. |
| [Finding](#finding) | [v128 small denominators](../../claims/Yin_C_G0917_v128.md#major) | Both probability replacements, cumulative errors, variation, density limit, conditional characters and both denominator alternatives in (4). |
| [Finding](#finding) | [v128 amplitudes](../../claims/Yin_C_G0917_v128.md#plateaux) | Simultaneous affine limits in (6), ties, uniform positivity or disappearance and repeated labels. |
| [Finding](#finding) | [v128 phase classes](../../claims/Yin_C_G0917_v128.md#groups) | All fixed denominator tests, (7), residual lifts, ratios and uniform expansion (8). |
| [Finding](#finding) | [v128 valuation and conclusion](../../claims/Yin_C_G0917_v128.md#valuation) | Both prime regimes, (9), multiplicities, simultaneous phases, nonvanishing, product rectangle, mixed terms and positive proportion. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#ked07-u001) | Spring 2007 Theorem 4, prime count only, absolute error uniform in modulus and class, fixed exponent 100 for both scales. |
| [Finding](#finding) | [Ked07 cited passage](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Same statement at the cited anchor, normalization and endpoint use in (3) and lines 145–152. |
| [Finding](#finding) | [C345 v494 calculation](../../claims/Yin_C_G0345_v494.md#fourth-moment) | Reduced unit character sum and elementary totient bound only, verified directly for the reduced denominators in v128. |
| [Finding](#finding) | [C917 v121 phases](../../claims/Yin_C_G0917_v121.md#phases) | Comparison of labels, step residuals and the different length at matched parameters. |
| [Finding](#finding) | [C917 v121 quadratic term](../../claims/Yin_C_G0917_v121.md#quadratic) | Comparison with (5), its normalization, interval and integer starts only. |
