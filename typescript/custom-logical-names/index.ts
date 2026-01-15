#!/usr/bin/env node
import { Construct } from 'constructs';
import {
  aws_s3 as s3,
  aws_sns as sns
} from 'aws-cdk-lib';

import { BaseStack } from './base-stack';
import { App, Construct, StackProps } from '@aws-cdk/core';

class MyStack extends BaseStack {
  constructor(scope: Construct, id: string, props?: StackProps) {
    super(scope, id, props);

    new sns.Topic(this, 'MyTopic');
    new s3.Bucket(this, 'MyBucket');
  }
}

const app = new App();
new MyStack(app, 'MyStack');
app.synth();