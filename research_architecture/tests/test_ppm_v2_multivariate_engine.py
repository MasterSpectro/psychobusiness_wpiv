"""Expose the predictive-mathematics multivariate suite to repository CI discovery."""

# The repository contract workflow discovers tests under research_architecture/tests.
# Importing the suite here makes the complete PPM V2 multivariate tests, including
# independent multi-group solver references, part of that existing CI gate.
from research_architecture.predictive_mathematics.tests.test_multivariate_engine import (  # noqa: F401
    MultivariateEngineTests,
)
from research_architecture.predictive_mathematics.tests.test_selection_stability import (  # noqa: F401
    SelectionStabilityTests,
)
