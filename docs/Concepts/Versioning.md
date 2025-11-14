The Maps JavaScript API team regularly updates the API with new features, bug fixes, and performance improvements. This page describes the versions of the API that are available for use in your applications.

## Release channels and version numbers

In your application you can specify release channels or version numbers:

- The[weekly channel](https://developers.google.com/maps/documentation/javascript/versions#weekly-channel)is specified with`v=weekly`.  
  This channel is updated once per week, and is the most current.
- The[quarterly channel](https://developers.google.com/maps/documentation/javascript/versions#quarterly-channel)is specified with`v=quarterly`.  
  This channel is updated once per quarter, and is the most predictable.
- The[beta channel](https://developers.google.com/maps/documentation/javascript/versions#beta-channel)is specified with`v=beta`.  
  This channel is based on the`weekly`channel, and is updated once per week. It includes additional changes for early testing and feedback.
- The[alpha channel](https://developers.google.com/maps/documentation/javascript/versions#alpha-channel)is specified with`v=alpha`.  
  This channel is based on the`beta`channel, and is updated once per week. It includes[experiments](https://developers.google.com/maps/launch-stages#experimental)for customer feedback on prototypes. It is for development purposes only and should not be used in production.
- The[version number](https://developers.google.com/maps/documentation/javascript/versions#choosing-a-version-number)is specified with`v=n.nn`.  
  You can choose`v=3.62`,`v=3.61`,`v=3.60`or`v=3.59`.  
  Version numbers are updated once per quarter (see[Quarterly updates](https://developers.google.com/maps/documentation/javascript/versions#quarterly-updates)).

If you do not explicitly specify a channel or version, you will receive the weekly channel by default. If you migrated from the[premium plan](https://developers.google.com/maps/premium)and did not explicitly specify a channel or version, you will receive the quarterly channel by default. If you specify an invalid version, you will receive your default channel.

### Choosing the weekly channel

For most applications,**we recommend the weekly channel.**This is the most current and up-to-date version and contains the latest bug fixes and performance improvements. You can specify the weekly channel by loading the Maps JavaScript API with the following script tag:  

```javascript
  <script>
    (g=>{var h,a,k,p="The Google Maps JavaScript API",c="google",l="importLibrary",q="__ib__",m=document,b=window;b=b[c]||(b[c]={});var d=b.maps||(b.maps={}),r=new Set,e=new URLSearchParams,u=()=>h||(h=new Promise(async(f,n)=>{await (a=m.createElement("script"));e.set("libraries",[...r]+"");for(k in g)e.set(k.replace(/[A-Z]/g,t=>"_"+t[0].toLowerCase()),g[k]);e.set("callback",c+".maps."+q);a.src=`https://maps.${c}apis.com/maps/api/js?`+e;d[q]=f;a.onerror=()=>h=n(Error(p+" could not load."));a.nonce=m.querySelector("script[nonce]")?.nonce||"";m.head.append(a)}));d[l]?console.warn(p+" only loads once. Ignoring:",g):d[l]=(f,...n)=>r.add(f)&&u().then(()=>d[l](f,...n))})({
      key: "YOUR_API_KEY",
      v: "weekly",
    });
  </script>
  
```

Currently, the weekly channel is version 3.62. This version is updated weekly with new features, bug fixes, and performance improvements.

In mid-November, the weekly channel will be updated to version 3.63. At that time, the new version may remove deprecated features, and/or introduce backwards-incompatibilities.

### Choosing the quarterly channel

Some applications may benefit from fewer but larger updates, because it gives greater predictability. These applications should use the quarterly channel. Use this approach if you want bug fixes and performance improvements to arrive at an expected time (see[quarterly updates](https://developers.google.com/maps/documentation/javascript/versions#quarterly-updates)). You can specify the quarterly channel by loading the Maps JavaScript API with the following script tag:  

```javascript
  <script>
  (g=>{var h,a,k,p="The Google Maps JavaScript API",c="google",l="importLibrary",q="__ib__",m=document,b=window;b=b[c]||(b[c]={});var d=b.maps||(b.maps={}),r=new Set,e=new URLSearchParams,u=()=>h||(h=new Promise(async(f,n)=>{await (a=m.createElement("script"));e.set("libraries",[...r]+"");for(k in g)e.set(k.replace(/[A-Z]/g,t=>"_"+t[0].toLowerCase()),g[k]);e.set("callback",c+".maps."+q);a.src=`https://maps.${c}apis.com/maps/api/js?`+e;d[q]=f;a.onerror=()=>h=n(Error(p+" could not load."));a.nonce=m.querySelector("script[nonce]")?.nonce||"";m.head.append(a)}));d[l]?console.warn(p+" only loads once. Ignoring:",g):d[l]=(f,...n)=>r.add(f)&&u().then(()=>d[l](f,...n))})({
    key: "YOUR_API_KEY",
    v: "quarterly",
  });
  </script>
```

Currently, the quarterly channel is version 3.61. During the quarter, this version does not receive new features, bug fixes, or performance improvements. We may, from time to time, introduce security bug fixes into this version.

In mid-November, the quarterly channel will be updated to version 3.62. At that time, the new version will include new features, remove deprecated features, and/or introduce backwards incompatibilities from the previous three months.
| We recommend, in early November, you test your application using`v=3.62`.

### Choosing the beta channel

Use the beta channel to try out new beta features and changes. Beta features are feature complete but might have some outstanding issues (please use[Issue Tracker](https://issuetracker.google.com/issues/new?component=188853&template=788207)to report issues and provide feedback). The beta channel is not covered by any SLA or deprecation policy, and some changes might not be backward compatible with earlier releases.

This channel is based on the`weekly`channel, and is updated once per week.

You can specify the beta channel by loading the Maps JavaScript API with the following script tag:  

```javascript
  <script>
  (g=>{var h,a,k,p="The Google Maps JavaScript API",c="google",l="importLibrary",q="__ib__",m=document,b=window;b=b[c]||(b[c]={});var d=b.maps||(b.maps={}),r=new Set,e=new URLSearchParams,u=()=>h||(h=new Promise(async(f,n)=>{await (a=m.createElement("script"));e.set("libraries",[...r]+"");for(k in g)e.set(k.replace(/[A-Z]/g,t=>"_"+t[0].toLowerCase()),g[k]);e.set("callback",c+".maps."+q);a.src=`https://maps.${c}apis.com/maps/api/js?`+e;d[q]=f;a.onerror=()=>h=n(Error(p+" could not load."));a.nonce=m.querySelector("script[nonce]")?.nonce||"";m.head.append(a)}));d[l]?console.warn(p+" only loads once. Ignoring:",g):d[l]=(f,...n)=>r.add(f)&&u().then(()=>d[l](f,...n))})({
    key: "YOUR_API_KEY",
    v: "beta",
  });
  </script>
```

### Choosing the alpha channel

Use the alpha channel to try out new[experimental](https://developers.google.com/maps/launch-stages#experimental)features and changes. Please use[Issue Tracker](https://issuetracker.google.com/issues/new?component=188853&template=788207)to report issues and provide feedback. The alpha channel is not covered by any SLA or deprecation policy, and some changes might not be backward compatible with earlier releases. It is for development purposes only and should not be used in production.

This channel is based on the`beta`channel, and is updated once per week.

You can specify the alpha channel by loading the Maps JavaScript API with the following script tag:  

```javascript
  <script>
  (g=>{var h,a,k,p="The Google Maps JavaScript API",c="google",l="importLibrary",q="__ib__",m=document,b=window;b=b[c]||(b[c]={});var d=b.maps||(b.maps={}),r=new Set,e=new URLSearchParams,u=()=>h||(h=new Promise(async(f,n)=>{await (a=m.createElement("script"));e.set("libraries",[...r]+"");for(k in g)e.set(k.replace(/[A-Z]/g,t=>"_"+t[0].toLowerCase()),g[k]);e.set("callback",c+".maps."+q);a.src=`https://maps.${c}apis.com/maps/api/js?`+e;d[q]=f;a.onerror=()=>h=n(Error(p+" could not load."));a.nonce=m.querySelector("script[nonce]")?.nonce||"";m.head.append(a)}));d[l]?console.warn(p+" only loads once. Ignoring:",g):d[l]=(f,...n)=>r.add(f)&&u().then(()=>d[l](f,...n))})({
    key: "YOUR_API_KEY",
    v: "alpha",
  });
  </script>
```

### Choosing a version number

Specify a version by number only if you regularly test and update your application. This is because numbered versions are eventually deleted as new versions are created every quarter. You can specify the version number by loading the Maps JavaScript API with the following script tag:  

```javascript
  <script>
  (g=>{var h,a,k,p="The Google Maps JavaScript API",c="google",l="importLibrary",q="__ib__",m=document,b=window;b=b[c]||(b[c]={});var d=b.maps||(b.maps={}),r=new Set,e=new URLSearchParams,u=()=>h||(h=new Promise(async(f,n)=>{await (a=m.createElement("script"));e.set("libraries",[...r]+"");for(k in g)e.set(k.replace(/[A-Z]/g,t=>"_"+t[0].toLowerCase()),g[k]);e.set("callback",c+".maps."+q);a.src=`https://maps.${c}apis.com/maps/api/js?`+e;d[q]=f;a.onerror=()=>h=n(Error(p+" could not load."));a.nonce=m.querySelector("script[nonce]")?.nonce||"";m.head.append(a)}));d[l]?console.warn(p+" only loads once. Ignoring:",g):d[l]=(f,...n)=>r.add(f)&&u().then(()=>d[l](f,...n))})({
    key: "YOUR_API_KEY",
    v: 3.61,
  });
  </script>
```

Currently, you can specify`v=3.62`,`v=3.61`,`v=3.60`, or`v=3.59`.

- Version 3.62 is receiving weekly updates with new features, bug fixes, and performance improvements.
- Version 3.61 is not receiving weekly updates.
- Version 3.60 is not receiving weekly updates.
- Version 3.59 is not receiving weekly updates.
- We may, from time to time, introduce security bug fixes into any version.
- We may introduce backwards-incompatible changes when creating a new version.

After mid-November, you will be able to specify`v=3.63`,`v=3.62`,`v=3.61`, or`v=3.60`.

- Version 3.63 will receive weekly updates with new features, bug fixes, and performance improvements.
- Version 3.62 will no longer receive weekly updates.
- Version 3.61 will no longer receive weekly updates.
- Version 3.60 will no longer receive weekly updates.
- We may, from time to time, introduce security bug fixes into any version.
- Version 3.59 will no longer be available. Any attempt to load this version will be ignored, and you will receive your default channel instead.

| If you are using`v=3.60`or`v=3.59`, we recommend you upgrade to`v=3.62`or`v=3.61`before mid-November. When switching versions, remember that newer versions may remove deprecated features, and/or introduce backwards incompatibilities.

The diagram below shows which versions will be available in each channel over the next year.
v=weeklyv=quarterlyv=3.nnv=3.nn-1Aug 2025Nov 2025Feb 2026May 2026v3.59v3.60v3.60v3.61v3.61v3.61v3.62v3.62v3.62v3.62v3.63v3.63v3.63v3.64v3.64v3.65

## An update affected my application

When we update the release channels, it could affect your application. This could occur because your application is relying on undocumented or deprecated features, or because of a bug or bug fix we have introduced.

As a temporary workaround, you can reconfigure your application to use an older version.

1. Open the console in your browser developer tools, and look at the value of[`google.maps.version`](https://developers.google.com/maps/documentation/javascript/versions#version-checks).
2. Update the script tag that loads the API, and[request an older version number](https://developers.google.com/maps/documentation/javascript/versions#version-number).  
   For example, if`google.maps.version`is "3.62.2", use`v=3.61`in your script tag.  
   This temporary workaround will work for a limited time only.

Once the temporary workaround is in place, you will have time (typically 3 to 6 months) to update your application, so it no longer uses undocumented or deprecated features, and accounts for bugs or bug fixes.

You should then revert to the original script tag to load the API.

You are also welcome to create a[support case](https://developers.google.com/maps/documentation/javascript/support)or[report an issue](https://developers.google.com/maps/documentation/javascript/support#issue-tracker).

## Quarterly updates

Once per quarter, the Maps JavaScript API team releases a new version. This happens mid-February, mid-May, mid-August, and mid-November. The next update will be**mid-November** . The new weekly channel will provide version**3.63**, and at that time the other channels will be updated.
| We encourage you to regularly test your applications to determine if the new version or updates from the last three months cause any issues which may need to be addressed. You can do this by setting up a test instance of your application or creating a staging/development environment specifically for testing.

### Weekly channel update

The weekly channel currently points to version 3.62.

In mid-November, the weekly channel will be updated from version 3.62 to version 3.63. At this point, the new version will include new features, remove deprecated features, and/or introduce backwards-incompatibilities. You may need to test for these changes when the channel is updated.

Over the course of the quarter, the new version will be updated weekly with new features, bug fixes, and performance improvements. It will not remove deprecated features and will not introduce backwards-incompatibilities.

### Quarterly channel update

The quarterly channel currently points to version 3.61.

In mid-November, the quarterly channel will be updated from version 3.61 to version 3.62. Upon update, this version will include new features, remove deprecated features, and/or introduce backwards-incompatibilities from the previous three months. You may need to test for these changes when the channel is updated.

Over the course of the quarter, this version will not include new features, bug fixes, or performance improvements. It will not remove deprecated features and will not introduce backwards-incompatibilities.

### Version updates

In mid-November, the version numbers roll over to accommodate the release of a new version.

#### Version 3.63

A new version 3.63 will be released in mid-November. Upon release, this version will include new features, remove deprecated features, and/or introduce backwards-incompatibilities compared to version 3.62. You should test your application when changing between version numbers.

During the quarter, the new version will be updated weekly with new features, bug fixes, and performance improvements. It will not remove deprecated features and will not introduce backwards-incompatibilities.

#### Version 3.62

This version includes new features, removes deprecated features, and/or introduces backwards-incompatibilities compared to version 3.61. You should test your application when changing between version numbers.

After mid-November, this version will no longer be updated with new features, bug fixes, or performance improvements. It will not remove deprecated features and will not introduce backwards-incompatibilities.

#### Version 3.61

This version includes new features, removes deprecated features, and/or introduces backwards-incompatibilities compared to version 3.60. You should test your application when changing between version numbers.

This version will no longer be updated with new features, bug fixes, or performance improvements. It will not remove features deprecated after this version and will not introduce new backwards-incompatibilities.

#### Version 3.60

This version includes new features, removes deprecated features, and/or introduces backwards-incompatibilities compared to version 3.59. You should test your application when changing between version numbers.

This version will no longer be updated with new features, bug fixes, or performance improvements. It will not remove features deprecated after this version and will not introduce new backwards-incompatibilities.

#### Version 3.59

After mid-November, this version will be deleted, and can no longer be used. Any attempt to load this version will be ignored, and you will receive your default channel instead.

## Version support

In any given quarter, four versions are available. All four of these versions are supported.

## Version checks

For debugging, use the`google.maps.version`property to obtain the current version of the Maps JavaScript API in your application. The following code sample writes the API version to the browser console. (For more information about the browser console, see the guide to[checking errors in your browser](https://developers.google.com/maps/documentation/javascript/error-messages#checking-errors).)  

```html
<!DOCTYPE html>
<html>
  <head>
    <title>Display Google Maps API Version</title>
  </head>
  <body>
    <script>
      function initMap() {
        // Add your map here.
        console.log('Google Maps API version: ' + google.maps.version);
      }
    </script>
    <script src="https://maps.googleapis.com/maps/api/js?key=YOUR_API_KEY&callback=initMap"
    defer></script>
  </body>
</html>
```

## Documentation for the API versions

The[developer's guide](https://developers.google.com/maps/documentation/javascript/tutorial)always describes the**weekly**version.

In addition, there is a separately maintained reference for each version:

- [Version 3.62 API Reference](https://developers.google.com/maps/documentation/javascript/reference)(weekly channel)
- [Version 3.61 API Reference](https://developers.google.com/maps/documentation/javascript/reference/3.61)(quarterly channel)
- [Version 3.60 API Reference](https://developers.google.com/maps/documentation/javascript/reference/3.60)
- [Version 3.59 API Reference](https://developers.google.com/maps/documentation/javascript/reference/3.59)
- Versions 3.0 to 3.58 have been deleted.