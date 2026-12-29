# Models and import

- In our imports, meshes arrived turned 180 degrees about their own centre. Check the orientation of the first mesh before you place a hundred.
- Vertex colours were read as sRGB. Export them without linear conversion.
- Skinned meshes may arrive without `Bone` instances.
- Pieces thinner than about 0.03 stud were refused.
- `DoubleSided` hides reversed faces and shows the inside of open objects. Fix the normals when you can.
- Glowing areas should be separate objects, so they can use Neon.
- Inserting an asset may turn it towards the camera. Set its CFrame again.
