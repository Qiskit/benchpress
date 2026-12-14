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

from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

from benchpress.utilities.io import input_circuit_properties, output_circuit_properties
from benchpress.qiskit_gym.circuits import dynamic_qft, dynamic_ghz
from benchpress.workouts.validation import benchpress_test_validation
from benchpress.config import Configuration
from benchpress.utilities.backends import FlexibleBackend
from benchpress.utilities.validation import circuit_validator

from benchpress.workouts.abstract_transpile.dynamic_circuits import (
    WorkoutAbstractDynamicCircuits,
)

OPTIMIZATION_LEVEL = Configuration.options["qiskit"]["optimization_level"]


def _benchmark_transpilation(circuit, benchmark):
    input_circuit_properties(circuit, benchmark)
    backend = FlexibleBackend(circuit.num_qubits, "linear", control_flow=True)
    pm = generate_preset_pass_manager(
        optimization_level=OPTIMIZATION_LEVEL, backend=backend
    )

    @benchmark
    def result():
        trans_qc = pm.run(circuit)
        return trans_qc

    output_circuit_properties(result, backend.two_q_gate_type, benchmark)
    assert circuit_validator(result, backend)
    ops = result.count_ops()
    assert ops["measure"] == circuit.num_clbits
    assert "if_else" in ops


@benchpress_test_validation
class TestWorkoutAbstractDynamicCircuits(WorkoutAbstractDynamicCircuits):
    def test_dynamic_qft_linear(self, benchmark, num_qubits):
        circuit = dynamic_qft(num_qubits)
        _benchmark_transpilation(circuit, benchmark)

    def test_dynamic_ghz_linear(self, benchmark, num_qubits):
        circuit = dynamic_ghz(num_qubits)
        _benchmark_transpilation(circuit, benchmark)
