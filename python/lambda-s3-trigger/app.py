#!/usr/bin/env python3

from s3trigger.s3trigger_stack import S3TriggerStack

app = App()
S3TriggerStack(app, "s3trigger")

app.synth()
