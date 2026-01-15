#!/usr/bin/env python3

from stepfunctions.stepfunctions_stack import JobPollerStack

app = App()
JobPollerStack(app, "aws-stepfunctions-integ")
app.synth()
