from aws_cdk import Stack
from aws_cdk import aws_ssm as ssm
from constructs import Construct


class ParameterStack(Stack):
    """A stack containing one SSM StringParameter."""

    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        parameter_prefix: str,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        self.hello_parameter = ssm.StringParameter(
            self,
            "HelloParameter",
            parameter_name=f"/{parameter_prefix}/hello",
            string_value="world",
        )
