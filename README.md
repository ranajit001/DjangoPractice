# Django REST Framework API Practice

## Purpose

This repository contains practice examples for learning different ways to
build APIs with Django REST Framework (DRF). The examples focus on API views
for the `Property` model and compare function-based views, class-based views,
generic views, mixins, and viewsets.

**This is a practice and documentation project, not a fully connected Property
API.** The examples show patterns to learn from; they are not currently wired
into the main project URLs, and should not be assumed to run as live endpoints.
Some examples are in nested learning folders and may need their imports and
URL configuration adjusted before they can be used in a running application.

## Where the examples are

All Property model API practice examples are inside the
[`apps/property/`](./apps/property/) app. The API view examples are in its
[`viewes/`](./apps/property/viewes/) folder (the folder is spelled `viewes` in
the project).

| Approach | Practice file | Main idea |
| --- | --- | --- |
| Function-based view | [`fucntion based/fucntion based.py`](<./apps/property/viewes/fucntion based/fucntion based.py>) | Write a function for an endpoint and handle each allowed HTTP method inside it. |
| `APIView` | [`classBased/standalone/apiview.py`](<./apps/property/viewes/classBased/standalone/apiview.py>) | Write a class method for each HTTP method the endpoint supports. |
| Generic views | [`classBased/standalone/GenericViews.py`](<./apps/property/viewes/classBased/standalone/GenericViews.py>) | Use DRF's ready-made classes for common model operations. |
| `ModelViewSet` | [`classBased/standalone/ModelViewSet.py`](<./apps/property/viewes/classBased/standalone/ModelViewSet.py>) | Use a viewset for the standard set of model operations, usually with a router. |
| `GenericAPIView` with mixins | [`classBased/mixed/GenericAPIView + Mixins.py`](<./apps/property/viewes/classBased/mixed/GenericAPIView + Mixins.py>) | Select mixin actions, then explicitly connect HTTP methods to those actions. |
| `GenericViewSet` with mixins | [`classBased/mixed/ViewSet.GenericViewSet + Mixins.py`](<./apps/property/viewes/classBased/mixed/ViewSet.GenericViewSet + Mixins.py>) | Select viewset actions with mixins and let a router connect them to URLs. |

Related Property files:

- [`models.py`](./apps/property/models.py) defines the Property database model.
- [`serializers.py`](./apps/property/serializers.py) defines how Property
  objects are represented in API responses and how submitted data is validated.
- [`views.py`](./apps/property/views.py) is the app's top-level views module;
  the learning examples are kept separately under `viewes/`.

## HTTP methods: what happens automatically?

An API endpoint does not become available just because a view class or function
exists. A URL pattern must point to the view, and the view must support the
HTTP method used by the client. DRF can provide some method-to-action behavior
for generic views and viewsets, but the details depend on the approach:

| Approach | How methods are chosen and handled |
| --- | --- |
| Function-based view | `@api_view([...])` lists the allowed methods. The function body checks `request.method` and performs the matching operation. You specify both the allowed methods and the behavior. |
| `APIView` | Implement methods such as `get()`, `post()`, `put()`, `patch()`, or `delete()` on the class. DRF dispatches a request to the method with the matching name. If a method is not implemented, it is not supported. |
| Generic view | The generic class supplies the standard method handling. For example, `ListCreateAPIView` handles `GET` and `POST`, while `RetrieveUpdateDestroyAPIView` handles `GET`, `PUT`, `PATCH`, and `DELETE`. Choose a class whose behavior matches the methods you want. |
| `GenericAPIView` with mixins | Add the mixins for the actions you want, then write methods such as `get()` or `post()` that call the corresponding mixin action (`list()`, `create()`, and so on). The method-to-action connection is explicit. |
| `ModelViewSet` | The viewset supplies standard actions such as `list`, `create`, `retrieve`, `update`, `partial_update`, and `destroy`. When connected to a DRF router, the router maps conventional HTTP methods and URLs to those actions. |
| `GenericViewSet` with mixins | Mixins determine which actions exist. A router maps the available actions to URLs and HTTP methods. Without a router or explicit action mapping, the viewset is not connected to URL routes. |

In short: with function views and `APIView`, you spell out the supported
methods in the view. Generic views provide a predefined set of methods for the
class you choose. Viewsets usually rely on a router to create the URL routes
and map methods to actions. In every case, the URL configuration still needs
to connect the endpoint to the application.

## The approaches and their trade-offs

### 1. Function-based API views

The function-based example uses DRF's `@api_view` decorator. Its argument
declares which methods are allowed, for example `@api_view(['GET', 'POST'])`.
Inside the function, `request.method` determines whether to list records or
create one.

This style is direct and easy to follow when learning request flow or building
a small, focused endpoint. As an endpoint gains more methods and behavior, the
function can grow into a long series of conditions, and similar logic may be
repeated elsewhere.

### 2. `APIView`

An `APIView` groups an endpoint into a class. A `get()` method handles `GET`, a
`post()` method handles `POST`, and so forth. DRF dispatches the request to the
matching method. This gives each HTTP method its own place and makes custom
behavior straightforward.

It is a flexible choice when an endpoint needs behavior that does not fit the
standard model patterns. The trade-off is that you write more of the request,
lookup, serialization, validation, and response flow yourself.

### 3. Generic views

Generic views are prebuilt for common operations. For example,
`ListCreateAPIView` combines listing and creating, and
`RetrieveUpdateDestroyAPIView` combines working with one record. They use a
`queryset` and `serializer_class` to perform much of the repeated work.

This is often a good balance for ordinary model APIs: less repeated code than
an `APIView`, while still being easy to connect to explicit URL patterns.
Because the class provides behavior, choose the generic view carefully if you
want to limit which methods are supported.

### 4. `GenericAPIView` with mixins

`GenericAPIView` provides common facilities such as finding objects and
creating serializers. Mixins add specific actions, such as listing,
retrieving, creating, updating, or deleting. In this example, methods such as
`get()` and `post()` call the matching mixin actions.

This approach is more customizable than a ready-made generic view: include
only the actions you need and decide which HTTP methods call them. The trade-off
is extra glue code and more concepts to understand.

### 5. `ModelViewSet`

`ModelViewSet` provides the usual model actions in one class. A DRF router
normally creates the collection and detail URLs and maps requests to the
viewset's actions. For example, collection `GET` maps to listing and collection
`POST` maps to creation; detail `GET`, `PUT`, `PATCH`, and `DELETE` map to
retrieving, updating, partially updating, and deleting.

This can be concise and convenient for a standard CRUD API. It may expose more
actions than a particular endpoint needs, and the generated routes can feel
less explicit while learning. Restrict permissions and the queryset
appropriately in a real application.

### 6. `GenericViewSet` with mixins

`GenericViewSet` provides viewset support without automatically including
every model action. Add mixins for the actions you want, then use a router to
map those actions to URLs and HTTP methods.

This offers more control than `ModelViewSet` while retaining router-based
routes. It is a useful middle ground when a project wants viewset conventions
but only a selected set of operations. It requires understanding both mixins
and router mappings.

## Common Property API operations

The examples illustrate the standard operations below. These are conceptual
routes and methods for learning; they are **not currently active endpoints** in
this project.

| Example URL | Method | Typical action |
| --- | --- | --- |
| `/properties/` | `GET` | List properties. |
| `/properties/` | `POST` | Create a property. |
| `/properties/<id>/` | `GET` | Retrieve one property. |
| `/properties/<id>/` | `PUT` | Replace/update a property's submitted fields. |
| `/properties/<id>/` | `PATCH` | Partially update a property. |
| `/properties/<id>/` | `DELETE` | Delete a property. |

`PUT` is generally used for a full update, while `PATCH` is used when sending
only the fields to change. The serializer validates incoming data and formats
the resulting Property data for responses.

## Current URL wiring

The main URL configuration is
[`apps/main/urls.py`](./apps/main/urls.py). It does not currently include
Property API routes, so the example views cannot be reached through the
project's URL configuration as written. The example URL patterns in the view
files are commented-out snippets for learning, not active configuration.

The employees app files have been removed, but the main URL configuration
still contains an `include("employees.urls")` reference. This stale reference
may also need attention before the project can run. This README documents the
practice examples; it does not connect or repair application routes.

To turn an example into a working endpoint in a future integration, the
relevant view must be importable, its URL pattern or router must be defined,
and that URL configuration must be included by the project. Real use may also
require suitable authentication, permissions, and settings. The examples that
save a Property using `request.user` expect an appropriate authenticated user
to be available.
