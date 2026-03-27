export interface ETFWeight {
  ticker: string
  name: string
  weight: number
  color: string
}

export interface GeoExposure {
  Regione: string
  Percentuale: number
}

export interface HoldingExposure {
  Ticker: string
  Nome: string
  Percentuale: number
}

export interface PortfolioData {
  geoExposure: GeoExposure[]
  holdings: HoldingExposure[]
  stats: {
    totalCountries: number
    totalHoldings: number
    topHolding: HoldingExposure | null
    topCountry: GeoExposure | null
  }
}

export const DEFAULT_ETF_WEIGHTS: ETFWeight[] = [
  { ticker: "vwce", name: "VWCE", weight: 20, color: "hsl(217, 91%, 60%)" },
  { ticker: "meud", name: "MEUD", weight: 30, color: "hsl(142, 71%, 45%)" },
  { ticker: "eimi", name: "EIMI", weight: 20, color: "hsl(47, 96%, 53%)" },
  { ticker: "vgek", name: "VGEK", weight: 10, color: "hsl(280, 65%, 60%)" },
  { ticker: "vjpa", name: "VJPA", weight: 10, color: "hsl(12, 76%, 61%)" },
  { ticker: "vnra", name: "VNRA", weight: 10, color: "hsl(195, 74%, 50%)" },
]

export const ETF_DESCRIPTIONS: Record<string, string> = {
  vwce: "Vanguard FTSE All-World",
  meud: "Amundi STOXX Europe 600",
  eimi: "iShares Core MSCI EM IMI",
  vgek: "Vanguard FTSE Developed Europe ex UK",
  vjpa: "Vanguard FTSE Japan",
  vnra: "Vanguard FTSE North America",
}
