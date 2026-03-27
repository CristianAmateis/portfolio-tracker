"use client"

import { useState, useEffect, useCallback } from "react"
import useSWR from "swr"
import { Globe, Building2, TrendingUp, MapPin, Menu, X, RefreshCw } from "lucide-react"
import { ETFWeightControls } from "./etf-weight-controls"
import { StatCard } from "./stat-card"
import { GeoChart } from "./geo-chart"
import { TreemapChart } from "./treemap-chart"
import { HoldingsChart } from "./holdings-chart"
import { DataTable } from "./data-table"
import { Tabs } from "./tabs"
import { AllocationPie } from "./allocation-pie"
import { DEFAULT_ETF_WEIGHTS, type ETFWeight, type PortfolioData } from "@/lib/types"

const fetcher = async (url: string, weights: ETFWeight[]) => {
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ weights }),
  })
  if (!res.ok) throw new Error("Failed to fetch portfolio data")
  return res.json()
}

export function Dashboard() {
  const [weights, setWeights] = useState<ETFWeight[]>(DEFAULT_ETF_WEIGHTS)
  const [sidebarOpen, setSidebarOpen] = useState(false)
  const totalWeight = weights.reduce((sum, w) => sum + w.weight, 0)

  const { data, isLoading, mutate } = useSWR<PortfolioData>(
    ["/api/portfolio", weights],
    ([url, w]) => fetcher(url, w as ETFWeight[]),
    {
      revalidateOnFocus: false,
      dedupingInterval: 500,
    }
  )

  const handleWeightChange = useCallback((ticker: string, newWeight: number) => {
    setWeights((prev) =>
      prev.map((w) => (w.ticker === ticker ? { ...w, weight: Math.max(0, Math.min(100, newWeight)) } : w))
    )
  }, [])

  // Close sidebar on desktop
  useEffect(() => {
    const handleResize = () => {
      if (window.innerWidth >= 1024) {
        setSidebarOpen(false)
      }
    }
    window.addEventListener("resize", handleResize)
    return () => window.removeEventListener("resize", handleResize)
  }, [])

  const geoColumns = [
    { key: "Regione" as const, header: "Regione" },
    {
      key: "Percentuale" as const,
      header: "Esposizione",
      format: (value: unknown) => `${(value as number).toFixed(2)}%`,
    },
  ]

  const holdingsColumns = [
    { key: "Ticker" as const, header: "Ticker" },
    { key: "Nome" as const, header: "Nome" },
    {
      key: "Percentuale" as const,
      header: "Peso",
      format: (value: unknown) => `${(value as number).toFixed(2)}%`,
    },
  ]

  return (
    <div className="min-h-screen bg-background">
      {/* Mobile Header */}
      <header className="lg:hidden sticky top-0 z-40 flex items-center justify-between px-4 py-3 bg-card border-b border-border">
        <h1 className="text-lg font-bold text-foreground">Portfolio Tracker</h1>
        <button
          onClick={() => setSidebarOpen(true)}
          className="p-2 rounded-lg hover:bg-secondary transition-colors"
          aria-label="Apri menu"
        >
          <Menu className="w-5 h-5 text-foreground" />
        </button>
      </header>

      {/* Mobile Sidebar Overlay */}
      {sidebarOpen && (
        <div
          className="lg:hidden fixed inset-0 z-40 bg-background/80 backdrop-blur-sm"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      {/* Sidebar */}
      <aside
        className={`fixed top-0 right-0 z-50 h-full w-80 bg-card border-l border-border transform transition-transform lg:translate-x-0 lg:left-0 lg:right-auto lg:border-l-0 lg:border-r ${
          sidebarOpen ? "translate-x-0" : "translate-x-full lg:translate-x-0"
        }`}
      >
        <div className="flex flex-col h-full">
          <div className="flex items-center justify-between p-4 border-b border-border lg:py-6">
            <div className="flex items-center gap-3">
              <div className="w-8 h-8 rounded-lg bg-primary flex items-center justify-center">
                <TrendingUp className="w-4 h-4 text-primary-foreground" />
              </div>
              <span className="font-bold text-foreground">Portfolio Tracker</span>
            </div>
            <button
              onClick={() => setSidebarOpen(false)}
              className="lg:hidden p-2 rounded-lg hover:bg-secondary transition-colors"
              aria-label="Chiudi menu"
            >
              <X className="w-5 h-5 text-foreground" />
            </button>
          </div>

          <div className="flex-1 overflow-y-auto p-4">
            <ETFWeightControls
              weights={weights}
              onWeightChange={handleWeightChange}
              totalWeight={totalWeight}
            />

            <div className="mt-6 pt-6 border-t border-border">
              <h3 className="text-sm font-semibold text-foreground mb-4">Allocazione Corrente</h3>
              <AllocationPie weights={weights} />
            </div>
          </div>

          <div className="p-4 border-t border-border">
            <button
              onClick={() => mutate()}
              disabled={isLoading}
              className="w-full flex items-center justify-center gap-2 px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors disabled:opacity-50"
            >
              <RefreshCw className={`w-4 h-4 ${isLoading ? "animate-spin" : ""}`} />
              {isLoading ? "Caricamento..." : "Aggiorna Dati"}
            </button>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="lg:ml-80">
        <div className="p-4 lg:p-8 max-w-7xl mx-auto">
          {/* Header */}
          <div className="mb-8">
            <h1 className="text-2xl lg:text-3xl font-bold text-foreground mb-2">
              Dashboard Portafoglio
            </h1>
            <p className="text-muted-foreground">
              Analizza l&apos;esposizione geografica e le holding del tuo portafoglio ETF
            </p>
          </div>

          {/* Stats */}
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
            <StatCard
              title="Nazioni Esposte"
              value={data?.stats.totalCountries.toString() || "-"}
              icon={Globe}
            />
            <StatCard
              title="Aziende Possedute"
              value={data?.stats.totalHoldings.toString() || "-"}
              icon={Building2}
            />
            <StatCard
              title="Top Holding"
              value={data?.stats.topHolding?.Nome.slice(0, 15) || "-"}
              subtitle={data?.stats.topHolding ? `${data.stats.topHolding.Percentuale}%` : undefined}
              icon={TrendingUp}
            />
            <StatCard
              title="Top Country"
              value={data?.stats.topCountry?.Regione || "-"}
              subtitle={data?.stats.topCountry ? `${data.stats.topCountry.Percentuale}%` : undefined}
              icon={MapPin}
            />
          </div>

          {/* Main Tabs */}
          <Tabs
            tabs={[
              {
                id: "geo",
                label: "Esposizione Geografica",
                content: (
                  <div className="bg-card border border-border rounded-xl p-4 lg:p-6">
                    <Tabs
                      tabs={[
                        {
                          id: "geo-chart",
                          label: "Grafico a Barre",
                          content: data?.geoExposure ? (
                            <GeoChart data={data.geoExposure} />
                          ) : (
                            <LoadingPlaceholder />
                          ),
                        },
                        {
                          id: "geo-treemap",
                          label: "Treemap",
                          content: data?.geoExposure ? (
                            <TreemapChart data={data.geoExposure} />
                          ) : (
                            <LoadingPlaceholder />
                          ),
                        },
                        {
                          id: "geo-table",
                          label: "Tabella",
                          content: data?.geoExposure ? (
                            <DataTable
                              data={data.geoExposure}
                              columns={geoColumns}
                              searchKeys={["Regione"]}
                            />
                          ) : (
                            <LoadingPlaceholder />
                          ),
                        },
                      ]}
                    />
                  </div>
                ),
              },
              {
                id: "holdings",
                label: "Holdings Aziendali",
                content: (
                  <div className="bg-card border border-border rounded-xl p-4 lg:p-6">
                    <Tabs
                      tabs={[
                        {
                          id: "holdings-chart",
                          label: "Top 30 (Grafico)",
                          content: data?.holdings ? (
                            <div>
                              <p className="text-sm text-muted-foreground mb-4">
                                Visualizzazione delle Top 30 aziende per peso nel portafoglio
                              </p>
                              <HoldingsChart data={data.holdings} limit={30} />
                            </div>
                          ) : (
                            <LoadingPlaceholder />
                          ),
                        },
                        {
                          id: "holdings-table",
                          label: "Tabella Completa",
                          content: data?.holdings ? (
                            <div>
                              <p className="text-sm text-muted-foreground mb-4">
                                Cerca e ordina tutte le azioni del tuo portafoglio
                              </p>
                              <DataTable
                                data={data.holdings}
                                columns={holdingsColumns}
                                searchKeys={["Ticker", "Nome"]}
                              />
                            </div>
                          ) : (
                            <LoadingPlaceholder />
                          ),
                        },
                      ]}
                    />
                  </div>
                ),
              },
            ]}
          />

          {/* Footer Info */}
          <div className="mt-8 p-4 bg-card border border-border rounded-xl">
            <h3 className="font-semibold text-foreground mb-2">Informazioni sugli ETF</h3>
            <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4 text-sm">
              <div>
                <span className="text-muted-foreground">VWCE:</span>{" "}
                <span className="text-foreground">Vanguard FTSE All-World (Global)</span>
              </div>
              <div>
                <span className="text-muted-foreground">MEUD:</span>{" "}
                <span className="text-foreground">Amundi STOXX Europe 600</span>
              </div>
              <div>
                <span className="text-muted-foreground">EIMI:</span>{" "}
                <span className="text-foreground">iShares Core MSCI EM IMI</span>
              </div>
              <div>
                <span className="text-muted-foreground">VGEK:</span>{" "}
                <span className="text-foreground">Vanguard FTSE Dev Europe ex UK</span>
              </div>
              <div>
                <span className="text-muted-foreground">VJPA:</span>{" "}
                <span className="text-foreground">Vanguard FTSE Japan</span>
              </div>
              <div>
                <span className="text-muted-foreground">VNRA:</span>{" "}
                <span className="text-foreground">Vanguard FTSE North America</span>
              </div>
            </div>
            <p className="text-xs text-muted-foreground mt-4">
              Dati aggiornati a Marzo 2026. Fonte: CSV ufficiali dei gestori.
            </p>
          </div>
        </div>
      </main>
    </div>
  )
}

function LoadingPlaceholder() {
  return (
    <div className="flex items-center justify-center h-64">
      <div className="flex items-center gap-3 text-muted-foreground">
        <RefreshCw className="w-5 h-5 animate-spin" />
        <span>Caricamento dati...</span>
      </div>
    </div>
  )
}
