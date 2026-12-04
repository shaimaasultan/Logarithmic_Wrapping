"""Reproducible standard-library checks for the accompanying manuscript.

Run: python verify_formulas.py
Exact cut values use Arg(-1)=pi. Transcendental thresholds are indexed
symbolically with fractions; floating-point trigonometry is not used to
decide which boundary value to select.
"""
import cmath
import json
import math
import random
from fractions import Fraction
from pathlib import Path

TAU = 2 * math.pi
rng = random.Random(20261202)
counts = {}
max_error = 0.0

def check_close(actual, expected, label, tol=2e-11):
    global max_error
    error = abs(actual-expected) / max(abs(expected), 1e-300)
    assert error < tol, (label, actual, expected, error)
    max_error = max(max_error, error)
    counts[label] = counts.get(label, 0) + 1

def f_log(t):
    n = math.floor((t+math.pi)/TAU)
    return math.exp(TAU*n-t)

def direct(t):
    z = complex(math.cos(-t), math.sin(-t))
    return cmath.exp(-1j*cmath.log(z))

for _ in range(5000):
    t = rng.uniform(-200, 200)
    theta = math.atan2(math.sin(-t), math.cos(-t))
    if math.pi-abs(theta) < 1e-7:
        continue
    v = f_log(t)
    check_close(v, direct(t), 'direct_complex_evaluation')
    assert math.exp(-math.pi) < v <= math.exp(math.pi)
    m = rng.randint(-20, 20)
    check_close(f_log(t+TAU*m), v, 'multiplicative_periodicity')
    n = math.floor((t+math.pi)/TAU)
    check_close(v*math.exp(-TAU*n), math.exp(-t), 'reciprocal_recovery')

for _ in range(1000):
    a = rng.uniform(-40, 40)  # a=ln(k), including k<1
    m = rng.randint(-20, 20)
    even = math.exp(TAU*math.floor((a+math.pi)/TAU)-a)
    odd = math.exp((2*math.floor(a/TAU)+1)*math.pi-a)
    check_close(f_log(a+2*m*math.pi), even, 'even_coefficient_formula')
    check_close(f_log(a+(2*m+1)*math.pi), odd, 'odd_coefficient_formula')

q_complex = cmath.exp(1j*cmath.log(complex(-1.0, 0.0)))
check_close(q_complex, math.exp(-math.pi), 'selected_q_value')
q = q_complex.real
logq = math.log(q)
for _ in range(1000):
    t = rng.uniform(-100, 100)
    n = math.floor((1-t/logq)/2)
    value = q**(-2*n)/math.exp(t)
    check_close(value, direct(t), 'q_general_formula')
    check_close(value*q**(2*n), math.exp(-t), 'q_reciprocal_recovery')
    m = rng.randint(-10, 10)
    check_close(f_log(t+2*m*logq), value, 'q_periodicity')
    a = rng.uniform(-40, 40)
    even_index = math.floor((1-a/logq)/2)
    odd_index = math.floor(-a/(2*logq))
    check_close(q**(-2*even_index)/math.exp(a), direct(a-2*m*logq),
                'q_even_coefficient_formula')
    check_close(q**(-(2*odd_index+1))/math.exp(a),
                direct(a-(2*m+1)*logq), 'q_odd_coefficient_formula')

for j in range(-100, 101):
    # t/pi=2j+1 exactly; N=floor((t/pi+1)/2)=j+1.
    r = Fraction(2*j+1)
    n = math.floor((r+1)/2)
    assert n == j+1 and 2*n-r == 1
    counts['exact_threshold_indices'] = counts.get('exact_threshold_indices', 0)+1
    if abs(j) <= 10:
        t = (2*j+1)*math.pi
        eps = 1e-7
        check_close(f_log(t-eps), math.exp(-math.pi+eps), 'left_threshold_limit')
        check_close(f_log(t+eps), math.exp(math.pi-eps), 'right_threshold_limit')
check_close(cmath.exp(-1j*cmath.log(complex(-1.0, 0.0))),
            math.exp(math.pi), 'selected_negative_axis_value')

examples = [
    (-math.log(5), 5.0), (-math.log(7), 7.0), (-math.log(11), 11.0),
    (math.log(24), math.exp(TAU)/24),
    (math.log(24)+TAU, math.exp(TAU)/24),
    (4*math.pi, 1.0),
    (math.log(24)+11*math.pi, math.exp(math.pi)/24),
]
for t, expected in examples:
    check_close(f_log(t), expected, 'manuscript_examples')

base = complex(1, 1)/math.sqrt(2)
logbase = cmath.log(base)
check_close(cmath.exp((-4j/math.pi)*logbase), math.e, 'sqrt2_base_e')
check_close(cmath.exp(4j*logbase), q, 'sqrt2_base_q')
check_close(cmath.exp((4j/(3*math.pi))*logbase), math.exp(-1/3),
            'sqrt2_exponent_sign_example')
for _ in range(1000):
    r = rng.uniform(-100, 100)
    check_close(cmath.exp((-4j*r/math.pi)*logbase), math.exp(r),
                'sqrt2_real_exponential')
    t = rng.uniform(-100, 100)
    n = math.floor((t+math.pi)/TAU)
    value = cmath.exp(-8j*n*logbase)/math.exp(t)
    check_close(value, direct(t), 'sqrt2_wrapping')
    check_close(value*cmath.exp(8j*n*logbase), math.exp(-t),
                'sqrt2_reciprocal_recovery')
for n in range(1, 41):
    eta = cmath.exp((4/n)*logbase)
    omega = cmath.exp((8/n)*logbase)
    check_close(eta**n, -1, 'modular_initial_root')
    check_close(omega**n, 1, 'modular_unity_cycle')
    for k in range(n):
        root = cmath.exp((4*(2*k+1)/n)*logbase)
        check_close(root**n, -1, 'modular_roots_of_minus_one')
        check_close(root, eta*omega**k, 'modular_root_spacing')
        next_root = cmath.exp((4*(2*((k+1)%n)+1)/n)*logbase)
        check_close(root*omega, next_root, 'modular_cycle_step')

second_base = complex(-1, 1)/math.sqrt(2)
log_second_base = cmath.log(second_base)
check_close(cmath.exp((-4j/(3*math.pi))*log_second_base), math.e,
            'second_base_e')
check_close(cmath.exp((4j/(3*math.pi))*log_second_base), math.exp(-1),
            'second_base_positive_exponent')
check_close(cmath.exp((4j/3)*log_second_base), q, 'second_base_q')
for _ in range(1000):
    u = rng.uniform(-100, 100)
    check_close(cmath.exp((-4j*u/(3*math.pi))*log_second_base), math.exp(u),
                'second_base_real_exponential')
    t = rng.uniform(-100, 100)
    n = math.floor((t+math.pi)/TAU)
    value = cmath.exp((-8j*n/3)*log_second_base)/math.exp(t)
    check_close(value, direct(t), 'second_base_wrapping')
    check_close(value*cmath.exp((8j*n/3)*log_second_base), math.exp(-t),
                'second_base_reciprocal_recovery')
for n in range(1, 13):
    for k in range(n):
        theta = (2*k+1)*math.pi/n
        z = cmath.exp(1j*theta)
        z_from_b = cmath.exp((4*(2*k+1)/(3*n))*log_second_base)
        check_close(z_from_b, z, 'second_base_roots')
        for r in range(1, 9):
            for j in range(r):
                phase = (2*k+1+2*n*j)*math.pi/(n*r)
                w = cmath.exp(1j*phase)
                wa = cmath.exp((4*(2*k+1+2*n*j)/(n*r))*logbase)
                wb = cmath.exp((4*(2*k+1+2*n*j)/(3*n*r))*log_second_base)
                check_close(wa, w, 'successive_roots_first_base')
                check_close(wb, w, 'successive_roots_second_base')
                check_close(wb**r, z, 'successive_root_power_r')
                check_close(wb**(n*r), -1, 'successive_root_power_nr')
            # Select the branch symbolically at theta=pi rather than
            # deriving its sign from floating-point sin(pi).
            h = 0 if 2*k+1 <= n else 1
            wrapped = theta-TAU*h
            principal = cmath.exp(1j*wrapped/r)
            wb = cmath.exp((4*(2*k+1-2*n*h)/(3*n*r))*log_second_base)
            check_close(wb, principal, 'principal_successive_second_base')
            j = (-h)%r
            indexed = cmath.exp(1j*(2*k+1+2*n*j)*math.pi/(n*r))
            check_close(indexed, principal, 'principal_successive_index')
            if 2*k+1 != n:
                check_close(wb, cmath.exp(cmath.log(z)/r),
                            'principal_successive_direct_complex')

third_base = complex(-1, -1)/math.sqrt(2)
log_third_base = cmath.log(third_base)
raw_base = complex(-1, -1)
log_raw_base = cmath.log(raw_base)
check_close(third_base, base**5, 'third_base_algebraic_a5')
check_close(log_third_base, -3*logbase, 'third_base_principal_log')
check_close(log_raw_base, math.log(2)/2-3j*math.pi/4, 'raw_intermediate_log')
check_close(cmath.exp((-4j/3)*log_third_base), q, 'third_base_q')
for _ in range(1000):
    u = rng.uniform(-100, 100)
    check_close(cmath.exp((4j*u/(3*math.pi))*log_third_base), math.exp(u),
                'third_base_real_exponential')
    check_close(cmath.exp((u/log_raw_base)*log_raw_base), math.exp(u),
                'raw_intermediate_real_exponential')
    t = rng.uniform(-100, 100)
    n = math.floor((t+math.pi)/TAU)
    value = cmath.exp((8j*n/3)*log_third_base)/math.exp(t)
    check_close(value, direct(t), 'third_base_wrapping')
    check_close(value*cmath.exp((-8j*n/3)*log_third_base), math.exp(-t),
                'third_base_reciprocal_recovery')
    raw_value = cmath.exp((TAU*n/log_raw_base)*log_raw_base)/math.exp(t)
    check_close(raw_value, value, 'raw_intermediate_wrapping')
for n in range(1, 13):
    for k in range(n):
        theta = (2*k+1)*math.pi/n
        z = cmath.exp(1j*theta)
        check_close(cmath.exp((-4*(2*k+1)/(3*n))*log_third_base), z,
                    'third_base_roots')
        check_close(cmath.exp((1j*theta/log_raw_base)*log_raw_base), z,
                    'raw_intermediate_roots')
        h = 0 if 2*k+1 <= n else 1
        for r in range(1, 9):
            for j in range(r):
                w = cmath.exp((-4*(2*k+1+2*n*j)/(3*n*r))*log_third_base)
                check_close(w**r, z, 'third_base_successive_root_power')
                check_close(w**(n*r), -1, 'third_base_successive_root_nr')
            principal = cmath.exp(1j*(theta-TAU*h)/r)
            w = cmath.exp((-4*(2*k+1-2*n*h)/(3*n*r))*log_third_base)
            check_close(w, principal, 'third_base_principal_successive_root')

for degree in (1, 2, 3, 6, 12):
    for numerator in range(-501, 502):
        z = cmath.exp(1j*numerator*math.pi/degree)
        expected = -1 if numerator%2 else 1
        check_close(z**degree, expected, 'integer_numerator_parity')
for numerator in range(-501, 502, 2):
    z = cmath.exp(1j*numerator*math.pi/6)
    reduced = cmath.exp(1j*(numerator%12)*math.pi/6)
    check_close(z, reduced, 'sixth_roots_modulo_twelve')
for prime in range(2, 1000):
    if all(prime%divisor for divisor in range(2, math.isqrt(prime)+1)):
        z = cmath.exp(1j*prime*math.pi/6)
        check_close(z**6, 1 if prime==2 else -1, 'prime_numerator_case')

for index in range(-1000, 1001):
    remainder = (2*index+1)%12
    indexed_remainder = 2*(index%6)+1
    assert remainder == indexed_remainder
    counts['exact_modular_index_identity'] = counts.get('exact_modular_index_identity', 0)+1
    original = cmath.exp(1j*(2*index+1)*math.pi/6)
    numerator_form = cmath.exp(1j*remainder*math.pi/6)
    index_form = cmath.exp(1j*indexed_remainder*math.pi/6)
    shifted = cmath.exp(1j*(2*(index+6)+1)*math.pi/6)
    check_close(original, numerator_form, 'sixth_root_modular_numerator_form')
    check_close(original, index_form, 'sixth_root_modular_index_form')
    check_close(shifted, original, 'sixth_root_index_period_six')
check_close(cmath.exp(13j*math.pi/6), complex(math.sqrt(3)/2, 0.5),
            'sixth_root_index_six_example')

fourth_base = complex(1, -1)/math.sqrt(2)
log_fourth_base = cmath.log(fourth_base)
check_close(cmath.exp((4j/math.pi)*log_fourth_base), math.e,
            'negative_angle_base_e')
for index in range(-1000, 1001):
    residue = index%6
    if residue not in (1, 5):
        continue
    w = cmath.exp(1j*(2*index+1)*math.pi/6)
    if residue == 1:
        expected, exponent, recovery_exponent = 1j, -2, -2j/math.pi
    else:
        expected = complex(math.sqrt(3)/2, -0.5)
        exponent, recovery_exponent = 2/3, 6j/math.pi
    check_close(w, expected, 'index_residue_trigonometric_cases')
    check_close(cmath.exp(exponent*log_fourth_base), expected,
                'index_residue_common_base')
    check_close(cmath.exp(recovery_exponent*cmath.log(w)), math.e,
                'index_residue_recovery_of_e')
for prime in range(5, 1000):
    if all(prime%divisor for divisor in range(2, math.isqrt(prime)+1)):
        assert prime%6 in (1, 5)
        counts['prime_index_residue_classes'] = counts.get('prime_index_residue_classes', 0)+1

common_u = cmath.exp(1j*math.pi/6)
check_close(cmath.exp((-2/3)*log_fourth_base), common_u,
            'common_pi_six_from_d_minus')
check_close(cmath.exp((-2/9)*log_third_base), common_u,
            'common_pi_six_from_c')
check_close(fourth_base**3, third_base, 'normalized_negative_bases_relation')
check_close(common_u**3, 1j, 'common_pi_six_first_residue')
check_close(1/common_u, complex(math.sqrt(3)/2, -0.5),
            'common_pi_six_fifth_residue')
check_close(cmath.exp((-2)*log_fourth_base), common_u**3,
            'common_pi_six_d_minus_first_case')
check_close(cmath.exp((-2/3)*log_third_base), common_u**3,
            'common_pi_six_c_first_case')
check_close(cmath.exp((2/3)*log_fourth_base), 1/common_u,
            'common_pi_six_d_minus_fifth_case')
check_close(cmath.exp((2/9)*log_third_base), 1/common_u,
            'common_pi_six_c_fifth_case')
check_close(cmath.exp((-6j/math.pi)*cmath.log(common_u)), math.e,
            'common_pi_six_recovery_of_e')
check_close(cmath.exp((-2j/math.pi)*cmath.log(common_u**3)), math.e,
            'common_pi_six_cubed_recovery_of_e')
check_close(cmath.exp((6j/math.pi)*cmath.log(1/common_u)), math.e,
            'common_pi_six_inverse_recovery_of_e')
n,r,k,h = 3,2,1,0
check_close(cmath.exp((-4*(2*k+1-2*n*h)/(3*n*r))*log_third_base), 1j,
            'common_pi_six_principal_root_substitution')

for index in range(-1000, 1001):
    w = cmath.exp(1j*(2*index+1)*math.pi/6)
    check_close(w**3, -1j if index%2 else 1j, 'cubic_index_parity')
    inverse_index = cmath.exp(1j*(2*((5-index)%6)+1)*math.pi/6)
    check_close(1/w, inverse_index, 'sixth_root_inversion_index')
for prime in range(2, 1000):
    if all(prime%divisor for divisor in range(2, math.isqrt(prime)+1)):
        w = cmath.exp(1j*(2*prime+1)*math.pi/6)
        check_close(w**3, 1j if prime==2 else -1j, 'prime_index_cubic_parity')
case_a = cmath.exp((-2/3)*log_third_base)
case_b = cmath.exp((2/3)*log_fourth_base)
check_close(case_a**3, -1j, 'selected_first_cube_root_of_minus_i')
check_close(case_b**3, -1j, 'selected_second_cube_root_of_minus_i')
check_close(case_a*case_b, cmath.exp(1j*math.pi/3), 'selected_cases_product')
check_close(case_a, case_b**(-3), 'selected_cases_inverse_cube_relation')
check_close(1/case_b, common_u, 'selected_case_reciprocal_common_point')
check_close(case_a, cmath.exp(2j*math.pi/3)*case_b, 'selected_cases_cube_root_unity_ratio')

signed_exponents = (1, 3, 5, -5, -3, -1)
for index in range(-1000, 1001):
    residue = index%6
    signed = signed_exponents[residue]
    original = cmath.exp(1j*(2*index+1)*math.pi/6)
    check_close(common_u**(2*residue+1), original, 'all_six_classes_forward_exponent')
    check_close(common_u**signed, original, 'all_six_classes_signed_exponent')
    check_close(cmath.exp((-2*signed/3)*log_fourth_base), original,
                'all_six_classes_d_minus')
    check_close(cmath.exp((-2*signed/9)*log_third_base), original,
                'all_six_classes_c')
    next_value = cmath.exp(1j*(2*(index+1)+1)*math.pi/6)
    check_close(common_u**2*original, next_value, 'all_six_classes_step_pi_over_three')

def scaled_log(theta, log_scale):
    wrap_count = math.floor((log_scale-theta+math.pi)/TAU)
    return math.exp(theta-log_scale+TAU*wrap_count), wrap_count

for _ in range(1000):
    theta = rng.uniform(-20*math.pi, 20*math.pi)
    log_scale = rng.uniform(-100, 100)
    value, count = scaled_log(theta, log_scale)
    z = cmath.exp(1j*(theta-log_scale))
    check_close(value, cmath.exp(-1j*cmath.log(z)), 'combined_scaling_direct_complex')
    check_close(value, f_log(log_scale-theta), 'combined_scaling_original_F')
    turns = rng.randint(-10, 10)
    check_close(scaled_log(theta+TAU*turns, log_scale)[0], value,
                'combined_scaling_angle_period')
    check_close(scaled_log(theta, log_scale+TAU*turns)[0], value,
                'combined_scaling_scale_period')

scale_24_values = (0.0703371581,0.2004365575,0.5711748195,
                   1.6276505568,4.6382407704,13.2173809387)
for residue, rounded in enumerate(scale_24_values):
    theta = (2*residue+1)*math.pi/6
    value, count = scaled_log(theta, math.log(24))
    assert count == 0
    check_close(value, math.exp(theta)/24, 'combined_scaling_24_exact')
    assert abs(value-rounded) < 5.1e-11
    counts['combined_scaling_24_rounded_table'] = counts.get('combined_scaling_24_rounded_table',0)+1
    for m in range(-10, 11):
        # Exact multiples of pi, including the angle offset.
        theta_over_pi = Fraction(2*residue+1,6)
        boundary_over_pi = theta_over_pi+2*m+1
        selected_count = math.floor((boundary_over_pi-theta_over_pi+1)/2)
        assert selected_count == m+1
        assert theta_over_pi-boundary_over_pi+2*selected_count == 1
        counts['combined_scaling_exact_threshold_indices'] = counts.get('combined_scaling_exact_threshold_indices',0)+1
        boundary = float(boundary_over_pi)*math.pi
        eps = 1e-7
        check_close(scaled_log(theta,boundary-eps)[0], math.exp(-math.pi+eps),
                    'combined_scaling_left_threshold_limit')
        check_close(scaled_log(theta,boundary+eps)[0], math.exp(math.pi-eps),
                    'combined_scaling_right_threshold_limit')
check_close(scaled_log(0,math.log(24))[0], math.exp(TAU)/24,
            'combined_scaling_unshifted_24')
check_close(scaled_log(-math.pi/6,math.log(24))[0],
            scaled_log(11*math.pi/6,math.log(24))[0],
            'combined_scaling_class_five_angle_representatives')
assert scaled_log(-math.pi/6,math.log(24))[1] == 1

for _ in range(1000):
    n = rng.randint(2, 35)
    coefficient = rng.uniform(-10,10)
    z = cmath.exp(1j*rng.uniform(-math.pi,math.pi))
    ratio = -z
    # Evaluate the source expression independently, before combining signs.
    fixed_direct = (-1)**n*z**n-1+coefficient*sum((-1)**j*z**j for j in range(2,n))
    fixed_closed = ratio**n-1+coefficient*(ratio**2-ratio**n)/(1-ratio)
    varying_direct = (-1)**n*z**n-1+sum(j*(-1)**j*z**j for j in range(2,n))
    varying_closed = ratio**n-1-ratio+(ratio-n*ratio**n+(n-1)*ratio**(n+1))/(1-ratio)**2
    check_close(fixed_closed, fixed_direct, 'fixed_coefficient_geometric_sum',tol=2e-9)
    check_close(varying_closed, varying_direct, 'varying_index_geometric_sum',tol=2e-8)
for n in range(2,51):
    fixed = (-1)**n*(-1)**n-1+7*sum((-1)**j*(-1)**j for j in range(2,n))
    varying = (-1)**n*(-1)**n-1+sum(j*(-1)**j*(-1)**j for j in range(2,n))
    assert fixed == 7*(n-2)
    assert varying == n*(n-1)//2-1
    counts['exact_fixed_coefficient_threshold_sum'] = counts.get('exact_fixed_coefficient_threshold_sum',0)+1
    counts['exact_varying_index_threshold_sum'] = counts.get('exact_varying_index_threshold_sum',0)+1
for residue in range(6):
    theta_over_pi = Fraction(2*residue+1,6)
    for m in range(-3,4):
        log_scale_over_pi = theta_over_pi+2*m+1
        phase_over_pi = theta_over_pi-log_scale_over_pi
        assert phase_over_pi.denominator == 1 and phase_over_pi.numerator%2 == 1
        # At these exact odd angles the phase point is -1, so ratio=1.
        counts['exact_phase_sum_wrap_threshold_coincidence'] = counts.get('exact_phase_sum_wrap_threshold_coincidence',0)+1

report = {'status': 'passed', 'seed': 20261202, 'checks': counts,
          'total_checks': sum(counts.values()),
          'maximum_relative_error': max_error,
          'endpoint_convention': 'Arg(-1)=pi; Arg in (-pi, pi]'}
Path(__file__).with_name('verification_results.json').write_text(
    json.dumps(report, indent=2)+'\n', encoding='utf-8')
print(json.dumps(report, indent=2))
