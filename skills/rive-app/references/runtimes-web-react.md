# Web, React, and Embed Runtimes

## Contents

- Package and renderer choice
- Web JavaScript
- React
- Layout and high-DPI behavior
- Data and events
- Performance and cleanup
- HTML/embed path

Always verify current package names, versions, APIs, migrations, and feature support in official Rive docs.

## Package and renderer choice

At the time this skill was authored, Web offered packages with a shared core API:

- `@rive-app/webgl2`: Rive Renderer; choose for renderer-only features and highest fidelity.
- `@rive-app/canvas`: Canvas2D; useful for many instances or when Rive Renderer-only features are unnecessary.
- `@rive-app/canvas-lite`: smaller Canvas2D build with reduced feature surface.

React equivalents included `@rive-app/react-webgl2`, `@rive-app/react-canvas`, and `@rive-app/react-canvas-lite`. Check current guidance rather than copying stale versions.

## Web JavaScript

- Provide source, canvas, artboard/state-machine/animation selection, autoplay, layout, and load/error callbacks explicitly.
- Wait for load before accessing file-dependent objects.
- Use View Model/data-binding APIs for new contracts; legacy state-machine input/event APIs may still be needed for existing files.
- Resize the drawing surface to the CSS canvas/container and device pixel ratio.
- Handle WebGL/context and asset-loading errors visibly.
- Call cleanup/dispose when the instance is no longer used.

## React

- Keep Rive initialization inputs stable; avoid recreating the instance on every render.
- Use the official component/hooks package and respect its lifecycle.
- Bind application state through a small adapter rather than scattering string names throughout components.
- Subscribe once, unsubscribe on cleanup, and guard against Strict Mode duplicate effects.
- Do not set state during render from Rive callbacks.
- Test client-side navigation, component remount, Suspense/loading boundaries, SSR/hydration strategy, and tab visibility.

## Layout and high-DPI behavior

- Use Rive's responsive `Layout` fit only for artboards authored with Layouts.
- For fixed artboards, select fit and alignment intentionally.
- Observe container resize and device-pixel-ratio changes; update the drawing surface through the current SDK API.
- Avoid setting canvas bitmap dimensions only through CSS.
- Test multiple monitors/DPRs, browser zoom, mobile orientation, and reduced motion.

## Data and events

- Centralize artboard, state-machine, View Model, instance, and property names.
- Validate the View Model/property exists before use and surface useful errors.
- Use typed application wrappers around number/boolean/string/color/enum/list/image/artboard properties.
- Prevent feedback loops for two-way bindings.
- For legacy events, filter by documented names and payload shape; remove listeners on cleanup.

## Performance and cleanup

- Cache a decoded Rive file for repeated instances when supported.
- Pause with Intersection Observer or equivalent when offscreen and resume intentionally.
- Avoid too many independent WebGL contexts; assess Canvas2D or shared rendering strategies where appropriate.
- Preload WASM when it materially improves the first experience and follow current hosting/CSP guidance.
- Configure asset CORS, caching, MIME types, and CDN versioning.
- Profile memory after repeated mount/unmount to detect leaked instances or listeners.

## HTML/embed path

Use an Embed URL or HTML embed when hosted/no-code delivery is sufficient. Document limitations around runtime API control, hosting/version changes, privacy/CSP, offline support, analytics, and accessibility. Prefer the full runtime when the application needs deep data binding, deterministic versioning, custom asset loading, lifecycle control, or performance tuning.
