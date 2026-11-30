from asgiref.sync import iscoroutinefunction, sync_to_async
from django.utils.decorators import sync_and_async_middleware
from whitenoise.middleware import WhiteNoiseMiddleware


@sync_and_async_middleware
def static_files(get_response):
    if not iscoroutinefunction(get_response):
        return WhiteNoiseMiddleware(get_response)

    static = WhiteNoiseMiddleware(lambda request: None)
    read_static = sync_to_async(static, thread_sensitive=False)

    async def middleware(request):
        if request.path_info.startswith(static.static_prefix):
            response = await read_static(request)
            if response is not None:
                return response
        return await get_response(request)

    return middleware
