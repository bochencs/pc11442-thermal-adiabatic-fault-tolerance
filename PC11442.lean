import Mathlib.Algebra.Star.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Thermal generator and projector transport, a clock estimate,
and fault counting for a disjoint recursive simulation. -/
namespace ThermalTransport
section Operators
variable {R : Type*} [Ring R] [StarRing R]

/-- Intertwiners for a Gibbs square root imply the KMS identity for a Lindblad
summand, with the coherent compensator included in K. -/
theorem kms (s L K X : R) (hL : L * s = s * star L) (hK : K * s = s * star K) :
    L * (s * X * s) * star L + K * (s * X * s) + (s * X * s) * star K =
      s * (star L * X * L + star K * X + X * K) * s := by
  simp only [mul_add, add_mul, mul_assoc]
  rw [← hL, ← hK]
  simp only [← mul_assoc]
  rw [hL, hK]

theorem gibbs_fixed (s L K : R) (hL : L * s = s * star L) (hK : K * s = s * star K)
    (hu : star L * L + star K + K = 0) :
    L * (s * s) * star L + K * (s * s) + s * s * star K = 0 := by
  simpa only [one_mul, mul_one, hu, mul_zero, zero_mul] using kms s L K 1 hL hK

/-- Horizontal frame supported on a source projection E. -/
theorem transport (V D E : R) (hv : star V * V = E)
    (hD : D * E = D) (hd : star V * D = 0) :
    (D * star V - V * star D) * V = D := by
  have h : star D * V = 0 := by simpa using congrArg star hd
  rw [sub_mul, mul_assoc, mul_assoc, hv, h, hD, mul_zero, sub_zero]

theorem projector_flow (V D E : R) (hv : star V * V = E)
    (hV : V * E = V) (hD : D * E = D) (hd : star V * D = 0) :
    (D * star V - V * star D) * (V * star V) -
      (V * star V) * (D * star V - V * star D) = D * star V + V * star D := by
  have k : V * star V * (D * star V - V * star D) = -(V * star D) := by
    rw [mul_sub, ← mul_assoc, ← mul_assoc (V * star V), mul_assoc V (star V) D,
        mul_assoc V (star V) V, hd, hv, hV, mul_zero, zero_mul, zero_sub]
  rw [k, ← mul_assoc, transport V D E hv hD hd, sub_neg_eq_add]
end Operators

/-- Scalar balance for the logistic filter at opposite frequencies. -/
theorem logistic_balance (r : ℝ) (h : 0 < r) :
    2 / (1 + r⁻¹) = r * (2 / (1 + r)) := by
  field_simp
  ring

open Finset
/-- Energy controls every partial sum of differences on the clock path. -/
theorem clock (x : ℕ → ℝ) (m k : ℕ) (hk : k ≤ m) :
    (x k - x 0)^2 ≤ (m : ℝ) * ∑ j ∈ range m, (x (j+1) - x j)^2 := by
  have h := sum_mul_sq_le_sq_mul_sq (range k) (fun _ => (1:ℝ)) (fun j => x (j+1) - x j)
  simp only [one_mul, one_pow, sum_const, card_range, nsmul_eq_mul, mul_one,
    sum_range_sub] at h
  refine h.trans ?_
  gcongr with j _

theorem bad_mass {M : ℕ} (q : ℝ) (h : 0 ≤ q) (hq : q ≤ 1) :
    (∑ S : Finset (Fin M), if 2 ≤ S.card then
       q^S.card * (1+q)^(M-S.card) else 0) ≤ 4^M * q^2 := by
  have term (S : Finset (Fin M)) :
      (if 2 ≤ S.card then q^S.card * (1+q)^(M-S.card) else 0) ≤ q^2 * 2^M := by
    split
    · next hs =>
        apply mul_le_mul (pow_le_pow_of_le_one h hq hs) _ (by positivity) (by positivity)
        exact (pow_le_pow_left₀ (by positivity) (show 1 + q ≤ 2 by linarith) _).trans
          (pow_le_pow_right₀ (by norm_num) (Nat.sub_le _ _))
    · positivity
  refine (sum_le_sum (s := univ) (fun S _ => term S)).trans ?_
  simp only [sum_const, card_univ, Fintype.card_finset, Fintype.card_fin, nsmul_eq_mul,
    Nat.cast_pow, Nat.cast_ofNat]
  rw [show (4:ℝ) = 2 * 2 by norm_num, mul_pow]
  exact le_of_eq (by ring)

theorem suppression (q : ℕ → ℝ) (C : ℝ) (hc : 0 ≤ C) (hn : ∀ k, 0 ≤ q k)
    (init : C * q 0 ≤ 1 / 2) (step : ∀ k, q (k+1) ≤ C * q k ^ 2) (k : ℕ) :
    C * q k ≤ (1 / 2 : ℝ) ^ (2 ^ k) := by
  induction k with
  | zero => simpa using init
  | succ k ih =>
    calc
      _ ≤ C * (C * q k ^ 2) := mul_le_mul_of_nonneg_left (step k) hc
      _ = (C * q k) ^ 2 := by ring
      _ ≤ ((1/2:ℝ) ^ (2^k)) ^ 2 := pow_le_pow_left₀ (mul_nonneg hc (hn k)) ih _
      _ = _ := by rw [← pow_mul, pow_succ]


/-- The diagonal entries of the Gibbs square root give the two scalar
intertwiners. The second identity uses the coherent correction to the drift. -/
theorem balance_entries (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    (1 - (b-a)/(b+a)) * b = a * (1 - (a-b)/(a+b)) ∧
    (((b-a)/(b+a) - 1)/2) * b = a * (((a-b)/(a+b) - 1)/2) := by
  have hp : 0 < b+a := add_pos hb ha
  rw [add_comm a b]
  constructor <;> field_simp <;> ring

/-- Storage in a field. The two inputs are conservation of energy and
nonnegativity of the joint relative entropy to the hot-qubit product state. -/
theorem storage (Δ p e g T h : ℝ) (hΔ : 0 < Δ) (ht : 0 < T)
    (energy : Δ * p + e ≤ 2 * g) (entropy : 0 ≤ h + e / T) :
    p ≤ (2 * g + T * h) / Δ := by
  have h1 : -h * T ≤ e := (le_div_iff₀ ht).mp (by linarith)
  apply (le_div_iff₀ hΔ).mpr
  linarith

/-- A waiting qubit split into orthogonal branches of amplitudes a and b.
Projecting onto the normalized good branch costs squared distance at most
twice the bad probability. -/
theorem release (a b : ℝ) (ha : 0 ≤ a) (h : a^2 + b^2 = 1) :
    (1-a)^2 + b^2 ≤ 2*b^2 := by
  have hu : a ≤ 1 := by nlinarith [sq_nonneg b]
  nlinarith [mul_nonneg ha (sub_nonneg.mpr hu)]

#print axioms balance_entries
#print axioms storage
#print axioms release
#print axioms kms
#print axioms gibbs_fixed
#print axioms transport
#print axioms projector_flow
#print axioms logistic_balance
#print axioms clock
#print axioms bad_mass
#print axioms suppression
end ThermalTransport
