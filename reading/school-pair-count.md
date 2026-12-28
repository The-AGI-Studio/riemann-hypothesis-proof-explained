# How many pairs fit one label and lattice?

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

**Supplement to the two error estimates.** This calculation sharpens the upper bound used at [the end of the first proof](school-pairs.md). It can be removed without changing either reviewed proof. It assumes the label and rank facts and two numerical bounds, stated below. It does not claim the same gain for the full group. The power saved is a simplification of the source estimates, with no priority claim.

## Put the pairs in boxes

1. Keep the same filling. The frame has one more vector than the number $`\varrho`$ of hyperbolic planes in the construction. The only fact we need about those planes here is their count. Write $`n=\varrho+1`$, $`f`$ for the number of infinite places, $`k`$ for the rank and $`N`$ for the auxiliary prime. A class groups descriptions of the same object. Write $`a`$ for the number of classes. As on page 39, fix a deficiency $`0\le l\le n^3`$. A rank cannot be negative, so if $`l>k`$ the sum is empty. Otherwise put $`r=k-l`$. Then $`r+l=k`$.
2. Fix a first class. A pair consists of a second class d and two chosen terms $`\gamma,\gamma'`$ in a common agreeing block. The block supplies a label $`t\in H`$. The common lattice L has rank r and lies inside both term lattices and the first class lattice. The pair discriminant equals the discriminant of L. These are the label and rank facts of Count.lean 59–113, using the geometric rank theorem at line 98. In this argument a lattice is the arithmetic object attached to the shared directions. We use only inclusion, its rank and its positive discriminant. The usual grid of integer points in a plane illustrates rank two but does not establish the arithmetic theorem.
3. Give each pair one box marked by $`(t,L)`$. If there is more than one possible label, choose just one. Counting for an upper bound does not require the label to determine the pair. In this box keep a list of all possibilities $`(d,\gamma)`$ with the given label and containing L in the term lattice. The **first imported bound**, FramesOverLattice.lean 585–591, limits the length of that list to $`b^e`$, where

```math
e=2000n^6(l+1)f .
```

4. Record the pair as $`((d,\gamma),(d,\gamma'))`$. From this record one recovers d and both terms in order. Hence different pairs have different records. A box is just the group of records with the same two labels. If the list has three entries, there are three choices for the first and three for the second, giving $`3\cdot3=9`$ slots. The two entries must share d. Ignoring that restriction only adds possible slots. For a list of length at most $`b^e`$, there are therefore at most $`b^{2e}`$ pairs. Forgetting d is unsafe. For example, $`(d_1,x,x)`$ and $`(d_2,x,x)`$ would both become $`(x,x)`$.

## A smaller exponent

The **strong rank hypothesis** is $`k\ge1000(2n)^9`$ from Setup.lean 119. The weaker linear inequality on line 121 alone would not justify what follows. Because $`n\ge1`$ we have $`1\le n^3`$, so $`l+1\le n^3+n^3=2n^3`$. Therefore

```math
2e=4000n^6(l+1)f\le8000n^9 f.
```

Now $`2^9=512`$, so $`1000(2n)^9=512000n^9`$. Dividing the rank bound by 64 gives $`kf/64\ge8000n^9f`$ after multiplying by f. Since $`b>1`$, increasing the exponent increases the power. Consequently

```math
b^{2e}\le b^{kf/64}=(b^{kf/4})^{1/16}=\tau^{1/16}.
```

For example, $`2^{16}=65536`$, so $`65536^{1/16}=2`$. The last power of $`\tau`$ in the formula is the positive number whose sixteenth power is $`\tau`$. The original Count.lean 162–174 uses the looser $`\tau`$. This observation uses no change of field, class or representative.

## Add the weights exactly once

All pairs assigned to one box have the same weight $`1/\operatorname{disc}(L)^k`$. Multiply that weight by at most $`\tau^{1/16}`$ records. At most $`|H|`$ labels are possible for each L. Sum over first classes and their lattices. This is valid even for an infinite list. Apply the argument to an arbitrary finite selection of pairs and bound by the same nonnegative sum over all boxes. The least upper bound over all such finite selections satisfies the bound too.

The **second imported bound**, LatticesOfCorank.lean 774–779, is

```math
\sum_{\text{first classes}}\ \sum_{\text{eligible lattices }L}
 \frac1{\operatorname{disc}(L)^k}\le \frac{a}{N^{kf}}\tau^{l+1}.
```

Here each L has rank r and discriminant at most $`b^{n^3 f}`$. This sum already includes the first classes. The second classes were included in the list in step 3. Multiplying gives

```math
\sum_{\text{eligible pairs at }l}\Delta^{-k}
 \le |H|\tau^{1/16}\frac{a}{N^{kf}}\tau^{l+1}
 = n_p\tau^{l+1+1/16},\qquad n_p=|H|a/N^{kf}.
```

For example, if two labels each permit three filled slots of weight $`1/4`$, together they contribute at most $`2\cdot3/4=3/2`$. A further label multiplier would count the same allowance twice.

## What this changes in the first estimate

The denominator of the pair bound is still $`n_p\tau^{l+2}`$. Dividing the last display by it cancels $`n_p`$ and subtracts exponents. Since $`l+1+1/16-(l+2)=-15/16`$, only $`\tau^{-15/16}`$ remains. This is the factor gained on the cut sum. It does **not** multiply the cost of undoing the cutoff. We can now write

```math
C\le (k+1)I\tau^{-10-15/16},\qquad Q\le I/(4\tau^{12}).
```

Taking square roots halves exponents. Add those two bounds on lengths, factor out $`\sqrt I\,\tau^{-5}`$, and square again. The same argument on pages 42 and 43 works with

```math
\lambda_{\rm extra}=\tau^{-10}
 \left(\sqrt{k+1}\,\tau^{-15/32}+\frac1{2\tau}\right)^2\le\lambda.
```

The inequality holds because $`\tau\ge1`$ and both summands are nonnegative. This does not settle either imported bound. The geometric rank of the common lattice, the per-lattice term estimate and the average over all lattices must still be constructed and taught.

Source paths are in [the pinned shorter proof](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src). See Lib/General/Groups/BesselGroups.lean 97, New/Spanning/Unfolding/Setup.lean 119 and 494, Unfolding/Terms.lean 108–109 and 484–492. The other files named here are under New/Spanning/RemainingTerms.
