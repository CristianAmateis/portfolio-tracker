import Papa from "papaparse"
import { promises as fs } from "fs"
import path from "path"
import type { GeoExposure, HoldingExposure, PortfolioData, ETFWeight } from "./types"

async function readCSV<T>(filePath: string): Promise<T[]> {
  const fullPath = path.join(process.cwd(), filePath)
  const fileContent = await fs.readFile(fullPath, "utf-8")
  const result = Papa.parse<T>(fileContent, {
    header: true,
    skipEmptyLines: true,
    dynamicTyping: true,
  })
  return result.data
}

export async function calculatePortfolioData(weights: ETFWeight[]): Promise<PortfolioData> {
  const geoData: GeoExposure[] = []
  const holdingsData: HoldingExposure[] = []

  const fileMap: Record<string, { country: string; holdings: string }> = {
    vwce: { country: "clean_data/clean_vwce_c.csv", holdings: "clean_data/clean_vwce_h.csv" },
    meud: { country: "clean_data/clean_meud_c.csv", holdings: "clean_data/clean_meud_h.csv" },
    eimi: { country: "clean_data/clean_eimi_c.csv", holdings: "clean_data/clean_eimi_h.csv" },
    vgek: { country: "clean_data/clean_vgek_c.csv", holdings: "clean_data/clean_vgek_h.csv" },
    vjpa: { country: "clean_data/clean_vjpa_c.csv", holdings: "clean_data/clean_vjpa_h.csv" },
    vnra: { country: "clean_data/clean_vnra_c.csv", holdings: "clean_data/clean_vnra_h.csv" },
  }

  for (const etf of weights) {
    if (etf.weight <= 0) continue
    const weightMultiplier = etf.weight / 100

    const files = fileMap[etf.ticker]
    if (!files) continue

    try {
      // Read country data
      const countryData = await readCSV<GeoExposure>(files.country)
      for (const row of countryData) {
        geoData.push({
          Regione: row.Regione,
          Percentuale: (row.Percentuale || 0) * weightMultiplier,
        })
      }

      // Read holdings data
      const holdings = await readCSV<HoldingExposure>(files.holdings)
      for (const row of holdings) {
        holdingsData.push({
          Ticker: row.Ticker,
          Nome: row.Nome,
          Percentuale: (row.Percentuale || 0) * weightMultiplier,
        })
      }
    } catch {
      console.error(`Error reading files for ${etf.ticker}`)
    }
  }

  // Aggregate geo data by region
  const geoMap = new Map<string, number>()
  for (const item of geoData) {
    const current = geoMap.get(item.Regione) || 0
    geoMap.set(item.Regione, current + item.Percentuale)
  }
  const aggregatedGeo: GeoExposure[] = Array.from(geoMap.entries())
    .map(([Regione, Percentuale]) => ({
      Regione,
      Percentuale: Math.round(Percentuale * 100) / 100,
    }))
    .filter((item) => item.Percentuale > 0)
    .sort((a, b) => b.Percentuale - a.Percentuale)

  // Aggregate holdings by ticker (using both Ticker and Nome to handle duplicates like GOOG/GOOGL)
  const holdingsMap = new Map<string, { Nome: string; Percentuale: number }>()
  for (const item of holdingsData) {
    const key = `${item.Ticker}_${item.Nome}`
    const current = holdingsMap.get(key) || { Nome: item.Nome, Percentuale: 0 }
    holdingsMap.set(key, {
      Nome: item.Nome,
      Percentuale: current.Percentuale + item.Percentuale,
    })
  }
  const aggregatedHoldings: HoldingExposure[] = Array.from(holdingsMap.entries())
    .map(([key, value]) => ({
      Ticker: key.split("_")[0],
      Nome: value.Nome,
      Percentuale: Math.round(value.Percentuale * 100) / 100,
    }))
    .filter((item) => item.Percentuale > 0)
    .sort((a, b) => b.Percentuale - a.Percentuale)

  return {
    geoExposure: aggregatedGeo,
    holdings: aggregatedHoldings,
    stats: {
      totalCountries: aggregatedGeo.length,
      totalHoldings: aggregatedHoldings.length,
      topHolding: aggregatedHoldings[0] || null,
      topCountry: aggregatedGeo[0] || null,
    },
  }
}
