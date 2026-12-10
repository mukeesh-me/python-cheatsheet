import { h } from 'vue'
import { inBrowser, type Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import DocLink from './components/DocLink.vue'
import NotFound from './components/NotFound.vue'
import PageGrid from './components/PageGrid.vue'
import SinceBadge from './components/SinceBadge.vue'
import StdlibFilter from './components/StdlibFilter.vue'
import { installPyconCopyHandler } from './copy-handler'
import './styles/custom.css'

export default {
  extends: DefaultTheme,
  Layout: () => h(DefaultTheme.Layout, null, { 'not-found': () => h(NotFound) }),
  enhanceApp({ app }) {
    app.component('DocLink', DocLink)
    app.component('SinceBadge', SinceBadge)
    app.component('PageGrid', PageGrid)
    app.component('StdlibFilter', StdlibFilter)
    if (inBrowser) installPyconCopyHandler()
  },
} satisfies Theme
