---
author: Yin
---

# Independent review of the reduction from power returns to a four-term equation

## Finding

I found no mathematical gap in the full reduction, its converse or the two stated equivalences in [C345 v1007](../../claims/Yin_C_G0345_v1007.md#statement) at the cited input scopes.
The forward implication requires $\mu\to0$, $X\to\infty$ and $b=o(X)$.
It gives the equation on the original $\alpha$, even when a power has lost degree.
The proof gives neither a uniform gap for the varying factors in (4) nor a supply of low-cost returns for arbitrary shrinking records.
This is an intermediate proof review with no Claim adoption or Task verdict.

I completed this review at 2026-12-27T19:38 UTC as a delegated Codex reviewer for Sheng Yin (Yin), the human record author.
I worked in a fresh isolated context and took no part in proof development or repair.
I checked the entire working candidate at SHA-256 `3B94851FAC6DCFB22A19D63C25E24B859E01305D822C9A37A86691179F449FF9`.
I received the fixed input, the original question and the requested checks without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories and selectors withheld.
I then compared the fixed input decisions, review scopes and source evidence with the uses below.

### Fibre counts and heights

For the primitive minimum, $m(P_i)=d_i i h_0$ includes the leading coefficient.
Eventually both extreme coefficients of $P_1$ have modulus one, and Smyth's strict threshold gives conjugacy to the inverse.
Inversion pairs the conjugates of every power without fixed points.
Coprimality precludes a pole at $x=\alpha^q$, since the leading term of the full pullback would survive there.
The image is a conjugate of $\alpha^j$, so the inclusion of its field in $\mathbb Q(x)$ gives exactly $e$ extensions over each image.

I checked the label argument in v1005 with possible collisions under powering.
The class products preserve $\mu$, so their degree tends to infinity by bounded-degree finiteness.
The alternating group on the block of a different image label, omitting the original label if necessary, still acts on at least five letters.
Every derived subgroup of its preimage surjects onto that perfect group.
The action on the original inverse pair of classes is solvable by the class swap, cyclotomic action and translations.
A sufficiently deep derived subgroup could then fix $\alpha$ and move the image label, contradicting rationality of the map.
Thus switching the rows if necessary gives $y=\zeta\alpha^j$ with $\zeta$ torsion and leaves the pullback unchanged by reciprocity.

For each selected root $\beta$ above $y_i$, the quotient $\beta^j/y_i^q$ is torsion at every embedding.
The positive multipliers $eq/j$ and $eq/j\pm1$ of $\log|y_i|$ give all of (6) by the unit property.
The coefficient columns at zero and at the top are nonzero, and irrationality of $y_i$ prevents cancellation of either endpoint.
Gauss's lemma makes $T/P_q$ primitive, so its measure is the sum of the absolute heights of all its roots with multiplicities.
Conjugacy gives the same sum in each residual fibre, including further copies of selected roots and all finite-place contributions.
The product of these residual roots is $M_i/Z_i$ up to sign, proving (7).
In the small-height arguments below the local root bound after division by the actual leading coefficient costs a factor of two only at infinity.
It applies uniformly even when a quadratic drops degree or the coefficients vary with the chosen indices.

### Interior means and endpoint alternatives

For v1003 the source is $P_j$ of degree $d_j\ge D\to\infty$, with $M=X+b$, $Y=jh_0<X$ and $B=1+M+Y=O(X)$.
Reversing at grade $n$ preserves coprimality since one top entry is nonzero, and reverses the full pullback at grade $nd_j$ without changing content or measure.
A row interchange to put a nonzero constant first leaves the determinant index unchanged.
The first-derivative recurrence in v1003 applies before its presentation threshold.
Its content bound uses the first nonzero determinant, and its conditional proximity estimate retains the mean $Y$.
In particular the exceptional proportion is at most $1/d_j+\eta_0/2$ at the stated cutoff, and after absorbing one quarter of the mean the coefficient of the next mean is at most $1/2$.
Starting at any $0<s\le1/g$, the terms are bounded by a constant times $2^{-k}(B+\log(1/(gs))+k\log4)$.
The remainder vanishes for each fixed input since the boundary mean is finite.
Monotonicity extends the estimate to larger $s$, and the reversed pair gives the other half of (8).

For (9), dividing by the initial monomial costs $ks$ in the lower bound and leaves a nonzero algebraic integer as constant coefficient, whose mean logarithm is nonnegative.
Each designated zero contributes at least $\log^+|\beta|^{-1}-s$ by centered Jensen, also at the boundary.
Embedding coefficients and zeros together preserves all $d_q/[E_x:\mathbb Q]$ distinct zeros, each with $\mathbb E_\infty\log^+|\beta|^{-1}=qh_0$.
Here $\theta=R(x)R(x^{-1})$ belongs to $\mathbb Q(x)$ and is torsion by conjugacy of the inverse, hence belongs to $E_x$.
A failure of either coefficient identity in (10) would give order at most one for $W_\theta$.
At $s=1/e$ the lower bound is $-1+d_j(X-1)/[E_x:\mathbb Q]$.
By (5) and $d/d_j\le j<q$ we have $e<Xd_j/\mu$, so the upper bound $O(X+\log(2e))$ is smaller eventually.
Indeed $[E_x:\mathbb Q]\ll(\log D)^4$ and $d_j\ge D$, while $\log(2e)\ll\log(2Xd_j)$.
The zero polynomial already satisfies both identities.

Multiplying a unit by a nonzero rational scalar cannot decrease height, by using the coprime numerator and denominator as projective coordinates with the unit in the first entry.
If $V_0=0$, then $U_n=0$ and $b\ge X+Y$, contradicting $b=o(X)$.
If $U_0=0$, then $V_n=0$ and $b\ge X-Y$.
On this branch $e\ge2$ would cost at least $X/2$, so $e=L=1$ and $(q-j)h_0\le b$.
For $U_0V_0\ne0$, both top entries are nonzero and (10) makes $\theta$ rational, hence a sign.
Inversion gives $Z_iZ_{i'}=1$ and $t_it_{i'}=\theta$.
The product of the two residual ratios has height $2h(\lambda)$, giving (12) and excluding $c^2=\theta$.

If $Y\ge\epsilon X$ on this last branch, then $e\le1/\epsilon$ and $j/q\ge\epsilon e$.
Dimitrov's house bound gives $du\ge(\log2)/4$ for the nontorsion monic irreducible input of degree greater than one, hence $qu/X=du/(e\mu)\to\infty$.
The Poisson denominator for the pair rescaled by $\exp(-1)$ has value $\exp H(1)$ at zero and bounds both analytic quotients by one.
At $\exp(1)x_*$ the numerator quotient changes from its central value by at most $2\exp(1-qu)$ by the geometric series.
This is negligible beside $\exp(-H(1))$ by (8), and the denominator quotient is nonzero there.
Consequently $\exp(-ju)\ge\exp(-H(1))/2$, contradicting the lower bound on $j/q$.
This proves $Y=o(X)$ and then $h(c)\ge X-o(X)$ by the projective bound $h(t_i)\le h(c)+Y+\log2$.
A torsion ratio of distinct $y_i,y_\ell$ would give a torsion ratio of their products $Z_i,Z_\ell$, so $h(t_i/t_\ell)\le4b$.
The cleared quadratic at $c$ is nonzero by evaluation at $y_i$, since $y_\ell\ne y_i$ and $y_i^2\ne\theta$.
Its coefficients have height $o(X)$, a contradiction.
Comparing $y$ with $\alpha^j$ and $\theta/y$ with $1/y$ gives $y=\alpha^j$ and $\theta=1$.
The selected fibres on this branch are now exactly the torsion-quotient classes of the conjugates of $x$.

### Common rotations

Over $\mathcal A(y)$ the splitting action on $x^j=y^q$ is multiplication by $\mu_{m_0}$, so each fibre is a union of these orbits.
The fixed power $x^{m_0}$ generates $\mathcal A(y)$ over $\mathcal A$ by the degree bound $m_0$ for adjoining $x$ back.
Fixing that power preserves the torsion class, hence fixes $y$.
The ordinary degree lost in passing to $x^{m_0}$ is at most $m_0$ and at least $m_0$ by base extension.
The formula $[\mathcal A F:\mathcal A]=[F:F\cap\mathcal A]$ therefore gives unchanged abelian intersection $E_x$.
Comparing $x$ and $y$ gives $e=m_0[E_x:E_y]$.
Since $E_x$ is abelian, the intermediate field $\mathbb Q(y)E_x$ has the required degree and equals $\mathbb Q(x^{m_0})$.

That extension of $\mathbb Q(y)$ is Galois, so it contains $\beta^{m_0}$ for every $\beta\in S_1$.
For $\delta=\beta/x$ this puts the root of unity $\delta^{m_0}$ in $E_x$.
The orbit inclusion gives $m_0\mid L$, and the generators then give $\mu_{L/m_0}\subseteq E_x$.
The prime-power totient factors yield $\varphi(v)^2\ge v/2$, proving (15).
For every $\tau$ fixing $E_x$, the ratio $\tau\delta/\delta$ lies in $\mu_{m_0}$, so $\delta\tau x$ belongs to the fibre of $\tau x$.
This keeps the same $\delta$ in $J_\delta$ at every designated reciprocal zero.
An order below $L$ would yield $-1+d_j(X-e/L)/[E_x:\mathbb Q]$ at $s=1/L$ against $O(X+\log(2L))$ by (8) and rotation invariance.
The comparison follows from (5) and (15) before using any part of (13).
Dividing by a reversed row with nonzero constant shows that each coefficient of the quotient at $0<k<L$ would have to be fixed by all the factors $\delta^{-k}$.
The generated group has order $L$, so these coefficients vanish.
This gives $g^*\ge L$, agreement of the normalized $Q_i$ modulo $z^L$ and then $H^*(1/L)\ll X$ by (8).
When $L=1$ the constant terms already suffice.

### The logarithmic derivative and its singular values

A common $r$ in the indicated open interval avoids the finite lists of moduli for every embedding, including the missing rotations.
In (16) the nonnegative defect $D_i$ has integral bounded above using the constant coefficient $c_i$ in Jensen.
The positive part of $\log|c_i|$ is bounded by $H^*(-\log r)+\log2+\log^+|y_i|$.
Its mean controls the negative part by integrality, so subtracting the defects and restoring the normalizations costs $O(1+X)$ in mean by (13) and $Y<X$.
This argument needs no bound on $n$.

After removal of the disk zeros the analytic logarithm exists on a slightly larger disk.
At each strictly positive index its Taylor coefficient is twice the corresponding Fourier coefficient of the real boundary part.
For $\rho=\exp(-1/L)$ the absolute kernel integral in (17) is $2\rho/(L(1-\rho^2))=1/(L\sinh(1/L))\le1$.
Multiplication by $B_FB_G$ cancels the poles of the logarithmic derivative, including at common zeros.
The remaining inner terms are bounded in mean by the Cauchy estimate and $L(1-\rho)\gg1$.

The lower triangular matrices multiply exactly on germs, even for meromorphic functions with poles away from zero.
For an analytic symbol the trace norm bound follows by integrating the rank-one matrices with entry $z^{v-u}$, giving coefficient $f_{u-v}$ under probability arclength.
The maximum exterior-power norm gives subadditivity of $\Phi$ on products, and concavity gives the bound by $L\log(1+\|M\|_*/L)$.
The Blaschke multiplier at $\rho z$ is a contraction with determinant $B_*(0)^L$.
Its inverse therefore costs exactly $-L\log|B_*(0)|$ in $\Phi$, with mean at most $2Lb$ by (7).

After multiplication the inner terms have trace norm $O(L)$.
The identity $Q_i=A_iG_i$ splits the outer difference for the residual factors into the difference for the $Q$ factors minus that for the $G$ factors.
By (17) the contribution of the $Q$ factors has trace norm $O(L\Lambda_{i\ell})$.
For a reflected selected factor the new parameter is $\omega^a/(r\overline{\xi})$, retaining the phase.
In either radial case the common scalar has modulus below one.
The sum over a full period of $|\sum_{a\in S}\omega^{ak}|^2$ is $Le$.
After the derivative factor $1/L$, the squared coefficient sum through $L-1$ is at most $e/L$, since the constant coefficient is zero.
Each coefficient occurs at most $L$ times, so the squared Hilbert–Schmidt norm is at most $e$ and the trace norm at most $\sqrt{Le}\le L$.
The contraction preserves these upper bounds.
Averaging the resulting logarithm using (16) gives (18) with the full term $2b$ after division by $L$.

### Translation and the separated Fourier rectangle

Automorphisms of a common normal field fixing the image value act transitively on the selected roots and induce affine permutations of the phases.
Quotienting by the translation stabilizer preserves density and the relative symmetric difference with the translate by one.
In the quotient the acting affine group injects into the multiplier group $G$, so $|G|\ge p$ for the new size $p$.
If $d(1)=o(p)$, invariance and subadditivity give $d(t)=o(p)$ uniformly on $J\cup(J+1)$ for $J=G-G$.
Summing overlaps gives $|J\cup(J+1)|\le(1+o(1))p$.
For $t=u-v$, intersecting $G-u$ and $G-v$ in $J$ yields more than $|G|/2$ choices of $g$ with $g,g+t\in G$.
Any two differences thus have a common such $g$, proving closure under subtraction.
The subgroup $J$ meets $J+1$, hence contains the generator, contradicting the assumed density deficit.
This proves (19) uniformly as the embedding varies.

With columns normalized by $1/\sqrt L$, the projections for $S$ and $S+1$ are diagonal in the same Fourier basis.
Their squared Hilbert–Schmidt distance counts the symmetric difference exactly.
The band $|u-v|\le\delta L$ costs at most $4\pi^2\delta^2 e$ in (20).
Symmetry and the upper bound four on the weight give mass $\gg_\epsilon e$ in the unweighted region $u-v>\delta L$ for small fixed $\delta$.
Partitioning into intervals of diameter at most $\delta L/4$ uses a bounded number of intervals even when they are singletons.
A rectangle carrying the required mass has all differences at least $\delta L/2$ and at most $L-1$.
Rank at most $e$ and norm at most one force at least $c'_\epsilon e/2$ singular values at least $\sqrt{c'_\epsilon/2}$.

At each such difference $k$, (13) makes the coefficient of the normalized logarithmic derivative of $Q_i/Q_\ell$ vanish.
The negative sign from removing $G_i$ cancels the sign of its derivative coefficient, and inversion of the fibre conjugates the phases.
Thus the two terms in (21) are exactly $(r\rho\xi)^k P_{uv}$ and $-(r\rho/\xi)^k\overline{P_{uv}}$ with the original radial powers.
The factor $1/L$ is already in $P_{uv}$.
For $|\xi|\ge1$ the minimum row and column scales of the first term have product at least $\exp(-3)|\xi|^{\delta L/2}$ since $(r\rho)^L\ge\exp(-3)$.
The second term has operator norm at most one by the same separation.
Rank approximation gives the singular value bounds under restriction, inverse diagonal multiplication and perturbation by this second term.
Taking positive logarithms absorbs the range below twice the perturbation bound in $O_\epsilon(e)$.
For $|\xi|<1$ the required lower bound follows from nonnegativity.
Averaging and dividing by $L$ gives $c_\epsilon e qh_0-O_\epsilon(e/L)$, since $x$ is a unit.
This contradicts (18) for any fixed density deficit and proves (22).

### The coefficient of degree L

Completing a coset adds $L-e$ roots, each of height $qh_0$.
The ratio $z_i/Z_i$ equals $x_i^{L-e}$ times torsion, so (11) or (12) gives (23) with $h(C_i)=o(X)$.
Equality of two $z_i$ would identify the torsion classes on the nonzero endpoint branch, and on the other branch $L=1$ already gives distinctness.
Also $L\le g^*\le n$.
The coefficient of $Q_i/Q_\ell$ at $L$ is $-p_i+p_\ell$ because of agreement through $L-1$.
The completed factors add $z_i-z_\ell$, giving precisely (24).

For $F=A_iH_\ell$ and $G=A_\ell H_i$ the constant terms are one, hence $E_{i\ell}=[z^L](F-G)$.
At finite places the product of the local maxima for the two lists of linear factors bounds this coefficient even with cancellations.
At infinity each completed factor has nonnegative logarithmic mean and positive part at most $\log2+\log^+|z_i|$ for its index.
Thus (16) bounds the mean absolute logarithm of the new ratio by $O(1+X)$ using $\Delta=o(X)$.
At degree $L$ the normalized derivative cancels the exponent exactly, leaving $r^L E_{i\ell}$ and zero lower coefficients.
After multiplication by $B_*$ only its constant enters there.
Cauchy's formula at $\rho$ and (17) cost an absolute factor and $1+\Lambda$, since $(r\rho)^L\ge\exp(-3)$.
The loss at $B_*(0)$ is bounded by the archimedean root contributions for the same two lists.
Adding finite contributions and using concavity gives (25) with $2b+2\Delta$ and an additive $O(1)+\log(1+X)$, uniformly in the indices.
This also covers a vanishing coefficient.

### Inverse pairs and the two exponents

When $U_0V_0\ne0$, the denominator $1-cy_i$ and numerator $y_i-c$ are independent as linear forms since $c^2\ne1$.
Thus $p_i=p t_i+p_0$ with rational scalars.
When $U_0=0$ the slope is $V_{n-1}/U_n$.
A zero slope would make $h(x-x^{-1})=o(X)$ by (25), so the equation $T^2-(x-x^{-1})T-1=0$ at $x$ would contradict $h(x)=X$.
Now (10) makes $\theta$ a rational sign here too, so inversion pairs the fibres and $C_{i'}=1/(\theta C_i)$ on both branches.

In (26) we have $u_i=E_{i1}$.
Subtracting the inverse equation and multiplying by $z_i$ gives (27) because $t_i=z_i/C_i$ and $t_{i'}=\theta C_i/z_i$.
If every polynomial vanishes identically, then $C_i=p$ and $\theta p^2=1$ force $\theta=1$ and $p=\pm1$.
This contradicts $h(x/y)=(q-j)h_0>0$ when $U_0=0$ and gives case I with $a=c$ and $\sigma=p$ otherwise.

Any nonzero polynomial in (27) forces $h(p)\gg X$ by its bounded degree, the bound $h(p)+o(X)$ on its coefficient heights and $h(z_i)=X+\Delta$.
In particular $p$ differs from every $C_i$ eventually.
Multiplication gives the cross term $-p(\theta C_i+C_i^{-1})$ in (28).
If all pair sums of the $u_i$ agree, subtraction forces both the pair products and $\theta C_i+C_i^{-1}$ to agree, by the height bound at $p$.
This allows at most two values each of $u_i$ and $C_i$, hence at most four distinct $z_i$, contrary to $d_j\to\infty$.
Two unequal sums therefore give $B_0=sp+v$ by division by a nonzero difference of small height.
After substitution every coefficient of the quadratic in $p$ has height $o(X)$, so all vanish.
The resulting sum and product give $s^2=\theta$ and the unordered pair $-sC_i,-1/(sC_i)$.
Choosing $v_i=-sC_i$ would force $(C_i-p)(t_i+s)=0$, impossible since $h(t_i)\ge X-o(X)$.
This leaves (29) for every index.
For $\theta=-1$, complex conjugation permutes all triples and reverses the sign of $s$.
Subtracting the two identities gives $p=1/(s^2 C_i)$, contradicting its height.
Thus $s=\pm1$, and multiplying (29) by $C_i$ gives (30), which makes the $C_i$ distinct.

On the nonzero endpoint branch, equating the expressions for $p$ as functions of $T$ at $T=c$ gives degree at most two after clearing.
Here $h(y_i)=Y=o(X)$ and $h(C_i)=o(X)$, so the height of $c$ forces identities.
Evaluation at $-s$ is regular since $y_i\ne-s$, and gives the common value $(C_i+C_i^{-1})/2$.
This contradicts distinctness for $d_j>2$, leaving the identity case of (27).

For $U_0=0$, (30) gives $x_i=-s(C_i-a)/(1-a C_i)$ with $a=1/p$.
A torsion ratio of distinct $x_i,x_\ell$ would give a polynomial of degree at most two with small coefficient heights at $a$.
It is nonzero by testing at $C_i$, since $C_i\ne C_\ell$ and $h(C_i)=(q-j)h_0>0$.
This contradicts $h(a)\gg X$.
For $y=\beta^j$ with $\beta/\alpha$ torsion we must therefore have $\beta^q=x$.
An automorphism sending $\alpha$ to $\beta$ fixes $x$ and $R(x)$ and sends $\alpha^j$ to that fixed value, giving $y=\alpha^j$.
Thus $C_1=\alpha^{q-j}$ and case II has $\sigma=-s$.
In both cases the height excludes $a=0,\pm1$, and comparison of the two squared moduli at an exterior conjugate gives $|a|<1$.

### Degree loss, size and converse

In case I the two heights are $X+\Delta$ and $Y$, and in case II they are $X$ and $(q-j)h_0\le b$.
For $z=\alpha^N$ and $w=\alpha^K$ the two inverse denominators are nonzero by $a^2\ne1$ and nontorsion.
The projective bounds give $|h(a)-h(z)|\le h(w)+\log2$, so $\log B\sim X$.
The rational inverse identifies $\mathbb Q(z)=\mathbb Q(w)$, equal to $\mathbb Q(y)$ through $w=y$ in I and $z=x$ with $e=1$ in II.
In I a torsion quotient of two $z_i$ identifies their original fibres, and in II the exclusion holds for $x$ by the preceding argument.
Since $w^N=z^K$, a torsion quotient for two images of $w$ forces the same for $z$ and thus equality of the embeddings.
The same applies to $y$ in II by $y^q=x^j$.

Every power of $y$ therefore generates $\mathbb Q(y)$.
For an index $i$ attaining $D$, the field $\mathcal A(\alpha^{ij})$ has degree at most $D$ by inclusion and at least $D$ by minimality.
It equals $\mathcal A(y)$, so $d_j=D[E_y:\mathbb Q]\ll D(\log D)^4$ by (5).
The four exponents $0,K,N,N+K$ are distinct and the primitive coefficient vector has height $\log B$ and ratio degree one.
C944 v6 (1) applies to the whole list even with a vanishing proper subsum.
Thus $X\gg\log D\sim\log d_j$, completing (3).
For a strict record, the norm to a proper power subfield $F$ would have degree below $d$ and positive measure $\mu/[F:\mathbb Q(\mathrm N_{\mathbb Q(\alpha)/F}\alpha)]$ since extensions agree in modulus.
Strict minimality excludes this, giving $e=L=1$ and $N=q$ on records.

The inverse map has integral rows of joint gcd one and determinant $\sigma(B^2-A^2)\ne0$.
The primitive pullback is nonzero, vanishes at $\alpha^N$ and has degree at most $d_K=d_N$, hence is $\pm P_N$ and gives $b=0$.
Clearing (1) gives (4), and a zero of $1-az^K$ cannot solve the cleared equation since $a^2\ne1$.
With $g=\gcd(K,N)$, the coefficients $\sigma A,-\sigma B$ and sign $-\sigma$ in v869 reproduce all four terms after dilation.

Failure of divergence gives a subsequence with bounded $b$.
In v1006 (1) both arguments of the minimum diverge, so $X\to\infty$ on this subsequence and $b=o(X)$.
Hence (4) holds there, and (3) also excludes such a subsequence if $X=o(\log d_j)$.
In reverse, shrinking nontorsion factors are eventually unit minima by their two extreme coefficients, and the constructed returns have zero cost.
Both directions keep the same $P_1$, preserving the record restriction.
No further conclusion about the four-term family enters this argument.

### Source evidence and limits

I found the direct source identifications sufficient for these uses.
I used Den09 v1 §1 and Smy08 v2 pp. 322–327 for the normalizations, Hay59 Part I §1.2 (1.2) for the centered formula, and the recorded statement of Dim19 v1 Theorem 1 for the house.
The reciprocity input uses Smy71 p. 169 with $\exp\mu$ below its threshold.
For (5) the minimizing power in C944 v6 preserves the abelian intersection and total measure.
The AD07 rational-base estimate gives $\mu\gg[\mathbb Q(\alpha)\cap\mathcal A:\mathbb Q](\log\log(5D))^3/(\log(2D))^4$ with an absolute constant, using the auxiliary quadratic field in the source record.
This gives both logarithmic bounds and $D\to\infty$.

The reviewed working hashes in R2346, R2348 and R2359 match prefixes of their respective inputs before the appended assessments.
I could not match the pre-assessment body of v1006 to the working digest in R2363, and the selected decision records a clarification of the final strict-record specialization.
I checked the current statement and phase argument of (1) directly.
Bounded $b$ and bounded $X$ put $1+b+X+Y$ below the v1003 threshold eventually and give bounded presentation length.
After substitution of the $q$th power and the shift by $\pm j$ in the second row, the two rows occupy distinct residues modulo $q$ and yield a nonzero relation even if both new entries vanish at $x$.
Bounded length would bound term count and projective height over $\mathcal A$ despite the phase, contradicting C944 v6 (1).
The normalized presentation estimate used in v1006 also follows from the mass and rounding bounds of C147 v203, where the small weights contribute at most $2|S|\sqrt\epsilon$ to the sum of their powers $3/2$.

I used the separate fixed reviews of C944 v1, v2, v4 and v5 at the scopes entering v6.
In particular the degree estimate permits varying fields and the relative discriminant comparison uses the same root field after compression.
For ND26, Hexagon 2612.05226v1, I retain the cited limits of the individual section reviews and the two-step Witt specialization of Ser26 at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
The latter relies on the recorded correspondence with the solution export and reported external kernel checks.
I used local evidence without repeating the source proofs, compiling Lean or running kernel checks.
The comparison with C917 v85 supplies context for the matrix method.
The estimates in (17)–(21) stand on their derivations in the candidate.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0345_v1007.md#origin) | I checked which cost is assumed negligible and which range is taken from v1006. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1007.md#statement) | I checked the quantifiers, both cases in (2), all of (3), the converse and the two equivalences. |
| [Finding](#finding) | [Root heights](../../claims/Yin_C_G0345_v1007.md#fibres) | I checked orientation, the extension count, (5)–(7), residual multiplicities and the root bound. |
| [Finding](#finding) | [Interior means](../../claims/Yin_C_G0345_v1007.md#interior) | I checked reversal, pre-threshold iteration and Jensen over the designated roots in (8)–(10). |
| [Finding](#finding) | [Endpoint coefficients](../../claims/Yin_C_G0345_v1007.md#endpoints) | I checked all zero patterns, (11)–(12), the house argument and the first exclusion of phases. |
| [Finding](#finding) | [Common rotations](../../claims/Yin_C_G0345_v1007.md#rotations) | I checked the fixed fields, the stabilizing rotations, (14)–(15) and the order argument for (13). |
| [Finding](#finding) | [Disk estimates](../../claims/Yin_C_G0345_v1007.md#disk) | I checked the common radii, integrability, the normalization in (16) and both parts of (17). |
| [Finding](#finding) | [Singular values](../../claims/Yin_C_G0345_v1007.md#upper) | I checked (18) for germs, determinant cost, reflection and trace norms with unrestricted residual degree. |
| [Finding](#finding) | [Affine action](../../claims/Yin_C_G0345_v1007.md#affine) | I checked transitivity, the stabilizer quotient, uniform overlaps and the subgroup argument in (19). |
| [Finding](#finding) | [Fourier rectangle](../../claims/Yin_C_G0345_v1007.md#projection) | I checked the mass in (20), separation, both diagonal scalings in (21) and averaging to obtain (22). |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0345_v1007.md#coefficient) | I checked the missing roots, the sign in (24) and the local and averaged costs in (25). |
| [Finding](#finding) | [Inverse pairs](../../claims/Yin_C_G0345_v1007.md#pairs) | I checked the slope, rationality of the sign, the degenerate quadratics and the eliminations in (26)–(30). |
| [Finding](#finding) | [Power identification](../../claims/Yin_C_G0345_v1007.md#powers) | I checked evaluation at the common parameter, the lift to the original root and the modulus condition. |
| [Finding](#finding) | [Heights and degrees](../../claims/Yin_C_G0345_v1007.md#size) | I checked the inverse formulas, power preservation, the least abelian degree and the coefficient bound. |
| [Finding](#finding) | [Converse](../../claims/Yin_C_G0345_v1007.md#converse) | I checked primitivity, exact degree, both subsequence arguments and the range $X=o(\log d_j)$. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v1007.md#limits) | I checked the remaining obligations for the four-term factors and for the existence of returns. |
| [Finding](#finding) | [Primitive pullback](../../claims/Yin_C_G0345_v919.md#pullback) | I matched normalization and zero multiplicities. |
| [Finding](#finding) | [Image formula](../../claims/Yin_C_G0345_v1005.md#statement) | I checked (1) with arbitrary powers and map degree. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_G0345_v1005.md#labels) | I checked the image stabilizer and the actual field inclusion. |
| [Finding](#finding) | [Coefficient height](../../claims/Yin_C_G0944_v6.md#statement) | I checked (1) for four rational terms and for bounded length with phases. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0944_v6.md#compression) | I checked the minimizing power, its abelian intersection and (5). |
| [Finding](#finding) | [Sublist](../../claims/Yin_C_G0944_v6.md#coefficients) | I checked the bound for a list with possible proper vanishing subsums. |
| [Finding](#finding) | [Source parameters](../../claims/Yin_C_G0345_v1003.md#statement) | I checked the height normalization and the threshold used by v1006. |
| [Finding](#finding) | [First derivative](../../claims/Yin_C_G0345_v1003.md#first) | I checked the unrestricted recurrence (9) and the initial estimate (10). |
| [Finding](#finding) | [Circle means](../../claims/Yin_C_G0345_v993.md#common) | I checked monotonicity for each coprime pair. |
| [Finding](#finding) | [Poisson denominator](../../claims/Yin_C_G0147_v199.md#separation) | I checked the analytic bounds at the rescaled radius. |
| [Finding](#finding) | [Cyclic extension](../../claims/Yin_C_G0345_v775.md#compression) | I checked the power degree and Galois base change used in (14). |
| [Finding](#finding) | [Matrix comparison](../../claims/Yin_C_G0917_v85.md#volume) | I checked the methodological comparison only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the relative norm and degree preservation for every power. |
| [Finding](#finding) | [Four-term family](../../claims/Yin_C_G0345_v869.md#statement) | I matched signs, coefficients and arbitrary dilation only. |
| [Finding](#finding) | [Bounded range](../../claims/Yin_C_G0345_v1006.md#statement) | I checked divergence of both terms in the minimum in (1) with the actual degrees. |
| [Finding](#finding) | [Phase relation](../../claims/Yin_C_G0345_v1006.md#phase) | I checked disjoint residue classes and the split at the inverse threshold. |
| [Finding](#finding) | [Presentation length](../../claims/Yin_C_G0147_v203.md#estimate) | I checked the normalized length bound used in the phase argument. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength and the leading coefficient. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked degree division, local weights and the zero convention. |
| [Finding](#finding) | [House](../literature/Smy08/Yin_U001.md#smy08-house) | I used the Dim19 v1 statement for degree greater than one. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered signs, initial monomial and boundary zeros. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold used by v1005. |
| [Finding](#finding) | [Abelian height](../literature/AD07/Yin_U001.md#rational-base) | I checked the uniform constant and the powers of the logarithms in (5). |
| [Finding](#finding) | [ND26 evidence](../literature/ND26/readme.md#independent) | I checked the limits of the linked reviews for the arithmetic inputs. |
| [Finding](#finding) | [Local discriminant](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked the finite comparison used in C944 v6 (10). |
| [Finding](#finding) | [Tower](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the relative degree factor in the discriminant identity. |
| [Finding](#finding) | [Ser26 evidence](../literature/Ser26/Yin_U001.md#verification) | I checked the limits of the transcription and the reported external checks. |
| [Finding](#finding) | [R2346](Yin_R_G2346_v1.md#finding) | I matched the first iteration with variable source height. |
| [Finding](#finding) | [R2348](Yin_R_G2348_v1.md#finding) | I matched the label and powered field argument. |
| [Finding](#finding) | [R2359](Yin_R_G2359_v1.md#finding) | I matched the compression and general coefficient conclusion. |
| [Finding](#finding) | [R2363](Yin_R_G2363_v1.md#finding) | I compared (1) with the current bounded-cost argument. |
| [Finding](#finding) | [R2355](Yin_R_G2355_v1.md#finding) | I checked the scope of the relative ramification input to v5. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#finding) | I checked the scope for varying fields and projective coefficients. |
| [Finding](#finding) | [R2356](Yin_R_G2356_v1.md#finding) | I checked the scope of the width, lattice and plane constructions. |
| [Finding](#finding) | [R2353](Yin_R_G2353_v1.md#finding) | I checked the scope of the varying-field degree implication. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#finding) | I checked the evidence limits for the two Witt steps. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#finding) | I checked the scope of ND26 §2 with the two-step input. |
| [Finding](#finding) | [R2340](Yin_R_G2340_v1.md#finding) | I checked the scope of §3 with the separate closed-disk argument. |
| [Finding](#finding) | [R2338](Yin_R_G2338_v1.md#finding) | I checked the coverage of the relative discriminant inequality in §4. |
| [Finding](#finding) | [R2339](Yin_R_G2339_v1.md#finding) | I checked the scope of the geometric and cover estimates in §§5–6. |
| [Finding](#finding) | [R2341](Yin_R_G2341_v1.md#finding) | I checked the conditional scope of the fixed-polynomial assembly in §7. |
