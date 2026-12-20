---
author: Yin
---

# Independent review of the squarefree product and the optimizing measure in C147 v276

## Finding

At 2026-12-20T22:20 UTC I found both theorems of [C147 v276](../../claims/Yin_C_G0147_v276.md#statement) supported, including eventual finiteness and both errors in (1) for every allowed family.
I found no mathematical gap or unresolved source dependency at the stated scope.
I reviewed the entire 324-line working file with SHA-256 `C58849C5F054774CDDC9E98BE1B102C415A09E0858AF8FCE7D82679415061CAA` before any later decision.

I reviewed for Sheng Yin in a fresh isolated Codex context outside the development and repair of the argument.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before reading prior assessments or review conclusions.
I then compared the relevant decisions, findings, bindings and source records with the uses below.

### The scaled hypothesis and the strict threshold

Full degree makes each powered conjugate list simple and complete, so \(m(P_n)=n\mu\) in the total logarithmic convention.
These positive measures distinguish the monic irreducibles, including the base.
The bound \(\binom dj e^\mu\) for the coefficient of degree \(d-j\) precludes bounded degrees along a sequence with positive \(\mu\to0\).
With \(r=\beta\log d/\log\log d\) the hypothesis gives \(r\to3c\) and
\[
 L=3\log\log d-3\log\log\log d-3\log r\sim3\log\log d.
\]
Thus \(\log d\sim cM\).
In v268 (8) the leading term exhausts this bound since \(\delta\le\log d\), the arithmetic remainder is nonnegative and \(N\to3/2\).
Consequently \(\delta/M\to c\) and \(E(\nu_1+\sum_p c_p\nu_p)=o(dM)\) at exactly \(v=\mu/(dL)\).
This uses the energy before the restriction to short traces.

For each fixed polynomial, \(\deg J<aW\) gives \(\lceil aW\rceil\) free coefficients even at integral \(aW\).
The lattice limit in v274 precedes the limit along the sequence.
In its notation \(1-U(q)\) vanishes through \(q=b/L\) and equals \(w(qL)/W\) above it.
The convergence of \(\delta/M\) puts us in (3) of v274, so \(s>b\) eventually and \(w/W\to1-4t^2>0\).
Integrating \(1-U\) from zero to the fixed \(y\) gives \(C_s/(WL)\), and \(\int_0^y f=1/3-4t^3/3\), proving (3) here.
In v255 the degree allowance is \(d+W=dx\), and its contact constant is \(a_s\).
There \(C_s=w(s-a_s)-E(\lambda)/2\) and the equality on every positive coordinate gives the base integral in (4).
The bound \(0\le a_s\le s\) gives \(E(\lambda)=O(WL)=O(dM)\).

For v274 (6), reduction of the powered roots gives \(P_p\equiv P\bmod p\), and the nonzero norm at \(\alpha\) gives the factor \(p^d\) in the resultant.
The determinant expressing the powered basis in the original power basis is a nonzero integer, and squaring its absolute value gives the discriminant ratio in C231 (3).
Thus \(\delta_p\le\delta\).
The order-\(k\) Taylor coefficient at each root of \(P_p\) contributes \(P_p'\) to power \(k\) without a factorial.
The remaining coprime factor has nonzero integral norm.
After division by \(ad\), the binomial bound combines with the discriminant to give \(u\delta_p+u\log(\mathrm e x/u)\) for \(u=k/a\), with value zero at \(u=0\).
Subtracting \(Lu\) from the second term leaves a maximum \(xe^{-L}\).
Since \(\delta>0\) eventually and \(xp\mu/L=Ap/Z\), this gives precisely the candidate's \(g_p\) for the separate strict infima.
No common minimizing witness is required.

I also checked the limiting case of v274 (3) from its underlying bounds.
At fixed \(P\) the divided derivative block in v254 has absolute determinant \(|\operatorname{disc}P|^{a^2/2}\), and monicity gives integral free coordinates for the kernel.
The limiting row bound uses \(\int_0^1 u\log(\mathrm e dx/u)\,du=\tfrac12\log(dx)+\tfrac34\), so v274 (10) gives \(\limsup\int U\le c/(2A)=1/3\).
Equations (7)–(8) there give \(\liminf U(q)\ge f(q)\) at each fixed \(q\ge0\).
Domination of \((f-U)_+\) by \(f\) and \(\int f=1/3\) force convergence in integral absolute error.
Monotonicity then gives uniform convergence by interval averages and continuity of \(f\), using \(U(0)=1\) and the tail bound by \(U(1)\).
At each fixed \(0\le q<1/6\) the normalized prime lower sum tends to a value strictly above one, excluding strict witnesses, while \(U(q)<1\) eventually at every fixed \(q>1/6\).
This verifies the threshold limit without interchanging lattice and sequence limits.

For fixed endpoints the rescaled counting measure with mass \(\beta^2\) at each \(p/Z\) tends on bounded intervals to \((3/2)\,dz\), since \(\log Z\sim2L/3\).
Beyond \(KZ\) with \(K>2/A\), the function \((\log p)/L-Ap/Z\) is eventually decreasing and negative.
On the remaining interval the scaled weights \(g_p/\beta\) are bounded and converge to \((t-Az)_+/c\) uniformly away from zero.
The rescaled cost below any fixed small positive endpoint is bounded in upper limit by a constant times that endpoint.
This proves the absolute difference estimate in (5), also for \(t=0\).
Using \(p\mu/L=\beta p/Z\), \(c^3=1/12\) and \(A=3c/2\), I obtain
\[
 \beta\sum_p g_p\to4At^2,\qquad
 \sum_p g_p^2\to\frac{t^3}{2Ac^2}=4t^3,\qquad
 \frac{m_g}{L}\to\frac{t^3}{4cA^2}=h.
\]
These give \(W_g=w+o(W)\) and the last limit in (5) since \(d\delta/(2WL)\to1/3\).

### The energy comparison

The smoothed root potential has unchanged circle mean.
The identity \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\) for \(r=e^{-u}\) bounds its decrease by \(u/2\) per root.
The positive and negative parts of the change therefore each have arclength integral at most \(nu/2\) for the polynomial.
Pairing with \(0\le\lambda\le D\sigma\) gives (6) with the stated factor \(1/2\).
A zero root contributes zero and a boundary logarithm is integrable.
Positive damping makes the Fourier expansion absolutely convergent at each input, with the negative of the real scalar product as the potential term.

Each positive \(g_p\) forces exact contact, so summing the integrals in (4) and the prime contacts replaces \(W\) by \(W-d\sum g_p=W_g\).
The accumulated error in (7) is at most \(D m_g/(2L)=O(D)=o(dM)\).
For the weights \(1,g_p\), v268 (7) applies since \(pv=O(\beta/d)\) on the support.
Its two discarded error scales after division by \(d\) are \(O(L)(1+\sum g_p^2)\) and \(T_g m_g/L=O(1/\beta)\), both \(o(M)\).
At positive coordinates
\[
 \sum_p g_p\log p=(\delta+L)\sum_p g_p^2+
       (s+xe^{-L})\sum_p g_p+x(m_g-\mu).
\]
Using \(d(T_g-x)=-W_g\) gives the first line of (8), since \(x\mu\) and \(xe^{-L}\sum g_p\) are \(o(M)\).
The difference from the second line is
\[
 d\delta(1-\sum g_p^2)-2sW+2C_s+2(w-W_g)(m_g-s)=o(dM)
\]
by (3) and (5).

Let \(B_\Theta=2w(s-m_g)-2C_s\).
Equations (4) and (7) give \(E(\lambda+\Theta)+[B_\Theta-E(\Theta)]=2(w-W_g)(s-a_s)+o(dM)\).
The first summand is nonnegative and (8) bounds the second below by \(-o(dM)\).
Both are therefore \(o(dM)\).
The reverse triangle inequality for the Fourier norms gives \(|E(\lambda)-E(\Theta)|=o(dM)\), since both squared norms are \(O(dM)\).
This forces \(2w(a_s-m_g)=o(dM)\), enough for the asserted price because \(w\asymp d/\beta\) at fixed \(y>1/6\).

For either nonnegative part \(b_p\) of \(g_p-h_p(y)\), v268 (5)–(6) bound the energy divided by \(d\) by
\[
 O(M)\sum b_p^2+O(1)\Big(\sum b_p\Big)\Big(\sum b_p p\mu\Big)=o(M).
\]
Indeed the three sums are \(o(1),o(1/\beta),o(L)\) by (5) and the support bound.
This use needs neither a base weight nor an estimate on a signed sum of resultants.
Subtracting the full weighted orbit from \(\lambda+\Theta\) and removing this error gives (2).
The identity \(T=1/(2A)=(2/3)^{2/3}\) and \(A/c=3/2\) give the original prime weights at \(1/6\).
Hence \(k_p\ge0\) with support in \(p\le TZ\).
The same integrals at \(t=1/2\) and at \(t\) give \(w'=w+o(W)\) and (9) separately, as the Fourier norm omits mass.

### Arbitrary products and common prime factors

Primitivity and positive leading coefficients make distinct members of the upper family nonassociate over the rationals.
Each irreducible is separable in characteristic zero, so every finite subproduct has distinct roots.
In v259 (12) the diagonal costs \(n\log(1/(1-e^{-2/n}))\) at damping \(1/n\).
The ordered off-diagonal distances give the absolute discriminant divided by the leading coefficient to power \(2n-2\).
The leading factor is thus included in \(2(n-1)m_0\).
The discriminant is a nonzero integer by the Sylvester determinant calculation in v225, with value one in degree one.
Dividing by \(n^2\) gives (10), using \(1-e^{-2/n}\ge1/(2n)\).
The test excesses lie in \([0,n_R\epsilon_d L]\) individually, hence sum to at most \(n\epsilon_d L\) for any such product.
The error from (6) is \(D/2\) for the entire product.
This proves (11) without a dependence on the number of factors.

For \(n\ge c_0d/\beta^2\) set \(q=\beta L/d\).
The decreasing function \((\log(2n)+1)/n\) is \(O(q)\) already at the lower endpoint since \(\log d\sim cM\).
Then \(u=m_0/n\ge0\) satisfies \(u\ll q+\sqrt{q(u+q)}\) by (10)–(11) and \(E(\lambda)/w^2=O(q)\).
Dividing by \(q\) bounds \(u/q\), so \(E(\xi)=O(q)\) with no upper bound on \(n\).
The pairing error in (12) is at most \(\sqrt{o(dM)O(q)}=o(L)\).
The mass error is \(o(W)O(q)=o(L)\), while \(D/n=O(\beta)\) and \(\epsilon_d L=o(L)\).
All bounds hold uniformly in the chosen subset for fixed \(c_0,y\).

For coprime \(R,P_p\) the reflected distance comparison is an equality across the circle and follows on the same side from \((1-|z|^2)(1-|z'|^2)\ge0\) at the reflected points.
It includes boundary and zero roots.
Thus only the rootwise inequality of v229 is needed, independently of its nonreciprocal setting.
For \(u=pv+1/n\), summing the damped inequality over the \(dn_R\) pairs gives
\[
 \langle\nu_p,\omega_{R,1/n}\rangle_E
 \le d m(R)+n_R p\mu-\log|\operatorname{Res}(P_p,R)|+dn_Ru/2.
\]
The term \(d\log|\operatorname{lc}R|\) cancels against the leading factor in the resultant, which is a nonzero integer.

For \(R=P_p\) the two damping factors give exactly the squared norm at damping \(u/2\).
Here \(du=O(\beta)+O(\beta^2)\) and \(u\ge v\), so the logarithmic diagonal is bounded per root by \(\log(2/v)=\log d+O(L)\).
The power index inequality leaves at most \(\delta+O(L)\) per root after subtracting the log discriminant per root.
The term \(2(d-1)p\mu\) in v259 (12) leaves a loss at most \(dp\mu\) after subtraction of \(d m(P_p)\).
The summed damping cost in (13) is bounded by a constant times \(\sum k_p p\mu/L+w'/n=O(1)\).
Distinct shared prime minima occupy at most \(n\) degrees, so their additional cost divided by \(n\) is at most \(\delta\max_{P_p\mid J}k_p+O(\beta L)\).
This proves (13), including the empty maximum.

Together (12) and (13) require \(\delta\max_{P_p\mid J}k_p/L\ge y-1/6-o(1)\).
Outside \(p/Z\le z_0+\epsilon\), the upper limit is at most \((1/2-t-A\epsilon)_+\) by \(k_p\le c_p\).
For \(1/6<y\le2/3\) the required lower limit is \(1/2-t>0\), and for \(y>2/3\) it exceeds \(1/2\).
There is a strict contradiction for each fixed \(\epsilon>0\), including at \(y=2/3\).
If the total outside degree failed to be \(o(d/\beta^2)\), finite subsets would meet the lower bound along a subsequence for some \(c_0>0\), even in an infinite family.
This also gives eventual finiteness since the inside prime list is finite.

### The two errors and the limits of the conclusion

On compact subintervals of \((0,z_0)\), v274 (6) is eventually strictly positive uniformly.
Thus every allowed family contains those primes.
The rescaled prime count costs \(O(\epsilon)\) in upper limit in the remaining intervals at zero and the cutoff.
Taking the sequence limit first and then \(\epsilon\downarrow0\) gives (1) for degree, also when the interior interval is empty.

For any nonempty subproduct of the extra factors put \(\theta=n\beta^2/d\) and \(H=m_0/M\).
Here \(\theta=o(1)\) uniformly by the degree bound for all members of the upper family outside \(\mathcal P_y\), and \(\log(2n)+1=O(M)\).
Dividing the last estimate in the proof by \(wM\) gives
\[
 H\ll \theta+M^{-1}+\sqrt{\theta(1+H)}.
\]
Absorbing the term proportional to \(\sqrt{\theta H}\) gives \(H=O(\theta+\sqrt\theta+M^{-1})=o(1)\), independently of the factors or their leading coefficients.
The empty product has total logarithmic measure zero.
The missing prime minima number \(o(\beta^{-2})\) and each has measure at most \(z_0\beta L\).
This gives the second part of (1).
The prime count and first moment on \([0,z_0]\) yield \(3z_0/2\) and \(3z_0^2/4\) because \(p\mu/M=\beta^2 p/Z\).
Additivity transfers both limits to \(B\).

### Reliance and scope

The seven recorded review digests for C147 v225, v229, v254, v255, v259, v268 and v274 match the current file prefixes through lines 605, 354, 432, 400, 363, 278 and 308 respectively.
I used the prior independent checks only at the interfaces below and verified the application to v276 separately.
R515 is a self-review, and I checked the powered lists and order index directly.
The recorded source inspections suffice for the stated uses.
I did not re-audit the original publications or the full proofs of all earlier claims.
The strategy reference is provenance only and was outside the isolated inputs.

The argument fixes \(y>1/6\) before the sequence limit and imposes no rate on the common \(\epsilon_d\to0\).
It gives necessary conditions on a hypothetical sequence, without proving existence or exclusion of such a sequence or uniformity down to the varying first minimum.
This is a key-step review only and makes no adoption or completion decision for either alternative of the unrestricted Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0147_v276.md#origin) | Opening claims and mathematical comparison with weighted multiplicities only. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v276.md#statement) | Full sequence hypotheses, normalizations, strict infima, family quantifiers, finiteness, both estimates in (1) and the two limits. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v276.md#measure) | All measures, damping, positive frequencies, fixed height, both limits in (2), support and mass. |
| [Finding](#finding) | [Energy comparison](../../claims/Yin_C_G0147_v276.md#proof) | Equations (3)–(9), the truncated prime sums, exact contact, all remainders, equality in the energy bound and the signed difference. |
| [Finding](#finding) | [Product test](../../claims/Yin_C_G0147_v276.md#test) | Equations (10)–(11) for every finite nonempty subset and (12) uniformly for \(n\ge c_0d/\beta^2\) at each fixed \(c_0>0\). |
| [Finding](#finding) | [Shared prime minima](../../claims/Yin_C_G0147_v276.md#collision) | Both pair estimates, the weighted cost in (13), the strict margin for every fixed positive cutoff increment and the finite subset argument. |
| [Finding](#finding) | [Degree and total measure](../../claims/Yin_C_G0147_v276.md#finish) | Endpoint intervals, all subproducts of extra factors, missing primes, empty products and the two constants. |
| [Finding](#finding) | [Limitation](../../claims/Yin_C_G0147_v276.md#scope) | Fixed height above the limiting first price and the remaining unrestricted problem. |
| [Finding](#finding) | [C147 v274 distribution](../../claims/Yin_C_G0147_v274.md#statement) | The same strict lattice, \(U\), the variable \(\delta/M\) and (3) with the lattice limit taken first. |
| [Finding](#finding) | [C147 v274 multiplicities](../../claims/Yin_C_G0147_v274.md#factors) | Equation (4) as the motivating weighted estimate and the prime weights at \(1/6\) only. |
| [Finding](#finding) | [C147 v274 Taylor estimate](../../claims/Yin_C_G0147_v274.md#proof) | Equation (6) at every prime, including zero order and the sign of the discriminant term. |
| [Finding](#finding) | [C147 v274 prime sums](../../claims/Yin_C_G0147_v274.md#density) | Scale, tails at zero and infinity, absolute error in (9) and the role of the covolume bound (10). |
| [Finding](#finding) | [C147 v274 limiting case](../../claims/Yin_C_G0147_v274.md#stability) | The implication from \(9/4\) to \(\delta/M\to c\), uniform rank convergence and \(b/L\to1/6\). |
| [Finding](#finding) | [C147 v268 weights](../../claims/Yin_C_G0147_v268.md#statement) | Full power degree, total measure, damping parameters and the original nonnegative weights. |
| [Finding](#finding) | [C147 v268 orbit estimates](../../claims/Yin_C_G0147_v268.md#proof) | Equations (5)–(7) for positive weights and the separate diagonal and mixed bounds for each sign part. |
| [Finding](#finding) | [C147 v268 leading constant](../../claims/Yin_C_G0147_v268.md#primes) | The prime sums and the full energy remainder in (8) before the trace estimate. |
| [Finding](#finding) | [C147 v268 equality](../../claims/Yin_C_G0147_v268.md#scale) | Conversion to \(cM\), the discriminant deficit and the vanishing energy of the original orbit sum. |
| [Finding](#finding) | [C147 v255 setup](../../claims/Yin_C_G0147_v255.md#statement) | Same degree allowance, coefficient norm, strict threshold, integrated rank and minimizing pair. |
| [Finding](#finding) | [C147 v255 tests](../../claims/Yin_C_G0147_v255.md#two-sided) | Equation (5) for the mass, density, charge, lower tests and equality at positive multiplicities. |
| [Finding](#finding) | [C147 v255 potentials](../../claims/Yin_C_G0147_v255.md#density) | Reflected Poisson representation including boundary atoms and the sharp density bound. |
| [Finding](#finding) | [C147 v255 contacts](../../claims/Yin_C_G0147_v255.md#derivative) | Variation at the prescribed weights, (12)–(13) and the count identity giving (4) here. |
| [Finding](#finding) | [C147 v255 minimizer](../../claims/Yin_C_G0147_v255.md#minimum) | The count optimizer identified by equality in (14) for the stated pair. |
| [Finding](#finding) | [C147 v259 discriminant](../../claims/Yin_C_G0147_v259.md#product) | Equation (12) at both damping scales and the mean-zero smoothing bound, with applicability checked for arbitrary squarefree integral products. |
| [Finding](#finding) | [C147 v229 distances](../../claims/Yin_C_G0147_v229.md#upper) | The pointwise inequality in (6) and leading coefficients only, with the reciprocal and boundary cases checked directly. |
| [Finding](#finding) | [C231 powers](../../claims/Yin_C_G0231_v1.md#statement) | Part A for the powered conjugate lists, with distinctness here also following from the measures. |
| [Finding](#finding) | [C231 order index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equations (1)–(3) with both orders of rank \(d\), giving the direction of the discriminant bound. |
| [Finding](#finding) | [C147 v225 prime step](../../claims/Yin_C_G0147_v225.md#proof) | Equation (9) at levels zero and one as used in v274 and v268. |
| [Finding](#finding) | [C147 v225 ordered distances](../../claims/Yin_C_G0147_v225.md#discriminant) | Equation (21), radial loss, integral discriminant for nonmonic products and degree one. |
| [Finding](#finding) | [C147 v254 lattice](../../claims/Yin_C_G0147_v254.md#statement) | Strict degree, rank and common multiplicities underlying v255 and v274. |
| [Finding](#finding) | [C147 v254 rank](../../claims/Yin_C_G0147_v254.md#energy) | Equation (3) at fixed polynomial and allowance, with the strict endpoint. |
| [Finding](#finding) | [C147 v254 count](../../claims/Yin_C_G0147_v254.md#count) | Equation (4) for the maximizer used in v255. |
| [Finding](#finding) | [C147 v254 attainment](../../claims/Yin_C_G0147_v254.md#maximum) | Strict witnesses and the limiting count at prescribed multiplicities. |
| [Finding](#finding) | [C147 v254 determinant](../../claims/Yin_C_G0147_v254.md#upper) | Divided derivative rows, monic kernel basis and volume estimate used in v274 independently of a tower. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total natural logarithm with multiplicities and leading coefficient, excluding the height convention. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007 Theorem 4 at statement depth for modulus one and fixed rescaled endpoints, with no effective threshold. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Electronic edition, Part I, Section 1.2, centered (1.2) with monomials removed and integrable circle zeros. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2, absolute resultant with both leading factors and coefficient length only. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Preprint v2, Section 9, polynomial discriminant convention in degree at least two. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded disk mass and continuous harmonic reproduction on printed pages 12–15, with the boundary logarithms treated separately. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | Definition and Theorem 1.3 at statement depth in the lattice span for the earlier rank and volume comparison. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Printed pages 416–417, Lemma 4 and its recorded divided derivative normalization in the determinant bound of v274. |
| [Finding](#finding) | [R2096](Yin_R_G2096_v1.md#finding) | Independent review of v274 (3), (6), the prime limits, determinant and stability argument. |
| [Finding](#finding) | [R2092](Yin_R_G2092_v1.md#finding) | Independent review of v268 (5)–(8), the equality scale and the prime number theorem at modulus one. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent review of the count pair, density, contacts and energy identities in v255. |
| [Finding](#finding) | [R2081](Yin_R_G2081_v1.md#finding) | Independent review of v259 (12) and smoothing for distinct factors, without use of the separate estimate (16). |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent review of v229 (6) within its original hypotheses. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed C231 argument for the powered conjugates and the determinant of the order inclusion only. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent review of v225 (9) and (21) for the prime and discriminant inputs. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent review of the rank, count, attainment and determinant interfaces of v254. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted alternatives and separate key-step and full-chain reviews as scope only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the individual Task and the unchanged mathematical objective only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure on all nonzero integer polynomials and the completion boundary as scope only. |
