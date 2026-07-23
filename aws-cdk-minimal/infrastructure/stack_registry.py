from dataclasses import dataclass
from functools import cached_property

from aws_cdk import App


@dataclass
class StackRegistry:
    """Lazily attaches every requested stack to one CDK application."""

    app: App

    @cached_property
    def parameter_stack(self):
        # A local import avoids loading the stack module until it is needed.
        from infrastructure.stacks.parameter_stack import ParameterStack

        return ParameterStack(
            self.app,
            "MinimalParameterStack",
            parameter_prefix="minimal-cdk",
        )


stack_registry = StackRegistry(app=App())
