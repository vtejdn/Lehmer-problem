---
author: Yin
---

# An integral finite free sum near the trace interval forces an almost scalar input

<a id="origin"></a>
## Two varying polynomials

I developed this argument on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
For the [finite addition test](../strategies/Yin_S_G0070.md#tests), the [single-edge obstruction](Yin_C_G1003_v1.md#variance) leaves two centered inputs with growing variances in the unnormalized sums of squares.
I compare the limiting distributions with the denominators at a prime just below the degree.
The endpoint argument uses both ends of the interval.
The finite calculation uses a gap in the coefficient list in positive characteristic and also applies when the inputs have nonzero means.

<a id="statement"></a>
## Concentration at an integer and the centered gap

Let \(p,q\) be monic real-rooted polynomials in \(\mathbb Z[X]\) of the same degree \(n\ge1\).
Write
\[
  p(X)=\sum_{i=0}^n a_i X^{n-i},\qquad
  q(X)=\sum_{j=0}^n b_j X^{n-j}.
\]
In this proof the signs are already in \(a_i,b_j\).
Use the [finite symmetric additive convolution of MSS15, Definition 1.1](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions),
\[
     F=p\boxplus_n q
       =\sum_{i+j\le n}\frac{(n-i)!(n-j)!}{n!(n-i-j)!}
                                  a_i b_j X^{n-i-j}.                 \tag{1}
\]
It is monic and real-rooted by [MSS15, Theorem 1.3](../audits/literature/MSS15/Yin_U001.md#mss15-u001).
I use this established real-rootedness result at the recorded statement scope for monic real-rooted inputs, also after changing their real roots.
Its original proof was not reaudited.
Set
\[
  L(Z)=Z^n F(Z+Z^{-1}),\qquad
  \rho(F)=\max_{F(x)=0}|x|,\qquad
  m(L)=\sum_{F(x)=0,\ |x|>2}\operatorname{arcosh}(|x|/2).
\]
Here \(m\) denotes the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with natural logarithms, including the log of the absolute leading coefficient.
The formula follows by factoring the monic lift into \(Z^2-xZ+1\) over all roots with multiplicities.
By the triangular leading terms \(L\) is integral exactly when \(F\) is integral, as in the [single-edge calculation](Yin_C_G1003_v1.md#gap).

Suppose \(F\) is integral.
On every sequence with \(n\to\infty\) and \(\rho(F)\le 2+o(1)\),
\[
       \boxed{\quad \max_{H\in\{p,q\},\ a\in\mathbb Z}
                       \operatorname{ord}_{a}H=n-o(n).\quad}          \tag{2}
\]
The input interval is unrestricted.
Equivalently, after interchanging the inputs as needed and translating their roots by opposite integers, we can write one of them as \(X^{n-r}W(X)\) with \(r=o(n)\), \(W\in\mathbb Z[X]\) monic, \(W(0)\ne0\).
Both translated input lists are then uniformly bounded.

Call an input centered if its roots sum to zero and scalar if they all coincide.
If **both** inputs have integer means and neither is scalar, there exist absolute \(\epsilon>0\) and \(n_0\) such that
\[
       \boxed{\qquad \rho(F)\ge 2+\epsilon\quad(n\ge n_0).\qquad}      \tag{3}
\]
This includes centered inputs.
Consequently in this class the positive total measures of integral lifts have a uniform gap above zero over all \(n\), also allowing nonzero scalar multiples of the lift with integer coefficients.
The scalar multiple assertion does not require the initial monic \(F\) to have integer coefficients.

<a id="bounds"></a>
## Bounds on the inputs from the two extreme roots

For real root lists \(u_i,v_j\), (1) is the uniform average over permutations \(\pi\) of
\[
                         \prod_{i=1}^n (X-u_i-v_{\pi(i)}).
\]
Indeed a fixed \(i\)-element choice from the first list and a fixed \(j\)-element choice from the second can both occur if their positions are disjoint, which has probability \((n-i)!(n-j)!/(n!(n-i-j)!)\) for \(i+j\le n\).
Thus shifting the two input lists shifts the output by the sum of the shifts.
The mean of the roots of \(F\) is the sum of the two means.

The largest root of \(F\) is nondecreasing in each \(v_j\).
For \(n=1\) this is immediate.
As a function of one entry \(t\), the polynomial is \(F_t=F_0-tB\) for monic \(B\) of degree \(n-1\).
Every \(F_t\) for real \(t\) has only real roots.
So does \(B\), by letting \(t\to+\infty\) in \(-F_t/t\).
Indeed an isolated nonreal zero of \(B\) would persist in a disk off the line by [Rouché's theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk).
The function \(F_0/B\) maps the upper half-plane into itself, since it avoids real values there and is asymptotic to \(z\) at infinity.
On the real interval to the right of the largest zero of \(B\), \(F_t/B\) has nonnegative derivative, by taking the limit of its imaginary part at \(x+iy\) divided by \(y\) as \(y\downarrow0\).
If that zero of \(B\) were strictly larger than all the zeros of \(F_t\), the ratio would tend to positive infinity at the left endpoint, impossible for a nondecreasing function finite inside.
At the largest zero of \(F_t\) we therefore have \(B\ge0\), which proves the assertion by increasing \(t\).

Replacing two entries \(v_i,v_j\) by their mean cannot increase the largest root.
Indeed the polynomial before averaging equals the one after averaging minus \((v_i-v_j)^2/4\) times the coefficient of \(v_i v_j\), by symmetry and separate affinity.
That coefficient is nonnegative at the largest root after averaging.
To see this send both entries to \(-t\) with \(t\to+\infty\), use monotonicity at this point, and divide the polynomial value by \(t^2\).
Consequently the polynomial before averaging is nonpositive at that point.
Successively averaging a largest and a smallest entry makes the list tend to its constant mean \(\bar v\), since the sum of squared deviations decreases by half the squared range at each step.
The roots vary continuously, again by the disk comparison at each distinct root.
Applying the result to the two lists and to their negatives gives
\[
           \min F^{-1}(0)\le u_i+\bar v,\ v_j+\bar u
                           \le\max F^{-1}(0)                            \tag{4}
\]
for every \(i,j\), where \(\bar u\) is the first mean.
When \(\rho(F)\le3\), translate the first list by the nearest integer to \(\bar v\) and the second by its negative.
The first translated list has modulus at most \(7/2\), the second at most \(13/2\), by (4) and \(|\bar u+\bar v|\le3\).
These translations preserve integrality and \(F\).

<a id="integer"></a>
## Limiting distributions of integral polynomials

For a real-rooted polynomial use the probability assigning equal weights to the roots counted with multiplicity.
On uniformly bounded lists we can always pass to weak limits of these probabilities.
For clarity, sort each list into an increasing step function on \((0,1)\) with equal subintervals.
Extract a subsequence converging at every rational point by successive extraction and a diagonal choice.
Monotonicity then gives convergence at every continuity point of the monotone limit defined by the left rational suprema.
The discontinuity set is countable by disjointness of the open jump intervals, so bounded convergence for continuous test functions gives the law of that limit.

We need two consequences of integrality.
First, if a sequence of monic integral real-rooted polynomials with all roots in a fixed bounded interval has limiting distribution supported on one or two points, its roots lie **exactly** at those points apart from a proportion tending to zero.
Indeed the distinct roots of any monic irreducible factor of degree \(l\) have pairwise distances at most a fixed \(C>1\).
If \(b\) are in an interval of length \(0<\delta<1\), the nonzero integer discriminant gives
\[
             b(b-1)\log(1/\delta)\le l(l-1)\log C .
\]
Thus for large enough \(l\) and small enough fixed \(\delta\), the union of two such intervals contains at most half the roots of the factor.
All factors have integer coefficients by monicity and [the primitive product rule](../audits/literature/Hun74/readme.md#primitive-products).
The mass outside any fixed neighborhoods of the limiting points tends to zero, by continuous upper bounds for the indicator of the complement.
Hence the total fraction in these large factors tends to zero.
The remaining degrees are bounded and their possible factors form a finite list by the root and coefficient bounds.
Taking smaller neighborhoods now gives the assertion and convergence of the two exact proportions.
In the one-point case the point is an integer, since a repeated irreducible factor of degree greater than one could put at most half its roots at that point.

Second, every limiting distribution \(\sigma\) of the integral outputs when \(\rho(F)\le 2+o(1)\) is a sum
\[
                \sigma=c\,\mathcal A+\sigma_{\rm at},\qquad 0\le c\le1,
       \quad \mathcal A=\text{law of }2\cos\theta
                 \text{ for uniform }\theta\in[0,2\pi],
                                                                         \tag{5}
\]
where \(\sigma_{\rm at}\) is a countable sum of positive point masses, possibly empty.
Here is the required large-degree assertion.
Take any irreducible factors \(W\) with degrees tending to infinity.
The polynomials \(Z^{\deg W}W(Z+Z^{-1})\) eventually have distinct roots \(z_1,\ldots,z_l\), since a factor of degree greater than one has no zero at \(2,-2\).
They are monic integral, \(l=2\deg W\) and \(\varepsilon=\max_i|\log|z_i||\to0\).
Reflect \(z_i\) to \(w_i=z_i/\max(1,|z_i|)^2\).
By the [reflected distance calculation](Yin_C_G0904_v341.md#arcs), for \(0<s<1\) and \(i\ne j\),
\[
          |1-s w_i\bar w_j|
                  \ge\sqrt s\, |z_i-z_j|e^{-2\varepsilon}.
\]
Using the logarithm series and the nonzero integral discriminant of the lift gives
\[
       \sum_{h\ge1}\frac{s^h}{h}
                     \left|\frac1l\sum_i w_i^h\right|^2
       \le \frac{\log(1/(1-s))}l+2\varepsilon-\tfrac12\log s.
\]
Let \(l\to\infty\) and then \(s\uparrow1\) to get vanishing of every fixed positive moment of the reflected points.
They have the same limits as the moments of the phases \(z_i/|z_i|\), and negative moments of the phases follow by conjugation.
Thus the moments of \(z_i+z_i^{-1}\) converge to those of \(\mathcal A\), since the moduli converge uniformly to one.
The [uniform polynomial approximation theorem on an interval](../audits/literature/Enc26/readme.md#uniform) yields weak convergence, counting each trace twice in the lift.

For each fixed bound on degree there are only finitely many possible monic factors with roots in \([-3,3]\).
By a diagonal subsequence take limiting proportions for each fixed irreducible factor.
These give the atomic part in (5).
For a fixed continuous test function the error of using \(\mathcal A\) for the other factors tends to zero as the degree cutoff tends to infinity after taking a limit superior in the sequence.
Otherwise a sequence of factors of unbounded degree would violate the preceding convergence.
This proves (5).

<a id="transform"></a>
## From the finite formula to the inverse Cauchy transforms

Pass to a subsequence of the bounded lists in (4) and write \(\lambda,\rho,\sigma\) for the limiting laws of the first input, second input and output.
Here \(\rho\) without an argument denotes the second law.
For a compactly supported real probability law \(\eta\) put
\[
          G_\eta(z)=\int\frac{d\eta(x)}{z-x},\qquad
          K_\eta(w)=G_\eta^{-1}(w)
\]
on the inverse branch near infinity, so \(K_\eta(w)=1/w+O(1)\) for small nonzero \(w\).
The inverse exists since \(G_\eta(1/z)=z+O(z^2)\) is analytic near zero.
We use the [convention of Arizmendi and Perales](../audits/literature/AP16/Yin_U001.md#transforms).
The finite-to-free limit is known in the cumulant approach of [AP16, Proposition 3.6 and Theorem 5.2](../audits/literature/AP16/Yin_U001.md#indexing).
I give a direct argument here for varying uniformly bounded lists, without using the indexing of their series (2.9).
We need
\[
             K_\sigma(w)=K_\lambda(w)+K_\rho(w)-1/w.                  \tag{6}
\]

First translate each input by enough to make all its roots nonnegative and translate the output by the sum of those two constants.
All roots then lie in \([0,C]\) with an absolute \(C>0\), by the permutation formula, which gives a nonzero value of fixed sign below zero.
For an individual list \(x_1,\ldots,x_n\) use the ordinary elementary symmetric sums \(e_j\) and set
\[
      B_n(s)=\sum_{j=0}^n \frac{(n-j)!}{n!}e_j(x_1,\ldots,x_n)(ns)^j
             =\frac{n^{n+1}}{n!}\int_0^\infty e^{-nt}
                                     \prod_{i=1}^n(t+s x_i)\,dt .
\]
The identity follows by expanding the product and integrating the monomials by parts.
By (1) the output polynomial in \(s\) is the product of the two input polynomials truncated after degree \(n\).
The coefficients are nonnegative and bounded in each input by \((nC)^j/j!\).
For fixed \(0<s<1/(8eC)\), the discarded value is at most \(\sum_{j>n}(2nCs)^j/j!\), exponentially small by \(j!\ge(j/e)^j\).
All three polynomial values are at least one.
Their normalized logarithms therefore add up to an error tending to zero.

For a limiting translated law \(\eta\) the limit is
\[
  \lim\frac1n\log B_n(s)=
         1-t_\eta(s)+\int\log(t_\eta(s)+s x)\,d\eta(x),\qquad
           \int\frac{d\eta(x)}{t_\eta(s)+s x}=1 .                     \tag{7}
\]
Indeed the log of the integrand divided by \(n\) is strictly concave for \(t>0\), with unique maximum in \([1-sC,1]\) by its derivative.
The functions converge uniformly on compact intervals of \(t>0\), by weak convergence and the common derivative bound there.
The maximum values converge, and integration on a small interval around the limiting maximizer gives the corresponding lower exponential rate.
For the upper rate bound the integrand by the maximum on a fixed bounded interval and use \(-t+\log(t+sC)\le-t/2\) beyond a sufficiently large constant.
The normalized log of the prefactor tends to one by integral comparison for \(\log(n!)\).
This gives (7).

The equation in (7) has a nonzero derivative in the unknown \(t\), and gives \(t_\eta(s)=-s K_\eta(-s)\) for small positive \(s\).
Differentiating the limit in (7), the terms in \(t_\eta'(s)\) cancel and the result is \((1-t_\eta(s))/s\).
It follows by differentiating the equality of the limiting functions that (6) holds at \(w=-s\) for the translated laws.
Translation by a constant adds that constant to \(K\), so the identity holds in the original coordinates and extends analytically near zero after removal of the simple pole.

<a id="analytic"></a>
## The upper half-plane and possible atoms

For clarity I verify the consequences of (6) used here by the compactly supported version of the [subordination system recorded in Bel06, Theorem 2.16](../audits/literature/Bel06/Yin_U001.md#subordination).
The [nonzero absolutely continuous component in Theorem 4.1 (2)](../audits/literature/Bel06/Yin_U001.md#continuous) also implies the non-atomic mass needed below.
Here an elementary bound on atoms suffices and gives a direct check for (5).
Write \(F_\eta=1/G_\eta\) for laws only and \(h_\eta(z)=F_\eta(z)-z\).
The functions are analytic in \(\Im z>0\).
Cauchy–Schwarz gives
\[
       \Im F_\eta(z)=
            \Im z\ \frac{\int |z-x|^{-2}\,d\eta(x)}{|G_\eta(z)|^2}
                   \ge\Im z.
\]
Also \(h_\eta\) is bounded on each \(\Im z\ge b>0\) by continuity and its expansion at infinity.

For \(z\) in the upper half-plane the map
\[
                  w\longmapsto z+h_\rho(z+h_\lambda(w))
\]
has image in a compact subset of that half-plane, uniformly for \(z\) near any fixed such point.
Indeed the inner argument has imaginary part at least \(\Im z\).
In disk coordinates \((w-\mathrm i)/(w+\mathrm i)\) the image lies in a disk of radius less than one.
On a slightly larger concentric circle still in the open unit disk, [Rouché's theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk) applied to the identity minus the conjugated map gives a unique fixed point, simple, hence analytic in \(z\) by the implicit function theorem.
Write it as \(\omega_1(z)\) in the original coordinates and put \(\omega_2(z)=z+h_\lambda(\omega_1(z))\).
Both have imaginary parts at least \(\Im z\).
The fixed point equation gives
\[
      F_\lambda(\omega_1)=F_\rho(\omega_2)=
                             \omega_1+\omega_2-z=F_\sigma(z).          \tag{8}
\]
For the last equality take \(z=\mathrm i y\) with \(y\) large.
Both \(\omega_i=z+O(1)\), so for \(w=G_\lambda(\omega_1)=G_\rho(\omega_2)\) we have
\(K_\sigma(w)=\omega_1+\omega_2-1/w=z\) by (6).
Analytic continuation proves (8) throughout the upper half-plane.

Suppose neither input law is a point mass.
If \(\sigma\) has an atom of mass \(a>0\) at \(x\), then \(\mathrm i y G_\sigma(x+\mathrm i y)\to a\) by bounded convergence.
Consequently \(F_\sigma(x+\mathrm i y)=\mathrm i y/a+o(y)\).
The two \(\omega_i\) stay bounded since their Cauchy transforms diverge.
Along a subsequence they tend to real points \(u,v\) with \(u+v=x\), and their imaginary parts divided by \(y\) tend to numbers \(s_1,s_2\ge1\) whose sum is \(1+1/a\), by (8).
Then
\[
                  \lambda(\{u\})\ge a s_1,\qquad
                  \rho(\{v\})\ge a s_2 .
\]
Indeed in \(\Im\omega_1\, G_\lambda(\omega_1)\) the integrand has modulus at most one and tends to zero off \(u\).
Use the same argument for the second input.
In particular each output atom requires a pair of atoms with masses summing to at least \(1+a\).

Any two such pairs for distinct output atoms must have a common coordinate, since otherwise the four masses sum to more than two.
If two distinct pairs exist, their shared coordinate must then occur in every pair.
For example if the shared mass is \(b<1\) in \(\lambda\), the sum of any \(k\ge1\) of the corresponding output atom masses is at most \(k(b-1)+1\le b\).
The same bound with one chosen input atom suffices for a single pair.
Hence \(\sigma\) has positive mass outside its atoms.
In (5) this forces \(c>0\).

<a id="edges"></a>
## Divergence at both endpoints

By (5) with \(c>0\) the Cauchy transform \(G_\sigma(x)\) diverges to \(+\infty\) as \(x\downarrow2\).
Indeed the integral for the law of \(2\cos\theta\) dominates a positive constant times the integral of \(1/(x-2+\theta^2)\) near zero.
Every other term has the same sign.
There is divergence to \(-\infty\) on approaching \(-2\) from the left as well.

Let \(b_1,b_2\) be the upper endpoints of the supports of \(\lambda,\rho\).
For \(x>2\), each \(\omega_i\) has a continuous real boundary value there and
\[
  \omega_i(x)>b_i,\qquad
  G_\lambda(\omega_1(x))=G_\rho(\omega_2(x))=G_\sigma(x).              \tag{9}
\]
To justify the boundary assertion, on compact subintervals of \((2,\infty)\) the function \(F_\sigma\) is real analytic with no pole, since \(G_\sigma>0\).
For \(z=x+\mathrm i y\), (8) gives \(y\le\Im\omega_i(z)\le\Im F_\sigma(z)=O(y)\) locally uniformly as \(y\downarrow0\).
The derivatives of \(\omega_i\) are locally bounded up to this interval.
Indeed the first Fourier coefficient of the imaginary part on the circle about \(z\) of radius \(y/2\) has modulus \(y|\omega_i'(z)|/4\) by the Taylor series.
The bound on the derivatives gives continuous real limits.
The boundary functions are real analytic by reflection, since adjoining the conjugate values below the interval gives an analytic extension.
For the latter assertion, integrals on triangles crossing the line vanish by splitting along it and passing to the boundary by continuity, giving local primitives.
Taking the imaginary part of the expansion at \(x\) shows \(\omega_i'(x)\ge1\).

The open interval of values of \(\omega_1(x)\), \(x>2\), cannot meet the support of \(\lambda\).
In fact
\[
 \int|\omega_1(x+\mathrm i y)-t|^{-2}\,d\lambda(t)
       =\frac{-\Im G_\sigma(x+\mathrm i y)}
                       {\Im\omega_1(x+\mathrm i y)}=O(1)
\]
locally uniformly.
Fatou's inequality gives the same local bound at \(y=0\).
Integrating in the real image variable over any compact interval inside the image shows that its interior has zero \(\lambda\)-mass, since \(|v-t|^{-2}\) has divergent integral around \(v=t\).
The image extends to positive infinity by the derivative bound.
This proves \(\omega_1(x)>b_1\) and likewise \(\omega_2(x)>b_2\), and gives (9) by continuity.

As \(x\downarrow2\), the divergence in (9) forces \(\omega_i(x)\downarrow b_i\).
By (8), \(b_1+b_2=2\).
Subtract two from the sum identity there, multiply by \(G_\sigma(x)\), and let \(x\downarrow2\).
Since \((v-b_1)G_\lambda(v)\to\lambda(\{b_1\})\) by bounded convergence at the upper endpoint, we obtain
\[
                  \lambda(\{b_1\})+\rho(\{b_2\})=1+\sigma(\{2\}).
\]
Replacing the three laws by their reflections gives the lower endpoint identity, since \(K(w)\) becomes \(-K(-w)\) and (6) persists.
The endpoints of each input are distinct under the nonscalar assumption.
Adding the two identities, their left sides total at most two and their right sides at least two.
Both input laws are therefore supported precisely on their two respective endpoints.

<a id="prime"></a>
## The coefficient obstruction at a prime near the degree

Continue under the nonscalar assumption on both limiting laws.
The earlier integer factor argument shows that each translated polynomial has two fixed distinct algebraic roots containing all but \(o(n)\) roots with multiplicities, each fixed root having positive limiting proportion.
Choose \(0<\delta<1/8\) small enough that each of the four proportions exceeds \(3\delta\).
For all sufficiently large \(n\), choose a prime \(l\) with
\[
                          (1-\delta)n<l\le n .
\]
This follows from [Dus10, Theorem 6.11, p. 10](../audits/literature/Dus10/readme.md#weighted), since the sum of \((\log l)/l\) over primes in that interval tends to \(-\log(1-\delta)>0\).
I use the recorded statement with both arguments above its fixed cutoff, without rechecking the numerical estimates.

Work over an algebraic closure of \(\mathbb F_l\).
The two fixed roots of each input remain distinct after reduction, since only finitely many primes divide the nonzero integer norm of their difference.
Both are algebraic integers by monicity.
Thus every root multiplicity in either reduction is at most \((1-2\delta)n<l\) for large \(n\).
The two counts of distinct reduced roots are \(o(n)\), since all but \(o(n)\) of the roots came from two fixed values in each list.
These assertions can be checked at any one prime over \(l\) in a splitting field containing the fixed roots and the remaining roots.

Write \(r=n-l\) and let \(s\) be the number of distinct reduced roots of \(p\).
I claim that some \(a_i\) is nonzero modulo \(l\) for
\[
                                r<i\le r+s .                           \tag{10}
\]
Indeed let \(U\) be the monic polynomial on those distinct roots, each taken once.
For \(\bar p\) there is the equation
\[
               U\bar p'=V\bar p,\qquad \deg V\le s-1,
\]
by summing the logarithmic derivatives of the linear factors with multiplicities.
If (10) fails write \(\bar p=X^l B+C\) with monic \(B\) of degree \(r\) and \(\deg C\le l-s-1\), allowing \(C=0\).
Then
\[
                 X^l(UB'-VB)=VC-UC'.
\]
The right side has degree less than \(l\) if nonzero.
Thus \(UB'=VB\) and \(B'/B=\bar p'/\bar p\).
Comparing residues at every reduced root gives its multiplicity in \(B\) congruent modulo \(l\) to its multiplicity in \(\bar p\).
Both multiplicities are less than \(l\), so they are equal.
This would imply \(\deg B\ge n\), a contradiction.

Take the first such \(i>r\) and likewise the first \(j>r\) with \(b_j\not\equiv0\bmod l\).
Their sum is at most \(2r+o(n)<n\).
Multiply the coefficient of \(X^{n-i-j}\) in (1) by \(n!(n-i-j)!\).
Integrality requires the result to vanish modulo \(l\).
In the resulting sum every term with either index at most \(r\) has a factorial divisible by \(l\).
Every other pair of indices with this sum, except \(i,j\), has a vanishing coefficient modulo \(l\) by minimality.
The surviving term \((n-i)!(n-j)!a_i b_j\) is nonzero modulo \(l\).
This contradiction excludes the two nonscalar limiting laws.

<a id="conclusion"></a>
## The exceptional roots and integer means

If (2) fails there is a subsequence on which every integer has multiplicity bounded away from the full fraction in each input.
Take the opposite translations in (4) and pass to simultaneous limits.
Neither can be a point mass by the first integer factor argument, contradicting the preceding result.
This proves (2).
Once a root of multiplicity \(n-o(n)\) is translated to zero by another pair of opposite shifts, the uniform bounds stay valid since that root was bounded.

For (3) suppose there is a sequence violating any such separation as \(n\to\infty\).
Subtract from each input its own integer mean.
This translates the output by an integer, preserving integrality.
The centered roots are bounded by (4), and at least one of the two centered variances tends to zero in the sense that their minimum tends to zero, by (2).
Let \(h,k\) be half the sums of squared centered roots of \(p,q\).
They are positive integers since the inputs are nonscalar and the second coefficients of the centered lists are \(-h,-k\).
But \(hk=o(n^2)\), whereas
\[
                             n(n-1)\mid 6hk .                          \tag{11}
\]
For completeness, this [centered coefficient condition](Yin_C_G1003_v1.md#variance) uses only integrality after the translations, even when the centered roots are outside the initial interval of that test.
In degree \(n-4\), (1) gives the sum of the two fourth coefficients plus \(hk(n-2)(n-3)/(n(n-1))\).
Modulo \(n\) the numerator factor \((n-2)(n-3)\) equals \(6\), and modulo \(n-1\) it equals \(2\).
Coprimality proves (11), the required contradiction.

A root of modulus at least \(2+\epsilon\) in (3) contributes at least \(\operatorname{arcosh}(1+\epsilon/2)>0\) to the lift.
At bounded degree there are only finitely many monic integral lifts of bounded measure by the elementary symmetric coefficient bounds.
For a nonzero scalar multiple with integer coefficients, the scalar is the leading coefficient, hence a nonzero integer.
If its modulus is at least two the total measure is at least \(\log2\), and a unit scalar leaves the original integral case.
This proves the claimed uniform gap.

A scalar zero input simply gives back the other polynomial.
The conclusion for nonintegral means still permits an almost scalar input with a growing number of exceptional roots.
The bounds concern the entire lift and provide no gap for an arbitrary factor of a convolution or for all integer polynomials.

## Assessment history

### Decision almost-scalar-input

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:31 |
| status | proved |
| reason | I adopt (1)–(11) after R2963. I checked the opposite shifts, the finite truncation in the inverse transform comparison, the boundary limits at both ends, and the factorization of the coefficient at the prime just below the degree. The atom argument and convergence proof are local. The centered coefficient test also applies after separate integer translations even though those translations can move the output roots. The assertion for arbitrary means still permits a growing number of exceptional roots in an almost scalar input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1003 v2](#statement) | Concentration of one input at an integer if an integral finite sum stays near the trace interval, and a uniform gap for the full reciprocal lift of nonscalar inputs with integer means. |
| argument | [Input range](#bounds) | Extreme-root comparison and opposite integer shifts. |
| argument | [Integral limits](#integer) | Atoms and the contribution from increasing irreducible degrees. |
| argument | [Inverse transforms](#transform) | A direct finite formula limit for varying bounded lists. |
| argument | [Atoms](#analytic) | A compact fixed point argument and the mass outside the atoms. |
| argument | [Two endpoints](#edges) | Forcing two atomic input laws from both divergences. |
| argument | [Coefficients modulo a prime](#prime) | Contradiction from two pairs of fixed roots. |
| argument | [Integer means](#conclusion) | Remaining multiplicities, centering and the scalar multiple cost. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Finite symmetric additive formula. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#mss15-u001) | Real-rootedness at the checked statement scope. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [C1003 v1](Yin_C_G1003_v1.md#gap) | Reciprocal lift calculation. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Comparison on a disk with multiplicity. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| dependency | [C904 v341](Yin_C_G0904_v341.md#arcs) | Reflected distances for the integer discriminant. |
| dependency | [Enc26](../audits/literature/Enc26/readme.md#uniform) | Uniform polynomial approximation on a compact interval. |
| dependency | [AP16](../audits/literature/AP16/Yin_U001.md#transforms) | Inverse Cauchy transform convention. |
| dependency | [Dus10](../audits/literature/Dus10/readme.md#weighted) | Prime in a fixed proportional interval by the weighted estimate. |
| dependency | [C1003 v1](Yin_C_G1003_v1.md#variance) | Centered integer coefficient condition with the degree four argument repeated here. |
| support | [AP16](../audits/literature/AP16/Yin_U001.md#indexing) | Earlier cumulant approach and the series convention. |
| support | [Bel06](../audits/literature/Bel06/Yin_U001.md#subordination) | The transform system verified directly for the limiting laws. |
| support | [Bel06](../audits/literature/Bel06/Yin_U001.md#continuous) | Comparison with the nonzero continuous component. |
| review | [R2963](../audits/reviews/Yin_R_G2963_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-almost-scalar-input)
