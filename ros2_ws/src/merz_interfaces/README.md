# merz_interfaces

**Status: IMPLEMENTED - built with `colcon build` on the Jetson (ROS 2 Humble, 2026-11-10); the messages have not yet been used on hardware.**

Message definitions only. `Detection` and `SignReading` go from `merz_perception` to `merz_semantic_map`;
`Landmark` is the map output. No Windows unit tests: `colcon build` on the Jetson is the check (passed 2026-11-10).
