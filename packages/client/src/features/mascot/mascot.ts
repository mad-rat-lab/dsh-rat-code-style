import { MASCOT_CRAB, MASCOT_SCOPE_ALL } from '../../constants'
import { readPrefs, resolveMascot } from '../../core/prefs'
import { createMascotCrab } from './crab'
import type { HostContext } from '@dsh-claude-style/engine/host'
import type { FeatureUi } from '../../core/feature'
import type manifest from './mascot.manifest'

/**
 * The mascot on the composer: the rat (crab.ts), played by the agent's state
 * (mascot-player.ts). The mascot preference puts him out or away, and the "where
 * it appears" preference keeps him to the home page or lets him into conversations.
 */
export function install(ctx: HostContext, ui: FeatureUi<typeof manifest>) {
  const crab = createMascotCrab(ctx, ui)

  function sync() {
    const prefs = readPrefs()
    const mascot = resolveMascot(prefs)
    const conversation = prefs.mascotScope === MASCOT_SCOPE_ALL
    if (mascot === MASCOT_CRAB) crab.sync(conversation)
    else crab.release()
  }

  function onActivity() {
    crab.onActivity()
  }

  ui.mascot = { sync, onActivity, skipOnContentOnly: true }

  return () => {
    crab.dispose()
    delete ui.mascot
  }
}
