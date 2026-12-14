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
# Adapted from hamlib_hamiltonians.py for dynamic circuits.
"""Test dynamic circuits against an abstract backend"""
import pytest


# Use 4 qubits to check the feedback by hand and 32 to assess scaling.
@pytest.mark.benchmark(group="Transpile - Abstract")
@pytest.mark.parametrize("num_qubits", [4, 32])
class WorkoutAbstractDynamicCircuits:
    @pytest.mark.skip(reason="Not implemented")
    def test_dynamic_qft_linear(self, benchmark, num_qubits):
        """Transpile a semiclassical QFT on a linear topology"""
        pass

    @pytest.mark.skip(reason="Not implemented")
    def test_dynamic_ghz_linear(self, benchmark, num_qubits):
        """Transpile dynamic GHZ state preparation on a linear topology"""
        pass
