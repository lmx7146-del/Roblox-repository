# Performance

- Measure first. Our largest cost was lamp shadows, not the car physics we suspected.
- Let only the nearest lights cast shadows. Switch off distant ones.
- Editable meshes share a small memory budget. Open late, close early, queue the rest.
- Load a mesh before applying it.
- Turn off shadows on small props.
- Limit outlines to the nearest objects, with a lower limit on phones.
- Studio on a good PC says nothing about a phone.
