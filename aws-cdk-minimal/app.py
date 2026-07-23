#!/usr/bin/env python3

from infrastructure.stack_registry import stack_registry


# Accessing the property creates and registers the stack on first use.
_ = stack_registry.parameter_stack
stack_registry.app.synth()
