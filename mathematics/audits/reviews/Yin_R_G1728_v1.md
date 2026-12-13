---
author: Yin
---

# Angular matching, corrected differences and dyadic residues in C917 v130

## Finding

**I recommend acceptance of (2)–(4), (8)–(9) and (11) at their stated scopes.**
I found no gap in the intervening claims or proofs and no unresolved mathematical premise at those scopes.
The estimate for the difference requires sufficiently large \(j\).
The residue estimate allows every indicated dyadic input \(j\), with one power chosen before the polynomial and the omissions.
The product in (11) concerns the unmodified weights at all embeddings.
This finding makes no adoption or Task decision.

I reached this finding at 2026-12-13T10:53 UTC as an independent Codex reviewer for Yin, the human record author.
I reviewed [the entire working candidate](../../claims/Yin_C_G0917_v130.md#data), lines 1–336, SHA-256 `06605EF069C436D837562A297B086B9E7F327805AA27DFE200560929FCAB17CD`, with supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I took no part in development or repair and received no proposer discussion, defense or earlier verdict on this candidate.
I checked the mathematical inputs and formed my findings before consulting prior project reviews.
In particular I read the arguments of v128 and v129 directly, including the prime distribution premise, and checked the complex radial estimate of v27 before comparing its earlier review.
The supporting v128 and v129 texts inspected were lines 1–265 and 1–311, respectively, with SHA-256 `D7688103BB5B46CF8A15FAD129448916E15986E2338CE09FAAFE18155B47D58F` and `564556594B34751F7E0D46DA01DB0B9D619F938A41C8E996042DEC62B5447C82`.

### Normalizations and the actual coefficients (lines 13–68, 100–117 and 132–150)

The original list satisfies \(g\le\mu\) and \(\sum_i|\log|\beta_i||=2\mu\).
For a monic integral polynomial with constant term \(\pm1\), its reversal is \(F_1\) and the root product has modulus one.
Removing successive binomials in \(1+z\mathbb Z[[z]]\) gives integral exponents \(e_m\), since the next residual coefficient is \(-e_m\).
Comparing \(-zF_1'/F_1\) gives \(\sum_i\beta_i^t=\sum_{m\mid t}m e_m\), whence \(f_t=e_t\).
For the general list only the \(f_{jn}\) of (1) must be integral.
Under \(\mu\le B_*g\), small \(g\) gives \(\mu\le\sqrt g\) and at most \(16B_*\) occurrences of depth at least \(g/16\).
Throughout, the count in (1) includes equality and multiplicities.

For \(|\gamma|<1\), taking the real part of the analytic log gives the positive Fourier coefficient \(-\gamma^n/(2n)\) against \(z^{-n}\), also for \(\gamma=0\).
For \(|\gamma|=1\) the squared norms of radial differences tend to zero by orthogonality and the summable majorant \(O(n^{-2})\) for the squared coefficients.
The pointwise limit off the zero identifies the \(L^2\) limit.
For \(|\gamma|>1\), the modulus on the circle is \(|\gamma||1-z/\bar\gamma|\).
This proves (5) without real coefficients and gives mean \(\log^+|\gamma|\), so \(m(F_l)=l\mu\).
All finite signed sums are integrable, including at common boundary roots up to null sets.
For \(|w|<1\), geometric expansion of the Poisson density centered at \(\bar w\) gives moment \(w^n\).
At \(|w|=1\) the atom at \(\bar w\) gives the same moment.
Thus a factor or its inverse costs at most one.
Nonzero constants and monomials cost zero.
Finite positive-frequency data always have a trigonometric polynomial representative.
Addition and negation of measures, using arbitrarily close approximants to the infima, give subadditivity and invariance under inversion.

Both reflection and the direction map commute with positive integral powers.
Use reflection for \(T_0\) and the directions for \(T_\circ\), keeping the original data for (1) in both cases.
In particular no integrality or positive \(g\) is assumed for the projected bases.
Before the additional rational changes, conjugation invariance makes \(x_n\) real.
Writing \(\mathcal D x(n)=\sum_{d\mid n,\ p\nmid d}\mu_{\rm M}(d)x_{n/d}/d\), the uncorrected contribution is
\[
 \mathcal D x(n)=\frac{1}{jn}
   \sum_{\substack{d\mid n\\p\nmid d}}\mu_{\rm M}(d)
   (s_{jn/d}-s_{kn/d})=y_{jn}.
\]
Indeed \(d,pd\) exhaust the squarefree divisor pairs of \(jn\), also when \(p\mid n\).

After common factors cancel in each cyclotomic row, Möbius inversion of the cyclotomic factorization gives finite signed binomial exponents.
Constant one fixes the sign at order one.
For the actual indeterminate \(z\), the term \((1-z^{bl})^{(j/b)c_{b,l}}\) contributes \(c_{b,l}/(bt)\) to \(x_n\) exactly at \(n=blt\).
This follows from the coefficient \(-1/(2t)\) of the boundary logarithm at that multiple.
After applying \(\mathcal D\), the row contributes
\[
 \sum_{blt=n}\frac{c_{b,l}}{bt}
     \sum_{\substack{d\mid t\\p\nmid d}}\mu_{\rm M}(d)
 =\sum_{\substack{blp^v=n\\v\ge0}}\frac{c_{b,l}}{bp^v}.
\]
Each surviving \(bp^v\) divides \(p^{v_p(n)}\), since \(b\mid j\).
This includes \(b=1\) and \(b=j\), arbitrary coincidences, empty rows and unrelated products of unbounded degree and multiplicity.
It verifies v129 (2) for every choice, without prescribing the size of any coefficient.
For any representing measure of the full data, division by \(j\) gives the moments \(nx_n\) on every required class.
The other frequencies being free in v129 only lowers its infimum.
Thus its constant \(c\) in (3) works as \(c_0\) in (2) for both actual ratios, even if the successful classes differ.

### The fixed cutoff in v129

I checked [v129 (3)](../../claims/Yin_C_G0917_v129.md#statement) for the full input (1) and the independent choices on the valuation classes.
A lower bound of order \(L\) for the maximum cost with weights \(n/m\) over \(m\le M\) would yield a lower bound of order \(mL\) for the unnormalized cost at a successful \(m\).
That \(m\) could be much smaller than \(N\).
Here \(Le^{\delta L}\le N\le Le^L\), \(M=\lfloor4N\rfloor\) and \(K_*/M\ge jL/4\).
The following checks use v128–v129 notation locally.

* In [v128](../../claims/Yin_C_G0917_v128.md#data), \(qjg\le e^{-3\delta L/4}\), \(2\sigma\le B_i\), and a maximal label gives \(B_i\le1\).
  The slopes in \([\alpha/8,1]\) give the asserted interior interval and the bounds \(-9h_0/4,-7h_0/4\) for \(F\) there.
  For fixed \(b\), \(\log R,\log H\asymp L\) and \(R/H\to\infty\).
  The prime count in fixed reduced classes is \(\asymp RH/L^2\), and excluding a varying \(p\) loses proportion \(O(L/R+L/H)\).
  For \(L^{12}<Q\le RH/L^{12}\) the spacing \(1/(2Q)\) within blocks of length \(\lfloor Q/2\rfloor\) gives the four normalized squared costs \(O(L^4/H+L^{-8}+L^5/R+L^{-7})\).
  For \(Q\le L^{12}\) the sum of normalized cumulative errors in each variable is \(O_w(W L^{-99})\), with \(W\le wL^{12}\).
  Partial summation costs a further factor \(O(1+L^{12})\), still giving \(o(1)\).
  Reduction of units has equal fibers, and the conditional character sum uses \(\mu_{\rm M}(D_l)/\varphi(D_l)\) with \(Q\mid wD_l\).
  This tends uniformly to zero for \(Q\to\infty\), while for bounded \(Q\) the fixed frequency tests give \(|\beta|RH\to\infty\) for the approximation error \(\beta\).
  Integrating in the first rescaled variable then suffices since the second stays above one.

* The affine log ratios in v128 (6) allow simultaneous uniform limits after avoiding the finitely many zeros of divergent normalized differences.
  Ties and repeated labels keep their weights.
  Within a retained rational phase group, \(q\rho_i\) is eventually integral by the fixed denominator and the small residuals.
  Bounded log ratios on a nontrivial interval give \(L(a_i-a_l)=O(1)\), hence \(\lambda_i-\lambda_l=O(q/N)\) against \(|\lambda_l|\ge\alpha qL/(8N)\).
  This checks the squared complex phase in (8).
  At fixed \(p\), vanishing of every allowed unit test would force the multiplicities to be invariant under a translation of order \(p^{\lfloor\log_p m_0\rfloor+1}>m_0\) when the denominator exponent exceeds the allowed range.
  Otherwise one can clear that exponent directly.
  For \(p\to\infty\) one fixed common denominator suffices.
  With the resulting phases fixed, a group sum nonzero at zero stays bounded away from zero on some smaller real interval by analyticity.
  On the chosen product rectangle the cross terms vanish by (4) since \(bRH=N\), and \(|S|\le m_0\) turns a positive mean square into a positive proportion.
  This yields one fixed \(b\), valuation and margin along the extracted subsequence.
  The interval \(I\) may move and the auxiliary \(Q,W\) need not stabilize.

* In [v129 (4)–(6)](../../claims/Yin_C_G0917_v129.md#phases) the box difference multiplied by \(D!\) works since \(4\sigma m_0<\delta/4\).
  Both \(q\) and the phase integers are multiples of each \(d\le D\).
  The divisor test is unchanged at integer shifts, real negative labels have zero residual and conjugate pairs have opposite residuals.
  Thus the Taylor coefficients are real.
  Each discarded part costs at most \(2\mu e^{\alpha L/2}(1+\log(4jN))=o(1)\), using \(4/D\le\alpha/2\) and the shallow depth bound.
  The angular error costs at most \(2\mu(1+\log(4jN))\) by the total absolute log depth.
  No error scales with the full number of labels.
  The exact twice-quadratic multiplier is \((\lambda_i^\pm/d)^2-2(q/n)\lambda_i^\pm/d+2(q/n)^2\).
  The last two terms lose \(O(1/L)\) after normalization, and the smaller exponentials lose \(O(e^{-\alpha L/16})\).
  With \(H=\lfloor e^{\sigma L/20}\rfloor\), \(|\lambda_i|\le H^{-40}\), \(qH^3/N=o(1)\), and \(B(n)/(jn)\) between constant multiples of \(H^{-9/2}/L\) and \(H^{-7/2}/L\), the cubic remainder through \(O_b(H^3)\) is \(o(1)\).

* Shifting \(r\) by \(qv\) costs \(o(R)\) since \(qH^2/R=bqH^3/N\).
  Pigeonholing \(r_0\) leaves \(\gg H^3/L^2\) distinct pairs \((v,s)\).
  One good pair per retained \(s\) suffices to control \(S(br_0s)\) by the margin and \(O_b(H^3(e^{-3\sigma L}+qjg))=o(1)\).
  The whole enlarged prime rectangle has \(brs\le M\) and \(v_p(brs)=v_p(b)\).
  For the polynomial in the actual variable \(v\), \(A_s^*=b^3s^2[w^2]C_{br_0s}(w)\).
  Since \(s\asymp H\), the bounds are constant multiples of \(H^{-5/2}/L\) from below and \(H^{-3/2}/L\) from above, giving \(H^{-2.6}\le |A_s^*|\le H^{-1.4}\) eventually.
  In \(sA_s^*\), the prefactor outside the quadratic multiplier is \(b^2s^2\mu_{\rm M}(d)\epsilon/(2jr_0)\).
  Substituting \(q/n_s=q/(br_0s)\) then gives the three terms of lines 188–194 exactly.
  The divisors through \(D\) are independent of the prime \(s>D\).
  The bases have \(|\log|z||\asymp L/H\) even if some coincide.

* The repeated intersections retain \(\gg_i H^{1-2^i\epsilon_1}\) points, enough for all \(J\le6Dm_0+1\) increments of length at least \(H^{1-\epsilon'}\).
  Three commuting differences per base annihilate its quadratic factor, and the last ordinary difference detects the linear comparison.
  Each divided factor is at least \(\tanh(l_i|\log|z_i||/2)\gg H^{-\epsilon'}\).
  The resulting \(O(H^{-3+J\epsilon'})\) contradicts the lower bound on \(|A_t^*|\).
  Outside the close pairs, \(H^{-3}<\lambda\le2H^{-1.4}\) gives \(\sqrt\lambda+H^{-2}/\sqrt\lambda=O(H^{-1/2})\).
  The increment argument discards \(O(1/\sqrt\lambda)\) terms per crossed integer and pays the same on each intervening interval by summation by parts, uniformly in the linear twist.
  Cauchy–Schwarz therefore gives a power saving even with arbitrary bounded row and column factors.

* In [v129 (11)](../../claims/Yin_C_G0917_v129.md#inversion) every required index remains in the selected class since only prime-to-\(p\) divisors are removed.
  The four signs are \(+,-,-,+\) and the prefactor is \(b/(brs)=1/(rs)\).
  The mixed character splits into a column phase and \(\mathrm e(-bqt sv/d)\).
  Extending by the measure off the prime rows requires no arithmetic there.
  Along a failure sequence each input admits a single measure on this class of cost \(o(NL)\), hence total weight \(O_b(\|\nu\|_{\rm TV}/(RH))=o(L)\).
  The exponential series converges absolutely in total weight with bound \(\exp(o(L))\), absorbed by the power saving in \(H\).
  On the prime rows the sum of \(Z\) and \(b(f_{jn}-y_{jn})\) is integral by \(p^{v_p(b)}\mid b\).
  Each summand thus tends uniformly to one, contradicting (12).
  This proves uniform existence by contradiction even though the extracted constants can depend on the sequence.
  If each of the finitely many classes admitted a choice below \(cNL\), combining those choices would contradict (3).

### Changes and angular matching (lines 73–86 and 115–130)

If a change is \(P/Q\), factor both polynomials after removing initial monomials.
Applying subadditivity to the inverse change loses at most \(\deg P+\deg Q\), even before cancellation.
Deleting one occurrence costs at most one.
Replacing a base in one linear factor costs at most two, and changing a label in both powered lists costs at most four.
This counts actual factors with multiplicity and uses no renewed integrality, symmetry or modulus assumption on the changed list.
In particular a change to a powered or substituted correction is charged at its actual degree.

For \(a_n=b(n/M)\), integration of first differences gives \(\sum_n|\Delta^2 a_n|\le {\rm Var}(b')/M\) for the stated symbols.
Together with \(\sum|a_n|=O_b(M)\) this gives the two kernel bounds and a uniform integral by splitting at distance \(1/M\).
With \(b(t)=t\chi(t)\), multiplying convolution by \(-2M\) gives (6) even for complex \(f\).
For a pair of unit directions the two atoms are at their conjugates and have opposite signs.
Smoothing with the cutoff preserves the required coefficients and its angular derivative has norm \(O(M)\).
Translation through an arc of length at most \((\pi/2)|\zeta-\xi|\) gives the second bound, including coincident and antipodal points.
Thus the cost is at most \(A_0\min(1,M|\zeta-\xi|)\) for an absolute \(A_0\).
Use the empty corrections in (2) for the angular ratio.
For \(r\) deletions in total and any bijection of the equal remaining lengths, the sum in (3) is at least \((c_0K_*-r)/A_0\).
The claimed threshold leaves at least half the original lower bound.
This counts matched occurrences even at repeated directions and also rules out deleting everything within budget.

### Complex difference and radial comparison (lines 88–98 and 152–196)

The change \(C/D\) leaves cost at least \(c_0K_*/2>0\), so \(X/Y\) is nonconstant and \(X-Y\ne0\) for every allowed \(j\).
The full products have constant one and all substituted cyclotomic factors have zero mean log modulus.
Consequently \(M'=m(C)+m(D)+(j+k)\mu\), counting even the shared factors.
At the scaled radius the two individual log means \(m_s(X),m_s(Y)\) are nonnegative by centered Jensen.
The log maximum is bounded above and bounded below by either log modulus, so it is integrable even at simultaneous zeros.
Pointwise comparison off the finite singular set gives
\(\|f_s\|_1=2h_s-m_s(X)-m_s(Y)\le2h_s\).

After removing the phase \(e^{\mathrm i n\theta}\), the original and amplified scaled moments of one occurrence are \(e^{-|u|n}\) and \(e^{(s-|u-s|)n}\).
Their difference vanishes for \(u\le0\).
For \(0<u\le s\) the second exponent per \(n\) is \(u\), and for \(u\ge s\) it is \(2s-u\).
This gives exactly the minus sign, factor \(n\) and upper endpoint in (7), also at the crossing.
For \(v\le0\) convolve the probability of radius \(e^v\) with the multiplier \(Mt\chi(t)\).
For \(0<v\le s\) use \(Mt e^{Mv t}\chi(t)\) directly.
The norms are \(O(M)\) uniformly since \(0<Mv\le1\) in the latter case.
Translation supplies the phase and the denominator occurrences enter with negative sign.
The smoothed densities are finite Fourier sums continuous in the integration parameter on each piece, so the variation cost integrates to \(O(Mu)\) per exterior occurrence.
Summing uses exactly \(M'\) in positive depths, regardless of the total degree.
The scaled log term uses \(-2Mt e^t\chi(t)\) at \(t=n/M\), giving
\[
 c_0K_*/2\le A M(h_s+M'),\qquad h_s+M'\ge \frac{c_0}{8A}jL
\]
with absolute \(A\).

In [v27 (1)–(2)](../../claims/Yin_C_G0917_v27.md#statement) take its \(N=M\), its \(M=M'\), difference \(X-Y\), and one interval \([1,M+1)\).
The logarithmic derivative is regular at zero and the Taylor polynomial through \(M\) agrees modulo \(z^{M+1}\), including a possible zero polynomial.
Its degree is at most \(M\), the interval cost at most \(\log(M+1)\), and the extra term \(\log(2+M'+\log3)\) is \(O(1+M')\).
I checked the following features of the argument giving the absolute constant.

* The log Euclidean norm gives the pulled-back area divided by \(4\pi\) in the unit sphere metric, plus the minimum common orders as atoms.
  The weights \((v-s)_+\) and the central constant \(\tfrac12\log 2\) give v27 (5).
  The large power substitution preserves the required means and first coefficient, inserts a zero model and scales the model degrees and starting orders equally.
  It bounds the deep contribution by two since \(v\le2(v-1/4)\) there.
  For radius \(\rho=a/32\) the three-value count from \(4\rho\) to \(6\rho\) uses only zeros inside \(8E_C\), with bounded overlap at comparable depth.
  Integrating \(S'(r)/(S(r)-n)^2\gg1/r\) when the area exceeds the count gives an absolute additive cost.
  The zero-free disk normalization and Poisson ratios give \(R^\#\ll1/a\) on the uncharged rectangles.

* At \(a\ge8s\) the reflected disk factors cancel the logarithmic derivative poles, with mean loss at most \(M'\).
  The remaining analytic log derivative has mean modulus at most \(4h_s/(1-e^{2s-a/2})\) at the comparison radius.
  This yields v27 (8) even with boundary roots.
  The normalized triple has bounded entries, so agreement to order \(J\) gives \(2e^{-J(v-a/4)}\) for the difference.
  Reversing both model polynomials to the larger degree \(d'\) costs at most \(2ad'\) in mean.
  The harmonic loss at a retained point grows by at most \((5/3)^2\) from \(aJ/100\), leaving the decay in (12).

* For \(ad'<1\) the square-root estimate for sums of kernels of positive real part bounds the variation of the direction field and the cost of discards due to its derivative by \(O(\sqrt{ad'})\) per slab.
  With the zero model the direction term vanishes.
  The vector \((-\Re F,\Im F)\) has the correct signs in the cylinder coordinates, and the factor \(e^{-aJ/2}\le e^{-32}\) permits absorption.
  Opposite fluxes cancel on common sides within each band.
  The exceptional mean costs sum geometrically, and the remaining unit costs per scale fit the logarithmic length when the band is nonempty.
  The extra interval from substitution adds at most one more logarithmic overhead, with the height inside it absorbed using \(\log(1+\log(1+x))\le\epsilon x+O_\epsilon(1)\).
  Thus the endpoint estimate is uniform in coefficients, degrees, root separation and substitution length.

In particular \(h_s+M'\le B(1+M'+Z_{X-Y}+\log(M+1))\) for an absolute \(B\).
Put \(\kappa=c_0/(8AB)\).
Eventually \(1+\log(M+1)\le3L\) and \((j+k)\mu\le(3/2)jg^\alpha\le\kappa jL/4\).
Taking \(j\ge12/\kappa\) leaves at least \(\kappa jL/2\) in (4), also for sufficiently large fixed \(j\).
For \(G=z^q(c+\cdots)\), \(Z_G\) is the sum of the positive depths of its nonzero interior roots, with multiplicity.
It is zero for a monomial and is at most \(m(G)\) when \(|c|\ge1\).
Integrality gives this last condition for the difference.
An arbitrarily small nonzero complex \(c\) need not do so.
There is no use of \(m(C-D)\), and \(C=D\) is allowed.

### Selecting the power and accounting for all poles (lines 198–262)

Take the reflected, uncorrected real list at \(p=2\).
At \(n=2^a l\le M\) with \(l\) odd, a lift through \(z\mapsto z^{2^a}\) sends the \(l\)-th moment to the \(n\)-th.
Averaging a continuous test function over each fiber is a contraction in supremum norm, so variation cannot increase.
Only \(l\le M/2^a\) is used.
The moments of \(G_h\) are \(((-1)^l-1)s_{hl}\).
Thus the lift for \(2^ak\) minus that for \(2^aj\), divided by \(2j\), gives exactly \((s_{2^ajl}-s_{2^akl})/j\) on this class.
Taking near minimizers gives a sum of the two costs at least \(2c_0K_*\) for a successful \(a\).
Fix a power \(h\) of cost at least \(c_0K_*\) now.
Only \(j\) needs to satisfy the exponent bound.
For \(m_0=1\) the selected indices are odd and the choices are \(k,j\), including \(k=1\) if \(j=2\).
The one-label observation uses the inclusive count in (1), so a label exactly at the cutoff must also be counted when applying that hypothesis.

Distinct \(\beta_i^{2h}\) ensure simple roots \(x_i\) and exclude opposite roots since no \(x_i\) is zero.
Degree preservation gives this condition at every candidate power by the full embedding list.
Differentiation of \(F_h(z)F_h(-z)=F_{2h}(z^2)\) at \(x_i\) leaves \(F_h'(x_i)F_h(-x_i)=2x_iF_{2h}'(x_i^2)\).
This verifies both expressions in (8) and the analytic alternative for (9).

For every admissible \(U,E_0\) the retained \(U(x_i)\) are nonzero.
The retained pole coefficient is \(w_iU(-x_i)/U(x_i)\), including zero if the numerator cancels the pole.
At omitted roots the pole multiplicity is at most \(1+\operatorname{ord}_{x_i}U\).
At all other possible poles of the remainder it is at most the multiplicity in \(U\).
A monomial at zero cancels.
The ratio tends to \((-1)^{d+\deg U}\) at infinity and the partial fraction sum tends to zero.
Thus the reduced denominator of \(J\) has degree at most \(r=\deg U+|E_0|\) and its numerator has no larger degree.
This counts repeated zeros of \(U\), extra omissions, coincidences and cancellations without assuming simple omitted poles.

### The two integrations and the exponential bound (lines 264–304)

The inequality \(\max(1,|T|)\le(1+|C_0|)\max(1,|J|)\) and its reverse with \(T,J\) exchanged prove the pointwise part of (10).
For interior and boundary poles the common \(z^{-1}\) and reversal preserve modulus and measure.
For exterior poles the complex coefficient becomes \(-\rho_i/x_i\), of modulus at most \(|\rho_i|\).
Splitting after this change gives at most eight sums of total weight at most \(\sqrt2 S\).
Each nonempty \(H\) maps the disk to the right half-plane, so the positive branch at zero has \(\Re\sqrt H\ge |H|^{1/2}/\sqrt2\).
The mean value identity on smaller circles and Fatou's lemma for the nonnegative radial moduli give the asserted bound at radius one, ignoring only finitely many singular points.
Subadditivity and Cauchy–Schwarz over the groups give
\[
 \int |C_0|^{1/2}\,d\nu\le 2^{9/4}\sqrt S,\qquad
 \int\log(1+|C_0|)\,d\nu\le 2\log(1+2^{9/4}\sqrt S).
\]
The second inequality uses \(1+t\le(1+\sqrt t)^2\) and the tangent bound for the logarithm at the mean.
It also covers \(S=0\), without an \(L^1\) estimate on the partial fractions themselves.

For nonconstant \(J=P/Q\) the polynomial in \(z\) given by \(P-\zeta Q\) is nonzero for every phase, with degree at most \(r\) even at a leading cancellation.
At fixed \(z\), the mean in the **other** variable \(\zeta\) is \(\log\max(|P(z)|,|Q(z)|)\) for the first logarithm.
If \(P(z)=0\) remove the monomial in \(\zeta\), and if \(Q(z)=0\) the first logarithm is constant there for a reduced pair.
Equality of the two nonzero moduli gives an integrable circle zero.
The joint positive part is bounded for this pair.
The mean dominates the integrable \(\log|Q|\).
Thus the negative part has finite integral by subtracting this mean from the integral of the positive part in each fiber and applying Tonelli.
Absolute integrability permits the Fourier exchange, with no uniform bound on that particular integral needed.

For each phase, (5) puts the vector of the \(M\) derivative moments in \(r\) times the convex hull of zero and \((\omega z^{-n})_{n=1}^M\) for unit \(\omega,z\).
Finite combinations give measures of variation at most \(r\).
Conversely partitioning the circle and assigning each arc's complex mass to a point approximates any such vector with the same variation bound.
In real dimension \(2M\), affine dependence allows subtraction of a multiple of a zero-sum relation among positive weights until at least one vanishes.
Thus at most \(2M+1\) points suffice and the hull is the continuous image of a compact product with a simplex.
It contains the average by closed convexity, without choosing a measurable family of representing measures.
Subtracting \(\log|Q|\) gives cost at most \(2r\).
For a constant \(J\) the cost is zero, including the convention at zero.

Rotation by \(-1\) multiplies the \(n\)-th moment by \((-1)^n\) and preserves variation.
The rational identity \(T(-z)=1/T(z)\) therefore gives the same cost for the positive and negative parts of \(\log|T|\).
The change from \(G_h\) costs at most \(2\deg U\).
Using (6) on the difference of the positive parts gives, for an absolute \(A_1>0\),
\[
 c_0K_*\le 2\deg U+4r+A_1M(1+\log(1+S))
       \le 6r+A_1M(1+\log(1+S)).
\]
One may take \(c_1=c_0/12\) and \(c_2=c_0/(16A_1)\).
Then \(1+\log(1+S)\ge 2c_2jL\), which implies (9) once \(c_2jL\ge1+\log2\).
This holds uniformly even at \(j=2\) as \(g\to0\).
The conclusion in particular excludes omitting every nonzero contribution within the budget.

### Trace, index and scope of the product (lines 306–336)

For the algebraic assertion, \(\mathbb Q(x^2)\subseteq\mathbb Q(x)\) and both have degree \(d\).
The unit gives \(\prod|x_i|=1\) and \(F_h,F_{2h}\) equal the two monic minima up to signs, since their leading coefficients are \(\pm1\).
Writing \(F_h(z)=\sum a_m z^m\) gives
\[
 \omega=\frac{F_h(-x)-F_h(x)}{2x}
        =-\sum_{m\ {\rm odd}}a_m x^{m-1}\in O .
\]
If \(a_d\) is the leading coefficient, the Lagrange basis polynomial at \(x_i\) is \(F_h(z)/((z-x_i)F_h'(x_i))\).
Comparing the coefficient of degree \(d-1\) gives \(\operatorname{Tr}(V(x)/F_h'(x))=[z^{d-1}]\big(V\bmod F_h\big)/a_d\).
The remainder is integral for integral \(V\).
Apply this to each \(x\omega y\) with \(y\in O\) to get \(w_1\in2O^\vee\), in every signature.

Each absolute derivative product is the absolute discriminant by paired differences and the unit leading coefficient.
The power-basis change from \(1,x,\ldots,x^{d-1}\) to \(1,x^2,\ldots,x^{2(d-1)}\) has absolute determinant \(I_h\).
Evaluating both bases at the same embeddings and squaring the absolute Vandermonde quotient gives \(|\operatorname{disc}F_{2h}|=I_h^2|\operatorname{disc}F_h|\).
Multiplying (8) therefore gives both equalities in (11), with \(2^d\) and no maximal-order index.
The geometric mean is \(2I_h^{2/d}|\operatorname{disc} F_h|^{-1/d}\).
It gives no upper bound for the sum in (9).
Even at a fixed eligible input allowing degree one, taking \(U(z)=z-x_i+\epsilon\) and no omissions makes one summand arbitrarily large as nonzero \(\epsilon\to0\) avoiding the finitely many forbidden values.

All lists and products are finite at each input.
There is no uniform upper bound assumed on \(d\), on the lengths of the lists or cyclotomic products, or on coefficient lengths.
The moment dimension grows with \(M\), but the convexity argument charges variation alone.
The degree budgets and the depth, exponent, integrality and distinctness conditions remain as stated.
The lower bounds are necessary in the indicated regimes.
They supply no matching small upper bound, make no existence assertion about sequences with \(g\to0\), and give neither alternative of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).

### Source completeness and prior evidence

I found the evidence sufficient for the mathematical uses above.
The following source checks distinguish the established inputs from the local arguments.

* I checked Den09, arXiv:0905.0604v1, §1, pp. 1–2, Hay59, TIFR edition, Part I, §1.2, pp. 1–4, and ABR01, pp. 12–15, against the retained pages and the records below.
  I accept the probability normalization, the centered formula (1.2) with the initial monomial removed, and the disk kernel (1.15)–(1.16) with mass one in Proposition 1.20.
  The height wording in Den09 and the defective general display in Hay59 do not enter.
  Boundary logarithms and the complex Fourier signs were checked directly.
* I checked [Ked07, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) and accept the reduced-class prime count with uniform absolute error at \(\epsilon=1,\ A=100\) for the two replacements.
  The independent findings [R1726](Yin_R_G1726_v1.md#finding) and [R1727](Yin_R_G1727_v1.md#finding) cover the same fixed v128 and v129 arguments respectively.
  I compared their bindings and the fixed-parameter source uses after my checks.
  The v128 and v129 files I inspected were proof drafts, and these findings leave the respective assessment selections to their owners.
  The simultaneous approximation is the [EPF26, p. 8](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) box bound before multiplication by \(D!\).
  For [GK91, Theorem 2.2, p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8) I used the publisher-page inspection in [R1502](Yin_R_G1502_v1.md#finding) for attribution.
  I could not read the scanned formula independently.
  The direct increment calculation applies on the full interval with constant absolute second derivative \(2\lambda\).
* I used the inspection of Ahlfors, §21 (B₁), p. 181 and §26, pp. 188–189, recorded in [R1547](Yin_R_G1547_v1.md#finding) and [R1543](Yin_R_G1543_v1.md#finding).
  I could not reopen the original scan.
  I accept the normalized three-value inequality there for a nonconstant meromorphic map extending past the closed disk, with finite fibers, distinct interior preimages and multiplicities for area and boundary length.
  These conditions hold on the lifted disks, including poles by the reciprocal chart.
  I used R1547 only for the unchanged v27 proof of (2) and its inputs.
* For the limit and exchange of integrals I checked [Keh25, Lemma 3.50 and Remark 3.54, pp. 37–39](../../literature/pdf/Keh25.pdf#page=37).
  I use the first iterated equality on finite positive measures in either order, each variable with its own measure, avoiding the last printed differential.
  The nonnegative and absolutely integrable cases apply as detailed above.
  The affine-dependence step in lines 292–294 is the finite-dimensional Carathéodory theorem.
  I checked [D. P. Bertsekas, Appendix B, §1.2, Propositions 1.2.1(b) and 1.2.2, p. 472](https://www.mit.edu/~dimitrib/Appendix_B__NEW_ALG.pdf#page=6) for the nonempty compact set in \(\mathbb R^{2M}\).
  This supplies attribution for the argument proved in the candidate.
  For interpolation I used [DLMF §3.3(i), (3.3.1)–(3.3.2)](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) with \(d\) distinct complex nodes and degree at most \(d-1\).
* I compared the corresponding calculations and bindings in [R1522](Yin_R_G1522_v1.md#finding), [R1710](Yin_R_G1710_v1.md#finding), [R1713](Yin_R_G1713_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding), [R1702](Yin_R_G1702_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1326](Yin_R_G1326_v1.md#finding) and [R562 v1650](Yin_R_G0562_v1650.md#weighted-descent).
  The full products of v122 use reflection on the actual bases.
  The changed angular list in v130 has its own boundary logarithm.
  The integral-pair calculation of v26 and the partial fraction calculation inside C147 v73 are used only through the individual identities verified here.
  The determinant estimate of [v127](../../claims/Yin_C_G0917_v127.md#statement), compared with [R1714](Yin_R_G1714_v1.md#finding), supplies context only.
  [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) is a self-review of C231.
  I checked the order identity independently at the specified exponent.

I did not re-audit the original external proofs or perform proof-assistant verification.
This review covers the fixed v130 mathematics and the interfaces indicated below, without certifying later applications, an effective smallness threshold or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v130 data](../../claims/Yin_C_G0917_v130.md#data) | All finite hypotheses (1), normalization, examples, prime-power range and dependence of constants. |
| [Finding](#finding) | [v130 moments](../../claims/Yin_C_G0917_v130.md#moments) | Complex measures, signs, all positive indices through the cutoff, feasibility and subadditivity. |
| [Finding](#finding) | [v130 corrections](../../claims/Yin_C_G0917_v130.md#corrections) | Both original and angular products, every divisor, substitution, exponent and independent choice. |
| [Finding](#finding) | [v130 statement](../../claims/Yin_C_G0917_v130.md#statement) | All assertions (2)–(4), rational changes, deletions, actual degree costs, nonvanishing, first coefficient and integral specialization. |
| [Finding](#finding) | [v130 linear factors](../../claims/Yin_C_G0917_v130.md#linear) | (5)–(6), reflection, boundary limits, inverse changes, uniform kernels, displacement and matching. |
| [Finding](#finding) | [v130 inversion](../../claims/Yin_C_G0917_v130.md#inversion) | Both power lists, exact coefficients after substitution, all surviving denominators and scaling into v129. |
| [Finding](#finding) | [v130 difference](../../claims/Yin_C_G0917_v130.md#determinant) | Complete complex pairs, (7), radial integration, v27 endpoint and both absorptions proving (4). |
| [Finding](#finding) | [v130 residue statement](../../claims/Yin_C_G0917_v130.md#residues) | (8)–(9), both hypothesis sets, order of choices, all multipliers and omissions, one-label case. |
| [Finding](#finding) | [v130 selection](../../claims/Yin_C_G0917_v130.md#rotation) | Class lift, signs and factor \(2j\), candidate exponents, simplicity and derivative identity. |
| [Finding](#finding) | [v130 omitted poles](../../claims/Yin_C_G0917_v130.md#tails) | All poles and degrees, (10), both orientations, joint integrability, convex hull, rotation, constants and exponential conclusion. |
| [Finding](#finding) | [v130 arithmetic](../../claims/Yin_C_G0917_v130.md#order) | Common field, integrality, trace dual, both equalities in (11), geometric mean, uniformity and limits. |
| [Finding](#finding) | [v129 data](../../claims/Yin_C_G0917_v129.md#data) | Exact list, two projections, finite arithmetic and identical parameters at (1). |
| [Finding](#finding) | [v129 class constraints](../../claims/Yin_C_G0917_v129.md#valuation-norm) | Congruence (2), full valuation, free frequencies, real list and complex measures. |
| [Finding](#finding) | [v129 estimate](../../claims/Yin_C_G0917_v129.md#statement) | (3) at the single endpoint for both projections, simultaneous choices and selection before omissions. |
| [Finding](#finding) | [v129 phases](../../claims/Yin_C_G0917_v129.md#phases) | Shifts, divisor truncation, exact quadratic coefficient and errors (4)–(6) for the required lists. |
| [Finding](#finding) | [v129 rectangle](../../claims/Yin_C_G0917_v129.md#rectangle) | Selection and enlargement of the prime rectangle, (7)–(8), lengths and valuations. |
| [Finding](#finding) | [v129 separation](../../claims/Yin_C_G0917_v129.md#separation) | Exact polynomial factors, repeated bases, intersections and difference bounds for (9). |
| [Finding](#finding) | [v129 cancellation](../../claims/Yin_C_G0917_v129.md#cancellation) | (10) with arbitrary separate bounded factors, real twist and uniform power saving. |
| [Finding](#finding) | [v129 inversion](../../claims/Yin_C_G0917_v129.md#inversion) | All terms of (11), extension, absolute exponential series, integrality and contradiction (12). |
| [Finding](#finding) | [v129 uniformity](../../claims/Yin_C_G0917_v129.md#scope) | Fixed subsequence outputs versus varying auxiliary data and parameter-only constants. |
| [Finding](#finding) | [v128 data](../../claims/Yin_C_G0917_v128.md#data) | Phase and length hypotheses of the prime-pair input to v129. |
| [Finding](#finding) | [v128 prime pairs](../../claims/Yin_C_G0917_v128.md#statement) | (2), fixed multiplier, valuation, margin and simultaneous lower count along a subsequence. |
| [Finding](#finding) | [v128 averages](../../claims/Yin_C_G0917_v128.md#prime-averages) | Counts, exclusions, continuous weights and tests in (3)–(4). |
| [Finding](#finding) | [v128 large denominators](../../claims/Yin_C_G0917_v128.md#minor) | Spacing and normalized estimates (5). |
| [Finding](#finding) | [v128 small denominators](../../claims/Yin_C_G0917_v128.md#major) | Cumulative errors, two replacements, unit sums and oscillatory integral. |
| [Finding](#finding) | [v128 amplitudes](../../claims/Yin_C_G0917_v128.md#plateaux) | Uniform limits on the smaller interval, including ties. |
| [Finding](#finding) | [v128 phase groups](../../claims/Yin_C_G0917_v128.md#groups) | Rational offsets, residuals and uniform complex ratios for (8). |
| [Finding](#finding) | [v128 selection](../../claims/Yin_C_G0917_v128.md#valuation) | Both prime regimes, multiplicities and mean square on a common rectangle. |
| [Finding](#finding) | [v27 radial estimate](../../claims/Yin_C_G0917_v27.md#statement) | Definitions and (1)–(2) for the actual one-interval comparison over the complex numbers. |
| [Finding](#finding) | [v27 area](../../claims/Yin_C_G0917_v27.md#area) | Jensen weights, substitution, disk counts and derivative bound used in (2). |
| [Finding](#finding) | [v27 logarithmic mean](../../claims/Yin_C_G0917_v27.md#logarithm) | Scaled disk factors, singularities and mean loss. |
| [Finding](#finding) | [v27 comparison](../../claims/Yin_C_G0917_v27.md#normalized) | Order of agreement, normalized triple, exceptional rectangles and relative error. |
| [Finding](#finding) | [v27 direction](../../claims/Yin_C_G0917_v27.md#direction) | Fractional moment, variation, absorption and integration over each band. |
| [Finding](#finding) | [v27 summation](../../claims/Yin_C_G0917_v27.md#sum) | Uniform summation and return from substitution for (2) only. |
| [Finding](#finding) | [v24 center](../../claims/Yin_C_G0917_v24.md#area) | Central value, common atoms and large power substitution for v27. |
| [Finding](#finding) | [v20 disk inequality](../../claims/Yin_C_G0917_v20.md#ahlfors) | Metric and three-value count (6)–(7) on lifted disks, using enlargement by \(3/2\). |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion for the reversal only. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Factorwise (2)–(4), with complex coefficients and changed weight verified directly. |
| [Finding](#finding) | [v113 weights](../../claims/Yin_C_G0917_v113.md#weights) | Kernel bound by second differences only. |
| [Finding](#finding) | [v122 products](../../claims/Yin_C_G0917_v122.md#products) | Prime-power case of (7) and the binomial calculation only. |
| [Finding](#finding) | [v127 context](../../claims/Yin_C_G0917_v127.md#statement) | Independent powers in the introductory comparison only. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite signed coordinates and boundary coefficients, including order one. |
| [Finding](#finding) | [C147 v73](../../claims/Yin_C_G0147_v73.md#rate) | General complex partial fractions inside the proof of (4), at exponent one half. |
| [Finding](#finding) | [C904 v31](../../claims/Yin_C_G0904_v31.md#arithmetic) | Power-basis interpolation and trace dual in arbitrary signature. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Full-degree order identity (3) for \(x\) and exponent two. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and Haar probability in one variable. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, multiplicities, circle zeros and the first coefficient after removing a monomial. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, positivity, harmonic reproduction and mass one. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 for prime counts in reduced classes at both scales of v128. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison of unrestricted quantifiers only, without a completion finding. |
