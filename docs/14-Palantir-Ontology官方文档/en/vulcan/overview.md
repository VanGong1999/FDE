# Vulcan

**Vulcan** is a 3D rendering application that displays computer-aided design (CAD) models, engineering drawings, and point clouds in the Palantir platform.

With Vulcan, you can:

* View CAD models stored in the [Ontology](/docs/foundry/ontology/overview/) as CAD objects. See [Schema reference](/docs/foundry/vulcan/schema-reference/) for the object types and properties that Vulcan requires.
* Annotate, measure, section, and recolor parts of a model. See [Tools](/docs/foundry/vulcan/tool-overview/).
* Embed the 3D viewport in a Workshop module. See [Embed Vulcan in a Workshop module](/docs/foundry/vulcan/widget/).

Annotations, measurements, and section planes saved from Vulcan are Ontology objects, so they can drive other Palantir platform workflows such as alerts and dashboards.


*This screenshot uses notional data.*

## Getting started

Vulcan renders 3D models that are stored in the [Ontology](/docs/foundry/ontology/overview/) as CAD objects. A [CAD object](/docs/foundry/vulcan/schema-reference/#cad-object) is an Ontology object with a media reference property carrying the `vulcan:cad_media_reference` type class. This property holds a media reference to a model file.

To configure the type class in [Ontology Manager](/docs/foundry/ontology-manager/overview/):

1. Select your CAD object type, then select the property that holds the model's media reference.
2. On the property's **Interaction** tab, under **Type classes**, select **Add new type class**.
3. Set the namespace (`kind`) to `vulcan` and the name (`name`) to `cad_media_reference`, as shown below.


In the standalone application, select **Add to scene**, then choose a CAD object. Repeat this process to add more models to the scene.

In the Vulcan widget, the widget configuration determines which models load. See [Choose a CAD object](/docs/foundry/vulcan/widget/#choose-a-cad-object).

### Supported model formats

Vulcan renders three kinds of geometry: mesh models, which approximate the surface of each part with triangles; 2D engineering drawings; and point clouds. You can point a CAD object's media reference property (the property carrying the `vulcan:cad_media_reference` type class) at a file in any of the following formats without conversion:

* Mesh formats: `GLB`, `GLTF`, `STL`, `OBJ`, `PLY`, `3MF`
* Engineering drawings: `DXF`
* Point clouds: `LAS`, `LAZ`
