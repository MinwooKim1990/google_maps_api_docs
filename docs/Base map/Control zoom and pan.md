# Controlling Zoom and Pan

Select platform: [Android](https://developers.google.com/maps/documentation/android-sdk/controls "View this page for the Android platform docs.") [iOS](https://developers.google.com/maps/documentation/ios-sdk/controls "View this page for the iOS platform docs.") [JavaScript](https://developers.google.com/maps/documentation/javascript/interaction "View this page for the JavaScript platform docs.")

<br />

## Overview

The usage of a map on a web page may require specific options to control the way users interact with the map to zoom and pan. These options, such as `gestureHandling`, `minZoom`, `maxZoom` and `restriction`, are defined within the [MapOptions interface](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions).

## Default Behavior

The following map demonstrates the default behavior for map interactions with a map instantiated with only the `zoom` and `center` options defined.


The code for this map is below.


### TypeScript

```typescript
new google.maps.Map(document.getElementById("map")!, {
  zoom,
  center,
});https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/samples/interaction-default/index.ts#L18-L21
```
| **Note:** Read the [guide](https://developers.google.com/maps/documentation/javascript/using-typescript) on using TypeScript and Google Maps.

### JavaScript

```javascript
new google.maps.Map(document.getElementById("map"), {
  zoom,
  center,
});https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/dist/samples/interaction-default/docs/index.js#L17-L20
```

<br />

## Controlling Gesture Handling

When a user scrolls a page that contains a map, the scrolling action can
unintentionally cause the map to zoom. This behavior can be controlled using the
[gestureHandling](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.gestureHandling) map option.

### gestureHandling: `cooperative`

The map below uses the [gestureHandling](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.gestureHandling) option set
to `cooperative`, allowing the user to scroll the page normally, without zooming
or panning the map. Users can zoom the map by clicking the zoom controls. They
can also zoom and pan by using two-finger movements on the map for touchscreen
devices.


The code for this map is below.


### TypeScript

```typescript
new google.maps.Map(document.getElementById("map")!, {
  zoom,
  center,
  gestureHandling: "cooperative",
});https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/samples/interaction-cooperative/index.ts#L18-L22
```
| **Note:** Read the [guide](https://developers.google.com/maps/documentation/javascript/using-typescript) on using TypeScript and Google Maps.

### JavaScript

```javascript
new google.maps.Map(document.getElementById("map"), {
  zoom,
  center,
  gestureHandling: "cooperative",
});https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/dist/samples/interaction-cooperative/docs/index.js#L17-L21
```

<br />

[View Sample](https://developers.google.com/maps/documentation/javascript/examples/interaction-cooperative)

### gestureHandling: `auto`

The map at the top of the page without the `gestureHandling` option has the same
behavior as the preceding map with [gestureHandling](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.gestureHandling)
set to `cooperative` because all of the maps on this page are within an
`<iframe>`. The default [gestureHandling](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.gestureHandling) value
`auto` switches between `greedy` and `cooperative` based upon whether the map is
contained within an `<iframe>`.

| Map contained within `<iframe>` |   Behavior    |
|---------------------------------|---------------|
| yes                             | `cooperative` |
| no                              | `greedy`      |

### gestureHandling: `greedy`

A map with [gestureHandling](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.gestureHandling) set to `greedy` is
below. This map reacts to all touch gestures and scroll events unlike
`cooperative`.


### gestureHandling: `none`

The [gestureHandling](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.gestureHandling) option can also be set to
`none` to disable gestures on the map.
| **Note:** The `gestureHandling` option does not apply to the Street View service.

## Disabling Pan and Zoom

To entirely disable the ability to pan and zoom the map, two options,
[gestureHandling](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.gestureHandling) and
[zoomControl](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.zoomControl), must be included.


### TypeScript

```typescript
new google.maps.Map(document.getElementById("map")!, {
  zoom,
  center,
  gestureHandling: "none",
  zoomControl: false,
});https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/samples/interaction-disable-pan-zoom/index.ts#L13-L18
```
| **Note:** Read the [guide](https://developers.google.com/maps/documentation/javascript/using-typescript) on using TypeScript and Google Maps.

### JavaScript

```javascript
new google.maps.Map(document.getElementById("map"), {
  zoom,
  center,
  gestureHandling: "none",
  zoomControl: false,
});https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/dist/samples/interaction-disable-pan-zoom/docs/index.js#L12-L17
```

<br />

The map below demonstrates the combination of
[gestureHandling](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.gestureHandling) and
[zoomControl](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.zoomControl) in the code above.


## Restricting Map Bounds and Zoom

It may be desireable to allow gestures and zoom controls but restrict the map to
a particular bounds or a minimum and maximum zoom. To accomplish this you may
set the [restriction](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.restriction), [minZoom](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.minZoom),
and [maxZoom](https://developers.google.com/maps/documentation/javascript/reference/map#MapOptions.maxZoom) options. The following code and map
demonstrate these options.


### TypeScript

```typescript
new google.maps.Map(document.getElementById("map")!, {
  zoom,
  center,
  minZoom: zoom - 3,
  maxZoom: zoom + 3,
  restriction: {
    latLngBounds: {
      north: -10,
      south: -40,
      east: 160,
      west: 100,
    },
  },
});https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/samples/interaction-restricted/index.ts#L13-L26
```
| **Note:** Read the [guide](https://developers.google.com/maps/documentation/javascript/using-typescript) on using TypeScript and Google Maps.

### JavaScript

```javascript
new google.maps.Map(document.getElementById("map"), {
  zoom,
  center,
  minZoom: zoom - 3,
  maxZoom: zoom + 3,
  restriction: {
    latLngBounds: {
      north: -10,
      south: -40,
      east: 160,
      west: 100,
    },
  },
});https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/dist/samples/interaction-restricted/docs/index.js#L12-L25
```

<br />