import { NextResponse } from "next/server"
import { calculatePortfolioData } from "@/lib/data"
import type { ETFWeight } from "@/lib/types"

export async function POST(request: Request) {
  try {
    const body = await request.json()
    const { weights } = body as { weights: ETFWeight[] }

    if (!weights || !Array.isArray(weights)) {
      return NextResponse.json(
        { error: "Invalid weights provided" },
        { status: 400 }
      )
    }

    const portfolioData = await calculatePortfolioData(weights)

    return NextResponse.json(portfolioData)
  } catch (error) {
    console.error("Error calculating portfolio:", error)
    return NextResponse.json(
      { error: "Failed to calculate portfolio data" },
      { status: 500 }
    )
  }
}
