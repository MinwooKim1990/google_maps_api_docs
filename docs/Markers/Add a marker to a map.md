Select platform:[Android](https://developers.google.com/maps/documentation/android-sdk/advanced-markers/add-marker "View this page for the Android platform docs.")[iOS](https://developers.google.com/maps/documentation/ios-sdk/advanced-markers/add-marker "View this page for the iOS platform docs.")[JavaScript](https://developers.google.com/maps/documentation/javascript/advanced-markers/add-marker "View this page for the JavaScript platform docs.")

<br />

Use markers to display single locations on a map. This page shows how to add a marker to a map programmatically, and by using custom HTML elements.

- [Add a marker using custom HTML elements](https://developers.google.com/maps/documentation/javascript/advanced-markers/add-marker#web-components)
- [Add a marker programmatically](https://developers.google.com/maps/documentation/javascript/advanced-markers/add-marker#javascript)

## Load the advanced marker library

In order to add an advanced marker to a map, your map code must load the`marker`library, which provides the`AdvancedMarkerElement`and`PinElement`classes. This applies whether your app loads markers programmatically or by using HTML. To do this, your app must first[load the Maps JavaScript API](https://developers.google.com/maps/documentation/javascript/load-maps-js-api).

The method you use for loading libraries depends on how your web page loads the Maps JavaScript API.

- If your web page uses dynamic script loading, add the markers library and import`AdvancedMarkerElement`(and optionally`PinElement`) at runtime, as shown here.

  ```javascript
  const { AdvancedMarkerElement } = await google.maps.importLibrary("marker");
  ```
- If your web page uses the direct script loading tag, add`libraries=marker`to the loading script, as shown in the following snippet. Doing this will cause both`AdvancedMarkerElement`and`PinElement`to be imported.

  ```html
  <script
  src="https://maps.googleapis.com/maps/api/js?key=YOUR_API_KEY&callback=initMap&v=weekly&libraries=marker"
  defer
  ></script>
  ```

## Set a map ID

A map ID is required to use Advanced Markers (the`DEMO_MAP_ID`can be used). Set a map ID in map options, as shown here:  

```javascript
const map = new Map(document.getElementById('map') as HTMLElement, {
    center: { lat: 37.4239163, lng: -122.0947209 },
    zoom: 14,
    mapId: 'DEMO_MAP_ID',
});
```

[Learn more](https://developers.google.com/maps/documentation/javascript/map-ids/mapid-over)about map IDs.

## Add a marker using custom HTML elements

| **Note:** Some frameworks like React will automatically add and remove DOM nodes during rendering, and may be incompatible with adding and removing markers' corresponding DOM nodes independently (e.g. when using Maps JavaScript API constructors and properties). In such frameworks if you intend to use other marker-managing code or libraries, you may need to add and remove markers solely using JavaScript syntax (e.g.`new AdvancedMarker({map})`).

To add an advanced marker by using custom HTML elements, add a`gmp-advanced-marker`child element to the`gmp-map`element. The following snippet shows adding markers to a web page:

<br />

```html
<gmp-map
  center="43.4142989,-124.2301242"
  zoom="4"
  map-id="DEMO_MAP_ID"
  style="height: 400px"
>
  <gmp-advanced-marker
    position="37.4220656,-122.0840897"
    title="Mountain View, CA"
  ></gmp-advanced-marker>
  <gmp-advanced-marker
    position="47.648994,-122.3503845"
    title="Seattle, WA"
  ></gmp-advanced-marker>
</gmp-map>https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/dist/samples/web-components-markers/docs/index.html#L17-L31
```

<br />

#### See the complete example source code

This example shows creating a map with markers using HTML.  

### TypeScript

```typescript
// This example adds a map with markers, using web components.
async function initMap(): Promise<void> {
    console.log('Maps JavaScript API loaded.');
}
declare global {
    interface Window {
      initMap: () => void;
    }
  }
window.initMap = initMap;https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/samples/web-components-markers/index.ts#L8-L19
```
| **Note:** Read the[guide](https://developers.google.com/maps/documentation/javascript/using-typescript)on using TypeScript and Google Maps.

### JavaScript

```javascript
// This example adds a map with markers, using web components.
async function initMap() {
  console.log("Maps JavaScript API loaded.");
}

window.initMap = initMap;https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/dist/samples/web-components-markers/docs/index.js#L7-L13
```
| **Note:**The JavaScript is compiled from the TypeScript snippet.

### CSS

```css
/* 
 * Always set the map height explicitly to define the size of the div element
 * that contains the map. 
 */
#map {
  height: 100%;
}

/* 
 * Optional: Makes the sample page fill the window. 
 */
html,
body {
  height: 100%;
  margin: 0;
  padding: 0;
}

gmp-map {
  height: 400px;
}
https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/dist/samples/web-components-markers/docs/style.css#L7-L28
```

### HTML

```html
<html>
  <head>
    <title>Add a Map with Markers using HTML</title>

    <link rel="stylesheet" type="text/css" href="./style.css" />
    <script type="module" src="./index.js"></script>
  </head>
  <body>
    <gmp-map
      center="43.4142989,-124.2301242"
      zoom="4"
      map-id="DEMO_MAP_ID"
      style="height: 400px"
    >
      <gmp-advanced-marker
        position="37.4220656,-122.0840897"
        title="Mountain View, CA"
      ></gmp-advanced-marker>
      <gmp-advanced-marker
        position="47.648994,-122.3503845"
        title="Seattle, WA"
      ></gmp-advanced-marker>
    </gmp-map>

    <!-- 
      The `defer` attribute causes the script to execute after the full HTML
      document has been parsed. For non-blocking uses, avoiding race conditions,
      and consistent behavior across browsers, consider loading using Promises. See
      https://developers.google.com/maps/documentation/javascript/load-maps-js-api
      for more information.
      -->
    <script
      src="https://maps.googleapis.com/maps/api/js?key=AIzaSyB41DRUbKWJHPxaFjMAwdrzWzbVKartNGg&libraries=maps,marker&v=beta"
      defer
    ></script>
  </body>
</html>https://github.com/googlemaps/js-samples/blob/2683f7366fb27829401945d2a7e27d77ed2df8e5/dist/samples/web-components-markers/docs/index.html#L8-L46
```

### Try Sample

[JSFiddle.net](https://jsfiddle.net/gh/get/library/pure/googlemaps/js-samples/tree/master/dist/samples/web-components-markers/jsfiddle)[Google Cloud Shell](https://ssh.cloud.google.com/cloudshell/editor?cloudshell_git_repo=https://github.com/googlemaps/js-samples&cloudshell_git_branch=sample-web-components-markers&cloudshell_tutorial=cloud_shell_instructions.md&cloudshell_workspace=.)

## Add a marker programmatically

To add an advanced marker to a map programmatically, create a new`AdvancedMarkerElement`, passing either a`LatLng`or`LatLngAltitude`, and a reference to the basemap, as shown in this example:  

      const marker = new AdvancedMarkerElement({
          map,
          position: { lat: 37.4239163, lng: -122.0947209 },
      });

To remove a marker from the map, set either`markerView.map`or`position`to`null`.  

#### See the complete example source code

This example shows how to add a marker to a map.  

### TypeScript

```typescript
async function initMap() {
    // Request needed libraries.
    const { Map } = await google.maps.importLibrary("maps") as google.maps.MapsLibrary;
    const { AdvancedMarkerElement } = await google.maps.importLibrary("marker") as google.maps.MarkerLibrary;

    const map = new Map(document.getElementById('map') as HTMLElement, {
        center: { lat: 37.4239163, lng: -122.0947209 },
        zoom: 14,
        mapId: '4504f8b37365c3d0',
    });

    const marker = new AdvancedMarkerElement({
        map,
        position: { lat: 37.4239163, lng: -122.0947209 },
    });
}
initMap();https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/advanced-markers-simple/docs/index.ts#L8-L26
```
| **Note:** Read the[guide](https://developers.google.com/maps/documentation/javascript/using-typescript)on using TypeScript and Google Maps.

### JavaScript

```javascript
async function initMap() {
    // Request needed libraries.
    const { Map } = await google.maps.importLibrary("maps");
    const { AdvancedMarkerElement } = await google.maps.importLibrary("marker");
    const map = new Map(document.getElementById('map'), {
        center: { lat: 37.4239163, lng: -122.0947209 },
        zoom: 14,
        mapId: '4504f8b37365c3d0',
    });
    const marker = new AdvancedMarkerElement({
        map,
        position: { lat: 37.4239163, lng: -122.0947209 },
    });
}
initMap();https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/advanced-markers-simple/docs/index.js#L8-L24
```
| **Note:**The JavaScript is compiled from the TypeScript snippet.

### CSS

```css
/* 
 * Always set the map height explicitly to define the size of the div element
 * that contains the map. 
 */
#map {
  height: 100%;
}

/* 
 * Optional: Makes the sample page fill the window. 
 */
html,
body {
  height: 100%;
  margin: 0;
  padding: 0;
}
https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/advanced-markers-simple/docs/style.css#L7-L24
```

### HTML

```html
<html>
  <head>
    <title>Default Advanced Marker</title>

    <link rel="stylesheet" type="text/css" href="./style.css" />
    <script type="module" src="./index.js"></script>
  </head>
  <body>
    <div id="map"></div>

    <!-- prettier-ignore -->
    <script>(g=>{var h,a,k,p="The Google Maps JavaScript API",c="google",l="importLibrary",q="__ib__",m=document,b=window;b=b[c]||(b[c]={});var d=b.maps||(b.maps={}),r=new Set,e=new URLSearchParams,u=()=>h||(h=new Promise(async(f,n)=>{await (a=m.createElement("script"));e.set("libraries",[...r]+"");for(k in g)e.set(k.replace(/[A-Z]/g,t=>"_"+t[0].toLowerCase()),g[k]);e.set("callback",c+".maps."+q);a.src=`https://maps.${c}apis.com/maps/api/js?`+e;d[q]=f;a.onerror=()=>h=n(Error(p+" could not load."));a.nonce=m.querySelector("script[nonce]")?.nonce||"";m.head.append(a)}));d[l]?console.warn(p+" only loads once. Ignoring:",g):d[l]=(f,...n)=>r.add(f)&&u().then(()=>d[l](f,...n))})
        ({key: "AIzaSyA6myHzS10YXdcazAFalmXvDkrYCp5cLc8", v: "weekly"});</script>
  </body>
</html>https://github.com/googlemaps-samples/js-api-samples/blob/a79ccba626b484eb0ac0c04a0335bfe3b39e7dd1/dist/samples/advanced-markers-simple/docs/index.html#L8-L22
```

### Try Sample

[JSFiddle.net](https://jsfiddle.net/gh/get/library/pure/googlemaps-samples/js-api-samples/tree/main/dist/samples/advanced-markers-simple/jsfiddle)

## Next steps

- [Basic marker customization](https://developers.google.com/maps/documentation/javascript/advanced-markers/basic-customization)