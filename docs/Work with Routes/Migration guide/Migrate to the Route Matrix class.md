**European Economic Area (EEA) developers** If your billing address is in the European Economic Area, effective on 8 July 2025, the [Google Maps Platform EEA Terms of Service](https://cloud.google.com/terms/maps-platform/eea) will apply to your use of the Services. Functionality varies by region. [Learn more](https://developers.google.com/maps/comms/eea/faq).

The `RouteMatrix` class replaces the
[Distance Matrix Service, Maps JavaScript API (Legacy)](https://developers.google.com/maps/documentation/javascript/legacy/distancematrix).
This page explains the differences between the legacy Distance Matrix service and the new
JavaScript library, and provides some code for comparison.

## Distance Matrix API (Legacy) versus Route Matrix class (Beta)

The following table compares the request parameters for the legacy
[Distance Matrix API](https://developers.google.com/maps/documentation/javascript/reference/next/distance-matrix) and
the [`RouteMatrix`](https://developers.google.com/maps/documentation/javascript/reference/route-matrix) class.

|                                                          [Distance Matrix Service (Legacy)](https://developers.google.com/maps/documentation/javascript/legacy/distancematrix)                                                          |                                                                                         [`RouteMatrix`](https://developers.google.com/maps/documentation/javascript/reference/route-matrix) (Beta)                                                                                          |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Required Parameters**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              ||
| [`origins`](https://developers.google.com/maps/documentation/javascript/legacy/distancematrix)                                                                                                                                          | [`origins`](https://developers.google.com/maps/documentation/javascript/reference/route-matrix#ComputeRouteMatrixRequest.origins)                                                                                                                                                           |
| [`destinations`](https://developers.google.com/maps/documentation/javascript/legacy/distancematrix)                                                                                                                                     | [`destinations`](https://developers.google.com/maps/documentation/javascript/reference/route-matrix#ComputeRouteMatrixRequest.destinations)                                                                                                                                                 |
| **Optional Parameters**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              ||
| [`travelMode`](https://developers.google.com/maps/documentation/javascript/legacy/distancematrix)                                                                                                                                       | [`travelMode`](https://developers.google.com/maps/documentation/javascript/reference/route-matrix#ComputeRouteMatrixRequest.travelMode)                                                                                                                                                     |
| [`transitOptions`](https://developers.google.com/maps/documentation/javascript/legacy/distancematrix)                                                                                                                                   | [`transitPreference`](https://developers.google.com/maps/documentation/javascript/reference/route-matrix#ComputeRouteMatrixRequest.transitPreference)                                                                                                                                       |
| [`arrivalTime`](https://developers.google.com/maps/documentation/javascript/legacy/distancematrix)                                                                                                                                      | [`arrivalTime`](https://developers.google.com/maps/documentation/javascript/reference/route-matrix#ComputeRouteMatrixRequest.arrivalTime)                                                                                                                                                   |
| [`drivingOptions`](https://developers.google.com/maps/documentation/javascript/legacy/distancematrix#driving_options)                                                                                                                   | [`departureTime`](https://developers.google.com/maps/documentation/javascript/reference/route-matrix#ComputeRouteMatrixRequest.departureTime), [`trafficModel`](https://developers.google.com/maps/documentation/javascript/reference/route-matrix#ComputeRouteMatrixRequest.traffic_model) |
| [`unitSystem`](https://developers.google.com/maps/documentation/javascript/legacy/distancematrix#distance_matrix_requests)                                                                                                              | [`units`](https://developers.google.com/maps/documentation/javascript/reference/route-matrix#ComputeRouteMatrixRequest.units)                                                                                                                                                               |
| [`avoidHighways`](https://developers.google.com/maps/documentation/javascript/legacy/distancematrix#driving_options), [`avoidTolls`](https://developers.google.com/maps/documentation/javascript/legacy/distancematrix#driving_options) | [`RouteModifiers`](https://developers.google.com/maps/documentation/javascript/reference/route-matrix#RouteModifiers)                                                                                                                                                                       |

## Code comparison

This section compares two similar pieces of code to illustrate the differences between the
legacy Distance Matrix API and the new `RouteMatrix` class. The code snippets show
the code required on each respective API to make a directions request, and view the results.

#### Directions API (Legacy)

The following code makes a distance matrix request using the legacy Distance Matrix API.  

```javascript
// Define the request.
const request = {
  origins: [{lat: 55.93, lng: -3.118}, 'Greenwich, England'],
  destinations: ['Stockholm, Sweden', {lat: 50.087, lng: 14.421}],
  travelMode: 'DRIVING',
  drivingOptions: {
    departureTime: new Date(Date.now()),
    trafficModel: 'optimistic'
  }
};

// Make the request.
service.getDistanceMatrix(request).then((response) => {
  // Display the response.
  document.getElementById("response").textContent = JSON.stringify(
    response,
    null,
    2,
  );
});
    
```

#### Route Matrix class (Beta)


The following code makes a distance matrix request using the new Route Matrix class:  

```javascript
// Define the request.
const request = {
  origins: [{lat: 55.93, lng: -3.118}, 'Greenwich, England'],
  destinations: ['Stockholm, Sweden', {lat: 50.087, lng: 14.421}],
  travelMode: 'DRIVING',
  departureTime: new Date(),
  trafficModel: 'optimistic'
};

// Make the request.
const response = await RouteMatrix.computeRouteMatrix(request);

// Display the response.
document.getElementById("response").setValue(JSON.stringify(response, null, 2,));
    
```