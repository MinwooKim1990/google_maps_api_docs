Select platform:[Android](https://developers.google.com/maps/documentation/android-sdk/advanced-markers/collision-behavior "View this page for the Android platform docs.")[iOS](https://developers.google.com/maps/documentation/ios-sdk/advanced-markers/collision-behavior "View this page for the iOS platform docs.")[JavaScript](https://developers.google.com/maps/documentation/javascript/advanced-markers/collision-behavior "View this page for the JavaScript platform docs.")

<br />

This page shows you how to control the following aspects of Advanced Markers:

- Set collision behavior for a marker
- Set marker altitude
- Control marker visibility by map zoom level

## Set collision behavior for a marker

Collision behavior controls how a marker will display if it collides (overlaps) with another marker. Collision behavior is only supported on vector maps.

To set collision behavior, set`AdvancedMarkerElement.collisionBehavior`to one of the following:

- `REQUIRED`: (default) Always display the marker regardless of collision.
- `OPTIONAL_AND_HIDES_LOWER_PRIORITY`Display the marker only if it does not overlap with other markers. If two markers of this type would overlap, the one with the higher`zIndex`is shown. If they have the same`zIndex`, the one with the lower vertical screen position is shown.
- `REQUIRED_AND_HIDES_OPTIONAL`Always display the marker regardless of collision, and hide any`OPTIONAL_AND_HIDES_LOWER_PRIORITY`markers or labels that would overlap with the marker.

| **Note:** On raster maps, only marker-to-marker collisions are detected. Marker collisions with basemap labels are supported only on vector maps.

The following example shows setting collision behavior for a marker:

<br />

### TypeScript

```typescript
const advancedMarker = new AdvancedMarkerElement({
  position: new google.maps.LatLng({ lat, lng }),
  map,
  collisionBehavior: collisionBehavior,
});https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/advanced-markers-collision/docs/index.ts#L64-L68
```
| **Note:** Read the[guide](https://developers.google.com/maps/documentation/javascript/using-typescript)on using TypeScript and Google Maps.

### JavaScript

```javascript
const advancedMarker = new AdvancedMarkerElement({
    position: new google.maps.LatLng({ lat, lng }),
    map,
    collisionBehavior: collisionBehavior,
});https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/advanced-markers-collision/docs/index.js#L49-L53
```

<br />

## Set marker altitude

On vector maps, you can set the altitude at which a marker appears. This is useful for making markers appear correctly in relation to 3D map content. To set the altitude for a marker, specify a`LatLngAltitude`as the value for the`MarkerView.position`option:

<br />

### TypeScript

```typescript
const pin = new PinElement({
    background: '#4b2e83',
    borderColor: '#b7a57a',
    glyphColor: '#b7a57a',
    scale: 2.0,
});

const markerView = new AdvancedMarkerElement({
    map,
    content: pin.element,
    // Set altitude to 20 meters above the ground.
    position: { lat: 47.65170843460547, lng: -122.30754, altitude: 20 } as google.maps.LatLngAltitudeLiteral,
});https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/advanced-markers-altitude/docs/index.ts#L22-L34
```
| **Note:** Read the[guide](https://developers.google.com/maps/documentation/javascript/using-typescript)on using TypeScript and Google Maps.

### JavaScript

```javascript
const pin = new PinElement({
    background: '#4b2e83',
    borderColor: '#b7a57a',
    glyphColor: '#b7a57a',
    scale: 2.0,
});
const markerView = new AdvancedMarkerElement({
    map,
    content: pin.element,
    // Set altitude to 20 meters above the ground.
    position: { lat: 47.65170843460547, lng: -122.30754, altitude: 20 },
});https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/advanced-markers-altitude/docs/index.js#L21-L32
```

<br />

## Control marker visibility by map zoom level

See the markers' visibility change (begin by zooming out):

To control the visibility of an Advanced Marker, create a`zoom_changed`listener, and add a conditional function to set`AdvancedMarkerElement.map`to`null`if the zoom exceeds the specified level, as shown in the following example:

<br />

### TypeScript

```typescript
map.addListener('zoom_changed', () => {
    const zoom = map.getZoom();
    if (zoom) {
        // Only show each marker above a certain zoom level.
        marker01.map = zoom > 14 ? map : null;
        marker02.map = zoom > 15 ? map : null;
        marker03.map = zoom > 16 ? map : null;
        marker04.map = zoom > 17 ? map : null;
    }
});https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/advanced-markers-zoom/docs/index.ts#L44-L53
```
| **Note:** Read the[guide](https://developers.google.com/maps/documentation/javascript/using-typescript)on using TypeScript and Google Maps.

### JavaScript

```javascript
map.addListener('zoom_changed', () => {
    const zoom = map.getZoom();
    if (zoom) {
        // Only show each marker above a certain zoom level.
        marker01.map = zoom > 14 ? map : null;
        marker02.map = zoom > 15 ? map : null;
        marker03.map = zoom > 16 ? map : null;
        marker04.map = zoom > 17 ? map : null;
    }
});https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/advanced-markers-zoom/docs/index.js#L38-L47
```

<br />

## Next steps

[Make markers clickable and accessible](https://developers.google.com/maps/documentation/javascript/advanced-markers/accessible-markers)