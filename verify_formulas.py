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

report = {'status': 'passed', 'seed': 20261202, 'checks': counts,
          'total_checks': sum(counts.values()),
          'maximum_relative_error': max_error,
          'endpoint_convention': 'Arg(-1)=pi; Arg in (-pi, pi]'}
Path(__file__).with_name('verification_results.json').write_text(
    json.dumps(report, indent=2)+'\n', encoding='utf-8')
print(json.dumps(report, indent=2))
