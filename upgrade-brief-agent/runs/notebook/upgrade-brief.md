# Tiptap v2 → v3 Upgrade Brief

Checklist for a coding agent. Every item cites its source.

## Packages and imports

- [ ] Update all Tiptap packages to v3. UMD builds have been removed (bundling now via tsup); only ESM and CJS are shipped. Remove any UMD-dependent code or re-bundle manually if you rely on UMD. [S1][S3][S5]
- [ ] Consolidate table imports: replace `import Table from '@tiptap/extension-table'`, `@tiptap/extension-table-row`, `@tiptap/extension-table-cell`, `@tiptap/extension-table-header` with `import { Table, TableRow, TableCell, TableHeader } from '@tiptap/extension-table'`. [S1][S5]
- [ ] Consolidate list imports: replace `@tiptap/extension-bullet-list`, `@tiptap/extension-ordered-list`, `@tiptap/extension-list-item`, `@tiptap/extension-list-keymap`, `@tiptap/extension-task-list`, `@tiptap/extension-task-item` with `import { BulletList, OrderedList, ListItem, ListKeymap, TaskList, TaskItem } from '@tiptap/extension-list'`. [S1][S5]
- [ ] Move utility extensions to `@tiptap/extensions`: replace `@tiptap/extension-focus`, `@tiptap/extension-placeholder`, `@tiptap/extension-history`, `@tiptap/extension-dropcursor`, `@tiptap/extension-gapcursor`, `@tiptap/extension-character-count` with `import { Focus, Placeholder, UndoRedo, Dropcursor, Gapcursor, CharacterCount } from '@tiptap/extensions'`. The package also includes `TrailingNode` and `Selection`. [S1][S2][S3]
- [ ] Rename CollaborationCursor: replace `import CollaborationCursor from '@tiptap/extension-collaboration-cursor'` with `import CollaborationCaret from '@tiptap/extension-collaboration-caret'`. [S1][S2][S5]
- [ ] Rename CollaborationHistory: replace `@tiptap-pro/extension-collaboration-history` with `import Snapshot from '@tiptap-pro/extension-snapshot'`. [S1]
- [ ] Update menu imports: `BubbleMenu`/`FloatingMenu` now come from `@tiptap/react/menus` (React), `@tiptap/vue-3/menus` (Vue 3), or `@tiptap/vue-2/menus` (Vue 2) instead of `@tiptap/react` / `@tiptap/vue-3` / `@tiptap/vue-2`. [S1]
- [ ] Install the new required peer dependency for menus: `npm install @floating-ui/dom@^1.6.0`, and `npm uninstall tippy.js` as it is no longer needed. [S1][S3][S5]

## Renamed or removed APIs

- [ ] Replace `History` with `UndoRedo` (import from `@tiptap/extensions`). In StarterKit config, rename the option: `history: false` → `undoRedo: false`. [S1][S2][S3]
- [ ] Remove `tippyOptions` from all menu components (BubbleMenu, FloatingMenu, Mention, Suggestion, DragHandle, Emoji) and replace with the new `options` prop, e.g. `options={{ offset: 6, placement: 'top' }}` using `@floating-ui/dom` utilities like `offset`. [S1][S3]
- [ ] Replace removed `editor.getCharacterCount()` with `editor.storage.characterCount.characters()` while using the `CharacterCount` extension. [S1][S2]
- [ ] Remove the `considerAnyAsEmpty` option from the Placeholder extension configuration (it was deprecated and not respected). [S1][S2]
- [ ] Update `setContent` calls to the new signature `(content, options)`; note `clearContent` and `setContent` now emit updates by default. Audit code that relied on them being silent. [S1][S2][S3]
- [ ] Handle `getPos()` returning `undefined` in NodeViews: wrap usage in `if (pos !== undefined) { ... }`. [S1][S2][S3]

## Changed defaults and behaviour

- [ ] Add `shouldRerenderOnTransaction: true` to the `useEditor`/Editor config if components rely on rerendering on every transaction (it is now `false` by default). Alternatively implement manual state tracking via `onTransaction` with `setState`, or use `useEditorState({ editor, selector })` to select specific state values. [S1][S2]
- [ ] Review `insertContent` usage: it no longer splits text nodes at the beginning of a node / no longer creates ghost paragraphs when inserting at the start. [S1][S2][S3][S5]
- [ ] Expect stricter TypeScript typing: Node/Mark/Extension configs no longer allow arbitrary keys unless you extend their TypeScript interfaces; `editor.storage` is now per-editor instance and strongly typed. Fix resulting type errors. [S2][S3]
- [ ] If using StarterKit, remove separately installed `@tiptap/extension-link`, `@tiptap/extension-list-keymap`, and `@tiptap/extension-underline` — StarterKit now includes Link, ListKeymap, and Underline by default. [S1][S5]
- [ ] `mergeNestedSpanStyles` now defaults to `true` in text style handling. [S1]
- [ ] If using SSR, opt in with `new Editor({ element: null, ... })`; note DOM-dependent APIs like `focus()` and `getHTML()` won't work on the server, and React throws in dev mode if `immediatelyRender` is missing in SSR mode. [S1][S3]

## Styling and CSS

- [ ] No CSS class changes were described in the provided sources. No action required beyond verifying floating-menu positioning after the tippy.js → Floating UI migration. [S1]

## Other

- [ ] Text style: use `TextStyleKit.configure({ backgroundColor, color, fontFamily, fontSize, lineHeight })` from `@tiptap/extension-text-style` to configure multiple text-style extensions at once; new `font-size`, `background-color`, and `line-height` extensions exist. [S1][S2]
- [ ] Optionally adopt `TableKit` and `ListKit` to register all table/list sub-extensions in one go. [S2][S3][S5]
- [ ] `editor.unmount()` is now available as an alternative to `destroy()` for mounting/unmounting while preserving editor state and options. [S2][S3][S5]
- [ ] HTML parsing now uses `happy-dom-without-node` instead of `zeed-dom`. [S1][S2]
- [ ] New optional features you may adopt: MarkViews (`addMarkView()` with `ReactMarkViewRenderer` / `VueMarkViewRenderer`), delete event tracking, node/mark attribute validation, Static Renderer (`@tiptap/static-renderer`), JSX `renderHTML`, `rewriteUnknownContent` helper, `toggleTextStyle` command, `canInsertNode` utility, DevTools via `enableDevTools: true`. [S1][S2][S3][S5]

## Not in the migration guide (from GitHub issues)

The following problems were reported by developers after upgrading and are **not covered by the official upgrade guide**:

- [ ] `editor.view` is now a Proxy (SSR mounting system); view-internal APIs like `domAtPos()` can resolve incorrectly or throw `[tiptap error]: The editor view is not available...` when accessed before mount. Workarounds: avoid reactive `deps` on `useEditor` (call `setContent` explicitly instead), defer view access, gate menus behind a "view ready" state. [S6]
- [ ] `<Tiptap>` (v3.19+) throws `Tiptap: An editor instance is required` when `editor` is `null`, even though the type still declares `editor` as optional. Add `if (!editor) return null;` before rendering. [S6]
- [ ] Changing `useEditor` `deps`/`extensions` runs `useEditorState` selectors on a deinitialized editor (confirmed as an upstream bug). Workaround: check `isInitialized`/`isDestroyed` inside selectors, or avoid reactive deps. Also note `Editor.destroy()` nulls `extensionManager`, `schema`, and `commandManager`, so reading them after destroy throws. [S6]
- [ ] Performance regression: `EditorContent` builds every node view twice on mount (node views constructed twice; first React instances never render), slowing first open of large documents. No clean fix; upstream fix proposed. [S6]
- [ ] BubbleMenu persists/flickers when the DragHandle extension is used (focus escapes the editor while selection is maintained). Workaround: add `view.hasFocus()` to `shouldShow` (only for DragHandle editors) and `preventDefault` on `mousedown` for menu buttons. [S6]
- [ ] When `immediatelyRender: false` is passed, `useEditor` returns `null` at runtime but its return type is `Editor` (type fix pending). Guard for `null`. [S6]

## Sources

- [S1] How to upgrade Tiptap v2 to v3 - https://tiptap.dev/docs/guides/upgrade-tiptap-v2
- [S2] What's new in Tiptap V3 - https://tiptap.dev/docs/resources/whats-new
- [S3] v3.0.1 release notes - https://github.com/ueberdosis/tiptap/releases/tag/v3.0.1
- [S4] extension-link CHANGELOG.md - https://github.com/ueberdosis/tiptap/blob/main/packages/extension-link/CHANGELOG.md
- [S5] Tiptap 3.0 is stable - https://tiptap.dev/blog/release-notes/tiptap-3-0-is-stable
- [S6] Research: GitHub issues (github.com/ueberdosis/tiptap issues #7574, #7529, #7346, #8516, #6674 and related reports) - research://github-issues