# From a prime-counting imbalance to the critical line

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Reading order](school-reader.md) · [Previous lesson](school-23.md) · [Practice](school-checks.md)

## What has to happen for one zero to be impossible

This chapter teaches Steps 24 and 25 of the manuscript. It begins after the hard
arithmetic construction has produced a particular one-sided estimate for a weighted
sum over prime powers. It follows the main deductions from that estimate to the
claim that the nontrivial zeros of the Riemann zeta function lie on the line
$`\operatorname{Re}s=1/2`$.

The chapter does **not** prove the imported arithmetic estimate. That estimate is the
output of Step 23. It is stated below as Import A. The earlier chapter
[The prime remainder at two cutoffs](milestone-02-prime-remainders.md) explains how
the estimate is extracted from the arithmetic comparison, subject to that chapter's
named premises. The full technical proof of the present two steps is
[A one-sided prime bound and the zeros of Dirichlet $`L`$-functions](one-sided-zero-criterion.md).

The argument has two parts.

1. If Import A and the labelled classical imports below are valid, Step 24 gives a
   zero-free half-plane.
2. If that zero-free half-plane and the classical zeta functional equation are valid,
   Step 25 puts every nontrivial zeta zero on the critical line.

This chapter explains that deduction. The status of Import A is recorded in
[the two-cutoff lesson](school-23.md).

---

## 1. The destination in ordinary language

A complex number has the form

```math
s=\sigma+it.
```

Here $`\sigma`$ and $`t`$ are ordinary real numbers, $`i^2=-1`$, and
$`\operatorname{Re}s=\sigma`$. On a picture of the complex plane, $`\sigma`$ is the
horizontal coordinate and $`t`$ is the vertical coordinate.

The Riemann zeta function is initially the infinite sum

```math
\zeta(s)=1+2^{-s}+3^{-s}+4^{-s}+\cdots
```

when $`\sigma>1`$. Mathematics extends it to almost the whole complex plane. A
**zero** is a point $`\rho`$ where $`\zeta(\rho)=0`$. The zeros
$`-2,-4,-6,\ldots`$ are called trivial zeros. The Riemann Hypothesis says that every
other zero has horizontal coordinate $`1/2`$. The point $`s=1`$ is a pole, not a zero.

Step 24 proves the one-sided assertion

```math
\zeta(\rho)=0,\quad \rho\ne1
\quad\Longrightarrow\quad
\operatorname{Re}\rho\le \frac12.
\tag{A}
```

Step 25 uses a mirror symmetry of zeta to turn (A) into the opposite inequality
$`\operatorname{Re}\rho\ge1/2`$. The two inequalities leave only equality.

The difficult point is Step 24. Its engine is a transform that turns a statement
about weighted primes into a statement about poles. Zeros of suitable
$`L`$-functions appear as poles of that transform. A carefully chosen auxiliary
prime prevents those poles from cancelling each other. A sign argument then says
the poles cannot exist.

---

## 2. The arithmetic input and the vocabulary it uses

### 2.1 Prime powers and the von Mangoldt weight

The function $`\Lambda(n)`$ records prime powers:

```math
\Lambda(n)=
\begin{cases}
\log p,&n=p^k\text{ for a prime }p\text{ and }k\ge1,\\
0,&\text{otherwise}.
\end{cases}
```

For example,

```math
\Lambda(8)=\log2,\qquad \Lambda(9)=\log3,\qquad \Lambda(12)=0.
```

A **modulus** $`q`$ is a positive whole number used for remainders. The notation
$`n\equiv1\pmod q`$ means that $`q`$ divides $`n-1`$. For $`q=8`$, the numbers
$`1,9,17,25,\ldots`$ are in the class $`1\pmod8`$.

For an odd prime $`d`$, the **Legendre symbol** $`\chi_d(n)=(n/d)`$ has value
$`1`$ when $`n`$ is a nonzero square modulo $`d`$, value $`-1`$ when it is a
nonsquare, and value $`0`$ when $`d\mid n`$. Therefore
$`1-\chi_d(n)`$ is respectively $`0,2,1`$.

We weight a prime power only when it lies in the class $`1\pmod q`$:

```math
\lambda_{q,d}(n)
=\mathbf 1_{n\equiv1\pmod q}\Lambda(n)(1-\chi_d(n)).
```

The symbol $`\mathbf 1`$ is a switch. It is $`1`$ when its condition is true and
$`0`$ otherwise.

**Small example.** Take $`q=8`$ and $`d=7`$. The number $`17`$ is prime and
$`17\equiv1\pmod8`$. Modulo $`7`$, it is $`3`$. The nonzero squares modulo $`7`$
are $`1,2,4`$, so $`3`$ is a nonsquare and $`\chi_7(17)=-1`$. Hence

```math
\lambda_{8,7}(17)=\log17\,(1-(-1))=2\log17.
```

The prime $`113`$ is $`1`$ modulo both $`8`$ and $`7`$. Thus
$`\chi_7(113)=1`$, so its weight is zero.

### 2.2 The centred remainder

Define

```math
R_{q,d}(x)=
\sum_{n\le x}\lambda_{q,d}(n)\left(\frac1n-\frac1x\right)
-\frac{\log x}{\varphi(q)}-c_{q,d}.
\tag{1}
```

Here $`\varphi(q)`$ counts the residue classes modulo $`q`$ that are coprime to
$`q`$. For example $`\varphi(8)=4`$, because $`1,3,5,7`$ are the four units
modulo $`8`$. The constant $`c_{q,d}`$ places the remainder around its expected
centre. Its precise analytic definition appears in Section 4.

Notice two details.

First, a term enters the sum at $`x=n`$ with factor
$`1/n-1/x=0`$. This is why $`R_{q,d}(x)`$ is continuous even though the list of
included whole numbers changes.

Second, the estimate needed below is only an **upper** bound. We do not assume
that $`|R_{q,d}(x)|`$ is small.

### Import A: the Step 23 arithmetic bound

For every positive multiple $`q`$ of $`18480`$, every prime

```math
d\equiv q/2-1\pmod q,
```

and every $`\varepsilon>0`$, the earlier work asserts that eventually

```math
R_{q,d}(x)\le x^{-1/2+\varepsilon}.
\tag{2}
```

“Eventually” means that there is a threshold, possibly depending on $`q,d`$, and
$`\varepsilon`$, after which the inequality holds for every real $`x`$.

This is the only import here from the large arithmetic construction. It is stated in
the pinned formal source as
[`eventually_primeRemainder_le_rpow`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean)
and is explained, from its named premises, in the
[two-cutoff chapter](milestone-02-prime-remainders.md).

**Remaining prerequisite at this point.** The previous lesson derives (2) from
named inputs. Any missing explanation of those inputs is still owed to the reader.

---

## 3. Why Dirichlet characters enter

A **Dirichlet character modulo $`q`$** is a multiplication-compatible way to
assign complex weights to residue classes. It is zero on numbers not coprime to
$`q`$. The principal character assigns $`1`$ to every unit. Each character $`\xi`$
has a Dirichlet $`L`$-function

```math
L(s,\xi)=\sum_{n\ge1}\frac{\xi(n)}{n^s}
```

for $`\operatorname{Re}s>1`$, followed by analytic continuation.

Take the two characters modulo 3. On the two permitted remainders 1 and 2, one
has values $`1,1`$ and the other $`1,-1`$. For the second one the multiplication rule
works because $`2\cdot2`$ has remainder 1 and $`(-1)(-1)=1`$. Both are zero at
multiples of 3. Their averages are 1 at remainder 1, zero at 2 and zero at 0.
Characters act like filters. Their orthogonality says that averaging all characters
selects one residue class:

```math
\frac1{\varphi(q)}\sum_{\xi\bmod q}\xi(n)
=
\begin{cases}
1,&n\equiv1\pmod q,\\
0,&n\not\equiv1\pmod q
\end{cases}
```

when $`n`$ is coprime to $`q`$. This is the analytic reason the prime sum restricted
to $`1\pmod q`$ can be written as an average of logarithmic derivatives of
$`L`$-functions.

The principal $`L`$-function has a pole at $`s=1`$. It is convenient to remove it:

```math
E_\xi(s)=
\begin{cases}
(s-1)L(s,\xi),&\xi\text{ principal},\\
L(s,\xi),&\xi\text{ nonprincipal}.
\end{cases}
\tag{3}
```

We also form the quadratic twist $`\xi\chi_d`$, meaning that the two character
values are multiplied.

### Classical Import B

We use these standard facts about Dirichlet $`L`$-functions.

- Each $`E_\xi`$ is holomorphic for $`\operatorname{Re}s>0`$.
- It is nonzero for $`\operatorname{Re}s>1`$.
- It is nonzero at $`s=1`$.
- For $`\operatorname{Re}s>1`$, differentiating the Euler product gives
  $`-L'/L=\sum_{n\ge1}\Lambda(n)\xi(n)n^{-s}`$.

These are imported classical results, not proved in this chapter.

---

## 4. Turning the prime remainder into a transform

Define the averaged logarithmic derivative

```math
G_{q,d}(s)=\frac1{\varphi(q)}
\left(
\sum_{\xi\bmod q}
\left(
\frac{E'_{\xi\chi_d}(s)}{E_{\xi\chi_d}(s)}
-\frac{E'_\xi(s)}{E_\xi(s)}
\right)-1
\right).
\tag{4}
```

Set $`c_{q,d}=G_{q,d}(1)`$. Character conjugates occur in pairs, so this value is
real.

For now take $`\operatorname{Re}s>2`$. In this safe region all relevant infinite
sums and integrals converge absolutely. Define the transform

```math
\Phi(s)=\int_0^\infty R_{q,d}(e^v)e^{(1-s)v}\,dv.
\tag{5}
```

The substitution $`x=e^v`$ turns multiplication in $`x`$ into addition in $`v`$.
The factor $`e^{(1-s)v}`$ makes this a Laplace-type transform.

### 4.1 The kernel calculation

For one fixed $`n`$, its contribution begins at $`v=\log n`$. Direct integration
gives

```math
\begin{aligned}
&\int_{\log n}^\infty
\left(\frac1n-e^{-v}\right)e^{(1-s)v}\,dv\\
&=\frac1n\int_{\log n}^\infty e^{(1-s)v}\,dv
-\int_{\log n}^\infty e^{-sv}\,dv\\
&=\frac{n^{-s}}{s-1}-\frac{n^{-s}}s
=\frac{n^{-s}}{s(s-1)}.
\end{aligned}
\tag{6}
```

For example the first integral uses the antiderivative
$`e^{(1-s)v}/(1-s)`$. Multiplying the lower endpoint by $`-1/n`$ gives
$`-n^{1-s}/[n(1-s)]=n^{-s}/(s-1)`$. In the second, the antiderivative is
$`-e^{-sv}/s`$. Subtracting its integral gives $`-n^{-s}/s`$.
At infinity both exponentials vanish for $`\operatorname{Re}s>2`$. To check
the exchange, write $`\sigma=\operatorname{Re}s`$. The kernel before the
exponential is nonnegative for $`v\ge\log n`$. Its absolute integral with the
exponential is the same calculation with $`\sigma`$ replacing $`s`$. Multiplying
by $`\lambda_{q,d}(n)\le2\log n`$ gives a convergent sum by the grouping argument
in the opening lesson. We use the theorem allowing interchange for an absolutely
integrable sum.

### 4.2 The cancellation at $`s=1`$

Character orthogonality and Classical Import B give

```math
\sum_{n\ge1}\lambda_{q,d}(n)n^{-s}
=G_{q,d}(s)+\frac{s}{\varphi(q)(s-1)}.
\tag{7}
```

To see the correction term in (7), use the ordinary logarithmic derivatives
first. Subtracting the untwisted one from the twisted one gives a coefficient
$`\Lambda(n)\xi(n)(1-\chi_d(n))`$. Averaging selects the required remainder
class. For the principal character the replacement of $`L`$ by $`(s-1)L`$
adds $`1/(s-1)`$ to its derivative divided by itself. It occurs on the
subtracted side. No twist is principal, because $`d`$ is coprime to $`q`$:
choose an integer equal to 1 modulo $`q`$ and a nonsquare unit modulo $`d`$
by the Chinese remainder theorem. The twisted value there is $`-1`$.
Restoring the principal term and the subtracted 1 in (4) adds
$`(1/(s-1)+1)/\varphi(q)=s/(\varphi(q)(s-1))`$.

The transform of $`(\log x)/\varphi(q)=v/\varphi(q)`$ is
$`1/[\varphi(q)(s-1)^2]`$. The second term in (7), after multiplication by the
kernel factor $`1/[s(s-1)]`$, is exactly the same double-pole term. The subtraction
in (1) cancels it. The constant $`c_{q,d}`$ also has transform
$`c_{q,d}/(s-1)`$. Therefore

```math
\boxed{
\Phi(s)=\frac{G_{q,d}(s)/s-c_{q,d}}{s-1}.
}
\tag{8}
```

Although (5) was first justified only for $`\operatorname{Re}s>2`$, the right side
of (8) continues it meromorphically to $`\operatorname{Re}s>0`$. “Meromorphic”
means holomorphic except at isolated poles.

At $`s=1`$, the numerator is
$`G_{q,d}(1)-c_{q,d}=0`$. Thus the apparent division by $`s-1`$ is removable.
The transform is regular at $`1`$.

### 4.3 How a zero becomes a pole

If a holomorphic function $`F`$ has a zero of order $`m`$ at $`z`$, then locally
$`F(s)=(s-z)^m h(s)`$, where $`h(z)\ne0`$. Hence

```math
\frac{F'(s)}{F(s)}=\frac{m}{s-z}+\frac{h'(s)}{h(s)}.
```

So a zero of order $`m`$ creates a simple pole with residue $`m`$ in $`F'/F`$.
Applying this to (4) and then (8) gives, for $`z\ne1`$,

```math
\operatorname*{Res}_{s=z}\Phi(s)
=\frac{\displaystyle\sum_{\xi\bmod q}
\left(
\operatorname{ord}_zE_\xi-
\operatorname{ord}_zE_{\xi\chi_d}
\right)}
{\varphi(q)z(1-z)}.
\tag{9}
```

The sign in (9) matters. The untwisted zeros enter with a plus sign. The twisted
zeros enter with a minus sign. Without further work they could cancel.

The transform identity and residue formula are represented in the pinned files
[`PrimeError.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean)
and
[`Criterion.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean).

---

## 5. Choosing one auxiliary prime that prevents cancellation

Suppose we want to rule out a proposed zero

```math
\rho=\sigma+it,\qquad \sigma>\beta>\frac12.
```

There are only finitely many characters modulo the fixed $`q`$. We need one prime
$`d`$ such that none of their twists $`E_{\xi\chi_d}`$ has a zero in the rectangle

```math
\operatorname{Re}s\ge\beta,qquad
|\operatorname{Im}s|\le |t|.
\tag{10}
```

Then in particular no twisted zero occurs at $`\rho`$.

### Imported Lemma C: simultaneous auxiliary-prime choice

Assume $`8\mid q`$. Let $`a_0`$ be a unit modulo $`q`$ with
$`a_0\equiv7\pmod8`$. For every $`\beta>1/2`$ and height $`H`$, there is a prime
$`d\equiv a_0\pmod q`$ for which every twist $`E_{\xi\chi_d}`$ is zero-free in

```math
\operatorname{Re}s\ge\beta,qquad |\operatorname{Im}s|\le H.
```

This is a substantial analytic number theory lemma. Its proof uses theta functions,
Mellin transforms, the three-lines theorem, quadratic reciprocity, the
Pólya–Vinogradov inequality, and an average over possible primes. The counting
conclusion is that bad primes are too sparse to fill the required residue class.
The full derivation is in Section 3 of the
[technical chapter](one-sided-zero-criterion.md), with the pinned formal counterpart
in
[`QuadraticTwist.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean).

We use this lemma with $`H=|t|`$. This order matters. The proposed zero fixes the
height first. The lemma then chooses $`d`$ for that rectangle.

**Read the [auxiliary-prime lesson](school-auxiliary-prime.md) here.** It explains
the cost of one bad prime, the total cost bound, and why a prime must be left.
Its classical inputs still need their own derivations. On returning, keep that
same chosen prime throughout the sign argument.

With this selected $`d`$, formula (9) at $`\rho`$ has no negative twisted-order
terms. It becomes

```math
\operatorname*{Res}_{s=\rho}\Phi(s)
=\frac{\sum_\xi\operatorname{ord}_\rho E_\xi}
{\varphi(q)\rho(1-\rho)}.
\tag{11}
```

We still need to prove that $`\Phi`$ has no pole at $`\rho`$. That is the job of the
one-sided sign argument.

---

## 6. Why an upper bound can forbid poles

Assume for this chosen $`d`$ that eventually

```math
R_{q,d}(x)\le x^{\beta-1}.
\tag{12}
```

Set $`x=e^v`$. Multiplying (12) by $`e^v`$ gives

```math
e^vR_{q,d}(e^v)\le e^{\beta v}.
```

Choose a constant $`K\ge1`$ large enough to cover the finite initial interval where
the eventual bound may not yet hold. Then

```math
f(v)=Ke^{\beta v}-e^vR_{q,d}(e^v)\ge0
\qquad(v\ge0).
\tag{13}
```

Its Laplace transform is

```math
\Psi(s)=\frac K{s-\beta}-\Phi(s).
\tag{14}
```

### The real-axis sign check

For a real number $`r`$ with $`\beta<r<1`$, the chosen auxiliary prime removes all
twisted zeros in (9). Every remaining order
$`\operatorname{ord}_rE_\xi`$ is a nonnegative whole number. Also

```math
\varphi(q)>0,qquad r>0,qquad 1-r>0.
```

Therefore every real residue of $`\Phi`$ between $`\beta`$ and $`1`$ is
nonnegative. At $`1`$, $`\Phi`$ is regular by the cancellation in Section 4.2. For
real $`r>1`$, Classical Import B says the $`E_\xi`$ have no zeros, so the residues
are zero. Thus all real residues of $`\Phi`$ to the right of $`\beta`$ are
nonnegative.

Because of the minus sign in (14), all real residues of $`\Psi`$ strictly to
the right of $`\beta`$ are nonpositive. We need no sign claim on the boundary.

### Imported Lemma D: Landau's positive-transform argument

If a nonnegative continuous function has a Laplace transform, the real boundary of
its convergence cannot be crossed by a holomorphic continuation of that transform.
In the present setting, the residue sign above forces any possible boundary pole to
be removable. Positivity then pushes convergence a little farther left, contradicting
the definition of the boundary. Therefore the boundary cannot lie to the right of
$`\beta`$.

Here is the key algebra of that contradiction. Suppose the boundary were a real
number $`a>\beta`$. Since $`f(v)\ge0`$, as real $`s`$ decreases to $`a`$, a pole of
its transform can only have nonnegative residue. But (14) and the residue sign for
$`\Phi`$ say the residue is nonpositive. Hence it is zero and the apparent pole is
removable. Expand at a nearby real point $`b>a`$:

```math
\Psi(b-t)
=\sum_{n\ge0}\frac{t^n}{n!}
\int_0^\infty v^nf(v)e^{-bv}\,dv.
\tag{15}
```

Every summand is nonnegative. Monotone convergence lets us combine them:

```math
\Psi(b-t)
=\int_0^\infty f(v)e^{-bv}
\left(\sum_{n\ge0}\frac{(tv)^n}{n!}\right)dv
=\int_0^\infty f(v)e^{-(b-t)v}\,dv.
\tag{16}
```

Here is a choice that guarantees the Taylor expansion reaches far enough.
If the available disc about $`a`$ has radius $`r>0`$, take $`b=a+r/4`$ and
$`t=3r/8`$. The disc of radius $`r/2`$ about $`b`$ fits inside the first one,
since $`r/4+r/2<r`$. The step $`3r/8`$ is smaller than $`r/2`$, yet
$`b-t=a-r/8<a`$. The left side is finite, so the integral converges left of its
supposed boundary. This is the contradiction.

The conclusion is

```math
\Phi(s)\text{ has no pole when }\operatorname{Re}s>\beta.
\tag{17}
```

The exact analytic lemma is proved in the
[technical chapter](one-sided-zero-criterion.md#4-the-real-boundary-of-a-positive-laplace-transform)
and represented in the pinned source
[`Landau.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean).

The residue sign is essential. For example, if
$`R(e^v)=-e^{(a-1)v}`$ with $`a>\beta`$, then the one-sided upper bound holds, but
$`\Phi(s)=-1/(s-a)`$ has a pole with negative residue. The sign condition is exactly
what excludes this counterexample.

---

## 7. Completing Step 24

Return to the proposed zero $`\rho`$ with $`\operatorname{Re}\rho>\beta`$. Equation
(17) says $`\Phi`$ is holomorphic there, so its residue at $`\rho`$ is zero. Equation
(11) then says

```math
0=
\frac{\sum_{\xi\bmod q}\operatorname{ord}_\rho E_\xi}
{\varphi(q)\rho(1-\rho)}.
\tag{18}
```

The denominator is nonzero because $`q>0`$, $`\rho\ne0`$, and $`\rho\ne1`$. Each
term in the numerator is a nonnegative whole number. A sum of nonnegative whole
numbers can equal zero only when every term is zero. Therefore

```math
E_\xi(\rho)\ne0
\quad\text{for every character }\xi\bmod q.
\tag{19}
```

For $`\rho\ne1`$, removing the principal pole in (3) does not change whether the
function is zero. Hence

```math
L(\rho,\xi)\ne0.
```

This proves the one-sided criterion:

> If the eventual bound $`R_{q,d}(x)\le x^{\beta-1}`$ holds for every auxiliary
> prime in the required class, then no Dirichlet $`L`$-function modulo $`q`$ has a
> zero at $`\rho\ne1`$ with $`\operatorname{Re}\rho>\beta`$.

Now apply Import A. Choose $`q=18480`$. Then

```math
a_0=q/2-1=9239.
```

We have $`9239\equiv7\pmod8`$. It is also coprime to $`18480`$, because any common
divisor divides

```math
18480-2(9239)=2,
```

while $`9239`$ is odd.

Suppose $`\operatorname{Re}\rho>1/2`$. Choose a real number $`\beta`$ strictly
between them:

```math
\frac12<\beta<\operatorname{Re}\rho.
```

Put $`\varepsilon=\beta-1/2>0`$. Then the exponent in Import A is

```math
-\frac12+\varepsilon
=-\frac12+\beta-\frac12
=\beta-1.
\tag{20}
```

So Import A gives exactly the hypothesis required by the criterion.

For the principal character modulo $`q`$,

```math
L(s,\xi_0)=\zeta(s)\prod_{p\mid q}(1-p^{-s}).
\tag{21}
```

When $`\operatorname{Re}s>0`$, no factor $`1-p^{-s}`$ is zero because
$`|p^{-s}|=p^{-\operatorname{Re}s}<1`$. Thus a zeta zero in this region would also
be a zero of the principal $`L`$-function. The criterion excludes it when
$`\operatorname{Re}s>\beta`$. Since $`\beta`$ was chosen below
$`\operatorname{Re}\rho`$, the proposed zero cannot exist.

We have proved, conditional on the labelled imports,

```math
\boxed{
\zeta(\rho)=0,\ \rho\ne1,\ \operatorname{Re}\rho>0
\quad\Longrightarrow\quad
\operatorname{Re}\rho\le\frac12.
}
\tag{22}
```

That is Step 24.

---

## 8. Completing Step 25 by reflection

Step 24 rules out zeros to the right of the line. It does not by itself rule out a
zero to the left. Step 25 uses symmetry.

### Classical Import E: the functional equation

The completed zeta function can be written as

```math
\Lambda(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s),
```

with the usual treatment of its poles. Its functional equation is

```math
\Lambda(s)=\Lambda(1-s).
\tag{23}
```

The gamma function has no zeros. The factor $`\Gamma(s/2)`$ has poles at
$`0,-2,-4,\ldots`$. At the negative even inputs, the reflected argument is
a real number greater than 1, where the completed function is finite and
nonzero. To make the two sides equal, zeta must cancel the gamma pole there.
At 0 the reflected point is 1, itself a pole. The completed function therefore
has a pole at 0 too. We use the classical value $`\zeta(0)=-1/2`$, so 0 is
not a zeta zero. The symbol $`\Lambda(s)`$ in this subsection denotes the
completed function, distinct from the earlier prime-power weight.

Let $`\rho`$ be a zeta zero that is not $`1,-2,-4,\ldots`$. At such a point the
gamma factors needed to use (23) are finite and nonzero. There is one apparent family
to check after reflection. If $`1-\rho`$ were a nonpositive even integer, then
$`\rho`$ would be a positive odd integer. The case $`\rho=1`$ is excluded. The
positive odd integers larger than $`1`$ lie to the right of $`1/2`$, so Step 24 says
they are not zeros. Therefore no exceptional gamma pole blocks the reflection.

It follows from (23) that

```math
\zeta(\rho)=0
\quad\Longrightarrow\quad
\zeta(1-\rho)=0
\tag{24}
```

for every zero under discussion.

Apply Step 24 first to $`\rho`$. If the real part is already nonpositive the
following inequality holds immediately. Otherwise it follows from (22):

```math
\operatorname{Re}\rho\le\frac12.
\tag{25}
```

The reflected zero $`1-\rho`$ now has real part at least $`1/2>0`$ and
cannot equal 1 since $`\rho\ne0`$. Apply (22) again:

```math
\operatorname{Re}(1-\rho)\le\frac12.
```

Since $`\operatorname{Re}(1-\rho)=1-\operatorname{Re}\rho`$, this says

```math
1-\operatorname{Re}\rho\le\frac12,
```

so

```math
\operatorname{Re}\rho\ge\frac12.
\tag{26}
```

Combining (25) and (26) gives

```math
\boxed{\operatorname{Re}\rho=\frac12.}
```

This is Step 25. The corresponding pinned formal statement is in
[`Main.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Main.lean).

**Symmetry check with a number.** If a hypothetical zero had real part $`0.4`$, its
reflection would have real part $`1-0.4=0.6`$. Step 24 forbids the reflected zero.
If a hypothetical zero had real part $`0.7`$, Step 24 forbids it directly. Only
$`0.5`$ reflects to $`0.5`$.

---

## 9. The complete dependency chain for these two steps

The ending can now be read as one uninterrupted chain.

1. Step 23 supplies the one-sided bound (2) for every required auxiliary prime.
2. Character orthogonality converts the weighted prime-power series into the
   logarithmic derivatives in (7).
3. The kernel calculation (6) converts the centred remainder into the meromorphic
   transform (8).
4. Zeros of the $`E`$-functions become poles, with residue formula (9).
5. Imported Lemma C chooses one prime $`d`$ for which all twisted zeros are absent
   in the rectangle containing the proposed zero.
6. On the real axis, every remaining residue to the right of $`\beta`$ has the
   required nonnegative sign.
7. The one-sided remainder bound makes the function $`f`$ in (13) nonnegative.
8. Imported Lemma D uses positivity and the residue sign to show that $`\Phi`$ has
   no pole in $`\operatorname{Re}s>\beta`$.
9. At the proposed zero, the residue is therefore zero. It is also a nonzero factor
   times a sum of nonnegative zero orders. Every order must vanish.
10. Import A lets $`\beta`$ approach $`1/2`$ from above, so zeta has no zero to the
    right of the critical line.
11. Classical Import E reflects any nontrivial zero $`\rho`$ to $`1-\rho`$.
12. Applying the right-half exclusion to both points forces
    $`\operatorname{Re}\rho=1/2`$.

No step in this list turns numerical evidence into proof. The conclusion is only as
strong as Import A, the auxiliary-prime lemma, the transform and Landau arguments,
and the classical analytic facts named where they enter.

## 10. What remains to be established outside this chapter

This chapter deliberately leaves the following obligations visible.

- The Step 23 arithmetic bound is imported. Its proof depends on the earlier
  arithmetic construction and comparison.
- The simultaneous auxiliary-prime lemma is imported with its long analytic proof
  located in the technical chapter and pinned source.
- Standard analytic continuation, Euler products, nonvanishing facts, character
  orthogonality, and the zeta functional equation are classical imports.
- The cited Lean files are source correspondence and machine-checked artifacts. Their
  existence does not make this teaching chapter an independent human verification.
- The existing independent AI report passed Steps 24 and 25 from their stated inputs.
  It explicitly did not establish the arithmetic bound or the whole manuscript.

Within those boundaries, Steps 24 and 25 do exactly one job. They convert the earlier
one-sided prime estimate into a zero-free right half-plane, then use zeta's reflection
symmetry to make the half-plane statement into the critical-line statement.
