import asyncio
import random

import aiocoap
import aiocoap.resource as resource


class TempSensor(resource.ObservableResource):
    def __init__(self):
        super().__init__()
        self.temp = 22.5

    def get_link_description(self):
        return dict(
            **super().get_link_description(), rt="telemetry", **{"if": "sensor"}
        )

    async def render_get(self, request):
        self.temp = round(self.temp + random.uniform(-0.5, 0.5), 2)
        payload = f'{{"temp_c": {self.temp}}}'.encode("utf-8")
        return aiocoap.Message(payload=payload, content_format=50)


class FirmwareResource(resource.Resource):
    async def render_put(self, request):
        size = len(request.payload)
        print(f"Received firmware image: {size} bytes")
        return aiocoap.Message(
            code=aiocoap.CHANGED, payload=f"Stored {size} bytes".encode()
        )


async def main():
    root = resource.Site()
    root.add_resource(
        [".well-known", "core"], resource.WKCResource(root.get_resources_as_linkheader)
    )
    root.add_resource(["sensor", "temp"], TempSensor())
    root.add_resource(["firmware"], FirmwareResource())

    await aiocoap.Context.create_server_context(root, bind=("0.0.0.0", 5683))
    print("CoAP server running on 0.0.0.0:5683")
    await asyncio.get_running_loop().create_future()


if __name__ == "__main__":
    asyncio.run(main())
