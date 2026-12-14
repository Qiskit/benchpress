# This code is part of Qiskit.
#
# (C) Copyright IBM 2024.
#
# This code is licensed under the Apache License, Version 2.0. You may
# obtain a copy of this license in the LICENSE.txt file in the root directory
# of this source tree or at http://www.apache.org/licenses/LICENSE-2.0.
#
# Any modifications or derivative works of this code must retain this
# copyright notice, and modified files need to carry a notice indicating
# that they have been altered from the originals.
#
# Adapted from test_hamiltonians.py for dynamic circuits.
"""Test dynamic circuits against an abstract backend"""

from pytket.circuit import OpType

from benchpress.tket_gym.utils.tket_backend_utils import TketFlexibleBackend
from benchpress.utilities.io import input_circuit_properties, output_circuit_properties
from benchpress.tket_gym.circuits import dynamic_qft, dynamic_ghz
from benchpress.workouts.validation import benchpress_test_validation
from benchpress.config import Configuration
from benchpress.tket_gym.utils.validation import tket_circuit_validation

from benchpress.workouts.abstract_transpile.dynamic_circuits import (
    WorkoutAbstractDynamicCircuits,
)

OPTIMIZATION_LEVEL = Configuration.options["tket"]["optimization_level"]


def _benchmark_transpilation(circuit, benchmark):
    input_circuit_properties(circuit, benchmark)
    backend = TketFlexibleBackend(circuit.n_qubits, "linear", control_flow=True)
    pm = backend.default_compilation_pass(optimisation_level=OPTIMIZATION_LEVEL)

    @benchmark
    def result():
        # Need to make a copy as the compilation is done in-place
        new_circ = circuit.copy()
        pm.apply(new_circ)
        return new_circ

    output_circuit_properties(result, backend.two_q_gate_type, benchmark)
    assert tket_circuit_validation(result, backend)
    assert result.n_gates_of_type(OpType.Measure) == circuit.n_bits
    assert result.n_gates_of_type(OpType.Conditional) > 0


@benchpress_test_validation
class TestWorkoutAbstractDynamicCircuits(WorkoutAbstractDynamicCircuits):
    def test_dynamic_qft_linear(self, benchmark, num_qubits):
        circuit = dynamic_qft(num_qubits)
        _benchmark_transpilation(circuit, benchmark)

    def test_dynamic_ghz_linear(self, benchmark, num_qubits):
        circuit = dynamic_ghz(num_qubits)
        _benchmark_transpilation(circuit, benchmark)
