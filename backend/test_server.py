#!/usr/bin/env python
"""Simple test server to verify Pyramid + Waitress works"""

from pyramid.config import Configurator
from pyramid.response import Response
from waitress import serve

def hello_view(request):
    return Response('Hello World!')

if __name__ == '__main__':
    config = Configurator()
    config.add_route('hello', '/')
    config.add_view(hello_view, route_name='hello')
    app = config.make_wsgi_app()
    print("Testing server on http://localhost:6543")
    serve(app, host='0.0.0.0', port=6543)
