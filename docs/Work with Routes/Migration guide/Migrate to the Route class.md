**European Economic Area (EEA) developers**If your billing address is in the European Economic Area, effective on 8 July 2025, the[Google Maps Platform EEA Terms of Service](https://cloud.google.com/terms/maps-platform/eea)will apply to your use of the Services. Functionality varies by region.[Learn more](https://developers.google.com/maps/comms/eea/faq).

The new Routes Library, Maps JavaScript API includes the`Route`class, which replaces the[legacy Directions Service](https://developers.google.com/maps/documentation/javascript/legacy/directions). This page explains the differences between the legacy directions service and the new`Route`class, and provides some code for comparison.

## Directions service (Legacy) versus Route class (Beta)

### Request parameters

The following table compares the request parameters for the legacy Directions service and the`Route`class.

|                  [Directions Service (Legacy)](https://developers.google.com/maps/documentation/javascript/legacy/directions)                   |                                                                                    [`Route`](https://developers.google.com/maps/documentation/javascript/reference/route)(Beta)                                                                                    |
|-------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`DirectionsService.route()`method](https://developers.google.com/maps/documentation/javascript/legacy/directions#DirectionsRequests)           | [`Route.computeRoutes()`method](https://developers.google.com/maps/documentation/javascript/reference/route#Route.computeRoutes)                                                                                                                                   |
| **Required Parameters**                                                                                                                                                                                                                                                                                                                                                                                             ||
| [`origin`](https://developers.google.com/maps/documentation/javascript/legacy/directions#DirectionsRequests)                                    | [`origin`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.origin)                                                                                                                                                |
| [`destination`](https://developers.google.com/maps/documentation/javascript/legacy/directions#DirectionsRequests)                               | [`destination`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.destination)                                                                                                                                      |
| [`travelMode`](https://developers.google.com/maps/documentation/javascript/legacy/directions#TravelModes)                                       | [`travelMode`(optional)](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.travelMode)                                                                                                                              |
| **Optional Parameters**                                                                                                                                                                                                                                                                                                                                                                                             ||
| [`optimizeWaypoints`](https://developers.google.com/maps/documentation/javascript/legacy/directions#DirectionsRequests)                         | [`optimizeWaypointOrder`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.optimizeWaypointOrder)                                                                                                                  |
| [`provideRouteAlternatives`](https://developers.google.com/maps/documentation/javascript/legacy/directions#DirectionsRequests)                  | [`computeAlternativeRoutes`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.computeAlternativeRoutes)                                                                                                            |
| [`avoidFerries`,`avoidHighways`,`avoidTolls`](https://developers.google.com/maps/documentation/javascript/legacy/directions#DirectionsRequests) | [`routeModifiers`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.routeModifiers)                                                                                                                                |
| [`drivingOptions`](https://developers.google.com/maps/documentation/javascript/legacy/directions#DrivingOptions)                                | [`departureTime`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.departureTime),[`trafficModel`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.traffic_model) |
| [`region`](https://developers.google.com/maps/documentation/javascript/legacy/directions#DirectionsRequests)                                    | [`region`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.region)                                                                                                                                                |
| [`transitOptions`](https://developers.google.com/maps/documentation/javascript/legacy/directions#TransitOptions)                                | [`transitPreference`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.transitPreference)                                                                                                                          |
| [`arrivalTime`](https://developers.google.com/maps/documentation/javascript/legacy/directions)                                                  | [`arrivalTime`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.arrivalTime)                                                                                                                                      |
| [`unitSystem`](https://developers.google.com/maps/documentation/javascript/legacy/directions#UnitSystems)                                       | [`units`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.units)                                                                                                                                                  |
| [`waypoints`](https://developers.google.com/maps/documentation/javascript/legacy/directions#DirectionsRequests)                                 | [`intermediates`](https://developers.google.com/maps/documentation/javascript/reference/route#ComputeRoutesRequest.intermediates)                                                                                                                                  |

### Methods comparison

The following table compares key methods for the legacy Directions service and the`Route`class.

|                 [Directions Service (Legacy)](https://developers.google.com/maps/documentation/javascript/legacy/directions)                  |                                                                                               [`Route`](https://developers.google.com/maps/documentation/javascript/reference/route)(Beta)                                                                                                |
|-----------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`route()`method](https://developers.google.com/maps/documentation/javascript/legacy/directions#RenderingDirections)                          | [`computeRoutes()`method](https://developers.google.com/maps/documentation/javascript/reference/route#Route.computeRoutes)                                                                                                                                                                |
| [`DirectionsRenderer.setDirections()`method](https://developers.google.com/maps/documentation/javascript/legacy/directions#DisplayingResults) | [`createPolylines()`method](https://developers.google.com/maps/documentation/javascript/reference/route#Route.createPolylines),[`createWaypointAdvancedMarkers()`method](https://developers.google.com/maps/documentation/javascript/reference/route#Route.createWaypointAdvancedMarkers) |

## Code comparison

This section compares two similar pieces of code to illustrate the differences between the legacy Directions service and the new`Route`class. The code snippets show the code required on each respective API to make a directions request, and then use the result to draw a polyline and markers on the map.

In the legacy Directions service, the[`DirectionsRenderer`](https://developers.google.com/maps/documentation/javascript/legacy/directions#DisplayingResults)object is used to display polylines and markers to represent directions results on a map. In the Routes library, the`DirectionsRenderer`object has been replaced by the`createPolylines()`and`createWaypointAdvancedMarkers()`methods. This page explains the differences between the legacy Directions Service and the new`Route`class, and provides some code for comparison.

### Get driving directions

#### Directions service (Legacy)

The following code gets driving directions using the legacy Directions service, and then uses the`DirectionsRenderer`to draw a polyline and markers on the map:  

```javascript
// Define a simple request.
var request = {
  origin: 'Mountain View, CA',
  destination: 'San Francisco, CA',
  travelMode: 'DRIVING'
};
// Call the Directions Service to get the directions.
directionsService.route(request, function(result, status) {
  if (status == 'OK') {
    directionsRenderer.setDirections(result); // Add polyline and markers to the map.
  }
});
```
| **Important:** The legacy`DirectionsRenderer`object uses the legacy[Marker class](https://developers.google.com/maps/documentation/javascript/reference#marker), which is deprecated.

#### Route class (Beta)

The following code gets driving directions using the new Route class, then uses the`createPolylines`method to draw a polyline on the map, and the`createWaypointAdvancedMarkers`method to draw markers on the map.

The new`Route`class does not automatically render markers. You must call`createWaypointAdvancedMarkers`to render markers.  

### TypeScript

```typescript
// Define a routes request.
const request = {
  origin: 'Mountain View, CA',
  destination: 'San Francisco, CA',
  travelMode: 'DRIVING',
  fields: ['path'], // Request fields needed to draw polylines.
};

// Call computeRoutes to get the directions.
const {routes, fallbackInfo, geocodingResults} = await Route.computeRoutes(request);

// Use createPolylines to create polylines for the route.
mapPolylines = routes[0].createPolylines();
// Add polylines to the map.
mapPolylines.forEach((polyline) => polyline.setMap(map));

// Create markers to start and end points.
const markers = await routes[0].createWaypointAdvancedMarkers();
// Add markers to the map
markers.forEach((marker) => marker.setMap(map));https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/routes-get-directions/docs/index.ts#L80-L105
```
| **Note:** Read the[guide](https://developers.google.com/maps/documentation/javascript/using-typescript)on using TypeScript and Google Maps.

### JavaScript

```javascript
// Define a routes request.
const request = {
    origin: 'Mountain View, CA',
    destination: 'San Francisco, CA',
    travelMode: 'DRIVING',
    fields: ['path'], // Request fields needed to draw polylines.
};
// Call computeRoutes to get the directions.
const { routes, fallbackInfo, geocodingResults } = await Route.computeRoutes(request);
// Use createPolylines to create polylines for the route.
mapPolylines = routes[0].createPolylines();
// Add polylines to the map.
mapPolylines.forEach((polyline) => polyline.setMap(map));
// Create markers to start and end points.
const markers = await routes[0].createWaypointAdvancedMarkers();
// Add markers to the map
markers.forEach((marker) => marker.setMap(map));https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/routes-get-directions/docs/index.js#L71-L93
```
| **Important:** The[Advanced Marker class](https://developers.google.com/maps/documentation/javascript/reference/advanced-markers)Requires a map ID to be set in map options. If you don't have a custom map ID, you can use`DEMO_MAP_ID`.[Learn more](https://developers.google.com/maps/documentation/javascript/map-ids/mapid-over).