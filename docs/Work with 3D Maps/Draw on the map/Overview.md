<br />

| This product or feature is in Preview (pre-GA). Pre-GA products and features might have limited support, and changes to pre-GA products and features might not be compatible with other pre-GA versions. Pre-GA Offerings are covered by the[Google Maps Platform Service Specific Terms](https://cloud.google.com/maps-platform/terms/maps-service-terms). For more information, see the[launch stage descriptions](https://developers.google.com/maps/launch-stages).

<br />

You can add objects to the map to designate points, lines, areas, or collections of objects. The Photorealistic 3D Maps in Maps JavaScript API calls these objects overlays. Overlays are tied to geographic coordinates, so they move when you drag or zoom the map.

## Overlay types

The Photorealistic 3D Maps in Maps JavaScript API supports several different types of overlays that you can add programmatically:

- A**[popover](https://developers.google.com/maps/documentation/javascript/3d/popovers)** is a special kind of overlay for displaying content (usually text or images) at a given location on a map. Popovers are analogous to[Info windows](https://developers.google.com/maps/documentation/javascript/infowindows)in the Maps JavaScript API.
- Lines on the map are displayed using**[polylines](https://developers.google.com/maps/documentation/javascript/3d/shapes-lines#polylines)**, represented as an ordered sequence of points connected by line segments.
- Areas of arbitrary shape on the map are displayed using**[polygons](https://developers.google.com/maps/documentation/javascript/3d/shapes-lines#polygons)**. Like polylines, polygons are an ordered sequence of locations. Unlike polylines, polygons define a region which they enclose.
- **[Models](https://developers.google.com/maps/documentation/javascript/3d/models)**are gLTF resources that are rendered on the map as 3D shapes.