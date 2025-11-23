from rest_framework.renderers import JSONRenderer
from .response import success_response


class StandardizedJSONRenderer(JSONRenderer):
    """
    Custom JSON renderer that wraps all responses in standardized format.
    """

    def render(self, data, accepted_media_type=None, renderer_context=None):
        """
        Render data into JSON with standardized format.
        """
        response = renderer_context.get('response') if renderer_context else None

        if response is not None:
            status_code = response.status_code

            # Check if data is already in standardized format
            if isinstance(data, dict) and 'code' in data and 'status' in data:
                # Already standardized, render as-is
                return super().render(data, accepted_media_type, renderer_context)

            # Wrap in standardized format for success responses
            if 200 <= status_code < 300:
                # For 204 No Content, don't wrap
                if status_code == 204:
                    return super().render(data, accepted_media_type, renderer_context)

                # Success response - wrap the data
                standardized_data = success_response(data, status_code)
                return super().render(standardized_data, accepted_media_type, renderer_context)
            else:
                # Error response (will be handled by exception handler)
                return super().render(data, accepted_media_type, renderer_context)

        return super().render(data, accepted_media_type, renderer_context)
