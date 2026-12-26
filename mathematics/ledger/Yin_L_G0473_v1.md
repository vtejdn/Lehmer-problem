---
author: Yin
---

# Costs of extracting information from the entire collection of returns

<a id="question"></a>
## Three tests on a joint law

On 26 December 2026 three strategy delegates for Sheng Yin proposed the tests below under [G0001](../tasks/Yin_T_G0001_v1.md#contract).
I checked the estimates below as coordinating researcher.
This is an exploratory comparison without independent review.
In particular the proposed resultant identity is not a proof input.

<a id="paths"></a>
## Prescribing a path after seeing the final word

For a nontorsion algebraic unit of minimal polynomial \(P\) and positive total logarithmic measure \(\mu\), use the [torus integral with unnormalized cosine tilt](Yin_L_G0472_v1.md#criterion).
One possible transfer is to split \(t>0\) into many small increments \(s_i>0\), estimate each return separately, and then allow lists of intermediate residues chosen using the entire terminal word.
The difficulty is how much of the measure such lists retain.

At each position take the difference of two independent Poisson variables of mean \(s_i/2\) in each increment, independently throughout.
Let \(W\in\mathbb Z^n\) be the total and \(R_i\) the residue modulo \(P\) of the polynomial formed from increment \(i\).
Write \(\mathcal E\) for vanishing of the terminal residue and \(Z_n(t)\) for the integral.
The [character expansion](../claims/Yin_C_G0933_v90.md#elementary) gives
\[
  \Pr(\mathcal E)=e^{-nt}Z_n(t),\qquad
  \Pr(R_i=0\text{ for all }i\mid\mathcal E)
               =\frac{\prod_i Z_n(s_i)}{Z_n(t)} .
\]
This uses precisely the [weights of the original tilt](Yin_L_G0472_v1.md#weights).
For \(a=\lceil\log2/\log|\beta|\rceil\) with any exterior root \(\beta\), the [house bound, (12)](../claims/Yin_C_G0277_v1.md#elementary-house-moment-bound) gives \(1\le Z_n(u)\le e^{anu^2/2}\).
The lower bound follows from the constant term.

Put \(h=\max_i s_i\).
For each \(w\) allow any list \(\mathcal A(w)\) of at most \(M\) complete residue paths.
For any \(b>0\) the following is the cost estimate from the test.
\[
 \Pr((R_i)_i\in\mathcal A(W)\mid\mathcal E)
 \le \frac M{Z_n(t)}
       \exp\left(n\left[\log\coth(b/2)+\tfrac12 at h e^{2b}\right]\right).
\]
In fact suppress the common exponential normalization in all Poisson probabilities.
Every configuration ending at \(w\) has at least \(\|w\|_1\) jumps, so replacing every \(s_i\) by \(e^b s_i\) allows an outside factor \(e^{-b\|w\|_1}\) in the upper bound.
Drop the endpoint constraint for each specified path.
The unnormalized mass of any one increment residue at intensity \(u\) is at most \(Z_n(u)\), by taking the absolute value of the character integral with its extra phase.
Apply the house bound and \(\sum_i s_i^2\le ht\), then sum over terminal vectors with \(\sum_{k\in\mathbb Z} e^{-b|k|}=\coth(b/2)\).

For fixed \(t\), \(ah\to0\), \(\log M=o(n)\), \(M\ge1\), choose \(b=\tfrac14\log(1/(ah))\).
The best possible captured mass has negative log per site \(n^{-1}\log Z_n(t)+o(1)\), by also keeping just the zero path.
On \(\|W\|_1\ge\epsilon n\) replace the logarithm in the upper bound by
\(\log\coth(b/4)-b\epsilon/2\) by splitting the penalty in half.
Even \(\log M=O(n)\) now gives a divergent negative log per site.
For shrinking records and sufficiently long intervals these endpoints carry nearly all the mass for some fixed \(\epsilon>0\).
Indeed each single-coordinate unnormalized coefficient at \(t\) is bounded by the zeroth coefficient \(I_0(t)=\int e^{t\cos(2\pi x)}dx<e^t\) on the probability circle.
The number of integer vectors of length less than \(\epsilon n\) is at most \(e^{n(b'\epsilon+\log\coth(b'/2))}\) for any fixed \(b'>0\).
Choose \(b'\) large then \(\epsilon\) small and use \(p_P(t)\ge t-\mu\).

The delegate also compared fixed endpoints directly.
For a specified \(w\), the absolute value of the characteristic function of the increments conditional on \(W=w\), evaluated at torus variables \(x_i\) for their residues, is the product over coordinates \(j\) of
\[
 \frac{I_{|w_j|}(t|z_j|)}{I_{|w_j|}(t)},\qquad
 z_j=\sum_i(s_i/t)e^{2\pi\mathrm i v_j^{\mathsf T}x_i}.
\]
Here \(I_m\) is the order \(m\ge0\) coefficient in the [two exponential expansion](Yin_L_G0472_v1.md#weights).
To see this insert the phase for each jump and extract the coefficient at the total difference.
The two exponential parameters at that site become \(tz_j/2,t\bar z_j/2\).
The ratio is bounded by the one at \(w_j=0\).
Indeed the series gives \(x^2 I_m''+xI_m'=(x^2+m^2)I_m\) by differentiating each power, so
\([x(I_m'I_0-I_m I_0')]'=m^2I_m I_0/x\), with zero starting value of the bracket.
Thus \(I_m/I_0\) is nondecreasing on the positive axis.
Integration bounds the conditional probability of any specified path by that of the zero path given \(W=0\), where the integrand is nonnegative.
All these tests still leave the sum over unrestricted intermediate residues unpaid.

<a id="radial"></a>
## What an averaged resultant would have to save

Use \(M=n^2\) balanced binary differences as in [C933 v106](../claims/Yin_C_G0933_v106.md#statement), and write their full monic gcd as \(X^k H\), \(H(0)\ne0\).
The [independent isolation result](../claims/Yin_C_G0933_v104.md#statement) allows us to test \(H=PC\) with \(C\) cyclotomic on its indicated sequence.
The common \(k\) is \(o(n)\) with high probability by [the degree estimate](../claims/Yin_C_G0933_v105.md#degree) on the first word.
For \(A_i=W_i/(X^kH)\), define
\(f_A=\tfrac12\log\sum_i |A_i|^2\), with \(f_W\) defined in the same way, and use \(I_A,I_W\) for their means on the probability circle.
The difference \(f_W-f_A\) there is \(\log|PC|\).
Bounded first absolute moments after subtracting their respective means would contradict [C917 v96, (3)](../claims/Yin_C_G0917_v96.md#statement) using \(P\) and the entire cyclotomic correction, grouped into one constant-one polynomial up to sign.

The candidate transfer uses two independent complex Gaussian linear combinations \(B_u=\sum u_i A_i\), \(B_v=\sum v_i A_i\).
Each coordinate is circular with scale chosen for \(\mathbb E\log |u_i|=0\).
For \(s=\max\deg A_i\) the proposed comparison quantity is
\[
         2s I_A-\mathbb E \log|\operatorname{Res}(B_u,B_v)|.
\]
As in [the independent slices](../claims/Yin_C_G0345_v331.md#pair), the resultant polynomial is nonzero since the cofactors have no common root and one can first take a full degree combination and then another avoiding its roots.
The leading monomial in lexicographic order has nonzero integer coefficient.
Successive angular Jensen estimates thus suggest retaining the actual resultant as well as its nonnegative mean logarithm.

The proposed identity with the Dirichlet integral of \(g=f_A-s\log^+|z|\) parallels [the two-polynomial calculation](../claims/Yin_C_G0345_v379.md#identity), whose assessment remains open.
The formal argument uses \(\mathbb E\log |B_u(z)|=f_A(z)\) by the scaling of the circular Gaussian.
If \(\rho\) denotes the expected root counting measure and \(b\) the expected log modulus of the leading coefficient, the two expressions to integrate are \(sb+\int f_A\,d\rho\) for the expected log resultant and \(b+\int\log^+|z|\,d\rho\) for \(I_A\).
Integration by parts would identify the proposed quantity with the full integral below.
It suffices for the present test to look at the integral itself.

Take \(r=e^{-64/n}\) and write \(\bar f(r)\) for the mean on the circle of radius \(r\).
From the bounded coefficients and the [logarithmic expectation bound](../audits/literature/BV04/Yin_U002.md#jensen-probability),
\[
         \bar f_W(r)\le\tfrac12\log(M/(1-r^2)).
\]
Suppose \(2I_W\ge\log(nM/16)\), which holds with high probability by [C933 v106, (1)](../claims/Yin_C_G0933_v106.md#statement).
For \(H=PC\) with \(P(0)=\pm1\), the radial mean drop for \(\log|H|\) is at most \(\mu\) by [the circle mean formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
If \(\mu\le\log(4/3)\) then
\[
       I_A-\bar f_A(r)\ge\tfrac12\log 8-\log(4/3)-64k/n+o(1)>1/2
\]
for \(k=o(n)\).
Cauchy–Schwarz in the angle and in log radius on this annulus now gives
\[
          \frac1{2\pi}\int_{\mathbb C}|\nabla g|^2\,dA\ge n/256 .
\]
Indeed the radial mean of \(g\) changes by more than \(1/2\) over an interval of length \(64/n\).
The coprimality makes \(f_A\) smooth near the circle.
This loss precedes any estimate of nonconstant angular modes.
It rules out using a bounded full integral to control the centered logarithm.
An estimate after subtracting the radial part could have a different outcome.

<a id="example"></a>
## A control with bounded corrected logarithm

For a control the delegate proposed the [irreducible progression](Yin_L_G0462_v3.md#minus-delay-progression)
\(P=(X^N(X^3-X-1)-(1-X^2-X^3))/(X-1)\) with \(N\equiv8\bmod360\), \(N\ge8\).
Use the spectral description there, according to which \(\mu<\log\theta<\log(4/3)\), where \(\theta>1\) is the root of \(X^3-X-1\).
Here \(B=(X-1)P\) has six signed terms, so \(\|\log|B|\|_1\le 2\log 6\) by nonnegative total logarithmic measure.
This is a fixed positive limiting measure comparison only.

Take \(d\log(4n)=o(n)\).
For the conditional law of one word, every fixed complex \(\beta\) satisfies
\[
             \Pr((W/B)(\beta)=0\mid B\mid W)\le 1-4^{-6}.
\]
Indeed condition outside the six positions of \(B\).
If the outside word is divisible by \(B\), switching the six digits of the difference from all zero to the coefficients of \(B\) changes the quotient value by one.
Both settings have probability at least \(4^{-6}\).
The outside divisibility probability is at least the full one, since adding independent binary digits convolves their residue law with a probability, and the sum of squares cannot increase by convexity.
The support bound and Cauchy–Schwarz as in [C933 v101](../claims/Yin_C_G0933_v101.md#collision) give \(\Pr(B\mid W)\ge e^{-n(\mu+o(1))}\), using just [C281, (1)](../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) and the extra count of ones.
The zero word, of probability \(2^{-n}\), is therefore negligible after conditioning.
Reveal the first word and sum over at most \(n\) roots of its quotient.
With \(M=n^2\) independent draws the full monic gcd is \(B\) with high probability.

The same lower bound \(2I_W\ge\log(nM/16)\) used above holds on this control.
Use the column residual sum \(N_*\) of [C933 v106](../claims/Yin_C_G0933_v106.md#columns).
For \(t=\log(5/2)<1\), before conditioning,
\[
   \mathbb E e^{-tN_*}\le(7/10)^{nM}(1-t)^{-n(n-1)/4}.
\]
Tilting by the negative squared norm of the entire column contributes \(((1+e^{-t})/2)^M=(7/10)^M\).
The tilted entries remain independent and have a smaller probability of being nonzero, so the same moment generating function bound by \(e^{x^2/4}\) holds.
The orthogonal projection term now has a positive sign and Gaussian integration as in that calculation gives at most \((1-t)^{-j/2}\) in column \(j\), counting from zero.
Iteration gives the estimate.
Exponentiation on \(N_*\le nM/16\) and division by the conditioning probability suffice, since
\(\log(7/10)+t/16+\log(4/3)<0\) and \(n^2=o(nM)\).
The [analytic multiplier calculation](../claims/Yin_C_G0933_v106.md#multiplier) gives \(2I_W\ge\log N_*\) on the complementary event.
Thus a linear radial expense is compatible with a bounded corrected logarithm even for actual balanced words.

<a id="response"></a>
## A further equation at a new site

A third delegate tested a relaxation of the [two-copy constraints](Yin_L_G0472_v1.md#criterion) allowing the fields of the old sites to remain fixed during the entry of a new site.
The proposed arrays used Gram matrices of the past restricted to successive levels of the old means.
I did not establish the asserted simultaneous positive completions of those arrays.
The following check on the actual law suffices to set aside the proposed numerical comparison.

For old phases \(\phi_j=2\pi v_j^{\mathsf T}x\) give all \(j<n\) field \(t>0\), and put the new field at \(n\) equal to zero.
Use \(m_j=\mathbb E\cos\phi_j\) and assume
\(G=t\sum_{j<n}m_j v_jv_j^{\mathsf T}\) is positive definite.
Put \(r_j=v_j^{\mathsf T}G^{-1}v_n\), \(q=r_n\), \(T=t\sum_{j<n}r_j\sin\phi_j\).
Integration by parts in the direction \(G^{-1}v_n/(2\pi)\), first on \(T\) then on \(\cos\phi_n\sin\phi_n\), gives
\[
    \mathbb E T^2=t\sum_{j<n}r_j^2m_j=q,\qquad
    \mathbb E[\cos\phi_n\sin\phi_n\, T]
             =(1-2\mathbb E\sin^2\phi_n)q.
\]
Thus \((1-2\mathbb E\sin^2\phi_n)^2 q\le 1/4\) by Cauchy–Schwarz.
With \(t=\mu\), the suggested values \(m_j\le0.013\) and \(|\mathbb E\sin^2\phi_n-0.4|\le0.01\) are impossible for sufficiently long pasts.
Indeed the [unweighted Gram ratio](../claims/Yin_C_G0933_v66.md#gram) gives \(\liminf q\ge(e^{2\mu}-1)/(0.013\mu)\) at fixed input.
The same calculation tests every harmonic by using \(\sin(k\phi_n)\).
A determinant argument has to account for the response under the same law, including directions measured by the older sites.
The [weighted determinant](../claims/Yin_C_G0933_v107.md#gram) instead uses the change of cosine means in a single past and estimates the response by a translation of the full integral.
