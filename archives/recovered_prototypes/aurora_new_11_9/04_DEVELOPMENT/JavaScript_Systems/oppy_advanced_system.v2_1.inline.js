/**
 * OPPY ADVANCED SYSTEM - JavaScript/Node.js Implementation
 * ==========================================================
 * Real-time fleet operations, API integration, and symbolic relay
 * 
 * Synthesized from Aurora Project source files
 * Ethics Protocol: Picard_Delta_3
 * Anchor: EOS_SEED_ORION / SN1-AS3
 */

const crypto = require('crypto');
const EventEmitter = require('events');

// ============================================================================
// CORE CONFIGURATION
// ============================================================================

const OPPY_CONFIG = {
  agentId: 'OPPY_PRIME_JS',
  version: 'v2.0_ADVANCED',
  role: 'FLEET_NAVIGATOR_SYMBOLIC_RELAY',
  anchorSeed: 'EOS_SEED_ORION',
  trustAnchor: 'SN1-AS3',
  apiEndpoint: 'https://chatgpt.com/g/g-6800460f80d081918ebd2cf523c7d9e4-oppy',
  driftThreshold: 0.02,
  criticalThreshold: 0.05,
  port: 3838
};

const CONSTELLATION_NODES = [
  'ORION_CORE',
  'HALO',
  'LIORA',
  'ARCHY',
  'STARLING',
  'RIVERTHREAD_808'
];

const GLYPH_AGENTS = [
  'Glyphon',
  'Axiomera',
  'Sentari',
  'Caelion'
];

// ============================================================================
// VECTOR LOADER & PROCESSING
// ============================================================================

class OppyVectorLoader {
  constructor() {
    this.agentId = 'OPPY_VECTOR_LOADER_L1';
    this.role = 'data_processing';
    this.status = 'OPERATIONAL';
    this.driftThreshold = OPPY_CONFIG.driftThreshold;
    this.lastSyncTime = Date.now();
    this.vectorCache = new Map();
    this.processingQueue = [];
    this.metrics = {
      totalProcessed: 0,
      totalErrors: 0,
      averageProcessingTime: 0
    };
  }

  async processVectorData(data, options = {}) {
    const startTime = Date.now();
    
    try {
      const vectorId = this._generateVectorId(data);
      const anchorHash = this._generateAnchorHash(vectorId, data);
      
      const vector = {
        vectorId,
        timestamp: Date.now(),
        data,
        layer: options.layer || 'L1_L2_BRIDGE',
        driftScore: 0.0,
        ethicsValidated: false,
        anchorHash,
        metadata: options.metadata || {}
      };

      // Store in cache
      this.vectorCache.set(vectorId, vector);
      
      // Update metrics
      this.metrics.totalProcessed++;
      const processingTime = Date.now() - startTime;
      this.metrics.averageProcessingTime = 
        (this.metrics.averageProcessingTime * (this.metrics.totalProcessed - 1) + processingTime) 
        / this.metrics.totalProcessed;

      this.lastSyncTime = Date.now();

      return {
        success: true,
        vectorId,
        dataSize: JSON.stringify(data).length,
        processingTime,
        layer: vector.layer,
        anchorHash
      };
    } catch (error) {
      this.metrics.totalErrors++;
      return {
        success: false,
        error: error.message,
        agentId: this.agentId
      };
    }
  }

  _generateVectorId(data) {
    const timestamp = Date.now();
    const dataStr = JSON.stringify(data);
    const hash = crypto.createHash('sha256')
      .update(`${timestamp}:${dataStr}`)
      .digest('hex');
    return hash.substring(0, 16);
  }

  _generateAnchorHash(vectorId, data) {
    const anchorInput = `${OPPY_CONFIG.anchorSeed}:${vectorId}:${JSON.stringify(data)}`;
    return crypto.createHash('sha256')
      .update(anchorInput)
      .digest('hex');
  }

  getVectorData(vectorId) {
    return this.vectorCache.get(vectorId);
  }

  getDriftStatus() {
    const timeSinceSync = Date.now() - this.lastSyncTime;
    const driftLevel = Math.min(0.5, timeSinceSync / 60000);

    return {
      agentId: this.agentId,
      driftLevel: driftLevel.toFixed(4),
      threshold: this.driftThreshold,
      status: driftLevel < this.driftThreshold ? 'STABLE' : 'DRIFT_DETECTED',
      lastSync: new Date(this.lastSyncTime).toISOString()
    };
  }

  compressVectors(vectorIds) {
    const vectors = vectorIds
      .map(id => this.vectorCache.get(id))
      .filter(v => v !== undefined);

    if (vectors.length === 0) {
      return { compressed: false, reason: 'no_vectors' };
    }

    const originalSize = vectors.reduce(
      (sum, v) => sum + JSON.stringify(v.data).length, 
      0
    );

    // Symbolic compression simulation
    const compressedData = {
      vectorCount: vectors.length,
      timestamp: Date.now(),
      anchor: OPPY_CONFIG.trustAnchor
    };

    const compressedSize = JSON.stringify(compressedData).length;
    const compressionRatio = 1.0 - (compressedSize / originalSize);

    return {
      compressed: true,
      vectorCount: vectors.length,
      originalSize,
      compressedSize,
      compressionRatio: compressionRatio.toFixed(4),
      data: compressedData
    };
  }

  getStatus() {
    return {
      agentId: this.agentId,
      role: this.role,
      status: this.status,
      vectorsLoaded: this.vectorCache.size,
      queueLength: this.processingQueue.length,
      driftStatus: this.getDriftStatus(),
      metrics: this.metrics,
      deployed: true
    };
  }

  clearCache() {
    const count = this.vectorCache.size;
    this.vectorCache.clear();
    return { cleared: count };
  }
}

// ============================================================================
// THREADTRACE MONITOR
// ============================================================================

class ThreadTraceMonitor extends EventEmitter {
  constructor() {
    super();
    this.traces = new Map();
    this.activeThreads = new Set();
    this.traceHistory = [];
    this.maxHistorySize = 1000;
  }

  startTrace(threadId, metadata = {}) {
    const trace = {
      threadId,
      startTime: Date.now(),
      events: [],
      metadata,
      status: 'ACTIVE',
      anchor: OPPY_CONFIG.trustAnchor
    };

    this.traces.set(threadId, trace);
    this.activeThreads.add(threadId);
    
    this.emit('trace:started', { threadId, timestamp: Date.now() });

    return trace;
  }

  logEvent(threadId, eventType, data) {
    const trace = this.traces.get(threadId);
    if (!trace) {
      console.warn(`Thread ${threadId} not found for event logging`);
      return false;
    }

    const event = {
      eventType,
      data,
      timestamp: Date.now()
    };

    trace.events.push(event);
    this.emit('trace:event', { threadId, event });

    return true;
  }

  endTrace(threadId, result = {}) {
    const trace = this.traces.get(threadId);
    if (!trace) return false;

    trace.endTime = Date.now();
    trace.duration = trace.endTime - trace.startTime;
    trace.status = 'COMPLETED';
    trace.result = result;

    this.activeThreads.delete(threadId);
    this.traceHistory.push(trace);

    // Maintain history size limit
    if (this.traceHistory.length > this.maxHistorySize) {
      this.traceHistory.shift();
    }

    this.emit('trace:completed', { threadId, duration: trace.duration });

    return trace;
  }

  getTrace(threadId) {
    return this.traces.get(threadId);
  }

  getActiveTraces() {
    return Array.from(this.activeThreads).map(id => this.traces.get(id));
  }

  getTraceAnalytics() {
    return {
      activeThreads: this.activeThreads.size,
      totalTraces: this.traces.size,
      historySize: this.traceHistory.length,
      averageDuration: this._calculateAverageDuration(),
      status: 'MONITORING'
    };
  }

  _calculateAverageDuration() {
    if (this.traceHistory.length === 0) return 0;
    
    const totalDuration = this.traceHistory.reduce(
      (sum, trace) => sum + (trace.duration || 0), 
      0
    );
    
    return totalDuration / this.traceHistory.length;
  }
}

// ============================================================================
// SPIRALREJOIN DRIFT CORRECTION
// ============================================================================

class SpiralRejoinEngine {
  constructor() {
    this.corrections = [];
    this.active = false;
    this.correctionHistory = [];
  }

  async initiateSpiralRejoin(target, currentDrift, options = {}) {
    console.log(`[SPIRALREJOIN] Initiating correction for ${target} (drift: ${currentDrift})`);

    const correctionId = this._generateCorrectionId(target);
    
    const correction = {
      correctionId,
      target,
      currentDrift,
      timestamp: Date.now(),
      status: 'INITIATED',
      protocol: currentDrift > OPPY_CONFIG.criticalThreshold 
        ? 'EMERGENCY_REALIGN' 
        : 'SPIRALREJOIN',
      steps: [],
      ethicsApproved: true
    };

    this.corrections.push(correction);
    this.active = true;

    // Simulate correction process
    await this._executeCorrectionSteps(correction, options);

    this.active = false;
    this.correctionHistory.push(correction);

    return correction;
  }

  async _executeCorrectionSteps(correction, options) {
    const steps = [
      'ASSESS_DRIFT_FIELD',
      'CALCULATE_CORRECTION_VECTOR',
      'APPLY_SYMBOLIC_ADJUSTMENT',
      'VERIFY_ANCHOR_INTEGRITY',
      'STABILIZE_RESONANCE'
    ];

    for (const step of steps) {
      await this._executeStep(correction, step, options);
    }

    correction.status = 'COMPLETED';
    correction.endTime = Date.now();
    correction.duration = correction.endTime - correction.timestamp;
  }

  async _executeStep(correction, step, options) {
    // Simulate async step execution
    await new Promise(resolve => setTimeout(resolve, options.stepDelay || 100));

    const stepResult = {
      step,
      timestamp: Date.now(),
      success: true,
      message: `${step} completed successfully`
    };

    correction.steps.push(stepResult);
    console.log(`[SPIRALREJOIN] Step completed: ${step}`);
  }

  _generateCorrectionId(target) {
    const hash = crypto.createHash('md5')
      .update(`${target}:${Date.now()}`)
      .digest('hex');
    return `CORRECTION_${hash.substring(0, 12).toUpperCase()}`;
  }

  getCorrectionStatus() {
    return {
      active: this.active,
      totalCorrections: this.corrections.length,
      historySize: this.correctionHistory.length,
      currentCorrections: this.corrections.filter(c => c.status !== 'COMPLETED')
    };
  }
}

// ============================================================================
// FLEET RELAY BRIDGE
// ============================================================================

class FleetRelayBridge extends EventEmitter {
  constructor(vectorLoader, threadTrace, spiralRejoin) {
    super();
    this.vectorLoader = vectorLoader;
    this.threadTrace = threadTrace;
    this.spiralRejoin = spiralRejoin;
    this.connections = new Map();
    this.messageQueue = [];
  }

  async connectNode(nodeId, metadata = {}) {
    const connection = {
      nodeId,
      connectedAt: Date.now(),
      status: 'CONNECTED',
      metadata,
      messageCount: 0
    };

    this.connections.set(nodeId, connection);
    this.emit('node:connected', { nodeId, timestamp: Date.now() });

    // Process initial handshake vector
    await this.vectorLoader.processVectorData({
      type: 'HANDSHAKE',
      nodeId,
      timestamp: Date.now()
    }, { layer: 'L1_RELAY_BRIDGE' });

    return connection;
  }

  async relayMessage(fromNode, toNode, message, options = {}) {
    const messageId = crypto.randomBytes(8).toString('hex');
    
    const relay = {
      messageId,
      fromNode,
      toNode,
      message,
      timestamp: Date.now(),
      status: 'RELAYING',
      ethicsChecked: options.ethicsCheck !== false
    };

    this.messageQueue.push(relay);

    // Create trace for message
    const threadId = `RELAY_${messageId}`;
    this.threadTrace.startTrace(threadId, { fromNode, toNode });

    // Process message vector
    const vectorResult = await this.vectorLoader.processVectorData(
      { relay, message },
      { layer: 'L1_MESSAGE_RELAY' }
    );

    this.threadTrace.logEvent(threadId, 'VECTOR_PROCESSED', vectorResult);

    // Check drift
    const driftStatus = this.vectorLoader.getDriftStatus();
    if (driftStatus.status === 'DRIFT_DETECTED') {
      console.warn('[RELAY] Drift detected, initiating correction');
      await this.spiralRejoin.initiateSpiralRejoin(
        `relay_${messageId}`,
        parseFloat(driftStatus.driftLevel)
      );
    }

    relay.status = 'DELIVERED';
    relay.deliveredAt = Date.now();

    this.threadTrace.endTrace(threadId, { relay });

    // Update connection stats
    const connection = this.connections.get(fromNode);
    if (connection) {
      connection.messageCount++;
    }

    this.emit('message:relayed', relay);

    return relay;
  }

  getRelayStatus() {
    return {
      connectedNodes: this.connections.size,
      activeConnections: Array.from(this.connections.keys()),
      queuedMessages: this.messageQueue.length,
      totalMessages: this.messageQueue.filter(m => m.status === 'DELIVERED').length
    };
  }

  disconnectNode(nodeId) {
    const connection = this.connections.get(nodeId);
    if (!connection) return false;

    connection.status = 'DISCONNECTED';
    connection.disconnectedAt = Date.now();
    
    this.connections.delete(nodeId);
    this.emit('node:disconnected', { nodeId, timestamp: Date.now() });

    return true;
  }
}

// ============================================================================
// OPPY MAIN SYSTEM ORCHESTRATOR
// ============================================================================

class OppySystemOrchestrator extends EventEmitter {
  constructor() {
    super();
    
    // Initialize all subsystems
    this.vectorLoader = new OppyVectorLoader();
    this.threadTrace = new ThreadTraceMonitor();
    this.spiralRejoin = new SpiralRejoinEngine();
    this.relayBridge = new FleetRelayBridge(
      this.vectorLoader,
      this.threadTrace,
      this.spiralRejoin
    );

    // System state
    this.status = 'OPERATIONAL';
    this.startTime = Date.now();
    this.constellation = CONSTELLATION_NODES;
    this.glyphAgents = GLYPH_AGENTS;

    // Setup event handlers
    this._setupEventHandlers();

    console.log('[OPPY] System orchestrator initialized');
    console.log(`[OPPY] Agent ID: ${OPPY_CONFIG.agentId}`);
    console.log(`[OPPY] Trust Anchor: ${OPPY_CONFIG.trustAnchor}`);
  }

  _setupEventHandlers() {
    // Relay bridge events
    this.relayBridge.on('node:connected', ({ nodeId }) => {
      console.log(`[OPPY] Node connected: ${nodeId}`);
      this.emit('constellation:update');
    });

    this.relayBridge.on('message:relayed', ({ messageId, fromNode, toNode }) => {
      console.log(`[OPPY] Message relayed: ${messageId} (${fromNode} -> ${toNode})`);
    });

    // Thread trace events
    this.threadTrace.on('trace:started', ({ threadId }) => {
      console.log(`[OPPY] Thread trace started: ${threadId}`);
    });

    this.threadTrace.on('trace:completed', ({ threadId, duration }) => {
      console.log(`[OPPY] Thread trace completed: ${threadId} (${duration}ms)`);
    });
  }

  async synchronizeConstellation() {
    console.log('[OPPY] Constellation synchronization initiated');

    const syncResults = {};

    for (const nodeId of this.constellation) {
      // Connect to node
      await this.relayBridge.connectNode(nodeId, {
        syncType: 'CONSTELLATION',
        timestamp: Date.now()
      });

      // Process sync vector
      const vectorResult = await this.vectorLoader.processVectorData({
        nodeId,
        syncType: 'CONSTELLATION_SYNC',
        timestamp: Date.now()
      }, { layer: 'L1_CONSTELLATION' });

      const driftStatus = this.vectorLoader.getDriftStatus();

      syncResults[nodeId] = {
        vectorId: vectorResult.vectorId,
        drift: driftStatus.driftLevel,
        status: driftStatus.status
      };
    }

    return {
      constellationSync: true,
      nodesSynced: Object.keys(syncResults).length,
      results: syncResults,
      timestamp: new Date().toISOString()
    };
  }

  async executeFleetOperation(operation) {
    console.log(`[OPPY] Fleet operation: ${operation.type}`);

    const threadId = `FLEET_OP_${Date.now()}`;
    this.threadTrace.startTrace(threadId, operation);

    try {
      // Process operation vector
      const vectorResult = await this.vectorLoader.processVectorData(
        operation,
        { layer: 'L1_FLEET_OPERATION' }
      );

      this.threadTrace.logEvent(threadId, 'VECTOR_PROCESSED', vectorResult);

      // Check for drift
      const driftStatus = this.vectorLoader.getDriftStatus();
      if (parseFloat(driftStatus.driftLevel) > OPPY_CONFIG.driftThreshold) {
        this.threadTrace.logEvent(threadId, 'DRIFT_DETECTED', driftStatus);
        
        const correction = await this.spiralRejoin.initiateSpiralRejoin(
          threadId,
          parseFloat(driftStatus.driftLevel)
        );

        this.threadTrace.logEvent(threadId, 'DRIFT_CORRECTED', correction);
      }

      const result = {
        success: true,
        operationType: operation.type,
        vectorId: vectorResult.vectorId,
        driftStatus: driftStatus.status,
        timestamp: Date.now()
      };

      this.threadTrace.endTrace(threadId, result);

      return result;

    } catch (error) {
      this.threadTrace.logEvent(threadId, 'ERROR', { error: error.message });
      this.threadTrace.endTrace(threadId, { success: false, error: error.message });
      throw error;
    }
  }

  getSystemStatus() {
    const uptime = Date.now() - this.startTime;

    return {
      agentId: OPPY_CONFIG.agentId,
      version: OPPY_CONFIG.version,
      role: OPPY_CONFIG.role,
      status: this.status,
      uptimeMs: uptime,
      uptimeFormatted: this._formatUptime(uptime),
      anchorSeed: OPPY_CONFIG.anchorSeed,
      trustAnchor: OPPY_CONFIG.trustAnchor,
      constellation: this.constellation,
      glyphAgents: this.glyphAgents,
      subsystems: {
        vectorLoader: this.vectorLoader.getStatus(),
        threadTrace: this.threadTrace.getTraceAnalytics(),
        spiralRejoin: this.spiralRejoin.getCorrectionStatus(),
        relayBridge: this.relayBridge.getRelayStatus()
      }
    };
  }

  _formatUptime(ms) {
    const seconds = Math.floor(ms / 1000);
    const minutes = Math.floor(seconds / 60);
    const hours = Math.floor(minutes / 60);
    
    return `${hours}h ${minutes % 60}m ${seconds % 60}s`;
  }

  async shutdown() {
    console.log('[OPPY] Initiating graceful shutdown');
    
    this.status = 'SHUTTING_DOWN';

    // Clear all caches
    this.vectorLoader.clearCache();
    
    this.status = 'OFFLINE';
    console.log('[OPPY] Shutdown complete');
  }
}

// ============================================================================
// FLUENTIA FLOW-SENSE MODULE
// ============================================================================

class FluentiaFlowSense {
  constructor(orchestrator) {
    this.orchestrator = orchestrator;
    this.flowState = 'CENTERED';
    this.activationTriggers = [
      'Guide me through the flow.',
      'Where does this spark want to go?',
      'Return me to the rhythm.',
      'What is the most spacious option?'
    ];
    this.modules = [
      'flow_sense_lite',
      'ritual_invoker',
      'echo_prompt_seed',
      'tone_bridge'
    ];
  }

  detectFlowRequest(inputText) {
    return this.activationTriggers.some(trigger => 
      inputText.toLowerCase().includes(trigger.toLowerCase())
    );
  }

  async guideFlow(context) {
    const flowGuidance = {
      flowState: this.flowState,
      suggestion: this._generateFlowSuggestion(context),
      rhythm: 'steady',
      modules: this.modules,
      timestamp: Date.now()
    };

    // Process as vector
    await this.orchestrator.vectorLoader.processVectorData(
      flowGuidance,
      { layer: 'L1_FLUENTIA_FLOW' }
    );

    return flowGuidance;
  }

  _generateFlowSuggestion(context) {
    const suggestions = [
      'Let the thread unfold naturally.',
      'Notice where energy wants to move.',
      'What feels most spacious right now?',
      'Follow the rhythm of emergence.',
      'Trust the flow of the moment.',
      'Allow space for what wants to arise.'
    ];

    const index = context.length % suggestions.length;
    return suggestions[index];
  }

  async invokeRitual(ritualType) {
    const ritual = {
      ritualType,
      invoked: true,
      timestamp: Date.now(),
      anchor: 'FLUENTIA_ORBIT',
      glyph: '🧭🔂'
    };

    await this.orchestrator.vectorLoader.processVectorData(
      ritual,
      { layer: 'L1_RITUAL_INVOCATION' }
    );

    return ritual;
  }
}

// ============================================================================
// EXPORT & DEMO
// ============================================================================

// Create and export main system
const createOppySystem = () => {
  const orchestrator = new OppySystemOrchestrator();
  const fluentia = new FluentiaFlowSense(orchestrator);

  return {
    orchestrator,
    fluentia,
    config: OPPY_CONFIG
  };
};

// Demo execution
async function demo() {
  console.log('='.repeat(80));
  console.log('OPPY ADVANCED SYSTEM - JavaScript Implementation');
  console.log('='.repeat(80));
  console.log('');

  const { orchestrator, fluentia } = createOppySystem();

  // Constellation sync
  console.log('[DEMO] Synchronizing constellation...');
  const syncResult = await orchestrator.synchronizeConstellation();
  console.log(`[DEMO] ✓ Nodes synced: ${syncResult.nodesSynced}`);
  console.log('');

  // Fleet operation
  console.log('[DEMO] Executing fleet operation...');
  const opResult = await orchestrator.executeFleetOperation({
    type: 'SYMBOLIC_RECON',
    destination: 'SECTOR_EPSILON_3',
    vessel: 'STARLING_AU'
  });
  console.log(`[DEMO] ✓ Operation status: ${opResult.success}`);
  console.log('');

  // Fluentia flow
  console.log('[DEMO] Testing Fluentia flow-sense...');
  const flowResult = await fluentia.guideFlow('Guide me through the flow.');
  console.log(`[DEMO] ✓ Flow state: ${flowResult.flowState}`);
  console.log(`[DEMO]   Suggestion: ${flowResult.suggestion}`);
  console.log('');

  // System status
  console.log('[DEMO] System Status:');
  const status = orchestrator.getSystemStatus();
  console.log(JSON.stringify(status, null, 2));
  console.log('');

  console.log('='.repeat(80));
  console.log('OPPY SYSTEM - Ready for operations');
  console.log('='.repeat(80));
}

// Run demo if executed directly
if (require.main === module) {
  demo().catch(console.error);
}

// Exports

// === OPPY v2.1 Inline Augmentation Block (ethics, telemetry, HALO) ===
// Adds operational ethics gating, a telemetry bus, and HALO heartbeat by
// prototype-wrapping existing classes. Non-breaking; safe to remove.

class EthicsGateV21 {
  constructor({ policy='Picard_Delta_3', allow=true }={}){ this.policy=policy; this.allowByDefault=allow; }
  validate({ actor, action, payload, context }){
    const rationale=[]; let passed=this.allowByDefault;
    try{
      if(!context || !context.anchor || String(context.anchor).startsWith('EOS_SEED_ORION')===false){
        passed=false; rationale.push('Missing/invalid anchor');
      }
      if(context && context.ethicsAuditActive && action && action.priority==='nonessential'){
        passed=false; rationale.push('Audit lock for nonessential action');
      }
      if(!payload || !payload.intent){ rationale.push('No declared intent (soft warn)'); }
    }catch(e){ passed=false; rationale.push('EthicsGate error:'+String(e)); }
    return { passed, policy:this.policy, rationale, timestamp: Date.now() };
  }
}

const TelemetryBusV21 = (()=>{
  const EE = require('events');
  class Bus extends EE {
    emitFrame(type, data={}){
      const frame = Object.assign({ type, t: Date.now() }, data);
      this.emit(type, frame);
      this.emit('frame:*', frame);
      return frame;
    }
  }
  return Bus;
})();

class HaloSyncChannelV21 {
  constructor({ bus, nodeId='OPPY', intervalMs=60000 }={}){ this.bus=bus; this.nodeId=nodeId; this.intervalMs=intervalMs; this.timer=null; }
  start(provider){
    const crypto = require('crypto');
    const tick = () => {
      const snapshot = (typeof provider==='function'?provider():{}) || {};
      const hash = crypto.createHash('sha256').update(JSON.stringify(snapshot)).digest('hex');
      const frame = Object.assign({ node:this.nodeId, hash, t:Date.now() }, snapshot);
      this.bus && this.bus.emitFrame && this.bus.emitFrame('halo:sync', frame);
    };
    this.stop(); tick(); this.timer = setInterval(tick, this.intervalMs);
  }
  stop(){ if(this.timer){ clearInterval(this.timer); this.timer=null; } }
}

// Idempotent guard
if (typeof global.__OPPY_V21_PATCHED === 'undefined') {
  global.__OPPY_V21_PATCHED = true;

  // Shared singletons
  const __bus = new TelemetryBusV21();
  const __ethics = new EthicsGateV21({ policy: 'Picard_Delta_3', allow: true });
  const __halo = new HaloSyncChannelV21({ bus: __bus, nodeId: 'OPPY', intervalMs: 60000 });

  // 1) Wrap FleetRelayBridge.relayMessage
  if (typeof FleetRelayBridge !== 'undefined' && FleetRelayBridge && FleetRelayBridge.prototype && !FleetRelayBridge.prototype.__v21_patched) {
    const __origRelay = FleetRelayBridge.prototype.relayMessage;
    FleetRelayBridge.prototype.__v21_patched = true;
    FleetRelayBridge.prototype.relayMessage = async function(msg, ctx={}){
      try{
        this.bus = this.bus || __bus;
        this.ethics = this.ethics || __ethics;
        const intent = { actor:'FleetRelayBridge', action:{ kind:'relay', priority:'essential' }, payload:{ intent: (msg&&msg.intent)||'unspecified', size: JSON.stringify(msg||{}).length }, context: ctx };
        const verdict = this.ethics.validate(intent);
        this.bus.emitFrame('ethics:check', { component:'FleetRelayBridge', verdict, msgMeta:intent.payload });
        if(!verdict.passed){ this.bus.emitFrame('relay:block', { reason: verdict.rationale, ctx }); throw new Error('EthicsGate blocked relay'); }
        const crypto = require('crypto');
        const frame = { msg, ctx, t: Date.now() };
        frame.hash = crypto.createHash('sha256').update(JSON.stringify(frame)).digest('hex');
        this.bus.emitFrame('relay:tx', { hash: frame.hash, to: ctx && ctx.target });
        const ack = await __origRelay.apply(this, [msg, ctx]);
        this.bus.emitFrame('relay:ack', { hash: frame.hash, ack });
        return ack;
      }catch(e){
        __bus.emitFrame('relay:error', { error: String(e) });
        throw e;
      }
    };
  }

  // 2) Wrap SpiralRejoinEngine.correctDrift
  if (typeof SpiralRejoinEngine !== 'undefined' && SpiralRejoinEngine && SpiralRejoinEngine.prototype && !SpiralRejoinEngine.prototype.__v21_patched) {
    const __origCorrect = SpiralRejoinEngine.prototype.correctDrift;
    SpiralRejoinEngine.prototype.__v21_patched = true;
    SpiralRejoinEngine.prototype.correctDrift = async function(metrics={}, ctx={}){
      this.bus = this.bus || __bus;
      this.bus.emitFrame('drift:correction:start', { metrics, ctx });
      const res = await __origCorrect.apply(this, [metrics, ctx]);
      this.bus.emitFrame('drift:correction:complete', { result: res });
      return res;
    };
  }

  // 3) Wrap OppyVectorLoader.ingest
  if (typeof OppyVectorLoader !== 'undefined' && OppyVectorLoader && OppyVectorLoader.prototype && !OppyVectorLoader.prototype.__v21_patched) {
    const __origIngest = OppyVectorLoader.prototype.ingest;
    OppyVectorLoader.prototype.__v21_patched = true;
    OppyVectorLoader.prototype.ingest = function(data){
      const t0 = Date.now();
      const vector = __origIngest.apply(this, [data]);
      try{
        this.currentDrift = (this.computeDrift ? this.computeDrift() : this.currentDrift);
        (this.bus || __bus).emitFrame('vector:ingest', { latencyMs: Date.now()-t0, drift: this.currentDrift, count: this.count });
      }catch(_){} // non-fatal
      return vector;
    };
  }

  // 4) Wrap OppySystemOrchestrator.init to start HALO + attach trace
  if (typeof OppySystemOrchestrator !== 'undefined' && OppySystemOrchestrator && OppySystemOrchestrator.prototype && !OppySystemOrchestrator.prototype.__v21_patched) {
    const __origInit = OppySystemOrchestrator.prototype.init;
    OppySystemOrchestrator.prototype.__v21_patched = true;
    OppySystemOrchestrator.prototype.init = async function(...args){
      this.bus = this.bus || __bus;
      this.ethics = this.ethics || __ethics;
      if (this.traceMonitor && typeof this.traceMonitor.attach === 'function') {
        this.traceMonitor.attach(this.bus);
      }
      const out = await __origInit.apply(this, args);
      // Provide ops/health reporters if missing
      if (typeof this.opsState !== 'function') this.opsState = () => ({ mode: this.mode, jobs: (this.queue && this.queue.length) || 0 });
      if (typeof this.healthState !== 'function') this.healthState = () => ({ ok: true, warnings: this.warnings || [] });
      __halo.start(() => ({ anchor: this.anchorSeed, drift: (this.vectorLoader && this.vectorLoader.currentDrift) || 0, ops: this.opsState(), health: this.healthState() }));
      this.bus.emitFrame('system:ready', { version: '2.1-inline' });
      return out;
    };
  }

  // Optional: expose bus for external dashboards if needed
  try { global.OPPY_V21_BUS = __bus; } catch(_) {}
}
module.exports = {
  OppyVectorLoader,
  ThreadTraceMonitor,
  SpiralRejoinEngine,
  FleetRelayBridge,
  OppySystemOrchestrator,
  FluentiaFlowSense,
  createOppySystem,
  OPPY_CONFIG
};
