---
author: Yin
---

# Reversal and the common sum of two cancelling pairs

On 29 December 2026 UTC I investigated [the two pairs in S1](../strategies/Yin_S_G0001.md#adaptive-allocation) in draft D179 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I ask whether a minimal relation of length four and rank three can have arbitrarily small positive total logarithmic Mahler measure, and whether the [radial estimate of C974](Yin_C_G0974_v1.md#test) can be strengthened when two pairs cancel until the last rank increase.
The [reversal reduction](#reversal) leaves one common center, and [propagation between circles](#propagation) gives a uniform bound at the last rank increase under a [condition on the inner zeros and poles](#exterior).
The [final example](#example) shows why the full logarithmic mean of the Wronskian alone cannot give the missing power of that order.
No construction of such a relation from a single input is assumed or supplied.

<a id="reversal"></a>
## Reduction to one reversal multiplier

Let \(f_i\in\mathbb Z[z]\setminus\{0\}\) for \(1\le i\le4\) have gcd one and sum zero with no vanishing proper nonempty subsum.
Write \(a_i=\operatorname{ord}_0 f_i,\ d_i=\deg f_i\), and assume
\[
  \mu=\sum_i m(f_i)<\min(\log\theta,\epsilon)
\]
where \(m\) denotes [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure), \(\theta>1\) is the real root of \(x^3-x-1\) and \(\epsilon\) is the [absolute three-line constant](Yin_C_G0345_v1036.md#statement).
Every leading coefficient is a sign, since \(\theta<2\).
By [Smyth's theorem](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) each irreducible factor other than \(z,z-1\), made monic, is reciprocal.
Thus
\[
                f_i(1/z)=u_i f_i(z),\qquad u_i=\pm z^{-a_i-d_i}.
\]

Suppose the \(u_i\) take just two values.
The two equations obtained by summing \(f_i\) and \(u_i f_i\) show that the sum of each group is zero, contrary to minimality.
If there are at least three values, every pair of indices \(i,j\) has an index \(k\) with \(u_k\notin\{u_i,u_j\}\).
In the identity
\[
                 \sum_{\ell:u_\ell\ne u_k}(u_\ell-u_k)f_\ell=0
\]
there are two or three terms, including \(i,j\).
Clear negative exponents and put any scalar factors in the coefficients of the relation.
The remaining multipliers are monomials or monomials times \(1\pm z^b\) for \(b>0\), of measure zero.
The two-term equality or the [three-line result before gcd removal](Yin_C_G0345_v1036.md#statement) forces each irreducible factor other than \(z\) and the cyclotomic polynomials to occur with equal multiplicity in \(f_i,f_j\).
Hence every such factor is absent by the gcd condition, and \(\mu=0\).

For positive \(\mu\) all four multipliers therefore coincide.
Their common sign is positive since otherwise \(z-1\) divides every entry.
Their common exponent is even since otherwise \(z+1\) divides every entry.
Write \(a_i+d_i=2n\).
Then \(f_i=z^n F_i(z+z^{-1})\) with \(F_i\in\mathbb Z[x]\) of degree \(n-a_i\), by the recurrence expressing \(z^j+z^{-j}\) in \(z+z^{-1}\).

<a id="pairs"></a>
## The height of the common sum and the two pair quotients

Take the [two pairs of C974, (7)](Yin_C_G0974_v1.md#fixed), including the [case of equal positive shifts and opposite signs](Yin_C_G0974_v1.md#shifts).
Thus after reordering,
\[
  a_1=a_2=0,\qquad a_3=a_4=a,\qquad
  S=f_1+f_2=-(f_3+f_4)\ne0,\qquad q=\operatorname{ord}_0 S>a .
\]
All initial coefficients are signs by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) after monomial removal, and \(q>a\) makes them opposite within each pair.
For a common reversal multiplier \(z^{-2n}\), reversal of \(S\) gives \(q\le n\) and \(\deg(S/z^q)=2(n-q)\).
Define the two rational functions
\[
               U=-f_1/f_2,\qquad V=-f_3/f_4 .
\]
They have constant one and are congruent to one modulo \(z^q,z^{q-a}\), respectively.
For \(F=U,V\) let \(d(F)\) denote the sum of the degrees of its reduced numerator and denominator, normalized to have constant one.
These are integral polynomials by division by the initial monomials and the polynomial gcd, with the remaining signs chosen at zero.
Let
\[
              B=\frac{d(U)}q+\frac{d(V)}{q-a},\qquad
              H=\int\log\max_i|f_i(\zeta)|\,d\nu(\zeta)
\]
with probability arclength \(\nu\) on the unit circle.
Then
\[
         H\le \log2+\mu/2+
                      \tfrac12\big\|\log|U|\big\|_1+
                      \tfrac12\big\|\log|V|\big\|_1-m(S)
           \ll 1+\mu+(1+\mu)B+B\log(1+B).                          \tag{1}
\]
In particular any sequence in these cases with \(0<\mu\to0\) must have **both** \(H\to\infty\) and \(B\to\infty\).
More generally, if \(a\le (1-\delta)q\) for any fixed \(\delta>0\), necessarily \(q=o(n)\).

To prove (1), put \(X=\max(|f_1|,|f_2|),\ Y=\max(|f_3|,|f_4|)\) on the circle.
Since \(|S|\le 2\min(X,Y)\), we have
\[
              \max(X,Y)|S|\le 2XY .
\]
Take logarithms and integrate, using \(2\log X=\log|f_1|+\log|f_2|+|\log|U||\) and its counterpart for \(Y\), to obtain the first inequality.
For the second, \(m(S)\ge0\), and [C917 v96, (6)](Yin_C_G0917_v96.md#contact) applies to each reduced quotient with weights \(1,-1\), with both measure costs at most \(\mu\), and with \(N=q,q-a\), respectively.

For the divergence, positive measure and gcd one ensure a nontorsion zero of some entry away from zero that is absent from another.
Pass to fixed indices \(i,j\) on any proposed bounded subsequence of \(H\).
The quotient of the two constant-one polynomials obtained by removing their signs and monomials has integral Taylor series and a logarithmic derivative with a surviving nontorsion pole.
Apply [C917 v96, (3)](Yin_C_G0917_v96.md#statement) with empty main lists and these two polynomials as the additional list with weights \(1,-1\).
Their summed measure tends to zero.
The resulting diverging integral of \(|\log|f_i/f_j||\) is at most \(2H-m(f_i)-m(f_j)\), a contradiction.
Now (1) gives \(B\to\infty\), and \(d(U),d(V)\le4n\) gives the final assertion.

The [three-line result](Yin_C_G0345_v1036.md#statement) gives a separate obstruction even when \(B\) is large.
Write \(S=c S_0\) with \(S_0\) primitive and \(c>0\).
If \(m(S_0)<\epsilon-\mu\), use \(c\) as a scalar coefficient in each of the two triples containing \(S_0\).
Every nontorsion irreducible factor other than \(z\) must have the same multiplicity in all four entries, which forces \(\mu=0\).
Since this argument does not depend on the shifts or on \(q\), for an input of positive measure the primitive part of every pair sum has measure at least \(\epsilon-\mu\).

<a id="inner"></a>
## Passing from two pair quotients to an inner circle

Assume the hypotheses on \(S,U,V,a,q\) above with \(0\le a\le q/2\).
There is no need to bound the degrees or to impose a common reversal here.
Write \(P_i\) for the constant-one normalization of \(z^{-a_i}f_i\).
For real \(N\ge1\) set
\[
   r_N=e^{-1/N},\qquad
   H_N=\int\log\max_i|f_i(r_N\zeta)|\,d\nu,\qquad
   K_N=\int\log\max_i|P_i(r_N\zeta)|\,d\nu .
\]
With \(J=1+H_{2q}\), whenever \(1\le N\le q\) and \(N\mu\le1/2\), we have
\[
              \boxed{\quad K_N\ll \log(2J)+e^{-(q-a)/N}J .\quad}     \tag{2}
\]
Thus the loss on a sufficiently small inner circle is logarithmic in the height on the larger circle.
The condition on \(N\mu\) can be replaced by the absence of zeros of the four normalized entries in \(|z|<r_{2N}\) together with a bound on the reciprocal of the Blaschke products used below on \(|z|\le r_N\).

To prove (2), take \((F,b)=(U,q)\) or \((V,q-a)\).
Normalize both entries of \(F\) to constant one and let \(B_F\) be the product of their two [Blaschke factors](Yin_C_G0917_v86.md#reflection) on the disk of radius \(r_{2q}\), obtained by scaling to the unit disk.
For \(D=z\,d/dz\) the function
\[
               R_F=B_F\,\frac{D\log F}{b z^b}
\]
is holomorphic in this disk, since \(F=1+O(z^b)\) and the other poles before multiplication are simple.
We have
\[
             \int |R_F(r_q\zeta)|\,d\nu\ll J .                       \tag{3}
\]
Indeed \(\int|\log |F(r_{2q}\zeta)||\,d\nu\le2K_{2q}\le 2H_{2q}+a/q\) by nonnegativity of the individual normalized means.
Apply the [first derivative estimate of C917 v100](Yin_C_G0917_v100.md#dilation) before taking logarithms, on the scaled disk with \(\lambda=r_q/r_{2q}\) and \(2q\) in place of its \(n\).
The analytic reflected logarithm contributes \(O(qJ)\) in mean absolute value, and multiplying by \(B_F\) preserves the bound since \(|B_F|\le1\).
For the logarithmic derivatives of the two Blaschke factors this multiplication cancels their denominators, giving \(O(q)\) pointwise by Cauchy's estimate.
Now \(b\ge q/2\) and \(r_q^b\ge e^{-1}\), proving (3).

Each zero \(\alpha\) of a normalized entry in \(|z|<1\) has depth \(\log(1/|\alpha|)\le\mu\), by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
Consequently \(-\log|B_F|\) is nonnegative harmonic on \(|z|<r_{2N}\) and has value at most \(\mu\) at zero.
On \(|z|\le r_N\) it is at most \(\mu(r_{2N}+r_N)/(r_{2N}-r_N)\ll N\mu\) by the maximum of the [Poisson kernel](Yin_C_G0917_v86.md#outer), using a limit from smaller radii.
So (3) and monotonicity of the circular mean of the modulus of a holomorphic function give
\[
      \int\left|\frac{D\log F}{b z^b}(t r_N\zeta)\right|\,d\nu
                     \ll J\qquad (0\le t\le1).
\]
Integrate radially with weight \(bt^{b-1}\,dt\) and take the logarithm branch vanishing at zero.
The result is
\[
             \int|\log F(r_N\zeta)|\,d\nu\ll e^{-b/N}J .
\]
Using \(|1-e^w|\le |w|\exp(\max(0,\Re w))\) and concavity of \(\log(1+x)\), we obtain
\[
           \int\log^+\left|\frac{1-F(z)}{z^b}\right|_{z=r_N\zeta}\,d\nu
                      \ll \log(2J)+e^{-b/N}J .                       \tag{4}
\]

Put \(E_U=(1-U)/z^q,\ E_V=(1-V)/z^{q-a}\).
The modulus of \(S/z^q\) is both \(|P_2 E_U|\) and \(|P_4 E_V|\).
The means of \(\log|E_U|,\log|E_V|\) on this circle therefore both equal that of \(\log|S/z^q|\), say \(s\), since the normalized entries are zero-free there and inside.
We have \(s\ge0\) by the nonzero integer constant of \(S/z^q\).
Pointwise off the zeros,
\[
    \max_i |P_i|\le |S/z^q|
          \prod_{F=U,V} \max(1,|F|)\max(1,|E_F|^{-1}) .
\]
After taking logs and integrating this gives
\[
              K_N\le -s+
                   \sum_{F=U,V}\int\big(\log^+|F|+\log^+|E_F|\big)\,d\nu .
\]
This proves (2).

In the case of rank increases \(0,p,q\) from [C974](Yin_C_G0974_v1.md#test), its (1) gives \(J\ll1+\log q\) for bounded \(\mu\).
Thus (2) gives \(K_N\ll\log(2+\log q)\) whenever \(N\mu\le1/2\) and \(1\le N\le q/(2\log(2+\log q))\).
For example, if \(a=0\) and \(\mu\to0\), on each fixed disk \(|z|\le r<R<1\) eventually
\[
         \sup_{|z|\le r}|\log(P_i/P_j)|
                    \ll_{r,R}(r/R)^p\log(2+\log q) .                 \tag{5}
\]
Indeed take a fixed \(N\ge1\) with \(r_N\ge R\), use (2) for \(q\ge N\), and apply the [real-part coefficient argument of C974, (4)](Yin_C_G0974_v1.md#fixed) since the quotients agree with one through order \(p-1\).
For \(q<N\) use the original bound of C974 at that fixed radius.
The exponentially damped term in (2) is bounded for this fixed \(N\).
Unbounded ratios on any such fixed disk would therefore require \(q\to\infty\) and \(p=O_{r,R}(\log\log\log q)\) along a subsequence.

<a id="propagation"></a>
## Large heights persist on smaller circles

The following estimate does not need \(q\mu\) bounded.
Suppose \(\mu\) is bounded, the rank increases are \(0,p,q\) as in C974 and \(N\ge q\).
Along a sequence suppose
\[
               H_N\longrightarrow\infty,\qquad H_{2N}\le C H_N .
\]
Then there is \(c>0\) independent of \(A\) such that for every fixed \(A\ge4\),
\[
               \liminf \frac{H_{N/A}}{H_N}\ge c .                   \tag{6}
\]
We allow the onset to depend on \(A,C\).
The [estimate of C974](Yin_C_G0974_v1.md#test) gives \(N\to\infty\), so \(N/A\ge1\) eventually.
Each \(a_i\le q\), and each pair sum is nonzero with order at most \(q\).
Indeed a constant linear relation on the three independent rows must be a multiple of the sum relation.

Here is the idea.
On the scale \(1/N\) in the angle, divide the logarithms by their local size.
The costs of zeros of the four entries are negligible in the resulting limits, so the limits are harmonic and at least two must be equal at their maximum.
If the maximizing pair can switch, the sum of either pair supplies a superharmonic function that dominates the local size.
To retain an absolute fraction of the height, we transfer the contributions of all nearby angles together.

<a id="windows"></a>
### Harmonic functions on angular intervals

Use \(z=\exp(-w/N)\) with \(w=y+ix\), \(y>0\), and \(x\) of period \(P=2\pi N\).
Write \(\mathbb E_x\) for the normalized integral over one period.
Let \(O_i\) be the zero-free [reflected polynomial](Yin_C_G0917_v86.md#reflection) of \(P_i\) on the unit disk multiplied by \(|c_i|\), where \(c_i\) is the initial coefficient of \(f_i\).
This retains the boundary modulus of \(f_i\) even for \(|c_i|>1\) in the bounded measure case.
Use the functions on this half-plane
\[
 \begin{split}
   u_i&=\log|O_i/O_1|,\qquad e_i=\log|O_i/f_i|\ge0,\qquad
   h=\max_i u_i\ge0,\\
   v_{ij}&=\log|(f_i+f_j)/O_1|\qquad(i\ne j).
 \end{split}
\]
The functions \(u_i\) are harmonic, \(u_1=0\) and \(v_{ij}\) are subharmonic.
For \(1/2< y\le N\), Jensen and \(a_i\le N\) give
\[
  \mathbb E_x e_i\le \mu+y,\quad
  H_{N/y}-\mu\le\mathbb E_x h\le H_{N/y}+4(\mu+y),\quad
  \mathbb E_x\sum_i |u_i|\ll H_{N/y}+\mu+y .                        \tag{7}
\]
In fact \(\mathbb E_x\log|O_i|=m(f_i)\), \(\mathbb E_x\log|f_i|\ge-a_i y/N\), and each positive part of \(u_i\) is bounded by \(h\).
For \(\{i,j,k,l\}=\{1,2,3,4\}\) put
\[
       M_{ij}=\min(\max(u_i,u_j),\max(u_k,u_l)).
\]
Then \(v_{ij}\le M_{ij}+\log2\) by the sum relation, and
\(\mathbb E_x v_{ij}\ge-y-\mu\) by the integer first coefficient of \(f_i+f_j\).
In particular all members \(L\) of the following finite list are superharmonic and satisfy
\[
   \begin{array}{c|c}
           L & \text{continuous lower bound } l\\ \hline
           u_i & u_i\\
           u_i-v_{ij} & u_i-M_{ij}-\log2
   \end{array}
   \qquad
      \mathbb E_x |L|\ll H_{N/y}+1+\mu+y .                          \tag{8}
\]
For the second row use \(v_{ij}^+\le h+\log2\) and its lower mean bound.

Let \(D_0\) be the disk of radius \(1/8\) centered at 1 in the \(w\)-plane, and use ordinary area \(d\sigma\).
Put \(b(t)=\int_{D_0}h(w+it)\,d\sigma(w)\).
By (7) and monotonicity of the radial height,
\[
               H_N\ll\mathbb E_t b(t)\ll_C H_N                     \tag{9}
\]
eventually, with an absolute constant in the first inequality from the half of \(D_0\) with \(y\le1\).

Fix \(A\ge4\) and \(\delta>0\).
For all sufficiently late inputs there is a set \(G\) carrying at least half the integral of \(b\) on which one can choose a row of (8), including the indices, so that
\[
    l(w+it)\ge-\delta b(t)
        \quad(3/4\le y\le 110A,\ |x|\le110A),\qquad
    \int_{D_0} l(w+it)\,d\sigma(w)\ge b(t)/2 .                      \tag{10}
\]
When more than one choice is available take the first in a fixed ordering.
All tests use continuous functions on compact sets and give measurable choices.

To see this, enlarge the rectangle to \(2/3<y<112A,\ |x|<112A\).
With probability proportional to \(b(t)\,dt\), we have \(b(t)\to\infty\) in probability by (9).
The expected integral of \(\sum_i|u_i(w+it)|/b(t)\) over the enlarged rectangle is bounded in terms of \(A,C\) by (7), (9) and \(H_{N/y}\le H_{2N}\).
The corresponding expectation with \(\sum_i e_i\) tends to zero.
If (10) fails on more than half the mass along a subsequence, select failing \(t\)'s with \(b(t)\to\infty\), bounded first integral and second integral tending to zero, using Markov's inequality.
The translated \(u_i/b(t)\) then converge after passage to a subsequence locally uniformly on the enlarged rectangle to harmonic functions \(U_i\).
Indeed the mean value formula gives local uniform bounds from the integral bounds, and differentiation of the [disk Poisson formula](../audits/literature/ABR01/readme.md#selected-poisson-attribution) on smaller disks gives local equicontinuity.
The limits satisfy \(U_1=0\) and \(\int_{D_0}\max_i U_i\,d\sigma=1\).
At each point at least two functions attain the maximum.
Otherwise on a disk with a strictly separated maximum, the logarithms of \(|f_i/O_1|\) divided by \(b(t)\) retain the strict separation off a set of area tending to zero, since the normalized errors \(e_i\) tend to zero in local integral.
This contradicts \(|f_i|\le3\max_{j\ne i}|f_j|\).

Outside the equality sets of nonidentical harmonic functions, the largest function is therefore attained by a group of at least two identical functions.
These points are dense since harmonic functions are real analytic.
If just one group of size at least two occurs among the identical functions, it realizes the maximum everywhere by continuity.
For an index in that group the first row in (8) tends after normalization to this maximum.
Otherwise there are two pairs of identical functions.
Choose \(i,j\) in the pair not containing 1.
The other pair has limit zero, so \((u_i-M_{ij}-\log2)/b(t)\) in the translated coordinates tends to \(U_i-\min(U_i,0)=\max_k U_k\).
In both cases the continuous lower bound divided by \(b(t)\) converges uniformly on the smaller rectangle to the nonnegative maximum of integral one on \(D_0\).
This contradicts failure of (10).

<a id="combine"></a>
### Combining the intervals

Partition the circle of length \(P\) into intervals \(I\) of lengths between \(A/2\) and \(A\), possible eventually.
For each with positive good mass choose the label in (10) carrying the largest integral of \(b\) there.
Write \(G_I\) for its subset of \(G\cap I\), choose any \(t_I\in G_I\) with \(b(t_I)>0\), and put \(d_I=\delta b(t_I)\).
Use \(L,l\) for this label.
Thus \(L+d_I\ge l+d_I\ge0\) throughout the rectangle of (10) translated by \(it_I\).
Write \(I^+\) for \(I\) enlarged at each end by \(1/8\).
For \(x\in I\) and \(7/8\le s\le9/8\) we claim
\[
       L(A+ix)+d_I\ \gg\ \frac1A\int_{I^+}(l(s+it)+d_I)\,dt .        \tag{11}
\]
Use the half-disk \(y>s,\ |w-s-ix|<100A\) inside the translated rectangle, lifting the periodic coordinate to the real line.
Choose a continuous cutoff on the line \(y=s\) equal to one on \(I^+\), supported within distance \(2A\) of \(x\), and between zero and one.
Multiply \(l+d_I\) there by the cutoff, giving nonnegative data \(g(t)\).
Their half-plane Poisson integral has kernel
\[
                \frac1\pi\,\frac{y-s}{(y-s)^2+(\Im w-t)^2}.
\]
This kernel is harmonic above the line and is an approximate identity there by direct integration and scaling.
At \(A+ix\) it is at least \(1/(10\pi A)\) on the support, while on the semicircle it is at most \(1/(98\pi A)\) there.
Subtract \(\int g/(98\pi A)\) from the integral.
It is then a harmonic minorant of \(L+d_I\) by the minimum principle, giving (11).

Integrate (11) in \(s\).
The strip on the right includes every \(D_0+it\) with \(t\in G_I\).
Each point of the strip is in disks with centers in an interval of length at most \(1/4\).
So (10), nonnegativity and Fubini give
\[
           \int_{G_I} b(t)\,dt
                 \ll \int_I |L(A+ix)|\,dx + A d_I ,                \tag{12}
\]
where we also integrated in \(x\in I\).
The disks \(D_0+it_I\) have bounded overlap since the partition intervals have length at least \(A/2\).
Thus \(\sum_I b(t_I)\ll_C P H_N\) by (7) on \(7/8\le y\le9/8\).
The chosen labels carry at least a fixed proportion of the total mass in (9), since the list is fixed.
Sum (12), majorize the selected \(|L|\)'s by the sum over that list and use (8).
This gives absolute constants in the first term of
\[
        H_N\ll H_{N/A}+1+\mu+A+O_C(A\delta H_N).
\]
Take \(\delta\) sufficiently small in terms of \(A,C\) and then let the input index tend to infinity.
This proves (6).

<a id="bounded"></a>
## Uniform heights at the cancellation scale when \(q\mu\) is bounded

Assume the two-pair hypotheses for (2), rank increases at \(0,p,q\) and \(q\mu\le Q\).
For every \(\eta>0\),
\[
                \boxed{\quad K_M\ll_{\eta,Q}
                            1+(M/q)^\eta\qquad(M\ge1).\quad}         \tag{13}
\]
In fact (6) alone gives
\[
                H_M\ll_\eta (1+H_q)(M/q)^\eta\qquad(M\ge q)
\]
for bounded \(\mu\), with the constant allowed to depend on that bound.

For each tuple maximize \(H_N/(N/q)^\eta\) over real \(N\ge q\).
A maximum exists by continuity of the circular means and boundedness on the closed disk for the fixed tuple.
Suppose the maximum diverges along a sequence.
Then \(H_N\to\infty\), \(H_{2N}\le2^\eta H_N\), and if \(N/q\to\infty\) along a subsequence then \(H_{N/A}\le H_N/A^\eta\) for every fixed \(A\) eventually.
This contradicts (6) for sufficiently large fixed \(A\).
Thus \(N/q\le C_0\) on the sequence.
Now (6) with a fixed \(A>C_0+4\) gives \(H_N\ll H_q\), proving the assertion using (6) alone by contradiction if the ratio of the maximum to \(1+H_q\) were unbounded.

Under \(q\mu\le Q\), fix \(A>\max(4,C_0,2C_0 Q)\).
We have \(N/A\le q,\ (N/A)\mu\le1/2,\ 1+H_{2q}\le1+2^\eta H_N\).
Hence (2) gives
\[
            \limsup\frac{H_{N/A}}{H_N}\ll_\eta e^{-A/(2C_0)} .
\]
This contradicts (6) as \(A\) increases.
We have bounded the maximum, which proves (13) since \(K_M\le H_M+a/M\) for \(M\ge q\) and \(K_M\le K_q\) otherwise.

<a id="exterior"></a>
## Allowing deep zeros of the two quotients

There is a stronger replacement for \(q\mu\le Q\) in (13).
For each \(F=U,V\), consider the distinct nonzero zeros and poles \(\alpha\) of the reduced quotient in \(|z|<1\), counted below with weights \(d_\alpha=|\operatorname{ord}_\alpha F|\).
Put \(t_\alpha=\log(1/|\alpha|)\).
Suppose \(\mu\) is bounded and there exist fixed \(\beta>0\), \(C_1<\infty\) and a nonnegative integer \(k\) such that, for each \(F\), after deleting at most \(k\) distinct points,
\[
                \sum_{\text{remaining }\alpha}
                      d_\alpha t_\alpha e^{\beta q t_\alpha}\le C_1 .\tag{14}
\]
Then (13) holds with constants depending on \(\eta,\beta,C_1,k\) and the bound on \(\mu\).
In particular (14) allows any number of zeros and poles of depth \(O(1/q)\), and a bounded number of distinct deeper zeros and poles of arbitrary depth and multiplicity subject to the original measure bound.
The exceptional points may coalesce in the limit.

Suppose \(H_q\to\infty\).
The consequence of (6) before the use of \(Q\) gives \(H_{2q}\ll H_q\).
We show that under (14), for each \(F\),
\[
           \lim_{A\to\infty}\limsup
            \frac{\|\log |F(r_{q/A}\,\cdot)|\|_1}{H_q}=0 .           \tag{15}
\]
Indeed (1) on the circle of radius \(r_{q/A}\) gives
\[
 H_{q/A}\le\log2+\mu/2+A+
             \tfrac12\sum_{F=U,V}\|\log |F(r_{q/A}\,\cdot)|\|_1 .
\]
Here the radial mean of \(\log|S|\) is at least \(-A\) and removing the equal shifts from a pair does not change its quotient.
Thus (15) contradicts (6) at \(N=q\).
Boundedness of \(H_q\) implies (13) by the same growth estimate.

<a id="frequencies"></a>
### The initial Fourier coefficients

Write \(R=r_{2q}\), \(g=\log|F(R\,\cdot)|\), so that \(\|g\|_1\le 2K_{2q}\ll H_q\).
Use \(\widehat g(n)=\int g(\zeta)\zeta^{-n}\,d\nu\).
For each \(|\alpha|<R\) set
\[
       \gamma_\alpha=R/\alpha,\qquad
       u_\alpha=\log|\gamma_\alpha|,\qquad
       w_\alpha=\operatorname{ord}_\alpha F .
\]
The [reflected coefficient identity of C917 v26, (2)](Yin_C_G0917_v26.md#reflection) applied at radius \(R\) gives
\[
        2\widehat g(n)=
          \sum_\alpha w_\alpha
             \frac{\gamma_\alpha^n-\bar\gamma_\alpha^{-n}}{n}
                     \qquad(1\le n<q/2).                           \tag{16}
\]
In fact the formal logarithm of \(F\) vanishes through this range, and reflection replaces each exterior base \(\gamma_\alpha\) by \(1/\bar\gamma_\alpha\).
At \(r_{q/A}<R\) the log modulus differs from the Poisson extension of \(g\) by a function of \(L^1\) norm at most \(\sum_\alpha d_\alpha u_\alpha\le\mu\).
This follows by [reflection](Yin_C_G0917_v86.md#reflection) on the scaled disk and Jensen for each finite Blaschke product.

We use the [second-difference multiplier bound](Yin_C_G0917_v25.md#interpolation).
A smooth symbol of fixed compact support sampled at \(n/m\), \(m\ge1\), gives a convolution kernel of bounded \(L^1\) norm, bounded linearly by its \(C^2\) norm for that support.
The bound applies to finite complex measures as well.
For an integer \(D\ge1\), the [shallow interpolation calculation of C917 v95, (3)](Yin_C_G0917_v95.md#cutoff) gives each unweighted sequence on the right of (16) through \(D\) a two-sided interpolation by a finite measure of total variation at most \(2u_\alpha e^{D u_\alpha}\), allowing the constant term \(2u_\alpha\).
Indeed, after removing the phase, the values are \(\int_{-u_\alpha}^{u_\alpha} e^{vn}\,dv\), and for \(|n|\le D,\ v\ge0\),
\[
     e^{vn}+e^{-vn}=e^{vD}(e^{-v|n-D|}+e^{-v|n+D|}).
\]
The two terms in parentheses are Fourier coefficients of modulated Poisson probabilities.
This proof does not require the exceptional set to be conjugation invariant.

Let \(\chi\) be even and smooth, one on \([-1,1]\) and zero outside \([-2,2]\).
Fix a positive integer \(L\) and set \(\tau=\min(1/4,\beta)\).
Let \(M\) be the largest power of two at most \(\tau q/(2+kL)\), defined eventually as \(q\to\infty\).
Let \(S_M\) multiply Fourier coefficients by \(\chi(n/M)\).
We claim
\[
       \|S_M g\|_1\ll_k(1+L)e^{-L}\|g\|_1+
                                      O_{k,L}(C_1+\mu).             \tag{17}
\]
The constant term has modulus at most \(\mu\).
On the other frequencies up to \(2M\), the nonexceptional terms of (16) after the cutoff cost \(O(C_1)\) in \(L^1\) by (14) and the two-sided interpolation, since \(u_\alpha\le t_\alpha\).
Subtracting the extra constant terms of the interpolants costs at most \(2\mu\).

<a id="recurrence"></a>
### Recovering the exceptional terms from larger indices

Use the bands \(\psi(n/m)=\chi(n/m)-\chi(2n/m)\) for \(m=1,2,4,\ldots,M\), which sum to \(\chi(n/M)\) at each nonzero integer.
On the band \(m\) call an exceptional point active if \(m u_\alpha\ge1\).
For each exceptional point the inactive bands are an initial interval of bands.
If nonempty, their sum gives the smooth cutoff at the last such \(m\), with \(2m u_\alpha<2\).
By the two-sided interpolation their total cost is \(O(d_\alpha u_\alpha)\), apart from a constant term with the same bound.
Summing over the points costs \(O(\mu)\).

For active points work on the positive half of the band, then use conjugation for the negative half.
Let \(h\le k\) be the number of active points and \(D_m\) the sum of their multiplicities.
The negative powers \(\sum_{\rm active} w_\alpha\bar\gamma_\alpha^{-n}/n\) cost \(O(D_m/m)\) on this band.
Indeed \(\bar\gamma_\alpha^{-n}\) at positive frequencies is interpolated by a translated Poisson probability, and \(\psi(x)/x\) on \(x>0\), extended by zero on the negative half-line, is a smooth symbol.
The sum of \(D_m/m\) over all bands is at most \(2\sum_\alpha d_\alpha u_\alpha\) by geometric summation.

For the positive powers set
\[
   a(n)=\sum_{\rm active} w_\alpha\gamma_\alpha^n/n,\qquad
   \prod_{\rm active}(1-\gamma_\alpha^{-Lm}X)
                      =1+\sum_{j=1}^h c_j X^j .
\]
Evaluating the product at each \(\gamma_\alpha^{Lm}\) gives the exact recurrence
\[
     a(n)=-\sum_{j=1}^h c_j\left(1+\frac{jLm}{n}\right)a(n+jLm),
       \qquad
     \sum_{j=1}^h |c_j|\le 2^k\sum_{\rm active}e^{-Lm u_\alpha}.     \tag{18}
\]
It involves distinct points only, even when some multiplicities grow.

For \(m/2\le n\le2m,\ 1\le j\le h\), the shifted indices \(n+jLm\) are at most \(\tau q\).
The list of \(a(n+jLm)\) on that interval admits interpolation by a complex measure of variation
\[
                  O(\|g\|_1+C_1)+O_{k,L}(\mu).
\]
Indeed (16) supplies the full list by modulating \(2g\).
Subtract the nonexceptional part by (14), and subtract the inactive part with \(u_\alpha(2+kL)m<2+kL\) by the same shallow interpolation.
Both interpolants may be modulated without changing their cost.
Restore the active negative powers using their Poisson probabilities and the multiplier \(1/(n+jLm)\) localized to the indicated band.
For this multiplier use a smooth cutoff equal to one on \([1/2,2]\), supported in \([1/4,3]\), divided by \(m(x+jL)\) at \(x=n/m\).
Its cost is \(O(1/m)\), so this last correction is \(O(D_m/m)\le O(\mu)\).

On multiplying (18) by the positive half of \(\psi(n/m)\), the factors \(1+jLm/n\) now cost \(O_k(1+L)\) by the same multiplier bound.
For each distinct point,
\[
              \sum_{m:\,m u_\alpha\ge1}e^{-Lm u_\alpha}\ll e^{-L}
\]
over the dyadic bands.
This proves (17), without a loss in the number of bands.

<a id="tail"></a>
### Damping the remaining frequencies

At radius \(r_{q/A}\) the Poisson multiplier is \(e^{-\rho |n|/M}\) with \(\rho=(A-1/2)M/q\).
For \(\rho\ge1\), its product with \(1-\chi(n/M)\) has kernel of \(L^1\) norm \(O(e^{-\rho/2})\).
Indeed partition the remaining frequencies by \(\psi(n/(2^j M))\), \(j\ge1\).
The symbol on scale \(2^j M\) has \(C^2\) norm \(O((1+2^j\rho)^2e^{-2^{j-1}\rho})\) on fixed support.
Sum the resulting kernel bounds.
For fixed \(L,k,\beta\), the ratio \(M/q\) is bounded below by a positive constant.
First let the sequence index tend to infinity and then let \(A\to\infty\).
The reflection cost and the additive terms in (17) disappear after division by \(H_q\).
The contribution in (15) is bounded by \(O_k((1+L)e^{-L})\) since the Poisson operator contracts \(L^1\).
Letting \(L\to\infty\) gives (15).

Consequently if \(H_q\) tends to infinity along a sequence with \(0<\mu\to0\), then for every fixed \(c>0\) the number of distinct zeros and poles \(\alpha\) of \(U,V\) satisfying \(t_\alpha>c\log(1/\mu)/q\) tends to infinity.
Otherwise on a subsequence delete those points and take \(\beta=1/c\) in (14), using \(\sum d_\alpha t_\alpha\le\mu\).
This leaves open the simultaneous effect of many distinct deep points in a shrinking input.

<a id="example"></a>
## A common reversal center for which the whole Wronskian loses a power

Even for unshifted entries with a common reversal center, one cannot strengthen the [first coefficient estimate of C974](Yin_C_G0974_v1.md#determinant) to
\[
               m_{r_q}(W)\ge 3\log q-O(1),\qquad r_q=e^{-1/q},
\]
where \(W\) is the determinant of three columns with Euler derivatives of orders \(0,1,2\), and \(m_r\) is the circular mean of the log modulus on radius \(r\).
In the [first example of C974](Yin_C_G0974_v1.md#loss) the highest coefficient recovers this lower bound.
The following family has \(m_{r_q}(W)=2\log q+O(1)\), even with all zeros counted in Jensen's formula.

Put \(T_j=z^j+z^{-j}\), including \(T_0=2\), and take an integer \(m\ge6\).
Use
\[
        A=T_2-T_0,\qquad B=T_2-T_1,\qquad H_*=T_m+T_2 .
\]
Before dividing out the gcd take
\[
 (f_1,f_2,f_3,f_4)=z^{m+2}
       \big(AH_*,-A(H_*-B),-BH_*,B(H_*-A)\big).
\]
The two pair sums are \(z^{m+2}AB\) and its negative.
Every term is an integer polynomial of degree \(2(m+2)\) with constant and leading coefficients equal to the respective sign.
All have the same positive reversal sign and center \(m+2\).
Their measures vanish by
\[
            T_j\pm T_k=z^{-j}(1\pm z^{j-k})(1\pm z^{j+k})
                      \qquad(j>k\ge0),
\]
since \(H_*-B=T_m+T_1\) and \(H_*-A=T_m+T_0\).

The constant and linear rows have their two pairs cancelling, and are independent since \(z^2A=1-2z^2+z^4\) and \(z^2B=1-z-z^3+z^4\).
The first pair sum has initial coefficient one at \(q=m-2\).
Consequently the increasing ranks occur at \(0,p=1,q\), with \(\Delta=1\) by using \(f_1,-f_3,f_1+f_2\) as columns.
Any three entries are independent since the sum gives the unique dependence up to scalar.
Dividing all entries by their gcd \(g\) with \(g(0)=1\) preserves the rank increases and \(\Delta\) by triangular row operations.
The reversal multiplier remains common by multiplicativity, and the absence of a common root forces positive sign and an integral center as above.
All roots of \(g\) lie on the unit circle, so \(m_{r_q}(g)=0\).
The product rule divides \(W\) by \(g^3\), leaving the mean in question unchanged.

It therefore suffices to compute before division.
Use the three columns \(f_1,-f_3,f_1+f_2\) again.
After removing the common monomial, with its cube removed from the determinant, these are \(AH_*,BH_*,AB\).
Expand along the third column.
The two by two minors of the first two columns on row pairs \((0,1),(0,2),(1,2)\) are respectively \(O(1),O(m),O(m^2)\) on \(|z|=r_q\).
Indeed the terms involving two undifferentiated copies of \(A,B\) cancel, and all their derivatives through order two are uniformly bounded there, while \(D^j H_*=O(m^j)\) for \(0\le j\le2\).
The third column is bounded, so \(|W|\ll m^2\).
The [initial term of C974, (2)](Yin_C_G0974_v1.md#determinant) gives the matching mean lower bound \(\log(q(q-1))-(q+1)/q\) by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).

Here the common sum already has measure zero and all ratios are bounded on fixed smaller disks, as is also implied by (1).
Thus the example rules out that proposed Wronskian estimate for all small inputs.
It does not exclude using a positive lower bound on the measure of the primitive common sum or improving the upper bound for normalized determinants in the same regime.

## Assessment history

### Decision propagation

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:04 |
| status | proved |
| reason | I accept the reversal reduction, the propagation estimate with its two sufficient depth conditions and the sharp limitation on the Wronskian estimate. The clarified reflection retains the initial modulus used in (7). The argument at (14) controls exceptional points uniformly even when they approach each other, with a fixed bound on their number. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Reversal](#reversal) | The reversal conclusion, pair bounds, radial propagation and depth criteria, and the obstruction from the final example, with the hypotheses of each section. |
| argument | [Pair sums](#pairs) | Both shifts, (1), divergence, degree consequence and every primitive pair sum. |
| argument | [Inner circles](#inner) | (2)–(5), both contacts, zero and reciprocal hypotheses, ranks and fixed disks. |
| argument | [Propagation](#propagation) | Full bounded-measure hypotheses, rank condition and fixed-\(A\) quantifiers in (6). |
| argument | [Angular intervals](#windows) | Initial scalar, (7)–(10), weighted selection, harmonic limits and both multiplicity patterns. |
| argument | [Combination](#combine) | (11)–(12), kernel constants, integration, periodic overlap and absorption. |
| argument | [Bounded product](#bounded) | Growth from (6), maximization and (13) for every positive exponent and all real scales. |
| argument | [Exceptional points](#exterior) | Replacement (14), both reduced divisors and the contradiction using (15). |
| argument | [Frequencies](#frequencies) | (16)–(17), scaling, reflection cost, low frequencies and two-sided interpolation. |
| argument | [Recurrence](#recurrence) | (18), all shifted bands, multiplicities, collisions and uniform summation. |
| argument | [Tail](#tail) | Decay, ordered limits in (15) and divergence of the distinct point count. |
| argument | [Example](#example) | Every integer \(m\ge6\), gcd, ranks, both determinant bounds and scope of the obstruction. |
| dependency | [Three lines](Yin_C_G0345_v1036.md#statement) | Full-support scalar relations, pre-division multiplicities and strict gap. |
| dependency | [Earlier radial estimate](Yin_C_G0974_v1.md#test) | Rank and coefficient conventions, monotonicity and (1) at fixed and varying radii. |
| dependency | [Initial determinant](Yin_C_G0974_v1.md#determinant) | Euler rows, omitted column, pivot minor and first coefficient (2). |
| dependency | [Fixed disks](Yin_C_G0974_v1.md#fixed) | Real-part estimate (4), contact at \(p\) and cancelling pairs (7). |
| dependency | [Shifts](Yin_C_G0974_v1.md#shifts) | Equal positive orders with opposite signs and cancellation through order \(q-1\). |
| support | [Earlier example](Yin_C_G0974_v1.md#loss) | First family only, top degree, coefficient and mean after gcd division. |
| dependency | [Divergence](Yin_C_G0917_v96.md#statement) | First conclusion of (3) with empty main lists, two unit weights of opposite sign and a surviving residue. |
| dependency | [Boundary logarithm](Yin_C_G0917_v96.md#boundary) | Infinite support and the first divergence for the integral quotient. |
| dependency | [Contact bound](Yin_C_G0917_v96.md#contact) | (6) for reduced constant-one factors, both costs and both contact orders. |
| dependency | [Reflection](Yin_C_G0917_v86.md#reflection) | Scaled products, center, multiplicities, reflected modulus and zero-free disk. |
| dependency | [Poisson extension](Yin_C_G0917_v86.md#outer) | Kernel bound and passage at boundary zeros for reflected logs. |
| dependency | [Derivative](Yin_C_G0917_v100.md#dilation) | First derivative before logarithmic averaging with radius ratio \(e^{-1/(2q)}\). |
| dependency | [Fourier identity](Yin_C_G0917_v26.md#reflection) | Signed coefficient formula (2) after scaling, with root order one. |
| dependency | [Multiplier](Yin_C_G0917_v25.md#interpolation) | Second differences for smooth symbols and convolution with finite measures. |
| dependency | [Shallow terms](Yin_C_G0917_v95.md#cutoff) | Per-point modulation calculation in (3) on both frequency signs. |
| dependency | [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability Haar measure and linear factors. |
| dependency | [Smyth](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Monic irreducible factors, excluded roots and strict product threshold. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula after monomial removal, multiplicities and zeros on the circle. |
| dependency | [Disk Poisson formula](../audits/literature/ABR01/readme.md#selected-poisson-attribution) | Reproduction on interior closed disks and differentiation away from the boundary. |
| review | [R2655](../audits/reviews/Yin_R_G2655_v1.md#finding) | Isolated independent review of all sections and the direct inputs, including the normalization in the bounded measure case. |

## Current assessment

[Selected decision](#decision-propagation)
