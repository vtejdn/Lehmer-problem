---
author: Yin
---

# Independent review of the two support sizes in sparse rational approximation

## Finding

I found no mathematical gap in (1), (2), (13) or the stated consequences of [C917 v243](../../claims/Yin_C_G0917_v243.md#statement).
The constants in the finite estimates are absolute, including when both supports grow, the weights approach zero or the degree exceeds the order of contact by an arbitrary factor.
The record estimate is a necessary condition on a presentation under its stated budgets.
The argument supplies no construction of presentations violating that condition.
This finding concerns the intermediate claim only and makes no Claim or Task decision.

At 2026-12-27T14:01 UTC I reviewed the entire working candidate for Sheng Yin as a separate Codex agent in a fresh isolated context.
I had no role in proof development or repair.
The file had 389 lines and 20,998 bytes with SHA-256 `F7E82049F79AE6B8CB87E7EBF16D684F1CC1713BB8CDD977AB171424806B974E`.
I received the fixed input, the scope and the questions to test, including notice that the two ray estimates had recorded reviews.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories withheld.
I then checked the applicable decisions, source evidence and earlier findings at the interfaces below.
I used no development dialogue, author defense, drafts, profiles or coordination lists.

### Normalization and the denominator gap

For each entry the logarithm of the modulus of its leading coefficient plus the sum of all root log moduli is zero.
Subtracting this identity from the circle formula leaves precisely the interior depths with multiplicity.
Boundary singularities are integrable, and all boundary equalities may omit the finitely many root angles.
The absolute weights in \(M,V\) count occurrences, while \(B_*\) counts each interior location once.

The germ has an inverse at zero and the contact forces \(A(0)=B(0)\ne0\).
Multiplication of the error by \(-G^{-1}\) interchanges the supports, and reversing both signs in every resultant pair preserves its absolute contribution.
Thus I can use \(p\ge q\), so \(s\le2p\).
The \(q\) intervals ending at successive occupied denominator positions and finally at \(N\) have total length \(N\).
The selected interval ends at \(n\), and truncation modulo \(z^n\) leaves the denominator of degree \(m=n-g\) and a nonempty numerator support \(I\) of size \(r\le p\).
The numerator can occupy degree \(n-1\).
The original \(p,q,N,D\) remain available for the estimates.

The Euler operator acts diagonally and preserves every Taylor ideal.
The product of its \(r\) shifts kills the truncated numerator, and division by the unit \(G\) leaves vanishing order at least \(n\).
Conjugation by \(G\) replaces each shift by \(\partial+R-\ell\), proving rationality and independence from branch constants.
At a multiple root the logarithmic derivative still has at most a simple pole, so each operation increases the order by at most one.
This includes the cases \(N=1\), \(q=1\), \(r=1\) and \(J\equiv0\).

### The common circle and high derivatives

For \(|z|=\rho\) and \(|\alpha|<\rho\) the conjugate of \(\mathcal K(\bar\alpha z/\rho^2)\) equals \(\mathcal K(\alpha/z)\).
The outside root uses \(z/\alpha\) with the opposite kernel sign.
Grouping the two sides separately for each weight sign leaves at most four positive real part functions and a constant.
Each nonempty group has central mass at most \(V/D\) after scaling.
The square root has argument in \((-\pi/4,\pi/4)\), so its harmonic real part controls the mean of the square root of the modulus.
Subadditivity proves (4) independently of both the number of roots and the smallest weight.

For the local radius \(h\) in (5), \(Nh<v<1/8\) puts a lift within \(4v/N\) of \(w_0\).
Its depth exceeds \(1/(2N)\), so at most \(2NB_*\) locations contribute arcs of length at most \(8v/N\) each on the circle.
Integrating the tail of \(\log(1/(Nh))\) starting at \(\log 8\) gives \(O(1+\log(1+B_*))\), also for no interior roots.
The larger disk defining \(Z\) stays at positive depths.
Averaging over the angle first for each displacement uses (4) except on a planar null set of displacements, giving \(\int Z\,d\nu=O(1)\).
The singularities of the half power at simple poles are locally integrable.

Every radius \(h\) disk centered within \(h\) of \(w_0\) stays within \(2h\le1/(4N)\) and avoids the poles by the factor four in the distance cutoff.
For a nonzero center value the centered Jensen formula followed by the arithmetic mean bound on the geometric mean gives the circle submean inequality for the half power.
The zero center case is immediate.
Radial integration bounds the half power of \(|R|/D\) by \(Z/(\pi N^2h^2)\), giving the fourth power in (6) after squaring.
Starting with the coefficient sum bound for \(B\), shrinking by \(h/r\) per operation costs \(r/(Dh)\le r/(Nh)\) for differentiation.
Since \(\ell/D\le1\), \(Z\ge1\) and \(Nh\le1/8\), the logarithm of the normalized final bound is at most
\[
 r\big(\log(Cr)+4\log(1/(Nh))+2\log Z\big).
\]
The mean of \(\log Z\) is at most the logarithm of its mean.
This proves (3) without a separation estimate, a lower weight bound or a factor of \(\log D\).

### From the circle to all larger depths

In (7) division by \(\zeta^n\) is removable at zero.
Each indicated disk factor has unit boundary modulus and its \(r\)-th power cancels any pole of order at most \(r\) at its specified point.
There are no boundary poles by the choice of \(y_0\).
After cancellation the rational function has a polynomial numerator and a denominator zero-free on the closed disk.
The Poisson upper bound applies to the numerator including any extra power of \(\zeta\), and the denominator gives equality.
For \(\beta=e^{y_0}x=e^{-\lambda+i\phi}\), the squared moduli of \(1-\bar\beta\zeta\) and \(\zeta-\beta\) are \(2e^{-v-\lambda}\) times \(\cosh(v+\lambda)-\cos(\theta-\phi)\) and \(\cosh(v-\lambda)-\cos(\theta-\phi)\), respectively.
Restoring the factors adds the positive Green terms and \(-nv\).
For \(J\equiv0\) the upper estimate is automatic.

Division uses only \(|B|=\ell_{B,y}e^{-Z_B}\) with \(\ell_{B,y}\ge e^{-my}\ell_B\).
The exponent is therefore \(-n(y-y_0)+my=-gy+ny_0\) with \(ny_0<2\).
In v242 (1) the measure is \(\Theta\,d\nu\), the threshold slope is \(g/8\), and the shifted depths repeated \(r\) times sum to at most \(rB_*\).
In v242 (2) the same slope acts on the unshifted depth, with at most \(q\) terms and degree at most \(N\).
A constant denominator has zero defect.
The strict exceptional sets are open even at zeros or poles, so rational depths suffice for measurability and a finite positive supremum is admissible.
For \(y\ge a/g\) both \(y-y_0>h_1\) and \(y>h_2\) hold simultaneously wherever \(a\) is finite.
The two costs add to at most \(gy/4\), and \(gy\ge8\) absorbs the constant in (8).

In particular \(q\log(2+8qN/g)\le q\log(2+8q^2)\ll p\log(2s)\).
The contribution \(g\int h_1\,d\nu+gy_0\) is bounded by \(O(r\log(2r)+rB_*+gy_0)\), and \(gy_0\le2\).
Using \(s\le 2p\) and taking \(C_0\) large enough for v241 gives both assertions of (10) with \(\int a\,d\nu\ll p(B_*+\log(2s))\).
A small exceptional area alone would allow a thin exceptional strip at arbitrary depth.

### A test with large pole orders

Take integers \(N\ge3\), \(H\ge N\), \(j\ge1\), \(u\ge0\), \(0\le m<N\), and use
\[
 G=(1-z)^{u+1/2}\big((1-e^{3/2}z^H)^j\big)^{1/(Hj)},\qquad B=(1-z)^m .
\]
Take \(A\) to be the Taylor polynomial of \(GB\) below \(N\).
Its coefficients are those of \((1-z)^{m+u+1/2}\), all nonzero in the interval.
The final gap gives \(p=r=N,\ q=m+1,\ g=N-m\), including the single term case and the case \(g=1\).
Here \(V=u+3/2,\ M=3/(2H),\ B_*=3/2\), and the individual weight \(1/(Hj)\) can be arbitrarily small.
At each of the \(H\) interior roots the local exponent is \(1/H\) and \(B\) is nonzero.
The leading derivative coefficient contains the nonvanishing product \(\prod_{i=0}^{N-1}(1/H-i)\), so \(J\) has a pole of order \(N\) there.
For \(H=N\) and \(y_0=5/(4N)\) the total pole order is \(N^2\) and the repeated shifted depths sum to \(N^2/(4N)=N/4\).
For \(H>3N\) all these roots are shallower than \(1/(2N)\), so they contribute to neither the small-radius tail nor the shifted Green sum.
The parameter \(u\) independently permits unbounded \(D/g\).

### Independence of (11) from contact

The positive part of the logarithm of the modulus of a normalized linear factor has mean at most its measure plus \(\log 2\).
Subtracting its signed mean from twice its positive mean gives \(T\le M+2V\log 2\) after summation.
This settles \(M>D\) and gives \(T+M=O(D)\) for \(M\le D\).
In the latter case the function \(h\) now used is the Lipschitz envelope in v236 (15), distinct from the local disk radius in (5).

I traced the three inequalities back through v236.
Its crossing estimate (10) applies to \(\gamma=|L|\nu+\sigma\) with \(\sigma\) of mass \(M\) counting interior depths with absolute weights and multiplicities.
For a positive crossing radius \(b\), moving the center less than \(b\) increases \(b^2+\operatorname{dist}^2\) by a factor at most three.
Thus the envelope with floor \(D^{-1}\) is bounded by the maximum of that floor and the crossing at level \(D/3\).
It has \(J_\gamma(\theta,h)\le D\), \(D\int h\,d\nu\ll1+T+M\) and an absolute upper bound since \(\gamma(\mathbb T)\ll D\).

Write \(p_+,p_-\) for the two boundary sums with positive weight magnitudes in v236.
The absence of common zeros across signs makes \(F=\frac12\log(e^{2p_+}+e^{2p_-})\) continuous even with repeated circle zeros.
Its mean is at most \((M+T+\log 2)/2\).
The weighted energy inequality v87 (3) gives \(2\mathcal D(F)\le V\bar F-\mathcal R\ll DW\), retaining the full negative resultant loss.
The squared radial derivative of its Poisson extension integrates to \(\mathcal D(F)/2\).
Cauchy–Schwarz on the strip of area \(2\epsilon\int h\,d\nu\) therefore costs \(O(\sqrt\epsilon W)\).
The moving kernel has mass at least \(1-O(\sqrt\epsilon)\) in the output angle by the Lipschitz bound and the fixed kernel tail beyond \(\sqrt{2\epsilon}h\) at the source angle.
Applied to \(F-p_\pm\ge0\), this bounds the mean signed changes of both extensions from above.
The possible decrease is at most \(Vy/2\) per side by the reflected factor inequality.
The radial derivative of a reflected log factor is \((K_{y+\lambda}-1)/2\) at angular displacement from the root of absolute log radius \(\lambda\).
Adding the two signed changes bounds the positive kernel integral in v236 (18).
For an interior root, \(K_{|y-\lambda|}\) is comparable away from \([\lambda/2,2\lambda]\), and on this interval full angular integration costs \(3\lambda/2\).
This gives (19), the first line of (11).

For \(y\ge\epsilon h\), the reflected derivative costs \(O(J_{|L|\nu}(\theta,y))\) and the separated corrections cost \(O(V+J_\sigma(\theta,y))\), together \(O(\epsilon^{-2}D)\).
On comparable depths the correction in v236 (21) integrates to \(O(\lambda)\).
For \(\lambda\le1\) the inverse distance on angular distances up to \(\lambda\) integrates to that order, and the bound \(O(\lambda/v^2)\) for angular distance \(v>\lambda\) has bounded angular integral.
For \(\lambda>1\) the second hyperbolic factor absorbs \(\sinh\lambda\) near the pole, leaving an integrable inverse distance there and a bounded cost elsewhere.
The weighted sum on those strips supplies a measurable \(E_0\) of integral \(O(M)\).
This is (20) before any choice of a contact exception.

The half-cylinder inequality v99 (21) uses the holomorphic coordinate \(y-i\theta\).
For the linear cutoff \(\chi\) of v236 (24), \(y|\nabla\chi|\) is absolutely bounded on the transition, which is covered by the real and imaginary integration regions together.
The floor leaves a collar at zero and the Euler derivative decays exponentially at infinity for fixed data.
After puncturing the poles one may truncate and smooth the Lipschitz cutoff on a compact strip as in v236 (23).
For a pole of depth \(\lambda\) and residue \(b\), the extra cutoff cost on an annulus of radii \(\eta,2\eta\) is \(O((\lambda+2\eta)(|b|+C_x\eta))\) with \(C_x\) finite for the fixed input.
Taking the limit first for the finite list bounds the sum by \(O(M)\), since the residue is the negative signed sum of the weights with multiplicity.
This needs no uniform bound on the number, separation or regular parts of the poles.
Radial integration of \(-\Re R\) from the germ to the boundary gives \(T\le\int|\Re R|\,dx\) off finitely many directions.
Adding the part below \(2\epsilon h\) to (24) yields the third line of (11).
The constants here are absolute apart from \(C_\epsilon\) in the second line.
Neither v236 (14) nor (22) enters this derivation, and it uses no information about \(A,B\) or their contact with the germ.

### Variation and the exceptional integral

Outside the finitely many directions through a listed zero or a zero of \(B\), the logarithms normalized at the origin continue along the ray.
They give a smooth nonvanishing \(f\) for the full half-line with \(a<\infty\).
A change by a branch constant leaves the relative inequality and the logarithmic derivative invariant.
We have \(1\le r\le s\), \(0\le\ell/g<N/g\le q\le s\) with distinct exponents and \(K=D/g\ge1\).
The factor \((-g)^r\) from the operator and the division by \(|B|\) in (10) give exactly v241 (1a), including the power \(K^r\).

I checked the uniformity needed in v241 (2a).
For \(K\le s^4\) the shift \(2r\log K\) consumes at most \(8s\log s\).
For \(K>s^4\) the shifted tail starts at \(a\) in the new variable and the initial interval count is
\[
 O(1+sr\log K+K e^{-a/(4r)})=O(K/r).
\]
Indeed \(sr^2\log K/K\le4\log s/s\) and the starting threshold makes \(r e^{-a/(4r)}\) bounded.
On each initial interval of length \(h_I\) beginning at \(x\), the ordered integrations cost at most \(h_I^rK^r e^{-x/2}/r!\le e^{r-x/4}\).
Rescaling preserves distinct real exponents in \([0,s]\), and the interpolation bound uses divided differences controlled by derivatives independently of spacing.
The exceptional lengths are bounded by an absolute constant times the sum of \(h_I e^{-x/(256s)}\) over disjoint interiors, hence cost \(O(s)\) even for unbounded \(K\).
The variation cost \(O(r)\) per initial interval and the shifted tail give \(O(r+K)\) outside the exceptional set.
No single comparison polynomial for all of (1a) is required.

For \(B\), each nontrivial real projection of its exponential sum on a ray has at most \(q-1\) zeros by division by one exponential and induction using Rolle's theorem.
At most one line gives an identically zero projection.
Counting the translates modulo \(\pi\) strictly between successive lifted arguments and integrating over the line angle gives total variation at most \(\pi(q-1)\) by exhaustion.
In \(-g f'/f=R+\partial B/B\) the factor \(g\) cancels against \(dy=dt/g\), while exceptional length scales to \(O(s/g)\).

On \(y\ge\epsilon h\) the remaining length is at most \((a+Cs)/g\), including the initial segment even if the two cutoffs occur in the opposite order.
Here (11) bounds the missing integral by \(C_\epsilon D(a+Cs)/g+\int_0^\infty E_0\,dy\) on each eligible ray.
The resulting bound on the full ray integral uses only measurable quantities and needs no jointly measurable choice of the exceptional sets.
Its angular mean is at most
\[
 O_\epsilon\big(M+p+D/g+(D/g)p(B_*+\log(2s))\big).
\]
Since \(1\le D/g\le Dq/N\), \(p,q\ge1\) and \(\log(2s)\ge\log4\), the support term controls this bound apart from \(M\) and also covers the constant in \(W\).
If the first and third lines of (11) together cost \(C\sqrt\epsilon W\) in that term, fix \(C\sqrt\epsilon\le1/2\) and absorb the resulting multiple of \(T\) to get (1).

### Integral lists and records

A constant-one integral polynomial is primitive and factors into primitive irreducibles whose constant terms can all be made one.
Normalized analytic logarithms add near zero, so collecting identical factors by signed weight preserves the germ, the agreement and the boundary function almost everywhere.
The triangle inequality and nonnegative factor measures show that \(V\) and \(M\) cannot increase, and the set of interior locations can only shrink.
The remaining opposite factors are coprime over the rationals and have nonzero integer resultants.
Thus the loss vanishes with the recomputed degree, and the original degree still gives an upper bound.
Complete cancellation or an empty list gives \(T=0\).
For \(X,Y\) the original \(M\) is \((m(X)+m(Y))/b\) and \(B_*\le m(X)+m(Y)\).
These inequalities give (2) uniformly in \(b\).

Strict records below \(\log 2\) must have unit leading and constant coefficients, since a zero root is removable and the root formula bounds both absolute coefficients.
Additivity would give a factor of lower degree and positive measure at most the record value in any proper factorization.
Smyth's strict threshold applies eventually to the monic irreducible minimizer, giving reciprocity and constant coefficient one.
For any integer \(e\ge1\) every extension of a given embedding of \(E=\mathbb Q(\alpha^e)\) to \(K_0=\mathbb Q(\alpha)\) gives the same modulus on \(\alpha\).
Thus the unit \(\beta=\mathrm N_{K_0/E}\alpha\) has minimal polynomial of measure \(\mu/[E:\mathbb Q(\beta)]>0\).
A proper subfield would contradict the strict decrease even if the measure were equal to \(\mu\).
This gives simultaneous preservation for all positive powers.

Under the sequence hypotheses inversion has no fixed root, so \(d\) is even.
At length \(2d\) there are exactly \(d\) shifts and \(\gamma_{2d}=\Gamma\).
The next excess \(q_{\rm pred}\) in v181 is between zero and \(\Gamma\) by nesting of the prediction minima and the mean bound.
In v181 (7) the coefficient \(512\) comes from dividing \(256(3+o(1))\log k\) by \(3/2\) and extracting \(\log k\).
Substituting \(q_{\rm pred}\le\Gamma\) and using an even integer asymptotic to \(k\) gives \(\Gamma\ge(1/512-o(1))k\).
In particular \(\mu=o(\Gamma)\).

For v186 (8), each \(Q_i\) has span \(\deg Q_i\), and integrality, irreducibility, monicity and \(P\nmid Q_i\) give \(J(Q_i)=|\operatorname{Res}(P,Q_i)|\ge1\).
The centered logarithms use the original boundary moduli.
In v186 (7) the numerator evaluations alone are multiplied by the weights, and the denominator bound is used once.
Thus the degree and measure budgets suffice even for unbounded total weight.
At \(D=D_0\) in that proof the probability density has sup norm at most \(C'=4(1+100(1+D_0))\), independent of the family.
Its smoothing costs \(O(C'(1+D_0)d/m)\) at the smoothing index \(m\) of v186, which is chosen to keep the loss below \(\Gamma/4\).
This index is independent of the presentation order \(N\).

For either orientation of the germ the pairing eventually gives
\[
 C'T\ge\Gamma/4+\sum_i b_i m(Q_i)-\mu\ge\Gamma/8.
\]
If \(C_1\ge1\) bounds the constant in (1), choose \(c_0\le\min(c_{D_0},1/(32C_1 C'))\) and take the tail with \(C_1\mu\le\Gamma/(32C')\).
Then \(C_1M\le\Gamma/(16C')\), and \(D/N\le(2+D_0)d/N\) proves (13) uniformly for \(1\le N\le d\).
This includes the empty family with \(B_*\le\mu\).
For \(N/d\) bounded below and bounded \(B_*\), (13) forces \(s\to\infty\).
If \(s\le\Gamma\), then \(pq\le s^2\) and \(\log(2s)\ll\log(2+\Gamma)\), while \(s>\Gamma\) already suffices.
The function \(x/\log(2+x)\) is increasing for \(x>0\), giving the final comparison with \(k\).
I read the stronger v240 comparison in this fixed positive fraction regime for actual Taylor coefficients of \(P\).
Its displayed bound for varying \(N\) retains the divisor \(\log(2d/N)\).

### Evidence and limits

The pre-assessment bodies with LF endings and a single final newline reproduce the SHA-256 values in R2317 and R2320 for v241 and R2321 for v242.
The v241 findings cover (1a) and (2a), and R2321 covers v242 (1) and (2) and the simultaneous cutoff.
I also obtained matching body digests for v236 against R2173 and for C933 v35, v181 and v186 against R1890, R2306 and R2309 respectively.
I used these findings only within the cited interfaces.
The C345 v956 body under the same convention has digest `4BD1463560EE6C254398F049252EFACF07FE98547EAB2487D157C2B62AD826CA`, different from the working digest in R2163 and R2164.
Its [decision](../../claims/Yin_C_G0345_v956.md#decision-rational-prefix) records subsequent clarifications.
I checked the current crossing and Poisson arguments directly.
At a crossing the dyadic mass test followed by disjoint ball selection costs \(O(2^{-j}(j+1)^2\|\sigma\|/\tau)\) at scale \(j\), summable for arbitrary finite positive measures.
For the polynomial majorant the boundary log series converges radially in \(L^2\) by square summability, reflection preserves boundary moduli and a factor \(z^a\) contributes \(-ay\) inside.
Neither verification assumes byte identity with the earlier input.

I found the local source evidence sufficient at the uses checked.
I accepted Den09 v1, Section 1, for total measure and Hay59, TIFR edition, Part I §1.2, (1.2), for the centered formula including circle zeros.
The height qualification in Den09 and the malformed electronic display in Hay59 do not affect these uses.
For the two ray arguments BS13, Theorem 2.1, printed page 556, allows complex exponents and ordinary suprema on measurable subsets of positive length.
Its prefactor is at most \(e\) on the short real intervals in v241, one on the angular period in v242 and at most \(e^{5k}\) on the rescaled segments there with \(k+1\) terms.
I checked the recorded source identifications for primitive products, the monic resultant, Smyth's threshold and the prime estimate at modulus one.
I reused local source inspections and the cited project results within their stated scopes.
I did not reopen the original publications, independently audit their proofs or repeat every transitive project review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Aim](../../claims/Yin_C_G0917_v243.md#origin) | I checked the earlier support estimates and the proposed use of a denominator gap. |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_G0917_v243.md#statement) | I checked the weights, domains, root counts, normalizations and quantifiers in (1) and (2). |
| [Finding](#finding) | [Gap and differential operator](../../claims/Yin_C_G0917_v243.md#gap) | I checked inversion, both truncations, annihilation, branch invariance and pole orders. |
| [Finding](#finding) | [Common circle](../../claims/Yin_C_G0917_v243.md#circle) | I checked (3)–(6), the tail of the radius, disk averages and the dependence on derivative order. |
| [Finding](#finding) | [Rays](../../claims/Yin_C_G0917_v243.md#rays) | I checked (7)–(10), the exact exponent after division, the shifted depths and the two simultaneous cutoffs. |
| [Finding](#finding) | [Variation and integration](../../claims/Yin_C_G0917_v243.md#transfer) | I checked all three lines of (11), the rescaling in (12), the exceptional integral and the final absorption. |
| [Finding](#finding) | [Integral inputs and records](../../claims/Yin_C_G0917_v243.md#records) | I checked cancellation, real weights, both germ orientations, the uniform budgets in (13) and both lower bounds. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v243.md#scope) | I checked the distinction between the Taylor comparison and the existence of sparse rational presentations. |
| [Finding](#finding) | [C917 v236 conventions](../../claims/Yin_C_G0917_v236.md#statement) | I matched the signed list, actual degrees, opposite signs and distinct interior locations. |
| [Finding](#finding) | [C917 v236 radial comparison](../../claims/Yin_C_G0917_v236.md#coordinates) | I checked (4), integrability at poles, the elementary upper bound and the earlier geometric gap loss. |
| [Finding](#finding) | [C917 v236 comparison circle](../../claims/Yin_C_G0917_v236.md#variation) | I checked the grouping by sign and side underlying (9) there. |
| [Finding](#finding) | [C917 v236 crossing](../../claims/Yin_C_G0917_v236.md#area) | I used only the measure estimate (10) in the derivation of (11). |
| [Finding](#finding) | [C917 v236 boundary](../../claims/Yin_C_G0917_v236.md#transfer) | I checked (15)–(19) including the dependence on the negative resultant. |
| [Finding](#finding) | [C917 v236 interior](../../claims/Yin_C_G0917_v236.md#interior) | I checked (20) and (21) before applying any exceptional area estimate. |
| [Finding](#finding) | [C917 v236 cutoff](../../claims/Yin_C_G0917_v236.md#cylinder) | I checked (23) and (24) with real cutoffs, pole limits and absolute transition constants. |
| [Finding](#finding) | [C917 v236 cancellation](../../claims/Yin_C_G0917_v236.md#powers) | I checked primitive factors and monotonicity of the three costs under cancellation. |
| [Finding](#finding) | [C345 v956 crossing](../../claims/Yin_C_G0345_v956.md#radius) | I checked (3) for general positive measures including atoms and zero mass. |
| [Finding](#finding) | [C345 v956 Poisson comparison](../../claims/Yin_C_G0345_v956.md#radial) | I checked (5), the majorant for arbitrary nonzero polynomials and the factor bound (7). |
| [Finding](#finding) | [C917 v241 variation](../../claims/Yin_C_G0917_v241.md#statement) | I checked the full half-line hypotheses and the distinct conclusions under (1) and (1a). |
| [Finding](#finding) | [C917 v241 triangular system](../../claims/Yin_C_G0917_v241.md#system) | I checked the weighted integral kernels and the separation of the auxiliary parameter. |
| [Finding](#finding) | [C917 v241 interpolation](../../claims/Yin_C_G0917_v241.md#interval) | I checked (5) without a quantitative inverse spacing bound. |
| [Finding](#finding) | [C917 v241 sublevel sets](../../claims/Yin_C_G0917_v241.md#exception) | I checked the relative thresholds, derivative subtraction and length sum. |
| [Finding](#finding) | [C917 v241 crossings](../../claims/Yin_C_G0917_v241.md#variation) | I checked (7) and its use for the truncated denominator on a whole ray. |
| [Finding](#finding) | [C917 v241 arbitrary error scale](../../claims/Yin_C_G0917_v241.md#factor) | I checked the two ranges of the parameter and the uniform length and variation costs in (2a). |
| [Finding](#finding) | [C917 v241 restriction](../../claims/Yin_C_G0917_v241.md#limits) | I checked the need for separate control inside the exceptional set. |
| [Finding](#finding) | [C917 v242 depth estimates](../../claims/Yin_C_G0917_v242.md#statement) | I checked (1) and (2) at slope one eighth of the gap for the two different depth variables. |
| [Finding](#finding) | [C917 v242 simultaneous bounds](../../claims/Yin_C_G0917_v242.md#rays) | I checked measurability and control at every larger positive depth. |
| [Finding](#finding) | [C917 v242 Green functions](../../claims/Yin_C_G0917_v242.md#green) | I checked the angular majorant and the additive cost of repeated locations. |
| [Finding](#finding) | [C917 v242 disk growth](../../claims/Yin_C_G0917_v242.md#growth) | I checked the two substitutions in the measurable set inequality. |
| [Finding](#finding) | [C917 v242 interpolation](../../claims/Yin_C_G0917_v242.md#nodes) | I checked separation in the angular coordinate and the contour remainder. |
| [Finding](#finding) | [C917 v242 short intervals](../../claims/Yin_C_G0917_v242.md#sparse) | I checked the coefficient normalization and the rescaling of the angular intervals. |
| [Finding](#finding) | [C917 v242 depth tail](../../claims/Yin_C_G0917_v242.md#tail) | I checked the geometric sum with the exponent span in the denominator. |
| [Finding](#finding) | [C917 v242 integrated bound](../../claims/Yin_C_G0917_v242.md#terms) | I checked the second tail, its integration and the weaker bound sufficient for (9). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict decrease, reciprocal reduction and all-power degree argument in (9). |
| [Finding](#finding) | [C933 v181 hypotheses](../../claims/Yin_C_G0933_v181.md#statement) | I matched the power condition, the shift determinant and the even parameter choice. |
| [Finding](#finding) | [C933 v181 prediction](../../claims/Yin_C_G0933_v181.md#shifts) | I checked the next excess against the average of the first \(d\) increments. |
| [Finding](#finding) | [C933 v181 determinant](../../claims/Yin_C_G0933_v181.md#linear) | I checked the coefficient in (7) and the resulting lower bound at twice the degree. |
| [Finding](#finding) | [C933 v186 budgets](../../claims/Yin_C_G0933_v186.md#statement) | I checked the admissibility of every integral nonmultiple and the empty family under (2). |
| [Finding](#finding) | [C933 v186 common density](../../claims/Yin_C_G0933_v186.md#density) | I checked the unprojected comparison (7)–(8), centering, positivity, sup norm and weight dependence. |
| [Finding](#finding) | [C917 v97 elimination](../../claims/Yin_C_G0917_v97.md#span) | I checked the exponential recurrence in (5) as background only. |
| [Finding](#finding) | [C917 v240 Taylor coefficients](../../claims/Yin_C_G0917_v240.md#statement) | I compared the fixed Taylor polynomial estimates with the separate denominator setting. |
| [Finding](#finding) | [C917 v240 records](../../claims/Yin_C_G0917_v240.md#records) | I checked the fixed positive fraction interpretation of the linear bound. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | I matched the positive weights, both Fourier signs and the resultant term of (3) used in v236. |
| [Finding](#finding) | [C917 v99 cylinder](../../claims/Yin_C_G0917_v99.md#cylinder) | I checked (21) with the holomorphic coordinate used in v236. |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | I checked the moving envelope argument in (7) used in v236. |
| [Finding](#finding) | [C345 v961 kernel](../../claims/Yin_C_G0345_v961.md#transfer) | I checked the lower mass estimate (9) for the variable depth. |
| [Finding](#finding) | [C345 v956 decision](../../claims/Yin_C_G0345_v956.md#decision-rational-prefix) | I checked the declared scope and the recorded prose changes after review. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Section 1 on pages 1–2 for the total natural log measure and roots on the circle. |
| [Finding](#finding) | [Hay59 TIFR edition](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I §1.2 on pages 1–4 for the centered formula (1.2) on the pole-free disks. |
| [Finding](#finding) | [BS13 journal edition](../literature/BS13/Yin_U001.md#bs13-u001) | I checked Theorem 2.1 on page 556 for the intervals, exponents and ordinary suprema in the ray estimates. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the attribution for Gauss's lemma III.6.11 on pages 162–163 used in v236. |
| [Finding](#finding) | [Smy71 published theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the monic irreducible minimizers. |
| [Finding](#finding) | [JT26 v1 resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 convention identifying the monic product used in v186. |
| [Finding](#finding) | [Ked07 Spring 2007](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 on page 3 at modulus one for the asymptotic prime input to v181. |
| [Finding](#finding) | [R2317](Yin_R_G2317_v1.md#finding) | I checked the v241 bindings for (1a) and (2a) and the disclosed early sight of the source heading. |
| [Finding](#finding) | [R2320](Yin_R_G2320_v1.md#finding) | I checked the independent v241 coverage of the full equation and the unbounded parameter range. |
| [Finding](#finding) | [R2321](Yin_R_G2321_v1.md#finding) | I checked the independent v242 coverage of repeated poles, sparse coefficients and the cutoff. |
| [Finding](#finding) | [R2173](Yin_R_G2173_v1.md#finding) | I checked the v236 findings on the weighted energy, reflection, pole removal and integral reduction. |
| [Finding](#finding) | [R2163](Yin_R_G2163_v1.md#finding) | I compared the earlier polynomial majorant and its treatment of an extra zero at the origin. |
| [Finding](#finding) | [R2164](Yin_R_G2164_v1.md#finding) | I compared the crossing and reflection findings with the current formulas in v956. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the recorded scope of the strict record and norm descent argument. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I checked the v181 review of the determinant normalization and coefficient 512. |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | I checked the v186 review of the common density with unrestricted weight sum. |
| [Finding](#finding) | [R1650](Yin_R_G1650_v1.md#finding) | I checked the earlier elimination cost only for the introductory comparison. |
| [Finding](#finding) | [R2315](Yin_R_G2315_v1.md#finding) | I checked the Taylor support comparison only at the cited scope. |
