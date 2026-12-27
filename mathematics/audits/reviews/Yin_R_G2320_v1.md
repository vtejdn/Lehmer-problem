---
author: Yin
---

# Independent review of argument variation for a perturbed equation with real characteristic roots

## Finding

I found no gap in the full argument of Yin C G0917 v241 for (2), (3) and (2a) under their respective hypotheses.
One comparison polynomial works on the entire ray under (1).
Under (1a) the exceptional set may depend on the data, including \(K\), while the starting threshold and the length bound are uniform in \(K\).
The variation estimate integrates the absolute angular derivative off that set.
It gives no control of turns inside the set or of increments spanning its gaps.
This finding covers the intermediate estimate only and makes no Task determination.

At 2026-12-27T13:37 UTC I reviewed the working file [Yin C G0917 v241](../../claims/Yin_C_G0917_v241.md#statement) for Sheng Yin in a fresh isolated agent context.
Its full file SHA-256 was `176A2268A9D5FC114A91239BF490C191374DFF65778DEA0820D4B9B56E5B0816`.
I took no part in developing the proof.
I formed my initial findings from the mathematical body, the cited crossing argument in v236 as context and only the statement of BS13 ending at its absolute constant.
I then checked the source unit's evidence and inspection limits.
I used no prior project verdict, proposer discussion or defense.

### Uniform comparison on the ray

Write \(T=s\log(2s)\) and first take \(a\ge256T\) in (1).
Nonvanishing and \(C^r\) regularity make \(B\) continuous and \(v\) continuously differentiable up to the initial endpoint.
For \(r=1\) the perturbation adds to the sole diagonal entry.
I obtain \(U'_{ij}-(\lambda_j-\lambda_i)U_{ij}=W_{ij}+U_{i+1,j}-U_{i,j-1}\) with the stated boundary convention.
The forbidden lengths for \(\sigma\) sum to at most \(r^2/(16s^2)\le1/16\) in an interval of length \(1/8\).
For \(b=\lambda_j-\lambda_i\) the weighted kernel is \(e^{(b+\sigma)(t-x)}\), integrated toward infinity for positive \(b+\sigma\) and from \(a\) for negative \(b+\sigma\).
Both choices give the claimed norm and the correct derivative, including the right derivative at \(a\).
Each substitution lowers \(r-i+j-1\) by one, so even the longest branch uses at most \(2r-1\) integrations with at most two choices per step.

The resulting bound \(K_s\le e^{10T}\) gives \(K_s e^{-a/4}<1/2\) for the inhomogeneous term and \(K_s e^{-a/2}<1/2\) for the linear part because \(B\) has only one possible entry.
The fixed point thus has weighted norm at most one and the integral formulas give \(C^1\) regularity.
The row sum \(r e^{-a/8}<1/2\) permits inversion on the whole ray.
Differentiating \(v=(I_r+U)u\) cancels both perturbation terms and gives \(u'=Au\).
The first component determines all of \(u\), so it cannot vanish identically.
Distinctness gives an exponential basis by initial derivatives, with no quantitative inversion needed.

I checked the interpolation estimate with explicit slack for arbitrarily small gaps.
On the stated disks \(\lvert\log w\rvert\le3\), so \(\lvert H\rvert\le1.1^r(4s^2)^{r-1}\).
The real interpolation error has at least \(k+1\) distinct zeros even for an unordered list of nodes.
Repeated Rolle and the complex derivative bound therefore control each Newton coefficient by this disk bound times \(10^k\).
The product basis contributes at most \(2^k\) in coefficient sum.
Summing gives at most \((88s^2)^s\le e^{5T}\).
Since \(rs\log w_i=-\lambda_i\), the samples inside the interval recover \(u_j(t)\) with this bound independently of the exponential coefficients.
The same reasoning applies to every translated interval of length \(1/s\).

For the derivative I checked \(v'-u'=AUu+B(I_r+U)u\) directly.
Together with \(v-u=Uu\) this costs at most \((r(s+2)+1+r)e^{-t/8+5T}P_I\le e^{-t/8+6T}P_I\), giving (3) at both endpoints as well.
Also \(\lvert p'\rvert\le e^{6T}P_I\).

### Source use, small values and variation

I accept the established measurable set inequality at the scope of [BS13, Theorem 2.1, printed page 556](../literature/BS13/Yin_U001.md#bs13-u001).
The unit records a primary statement and visual formula check in the 2013 author-hosted journal edition of Bownik and Speegle.
The SHA-256 of the local source unit was `B6E4D515DCBE6EFE991060373B664C6D92B2EB8F4AB3E99FC9C5D7423E3DF506`.
I reused that evidence without reopening the PDF or auditing Nazarov's proof.
The statement allows complex exponents and coefficients and uses ordinary suprema.
The unit's circle example specializes to imaginary frequencies.
Here the exponents are \(-\lambda_j\), so the prefactor is at most \(e^{sh}\le e\) on either type of interval of length \(h\).
This is the only substantive external theorem used in the estimate.
The earlier ray comparison supplies motivation and the present argument establishes its own crossing count.

Take the source constant \(A_0\ge1\).
A single active term stays above the threshold since its minimum is at least \(e^{-1}\) times its maximum.
For \(m\ge2\) active terms and positive exceptional length the relative length is at most \(A_0\exp((1-x/256)/(m-1))\le e A_0 e^{-x/(256s)}\).
Null sets satisfy the same bound directly.
For the regular mesh the sum is at most \(257e A_0 s e^{-a/(256s)}\) since \(1/(1-e^{-y})\le1+1/y\) for \(y>0\).
The union is measurable and includes every zero of \(p\) on the ray.
On the complement, \(\lvert f\rvert\ge\lvert p\rvert/2\) and the two denominator factors in (6) cost at most \(e^{2t/256}\).
Thus the error is bounded by \(4e^{-t/16+2t/256+6T}\le4e^{-t/32}\), with integral at most \(128e^{-a/32}\).

Dividing by an active exponential and differentiating removes one term, so induction by Rolle bounds distinct zeros of each nontrivial real projection by \(r-1\).
One such projection bounds the zeros of \(p\) itself.
At most one angle modulo \(\pi\) can give an identically zero projection, as seen at any point with \(p\ne0\).
For every other line each strictly intermediate translate of its angle requires a distinct interior hit, jointly over all partition segments on all disjoint compact intervals.
Integrating the counts recovers the sum of absolute increments since partition endpoint angles have measure zero.
The bound \(\pi(r-1)\) survives taking variation of the smooth lifts and increasing the compact unions to exhaust the ray away from the finite zero set.
This includes the case of a zero at \(a\) and gives zero free angular variation for \(r=1\).

### Dependence on the perturbation

Now take \(a\ge512T\).
Translation by \(2r\log K\) cancels \(K^r\) exactly and preserves length and angular variation.
For \(1\le K\le s^4\) the new lower endpoint is at least \(a-8s\log s\ge a/2\), so the length estimate holds with denominator \(512s\) in the exponent.
For \(K>s^4\) the tail starting at \(b=a+2r\log K\) translates to the ray starting at \(a\).

For the prefix let \(N\) count the intervals including the last one.
The step is positive and nondecreasing and grows by a factor at most \(e^{1/4}\) within each interval.
Integrating its reciprocal on the first \(N-1\) intervals gives
\[
 \frac{Nr}{K}\le \frac rK+e^{1/4}\left(\frac{2sr^2\log K}{K}+4r e^{-a/(4r)}\right)
 \le 1+e^{1/4}(8/e+4)<10.
\]
Indeed \((\log K)/K\) decreases beyond \(s^4\), \((\log s)/s\le1/e\) and \(r e^{-a/(4r)}\le1\).
This covers \(K\) just above the cutoff and arbitrarily large \(K\) uniformly for \(1\le r\le s\).

The matching derivatives kill every intermediate initial value of order below \(r\).
Nonnegative exponents bound the forward kernels by one, giving simplex volumes \(h^r/r!\) and \(h^{r-1}/(r-1)!\) for the error and its first shifted derivative.
For \(r=1\) the latter operation is the identity on \(Lf\).
Subtracting \(\lambda_1(f-p_I)\) gives the scaled derivative factor \(r+sh\) in (8).
Even when the step is capped, \(h^r K^r e^{-x/2}/r!\le e^{r-x/4}=q\).
Moving \(q\lVert f\rVert_\infty\) to the left gives combined relative error at most \((1+r+sh)q/(1-q)\le e^{-x/8}\) with the derivative weighted by \(h\).
In the variable \(u\) with \(t=x+sh u\), the derivative gains \(sh\) and the exponents \(sh\lambda_i\) stay distinct in \([0,s]\).
The sample estimate therefore gives \(h\lVert p_I'\rVert_\infty\le e^{6T}\lVert p_I\rVert_\infty\) even as \(h\) tends to zero.
The quotient error times \(h\) is at most \(4e^{-x/8+2x/256+6T}\le4e^{-x/32}\) off the local exceptional set.

Each interval thus contributes at most \(\pi(r-1)+4\) to the integral there.
The exceptional lengths sum to at most \(256e^{1/(256s)}e A_0 s e^{-a/(256s)}\) by integrating the decreasing exponential across the full intervals of length at most one.
The ray hypothesis permits the last overshoot.
Truncation to \([a,b)\) and addition of the translated tail cover \(b\) once, and shared mesh endpoints have measure zero.
For example \(C=1024e A_0\) simultaneously covers the thresholds, both length bounds and both variation bounds.

### Adversarial tests

For any \(r\), take \(\delta=1/(2r)\), \(\lambda_j=(j-1)\delta\), \(z=e^{-\delta t}\) and \(f=\exp(-iKz/\delta)\).
Since \(D=-\delta z\,d/dz\), the product operator is \((-\delta)^r z^r d^r/dz^r\).
This zero-free example attains equality in (1a) everywhere, with angular speed \(Kz\) and full integral \(2rK e^{-a/(2r)}\).
The threshold absorbs the factor \(r\), even for \(r=s\).
For fixed \(r,s\) choose \(a\) large enough that the permitted length is at most \(r\).
Deleting any such set leaves at least \(rK e^{-a/(2r)}\) of variation, testing the linear dependence on unbounded \(K\) even when \(r=1\) and \(s\) is large.

For \(r\ge2\), put \(t_*=a+1/s\), \(y=(1-e^{-d(t-t_*)})/d\) and \(f=(y+i\varepsilon)^{r-1}\) with \(\varepsilon>0\) and \(0<d\le s/(r-1)\).
This function never vanishes on the ray and solves \(Lf=0\) for \(\lambda_j=(j-1)d\).
Its expansion has coefficients growing as \(d^{1-r}\) in the shifted basis as \(d\) decreases to zero.
The angular speed is \((r-1)\varepsilon y'/(y^2+\varepsilon^2)\).
Since \(y(a)<0\) and \(y(\infty)=1/d>0\), its integral approaches \(\pi(r-1)\) as \(\varepsilon\) decreases to zero with the turn concentrated at the shared endpoint.
This tests cancellation at nearly coincident exponents and also applies at maximal spread, including the pair \(0,s\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v241.md#statement) | I checked the quantifiers, both error hypotheses, the common comparison and the uniform exceptional length and variation bounds. |
| [Finding](#finding) | [Ray question](../../claims/Yin_C_G0917_v241.md#origin) | I checked the role of the motivating ray argument and the separation issue. |
| [Finding](#finding) | [Change of variables](../../claims/Yin_C_G0917_v241.md#system) | I checked the weighted inverse, contraction, invertibility and global exponential representation. |
| [Finding](#finding) | [Local size](../../claims/Yin_C_G0917_v241.md#interval) | I checked the sample interpolation, uniform constants and derivative comparison. |
| [Finding](#finding) | [Small values](../../claims/Yin_C_G0917_v241.md#exception) | I checked the theorem substitution, geometric sum and logarithmic derivative subtraction. |
| [Finding](#finding) | [Single polynomial](../../claims/Yin_C_G0917_v241.md#variation) | I checked the common crossing count, partition argument and exhaustion away from zeros. |
| [Finding](#finding) | [Larger error](../../claims/Yin_C_G0917_v241.md#factor) | I checked both translations, the interval count, the factorial and scaled derivative estimates, the exceptional lengths and the junction with the tail. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v241.md#limits) | I checked the restriction to variation off the exceptional set and the use of the whole ray. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | I checked the accepted statement of Theorem 2.1 on printed page 556 for both interval lengths and real exponents. |
| [Finding](#finding) | [BS13 inspection](../literature/BS13/Yin_U001.md#source-and-inspection) | I checked the edition, actual formula, ordinary supremum and scope of the recorded primary reading. |
| [Finding](#finding) | [BS13 limits](../literature/BS13/Yin_U001.md#source-and-search-limits) | I checked the attribution to Nazarov and the limit of the available proof evidence. |
| [Finding](#finding) | [Earlier ray argument](../../claims/Yin_C_G0917_v236.md#variation) | I checked the crossing interpretation for context only and used no estimate from this section. |
