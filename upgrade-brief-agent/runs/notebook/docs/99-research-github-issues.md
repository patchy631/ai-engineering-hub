---
source: "research://github-issues"
title: "Research: GitHub issues"
vendor: "nimble"
cost_usd: 0.025
cost_source: "estimated"
fetched_at: "2026-11-30T19:51:39+00:00"
---

# Research: Which breaking changes, regressions and surprises did developers report in GitHub issues and discussions on github.com/ueberdosis/tiptap after upgrading Tiptap from v2 to v3? For each one give: the change, the symptom developers saw, the fix or workaround, and the issue URL. Prioritise problems that the official v2 -> v3 upgrade guide does not mention.

# Tiptap v2 → v3 upgrade: breaking changes, regressions and surprises reported by developers

This report covers the concrete problems developers reported in GitHub issues and discussions on `github.com/ueberdosis/tiptap` after upgrading Tiptap from v2 to v3, each with the change, the symptom, the fix/workaround, and the issue. Items the official v2→v3 upgrade guide does **not** cover are marked **NOT in guide**; items the guide lists but that still surprised developers are marked **documented but under-explained**.

## Problems the official upgrade guide does not mention

### 1. `editor.view` is now a Proxy (the SSR mounting system) — breaks view-dependent APIs — **NOT in guide**

- **Change:** To support server-side rendering, v3 wraps ProseMirror's `EditorView` in a Proxy (introduced by PR #6050, "feat(core): introduce new mounting system for SSR") so that `editor.view` properties respond with stubs even before the editor is mounted. The PR itself warns that "accessing certain functions may result in runtime errors." In v2, `editor.view` was a plain field that returned `undefined` before initialisation; in v3 it is reachable through the Proxy as if the view existed, so view-internal APIs can be called in an unmounted state. This behavioural change is **not mentioned in the official changelog or migration guide** [1].
- **Symptom (BubbleMenu at document start):** A developer reported that after upgrading, the BubbleMenu would not display when a table was placed at the very start of the document, while it worked at any other position. BubbleMenu calls `editor.view.domAtPos()` internally to position itself; because `editor.view` is proxied, `domAtPos()` resolves incorrectly in the instant after `useEditor`'s deps regenerate (when the internal `EditorView` is not yet ready). The bug only manifests at the document start because the cursor sits there on init, making `isActive('table')` true and triggering the position calculation before the view is ready [1].
- **Symptom ("editor view is not available"):** With the Pages pro extension in React (`useEditor` + `EditorContent`), developers consistently hit `[tiptap error]: The editor view is not available. Cannot access view['dom']. The editor may not be mounted yet.` The `useEditor` hook fires `onCreate` before `EditorContent` mounts and attaches the ProseMirror view, so any extension or consumer code that touches `editor.view`, `editor.getHTML()`, `editor.getText()`, or `editor.isActive()` during/right after `onCreate` hits the error. Removing the `Pages` extension eliminated the error entirely [2]. The same Proxy throw surfaces in other integrations: in the Flarum rich-text wrapper, `editor.view` is a Proxy whose handler throws `[tiptap error]:... view ['dom']...` when `editorView` is null, and the throw propagates through the calling code [3].
- **Fix/workaround:** Stop passing `deps` to `useEditor`; instead call `editor.commands.setContent()` explicitly on the caller side when reverting content, and treat the `content` prop as an upstream-only source of truth (local edits held in local state). This avoids the regenerated/unmounted Proxy state entirely and keeps view-dependent APIs like `domAtPos()` working [1]. For the Pages/`onCreate` timing, maintainers could not reproduce on current versions and pointed to the Pages extension's own view-dependent initialisation; workarounds developers tried include `immediatelyRender: false`, deferring `onEditorReady` with `requestAnimationFrame`, wrapping view access in try/catch, and gating menus behind a `viewReady` state [2].

### 2. `<Tiptap>` throws when `editor` is `null` — undocumented breaking change from v3.18 — **NOT in guide**

- **Change:** In v3.18, `TiptapWrapper` handled a `null` editor gracefully via internal `isReady` state. In v3.19 this was replaced with a hard throw: `Error: Tiptap: An editor instance is required. Pass a non-null 'editor' prop.` The TypeScript type still declares `editor?: Editor` (optional), so the runtime and the type disagree. The changelog mentions a "guaranteed non-null editor instance from useTiptap hook" but does not document that callers must now guard against `null` before rendering `<Tiptap>`; the official React install docs make no mention of the requirement [4].
- **Symptom:** `useEditor()` returns `null` on the first render before the editor is initialised, so the pattern `<Tiptap editor={editor ?? undefined}>` throws on every mount.
- **Fix/workaround:** Guard before rendering: `if (!editor) return null;` then render `<Tiptap editor={editor}>`. The type was tightened (PR #7983 closed the issue, with the `editor` prop planned to become required in Tiptap 4) [4].

### 3. Changing `useEditor` deps/extensions runs `useEditorState` selectors on a deinitialized editor — **NOT in guide**

- **Change:** Passing different `deps` or `extensions` to the `useEditor` hook causes any selectors registered with `useEditorState` to run on the old, deinitialized editor (with `editorView: null` and `isInitialized: false`), leading to errors. A maintainer confirmed this is "a bug on our side rather than something you should have to guard against in every selector" [5].
- **Symptom:** Errors such as `[tiptap error]: The editor view is not available. Cannot access view['hasFocus']. The editor may not be mounted yet.` and `view['props']`. One developer reported that in v2, `editor?.view.props` in a `useEffect` with deps `[editor, prop]` was enough protection, but after upgrading to 3.19 the same pattern intermittently throws. A real-world downstream crash: toggling full screen (which passes `[isFullScreen]` as `useEditor` deps) crashed the page with `Cannot read properties of null (reading 'extensions')` from `hasEditorExtension` — since Tiptap 3.23.1, `Editor.destroy()` nulls `extensionManager`, `schema`, and `commandManager`, so reading `editor.extensionManager.extensions` throws [5].
- **Fix/workaround:** Maintainers plan to improve the lifecycle so selectors are not called with an uninitialized editor. Until then, developers either check `isInitialized`/`isDestroyed` inside selectors (noted as boilerplate not obvious from the docs) or avoid passing reactive `deps` and instead manage content externally via `setContent` [5].

### 4. `EditorContent` builds every node view twice on mount — performance regression — **NOT in guide**

- **Change:** On mount, `Editor.createView()` creates the ProseMirror view before `editor.contentComponent` exists, then `PureEditorContent.init()` calls `editor.createNodeViews()`, which calls `view.setProps({ nodeViews })`. Because `ExtensionManager.nodeViews` is a getter that builds new constructor closures on every access, prosemirror-view's `changedNodeViews` sees changed constructors and redraws the entire document — so every node view (plain and React) is constructed twice, and the first React instances never render [6].
- **Symptom:** Large documents are slow to open. In one test, an 800 kB note with 97 tables and 97 code blocks built 194 table views and 291 code block views; removing the second pass (plus an unrelated ProseMirror fix) cut first-open time by 30–50% for large notes. React StrictMode adds two more full rebuilds per mount on unmount [6].
- **Fix/workaround:** The reporter works around it by subclassing `PureEditorContent` and creating the content component in `onBeforeCreate` (relies on internals). A proposed upstream fix is to create the content component before the view is created and to cache `ExtensionManager.nodeViews` until extensions change [6].

### 5. BubbleMenu vs DragHandle conflict — menu persists / flickers — **NOT in guide**

- **Change:** During the v3 migration, two BubbleMenu display bugs emerged only in editors using the DragHandle extension: the menu **persists** after focus leaves the editor, and it **flickers** when focus moves link → outside → another element. The v3 DragHandle appends an independent DOM wrapper outside the editor's contenteditable area, making it easy for focus to escape while the ProseMirror selection is maintained; the v3 BubbleMenu's `shouldShow` is selection-centred, so `editor.isActive('link')` keeps returning true. The drag-handle internals were significantly revamped in v3. Neither behaviour is documented in the official docs [1] (see also issue #6148 and discussion #7367).
- **Fix/workaround:** Add `view.hasFocus()` to BubbleMenu's `shouldShow` — but only for editors using DragHandle, because doing it unconditionally closes the menu when focus moves into a dropdown inside the menu (unless you disable the dropdown's `autoFocus`, which breaks keyboard Tab/Shift+Tab/Enter operation). Also call `preventDefault` on `mousedown` for menu buttons to stop the menu closing on focus loss. The flicker is accepted as a trade-off because the debounce (`updateDelay`, default 250ms) is bypassed for collapsed selections [1].

### 6. `useEditor` return type is `Editor` when `immediatelyRender` is `boolean`, but `null` at runtime — **NOT in guide**

- **Change:** If `immediatelyRender` is typed as `boolean`, `useEditor`'s return type is `Editor`; but at runtime, when `immediatelyRender: false` is passed, `useEditor` returns `null` (this was `Editor | null` in v2), causing a runtime error. A type-fix PR (#8643) is open [7].
- **Symptom:** Accessing the editor as if non-null crashes when `immediatelyRender: false` is used.
- **Fix/workaround:** Guard for `null` (e.g. `if (!editor) return null`) and/or wait for the return-type fix.

## Documented changes that still surprised developers

The official "What's new / upgrade guide" does list these, but developers still reported being caught out:

- **`shouldRerenderOnTransaction` now defaults to `false`** — documented in the "What's new" page, but a developer noted it is listed in the upgrade guide only as "Performance improvements for transaction handling" with no detail, and that the guide should carry as much detail as the "What's new" page. With the default off, editor components may not re-render as expected [8] [9].
- **Renames and removals** — `History` → `UndoRedo` (including the `history` option on StarterKit), `CollaborationCursor` → `CollaborationCaret`, `editor.getCharacterCount()` removed (use `editor.storage.characterCount.characters()` with the CharacterCount extension), utility extensions moved to `@tiptap/extensions`, UMD builds removed, `tippy.js` replaced by `floating-ui`, `NodeView.getPos()` can now return `undefined` (requires a check), and `insertContent` changed to prevent unwanted text splitting. These are all in the official guide, but the renames and the `getPos()` undefined change are the ones that broke existing code at compile/runtime time [9].

## Note on the silent release

Tiptap V3 shipped stable with no changelog initially (the changelog was "too long" for GitHub's max message length); the maintainers pointed the community to the upgrade guide and asked for problems to be reported in the V3 discussion thread. This contributed to developers discovering the undocumented behavioural changes above only after upgrading.

---

Source index:

- [1] Two Pitfalls and Workarounds I Encountered Upgrading Tiptap from v2 to v3 — https://note.com/nocoinc/n/n3ac747e02ba7?hl=en (other)
- [2] [Bug]: Pages extension triggers 'editor view is not available' on mount ... — https://github.com/ueberdosis/tiptap/issues/7574 (social)
- [3] buildEditor accepts undefined dom; Tiptap silently skips mount and ... — https://github.com/FriendsOfFlarum/rich-text/issues/11 (social)
- [4] `Tiptap` component throws when `editor` is null despite ... - GitHub — https://github.com/ueberdosis/tiptap/issues/7529 (social)
- [5] Updating `useEditor` deps causes `useEditorState` selectors to ... - GitHub — https://github.com/ueberdosis/tiptap/issues/7346 (social)
- [6] EditorContent builds every node view twice on mount #8516 — https://github.com/ueberdosis/tiptap/issues/8516 (social)
- [7] [v3] Return type of `useEditor` should be `Editor | null ... - GitHub — https://github.com/ueberdosis/tiptap/issues/6674 (social)
- [8] Tiptap 3.0 Beta · ueberdosis tiptap · Discussion #6323 · GitHub — https://github.com/ueberdosis/tiptap/discussions/6323 (social)
- [9] What's new | Tiptap Resources — https://tiptap.dev/docs/resources/whats-new (other)

## Citations

- [Two Pitfalls and Workarounds I Encountered Upgrading Tiptap from v2 to v3](https://note.com/nocoinc/n/n3ac747e02ba7?hl=en)
- [[Bug]: Pages extension triggers 'editor view is not available' on mount ...](https://github.com/ueberdosis/tiptap/issues/7574)
- [buildEditor accepts undefined dom; Tiptap silently skips mount and ...](https://github.com/FriendsOfFlarum/rich-text/issues/11)
- [`Tiptap` component throws when `editor` is null despite ... - GitHub](https://github.com/ueberdosis/tiptap/issues/7529)
- [Updating `useEditor` deps causes `useEditorState` selectors to ... - GitHub](https://github.com/ueberdosis/tiptap/issues/7346)
- [EditorContent builds every node view twice on mount #8516](https://github.com/ueberdosis/tiptap/issues/8516)
- [[v3] Return type of `useEditor` should be `Editor | null ... - GitHub](https://github.com/ueberdosis/tiptap/issues/6674)
- [Tiptap 3.0 Beta · ueberdosis tiptap · Discussion #6323 · GitHub](https://github.com/ueberdosis/tiptap/discussions/6323)
- [What's new | Tiptap Resources](https://tiptap.dev/docs/resources/whats-new)
