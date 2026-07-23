# Minimal AWS CDK Python Project

This project condenses the uploaded AWS CDK tutorial into one small, runnable example. It deploys one AWS Systems Manager Parameter Store value:

- Name: `/minimal-cdk/hello`
- Value: `world`

The resource is intentionally simple. The main lesson is how to structure a CDK project so the CLI entry point stays thin, infrastructure code remains importable, stacks can be created lazily, and generated CloudFormation can be tested without deploying to AWS.

## Project structure

```text
aws-cdk-minimal/
├── app.py                         # Thin CDK CLI entry point
├── cdk.json                       # Tells CDK how to run the app
├── requirements.txt               # Runtime dependency
├── requirements-dev.txt           # Test dependency
├── infrastructure/
│   ├── stack_registry.py          # One App and lazy stack registration
│   └── stacks/
│       └── parameter_stack.py     # SSM resource definition
└── tests/
    └── test_parameter_stack.py    # Synthesized-template test
```

## Concepts covered

- **Infrastructure as code:** Python constructs synthesize into a CloudFormation template.
- **App vs. Stack:** the `App` contains stacks; each `Stack` is an independent CloudFormation deployment unit.
- **Thin entry point:** `app.py` only selects the stack and calls `synth()`.
- **Importable source:** reusable infrastructure code lives in the `infrastructure` package instead of `app.py`.
- **Lazy registration:** `@cached_property` creates a stack only when it is requested and then returns the same instance.
- **Construct tree:** `StringParameter` is scoped to `ParameterStack`, which is scoped to the shared `App`.
- **Synthesis testing:** the test checks the generated template locally; it does not create AWS resources.
- **CDK lifecycle:** `synth`, `diff`, `deploy`, and `destroy` correspond to previewing, comparing, applying, and cleaning up infrastructure.

## Prerequisites

- Python 3.10 or newer
- Node.js and npm
- An AWS account and configured AWS CLI credentials for deployment

Install the CDK CLI once:

```bash
npm install --global aws-cdk
```

## Set up

From this folder:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate with:

```powershell
.venv\Scripts\Activate.ps1
```

Then install dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

## Test and synthesize locally

These commands require no deployment:

```bash
pytest
cdk synth
```

`pytest` verifies that the generated CloudFormation template contains one SSM parameter with the expected name and value. `cdk synth` writes the complete template and metadata under `cdk.out/`.

## Deploy to AWS

Confirm the active identity and region first:

```bash
aws sts get-caller-identity
aws configure get region
```

Bootstrap each AWS account/region once:

```bash
cdk bootstrap aws://ACCOUNT_ID/REGION
```

Then preview and deploy:

```bash
cdk diff
cdk deploy
```

Verify the value:

```bash
aws ssm get-parameter --name /minimal-cdk/hello
```

Clean up when finished:

```bash
cdk destroy
```

## How execution flows

1. The CDK CLI reads `cdk.json` and runs `python app.py`.
2. `app.py` requests `stack_registry.parameter_stack`.
3. `@cached_property` constructs `ParameterStack` on first access.
4. `ParameterStack` adds the SSM parameter to the construct tree.
5. `app.synth()` converts that tree into CloudFormation.
6. `cdk deploy` asks CloudFormation to create or update the resource.

## Important limitation

A synthesis test proves that CDK can generate the expected template. It does not prove that deployment permissions, AWS quotas, or runtime behavior are correct. Those require deployment or integration testing in an AWS environment.
