# Lean4Human publication

**Status: preparing**

The portal freezes the statement below and registers the exact [Lean target](../../targets/proposition/Target.lean). The [Mathesis worksheet](../../PROPOSITION.md) describes source review and admission.

## Title

    Does every positive integer occur in Damon Lay’s inventory of powers

## Original statement

    Does every positive integer $k$ occur at some index $n\ge0$ in Damon Lay’s sequence that counts powers of successive bases and restarts without writing a zero?

## Source or original work

    Damon Lay raised the question in his original entry. Michael S. Branicky contributed a program and extended the table.

## Definitions and assumptions

    Begin with $a(0)=1$ and base $b=1$. For the entire list $x_0,\ldots,x_n$ already written, count the indices $i$ such that $x_i=b^e$ for some integer $e\ge1$. Each position counts once, including each occurrence of $1$ when $b=1$. If the count is positive, append it and move to $b+1$. If it is zero, append nothing and restart at base $1$ with the list unchanged. Each new entry is available at the very next count.
