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
from benchpress.workouts.validation import benchpress_test_validation


from benchpress.workouts.abstract_transpile.dynamic_circuits import (
    WorkoutAbstractDynamicCircuits,
)


@benchpress_test_validation
class TestWorkoutAbstractDynamicCircuits(WorkoutAbstractDynamicCircuits):
    pass
