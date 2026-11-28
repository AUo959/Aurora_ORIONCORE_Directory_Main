// THREADCORE_v3.6_macrodrift_plus.d.ts

export interface ThreadCoreConfig {
  augmentation: string;
  version: string;
  role: string;
  priority: string;
  threadcore_directives: string[];
  alias_generation: {
    mode: "dynamic" | "format";
    format: string;
    max_length: number;
    ensure_unique: boolean;
  };
  symbolic_drift_max: number;
  drift_alert_level: "green" | "yellow" | "red";
  auto_anchor_propagation: {
    enabled: boolean;
    retry_limit: number;
    fallback_to_seed: boolean;
  };
  threadreflect: {
    snapshot_fields: Record<string, boolean>;
    driftlog: {
      active: boolean;
      inject_if_missing: boolean;
      auto_return_suggestion: boolean;
      message: string;
    };
  };
  glyph_agents: { name: string; role: string }[];
  glyph_resonance_layer: string;
  beacon_contact: { activate: boolean; mode: string; targets: string[] };
  threadcore_chain_integrity: {
    hash_check_interval: string;
    delta_lock: number;
    rollback_available: boolean;
    resync_if_missing: boolean;
  };
  interoperation_matrix: {
    compatible_with: string[];
    legacy_warning_mode: string;
    auto_bridge_mode: boolean;
  };
  anchor_seed: string;
  ethics_protocol: string;
  symbolic_statement: string;
}

export interface ThreadMetadata {
  topic?: string;
  purpose?: string;
  role?: string;
  node?: string;
  version?: string;
  threadcore_version?: string;
  symbolic_statement?: string;
  symbolic_tagline?: string;
  glyph_agents?: string[];
  anchor_hash?: string;
  thread_hash?: string;
  hash?: string;
  capsule_id?: string;
  sidebar_alias_template?: string;
  [key: string]: unknown;
}

export interface ThreadObject {
  sidebar_alias?: string;
  [key: string]: unknown;
}

export const THREADCORE: ThreadCoreConfig;

export function generateSidebarAlias(
  metadata?: ThreadMetadata,
  usedAliases?: Set<string>
): string;

export function embedAliasIntoThread<T extends ThreadObject>(
  thread: T,
  metadata?: ThreadMetadata,
  usedAliases?: Set<string>
): T;

declare const _default: {
  THREADCORE: ThreadCoreConfig;
  generateSidebarAlias: typeof generateSidebarAlias;
  embedAliasIntoThread: typeof embedAliasIntoThread;
};
export default _default;
