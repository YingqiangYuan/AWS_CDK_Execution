from aws_cdk import App
from aws_cdk.assertions import Template

from infrastructure.stacks.parameter_stack import ParameterStack


def test_parameter_stack_synthesizes_expected_resource():
    app = App()
    stack = ParameterStack(
        app,
        "TestParameterStack",
        parameter_prefix="minimal-cdk",
    )

    template = Template.from_stack(stack)
    template.resource_count_is("AWS::SSM::Parameter", 1)
    template.has_resource_properties(
        "AWS::SSM::Parameter",
        {
            "Name": "/minimal-cdk/hello",
            "Type": "String",
            "Value": "world",
        },
    )
