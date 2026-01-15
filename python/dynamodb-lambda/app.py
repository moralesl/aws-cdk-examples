#!/usr/bin/env python3

from dynamodb_lambda.dynamodb_lambda_stack import DynamodbLambdaStack


app = App()
DynamodbLambdaStack(app, "dynamodb-lambda")

app.synth()
