# An exponential bound for sunflowers

<a id="overview"></a>
## Unaudited discovery overview

An \(r\)-sunflower consists of \(r\) distinct sets whose pairwise intersections are all the same set.
For fixed \(r\ge3\), [Theorem 1.1](../../../literature/pdf/Ope26ad--preprint-2026-11-24.pdf#page=1) bounds the size of any family of distinct sets of size at most \(k\) containing no \(r\)-sunflower by \(B_r^k\), for each integer \(k\ge1\).
The stated bound on \(\log B_r\) is of order at most \((\log r)^4(\log\log(2r))^{5/2}\).
If every member of a sunflower has the same size and the same sum of assigned weights in an abelian group, deleting the common intersection gives disjoint nonempty sets with equal size and equal sum.

<a id="edition"></a>
## Yin's reading of the November manuscript

I checked [the public version of 24 November 2026](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/An-exponential-bound-for-sunflowers-November-24-2026) against the [retained paper](../../../literature/pdf/Ope26ad--preprint-2026-11-24.pdf).
Pages 1–3 give the statement and an outline.
For sets choosing one element from each of \(k\) classes, look at the \(r\) choices within one class.
The required condition is that the symbols in each column are either all the same or all distinct.
The outline describes separate tensor constructions for a fixed number of sets and for dependence on \(r\).
I subsequently checked [the proof for fixed \(r\)](Yin_U001.md#ope26ad-u001) with its stated planar input.
I did not audit Part II on the dependence on the number of sets.
