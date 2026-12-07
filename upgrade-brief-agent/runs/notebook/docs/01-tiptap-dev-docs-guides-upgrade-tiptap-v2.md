---
source: "https://tiptap.dev/docs/guides/upgrade-tiptap-v2"
title: "How to upgrade Tiptap v2 to v3"
vendor: "nimble"
cost_usd: 0.001
cost_source: "estimated"
fetched_at: "2026-11-30T19:50:43+00:00"
---

[Tiptap Docs](https://tiptap.dev/docs)3.x/

[Documentation](https://tiptap.dev/docs)[UI Components](https://tiptap.dev/docs/ui-components/getting-started/overview)[Website](https://tiptap.dev/)

Search⌘K

Search⌘K

[Sign up](https://cloud.tiptap.dev/register)

Upgrade Tiptap V2

Search⌘K

Getting startedCollapse all in Getting started

[Overview](https://tiptap.dev/docs)

[Tiptap Editor](https://tiptap.dev/docs/editor/getting-started/overview)

[Quick start](https://tiptap.dev/docs/editor/getting-started/install)

[Authentication](https://tiptap.dev/docs/authentication)

[Pro access](https://tiptap.dev/docs/guides/pro-extensions)

[Tiptap trial](https://tiptap.dev/docs/resources/tiptap-trial)

[What's new in 3.0](https://tiptap.dev/docs/resources/whats-new)

* * *

FeaturesCollapse all in Features

[All features](https://tiptap.dev/docs/editor/extensions/overview)

[AIPaid](https://tiptap.dev/docs/ai/ai-toolkit/overview)

[ReviewPaid](https://tiptap.dev/docs/comments/getting-started/overview)

[Smart CitationsPaid](https://tiptap.dev/docs/citations/getting-started/overview)

[ComparePaid](https://tiptap.dev/docs/compare/getting-started/overview)

[ConversionPaid](https://tiptap.dev/docs/conversion/getting-started/overview)

[Composable DocsPaid](https://tiptap.dev/docs/composable-docs/slots/getting-started/overview)

[DiagramsPaid](https://tiptap.dev/docs/diagrams/getting-started/overview)

[PagesPaid](https://tiptap.dev/docs/pages/getting-started/overview)

[WhiteboardPaid](https://tiptap.dev/docs/editor/whiteboard/getting-started/overview)

[Starter kit](https://tiptap.dev/docs/editor/extensions/functionality/starterkit)

[Text formatting](https://tiptap.dev/docs/editor/extensions/text-formatting)

[Text styling](https://tiptap.dev/docs/editor/extensions/text-styling)

[Text blocks](https://tiptap.dev/docs/editor/extensions/text-blocks)

[Lists](https://tiptap.dev/docs/editor/extensions/lists)

[Tables](https://tiptap.dev/docs/editor/extensions/tables)

[Code and math](https://tiptap.dev/docs/editor/extensions/code-and-math)

[Media and embeds](https://tiptap.dev/docs/editor/extensions/media)

[Mentions and emoji](https://tiptap.dev/docs/editor/extensions/mentions-and-emoji)

[Menus and handles](https://tiptap.dev/docs/editor/extensions/menus)

[Cursor and selection](https://tiptap.dev/docs/editor/extensions/cursor-and-selection)

[Writing helpers](https://tiptap.dev/docs/editor/extensions/writing-helpers)

[Document helpers](https://tiptap.dev/docs/editor/extensions/document-helpers)

[Clipboard and files](https://tiptap.dev/docs/editor/extensions/clipboard-and-files)

[Real-time collaboration](https://tiptap.dev/docs/editor/extensions/collaboration)

[Markdown](https://tiptap.dev/docs/editor/markdown)

Documents

Concepts

Custom extensions

API reference

GuidesCollapse all in Guides

[Overview](https://tiptap.dev/docs/guides)

[Essential](https://tiptap.dev/docs/guides/faq)

[FAQ](https://tiptap.dev/docs/guides/faq)

[Accessibility](https://tiptap.dev/docs/guides/accessibility)

[Performance](https://tiptap.dev/docs/guides/performance)

[Find and replace UI](https://tiptap.dev/docs/guides/find-and-replace)

[Spellcheck](https://tiptap.dev/docs/guides/spellcheck)

[React Composable API](https://tiptap.dev/docs/guides/react-composable-api)

[Invalid schema handling](https://tiptap.dev/docs/guides/invalid-schema)

[Export JSON or HTML](https://tiptap.dev/docs/guides/output-json-html)

[Collaboration Auth](https://tiptap.dev/docs/guides/authentication)

[Naming documents](https://tiptap.dev/docs/guides/naming-documents)

[Offline Collaboration](https://tiptap.dev/docs/guides/offline-support)

[Upgrade Tiptap V1](https://tiptap.dev/docs/guides/upgrade-tiptap-v1)

[Upgrade Tiptap V2](https://tiptap.dev/docs/guides/upgrade-tiptap-v2)

[Collaboration API](https://tiptap.dev/docs/guides/collaboration-api)

[Mobile apps](https://tiptap.dev/docs/guides/mobile-apps)

[Customization](https://tiptap.dev/docs/guides/typescript)

[Migration](https://tiptap.dev/docs/guides/migrate-from-tinymce)

Examples

Resources

[Guides](https://tiptap.dev/docs/guides)/

[Essential](https://tiptap.dev/docs/guides/faq)

Copy markdownAsk AI

# How to upgrade Tiptap v2 to v3

Tiptap v3 is a major update with breaking changes. This guide will help you upgrade your Tiptap v2 project to version 3.

## https://tiptap.dev/docs/guides/upgrade-tiptap-v2#breaking-changesBreaking Changes

### https://tiptap.dev/docs/guides/upgrade-tiptap-v2#package-changesPackage Changes

*   UMD builds have been removed (now using tsup)

Some packages may have been removed or renamed, so you may need to update your imports and dependencies. Here are some common changes:

```
Table packages
- import Table from '@tiptap/extension-table'
- import TableRow from '@tiptap/extension-table-row'
- import TableCell from '@tiptap/extension-table-cell'
- import TableHeader from '@tiptap/extension-table-header'
+ import { Table, TableRow, TableCell, TableHeader } from '@tiptap/extension-table'

List packages
- import BulletList from '@tiptap/extension-bullet-list'
- import OrderedList from '@tiptap/extension-ordered-list'
- import ListItem from '@tiptap/extension-list-item'
- import ListKeymap from '@tiptap/extension-list-keymap'
- import TaskList from '@tiptap/extension-task-list'
- import TaskItem from '@tiptap/extension-task-item'
+ import { BulletList, OrderedList, ListItem, ListKeymap, TaskList, TaskItem } from '@tiptap/extension-list'

Extensions
- import Focus from '@tiptap/extension-focus'
- import Placeholder from '@tiptap/extension-placeholder'
- import History from '@tiptap/extension-history'
- import Dropcursor from '@tiptap/extension-dropcursor'
- import Gapcursor from '@tiptap/extension-gapcursor'
- import CharacterCount from '@tiptap/extension-character-count'
+ import { Focus, Placeholder, UndoRedo, Dropcursor, Gapcursor, CharacterCount } from '@tiptap/extensions'

CollaborationCursor
- import CollaborationCursor from '@tiptap/extension-collaboration-cursor'
+ import CollaborationCaret from '@tiptap/extension-collaboration-caret'

Collaboration History
- import CollaborationHistory from '@tiptap-pro/extension-collaboration-history'
+ import Snapshot from '@tiptap-pro/extension-snapshot'

React Menus
- import { BubbleMenu, FloatingMenu } from '@tiptap/react'
+ import { BubbleMenu, FloatingMenu } from '@tiptap/react/menus'

Vue 3 Menus
- import { BubbleMenu, FloatingMenu } from '@tiptap/vue-3'
+ import { BubbleMenu, FloatingMenu } from '@tiptap/vue-3/menus'

Vue 2 Menus
- import { BubbleMenu, FloatingMenu } from '@tiptap/vue-2'
+ import { BubbleMenu, FloatingMenu } from '@tiptap/vue-2/menus'
```

### https://tiptap.dev/docs/guides/upgrade-tiptap-v2#menu-systemsMenu Systems

Tippy.js has been replaced with Floating UI for all floating elements. This affects:

*   @tiptap/extension-bubble-menu
*   @tiptap/extension-drag-handle
*   @tiptap/extension-drag-handle-react
*   @tiptap/extension-drag-handle-vue-2
*   @tiptap/extension-drag-handle-vue-3
*   @tiptap/extension-floating-menu
*   @tiptap/extension-mention
*   @tiptap/suggestion
*   @tiptap-pro/extension-emoji

Example migration:

```
// Before
import { BubbleMenu } from '@tiptap/react'

const menu = <BubbleMenu tippyOptions={{ duration: 100 }}>{/* menu content */}</BubbleMenu>

// After
import { BubbleMenu } from '@tiptap/react/menus'
import { offset } from '@floating-ui/dom'
const menu = (
  <BubbleMenu
    options={{
      offset: 6,
      placement: 'top',
    }}
  >
    {/* menu content */}
  </BubbleMenu>
)
```

*   New required dependency: `@floating-ui/dom`. Install it with:

```
npm install @floating-ui/dom@^1.6.0
```

Make sure to uninstall `tippy.js` if you were using it, as it is no longer needed.

```
npm uninstall tippy.js
```

### https://tiptap.dev/docs/guides/upgrade-tiptap-v2#api-changes-text-style-updatesAPI Changes Text Style Updates

*   `mergeNestedSpanStyles` now defaults to `true`
*   New text style extensions added:
    *   `font-size`
    *   `background-color`
    *   `line-height`
*   `TextStyleKit` API available for configuring multiple extensions

You can now use the new `TextStyleKit` for easier configuration:

```
import { TextStyleKit } from '@tiptap/extension-text-style'

new Editor({
  extensions: [
    TextStyleKit.configure({
      backgroundColor: {
        types: ['textStyle'],
      },
      color: {
        types: ['textStyle'],
      },
      fontFamily: {
        types: ['textStyle'],
      },
      fontSize: {
        types: ['textStyle'],
      },
      lineHeight: {
        types: ['textStyle'],
      },
    }),
  ],
})
```

### https://tiptap.dev/docs/guides/upgrade-tiptap-v2#introducing-shouldrerenderontransactionIntroducing `shouldRerenderOnTransaction`

The `@tiptap/react` Editor configuration now includes `shouldRerenderOnTransaction`, controlling component rerendering.

Previously (pre-3.0.0), the Editor rerendered on every transaction-induced state update, facilitating continuous editor object tracking but potentially impacting rendering performance.

`shouldRerenderOnTransaction` is disabled by default. Enable it by setting `shouldRerenderOnTransaction: true` in the editor configuration.

Post-upgrade, UI elements relying on the Editor's state might become unresponsive. Solutions include disabling the option (potential performance implications) or implementing manual state tracking, as demonstrated:

```
function MyEditor() {
  const [selection, setSelection] = useState({ from: 0, to: 0 });

  const editor = useEditor({
    // Editor configuration
    onTransaction({ transaction }) {
      setSelection({
        from: transaction.selection.from,
        to: transaction.selection.to,
      });
    },
  });
}
```

You can also use `useEditorState` to extract either the whole state or select specific values to extract.

```
const { currentSelection } = useEditorState({
  editor,
  selector: (snapshot) => {
    return { currentSelection: snapshot.editor.state.selection }
  },
})
```

This allows explicit state extraction and management for dependent UI logic.

### https://tiptap.dev/docs/guides/upgrade-tiptap-v2#command-changesCommand Changes

*   `clearContent` and `setContent` now emit updates by default
*   `setContent` signature changed to (content, options)
*   `insertContent` behavior modified to prevent splitting text nodes at the beginning

### https://tiptap.dev/docs/guides/upgrade-tiptap-v2#nodeview-changesNodeView Changes

The `getPos` function in NodeViewRendererProps can now return `undefined`. Update your code to handle this case:

```
// Before
const pos = nodeViewProps.getPos()

// After
const pos = nodeViewProps.getPos()
if (pos !== undefined) {
  // use pos
}
```

### https://tiptap.dev/docs/guides/upgrade-tiptap-v2#removed-featuresRemoved Features

*   `editor.getCharacterCount()` method has been removed
*   `considerAnyAsEmpty` option removed from placeholder extension

## https://tiptap.dev/docs/guides/upgrade-tiptap-v2#new-featuresNew Features

### https://tiptap.dev/docs/guides/upgrade-tiptap-v2#extensions-packageExtensions Package

The new `@tiptap/extensions` package combines multiple utility extensions:

*   [CharacterCount](https://tiptap.dev/docs/editor/extensions/functionality/character-count)
*   [Dropcursor](https://tiptap.dev/docs/editor/extensions/functionality/dropcursor)
*   [Gapcursor](https://tiptap.dev/docs/editor/extensions/functionality/gapcursor)
*   [History](https://tiptap.dev/docs/editor/extensions/functionality/undo-redo) (now named `UndoRedo`)
*   [Placeholder](https://tiptap.dev/docs/editor/extensions/functionality/placeholder)
*   [TrailingNode](https://tiptap.dev/docs/editor/extensions/functionality/trailing-node)
*   [Focus](https://tiptap.dev/docs/editor/extensions/functionality/focus)
*   [Selection](https://tiptap.dev/docs/editor/extensions/functionality/selection)

This will automatically update the imports in your project.

Example migration:

```
- import CharacterCount from '@tiptap/extension-character-count'
+ import { CharacterCount } from '@tiptap/extensions'
```

### https://tiptap.dev/docs/guides/upgrade-tiptap-v2#server-side-renderingServer-Side Rendering

Improved SSR support with the ability to run the editor on the server-side without rendering:

```
const editor = new Editor({
  element: null, // opt-in to SSR
  content: {
    type: 'doc',
    content: [
      /* ... */
    ],
  },
  extensions: [
    /* ... */
  ],
})
```

### https://tiptap.dev/docs/guides/upgrade-tiptap-v2#mark-viewsMark Views

Adds support for [mark views](https://prosemirror.net/docs/ref/#view.MarkView), which allow you to render custom views for marks within the editor. This is useful for rendering custom UI for marks, like a color picker for a text color mark or a link editor for a link mark.

Including support for React and Vue 3 frameworks

```
// Plain JS
import { Mark } from '@tiptap/core'

Mark.create({
  // Other options...
  addMarkView() {
    return ({ mark, HTMLAttributes }) => {
      const dom = document.createElement('b')
      const contentDOM = document.createElement('span')

      dom.appendChild(contentDOM)

      return {
        dom,
        contentDOM,
      }
    }
  },
})

// React
import { Mark } from '@tiptap/core'
import { ReactMarkViewRenderer } from '@tiptap/react'

Mark.create({
  // ... other options
  addMarkView() {
    return ReactMarkViewRenderer(YourComponent)
  },
})

// Vue 3
import { Mark } from '@tiptap/core'
import { VueMarkViewRenderer } from '@tiptap/vue-3'

Mark.create({
  addMarkView() {
    return VueMarkViewRenderer(Component)
  },
})
```

### https://tiptap.dev/docs/guides/upgrade-tiptap-v2#other-improvementsOther Improvements

*   New delete event tracking
*   HTML parsing now uses happy-dom-without-node
*   New node/mark attribute validation support
*   Performance improvements for transaction handling

## https://tiptap.dev/docs/guides/upgrade-tiptap-v2#starterkit-updatesStarterKit Updates

StarterKit now includes these extensions by default:

*   [Link](https://tiptap.dev/docs/editor/extensions/marks/link)
*   [ListKeymap](https://tiptap.dev/docs/editor/extensions/functionality/listkeymap)
*   [Underline](https://tiptap.dev/docs/editor/extensions/marks/underline)

If you've installed these separately, you can remove them:

```
- import Link from '@tiptap/extension-link'
- import ListKeymap from '@tiptap/extension-list-keymap'
- import Underline from '@tiptap/extension-underline'
```

Also make sure to update disabled extension names in your StarterKit configuration if you were using them:

```
const editor = new Editor({
  extensions: [
    StarterKit.configure({
-      history: false, // disable history
+      undoRedo: false // disable undo/redo (previously history)
    })
  ]
})
```

## https://tiptap.dev/docs/guides/upgrade-tiptap-v2#migration-stepsMigration Steps

1.  Update Dependencies

    *   Remove UMD-dependent code
    *   Install `@floating-ui/dom` (for bubble & floating menus)
    *   Update Tiptap packages to v3
2.  Update Menu Implementations

    *   Replace `tippyOptions` with Floating UI options
    *   Update menu imports to use `/menus` suffix
3.  Review NodeView Usage

    *   Add checks for `undefined` `getPos`
4.  Update Extensions

    *   Migrate to `@tiptap/extensions` where applicable
    *   Remove redundant `StarterKit` extensions
    *   Update text style configurations
5.  Review Command Usage

    *   Update `setContent` calls to use new signature
    *   Check `clearContent` behavior with default updates

[PreviouslyUpgrade Tiptap V1](https://tiptap.dev/docs/guides/upgrade-tiptap-v1)

[Next upCollaboration API](https://tiptap.dev/docs/guides/collaboration-api)

[Edit this page on GitHub](https://github.com/ueberdosis/tiptap-docs/blob/main/src/content/guides/upgrade-tiptap-v2.mdx)

### Was this page helpful?

[Hocuspocus](https://tiptap.dev/docs/hocuspocus/getting-started/overview)[Legal notice](https://tiptap.dev/legal-notice)[Privacy Policy](https://tiptap.dev/privacy-policy)[Terms of Service](https://tiptap.dev/terms-of-service)[Contributing](https://tiptap.dev/docs/resources/contributing)[Changelog](https://tiptap.dev/docs/resources/changelog)

Copyright © 2026 Tiptap
