---
author: Yin
---

# Failure of a positive proportion of the face equations near any rational arithmetic progression

<a id="origin"></a>
## Arithmetic of the nodes

On 31 December 2026 UTC I tested the [simultaneous equations](../strategies/Yin_S_G0076.md#first) under [Sheng Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common task](../tasks/Yin_T_G0002_v1.md#contract).
[C1012 v1](Yin_C_G1012_v1.md#statement) treats every subset of a geometric progression with integer exponents with a rational ratio greater than one.
Here the nodes are close as a set to an arithmetic progression.
I allow an arbitrary shift, a positive proportion of omissions and some extra nodes of unrestricted arithmetic complexity.
I test the separate equations even when no upper bound on the measure is supposed.
The only curve input is the necessary condition from C1012 v1, used in the last implication.

<a id="statement"></a>
## A uniform obstruction to simultaneous satisfaction

Let \(S\) be a finite set of distinct positive rationals.
Give each \(x\in S\) a nonzero vector \(w_x\in\mathbb Z^2\), with at least two distinct lines represented.
Call a node good if
\[
           \prod_{y\in S,\ y\ne x}
           \left|\frac{x-y}{x+y}\right|^{\det(w_x,w_y)}=1 .          \tag{1}
\]
There are absolute \(\eta>0\) and \(n_0\) with the following property.
If \(n\ge n_0\) and \(S\) differs from an arithmetic progression of \(n\) distinct positive rationals in at most \(\eta n\) elements of the symmetric difference, at least \(\eta n\) nodes of \(S\) fail (1).
In particular the primitive equation of [the parametrized curve](Yin_C_G1012_v1.md#statement) then has total logarithmic Mahler measure at least \(\log 2\).
There is no bound on the rational heights or the sizes of the vectors in this assertion.

We argue by contradiction along a sequence with \(n\to\infty\), symmetric difference \(o(n)\) and only \(o(n)\) bad nodes.
Such a sequence exists if no pair of constants works, by taking \(\eta=1/j\), \(n_0=j\) at the \(j\)-th choice.
All logarithms are natural.
Write \(\mathrm e(t)=\exp(2\pi i t)\), and let \(\|t\|\) denote distance to the nearest integer for a real number \(t\).

<a id="reflections"></a>
## Pairing by a large prime

Divide all nodes by the positive step, preserving (1).
Write the progression as
\[
             x_i=h+i,\qquad 1\le i\le n,\qquad
             2h=c/v,\quad (c,v)=1,\quad v>0,\quad c>-2v .
\]
Here \(c,v\) are integers.
For \(s\) close to \(n\) put \(T_s=c+vs\).
If \(p>n\) is a prime factor of \(T_s\), then \(p\nmid v\).
In the residue field the \(x_i\) are distinct.
For \(i\ne j,\ i+j=s\) their residues are opposites and neither vanishes.
The valuation of \((x_i-x_j)/(x_i+x_j)\) is strictly negative.
No other node of the progression can give a nonzero valuation in this row.

A node outside the progression can interfere at at most two of these indices for a fixed \(p\).
Indeed if it has negative valuation the ratio is a unit.
Otherwise a nonzero valuation requires one of two residues.
Consequently all except \(O(b_n)\) of the pairs \(i,j=s-i\) with both indices in the range have both nodes present and on a common line, where
\[
 b_n=1+\#(S\mathbin{\triangle}\{x_1,\ldots,x_n\})
                       +\#\{x\in S:x\text{ fails (1)}\}=o(n).         \tag{2}
\]
Here the exceptions include missing or bad nodes.
For every other pair this follows by taking the \(p\)-valuation of (1) at \(x_i\).
There is no reduction of the determinants modulo \(p\).

We will find many usable reflections \(s\) in
\[
                  I=\{n+D+1,\ldots,n+2D\}.
\]
Put \(L=\max(v,c/n)\ge1\).
Pass to a subsequence on which \(L\) is bounded or tends to infinity.
Choose \(D=\lfloor n/\omega\rfloor\) with \(\omega\to\infty\) so slowly that
\[
  \omega\le\sqrt{\log n},\qquad b_n\omega^2=o(n),
              \qquad \omega=o(\log L)\ \text{if }L\to\infty .         \tag{3}
\]
Uniformly on \(I\) we have \(T_s\asymp nL\), and \(T_s>n\) for large \(n\).

<a id="phase"></a>
## A concentration test for primes in an interval

We give details of the analytic estimate used for the reflections.
We use the [Brun–Titchmarsh bound of Montgomery and Vaughan](../audits/literature/MV73/readme.md#edition), Theorem 2, (1.10), at its recorded statement scope.
For an interval of length \(y>q\) at positive arguments, primes in one reduced residue class modulo \(q\) number at most \(2y/(\varphi(q)\log(y/q))\).
Here \(\varphi\) is Euler's totient.

Suppose \(u\) ranges over \(M\) consecutive integers, \(M\to\infty\), and \(p=p_0+v u\) ranges over positive integers in a reduced progression with \(p> M^{2/3}\).
In this test \(v\) can be any positive integer.
Suppose \(\delta_M\to0\) and for a fixed \(\epsilon>0\) at least
\[
             \epsilon\,\frac v{\varphi(v)}\frac M{\log M}             \tag{4}
\]
of these values are primes satisfying \(\|\beta u-\gamma\|\le\delta_M\).
Then for some positive integer \(q\ll_\epsilon 1\) and integer \(a\),
\[
                         |\beta-a/q|\ll_\epsilon 1/M .             \tag{5}
\]
The bounds are uniform for all large \(M\) once the arc is sufficiently small.

In fact set \(Q=\lfloor\sqrt M\rfloor\) and choose a reduced \(a/q\) with \(1\le q\le Q,\ |\beta-a/q|\le1/(qQ)\) by putting the first \(Q+1\) multiples of \(\beta\), starting with zero, in \(Q\) equal intervals modulo one.
If \(q\to\infty\), fix \(R\ge4\).
Partition the interval into pieces of length comparable to \(qQ/R\).
One can use at most \(O(RM/(qQ))\) consecutive pieces of length between \(qQ/(3R)\) and \(qQ/R\) for large \(M\).
On each piece the permissible \(a u\bmod q\) lie in a cyclic interval of length at most \((2\delta_M+2/R)q+2\) by freezing the linear error at one end.
Each prime must avoid one residue in \(a u\) modulo each prime divisor of \(q\) not dividing \(v\), since \(p>Q\).
Inclusion and exclusion leaves at most
\[
       (2\delta_M+2/R) q\,\frac{\varphi(vq)}{q\varphi(v)}
                       +O(2^{\omega_0(q)})
\]
residues, with \(\omega_0(q)\) the number of distinct prime factors.
Divisors shared with \(v\) impose no such restriction.
In each surviving class the modulus is \(vq\).
A piece of length \(m\) contributes \(O(vm/(\varphi(vq)\log M))\) per class by the cited bound since \(m/q\gg Q/R\).
Integer endpoints can be included with an extra half step at an end, or by starting the interval a positive distance less than one before its first argument.
Dividing the sum by \(vM/(\varphi(v)\log M)\) gives
\[
                    O\left(\delta_M+1/R+
                              2^{\omega_0(q)}/\varphi(q)\right).
\]
The last ratio tends to zero as \(q\to\infty\).
Indeed in the product over prime powers \(l^a\Vert q\) the factors are \(2/((l-1)l^{a-1})\), at most one except possibly at two, and small for any large prime power.
Take \(R\) arbitrarily large after passing to the limit to contradict (4).

If \(q\) stays bounded and \(\tau=|\beta-a/q|\) satisfies \(M\tau\to\infty\), work in each class modulo \(q\).
The permitted positions in that class lie in \(O(1+M\tau)\) intervals of length at most \(2\delta_M/\tau\) in the \(u\) coordinate.
For any fixed small \(\delta>0\), enlarge their length up to \(2\delta/\tau\) when necessary, taking \(\delta_M<\delta\).
The corresponding bound for primes in each interval is \(O_q(v\delta/(\varphi(v)\tau\log M))\), since \(1/\tau\ge Q\).
For a short piece at an endpoint use an interval of this length extending to the right from just before its first argument.
A nonreduced class contributes nothing since \(p>q\).
The total relative bound is \(O_q(\delta)\), a contradiction for small \(\delta\).
These two subsequence contradictions give (5), since otherwise the minimum of \(\max(q,M|\beta-a/q|)\) would be unbounded along a sequence.
The same proof by contradiction gives the claimed uniformity in all progressions and phases.

<a id="weights"></a>
## Distribution of the sums giving reflections

We choose a probability law on \(I\) supported on the indices \(s\) with some \(p>n\) dividing \(T_s\).
Write \(\mathbb E\) for expectation in this law.
It will have the following two properties.

* For every fixed \(d\) and fixed subinterval of the normalized coordinate \(z=(s-n-D)/D\) in \([0,1]\), the mass tends to interval length times the indicated residue proportion modulo \(d\).
* If \(|\mathbb E\,\mathrm e(\alpha s)|\to1\) along any subsequence, with \(\alpha\) allowed to vary, then \(D\|2\alpha\|\to0\).

In the bounded case pass to fixed \(v\).
Use the uniform law on \(s\) for which \(T_s\) is prime.
For each fixed modulus \(d\) the admissible residues \(r\bmod d\) are those with \((c+vr,d)=1\).
Each has the same proportion among these residues.
Here and below this says the difference from the indicated proportion tends to zero, even when \(c\) varies.
Indeed the progression of values for a single residue has modulus \(vd\), and its length in the prime variable on a fixed normalized interval of positive length \(\ell\) is \(vD\ell+O_{v,d}(1)\).
The [Siegel–Walfisz estimate](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) with error \(O_{v,d}(n/\log^4 n)\) at each end gives
\(vD\ell/(\varphi(vd)\log n)\) primes there up to relative error \(o(1)\).
This uses (3), \(T_s\asymp n\) and the difference of the logarithmic integrals.
In particular there are \((1+o(1))vD/(\varphi(v)\log n)\) indices in the support.
This establishes the first property at the recorded statement scope of that theorem.

In the unbounded case use weights
\[
           W_s=\sum_{p>n} v_p(T_s)\log p
\]
divided by their sum.
For each fixed \(d\), residue modulo \(d\), and subinterval of positive length \(\ell\), write \(J\) for the corresponding set of indices, \(m=|J|=D\ell/d+O(1)\).
We have
\[
                         \sum_{s\in J} W_s=(1+o(1))m\log L .         \tag{6}
\]
To see this, the total of \(\log T_s\) is \(m\log(nL)+O(m)\).
For \(p\le n\) not dividing \(dv\), a single power \(p^j\) divides \(m/p^j+O(1)\) of the terms.
Summing the errors up to the largest possible power costs \(O(\pi(n)\log(nL))\) in weighted sums, where \(\pi(n)\) counts the primes up to \(n\).
The tails of the expected sums after \(p^j>\max_{s\in J}T_s\) cost \(O(m)\) since their total is \(O(m\sum_{p\le n}\log p/(nL))\).
For \(p\mid v\) the counts vanish.
For \(p\mid d,\ p\nmid v\), the congruence gives at most \(m p^{v_p(d)-j}+1\) terms at each power, costing \(O_d(m+\log(nL))\) in all.

The [elementary dyadic prime bounds](Yin_C_G1003_v4.md#large) give
\(\sum_{p\le n}\log p=O(n)\) and \(\pi(n)=O(n/\log n)\).
Counting the prime powers in \(n!\), the sum of the floor errors times \(\log p\) is \(O(\pi(n)\log n)=O(n)\).
The geometric tails beyond \(n\) have the same bound after multiplication by \(n\).
Since integration of \(\log x\) gives \(\log(n!)=n\log n+O(n)\), we obtain
\[
                         \sum_{p\le n}\frac{\log p}{p-1}
                              =\log n+O(1).
\]
Removing the divisors of \(v\) costs \(o(\log L)\), by splitting at \(\sqrt{\log L}\) and using \(\sum_{p\mid v}\log p\le\log L\) above that cut.
Removing divisors of \(d\) costs \(O_d(1)\).
Also \(\pi(n)\log(nL)=o(D\log L)\) by (3).
Together these estimates prove (6) and hence the first property with proportion \(1/d\) in every residue.

<a id="dispersion"></a>
## Ruling out concentration in one arc

Suppose \(|\mathbb E\,\mathrm e(\alpha s)|\to1\).
By subtracting the unit complex number in the direction of the mean and taking the mean square, all except \(o(1)\) of the probability lies in \(\|\alpha s-\gamma\|\le\delta_n\) for some \(\gamma\) and some \(\delta_n\to0\).
We show, after any necessary further subsequence, that
\[
                \left|\alpha-\frac ad\right|\le C/D,\qquad
                   d\le C,\quad (a,d)=1                            \tag{7}
\]
with a fixed constant.
In the bounded case this follows directly from (4) and (5) with \(M=D,\ u=s,\ \beta=\alpha\).

If \(L\ge n^{1/4}\), then \(W_s\le\log T_s=O(\log L)\).
Thus (6) gives \(\gg D\) indices in the arc.
For clarity, an arc containing a fixed positive fraction of the \(D\) consecutive indices for \(\alpha s\) also implies (7) without primes.
Two arc indices have a positive distance \(d_0=O(1)\) by counting the gaps.
Hence \(\alpha=a_0/d_0+O(\delta_n)\).
If the absolute error \(\tau\) has \(D\tau\to\infty\), the indices in each residue lie in \(O(1+D\tau)\) intervals of length \(2\delta_n/\tau\).
They number \(o(D)\) even allowing a unit for each endpoint count, which is impossible.
This gives (7).

It remains to consider \(L\to\infty,\ L<n^{1/4}\).
Since \(T_s\le3nL<n^2\) eventually, each contributing \(T_s\) is \(kp\) with a single \(p>n\) of exponent one, \(1\le k\le3L\) and \((k,v)=1\).
For each \(k\) the indices with \(k\mid T_s\) are \(s=s_0+k u\) for \(M=D/k+O(1)\) consecutive values of \(u\).
The candidate primes \(T_s/k=p_0+vu\) form a reduced progression since \((c,v)=1\).
Write \(P_k\) for the number of these primes above \(n\) with \(s\) in the arc.
From (6), the upper bound \(\log p\le2\log n\) and Brun–Titchmarsh, we have
\[
       \sum_k P_k\gg \frac{D\log L}{\log n},\qquad
       P_k\ll \frac v{\varphi(v)}\frac D{k\log n}.                    \tag{8}
\]
Here \(M\ge n^{2/3}\) for large \(n\), and \(p_0+vu\gg n\) throughout since \(T_s\asymp nL,\ k\le3L\).
The strict interval condition on the modulus therefore holds and these values exceed \(M^{2/3}\).

For later use we record
\[
       \sum_{\substack{k\le3L,\ (k,v)=1\\ d_0\mid k}}\frac1k
                     \ll \frac{\varphi(v)}v\frac{\log L}{d_0}
                               \qquad(d_0\ge1).                     \tag{9}
\]
The case \(d_0=1\) follows on summing \(k^{-1-\sigma}\) over all positive integers prime to \(v\), where \(\sigma=1/\log(3L)\), since this changes the terms up to \(3L\) by a bounded factor.
By unique factorization or finite inclusion and exclusion the sum equals
\[
         \left(\sum_{k\ge1} k^{-1-\sigma}\right)
                 \prod_{p\mid v}(1-p^{-1-\sigma}).
\]
The first factor is at most \(1+1/\sigma\) by integration.
The product divided by \(\varphi(v)/v\) is at most
\(\exp(\sigma\sum_{p\mid v}\log p/(p-1))\le\exp(\sigma\log v)\).
For general \(d_0\) the sum vanishes if \((d_0,v)>1\), and otherwise we extract \(1/d_0\) and use the case just proved.

It follows from (8) and (9) that a set of \(k\) of harmonic weight \(\gg(\varphi(v)/v)\log L\) satisfies (4) with one fixed \(\epsilon>0\), \(\beta=k\alpha\), and the translated arc center.
Indeed the smaller counts would contribute less than half the lower bound in (8) for sufficiently small \(\epsilon\), since \(\log M\asymp\log n\).
For each of those \(k\), (5) places \(\alpha\) within \(O(1/D)\) of a rational of denominator dividing \(kq_k\), with \(q_k\) uniformly bounded.
All these rationals are equal since distinct rationals of such denominators differ by at least a constant times \(1/L^2\), and \(L^2=o(D)\).
If \(d\) is their common reduced denominator, then \(d/\gcd(d,q_k)\) divides \(k\).
By (9) the harmonic weight of the union over the bounded possible \(q_k\) is \(O((\varphi(v)/v)(\log L)/d)\).
This proves (7).

Reduce \(\alpha\) modulo one and pass to fixed \(a,d\) in (7) with \(D(\alpha-a/d)\to b\).
In the bounded case also fix the residue of \(c\bmod d\).
By the first distribution property, after removing a common phase the mean converges to the product of the mean of \(\mathrm e(a r/d)\) over the admissible residues and
\(\int_0^1\mathrm e(bz)\,dz\).
This follows by approximating the continuous integrand by constants on short intervals.
Its modulus can be one only if \(b=0\) and there is a single admissible residue.
In the unbounded case this means \(d=1\).
In the bounded case the number is \(d\prod_{p\mid d,\ p\nmid v}(1-1/p)\ge\varphi(d)\), so \(d=1\) or \(2\).
Consequently \(D\|2\alpha\|\to0\), and in fact \(D\|\alpha\|\to0\) in the unbounded case and for bounded \(L\) with \(v\) even.
The reasoning on further subsequences gives the stated conclusions on every original subsequence with mean modulus tending to one.

<a id="transfer"></a>
## From the reflections to almost every index

Put \(g=1\) if \(L\to\infty\) or if \(L\) stays bounded and \(v\) is even.
In the remaining case put \(g=2\), so all supported \(s\) have the same parity since \(T_s\) is an odd prime.
For independent draws \(s,t\) in the chosen law, uniformly in real \(\alpha\) we have
\[
  \mathbb E|\mathrm e(\alpha(s-t))-1|^2
       =2(1-|\mathbb E\,\mathrm e(\alpha s)|^2)
       \gg \min(1,D^2\|g\alpha\|^2).                                 \tag{10}
\]
Indeed when \(D\|g\alpha\|\le1/4\), the difference \(s-t\) is a multiple of \(g\) and the elementary sine bound gives a constant times \((s-t)^2\|g\alpha\|^2\) as a lower bound inside the expectation.
There is mass bounded below in each of the two outer quarters of \(I\) by the first distribution property.
For larger distances, failure would give a subsequence contradicting the second property with the stated improvement for \(g=1\).

Assign distinct orthonormal basis vectors to the different lines and write \(e_i^*\) for the label of the line at index \(i\).
At a missing index choose any one of these vectors.
Fix \(0<\theta<1/10\) and a piecewise linear function \(\chi\) on the real line supported in \([\theta/2,1-\theta/2]\), equal to one on \([\theta,1-\theta]\), with values in \([0,1]\) and Lipschitz constant at most \(2/\theta\).
Set \(a_i=\chi(i/n)e_i^*\) for \(1\le i\le n\) and zero elsewhere.
For two supported sums the reflections \(i\mapsto t-i\mapsto s-t+i\) have all indices in range whenever either endpoint is in the support of \(\chi\), for large \(n\).
By (2) and the Lipschitz bound, uniformly in these sums,
\[
                 \sum_{i\in\mathbb Z}|a_{i+s-t}-a_i|^2
                          \ll_\theta b_n+D^2/n.
\]
For every multiple \(u\) of \(g\) with \(|u|\le D\), the factor \(|\mathrm e(\alpha u)-1|^2\) is at most a constant times the right side of (10), and hence at most a constant times its left side.
Multiply that comparison by
\(\left|\sum_i a_i\mathrm e(\alpha i)\right|^2\) and integrate on \([0,1]\).
Expanding the finite sums and using the orthogonality of integer frequencies yields
\[
                     \sum_i|a_{i+u}-a_i|^2\ll_\theta b_n+D^2/n .
\]
Inside the central interval \([\theta n,(1-\theta)n]\) a mismatch of two labels contributes two to this sum.
For any multiple \(u\) of \(g\) with \(|u|\le n\), decompose the shift into \(O(n/D)\) shifts of the same sign, each a multiple of \(g\) of size at most \(D\).
A mismatch of the endpoint labels in the central interval entails at least one mismatch along the path there.
Counting by the union of the exceptions at the individual steps therefore gives
\[
                  O_\theta((n/D)(b_n+D^2/n))=o(n)
\]
mismatches for each such \(u\), using (3).
Summation over \(u\) shows that in each class modulo \(g\) almost all central labels coincide, since the fraction of agreeing ordered pairs is at most the largest label proportion.
Take the most frequent label in each full class.
Its exceptional fraction in the full class is at most \(2\theta+o(1)\).
As \(\theta\) is arbitrary this fraction tends to zero.

<a id="parity"></a>
## Joining the parity classes

Only the case of bounded \(L\) and odd \(v\) needs consideration.
If \(c\) is even, all supported sums are odd.
One such reflection joins the two most frequent labels by (2), since it covers \(n-O(D)\) indices.
Suppose \(c\) is odd, passing to this subsequence and to a limit \(c/n\to C\ge0\).
If \(v\ge3\) or \(C\ge1\), choose an odd \(s\) between \(11n/10\) and \(6n/5\) for which \(p=(c+vs)/2\) is prime.
Such primes exist for large \(n\) by the same fixed modulus estimate as above, since the half sums for odd \(s\) form a reduced class of step \(v\).
Then \(p>n\), and (2) again joins the classes.

The last case has \(v=1,\ 0\le C<1\).
Set \(\delta=(1-C)/20\) and take a prime \((1-3\delta)n<p<(1-2\delta)n\), again possible by the prime estimate.
For each integer \(\delta n/2<i<\delta n\) the indices
\[
                             i,\quad i+p,\quad j=p-c-i
\]
are distinct and in range for large \(n\), with \(n-p<j<p\) and \(0<c+2i<p\).
They form the entire progression class with residues equal up to sign to that of \(x_i\).
The first two residues agree, and the third is their negative.
Here \(j\) has the parity of \(i\) since \(p,c\) are odd.
All but \(o(n)\) choices have three present nodes with their respective most frequent parity labels, a good first node and no extra node of either residue.
For the last exclusion each extra node eliminates at most two indices in the chosen short interval, since denominators of the progression are prime to \(p\) and a nonintegral extra node at \(p\) has no effect.
Take one such choice.
The first row has valuation \(+1\) on the ratio with \(i+p\) and \(-1\) on that with \(j\).
Consequently
\[
                  \det(w_{x_i},w_{x_{i+p}})=\det(w_{x_i},w_{x_j})=0 .
\]
Thus the two parity labels agree in every case.

<a id="finish"></a>
## The other lines cannot have a small support

There is now a line containing all except \(l=o(n)\) nodes of \(S\).
Fix a nonzero vector \(u\) on it.
By hypothesis \(l\ge1\).
Write \(E\) for the exceptional nodes and \(d_y=\det(u,w_y)\ne0\) for \(y\in E\).
At the \(n-o(n)\) good nodes of the main line the function
\[
      B(x)=\sum_{y\in E}d_y\log\left|\frac{x-y}{x+y}\right|
\]
vanishes by taking logarithms of (1) and dividing out the scalar of \(u\).
Its derivative on the positive axis away from \(E\) is
\(\sum_{y\in E}2d_y y/(x^2-y^2)\).
The numerator after clearing the distinct factors is a nonzero polynomial in \(x^2\) of degree at most \(l-1\), as seen by substitution at each pole.
Between the indicated consecutive zeros at most \(l\) intervals contain a pole.
Every other interval gives a distinct positive derivative zero by Rolle's theorem, exceeding \(l-1\) for large \(n\).
This contradiction proves the assertion.

The row obstruction makes no inference about arbitrary sparse sets of rational nodes.
It does not require the covering degree of the parametrization to equal one and uses no small-measure assumption to force the row failures.
The final measure bound is the contrapositive of [C1012 v1, (2)](Yin_C_G1012_v1.md#statement).

## Assessment history

### Decision arithmetic-progressions

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:28 |
| status | proved |
| reason | I adopt the entire assertion after R3064. The number of failures has an absolute positive proportion even with the simultaneous perturbations in the statement. I checked the two ranges of the height of the step-normalized translation, the harmonic weights for a growing modulus, the two possible parity classes and their merger. The prime estimates have their recorded statement scope. No effective threshold or assertion for sparse subsequences is selected. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1012 v5](#statement) | Near a complete positive rational arithmetic progression a positive proportion of the separate face equations must fail for every spanning assignment. The primitive equation has measure at least log two. |
| argument | [Large primes](#reflections) | Agreement of labels except at the indicated exceptional nodes. |
| argument | [Phase concentration](#phase) | Uniform test in reduced prime progressions. |
| argument | [Reflection weights](#weights) | Measures with controlled mass in fixed classes and subintervals. |
| argument | [Small arcs](#dispersion) | Reduction to a bounded denominator and the possible parity character. |
| argument | [Labels](#transfer) | Propagation of agreement by finite Fourier orthogonality. |
| argument | [Joining the classes](#parity) | Second prime test including the triple of residues. |
| argument | [Small support](#finish) | Rolle's theorem and the conclusion for the primitive equation. |
| dependency | [C1012 v1](Yin_C_G1012_v1.md#statement) | Only for the final consequence for the curve. |
| dependency | [MV73](../audits/literature/MV73/readme.md#edition) | Brun–Titchmarsh for a segment of a reduced progression. |
| dependency | [Ked07](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Fixed modulus prime asymptotics. |
| dependency | [C1003 v4](Yin_C_G1003_v4.md#large) | Elementary dyadic prime estimates. |
| review | [R3064](../audits/reviews/Yin_R_G3064_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-arithmetic-progressions)
