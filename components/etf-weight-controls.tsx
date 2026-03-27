"use client"

import { ETFWeight, ETF_DESCRIPTIONS } from "@/lib/types"
import { cn } from "@/lib/utils"

interface ETFWeightControlsProps {
  weights: ETFWeight[]
  onWeightChange: (ticker: string, weight: number) => void
  totalWeight: number
}

export function ETFWeightControls({ weights, onWeightChange, totalWeight }: ETFWeightControlsProps) {
  const isValid = Math.abs(totalWeight - 100) < 0.01

  return (
    <div className="flex flex-col gap-4">
      <div className="flex items-center justify-between">
        <h2 className="text-lg font-semibold text-foreground">Pesi Portafoglio</h2>
        <div
          className={cn(
            "px-3 py-1 rounded-full text-sm font-medium transition-colors",
            isValid ? "bg-accent/20 text-accent" : "bg-destructive/20 text-destructive"
          )}
        >
          Totale: {totalWeight.toFixed(0)}%
        </div>
      </div>

      <p className="text-sm text-muted-foreground">
        Modifica i pesi per vedere come cambia l&apos;esposizione del portafoglio in tempo reale.
      </p>

      <div className="grid gap-3">
        {weights.map((etf) => (
          <div key={etf.ticker} className="flex flex-col gap-2">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <div
                  className="w-3 h-3 rounded-full"
                  style={{ backgroundColor: etf.color }}
                />
                <span className="font-medium text-foreground">{etf.name}</span>
              </div>
              <div className="flex items-center gap-2">
                <input
                  type="number"
                  min="0"
                  max="100"
                  step="1"
                  value={etf.weight}
                  onChange={(e) => onWeightChange(etf.ticker, Number(e.target.value))}
                  className="w-16 px-2 py-1 text-right text-sm bg-secondary border border-border rounded-md focus:outline-none focus:ring-2 focus:ring-primary text-foreground"
                />
                <span className="text-sm text-muted-foreground w-4">%</span>
              </div>
            </div>
            <div className="flex items-center gap-2">
              <input
                type="range"
                min="0"
                max="100"
                step="1"
                value={etf.weight}
                onChange={(e) => onWeightChange(etf.ticker, Number(e.target.value))}
                className="flex-1 h-2 bg-secondary rounded-full appearance-none cursor-pointer accent-primary"
                style={{
                  background: `linear-gradient(to right, ${etf.color} 0%, ${etf.color} ${etf.weight}%, hsl(var(--secondary)) ${etf.weight}%, hsl(var(--secondary)) 100%)`,
                }}
              />
            </div>
            <p className="text-xs text-muted-foreground">{ETF_DESCRIPTIONS[etf.ticker]}</p>
          </div>
        ))}
      </div>

      {!isValid && (
        <div className="p-3 bg-destructive/10 border border-destructive/20 rounded-lg">
          <p className="text-sm text-destructive">
            Attenzione: il totale dei pesi deve essere 100%
          </p>
        </div>
      )}
    </div>
  )
}
