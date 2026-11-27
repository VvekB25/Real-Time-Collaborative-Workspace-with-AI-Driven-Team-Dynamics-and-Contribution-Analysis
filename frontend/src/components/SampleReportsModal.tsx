import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { apiFetch } from '../utils/api';
import '../styles/SampleReportsModal.css';

export interface SampleScenario {
  id: string;
  sessionId: string;
  title: string;
  topic: string;
  archetype: string;
  tagline: string;
  businessTakeaway: string;
  badgeColor: string;
  participantCount: number;
  messageCount: number;
  overallScore: number;
  scoreLabel: string;
  equity: number;
  explorationScore: number;
  networkDensity: number;
  stuckCount: number;
  participants: string[];
}

// Built-in verified fallback so modal displays instantly even without network
const STATIC_SCENARIOS: SampleScenario[] = [
  {
    id: 'sample-balanced',
    sessionId: '660000000000000000000001',
    title: 'High-Performing Balanced Team',
    topic: 'E-Commerce Incident Response: 50K Concurrency DB Pool Exhaustion',
    archetype: '🏆 Balanced & Collaborative',
    tagline: 'High equity, shared leadership, and continuous constructive idea synthesis.',
    businessTakeaway: 'Demonstrates optimal collective intelligence. All 4 engineers contribute evenly, build on ideas, and converge smoothly without prolonged deadlocks.',
    badgeColor: '#10b981',
    participantCount: 4,
    messageCount: 36,
    overallScore: 0.865,
    scoreLabel: 'Excellent',
    equity: 1.0,
    explorationScore: 0.865,
    networkDensity: 0.92,
    stuckCount: 0,
    participants: ['Alice', 'Bob', 'Carol', 'Dave']
  },
  {
    id: 'sample-exploratory',
    sessionId: '660000000000000000000002',
    title: 'Creative Exploration & Ideation',
    topic: 'Web Performance Architecture: 8s to <2s Load Time Transformation',
    archetype: '💡 Divergent & Exploratory',
    tagline: 'Rapid concept branching across multiple technical domains.',
    businessTakeaway: 'Highlights semantic clustering power. CollabLens maps 5 separate topic domains (bundle splitting, DB indexes, CDN caching, SSR) with high exploration score.',
    badgeColor: '#3b82f6',
    participantCount: 4,
    messageCount: 38,
    overallScore: 0.851,
    scoreLabel: 'Excellent',
    equity: 0.974,
    explorationScore: 0.811,
    networkDensity: 1.0,
    stuckCount: 1,
    participants: ['Zara', 'Vik', 'Maya', 'Arjun']
  },
  {
    id: 'sample-dominant',
    sessionId: '660000000000000000000003',
    title: 'Dominant Participant Imbalance',
    topic: 'Food Delivery Platform Multi-Tenant REST API Design',
    archetype: '⚠️ Discussion Monopoly & Low Equity',
    tagline: 'Single participant monopolizes conversation, lowering psychological safety.',
    businessTakeaway: 'Flags critical team failure mode. Raj accounts for >60% of dialogue; CollabLens quantifies the low Gini equity (55%) and hub-and-spoke isolation of other members.',
    badgeColor: '#f59e0b',
    participantCount: 4,
    messageCount: 32,
    overallScore: 0.683,
    scoreLabel: 'Good',
    equity: 0.547,
    explorationScore: 0.582,
    networkDensity: 0.75,
    stuckCount: 0,
    participants: ['Raj (Dominant)', 'Meera', 'Anil', 'Priya']
  },
  {
    id: 'sample-stuck',
    sessionId: '660000000000000000000004',
    title: 'Stagnation & Rapid Recovery',
    topic: 'Search Autocomplete Architecture: 1M-Word Prefix Matching Tradeoffs',
    archetype: '🔄 Stuck Deadlock & Recovery',
    tagline: 'Conversational circularity detected, followed by consensus breakthrough.',
    businessTakeaway: 'Demonstrates real-time temporal stuck detection. Identifies circular arguments and sentiment dips, then automatically credits the member who broke the deadlock.',
    badgeColor: '#8b5cf6',
    participantCount: 4,
    messageCount: 33,
    overallScore: 0.732,
    scoreLabel: 'Good',
    equity: 0.977,
    explorationScore: 0.362,
    networkDensity: 1.0,
    stuckCount: 3,
    participants: ['Liam', 'Emma', 'Sofia', 'Noah']
  }
];

interface SampleReportsModalProps {
  isOpen: boolean;
  onClose: () => void;
}

export default function SampleReportsModal({ isOpen, onClose }: SampleReportsModalProps) {
  const navigate = useNavigate();
  const [scenarios, setScenarios] = useState<SampleScenario[]>(STATIC_SCENARIOS);

  useEffect(() => {
    if (!isOpen) return;

    // Fetch dynamic list from server, fallback to STATIC_SCENARIOS
    let isMounted = true;
    (async () => {
      try {
        const res = await apiFetch('/api/sample-reports');
        if (res.ok) {
          const data = await res.json();
          if (isMounted && data.scenarios?.length > 0) {
            setScenarios(data.scenarios);
          }
        }
      } catch (e) {
        // Fallback silently
      }
    })();

    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => {
      isMounted = false;
      window.removeEventListener('keydown', handleKeyDown);
    };
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  const handleSelectScenario = (scenario: SampleScenario) => {
    onClose();
    navigate(`/report/${scenario.id}`);
  };

  return (
    <div className="sample-modal-overlay" onClick={onClose}>
      <div className="sample-modal-container" onClick={(e) => e.stopPropagation()}>
        {/* Header */}
        <div className="sample-modal-header">
          <div>
            <div className="sample-modal-badge">
              <span>✨ Executive Showcase</span>
              <span>•</span>
              <span>Genuine AI Analysis</span>
            </div>
            <h2 className="sample-modal-title">CollabLens Benchmark Intelligence Reports</h2>
            <p className="sample-modal-subtitle">
              Instant, verified post-session reports generated by the CollabLens ML pipeline. Explore 4 distinct team dynamics without assembling live participants.
            </p>
          </div>
          <button className="sample-modal-close-btn" onClick={onClose} title="Close">
            ✕
          </button>
        </div>

        {/* Scenarios Grid */}
        <div className="sample-scenarios-grid">
          {scenarios.map((sc) => {
            const scorePct = Math.round(sc.overallScore * 100);
            return (
              <div key={sc.id} className="sample-scenario-card" onClick={() => handleSelectScenario(sc)}>
                <div className="scenario-card-header">
                  <span className="scenario-archetype-pill" style={{ borderColor: sc.badgeColor, color: sc.badgeColor }}>
                    {sc.archetype}
                  </span>
                  <div className="scenario-score-pill">
                    <span className="score-val">{scorePct}</span>
                    <span className="score-denom">/100</span>
                  </div>
                </div>

                <h3 className="scenario-title">{sc.title}</h3>
                <p className="scenario-topic">🎯 {sc.topic}</p>

                {/* Key Metrics Chips */}
                <div className="scenario-metrics-row">
                  <div className="metric-chip">
                    <span className="metric-label">Equity</span>
                    <span className="metric-val">{Math.round(sc.equity * 100)}%</span>
                  </div>
                  <div className="metric-chip">
                    <span className="metric-label">Exploration</span>
                    <span className="metric-val">{Math.round(sc.explorationScore * 100)}%</span>
                  </div>
                  <div className="metric-chip">
                    <span className="metric-label">Network</span>
                    <span className="metric-val">{Math.round(sc.networkDensity * 100)}%</span>
                  </div>
                  <div className="metric-chip">
                    <span className="metric-label">Stuck Periods</span>
                    <span className="metric-val" style={{ color: sc.stuckCount > 0 ? '#f59e0b' : '#10b981' }}>
                      {sc.stuckCount}
                    </span>
                  </div>
                </div>

                {/* Executive Takeaway */}
                <div className="scenario-takeaway-box">
                  <strong>Business Takeaway:</strong> {sc.businessTakeaway}
                </div>

                {/* Participants */}
                <div className="scenario-participants-footer">
                  <div className="scenario-team-avatars">
                    {sc.participants.slice(0, 4).map((name, i) => (
                      <span key={i} className="team-avatar-mini" title={name}>
                        {name.charAt(0)}
                      </span>
                    ))}
                    <span className="team-names-preview">
                      {sc.participants.join(', ')}
                    </span>
                  </div>
                  <button className="view-report-action-btn">
                    View Report →
                  </button>
                </div>
              </div>
            );
          })}
        </div>

        {/* Footer Note */}
        <div className="sample-modal-footer">
          <p>
            💡 <strong>Pitch Tip:</strong> Open the Dominant Member report first to illustrate meeting imbalance, then switch to the Balanced Team report to highlight collective intelligence ROI.
          </p>
        </div>
      </div>
    </div>
  );
}
