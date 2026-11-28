# 5. Theorem B provides enough independent directions

## Part 5 of 5

[Chapter contents](05-independent-directions.md) · [Previous part](05-independent-directions-part-04.md)

**Why the two groups give the same degree.** The formal degree $`d_{\rm form}`$ is the reciprocal of the integral of the squared absolute value of a normalized matrix coefficient, using the measure in the source. A matrix coefficient records the overlap of a chosen vector with its image under a group element. Let $`Q`$ be the squared norm of the distinguished lowest component after passing to the compact group. The orbital calculation proves $`d_{\rm form}Q=1`$. It compares two finite Laurent polynomials, which are sums of monomials in which negative powers are allowed. One polynomial is the orbital integral after its denominators are cleared. The other is the character numerator times an unknown scalar. The coefficient of the leading monomial in each unscaled polynomial is 1. To justify comparing them, the source first compares with the character for the all-positive signature. Below and at the specified level its coefficients agree with those for the given signature. The bound on the contribution away from the compact orbit forces the difference at these levels to vanish. Each remaining candidate exponent can be sent to that level by a sign-preserving permutation, and both polynomials transform with the sign of the permutation. If a remaining coefficient were nonzero, its permuted coefficient would be nonzero at a level where the difference vanishes. Thus the polynomials agree. Comparing their leading coefficients gives scalar 1, and taking its absolute value gives $`d_{\rm form}Q=1`$. [New.HCParam.formalDegree](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/FlenstedJensen/Defs.lean#L189-L198) · [New.Orbital.formalDegree_mul_kTypeNormSq_and_isOrbitalLaurent](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Character/FormalDegree.lean#L385-L471)

Weyl's dimension formula for the compact group identifies $`Q^{-1}`$ with a product. For distinct weights $`\lambda_i`$, multiply all positive differences $`\lambda_i-\lambda_j`$ and divide by $`\prod_{i=0}^{n-1}i!`$. The product depends only on the weights. For example, take signs $`(+,-)`$ in rank two and doubled weights $`(4501,-4501)`$. The entries are distinct and odd as the rank-two condition requires. Their difference is $`9002`$, above the required $`2(500\cdot2^3+10\cdot2^5)=8640`$ across opposite signs. The one positive difference between the weights is $`4501`$. Therefore $`d_{\rm form}=Q^{-1}=4501/(0!1!)=4501`$. The same calculation with the same weights applies on the compact side. The proof multiplies the matched local degrees over the infinite places. [New.HCParam.HasGap and New.HCParam.HasLargeGap](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/FlenstedJensen/Defs.lean#L154-L175) · [New.weyl_dimension_formula](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Character/WeylCharacterFormula.lean#L861-L924) · [New.Orbital.formalDegree_eq_weylDimensionPoly](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Character/FormalDegree.lean#L473-L479)

For the class count alone, imagine one class at the maximal level whose stabilizer has order 2. Let the next level have index 6. If the stabilizer acts freely on its six cosets, its orbits contain two cosets each, giving $`6/2=3`$ classes. The mass is $`1/2`$, so the same count is the index times the mass. If each class carries a four-dimensional coefficient space, the three classes together supply 12 basis directions. [New.Data.finrank_principalForms_spaceW](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L66-L90)

In the model with $`b=1000`$, $`D_X=100`$ and $`\dim U=20`$, the first input gives at least $`20-5\cdot100/1000^4=19.9999999995`$ for the projected squared norm. The proof bounds both relative errors by the common allowance $`(8b^2)^{-1}`$ before applying spreading. [New.Filling.HasAmplitudeBlocks.sum_hilbertSchmidtNorm_sq_le](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L557-L580) · [New.Data.isSpread_goodPoincare](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L266-L364)

For a four-coordinate model, let $`e_1,e_2,e_3,e_4`$ be the coordinate axes. Suppose the span has $`e_1,e_2`$ and the next translate supplies $`e_2,e_3`$. Of the two output directions, one was present and one is new, so the span grows by one. The proof calculates this gain from the dimension of the inputs minus the dimension of the inputs that land in the old span. Repeating a choice that removes at least a fixed fraction $`r`$ of the missing directions leaves at most $`(1-r)^k`$ of the original gap after $`k`$ choices in that model. At $`r=1/5`$, eleven choices leave about $`0.086`$, under one tenth. The actual theorem uses an exponential bound and an error-dependent stopping threshold, then accounts for the ramification restriction. [New.isSpread_of_second_moment, New.finrank_sup_range_add_finrank_comap and New.IsSpread.exists_few_le_finrank_iSup_range](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/FewTranslates.lean#L314-L519) · [New.Data.exists_le_finrank_iSup_range_normalizedPoincare and New.Data.enough_forms](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L383-L453)

The quantitative step can be written in dimensions. Let $`U`$ have dimension $`u`$, let the target have dimension $`D`$, and suppose the span already reached has share $`\alpha`$ of the target. For some translate, Cauchy–Schwarz and the global second-moment bound give
```math
\|P_W\rho(s)B\|_{\rm HS}^2\le\frac{1+\alpha+\epsilon}{2}\,u,
```
where $`P_W`$ is projection onto the span already reached. If $`U'`$ is the part of $`U`$ that this translate sends into that span, the near-isometry estimate gives
```math
\dim U'-\epsilon u\le\|P_W\rho(s)B\|_{\rm HS}^2.
```
Combining the two inequalities, rather than merely quoting their conclusion, yields
```math
\dim U'\le\left(\frac{1+\alpha+\epsilon}{2}+\epsilon\right)u
=\frac{1+\alpha+3\epsilon}{2}\,u.
```
Subtract from $`u`$ to obtain a gain of at least $`((1-\alpha)/2-3\epsilon/2)u`$. If the missing share $`1-\alpha`$ exceeds $`16\epsilon`$, this gain is at least $`(2/5)(1-\alpha)u`$, since $`1/2-3/32>2/5`$. Dividing by $`D`$ shows that each such step removes at least a fraction $`r=2u/(5D)`$ of the remaining gap. After $`j`$ steps the missing share is at most $`e^{-rj}`$ unless it has already fallen to $`16\epsilon`$. Take $`j=\lceil\log(1/(16\epsilon))/r\rceil`$, where the ceiling rounds up to the next integer. Then $`e^{-rj}\le16\epsilon`$. Rounding adds at most one step, so $`jr\le\log(1/(16\epsilon))+r\le\log(1/(16\epsilon))+1`$. Each step costs at most $`u`$ source dimensions. Since $`u/r=5D/2`$, multiplying the bound on $`jr`$ by $`u/r`$ gives the count used below. The final theorem also pays for restricting the source to ramified forms. [New.isSpread_of_second_moment](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/FewTranslates.lean#L314-L381) · [New.IsSpread.exists_codim_le and New.IsSpread.exists_few_le_finrank_iSup_range](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/FewTranslates.lean#L404-L519)

Here are the constants all the way to the displayed theorem. Set
```math
\epsilon=\frac1{8b^2}.
```
The generic few-translates theorem stops when the missing share is $`16\epsilon`$, so before imposing ramification it reaches
```math
1-16\epsilon=1-\frac{2}{b^2}.
```
It also bounds the number of selected source dimensions by
```math
\frac52\left(1+\log\frac1{16\epsilon}\right)D
=\frac52\bigl(1+\log(b^2/2)\bigr)D.
```
Because $`b^2\ge2`$, we have $`1+2b^2\ge5>e`$ and $`1+2b^2\ge b^2/2`$. Thus both $`1`$ and $`\log(b^2/2)`$ are at most $`\log(1+2b^2)`$. Add the two inequalities and multiply by $`5D/2`$ to obtain $`5D\log(1+2b^2)`$. This is the calculation in [New.Data.five_halves_mul_one_add_log_le](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L393-L408). Passing from all source forms to the ramified source can then lose at most another $`(2/b^2)D`$ dimensions. Therefore
```math
\left(1-\frac{2}{b^2}\right)D-\frac{2}{b^2}D
=\left(1-\frac{4}{b^2}\right)D.
```
For each selected translate, passing to ramified forms loses at most the codimension of the ramified source, the number of missing source dimensions. The proof bounds that codimension by $`b^{-8}u`$. With $`|T|u\le5D\log(1+2b^2)`$, the total loss is at most $`D`$ times the quantity on the left below. The admissible scales give
```math
b^{-8}\,5\log(1+2b^2)\le\frac2{b^2}.
```
[New.Data.exists_le_finrank_iSup_range_normalizedPoincare](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L410-L442)

For a numerical check, take $`b=10`$. The generic theorem misses at most $`2/100=0.02`$ of the target; ramification costs at most another $`0.02`$; the final guaranteed share is $`0.96=1-4/100`$. The chosen source-dimension budget is at most $`5D\log(201)\approx26.516D`$. [New.Data.five_halves_mul_one_add_log_le and New.Data.exists_le_finrank_iSup_range_normalizedPoincare](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L391-L441)

### Not yet understood

This section lists steps for which the explanation relies on cited results.

The dimension calculation uses the results below. The chapter links the Lean statement for each one where it enters the argument.

- **Class field theory:** global Artin reciprocity, the local norm theorem, weak approximation, finiteness of the class group, and the behavior of Hecke $`L`$-functions at $`s=1`$. These inputs support the construction of the required sign/norm element and the prime-density statements. [New.Cohomology.abelianLift_artinMap_eq_one_iff_prod_pos, New.Cohomology.exists_sign_eq_principalIdele_mul_adeleNorm](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/Global/CMSplittingCharacters.lean#L204-L300) · [New.IsHeckeOfType.exists_hasPrimeDensity_neg_natCast](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeL/ContinuationAtOne.lean#L869-L905)
- **Siegel and geometry-of-numbers input:** the stated Siegel lemma and Minkowski theorem that produce short defining vectors for perpendicular lattices. The chapter explains how their bounds are used but does not re-prove those theorems. [New.Core.minkowski_second_theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Reduction/MinkowskiTheorems.lean#L519-L573) · [New.Filling.siegel_lemma](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/SiegelLemma.lean#L516-L584)
- **Trace transfer for coprime factors:** the theorem that transfers the required vanishing when the relevant polynomial factors are coprime. The block and slice calculations are explained above; this general transfer theorem remains an imported result.
- **Representation theory:** the Harish-Chandra character result identifying the relevant compact character, completeness of the compact characters in the class-function space, and the Weyl character and denominator identities. The chapter derives the later polynomial and dimension calculations conditional on these results. [New.Orbital.exists_classFun_orbital_integral and New.Orbital.exists_laurent_orbital_integral](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Character/MultiplicityOrbitalIntegral.lean#L792-L895) · [New.weyl_dimension_formula](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Character/WeylCharacterFormula.lean#L861-L924)

The theorem identifying the dimension of the space of good forms with the target dimension is `New.Data.targetDim_eq_finrank_goodForms_spaceW`. [New.Data.targetDim_eq_finrank_goodForms_spaceW](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Multiplicities/EqualMultiplicities.lean#L404-L408)

[Next chapter](06-determinant-lower-bound.md)
