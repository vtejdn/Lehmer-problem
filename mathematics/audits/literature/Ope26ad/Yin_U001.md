---
author: Yin
---

# The sunflower bound for a fixed number of sets

<a id="ope26ad-u001"></a>
## Which bound the planar argument gives

On 30 December 2026 UTC I checked the [24 November manuscript](readme.md#edition), [Theorem 1.1 on p. 1](../../../literature/pdf/Ope26ad--preprint-2026-11-24.pdf#page=1) and the argument for fixed \(r\) on pp. 5–13.
For each fixed integer \(r\ge3\), some finite \(B_r\) works for every \(k\ge1\).
More than \(B_r^k\) distinct sets of size at most \(k\) include \(r\) distinct sets with one and the same intersection for every pair.
The intersection may be empty.
The ground set has no size restriction.
It suffices to check a finite family by taking any finite subfamily above the bound.
We only need uniform families.
One can also pad shorter sets to size \(k\) with private elements without changing any pairwise intersection.

I checked the following proof, using the [planar spectral point from Ope26i](../Ope26i/Yin_U001.md#ope26i-u001) as the external input in Theorem 2.2.
As in Section 2.2 one can work over an algebraic closure of the two-element field.
All logarithms in this proof are to base two.
I do not use the stronger dependence on \(r\) proved in Part II.
I have not checked Part II or any formalization.

### From sets to tensors

On [pp. 5–7](../../../literature/pdf/Ope26ad--preprint-2026-11-24.pdf#page=5), a uniform random coloring with \(k\) colors retains a proportion \(k!/k^k\ge e^{-k}\) in expectation as transversals.
These form words with one entry per color.
For \(r\) distinct words the required intersections are equivalent to each column being constant or having all symbols different.
If two words coincide, the same column condition forces all words to coincide.

Partition the sites \(S\) into \(r\) nonempty groups \(J\).
For a spectral point \(\phi\), use \(h=\log_2\phi\) and denote by \(w(J)\) the price of a bit shared on \(J\).
A shared basis label with \(N\) choices has price \(w(J)\log_2 N\) by comparison of tensor powers with binary labels.
Word labels used as controls can be kept, since the maps prescribed on each basis vector extend linearly.

For a sunflower-free family of \(N>0\) words, start with one independent word label shared on each group.
Test every rule (3.1) in every column with separate resources.
A violation kills the whole term.
The rules force the column condition since two equal satellites force agreement with one anchor, an equal satellite and anchor force agreement with the other anchor, and equal anchors force agreement everywhere.
Thus exactly the terms with a single word survive, returning the same nonzero test tensors in every such term.
Monotonicity under local maps and multiplicativity now give Proposition 2.1,
\[
              \left(1-\sum_J w(J)\right)\log_2 N
                    \le k\sum_j c_j ,
\]
where \(c_j\) bounds the input price less the return price of test \(j\).

### The costs of the rules

For the [placement on pp. 8–9](../../../literature/pdf/Ope26ad--preprint-2026-11-24.pdf#page=8) put \(t=1/(2(r-1))\), \(\eta=t^2/4\).
The two vertical anchor segments have length one and separation \(1+\eta\).
All satellite groups are points.
The full semiperimeter is \(D=2+\eta\) and the coefficient on the left is \(\eta/D>0\).
Each satellite lies on the horizontal segment joining two corresponding anchor sites.
Lemma 3.2 copies an agreeing symbol from those two sites and the satellite checks equality locally.
Indeed with \(L=3\) the sum of phases over the deleted digit vanishes for an incorrect target index, while a correct one gives one after division by \(L\).
The unchanged semiperimeter means the difference of the two prices is at most \(\log_2 L\).

For every other rule the two spaces of readings \(P,T\) in the paper have \(g=w(P)+w(T)-w(P\cup T)>0\).
Two satellites at vertical separation \(d\ge2t\) and their matching sites on the left anchor give \(Dg=d-t\).
For an anchor and a satellite against the other anchor, the increase over the first segment's length on adjoining the satellite is at least \((\sqrt{1+4t^2}-1)/2>t^2/2\) by the triangle inequality.
This exceeds \(\eta\), the amount by which \(D\) exceeds the sum of the segment lengths.
We need the equality filter of Theorem 3.1 only when each group of readings is internally constant.
In particular its unspecified action on a mismatched pair of antecedents causes no problem.

### Why the equality filter has bounded cost

Write \(K=P\cup T\) and first normalize on \(K\), dividing all prices there by \(w(K)>0\).
The normalized point is spectral by [the argument on pp. 12–13](../../../literature/pdf/Ope26ad--preprint-2026-11-24.pdf#page=12).
For a local direct sum raised to power \(m\), projecting onto the terms with \(j\) copies of the first input gives their product with a shared label of size \(\binom mj\).
Conversely, from the ambient direct sum of these \(m+1\) groups one may identify the unused scalar slots.
The largest group value and \(m+1\) times that value bound the ambient evaluation.
Raising to \(1/w(K)\) and taking \(m\)-th roots recovers additivity by the binomial theorem.
Use the normalized \(w,g\) below.

In [Lemma 4.1 on pp. 10–11](../../../literature/pdf/Ope26ad--preprint-2026-11-24.pdf#page=10) the input diagonal indexes the characters enforcing (4.1).
With the displayed choices of \(q,m\), the two integer statistics take at most \(q^3\) values each, leaving at least \(q^{m-6}\ge 2^b\) possibilities.
The modulus exceeds either side's coordinate range after moving all negative terms across, and is odd, so character orthogonality detects integer equality.
Dotting with the known vector forces every target vector to equal it by the common norm and the fixed inner products.
The source vectors must then agree by strict convexity of the squared norm.
Conversely each repeated source vector with those targets contributes one.
The return label at the sources has \(2^b\) choices.
For fixed \(K\), \(m\log_2 L\le b+O_K(\sqrt b)\), giving cost \((1-w(P))b+O_K(\sqrt b)\) to broadcast from \(P\).
The case of a single source uses the direct construction there.

Finally the matchings in [Section 5](../../../literature/pdf/Ope26ad--preprint-2026-11-24.pdf#page=11) are indexed by the nonzero binary strings of length \(b\).
For equal labels all matchings survive the shorter test and their entire diagonal is returned.
For unequal labels exactly their bitwise sum survives.
The first broadcast sends the first label, the second sends the sum back after the local comparison has set the equal case to zero.
Keeping the sum and the two returns gives precisely the unwanted term alongside the shorter test's return.
Subtraction by a local scalar on one direct summand thus cancels it, also in characteristic two.
The two broadcasts cost at most \((1-g)b+O_K(\sqrt b)\).
Dividing by the returned \(2^b-1\) choices as in (5.1) shows that the ratio of spectral values increases by at most \(2^{-gb+O_K(\sqrt b)}\) in step \(b\).
Summability makes the price bounded independently of the alphabet.
Restoring the scale on \(K\) preserves boundedness.
This proves the claimed fixed-\(r\) consequence under the indicated planar input.
I accept this consequence of Theorem 1.1 for uniform families with the planar input at the scope of [the geometric check](../Ope26i/Yin_U001.md#shapes).
