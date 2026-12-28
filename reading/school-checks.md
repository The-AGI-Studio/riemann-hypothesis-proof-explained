# Work it out before reading the answer

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Reading order](school-reader.md) · Practice and worked solutions

Try the questions without the answers. If a line of an answer is unfamiliar, mark that line. A score alone would not tell us where an explanation failed. These questions test the route through the proof, not mastery of every imported theorem.

## 1. How many times does 2 contribute?

Find the divisors of 24 with nonzero prime-power weight. Why does the weight assigned to 8 use $`\log2`$, rather than $`\log8`$?

**Answer.** The divisors are 1, 2, 3, 4, 6, 8, 12 and 24. Only 2, 3, 4 and 8 are powers of a single prime. The first occurrence of 2 contributes $`\log2`$. Its second occurrence is counted by 4, and its third by 8. Their total with the 3 is $`3\log2+\log3=\log24`$. Using $`\log8`$ for 8 would count powers of 2 already included.

## 2. What does the prime filter actually count?

With modulus 8, auxiliary prime 7 and cutoff 18, what is the sum before the expected terms are subtracted? What was it at 17?

**Answer.** The candidates are 1, 9 and 17. The first is not a prime power. Nine has remainder 2 modulo 7, a square because $`3^2=9\equiv2`$. Seventeen has remainder 3, a nonsquare. Only 17 contributes. The answer at 18 is $`2\log17(1/17-1/18)=\log17/153`$. At 17 the last factor is zero. The full remainder would also include the two subtractions.

## 3. What goes wrong if the choices are made independently?

Suppose one rule allows only the numbers 2 and 4, while a second allows only 3 and 5. Both rules have examples. Does that supply a number for both? How does the problem arise with short arrows?

**Answer.** The two lists have no common member. A short family without enough independent directions and a spanning family of very long vectors tell us nothing about whether there is a short spanning family. Step 22 chooses its basis from the actual images of short forms and retains each original representative.

## 4. Why do we square the denominator?

An arrow has coordinates $`(1/3,0)`$. Pair it with $`(0,2)`$. Find the squared area before and after multiplying the first arrow by 3. What factor did it cost?

**Answer.** Initially the area is $`2/3`$, so the square is $`4/9`$. Afterwards the area is 2 and the square is 4. The ratio is $`4/(4/9)=9=3^2`$. The logarithmic cost is $`2\log3`$. One copy would give an incorrect answer.

## 5. Can we throw away the sign?

In the comparison take $`d=10,\ n=8,\ H=8,\ F=1,\ I=2`$. What is the largest signed $`R`$ permitted by $`d(H-3F)\le n(H-R+F)+2dI`$? Does the same inequality exclude $`R=-100`$?

**Answer.** The left side is $`10(8-3)=50`$. The right side is $`8(9-R)+40=112-8R`$. Thus $`8R\le62`$ and $`R\le31/4`$. At $`-100`$ the right side is 912 and the inequality holds. The calculation proves no matching lower bound. These practice inputs test the algebra only.

## 6. Does a nearly full family have to be full?

Suppose the dimension is 100 and a size comparison guarantees at least 96 independent vectors. How many more could you need? If I hand you four copies of a vector already chosen, is that enough?

**Answer.** At most four more directions. Four copies supply none. After ignoring the span of what was already chosen, each copy becomes zero. Step 21 needs a family that spans what remains. It also needs upper bounds on the cost of using those added vectors.

## 7. Where does 32 come from?

Assume the bound at whole numbers has coefficient $`64\phi+3`$. Passing to a real cutoff costs a factor of two and adds a term with coefficient 26. Find the resulting coefficient.

**Answer.** $`2(64\phi+3)+26=128\phi+6+26=128\phi+32`$. The factor two applies to the old integer bound. The 26 is added after that step. Treating it as part of the old bound would give a different number.

## 8. Could a new pole simply cancel?

Suppose a logarithmic derivative has a term $`3/(s-z)`$, and we subtract another with exactly the same term. Does seeing no pole in the difference show that the original had none?

**Answer.** No. The difference has coefficient $`3-3=0`$ despite two poles. The auxiliary-prime argument arranges for every relevant twisted order to be zero. Only then can a sum of nonnegative untwisted orders be forced to vanish individually.

## 9. Why is a positive error limit alone insufficient?

Suppose someone says the function $`R(e^v)=-e^{(a-1)v}`$ obeys the upper bound $`R(e^v)\le e^{(\beta-1)v}`$, where $`a>\beta`$. Can its transform still have a pole at $`a`$?

**Answer.** Yes. A negative number is below a positive number. Multiplying by $`e^{(1-s)v}`$ gives $`-e^{(a-s)v}`$. Integrating from zero to infinity for real $`s>a`$ gives $`-1/(s-a)`$, whose residue is negative. The actual proof needs the separately established sign of the real residues.

## 10. What if the zero were at $`0.48+7i`$?

Give the reflected point. Explain why the pair would disprove the claim if it existed. Which argument rules it out?

**Answer.** Subtract from 1 to get $`0.52-7i`$. Neither horizontal coordinate is $`1/2`$. Symmetry alone permits this pair. The one-sided bound and the analytic criterion forbid the reflected point. In a direct numerical example one may take the intermediate line at $`0.51`$. This uses $`\varepsilon=0.01`$ in the error estimate. These points are hypothetical.

## 11. What happens at zero?

The gamma factor in the completed expression has a pole at 0. Does that make 0 another trivial zero of zeta?

**Answer.** No. The completed function already has a pole at 0, reflected from 1. The value $`\zeta(0)=-1/2`$ is nonzero. At negative even integers the situation is different, because their reflected points are greater than one and the completed function is finite and nonzero there.

## 12. What would still need proving?

Choose any imported claim in the middle lessons. Explain the exact conclusion it supplies. Then ask what breaks if you remove it.

**Answer.** One example is the short spanning theorem. Without it, the selected directions might be too long, so there is no justified upper bound of the required size for the squared volume. Even correct algebra after that point would be conditional. Finding such an input means the explanation owes the reader a proof. It is not a counterexample to the formal proof.

[Return to the beginning](school-reader.md) · [Read the dependency notes](school-dependencies.md)
