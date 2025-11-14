<br />

| This product or feature is in Preview (pre-GA). Pre-GA products and features might have limited support, and changes to pre-GA products and features might not be compatible with other pre-GA versions. Pre-GA Offerings are covered by the[Google Maps Platform Service Specific Terms](https://cloud.google.com/maps-platform/terms/maps-service-terms). For more information, see the[launch stage descriptions](https://developers.google.com/maps/launch-stages).

<br />

Use markers to draw a user's attention to a location on a map. This guide demonstrates how to use and customize markers in 3D maps. You can control the shape, size, and color of markers, in addition to the altitude at which they appear.

Use markers to show locations on maps. The example above shows a basic, single marker with no customization applied.

## Customize color, scale and icon image

Customize the default marker's background, glyph, border color, and size.

![Custom markers](https://developers.google.com/static/maps/documentation/javascript/examples/3d/images/customMarkers.png)

Replace the default marker icon with a custom SVG resource.

![Markers with graphics](https://developers.google.com/static/maps/documentation/javascript/examples/3d/images/markersGraphics.png)

## Set marker altitude

You can set marker altitude by extruding the marker and setting the altitude.

![Extruded marker](https://developers.google.com/static/maps/documentation/javascript/examples/3d/images/extrudedMarker.png)

## Make markers respond to click and keyboard events

Make a marker respond to clicks and keyboard events by adding a`click`event listener.  

    function initMap() {
      const map = new Map3DElement({
        center: { lat: 37.4690, lng: -122.1074, altitude: 0 },
        tilt: 67.5,
        range: 45000,
        mode: MapMode.HYBRID
      });

      const interactiveMarker = new google.maps.marker.Marker3DInteractiveElement({
        map,
        position: {lat: 37.4239163, lng: -122.0947209},
      });

      interactiveMarker.addEventListener('gmp-click', (event) => {
        // Handle the click event.
        // ...
      });
    }

## Set marker collision behavior

Specify how a marker should behave when it collides with another marker or map label.  

    const marker = new Marker3DElement({
        position: {lat, lng},
        collisionBehavior: google.maps.CollisionBehavior.REQUIRED
    });

## Next step

- [Add a marker](https://developers.google.com/maps/documentation/javascript/3d/marker-add)