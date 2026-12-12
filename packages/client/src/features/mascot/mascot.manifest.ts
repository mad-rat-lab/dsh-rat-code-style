import { MASCOT_BRAND, MASCOT_CRAB } from '../../constants'
import type { FeatureManifest } from '../../core/feature'

export default {
  id: 'mascot',
  order: 40,
  load: 'deferred',
  reads: ['composer', 'contextStats', 'model'],
  contracts: ['chat.think-running', 'composer.fallback-panel', 'composer.seat', 'composer.stack', 'conversation.session', 'conversation.session-attribute'],
  pref: 'mascot',
  prefValues: [MASCOT_BRAND, MASCOT_CRAB],
  stylesheets: [
    { file: 'mascot-frame.css', rank: 345 },
    { file: 'mascot-preview.css', rank: 346 },
    { file: 'crab.css', rank: 350 },
    { file: 'mascot-bubble.css', rank: 367 },
  ],
  settingsRows: [{
    tab: 'appearance',
    rank: 30,
    pref: 'mascot',
    title: 'mascotTitle',
    desc: 'mascotDesc',
    asideControl: 'mascot-toggle',
    control: 'mascot-picker',
  }, {
    // It belongs to the mascot switch above it.
    tab: 'appearance',
    rank: 40,
    pref: 'mascotScope',
    parent: 'mascot',
    title: 'mascotScopeTitle',
    choiceLabels: { home: 'mascotScopeHome', all: 'mascotScopeAll' },
  }],
  cases: ['crab-states', 'hero', 'studio']
} satisfies FeatureManifest
