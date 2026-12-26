import Mathlib.Data.List.Count

noncomputable def layCount (xs : List ℕ) (b : ℕ) : ℕ :=
  xs.countP (fun x => @decide (∃ e : ℕ, 0 < e ∧ x = b ^ e) (Classical.propDecidable _))

noncomputable def layStep (xs : List ℕ) (b : ℕ) : List ℕ × ℕ :=
  let c := layCount xs b
  if c = 0 then (xs ++ [layCount xs 1], 2)
  else (xs ++ [c], b + 1)

noncomputable def layState : ℕ → List ℕ × ℕ
  | 0 => ([1], 1)
  | n + 1 =>
      let s := layState n
      layStep s.1 s.2

def wishpool_target_prop : Prop :=
  ∀ k : ℕ, 0 < k → ∃ n : ℕ, k ∈ (layState n).1
