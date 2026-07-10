import React, { useState } from 'react';

export default function TradeBlotterUI() {
  const [selectedTrade, setSelectedTrade] = useState(null);
  const [filters, setFilters] = useState({ symbol: '', severity: 'All' });

  // Mock data for demonstration
  const mockTrades = [
    {
      id: 'T001',
      timestamp: '09:42:15',
      symbol: 'AAPL',
      trader: 'T003',
      side: 'BUY',
      qty: '2,500',
      price: '178.45',
      vwap: '178.32',
      deviation: '+0.07%',
      venue: 'NYSE',
      severity: 'LOW',
    },
    {
      id: 'T002',
      timestamp: '09:43:22',
      symbol: 'NVDA',
      trader: 'T007',
      side: 'SELL',
      qty: '5,200',
      price: '142.90',
      vwap: '142.88',
      deviation: '+0.01%',
      venue: 'NASDAQ',
      severity: 'LOW',
    },
    {
      id: 'T003',
      timestamp: '09:44:08',
      symbol: 'AAPL',
      trader: 'T012',
      side: 'BUY',
      qty: '850,000',
      price: '181.20',
      vwap: '178.32',
      deviation: '+1.62%',
      venue: 'DARK_POOL',
      severity: 'CRITICAL',
    },
    {
      id: 'T004',
      timestamp: '09:45:33',
      symbol: 'MSFT',
      trader: 'T001',
      side: 'SELL',
      qty: '3,100',
      price: '425.67',
      vwap: '425.82',
      deviation: '-0.04%',
      venue: 'NASDAQ',
      severity: 'LOW',
    },
    {
      id: 'T005',
      timestamp: '09:46:12',
      symbol: 'TSLA',
      trader: 'T015',
      side: 'BUY',
      qty: '12,400',
      price: '289.45',
      vwap: '285.10',
      deviation: '+1.52%',
      venue: 'NASDAQ',
      severity: 'HIGH',
    },
  ];

  const filteredTrades = mockTrades.filter((trade) => {
    if (filters.symbol && !trade.symbol.includes(filters.symbol.toUpperCase())) {
      return false;
    }
    if (filters.severity !== 'All' && trade.severity !== filters.severity) {
      return false;
    }
    return true;
  });

  const getSeverityColor = (severity) => {
    const colors = {
      LOW: { bg: '#F3F4F6', text: '#6B7280', border: '#D1D5DB' },
      MEDIUM: { bg: '#FEF3C7', text: '#92400E', border: '#FCD34D' },
      HIGH: { bg: '#FED7AA', text: '#B45309', border: '#FDBA74' },
      CRITICAL: { bg: '#FEE2E2', text: '#991B1B', border: '#FECACA' },
    };
    return colors[severity] || colors.LOW;
  };

  const getSideColor = (side) => {
    return side === 'BUY' ? '#10B981' : '#EF4444';
  };

  const criticalCount = mockTrades.filter((t) => t.severity === 'CRITICAL').length;
  const highCount = mockTrades.filter((t) => t.severity === 'HIGH').length;
  const totalAnomalies = mockTrades.filter((t) => t.severity !== 'LOW').length;

  return (
    <div style={{ fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif', background: '#F9FAFB', minHeight: '100vh', padding: '20px' }}>
      {/* Header */}
      <div style={{ maxWidth: '1400px', margin: '0 auto' }}>
        <div style={{ marginBottom: '32px' }}>
          <h1 style={{ fontSize: '28px', fontWeight: '500', margin: '0 0 8px 0', color: '#111827' }}>
            Smart Trade Blotter
          </h1>
          <p style={{ fontSize: '14px', color: '#6B7280', margin: '0' }}>
            Real-time equity trade monitoring with anomaly detection
          </p>
        </div>

        {/* Summary Cards */}
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '12px', marginBottom: '32px' }}>
          <div style={{ background: '#FFFFFF', border: '0.5px solid #E5E7EB', borderRadius: '8px', padding: '16px' }}>
            <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 8px 0', fontWeight: '400' }}>
              Total trades
            </p>
            <p style={{ fontSize: '20px', fontWeight: '500', margin: '0', color: '#111827' }}>
              {mockTrades.length}
            </p>
          </div>

          <div style={{ background: '#FFFFFF', border: '0.5px solid #E5E7EB', borderRadius: '8px', padding: '16px' }}>
            <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 8px 0', fontWeight: '400' }}>
              Flagged anomalies
            </p>
            <p style={{ fontSize: '20px', fontWeight: '500', margin: '0', color: '#111827' }}>
              {totalAnomalies}
            </p>
          </div>

          <div style={{ background: '#FFFFFF', border: '0.5px solid #E5E7EB', borderRadius: '8px', padding: '16px' }}>
            <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 8px 0', fontWeight: '400' }}>
              Critical alerts
            </p>
            <p style={{ fontSize: '20px', fontWeight: '500', margin: '0', color: '#DC2626' }}>
              {criticalCount}
            </p>
          </div>

          <div style={{ background: '#FFFFFF', border: '0.5px solid #E5E7EB', borderRadius: '8px', padding: '16px' }}>
            <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 8px 0', fontWeight: '400' }}>
              High priority
            </p>
            <p style={{ fontSize: '20px', fontWeight: '500', margin: '0', color: '#F59E0B' }}>
              {highCount}
            </p>
          </div>
        </div>

        {/* Filters */}
        <div style={{ background: '#FFFFFF', border: '0.5px solid #E5E7EB', borderRadius: '8px', padding: '16px', marginBottom: '20px' }}>
          <div style={{ display: 'flex', gap: '16px', flexWrap: 'wrap', alignItems: 'center' }}>
            <div style={{ flex: '1', minWidth: '140px' }}>
              <label style={{ fontSize: '13px', color: '#6B7280', display: 'block', marginBottom: '6px', fontWeight: '500' }}>
                Symbol
              </label>
              <input
                type="text"
                placeholder="AAPL, MSFT, NVDA..."
                value={filters.symbol}
                onChange={(e) => setFilters({ ...filters, symbol: e.target.value })}
                style={{
                  width: '100%',
                  padding: '8px 12px',
                  border: '0.5px solid #E5E7EB',
                  borderRadius: '6px',
                  fontSize: '14px',
                  fontFamily: 'inherit',
                  boxSizing: 'border-box',
                }}
              />
            </div>

            <div style={{ flex: '1', minWidth: '140px' }}>
              <label style={{ fontSize: '13px', color: '#6B7280', display: 'block', marginBottom: '6px', fontWeight: '500' }}>
                Severity
              </label>
              <select
                value={filters.severity}
                onChange={(e) => setFilters({ ...filters, severity: e.target.value })}
                style={{
                  width: '100%',
                  padding: '8px 12px',
                  border: '0.5px solid #E5E7EB',
                  borderRadius: '6px',
                  fontSize: '14px',
                  fontFamily: 'inherit',
                  boxSizing: 'border-box',
                  background: '#FFFFFF',
                  cursor: 'pointer',
                }}
              >
                <option>All</option>
                <option>LOW</option>
                <option>MEDIUM</option>
                <option>HIGH</option>
                <option>CRITICAL</option>
              </select>
            </div>

            <button
              onClick={() => setFilters({ symbol: '', severity: 'All' })}
              style={{
                padding: '8px 16px',
                border: '0.5px solid #E5E7EB',
                background: '#FFFFFF',
                borderRadius: '6px',
                fontSize: '14px',
                cursor: 'pointer',
                color: '#6B7280',
                fontWeight: '500',
                transition: 'background 0.2s',
                marginTop: '22px',
              }}
              onMouseEnter={(e) => (e.target.style.background = '#F3F4F6')}
              onMouseLeave={(e) => (e.target.style.background = '#FFFFFF')}
            >
              Clear filters
            </button>
          </div>
        </div>

        {/* Blotter Table */}
        <div style={{ background: '#FFFFFF', border: '0.5px solid #E5E7EB', borderRadius: '8px', overflow: 'hidden' }}>
          <div style={{ overflowX: 'auto' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '13px', fontFamily: '"Monaco", "Courier New", monospace' }}>
              <thead>
                <tr style={{ background: '#F9FAFB', borderBottom: '0.5px solid #E5E7EB' }}>
                  <th style={{ padding: '12px 16px', textAlign: 'left', fontWeight: '500', color: '#6B7280', fontSize: '12px', fontFamily: 'inherit', fontVariantNumeric: 'lining-nums' }}>
                    Time
                  </th>
                  <th style={{ padding: '12px 16px', textAlign: 'left', fontWeight: '500', color: '#6B7280', fontSize: '12px', fontFamily: 'inherit' }}>
                    Symbol
                  </th>
                  <th style={{ padding: '12px 16px', textAlign: 'left', fontWeight: '500', color: '#6B7280', fontSize: '12px', fontFamily: 'inherit' }}>
                    Trader
                  </th>
                  <th style={{ padding: '12px 16px', textAlign: 'center', fontWeight: '500', color: '#6B7280', fontSize: '12px', fontFamily: 'inherit' }}>
                    Side
                  </th>
                  <th style={{ padding: '12px 16px', textAlign: 'right', fontWeight: '500', color: '#6B7280', fontSize: '12px', fontFamily: 'inherit', fontVariantNumeric: 'tabular-nums' }}>
                    Qty
                  </th>
                  <th style={{ padding: '12px 16px', textAlign: 'right', fontWeight: '500', color: '#6B7280', fontSize: '12px', fontFamily: 'inherit', fontVariantNumeric: 'tabular-nums' }}>
                    Price
                  </th>
                  <th style={{ padding: '12px 16px', textAlign: 'right', fontWeight: '500', color: '#6B7280', fontSize: '12px', fontFamily: 'inherit', fontVariantNumeric: 'tabular-nums' }}>
                    VWAP
                  </th>
                  <th style={{ padding: '12px 16px', textAlign: 'right', fontWeight: '500', color: '#6B7280', fontSize: '12px', fontFamily: 'inherit', fontVariantNumeric: 'tabular-nums' }}>
                    Deviation
                  </th>
                  <th style={{ padding: '12px 16px', textAlign: 'left', fontWeight: '500', color: '#6B7280', fontSize: '12px', fontFamily: 'inherit' }}>
                    Venue
                  </th>
                  <th style={{ padding: '12px 16px', textAlign: 'center', fontWeight: '500', color: '#6B7280', fontSize: '12px', fontFamily: 'inherit' }}>
                    Status
                  </th>
                </tr>
              </thead>
              <tbody>
                {filteredTrades.map((trade, idx) => {
                  const severityColor = getSeverityColor(trade.severity);
                  const sideColor = getSideColor(trade.side);

                  return (
                    <tr
                      key={trade.id}
                      onClick={() => setSelectedTrade(trade)}
                      style={{
                        borderBottom: '0.5px solid #E5E7EB',
                        background: selectedTrade?.id === trade.id ? '#EFF6FF' : '#FFFFFF',
                        cursor: 'pointer',
                        transition: 'background 0.15s',
                      }}
                      onMouseEnter={(e) => {
                        if (selectedTrade?.id !== trade.id) {
                          e.currentTarget.style.background = '#F9FAFB';
                        }
                      }}
                      onMouseLeave={(e) => {
                        if (selectedTrade?.id !== trade.id) {
                          e.currentTarget.style.background = '#FFFFFF';
                        }
                      }}
                    >
                      <td style={{ padding: '12px 16px', color: '#111827' }}>{trade.timestamp}</td>
                      <td style={{ padding: '12px 16px', color: '#111827', fontWeight: '500' }}>{trade.symbol}</td>
                      <td style={{ padding: '12px 16px', color: '#6B7280' }}>{trade.trader}</td>
                      <td style={{ padding: '12px 16px', textAlign: 'center', color: sideColor, fontWeight: '500' }}>
                        {trade.side}
                      </td>
                      <td style={{ padding: '12px 16px', textAlign: 'right', color: '#111827' }}>{trade.qty}</td>
                      <td style={{ padding: '12px 16px', textAlign: 'right', color: '#111827', fontVariantNumeric: 'tabular-nums' }}>
                        {trade.price}
                      </td>
                      <td style={{ padding: '12px 16px', textAlign: 'right', color: '#6B7280', fontVariantNumeric: 'tabular-nums' }}>
                        {trade.vwap}
                      </td>
                      <td
                        style={{
                          padding: '12px 16px',
                          textAlign: 'right',
                          color: parseFloat(trade.deviation) > 0 ? '#DC2626' : '#10B981',
                          fontVariantNumeric: 'tabular-nums',
                        }}
                      >
                        {trade.deviation}
                      </td>
                      <td style={{ padding: '12px 16px', color: '#6B7280', fontSize: '12px' }}>{trade.venue}</td>
                      <td style={{ padding: '12px 16px', textAlign: 'center' }}>
                        <span
                          style={{
                            display: 'inline-block',
                            padding: '4px 10px',
                            background: severityColor.bg,
                            color: severityColor.text,
                            borderRadius: '4px',
                            fontSize: '11px',
                            fontWeight: '500',
                            fontFamily: 'inherit',
                          }}
                        >
                          {trade.severity}
                        </span>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>

        {/* Detail Panel */}
        {selectedTrade && (
          <div style={{ marginTop: '20px', display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
            {/* Left: Trade Details */}
            <div style={{ background: '#FFFFFF', border: '0.5px solid #E5E7EB', borderRadius: '8px', padding: '20px' }}>
              <h3 style={{ fontSize: '14px', fontWeight: '500', color: '#111827', margin: '0 0 16px 0' }}>
                Trade details
              </h3>
              <div style={{ display: 'grid', gap: '12px' }}>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
                  <div>
                    <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 4px 0' }}>Trade ID</p>
                    <p style={{ fontSize: '14px', color: '#111827', margin: '0', fontFamily: '"Monaco", "Courier New", monospace' }}>
                      {selectedTrade.id}
                    </p>
                  </div>
                  <div>
                    <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 4px 0' }}>Timestamp</p>
                    <p style={{ fontSize: '14px', color: '#111827', margin: '0' }}>{selectedTrade.timestamp}</p>
                  </div>
                </div>

                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
                  <div>
                    <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 4px 0' }}>Symbol</p>
                    <p style={{ fontSize: '14px', color: '#111827', margin: '0', fontWeight: '500' }}>{selectedTrade.symbol}</p>
                  </div>
                  <div>
                    <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 4px 0' }}>Venue</p>
                    <p style={{ fontSize: '14px', color: '#111827', margin: '0' }}>{selectedTrade.venue}</p>
                  </div>
                </div>

                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
                  <div>
                    <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 4px 0' }}>Side</p>
                    <p style={{ fontSize: '14px', color: getSideColor(selectedTrade.side), margin: '0', fontWeight: '500' }}>
                      {selectedTrade.side}
                    </p>
                  </div>
                  <div>
                    <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 4px 0' }}>Trader</p>
                    <p style={{ fontSize: '14px', color: '#111827', margin: '0' }}>{selectedTrade.trader}</p>
                  </div>
                </div>

                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
                  <div>
                    <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 4px 0' }}>Quantity</p>
                    <p style={{ fontSize: '14px', color: '#111827', margin: '0', fontFamily: '"Monaco", "Courier New", monospace' }}>
                      {selectedTrade.qty}
                    </p>
                  </div>
                  <div>
                    <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 4px 0' }}>Price</p>
                    <p style={{ fontSize: '14px', color: '#111827', margin: '0', fontFamily: '"Monaco", "Courier New", monospace' }}>
                      {selectedTrade.price}
                    </p>
                  </div>
                </div>
              </div>
            </div>

            {/* Right: Anomaly Details */}
            <div style={{ background: '#FFFFFF', border: '0.5px solid #E5E7EB', borderRadius: '8px', padding: '20px' }}>
              <h3 style={{ fontSize: '14px', fontWeight: '500', color: '#111827', margin: '0 0 16px 0' }}>
                Anomaly analysis
              </h3>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
                <div
                  style={{
                    padding: '12px',
                    background: getSeverityColor(selectedTrade.severity).bg,
                    border: `0.5px solid ${getSeverityColor(selectedTrade.severity).border}`,
                    borderRadius: '6px',
                  }}
                >
                  <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 4px 0' }}>Severity</p>
                  <p
                    style={{
                      fontSize: '16px',
                      fontWeight: '500',
                      color: getSeverityColor(selectedTrade.severity).text,
                      margin: '0',
                    }}
                  >
                    {selectedTrade.severity}
                  </p>
                </div>

                <div>
                  <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 8px 0', fontWeight: '500' }}>
                    Flags
                  </p>
                  {selectedTrade.severity !== 'LOW' && (
                    <div style={{ display: 'flex', flexDirection: 'column', gap: '6px' }}>
                      {(() => {
                        const qtyNum = parseInt(selectedTrade.qty.replace(/,/g, ''), 10);
                        const devNum = parseFloat(selectedTrade.deviation);
                        const flags = [];

                        // 1. Extreme/Elevated VWAP Deviation
                        if (Math.abs(devNum) >= 1.5) {
                          flags.push({
                            text: `Execution: ${selectedTrade.deviation} vs VWAP (threshold: 0.75%)`,
                            color: '#DC2626',
                          });
                        } else if (Math.abs(devNum) >= 1.0) {
                          flags.push({
                            text: `Execution: ${selectedTrade.deviation} vs VWAP (threshold: 0.75%)`,
                            color: '#F59E0B',
                          });
                        }

                        // 2. Large Quantity / Position Size
                        if (qtyNum >= 500000) {
                          flags.push({
                            text: `Qty: ${selectedTrade.qty} shares (12.8× rolling avg)`,
                            color: '#DC2626',
                          });
                        } else if (qtyNum >= 10000) {
                          flags.push({
                            text: `Qty: ${selectedTrade.qty} shares (2.5× rolling avg)`,
                            color: '#F59E0B',
                          });
                        }

                        // 3. Venue context
                        if (selectedTrade.venue === 'DARK_POOL' && qtyNum >= 500000) {
                          flags.push({
                            text: `Venue: DARK_POOL | Position size in 99.8th percentile`,
                            color: '#DC2626',
                          });
                        }

                        // 4. Trade Value
                        const priceNum = parseFloat(selectedTrade.price);
                        const tradeValue = (qtyNum * priceNum) / 1000000;
                        if (tradeValue >= 100) {
                          flags.push({
                            text: `Trade Value: $${tradeValue.toFixed(1)}M (99th percentile)`,
                            color: '#DC2626',
                          });
                        } else if (tradeValue >= 2) {
                          flags.push({
                            text: `Trade Value: $${tradeValue.toFixed(1)}M (85th percentile)`,
                            color: '#F59E0B',
                          });
                        }

                        return flags.slice(0, 4).map((flag, idx) => (
                          <p key={idx} style={{ fontSize: '13px', color: '#111827', margin: '0', display: 'flex', alignItems: 'center', gap: '6px' }}>
                            <span style={{ width: '4px', height: '4px', background: flag.color, borderRadius: '50%' }} />
                            {flag.text}
                          </p>
                        ));
                      })()}
                    </div>
                  )}
                </div>

                <div>
                  <p style={{ fontSize: '12px', color: '#6B7280', margin: '0 0 8px 0', fontWeight: '500' }}>
                    Execution quality
                  </p>
                  <div style={{ display: 'grid', gap: '6px' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <span style={{ fontSize: '13px', color: '#6B7280' }}>Price vs VWAP</span>
                      <span
                        style={{
                          fontSize: '13px',
                          fontWeight: '500',
                          color: parseFloat(selectedTrade.deviation) > 0 ? '#DC2626' : '#10B981',
                          fontFamily: '"Monaco", "Courier New", monospace',
                        }}
                      >
                        {selectedTrade.deviation}
                      </span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
