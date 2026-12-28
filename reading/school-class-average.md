# Why averaging over the classes works

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

A reader of [the pair count](school-pair-count.md) can ask a precise question. The sum there already includes every first class. Why does the answer carry the number of classes just once? And where does the enormous divisor $`N^{kf}`$ come from?

We will derive this average from smaller results of the [shorter formalization](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src). We give the elementary counting, algebra and averaging arguments here. The construction of the field and its lattices, two infinite sums and the invariant integration theorem are among the earlier results still needed. A separate [source register](class-average-map.md) specifies them.

## First do the average by hand

Suppose three boxes contain 2, 4 and 6 counters. Pair each box with the next, going round a circle. The sums are 6, 10 and 8. Each is at most 10. Adding the three inequalities gives an upper bound of 30. Each box appeared twice, so the sum of the contents is at most 15. The actual sum is 12. A bound can be correct without being exact.

This works because every box is counted equally often. If the third box never appeared, it could hold a million counters. In our proof we must establish the equivalent of equal counting. It is surprisingly easy to get this wrong.

## What we are counting

Keep one admissible filling throughout. Retain the notation of the preceding lesson. There are $`a`$ classes. For each class $`c`$, the construction supplies a lattice $`\Lambda_c`$ in the definite space. Think first of the integer grid in a plane. A smaller grid inside it is called a sublattice. The mathematical lattices here have arithmetic coordinates at all finite places of a number field. We will state exactly which facts about those coordinates we use.

Let $`k`$ count the ambient directions, $`l`$ the missing directions and $`r=k-l`$ the directions kept. Take $`0\le l\le k`$. Write $`n=\varrho+1`$ for the frame size, $`f`$ for the number of infinite places, $`b`$ for the size parameter and $`N`$ for the auxiliary prime. Set

```math
D=b^{n^3 f},\qquad \tau=b^{kf/4}.
```

For each class, add one weight for every rank $`r`$ sublattice $`L`$ inside $`\Lambda_c`$ with discriminant $`\Delta(L)\le D`$.

```math
F(c)=\sum_L\frac{1}{\Delta(L)^k}.
```

The discriminant here is a positive measure of arithmetic size in the source's normalization. A discriminant of 2 at $`k=3`$ gives the weight $`1/8`$. A discriminant of 4 gives $`1/64`$. Bigger discriminants carry less weight. For any possibly infinite list of nonnegative terms we define its sum as the least upper bound of its finite subtotals. It may initially be infinite.

Our target is

```math
\sum_c F(c)\le\frac{a}{N^{kf}}\tau^{l+1}.
```

We will actually keep a smaller power of $`\tau`$.

## Why taking a different representative matters

The class of an object $`g`$ is the collection of objects $`\gamma g k_0`$ obtained by an allowed change on the left and an allowed change on the right. Write $`\Gamma`$ for the left group and $`K`$ for the right group. This collection is called a double coset. We use $`[g]`$ for it. In this paragraph $`k_0`$ denotes a group element, unrelated to the numerical rank $`k`$.

It sounds reasonable to send the class of $`g`$ to the class of $`g t`$ for a fixed move $`t`$. Test it with three cards. Take only the identity on the left. On the right allow the identity and the swap $`s=(12)`$ of cards 1 and 2. The identity and $`s`$ represent the same class. Let $`t=(23)`$. For $`t`$ and $`s t`$ to be in the same class there would have to be some permitted $`v`$ with $`s t=t v`$. Multiplying on the left by the inverse of $`t`$ gives $`v=t^{-1}s t=(13)`$. That swap is not allowed. Two representatives of the same class have now given different answers.

The proof instead evaluates a sum at **every** starting object $`g`$. It averages only after adding the translated readings.

## The precise averaging rule

Let $`T`$ be a nonempty finite list of moves $`t`$, of length $`m_T`$. Repetitions are allowed here. Suppose for every $`g`$

```math
\sum_{t\in T} F([gt])\le m_T A
```

with a finite nonnegative number $`A`$. Choose one move $`t_0`$. Every class $`[z]`$ occurs by starting at $`g=z t_0^{-1}`$. Each reading is therefore finite since it is one nonnegative term in a finite bound.

Define the surplus $`s(g)=A-F([g])`$. It can be negative. Adding over the moves gives

```math
\sum_{t\in T}s(gt)=m_T A-\sum_{t\in T}F([gt])\ge0.
```

Here are two exact properties supplied by the earlier theory. We use the class integral $`J`$, normalized so the level subgroup $`K`$ has volume 1.

1. Integrating a nonnegative function gives a nonnegative answer. Integrating a finite sum of right translates of our left-invariant, locally constant function gives the sum of the integrals before translating. This property is proved by passing to a common finer level. It is not the assertion about representatives that just failed.
2. For a function fixed on the right by $`K`$, its integral is the sum of its class values, each divided by the number of symmetries $`\gamma\in\Gamma`$ that also belong to $`gKg^{-1}`$. This intersection is the stabilizer. The source level has the **freeness** property that the intersection contains only the identity at every $`g`$. Its size is therefore 1.

To see why the last sentence matters, take surpluses $`1,-3/2`$. With weights $`1,1/2`$ their sum is $`1-3/4=1/4`$. With weights 1 and 1 their sum is $`1-3/2=-1/2`$. Dropping weights without proving freeness can reverse the sign.

The surplus is fixed under changing a representative on either side, by its definition. Apply property 1, then property 2 and freeness.

```math
0\le J\left(\sum_{t\in T}s(\,\cdot\,t)\right)
 =m_T J(s)=m_T\left(a A-\sum_c F(c)\right).
```

Divide by the positive integer $`m_T`$. Moving the sum to the other side gives $`\sum_c F(c)\le a A`$. This explains the single factor $`a`$.

## The rows that can contribute

For the actual list, $`T`$ consists of representatives of cosets of the lattice stabilizer inside the standard level. The source gives

```math
m_T\ge (N^k/b)^f>0.
```

The starting object $`g`$ gives a common ambient lattice. For each move, a rational change of coordinates carries the lattices being counted into that common lattice. The transformation has an inverse and preserves both rank and discriminant. Distinct lattices for this move remain distinct. Every image passes an additional test. A designated row, taken from the inverse of the level representative, must give zero modulo the chosen level element $`\pi_N`$ on every vector of the lattice in the transported coordinates. The quotient by $`\pi_N`$ has $`N^f`$ elements. The source proves that congruent rows come from the same stabilizer coset. These are arithmetic inputs.

For a small example, working modulo 5 means that two integers agree when their difference is a multiple of 5. A row $`(x,y)`$ kills $`(1,0)`$ modulo 5 exactly when $`x=0`$ modulo 5. The second coordinate can have any of the five remainders. For the smaller grid generated by $`(5,0)`$, every row passes. There are 25 possibilities. The factor of 5 came from the index of the smaller grid in the full horizontal grid. Index means the number of different remainders modulo the smaller grid.

Here is the general counting step. The saturation of $`L`$ consists of all points of the common grid in the same rational subspace $`V`$. Write $`i`$ for the finite index of $`L`$ in that saturation and $`d`$ for the discriminant of the saturation. These are different letters from the moving prime and the auxiliary character used earlier. The arithmetic normalization gives

```math
d\ge1,\quad i\ge1,\quad \Delta(L)=di\le D .
```

In the common coordinates the source supplies a primitive basis matrix $`M`$ for the saturation, completed by $`l`$ columns to a full integral basis with integral inverse. The lattice $`L`$ has basis $`MB`$ for an integral matrix $`B`$ invertible over the ambient coordinate ring of finite adeles. The number of row classes modulo the integral rows multiplied by $`B`$ is $`i`$. This row-index equality is a separate source fact.

A passing row $`Y`$ satisfies $`YMB=\pi_N W`$ with integral row $`W`$. Record the class of $`W`$ modulo rows multiplied by $`B`$, followed by the $`l`$ residues of $`Y`$ on the added columns. Suppose two rows give the same record. Subtract their equations. The difference of the two $`W`$'s equals $`ZB`$ for some integral row $`Z`$. Thus

```math
(Y_1-Y_2)MB=\pi_N ZB .
```

Cancel $`B`$ on the right in the ambient ring. This gives $`(Y_1-Y_2)M=\pi_N Z`$. The remaining $`l`$ entries also vanish modulo $`\pi_N`$ by the record. Multiplication by the integral inverse of the completed basis preserves this congruence. The original rows are congruent, so they came from the same coset. There are at most

```math
i(N^f)^l
```

records. We never cancelled $`B`$ modulo $`\pi_N`$, where it might have no inverse.

## Pay for the repetition and sum

Write $`\mu=2\varrho+4=2n+2`$. One lattice contributes at most $`(N^f)^l i/(di)^k`$ across the entire list of moves. We want to separate the costs of the subspace and the index. Multiply $`i/(di)^k`$ by $`d^{k+1} i^{r+\mu}`$. Because $`r=k-l`$, the result is

```math
d i^{1+\mu-l}\le d i^{1+\mu}\le (di)^{1+\mu}\le D^{1+\mu}.
```

The first inequality uses $`i^l\ge1`$, the second uses $`d^\mu\ge1`$, and the last uses $`di\le D`$. All factors are positive. Dividing back proves

```math
\frac{i}{(di)^k}\le\frac{D^{1+\mu}}{d^{k+1}i^{r+\mu}} .
```

The source uses $`D^{2+\mu}`$. We may keep the smaller power.

Group the lattices by their saturated subspace. Keep the lattice itself as a second entry, so no two different lattices are identified. Enlarge the sum to all finite-index sublattices of each saturation. All weights are nonnegative, so enlarging this collection cannot decrease the sum. We use two earlier bounds, with $`X=200fk\,\mathrm{rd}(E)`$ and $`\mathrm{rd}(E)`$ the positive root discriminant of the field.

```math
\sum_{L\subseteq\mathrm{sat}(V)} i(L)^{-(r+\mu)}\le 2^k,\qquad
 \sum_{\dim V=r}d(V)^{-(k+1)}\le X^{f(k+1)l}.
```

The first sum is over finite-index sublattices only. The first estimate follows from an ideal zeta sum bounded by 2, raised to at most $`k`$ powers. The second is a geometric estimate over rational subspaces. Both still require earlier lessons. Bounding the inner sum by the same $`2^k`$ for every subspace and then applying the second bound gives

```math
\sum_{t\in T}F([gt])\le (N^f)^l D^{\mu+1} 2^k X^{f(k+1)l}.
```

This argument works on finite subtotals first and hence for their least upper bound.

## Where the large divisor comes from

Divide by $`m_T`$. Since $`m_T\ge N^{kf}/b^f`$, its reciprocal is at most $`b^f/N^{kf}`$. We obtain a bound $`A`$ valid for every starting object,

```math
A=\frac{1}{N^{kf}}
 \underbrace{b^f D^{\mu+1}2^k}_{P}
 \underbrace{\left(N^f X^{f(k+1)}\right)^l}_{R^l}.
```

The number $`N^{kf}`$ comes from the lower bound for the number of moves. It was never the size of the list of classes.

We finish with the size assumptions from the same datum. They give $`b\ge1000,\ n\ge1,\ k\le f,\ k\ge512000n^9,\ N\le b^{60n}`$ and $`X^{1000}\le b`$.

* Since $`2^k\le b^f`$ and $`\mu+1=2n+3`$, we have $`P\le b^{f(2+n^3(2n+3))}`$. For $`n\ge1`$, $`2+2n^4+3n^3\le7n^4\le8n^9`$. Also $`8n^9\le k/64000`$. Therefore $`P\le b^{kf/64000}=\tau^{1/16000}`$.
* Taking positive thousandth roots gives $`X\le b^{1/1000}`$. Thus $`R\le b^{f(60n+(k+1)/1000)}`$. The inequality $`60n+1/1000\le k/4000`$ follows from $`k/4000\ge128 n^9\ge128n\ge60n+1/1000`$. Adding $`k/1000`$ to each side gives $`60n+(k+1)/1000\le k/800`$. Therefore $`R\le b^{kf/800}=\tau^{1/200}`$.

Apply the averaging rule to this $`A`$.

```math
\boxed{\sum_c F(c)\le \frac{a}{N^{kf}}\tau^{1/16000+l/200}
 \le\frac{a}{N^{kf}}\tau^{l+1}.}
```

The second inequality follows because $`1/16000\le1,\ l/200\le l`$ and $`\tau>1`$. This gives the average used in the pair count. The earlier results named above remain essential.

## Return to both errors

In [the pair count](school-pair-count.md) each label and lattice permitted at most $`\tau^{1/16}`$ pairs. There are $`|H|`$ labels. Put $`n_p=|H|a/N^{kf}`$ and $`\delta=1/16+1/16000=1001/16000`$. We now obtain a sum of pair weights at deficiency $`l`$ of at most

```math
n_p\tau^{\delta+l/200}.
```

The first proof divided each such sum by $`n_p\tau^{l+2}`$ and multiplied by at most $`I/\tau^{10}`$, where $`I=|H|u`$. Here $`u`$ counts source directions. Keep the exponents as they stand. The result is at most

```math
I\tau^{-12+\delta}\left(\tau^{-199/200}\right)^l.
```

The ratio $`z=\tau^{-199/200}`$ is at most $`1/2`$ since $`\tau\ge4`$ and $`199/200\ge1/2`$. For any nonnegative integer $`j`$, multiply $`1+z+\dots+z^j`$ by $`1-z`$. All the middle terms cancel, leaving $`1-z^{j+1}\le1`$. Divide by $`1-z\ge1/2`$ to get an upper bound of 2. Missing deficiencies contribute zero. This removes the earlier factor $`k+1`$ from the **cut** sum of squares $`C`$.

```math
C\le 2I\tau^{-12+\delta}.
```

The squared correction $`Q`$ for restoring the omitted tail still satisfies $`Q\le I/(4\tau^{12})`$. The old full bound used $`\lambda=\tau^{-10}(\sqrt{k+1}+1/(2\tau))^2`$. By the triangle inequality add the two lengths before squaring. Because $`\tau^\delta\ge1`$,

```math
U\le(\sqrt C+\sqrt Q)^2
 \le I\tau^{-12+\delta}(\sqrt 2+1/2)^2
 <4I\tau^{-12+\delta}.
```

The last strict inequality follows from $`2<(3/2)^2`$. The weighted filter cannot increase the total, and its special reading repeats $`|H|`$ times. By [the filter proof](school-weighted.md) its squared size is at most $`4u\tau^{-12+\delta}`$. These are conditional refinements for the restricted region. They say nothing new about the location of zeros on their own.
