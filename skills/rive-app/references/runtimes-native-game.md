# Native, Mobile, Game, and C++ Runtimes

## Contents

- Cross-platform rules
- React Native
- Flutter
- Apple
- Android
- Unity and Unreal
- C++

## Cross-platform rules

For every runtime, verify current package version, minimum OS/engine, migration guide, feature support, renderer, asset APIs, threading rules, data-binding API, and disposal contract. The `.riv` is portable; the integration code and feature availability are not identical.

Test file load, artboard/state-machine selection, default View Model instance, data in/out, resize/layout, assets/fonts/audio, semantics, pause/resume, backgrounding, error handling, and cleanup on a real target.

## React Native

- Follow the current native installation/linking or Expo integration guide.
- Keep underlying iOS/Android native SDK compatibility aligned with the wrapper.
- Use the official component/ref methods and handle errors.
- Test reload/remount, navigation, background/foreground, Fabric/New Architecture status, and release builds.
- Verify asset bundling for local `.riv`, images, fonts, and audio on both platforms.

## Flutter

- Use the current `rive` package and initialize native support as documented.
- Choose `Factory.rive` or `Factory.flutter` deliberately where the API exposes renderer factories.
- Consider shared-panel rendering when many Rive graphics would otherwise allocate separate native textures.
- Dispose file loaders/controllers/listeners and test widget rebuilds, route transitions, hot restart versus release behavior, and platform lifecycle.
- Verify Impeller/Skia/Rive Renderer behavior on every supported platform.

## Apple

- Prefer Swift Package Manager and the current Swift-first API for new work when official guidance recommends it.
- Respect minimum OS versions and `@MainActor`/main-thread requirements.
- Configure the `Rive` object with file, artboard, state machine, fit, and background; integrate through SwiftUI or UIKit/AppKit as documented.
- Test app backgrounding, reusable cells, view disappearance, memory pressure, VoiceOver, dynamic layout, and renderer/resource usage.
- Do not mix legacy and new APIs casually; use migration guidance.

## Android

- Prefer the current Compose/new runtime path for new work when appropriate; distinguish it from legacy View APIs.
- Initialize the runtime/renderer as documented and use current minimum SDK/toolchain requirements.
- Test recomposition, Activity/Fragment lifecycle, configuration change, process recreation, list recycling, TalkBack, and release/R8 builds.
- Verify asset resources and out-of-band font/image/audio loading.

## Unity and Unreal

### Unity

- Use official package/setup guidance and verify render pipeline/platform support.
- Connect View Model data to gameplay through a dedicated adapter.
- Test state machines, listeners, audio, layouts, external assets, runtime swapping, scene unload/reload, object pooling, and device builds.
- Profile main/render thread, textures, memory, and many simultaneous instances.

### Unreal

- Use the current plugin workflow, runtime components, UMG integration, and RenderTarget/world-space path as documented.
- Bind View Model properties and triggers through a stable Blueprint/C++ boundary.
- Test packaged builds, world teardown/travel, UMG recreation, texture/resource lifetime, and target RHI/platform.

## C++

- Build and pin `rive-cpp` with an explicit renderer/backend configuration.
- Load bytes, import the file, instance the target artboard, create state-machine instances, advance with delta time, forward pointer input, and render in the host loop.
- Resolve out-of-band assets and errors deterministically.
- Use the command queue/server for documented cross-thread control rather than unsafe shared mutation.
- Own and release file, artboard, state machine, renderer, GPU, and asset resources explicitly.
- Test timing spikes, device/context loss, resize, input coordinates, and host-engine shutdown.
