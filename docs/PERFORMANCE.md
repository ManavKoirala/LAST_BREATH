# Performance notes

## Current implementation

- Terrain: one 600 × 600 mesh with 240 × 240 subdivisions (58,081 vertices before index topology).
- Repeated resources/vegetation: instanced meshes where available.
- Restoration color updates: bounded to nearby terrain vertices rather than repainting the whole terrain.
- Renderer: pixel ratio capped at 1.5 by default; graphics settings can adjust pixel ratio and shadows.
- Shadows: one directional light with a 1024 × 1024 shadow map.
- Atmosphere: 420 moving dust points and 20 cloud groups.
- Character: local rigged GLB around 13.99 MB, approximately 400k triangles per included asset documentation.
- Simulation: frame delta is clamped to 50 ms.

These counts come from source and asset metadata; they are not frame-rate or memory measurements. No performance benchmark has been made on the development laptop or the target Intel/NVIDIA laptop. Browser runtime and visual performance after the final repository changes remain unverified.

## Practical demo options

If frame pacing is poor during a future authorized demo check, first use the in-game settings to lower graphics quality or disable shadows. The main remaining high-cost items to profile are the detailed astronaut model, terrain shading, shadow rendering, and the particle updates. Do not infer FPS or hardware suitability from the production build alone.
