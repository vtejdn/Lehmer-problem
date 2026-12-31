---
author: Yin
---

# A finite obstruction to the scalar growth inequality for digit expansions

<a id="origin"></a>
## Counting relations after using all shorter equalities

On 31 December 2026 UTC I proposed the [graded algebra of digit expansions](../strategies/Yin_S_G0082.md#mechanism) as a strategy delegate for Sheng Yin and developed this project deduction under [his continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether few new relations at each length can force a positive lower bound for growth per original exponent.
The [integral count over the embeddings](Yin_C_G0345_v560.md#count) then bounds this growth by the total logarithmic Mahler measure.
For arbitrarily long full blocks we overlap two intervals in a set of independent powers before applying the count.
For blocks with gaps the coordinating agent suggested applying the count directly to the whole interval of exponents.

<a id="statement"></a>
## Full blocks and blocks with an initial interval of active digits

Let \(\alpha\ne0\) be an algebraic integer with monic minimal polynomial \(P\) of degree \(d\).
Use natural logarithms and write
\[
                  \mu=m(P)=\sum_{P(\beta)=0}\log\max(1,|\beta|).
\]
We use the [integral normalization of Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, pp. 3–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
The leading coefficient here is one.

For an integer \(a\ge2\) put
\[
 A_n=\left\{\sum_{i=0}^{n-1} c_i\alpha^i : c_i\in\{0,\ldots,a-1\}\right\},
 \qquad h_n=|A_n|,\qquad A_0=\{0\}.
\]
Fix integers \(1\le\ell\le b\) and an alphabet \(D\subseteq A_\ell\) of \(q\ge2\) distinct values.
Write \(Q=h_\ell\).
A word \(x=(x_0,\ldots,x_{j-1})\in D^j\) has value
\[
              v(x)=\sum_{i=0}^{j-1}\alpha^{bi}x_i,\qquad
              H_j=|v(D^j)|,\qquad H_0=1 .
\]
Thus the first \(\ell\) positions in each block of length \(b\) are available for digits.
A letter occurs only once in the alphabet even when several digit strings give its value.

Over any field let \(F\) be the free associative algebra on these letters, graded by word length, and put \(V=F_1\).
Let \(I_j\subset F_j\) be spanned by differences of words of length \(j\) having the same value.
We compare word values in \(\mathbb Q(\alpha)\) for every choice of coefficient field.
These spaces form a homogeneous ideal \(I\).
For \(j\ge2\) and \(N\ge2\) define
\[
 r_j=\dim\frac{I_j}{VI_{j-1}+I_{j-1}V},\qquad
 R_N(t)=\sum_{j=2}^N r_jt^j,\qquad G_N(t)=1-qt+R_N(t).
\]
Write \(G(t)=\lim_{N\to\infty}G_N(t)\) for \(t>0\), allowing \(+\infty\).
The [graph formula](#graph) counts the \(r_j\) independently of the field.
The [scalar growth inequality](#growth) gives \(H_j\ge t^{-j}\) through length \(N\) if \(G_N(t)\le0\).

Put
\[
 s=\min(\ell,d),\qquad g=b-\ell+s,\qquad
 L_a=\begin{cases}
       \log a & \ell\le d,\\
       \log(a^2/(2a-1)) & \ell>d .
     \end{cases}
\]
In particular \(L_2\) is \(\log 2\) or \(\log(4/3)\) in the respective cases.
For all parameters we have
\[
 \begin{aligned}
 \frac{H_N}{q^N}&\le (8abN)^d\exp\big(N(b\mu-\log q)\big),\\
 \frac{H_N}{q^N}&\le (8agN)^d\exp\big(N(g\mu+\log(Q/q)-sL_a)\big).
 \end{aligned}                                                  \tag{1}
\]

**Finite obstruction.**
Fix \(C\ge1\) and \(\eta>0\).
For all sufficiently large \(d\) depending only on \(C,\eta\), if
\[
       g\le Cs,\qquad g\mu+\log(Q/q)\le (L_2-\eta)s,
\]
then
\[
 \boxed{\quad G_N(t)>0\quad(t>0),\qquad
 N=\left\lceil\frac{8d\log(2d)}{\eta s}\right\rceil .\quad}        \tag{2}
\]
The same conclusion holds at every greater length and for the full series.
In particular, for \(D=A_b\) and \(\ell=b\) the hypothesis \(\mu\le\log(4/3)-\eta\) suffices simultaneously for all \(a,b\).
For \(D=A_d\), \(\ell=d\) and \(4d\le b\le8d\), the hypothesis \(8\mu\le\log2-\eta\) suffices with \(N=\lceil 8\log(2d)/\eta\rceil\).
More generally (2) applies eventually on [shrinking strict records](Yin_C_G0933_v35.md#records) to all \(D=A_\ell\) with \(b-\ell\le(C-1)\min(\ell,d)\), taking any fixed \(0<\eta<\log(4/3)\).

**Alphabets with many distinct values.**
Fix \(\delta,\kappa>0\).
For all sufficiently large \(d\) depending only on \(\delta,\kappa\), we also have
\[
 \begin{gathered}
 \mu\le\delta/4,\qquad \log q\ge\delta b,\qquad
 \log q\ge\kappa s\log a\\
 \Longrightarrow\qquad
 G_N(t)>0\quad(t>0),\qquad
 N=\left\lceil (8/\delta+8/\kappa)\frac{d\log(2d)}s\right\rceil .
 \end{gathered}                                                  \tag{3}
\]
Here \(b/\ell\) is unrestricted.
For \(D=A_\ell\) the last size hypothesis holds with \(\kappa=1\), since the first \(s\) powers are linearly independent over \(\mathbb Q\).
Thus (3) includes arbitrarily long active intervals with \(\log h_\ell/b\) bounded below by a positive constant.

**Remaining alphabets.**
For every \(d\), a value \(t>0\) with \(G(t)\le0\) requires
\[
     \frac{\log(1/t)}b\le\mu,\qquad
     q\le 2e^{b\mu},\qquad
     \frac qQ\le 2\exp(g\mu-sL_a).                               \tag{4}
\]
For \(D\subseteq A_b\) and \(\mu\le\log(4/3)-\eta\), taking \(\ell=b\) gives \(q/h_b\le2e^{-\eta\min(b,d)}\).
For two letters on shrinking strict records there is a further [restriction on the spacing](#subsets).
The [unique decoding bound](#decoding) shows why the comparison \(b\le C\ell\) alone cannot replace the hypotheses of (2) or (3) when \(\ell/d\) is unbounded.

<a id="graph"></a>
## The two ends of a word

For words \(x,y\) with \(x\) of length \(i\), concatenation gives \(v(xy)=v(x)+\alpha^{bi}v(y)\).
This proves the ideal assertion and shows that \(F_j/I_j\) has one basis vector per value, hence dimension \(H_j\).
Indeed, in each fiber the differences span exactly the subspace whose coefficients sum to zero.
Also \(I_0=I_1=0\).
The degree-\(j\) part generated by relations of smaller degree is \(VI_{j-1}+I_{j-1}V\), since each shorter relation multiplied up to degree \(j\) has a nonempty prefix or suffix.

For each value \(z\) at length \(j\ge2\), form a bipartite graph with separate copies of the first and last letters occurring in its fiber.
Join \(x\) on the left to \(y\) on the right when a word of value \(z\) begins with \(x\) and ends with \(y\).
Use one edge per such pair.
If \(c_j(z)\) denotes the number of connected components, then
\[
                          r_j=\sum_z(c_j(z)-1).                 \tag{5}
\]
Two words in the fiber with the same first letter have equal suffix values, since \(\alpha^b\ne0\).
Two with the same last letter have equal prefix values.
Their differences generate precisely the contribution of \(VI_{j-1}+I_{j-1}V\) in this fiber.
Following incident edges therefore identifies all words in each component, including all words giving the same edge.
Conversely each generating difference has coefficient sum zero in each component.
The quotient of the word space in the fiber has one basis vector per component, and the remaining relations form the kernel of summing these \(c_j(z)\) coefficients.
This proves (5).

For \(a=2,\ell=d,D=A_d\) we have \(q=2^d\), and \(r_2=q^2-H_2\) since \(I_1=0\).
At \(t=3/(2q)\), strict negativity of \(G_2(t)\) is equivalent to
\[
                      |A_d+\alpha^b A_d|>\tfrac79\,4^d .
\]
In the spaced case of (2), higher relations exclude \(G_N(t)\le0\) even if this pair count holds.

<a id="growth"></a>
## A scalar growth inequality

The dimension estimate (6) is the graded Golod–Shafarevich inequality with \(r_1=0\) and a homogeneous generating family obtained by lifting bases.
I give the dimension argument directly for these choices, as in [Ershov's survey, Theorem 2.1 and (2.1)–(2.2), pages 5–6](../audits/literature/Ers12/readme.md#graded).
For \(j\ge2\) one has
\[
             qH_{j-1}-H_j\le\sum_{i=2}^j r_iH_{j-i}.             \tag{6}
\]
To see this, take \(W_i\subseteq I_i\) spanned by lifts of a basis of \(I_i/(VI_{i-1}+I_{i-1}V)\).
By induction the spaces \(W_i\) generate \(I\) as a two-sided ideal.
The left side of (6) is the dimension of \(I_j/VI_{j-1}\), since \(F_j=VF_{j-1}\) is the direct sum over first letters.
Modulo \(VI_{j-1}\) all products with a nonempty prefix before \(W_i\) vanish.
In each remaining product \(W_iF_{j-i}\) the suffix may be taken modulo \(I_{j-i}\), because \(F_iI_{j-i}\subseteq VI_{j-1}\).
This gives (6).

If \(G_N(t)\le0\) for \(t>0\), then \(qt\ge1\) and \(H_1=q\ge H_0/t\).
Assuming the successive lower bounds through \(j-1\), we have \(H_{j-i}\le t^{i-1}H_{j-1}\) for \(2\le i\le j\).
By (6), for \(j\le N\),
\[
        H_j\ge\left(q-\frac{R_N(t)}t\right)H_{j-1}
             \ge H_{j-1}/t .
\]
This proves the claimed induction.

There is also a lower bound for the sum of the relation dimensions with weights \(q^{-i}\).
Write \(p_j=H_j/q^j\), so \(p_0=p_1=1\) and \(p_j\le1\).
Divide (6) by \(q^j\) and sum over \(2\le j\le N\) to obtain
\[
         1-p_N\le\sum_{i=2}^N r_iq^{-i}\sum_{h=0}^{N-i}p_h
                 \le N R_N(1/q).                               \tag{7}
\]
Put \(K=\max(1,\lfloor d/b\rfloor)\).
There are no relations through length \(K\).
Indeed, when \(jb\le d\), choose one digit expansion of length \(\ell\) for each letter and pad it with zeros to length \(b\).
Distinct words then give different coefficient lists of length at most \(d\), so independence of the powers gives different values.

Suppose \(p_N\le e^{-NL}\) for some \(L>0\).
If \(G_N(t)\le0\), induction gives \(u=qt\ge e^L\), and (7) gives
\[
          \frac{R_N(t)}u\ge u^K R_N(1/q)
                  \ge\frac{e^{KL}(1-e^{-NL})}{N}.
\]
Since \(G_N(t)\le0\) requires \(R_N(t)\le u-1\), we conclude that
\[
 p_N\le e^{-NL},\qquad e^{KL}(1-e^{-NL})\ge N
            \quad\Longrightarrow\quad G_N(t)>0\quad(t>0).       \tag{8}
\]

<a id="count"></a>
## The count at every embedding

For \(m\ge1\),
\[
                        h_m\le(8am)^d e^{m\mu}.                 \tag{9}
\]
We give the [box argument](Yin_C_G0345_v560.md#count) with the full digit range.
At the embedding sending \(\alpha\) to \(\beta\), the modulus of any value in \(A_m\) is at most \(B_\beta=am\max(1,|\beta|)^m\).
Partition each real coordinate interval \([-B_\beta,B_\beta]\) into at most \(8B_\beta\) intervals of length at most \(1/2\), assigning each endpoint to one interval.
Use one coordinate for each real embedding and the real and imaginary coordinates for one embedding of each nonreal pair.
Two values in the same box have difference of modulus less than one at every embedding.
That difference is an algebraic integer, so its norm is an integer of absolute value less than one.
It must vanish, and the two values coincide.
Multiplying the coordinate bounds proves (9).
Since every word of length \(N\) has value in \(A_{bN}\), this proves the first bound of (1).

<a id="overlap"></a>
## Overlapping two intervals of powers

For integers \(1\le r\le\min(\ell,d)\) and \(n\ge r\) we claim
\[
               h_{n+\ell-r}
                \le h_\ell h_n\left(\frac{2a-1}{a^2}\right)^r . \tag{10}
\]
We use [Ruzsa's triangle inequality for finite sets, Tao08, revised preprint, Lemma 3.2, p. 5](../audits/literature/Tao08/readme.md#triangle).
For nonempty finite subsets \(X,Y,Z\) of an abelian group, \(|X-Z||Y|\le |X-Y||Y-Z|\).
Indeed choose one representation \(w=x_w-z_w\) for each difference.
The map \((w,y)\mapsto(x_w-y,y-z_w)\) is injective since its sum recovers \(w\) and then its first coordinate recovers \(y\).

Take
\[
           X=A_{\ell-r},\qquad Y=-\alpha^{\ell-r}A_r,\qquad
           Z=-\alpha^{\ell-r}A_n .
\]
Then \(X-Z=A_{n+\ell-r}\), \(X-Y=A_\ell\), \(|Y|=a^r\) and \(|Y-Z|=|A_n-A_r|\).
The set \(A_n-A_r\) is a translate of the set of sums obtained from \(A_n\) by increasing the first \(r\) digit ranges to \(\{0,\ldots,2a-2\}\).
In fact the differences of two digits run through all integers from \(1-a\) to \(a-1\).

Enlarge the ranges one at a time.
At the position with direction \(v=\alpha^i\), the current set is a union of translates of \(\{0,v,\ldots,(a-1)v\}\).
Inside each coset of \(\mathbb Z v\) identify consecutive steps of size \(v\) with consecutive integers.
Every maximal run of occupied integers has length at least \(a\).
Adding \(\{0,v,\ldots,(a-1)v\}\) lengthens each run by \(a-1\) before taking their union.
The cardinality therefore increases by a factor at most \((2a-1)/a\).
Consequently \(|A_n-A_r|\le ((2a-1)/a)^r h_n\), proving (10).

If \(\ell>d\), start at \(n=gN\ge d\) and apply (10) with \(r=d\) a total of \(N\) times.
The final length is \(gN+N(\ell-d)=bN\), so
\[
                    h_{bN}\le Q^N e^{-NsL_a}h_{gN}.             \tag{11}
\]
For \(\ell\le d\) this is equality because \(g=b\), \(Q=a^\ell\) and \(sL_a=\ell\log a\).
Using \(H_N\le h_{bN}\) and (9) in (11) proves the second bound of (1).

<a id="finite"></a>
## The uniform lengths

For (2) put \(M=Ns\), so
\[
 \frac{8}{\eta}d\log(2d)\le M
          \le\frac{8}{\eta}d\log(2d)+d .
\]
In particular \(M\ge d\) for large \(d\).
We have
\[
                       a^d e^{-M(L_a-L_2)}\le 3^d .
\]
For \(a=2\) this is immediate.
For \(a\ge3\) and \(\ell\le d\) the exponential is \((2/a)^M\).
For \(a\ge3\) and \(\ell>d\) it is at most \((8/(3a))^M\), since \((2a-1)/a^2\le2/a\).
Both bounds give the assertion.
By (1) and the hypotheses of (2),
\[
                   p_N\le(24CM)^d e^{-\eta M}
                         \le e^{-\eta M/2}
\]
for large \(d\), since \(\log(24CM)\le 2\log(2d)\) eventually for fixed \(C,\eta\).
If \(\ell\ge d\), then \(Ks\ge d\).
If \(\ell<d\), then \(b=g\le Cs\) and \(K\ge d/(2b)\), so \(Ks\ge d/(2C)\).
With \(L=\eta s/2\) the exponent \(KL\) is at least \(\eta d/(4C)\), while \(N=O_\eta(d\log(2d))\).
Thus (8) proves (2).
All the coefficients added to \(G_N(t)\) at later lengths are nonnegative for \(t>0\).

For (3) put \(x=bN\), so \(x\ge(8/\delta)d\log(2d)\) and \(N\ge4d/(\kappa s)\) for large \(d\).
As \(\log(8x)/x\) decreases for \(x\ge1\), substitution of this lower bound for \(x\) gives \(d\log(8x)\le\delta x/4\) eventually.
Also \(d\log a\le N\log q/4\) and \(\mu x\le N\log q/4\).
The first bound in (1) now yields \(p_N\le e^{-N\log q/4}\).
Taking \(L=(\log q)/4\) gives \(KL\ge\delta d/8\), since \(Kb\ge d/2\).
Again \(N=O_{\delta,\kappa}(d\log(2d))\), so (8) proves (3).

<a id="subsets"></a>
## Necessary bounds on a subalphabet

Suppose \(G(t)\le0\) for some \(t>0\).
Then \(G_N(t)\le0\) for all \(N\) and \(H_N\ge t^{-N}\).
By (9) at length \(bN\), taking \(N\)-th roots with all other parameters fixed gives \(1/t\le e^{b\mu}\).

We can also ensure \(H_N\ge(q/2)^N\).
This follows directly if \(qt\le2\).
If \(u=qt>2\), then
\[
             R_N(2/q)\le (2/u)^2R_N(t)
                         \le 4(u-1)/u^2\le1
\]
since every term has degree at least two.
Thus \(G_N(2/q)\le0\) and the same induction applies.
Using this lower bound in (1), taking \(N\)-th roots and letting \(N\) tend to infinity proves the remaining inequalities of (4).

If \(q=2\), write \(D=\{x,y\}\) with \(x\ne y\).
At each fixed length \(j\), the word value for bits \(\epsilon_i\in\{0,1\}\) is
\[
         x\sum_{i<j}\alpha^{bi}+(y-x)\sum_{i<j}\epsilon_i(\alpha^b)^i .
\]
This change of letters preserves every fiber and all the dimensions in (5).
On shrinking strict records, [degree preservation](Yin_C_G0933_v35.md#records) gives \(\deg(\alpha^b)=d\) at every \(b\ge1\).
The \(d\) embeddings give the full list of conjugates of \(\alpha^b\), so its total logarithmic measure is \(b\mu\).
For any fixed \(0<\eta<\log2\), apply (2) to this new input with binary digits and active length and spacing both one.
Eventually, uniformly in \(b\) and in both letters, \(b\mu\le\log2-\eta\) excludes \(G(t)\le0\).
For \(q\ge3\), (4) requires \(b\mu\ge\log(3/2)\).
Hence along shrinking strict records any alphabets admitting \(G(t)\le0\) must eventually have \(b\mu\ge\log(3/2)\).

<a id="decoding"></a>
## When the gap gives unique decoding

For any of the alphabets in the statement, if
\[
                      (b-\ell+1)\mu>d\log(2a\ell),               \tag{12}
\]
then \(H_j=q^j\) for every \(j\) and \(G(t)=1-qt\).
This combines the use of the [last differing block](Yin_C_G0345_v577.md#block) with the [norm at a gap](Yin_C_G0345_v576.md#norm).
We take the norm of the last letter difference itself, so no inverse of \(\alpha\) needs to be integral.

Indeed, in an equality of distinct words let \(i\) be the largest index where the letters differ and write \(z_j\) for the corresponding differences at all indices \(j\le i\).
The nonzero algebraic integer \(z_i\) satisfies
\[
                        z_i=-\sum_{j<i}\alpha^{-b(i-j)}z_j .
\]
For an embedding \(\sigma\) put \(R=|\sigma(\alpha)|\).
Every \(|\sigma(z_j)|\) is at most \(a\ell\max(1,R)^{\ell-1}\) by taking digit expansions.
For \(R>1\) the displayed equality also gives
\[
 |\sigma(z_i)|\le a\ell R^{\ell-1}
            \min\left(1,\frac{R^{-b}}{1-R^{-b}}\right)
          \le 2a\ell R^{-(b-\ell+1)} .
\]
The last inequality follows by separating \(R^{-b}\le1/2\) and \(R^{-b}>1/2\).
Multiplication over all embeddings gives
\[
       1\le |\mathrm N_{\mathbb Q(\alpha)/\mathbb Q}z_i|
             \le (2a\ell)^d e^{-(b-\ell+1)\mu},
\]
contradicting (12).

In particular, at each fixed input with \(\mu>0\) and fixed \(a\), taking \(b=2\ell\) and then \(\ell\) sufficiently large gives unique decoding even for \(D=A_\ell\).
One can make this choice separately at each member of a hypothetical shrinking sequence.
In this example (9) at length \(bN\) and \(H_N=q^N\) give \((\log q)/b\le\mu\) on letting \(N\) tend to infinity.
The attainable rate per original exponent therefore tends to zero on such a sequence.

<a id="controls"></a>
## Two comparisons and the scope of the obstruction

For the [reciprocal units of C1005 v2, (1)](Yin_C_G1005_v2.md#statement), the degrees tend to infinity and the measures lie above a fixed positive constant and below \(\log\theta_0\), where \(\theta_0>1\) solves \(\theta_0^3-\theta_0-1=0\).
The cubic is increasing above one and positive at \(4/3\).
Thus the full alphabets with \(\ell=b\) satisfy (2) with \(\eta=\log(4/3)-\log\theta_0>0\) for every sufficiently large member of this family.

For a comparison where the scalar inequality does yield positive growth despite a relation, let \(\alpha=(1+\sqrt5)/2\), \(a=2\), \(\ell=b=1\) and \(D=\{0,1\}\).
In order of increasing exponent the replacement \(110\mapsto001\) preserves the value since \(1+\alpha=\alpha^2\).
It decreases the number of ones, so it terminates at a word avoiding \(110\).
Two distinct words of the same length avoiding \(110\) have different values.
Indeed, at the largest differing position \(j\), the word with a zero there has no adjacent ones below \(j\), since a run of at least two ones would end at a zero by position \(j\).
Its lower digits contribute at most the finite sum of \(\alpha^{j-1},\alpha^{j-3},\ldots\) down to nonnegative exponents, strictly less than \(\alpha^{j-1}/(1-\alpha^{-2})=\alpha^j\).
The other word already contributes \(\alpha^j\) at that position, and all higher digits agree.

Thus words of the same length and value reduce to the same word.
Telescoping the replacements expresses their difference in the ideal generated by the single word difference \(110-001\).
It follows that \(r_3=1\) and all other \(r_j\) vanish, giving \(G(2/3)=-1/27\).
Here \(d=2\) and \(\mu=\log\alpha>\log(4/3)\), since the other conjugate is \(-1/\alpha\).
For \(\ell=b=1\) the larger threshold \(L_2=\log2\) in (2) comes with the requirement of sufficiently large degree.

The finite obstruction concerns the scalar inequality formed from the dimensions \(r_j\).
It leaves open the use of additional information about dependencies among the relations.
For subalphabets outside the finite bounds, (4) gives necessary conditions and (12) covers one range of spacings.
These comparisons supply no degree-independent positive lower bound for the [unrestricted question](../tasks/Yin_T_G0001_v1.md#contract).

## Assessment history

### Decision minimal-relations

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:22 |
| status | proved |
| reason | I adopt (1) through (12) and both comparisons after R3108 including its dated attribution check. I checked the first and last letter quotient, the direction of the induction at a finite cutoff, the overlap count on cosets of one digit direction and the dependence on all three lengths. The cited form of the graded Golod–Shafarevich inequality matches Ers12. I added that reference in the working version and the reviewer confirmed the two digests. The obstruction holds even with spacings from four to eight times the degree and only the initial degree many active digits. The decoding comparison precludes extending the finite obstruction to all comparable lengths. No lower bound uniform in the degree for the original measure follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1018 v1](#statement) | The scalar growth test using all minimal homogeneous relations fails at an explicit finite length under the two stated sets of hypotheses, uniformly over the allowed digits and spacings. Further necessary bounds and a decoding example distinguish large spacings from the case of full blocks. |
| argument | [Relation dimension](#graph) | Two ends of each fiber and the pair count. |
| argument | [Growth](#growth) | Graded inequality and an obstruction from one finite length. |
| argument | [Embedding bound](#count) | All digit values counted by the integral norm. |
| argument | [Overlap](#overlap) | Using the independent powers in two intervals. |
| argument | [Uniform bounds](#finite) | Dependence on the lengths, number of digits and alphabet. |
| argument | [Selected letters](#subsets) | Necessary rate and the case of two letters. |
| argument | [Gaps](#decoding) | Unique decoding at widely spaced blocks. |
| argument | [Examples](#controls) | Power degree preservation and a single cubic relation. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus integral. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen comparison. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and preservation of degree. |
| dependency | [Ers12](../audits/literature/Ers12/readme.md#graded) | Classical graded dimension inequality. |
| dependency | [Tao08](../audits/literature/Tao08/readme.md#triangle) | Difference sets and the triangle inequality. |
| dependency | [C1005 v2](Yin_C_G1005_v2.md#statement) | Positive measure comparison family. |
| support | [C345 v560](Yin_C_G0345_v560.md#count) | Earlier count over all embeddings. |
| support | [C345 v577](Yin_C_G0345_v577.md#block) | Last differing block. |
| support | [C345 v576](Yin_C_G0345_v576.md#norm) | Norm at a gap. |
| support | [R3108](../audits/reviews/Yin_R_G3108_v1.md#graded-attribution) | Verification of the added classical attribution. |
| review | [R3108](../audits/reviews/Yin_R_G3108_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-minimal-relations)
