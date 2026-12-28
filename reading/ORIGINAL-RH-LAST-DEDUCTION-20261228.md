# Why a zero on the left would force a zero on the right

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

**A trace of the last deduction in the original proof, 28 December 2026.** This lesson follows the [actual main theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4). It starts from a stronger statement about many functions. The proof of that statement is the hard part, identified at the end. For a second route see the [one-modulus argument](RH-ORIGINAL-REDUCTION-20261228.md) and the [prime-selection calculation](RH-AUXILIARY-PRIME-BOUND-20261228.md). Those use different intermediate steps.

## Start with something you can check

Draw a horizontal number line. Mark 0, one half, and 1. Put a dot at one quarter. Its distance to one half is one quarter. Move it to the other side of one half by the same distance. It lands at three quarters. We did the subtraction $`1-1/4=3/4`$.

Every complex number $`s=x+iy`$ has two real coordinates, $`x`$ and $`y`$, where $`i^2=-1`$. Write $`x=\Re s`$. On a grid the first coordinate gives left and right, the second up and down. Subtracting $`s`$ from 1 gives

```math
w=1-s=(1-x)-iy.
```

So the point $`(1/4,3)`$ goes to $`(3/4,-3)`$. This operation is a half-turn about $`(1/2,0)`$. A mirror in the vertical line alone would leave the height at $`3`$, which would be wrong. Applying the operation twice gives $`1-(1-s)=s`$.

The Riemann zeta function assigns an output to the point. For instance, at 2 it adds $`1+1/4+1/9+1/16+\cdots`$. In general the formula $`\sum_{n\ge1}n^{-s}`$ defines it when $`x>1`$. Elsewhere we use its analytic continuation, a uniquely determined extension wherever it is regular. The original series cannot simply be used on the line $`x=1/2`$. At $`s=1/2`$, for example, $`1/\sqrt n\ge1/n`$, and the latter terms already have a divergent sum. Grouping $`n=2`$ to $`3`$, then $`4`$ to $`7`$, then $`8`$ to $`15`$ and so on contributes at least $`1/2`$ per group in the harmonic sum. Infinitely many such groups give no finite total.

A **zero** is an input with output zero. A zero need not be the number zero. For example $`x-3`$ has a zero at 3. A **pole** is a place where the function becomes unbounded in a particular way. Zeta has a pole at 1. In the formal statement that input is separately excluded. The other excluded inputs are $`-2,-4,-6,\ldots`$. The question here is whether every remaining zero has first coordinate $`1/2`$.

### What we are allowed to assume in this lesson

The deep input is called **EveryCharacter**. A character modulo a positive integer $`N`$ gives weights to the integers. They repeat every $`N`$, multiply when the integers multiply, vanish on integers sharing a factor greater than 1 with $`N`$, and have absolute value 1 on the other integers. The principal character gives weight 1 wherever it does not vanish. For a character $`\chi`$, the weighted zeta series is $`\sum_{n\ge1}\chi(n)n^{-s}`$ for $`x>1`$. Its continuation is written $`L(s,\chi)`$.

The input says that for every such choice, if $`x>1/2`$ and either the character is nonprincipal or $`s\ne1`$, then $`L(s,\chi)\ne0`$. This is already a much stronger assertion than the part we need. **All the work below would be circular as a proof of RH if this assertion were simply assumed without a proof.** We give the exact source of that obligation below.

We also use four results from earlier mathematics. We need the value $`\zeta(0)=-1/2`$, the functional equation written below, nonvanishing and finiteness of the gamma function for positive real part, and the complete list of complex cosine zeros. The lesson uses those results and identifies where each enters. Their derivations, and the construction of analytic continuation, remain prerequisites for a course starting from school mathematics.

## Follow the original deduction

**1. Remove all the weights.** Choose $`N=1`$. Every positive integer is coprime to 1, and there is just one residue class. The principal character therefore gives weight 1 to every term. The weighted series agrees term by term with zeta on $`x>1`$. Uniqueness of analytic continuation gives the same equality on the continued domain. Lean calls this identity `LFunction_modOne_eq`. We only use the second choice in the word “either” in the input. Thus

```math
x>1/2,\quad s\ne1\quad\Longrightarrow\quad \zeta(s)\ne0. \tag{R}
```

**2. Take an arbitrary allowed zero.** Assume $`\zeta(s)=0`$, $`s\ne1`$, and $`s`$ is not a negative even integer. Exactly one of $`x<1/2,\ x=1/2,\ x>1/2`$ holds because $`x`$ is real. Equality gives the answer. The last case contradicts (R). We must rule out the first.

**3. Move to the other side.** Suppose $`x<1/2`$. Then $`1-x>1-1/2=1/2`$. The proposed zero is not 0 because $`\zeta(0)=-1/2`$. Therefore $`w=1-s`$ cannot equal 1. Otherwise subtracting 1 from the two sides of $`1-s=1`$ gives $`-s=0`$. Also $`w`$ cannot equal $`0,-1,-2,\ldots`$, since each of these numbers has real part at most zero. These checks allow the exact functional-equation theorem used by Lean. Applying (R) to $`w`$ gives $`\zeta(w)\ne0`$.

**4. Connect the two outputs.** The [functional equation](https://dlmf.nist.gov/25.4#E1) relates the values at the two inputs. Substituting $`1-w=s`$ gives

```math
0=\zeta(s)=2(2\pi)^{-w}\,\Gamma(w)\,\cos(\pi w/2)\,\zeta(w).
```

A product of finitely many finite complex numbers can be zero only if at least one factor is zero. Indeed, if each factor had an inverse, multiplying the equation by those inverses would give $`0=1`$.

**5. Check each factor.** Two is nonzero. Since $`2\pi>0`$, the power $`(2\pi)^{-w}`$ equals $`\exp(-w\log(2\pi))`$. It has inverse $`\exp(w\log(2\pi))`$, because the two exponents add to zero and $`\exp(0)=1`$. The gamma factor is finite and nonzero since $`\Re w>1/2>0`$. We already checked $`\zeta(w)\ne0`$. The only remaining possibility is $`\cos(\pi w/2)=0`$.

**6. Could the cosine be zero?** The complex cosine vanishes just at the numbers $`\pi/2+k\pi`$ with $`k`$ an integer. Thus $`\pi w/2=\pi/2+k\pi`$. Multiply both sides by 2, divide by the nonzero number $`\pi`$, and subtract $`w`$ from 1. We get $`w=1+2k`$ and $`s=1-w=-2k`$. The three possible signs of $`k`$ exhaust the integers.

* If $`k<0`$, then $`k\le-1`$ and $`-2k\ge2`$. This contradicts $`x<1/2`$.
* If $`k=0`$, then $`s=0`$, excluded at step 3.
* If $`k>0`$, write $`n=k-1`$. It is a nonnegative integer. Then $`s=-2(n+1)`$, exactly one of the excluded inputs. The change from $`k`$ to $`n`$ explains the natural-number conversion near the end of the formal proof.

**7. Conclude.** Each potential cause of a zero product has failed. So no allowed zero can have $`x<1/2`$. Together with step 2 this leaves exactly $`x=1/2`$. This proves the implication from EveryCharacter and the named classical results.

**Try to break the reasoning.** Drop the exclusion of $`-2`$. Then $`w=3`$, $`\cos(3\pi/2)=0`$, and the equation really can give zero while $`\zeta(3)\ne0`$. Drop the assumption at (R) instead. Symmetry alone then allows two zeros off the centre line. For instance $`f(s)=(s-1/4)(s-3/4)`$ satisfies $`f(1-s)=f(s)`$ because the two factors swap and both change sign. It has zeros at $`1/4`$ and $`3/4`$. The decisive information was (R).

## Where to check each deduction

All source links here point at [the initial public import](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005/src). The row numbers refer to that version.

| Reader's check | Original file and lines | What the code does |
|---|---|---|
| Target | [Main 4–6](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4-L6), [Statements 3–4](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L3-L4) | The first title uses Mathlib's RiemannHypothesis. The locally named statement on line 6 has the same expanded content. Both use rhOfAll. |
| Assumption for step 1 | [EveryCharacter 13–14](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/EveryCharacter.lean#L13-L14) | Read each “for every” and the disjunction. The pole exception is exactly the simultaneous case of the principal character and 1. |
| Specialisation | [MainTheorems 7–9](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Supplements/Kernels/MainTheorems.lean#L7-L9), [CritLine 29–32](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/CritLine.lean#L29-L32) | rhOfAll applies rh_of_every to allChi. Or.inr selects the second alternative. The rewrite gives (R). The primitive-character argument earlier in CritLine is not used here. |
| Input and cases | [RhOfRight 5–14](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L5-L14) | Expand the claim, name the three assumptions, split the real coordinate, exclude zero and record that pi is nonzero. |
| Reflection | [RhOfRight 15–30](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L15-L30) | Check each exception for the functional equation, substitute the zero and invoke (R) at the reflected point. |
| Product | [RhOfRight 31–39](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L31-L39) | Establish the first two nonzero factors and reduce the cosine equation to a zero product with pi. |
| Integer conversion | [RhOfRight 40–59](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L40-L59) | Eliminate the three signs of k. A cast of a nonnegative integer to a natural number and back preserves the value. |
| Finish | [RhOfRight 60–62](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L60-L62) | Multiply nonzero factors, close equality immediately, and contradict (R) on the right. |

### What still has to be understood before step 1

Read the following **backwards** from the result. This is a map of actual applications. It makes no assertion that the large mathematical claims inside them have been independently verified.

1. [MainConclusion 7–11](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean#L7-L11) supplies allChi from one local-to-global theorem often abbreviated as the row. Its input is [RowSrc 6](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean#L6). That line applies the theorem deriving certain Galois representations from a theta lift to the specific lift tLiftK. It is a reference to a proof, not a derivation in six lines.
2. [The record at lines 215–218](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean#L215-L218) asks for three entries. The first and last have exactly the same required type. The same row fills both. The middle is [local parameter existence](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/RecTExists.lean#L20). Reusing a theorem is legitimate, but it does not give independent evidence twice.
3. A separate input, called VWin, is constructed in [VwinOfRow 4–5](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean#L4-L5). It uses an open-image condition built from the row, a base-change identity and the row again.
4. [The assembly at lines 810–813](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean#L810-L813) takes those data into a theorem with seven inputs. Read them as two groups of previously established results, two separate components of the theta-integral and local-matching assertion, a covolume estimate, local parameter existence and VWin. The covolume application alone calls fifteen inputs. They include resolution, principalisation, a Poincaré–Lelong formula, two Hilbert–Samuel and positivity results, and ten further inputs. Counting inputs does not explain their content. The next proof-level job on this branch is to expand that seven-input theorem and check how the estimates exclude a zero. A label containing “literature” supplies no independent justification.

The final zero calculation uses none of the separate conclusions about primitive characters. A different deduction beginning at [CharacterBoxes, lines 211–215](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/RiemannHypothesisOfEveryCharacter.lean#L211-L215) also starts with EveryCharacter. It cannot be substituted silently for the route that the main theorem actually uses.

**Where the reader must pause.** A reader can verify the geometry, product logic, exceptional cases and source correspondence on this page. The proof of EveryCharacter, the origin of the analytic identities and the strong arithmetic construction have not all been taught here. The separate [student book](school-reader.md) develops prerequisites and the alternative construction. Neither document claims that an unassisted pupil has completed the entire proof.
