from my_custom_resource import MyCustomResource


# A Stack that sets up MyCustomResource and shows how to get an
# attribute from it.

class MyStack(Stack):
    def __init__(self, scope: App, id: str, **kwargs) -> None:
        super().__init__(scope, id, **kwargs)

        resource = MyCustomResource(
            self, "DemoResource",
            message="CustomResource says hello",
        )

        # Publish the custom resource output
        CfnOutput(
            self, "ResponseMessage",
            description="The message that came back from the Custom Resource",
            value=resource.response,
        )


app = App()
MyStack(app, "CustomResourceDemoStack")
app.synth()
