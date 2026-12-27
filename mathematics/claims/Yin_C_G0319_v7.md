---
author: Yin
---

# The minimum information rate of a stationary integer correction

<a id="origin"></a>
## Question and method

I developed this argument for Sheng Yin on 27 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and [S30](../strategies/Yin_S_G0030.md#mechanism).
A strategy delegate examining changes of the two uniform representatives suggested charging the mutual information rate between the input and correction.
I ask how much of that charge can be saved by changing the lift and the joint law while keeping the observed process fixed in distribution.
First I compress integer corrections into representatives of their residues on long blocks.
Then I compare the resulting minimum with the entropy of an explicit finite alphabet attached to the observed process.
This comparison works with neutral roots.
The [earlier hyperbolic argument](Yin_C_G0303_v1.md#homoclinic-entropy-equality) concerns a prescribed coding of independent inputs.
Here the law of the output is prescribed and the corrections can be arbitrary.

<a id="statement"></a>
## The minimum for a prescribed output

Let \(P\in\mathbb Z[X]\) be monic irreducible of degree \(d\), with \(|P(0)|=1\) and positive [total logarithmic measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\(\mu=\sum_{P(\alpha)=0}\log^+|\alpha|\).
Write \(S\) for the forward shift on bilateral sequences and \(\mathbb T=\mathbb R/\mathbb Z\).
Fix a stationary process \(x\) on \(\mathbb T\) with \(P(S)x=0\) almost surely.
For its lift \(y_i\in[-1/2,1/2)\), define
\[
                        U=P(S)y,\qquad h_x=h(U).
\]
Here \(U\) is integer valued with finite alphabet since \(y\) is bounded.
For a stationary discrete process \(V\) of finite one-coordinate entropy write \(h(V)=\lim_N H(V_{[0,N)})/N\), using natural logarithms and integer intervals.
We use this specific code in the definition of \(h_x\), without assuming any theorem about a generating partition.

For an integrable stationary integer process \(W\) put
\[
  R_N(W)=\sum_{j=0}^{N-1}W_j X^{N-1-j}\pmod{P}
                \quad\text{in }\mathbb Z[X]/(P),\qquad
                   h_P(W)=\lim_N \frac{H(R_N(W))}{N}.                \tag{1}
\]
Given the two prescribed laws of \(x,W\), vary all jointly stationary realizations and integrable real lifts \(Y\) of \(x\), allowing additional randomness.
For \(C=P(S)Y-W\), put
\[
   \mathcal I(W,C)=\lim_{N\to\infty}
                N^{-1} I(W_{[0,N)};C_{[0,N)}),\qquad
                  \kappa(W,x)=\inf\mathcal I(W,C).
\]
The infimum uses the whole indicated class, with the input law unchanged.
For discrete variables \(I(D;E)=H(D)+H(E)-H(D,E)\).

**Theorem.**
All rates above exist, \(0\le h_x,h_P(W)\le\mu\), and
\[
      \boxed{\quad h_P(W)-h_x\ \le\ \kappa(W,x)\ \le\ \mu-h_x.\quad}    \tag{2}
\]
The estimates are valid if the infimum is restricted to independent \(W,x\) as well.
For a fixed joint law the infimum over lifts alone has the [exact formula](#fixed).
In particular when \(h_P(W)=\mu\) the minimum cost in the sense of infimum is \(\mu-h_x\).
There is a finite alphabet input attaining \(h_P(W)=\mu\) for which the cost is realized with a bounded lift.

For the independent differences of Poisson variables of mean \(\mu/4\) each used in [C319 v3](Yin_C_G0319_v3.md#statement), use the one-frequency pressure \(p_P\) defined there.
Then
\[
      \mu-h_x-p_P(\mu)\le\kappa(W,x)\le\mu-h_x ,
      \qquad
      \kappa(W,x)=\mu-h_x+o(\mu)\quad(\mu\to0^+),                     \tag{3}
\]
with uniform error in the prescribed output law.
Consequently replacing the raw entropy rate of corrections by this information price makes an \(o(\mu)\) cost equivalent to \(h_x/\mu\to1\).
This gives a direct test of the proposed saving with independent side observations.

<a id="rates"></a>
## Rates and the bound for any integer input

The [finite entropy rules](Yin_C_G0933_v76.md#masked) apply here with finite entropies, using [truncation for countable laws](Yin_C_G0933_v157.md#rounding).
A finite first absolute moment of an integer variable suffices by comparison with weights \(\exp(-|k|)\) using the [weight inequality](Yin_C_G0933_v152.md#image).
Both full words and residues on two adjacent blocks determine their respective concatenations, the latter by multiplying the first residue by \(X\) to the length of the second and adding the second residue.
Thus the block entropies are subadditive by stationarity.
This applies also to joint observations of a word in one process and a residue in another.
Dividing into blocks of any fixed length and a shorter remainder shows that each normalized entropy tends to its infimum.
Information rates exist by subtraction.

For any integrable stationary integer process \(V\),
\[
                                 h_P(V)\le\mu .                      \tag{4}
\]
For clarity, identify the remainder coefficients in the power basis with \(\mathbb Z^d\), then evaluate at all roots of \(P\), taking real coordinates at real roots and real and imaginary parts at one member of each conjugate pair.
The resulting real linear change of coordinates is invertible by the Vandermonde determinant.
Its image of the integer lattice has a bounded fundamental parallelepiped of positive volume.
At a root \(\alpha\) each coordinate of the residue has expected absolute value at most
\[
                 M_\alpha=N(1+\mathbb E|V_0|)\max(1,|\alpha|)^N.
\]
Use the same bound on both real coordinates for each nonreal pair.
Index the \(d\) bounds by \(M_i\).
The sum over this lattice of the weights \(\exp(-\sum_i |z_i|/M_i)\) is at most \(c_P\prod_i M_i\).
Indeed the logarithm of the weight varies by at most a fixed constant from each lattice point to its translated parallelepiped since all scales are at least one.
Integrate over the disjoint interiors and use the product integral \(2^d\prod_i M_i\).
The weight inequality gives \(H(R_N(V))\le N\mu+O_{P,V}(\log(2N))\), proving (4).
The same bound for \(h_x\) will follow from the code calculation below.

<a id="endpoints"></a>
## Changing an integer lift

If \(Z\) is any jointly stationary integrable integer process, then \(R_N(P(S)Z)\) is determined by the entries of \(Z\) on \([0,d)\) and \([N,N+d)\) for \(N\ge d\).
Indeed the contributions of \(Z_i\) for \(d\le i<N\) have weights \(X^{N-1-i}P(X)\), which vanish modulo \(P\).
The entropy of the residue is thus at most \(2dH(Z_0)\), uniformly in \(N\).
Adding \(P(S)Z\) to \(V\) changes \(H(R_N(V))\) by at most that bound and has the same effect bound on \(H(W_{[0,N)},R_N(V))\).
Both assertions follow by disclosing the endpoint contribution in either direction.

<a id="code"></a>
## The bounded code and its residues

For the specific bounded code above we claim
\[
                               h_P(U)=h(U)=h_x .                    \tag{5}
\]
The first inequality \(h_P(U)\le h(U)\) follows immediately from (1).
For the other direction, compare two possible lifts \(y,y'\) taking values in \([-1/2,1/2)\) with the same length \(N>d\) residue of their codes.
Their difference word in the reversed powers is a multiple \(P(X)F(X)\) with \(F\) integral of degree at most \(N-1-d\), allowing zero.
Write \(F=\sum_{i=d}^{N-1}b_i X^{N-1-i}\) and put \(b_i=0\) elsewhere.
Then \(P(S)b\) equals the difference of the two code words on \([0,N)\), by multiplying the powers.
Consequently
\[
          v_i=y_i-y'_i-b_i,\quad 0\le i<N+d,\qquad
               (P(S)v)_j=0\quad(0\le j<N).
\]
Its first and last \(d\) entries have absolute value at most one.
The components of this real solution modulo one give the discrepancies of the two circle words.

For every fixed \(\eta>0\), all these real discrepancies admit a net of bounded cardinality \(K(P,\eta)\) in maximum norm, independent of \(N\).
Use the [companion decomposition](Yin_C_G0319_v3.md#state).
The state at time zero is bounded in a fixed box and so is the state at \(N\).
The stable and neutral projections at zero propagate forward with bounded operator norms, and the expanding projection at \(N\) propagates backward with bounded operator norms.
These facts use diagonalization, including for all neutral roots.
Discretize these bounded projections with mesh sufficiently small depending only on \(P,\eta\).
Adding their propagated approximations at times \(0,\ldots,N\) recovers the first coordinates and the final \(d\) entries up to error \(\eta\).
For each possible residue fix one reference word.
Adding the resulting net to that reference modulo one and disclosing one index therefore gives a circle approximation to the actual word in maximum distance at most \(\eta\).

Here are the details for passing a cut of the circle, including atoms at the cut.
Let \(s=-1/2\bmod1\) and reveal flags for \(0<\|x_i-s\|_{\mathbb T}\le 3\eta\) for \(0\le i<N+d\).
Their common probability \(\epsilon(\eta)\) tends to zero as \(\eta\downarrow0\).
At an unflagged site, if the approximation is within \(2\eta\) of the cut use \(-1/2\) as the real value.
Then the true site is exactly at the cut.
Otherwise lift the approximation into \([-1/2,1/2)\).
The error on unflagged sites is at most \(\eta\) in real distance.
Take \(0<\eta<1/10\) with \(\eta\sum |[X^j]P|<1/2\).
Every entry of \(U\) using only unflagged sites is recovered by rounding.
For all other entries disclose their symbols from the finite code alphabet \(\mathcal A\).
Their conditional entropy given the flags is at most the expected number of affected positions times \(\log|\mathcal A|\).
With binary entropy \(h_2\), we have
\[
 H(U_{[0,N)})\le H(R_N(U))+\log K(P,\eta)
     +(N+d)h_2(\epsilon(\eta))
     +(d+1)(N+d)\epsilon(\eta)\log|\mathcal A|.
\]
First let \(N\to\infty\), then \(\eta\downarrow0\).
This gives (5) and hence \(h_x\le\mu\) by (4).
By the endpoint comparison every integrable stationary lift \(Y\) has \(h_P(P(S)Y)=h_x\).

<a id="fixed"></a>
## The exact infimum at a fixed joint law

For the given joint law put \(C^0=U-W\), and define
\[
                 \iota=\lim_{N\to\infty}
                N^{-1}I(W_{[0,N)};R_N(C^0)).
\]
The limit exists by the mixed subadditivity above.
The endpoint argument makes it invariant under changing to any admissible \(C\).
We claim
\[
                        \inf_Y \mathcal I(W,C)=\iota .               \tag{6}
\]
One inequality follows since the residue is determined by the correction word.

For the converse, choose a length \(q>d\).
On every successive block of \(q\) positions write the reversed polynomial of \(C^0\) as \(P F+G\) by monic integer division, with \(\deg G<d\).
Keep only the remainder as an output word, padding it to length \(q\) in the same reversed convention.
This can be done by changing \(y\) by an integer process.
Indeed the negative of the quotient gives a word on positions \(d,\ldots,q-1\) within this block exactly as for \(b\) above.
Applying \(P(S)\) to it produces the negative of the removed term and has support in this same block.
The changed lift is integrable since the quotient is a fixed finite linear transformation of the block at fixed \(q\).
Randomize the origin uniformly and independently over \(q\) positions.
This gives joint stationarity and preserves the given joint law of \(W,x\).
Call the changed correction \(C'\).
Conditional on the random origin, at most \(N/q+2\) remainder symbols determine a length \(N\) word of \(C'\), each with entropy \(H(R_q(C^0))\).
Adding the entropy of the origin once and letting \(N\) grow gives
\[
                              h(C')\le H(R_q(C^0))/q .
\]
Finally for each \(N\), abbreviating \(W_{[0,N)}\) and \(C'_{[0,N)}\) by \(\mathbf W,\mathbf C'\), we have
\[
 I(\mathbf W;\mathbf C')
      \le I(\mathbf W;R_N(C'))+H(\mathbf C')-H(R_N(C')) .
\]
This follows from the chain rule since \(R_N(C')\) is a function of \(\mathbf C'\).
The normalized upper bound tends to \(\iota+h(C')-h_P(C^0)\).
Sending \(q\to\infty\) proves (6).
The same construction proves that the infimum of \(h(C)\) over lifts of this fixed joint law is exactly \(h_P(C^0)\).

<a id="comparison"></a>
## Varying the joint law

On any joint law, observing \(R_N(C^0)\) and \(R_N(U)\) determines \(R_N(W)\) by subtraction.
Thus
\[
  I(W_{[0,N)};R_N(C^0))
       \ge H(R_N(W))-H(R_N(U)).
\]
For the independent joint law, conditional on \(W_{[0,N)}\) the correction residue has exactly the entropy of \(R_N(U)\), since it is then a translate of that independent variable.
Consequently
\[
      \iota=h_P(C^0)-h_x\le\mu-h_x
                      \qquad\text{for independent } W,x .            \tag{7}
\]
Taking limits in the lower bound and using (5)–(7) proves (2).

The finite block collision argument in [C319 v3, (5)](Yin_C_G0319_v3.md#input), or [C933 v148, (9)](Yin_C_G0933_v148.md#averaging), gives \(h_P(W)\ge\mu-p_P(\mu)\) for the stated independent Poisson differences.
Thus (3) follows by (2) and the [uniform pressure theorem](Yin_C_G0933_v136.md#statement).

<a id="haar"></a>
## A finite alphabet that attains the full rate

We include a direct calculation for the bounded code of Haar probability, for comparison with the [classical toral entropy formula](../audits/literature/Smy08/Yin_U004.md#smy08-toral-entropy).
The latter reference identifies the usual entropy normalization.
The proof here calculates the rate of the particular code.

Take \(d\) independent uniform circle coordinates as an initial state and extend by the companion action in both directions.
The matrix is integral unimodular, so the state is stationary with Haar law.
Write \(v\) for the resulting scalar process, \(\tilde v\) for its centered lift and \(W=P(S)\tilde v\).
Any two realizations of one length \(N\) code word have initial lifts differing by a bounded vector whose forward image at time \(N\) is also bounded.
This is because the two real recursions use the same integer forcing throughout.
On a real eigenspace with \(|\alpha|>1\) the initial difference is \(O_P(|\alpha|^{-N})\).
On a plane of a nonreal pair of that modulus the same estimate holds in both real coordinates, by conjugating the action there to a scalar times a rotation.
All other coordinates are bounded at time zero.
The initial states giving the word thus lie in a translate of a box of volume \(O_P(\exp(-N\mu))\) in fixed real coordinates.
The centered initial states have ordinary Lebesgue density one on their cube.
Every atom of the code word therefore has probability at most \(c_P\exp(-N\mu)\), giving entropy at least \(N\mu-\log c_P\).
By (4) and (5), \(h_P(W)=h(W)=\mu\).

Take \(v\) independent of \(x\) and let \(b\) be the centered lift of \(x-v\) on the circle.
Use \(Y=\tilde v+b\).
Then \(C=P(S)b\) is the same finite code of the Haar process \(x-v\), since conditional on the entire \(x\) the independent Haar state is translated and negated.
In particular \(h(C)=h_P(C)=\mu\).
By (6) and its proof, every lift with \(h(C)=h_P(C)\) attains \(\iota\) for that joint law, since the additional term in the upper bound is zero.
Thus (2) is attained by this bounded lift.
No independence between \(W\) and \(C\) is asserted.

<a id="bias"></a>
## Consequences for observing a character

For the unfiltered first coordinate and any \(t>0\), the separation argument in [C319 v3, (6)](Yin_C_G0319_v3.md#separation) gives
\[
                 t\big|\mathbb E e(x_0)\big|\le\mu-h_x+p_P(t).         \tag{8}
\]
Indeed that part only uses integrality of \(P(S)y\), the entropy of its residue and the bounded end records.
Use \(a=0\) there, multiply the Laurent residue by \(X^{N-1}\) to obtain the equivalent reversed convention of (1), and use (5).
Consequently for any realization of the Poisson input and correction,
\[
           t\big|\mathbb E e(x_0)\big|
                   \le\mathcal I(W,C)+p_P(\mu)+p_P(t)
\]
by (3).
The same bound holds for every fixed \(B\in\mathbb Z[X]\) with \(P\nmid B\), replacing \(x_0\) by \((B(S)x)_0\).
To see this, the integral \(d\)-by-\(d\) matrix \(B(T)\) for the companion action has nonzero determinant by irreducibility.
On the torus its kernel is finite.
For a direct entropy argument the lift \(B(S)y\) has forcing \(B(S)U\), and
\[
                           h_P(B(S)U)=h_P(U).
\]
Indeed the difference between \(R_N(B(S)U)\) and \(B(X)R_N(U)\) is determined by the two ends of the input of length at most \(\deg B\) each.
For each shift by \(j\ge0\), the powers missing from the first \(j\) entries and the new final \(j\) entries account for exactly this difference, using invertibility of \(X\) modulo \(P\).
The entropy cost is bounded independently of \(N\), and multiplication by \(B\) modulo \(P\) is injective.
Apply the lift comparison and (8) to the new process.
The inequality after taking the rate has no dependence on \(B\), so the supremum is allowed.

Finally suppose a discrete auxiliary variable \(M_N\) is independent of \(W_{[0,N)}\).
Writing \(\mathbf C=C_{[0,N)}\) and \(\mathbf W=W_{[0,N)}\), we have
\[
        I(\mathbf W;\mathbf C)
           \le I(\mathbf W;\mathbf C,M_N)
           = I(\mathbf W;\mathbf C\mid M_N)\le H(\mathbf C\mid M_N)
\]
for finite \(M_N\), by the chain rule.
The same upper bound for a countable observation follows by successively merging its tail, since \(H(\mathbf C)\) is finite.
Indeed for finite truncations of \(\mathbf C\) the merged tail contributes at most its probability times the logarithm of the alphabet size, and the entropy lost in truncating \(\mathbf C\) tends to zero uniformly under additional conditioning on average.
Thus information independent of the input may reduce an upper allowance, but (2) limits the saving even after optimizing the joint law and the integral lift.
A proof of the original gap by this test would still need an output with \(h_x/\mu\to1\) and a nonvanishing character bias on the same shrinking inputs, or an excess over its exact entropy deficit.
No such law is supplied.

## Assessment history

### Decision minimum-information

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:22 |
| status | proved |
| reason | I accept the proof after R2268. The ambiguity at an atom of the cut is confined to the stated flags. Endpoint contributions are negligible at fixed input before limits in block length, so a change of integral lift achieves the infimum in the limit. The bounded Haar construction realizes the full rate. I checked the v157 prefix against R2260 and confirmed that the extra line feed mentioned by R2268 changes no mathematics. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C319 v7](#statement) | The minimum information rate of a correction, the finite code, and the two calibrations. |
| argument | [Rate existence](#rates) | Subadditivity and the total measure bound. |
| argument | [Lift changes](#endpoints) | The two bounded entropy contributions. |
| argument | [Code entropy](#code) | Real discrepancies, a covering and atoms at the cut. |
| argument | [Fixed joint law](#fixed) | Packing remainders into disjoint blocks and the exact infimum. |
| argument | [Arbitrary laws](#comparison) | The two bounds and the Poisson estimate. |
| argument | [Haar input](#haar) | An exact full rate example. |
| argument | [Bias](#bias) | The unfiltered and filtered observations and independent information. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure convention. |
| dependency | [C933 v76](Yin_C_G0933_v76.md#masked) | Entropy rules. |
| dependency | [C933 v157](Yin_C_G0933_v157.md#rounding) | Countable entropy via truncation. |
| dependency | [C933 v152](Yin_C_G0933_v152.md#image) | The weight bound. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#state) | Companion coordinates. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#input) | The independent word estimate. |
| dependency | [C933 v148](Yin_C_G0933_v148.md#averaging) | Collision probability. |
| dependency | [C933 v136](Yin_C_G0933_v136.md#statement) | Pressure upper bound. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#separation) | The estimate from end records. |
| support | [C303 v1](Yin_C_G0303_v1.md#homoclinic-entropy-equality) | Earlier hyperbolic comparison. |
| support | [Smy08 U004](../audits/literature/Smy08/Yin_U004.md#smy08-toral-entropy) | The usual toral normalization. |
| review | [R2268](../audits/reviews/Yin_R_G2268_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-minimum-information)
