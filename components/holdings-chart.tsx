"use client"

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Cell,
} from "recharts"
import type { HoldingExposure } from "@/lib/types"

interface HoldingsChartProps {
  data: HoldingExposure[]
  limit?: number
}

const CHART_COLORS = [
  "hsl(142, 71%, 45%)",
  "hsl(142, 71%, 42%)",
  "hsl(142, 71%, 38%)",
  "hsl(142, 71%, 35%)",
  "hsl(142, 71%, 32%)",
]

export function HoldingsChart({ data, limit = 30 }: HoldingsChartProps) {
  const chartData = data.slice(0, limit).reverse().map((item) => ({
    ...item,
    label: `${item.Nome.slice(0, 20)}${item.Nome.length > 20 ? "..." : ""} (${item.Ticker})`,
  }))

  return (
    <div className="w-full h-[700px]">
      <ResponsiveContainer width="100%" height="100%">
        <BarChart data={chartData} layout="vertical" margin={{ left: 20, right: 40 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="hsl(var(--border))" horizontal={false} />
          <XAxis
            type="number"
            tick={{ fill: "hsl(var(--muted-foreground))", fontSize: 12 }}
            axisLine={{ stroke: "hsl(var(--border))" }}
            tickLine={{ stroke: "hsl(var(--border))" }}
            tickFormatter={(value) => `${value}%`}
          />
          <YAxis
            dataKey="label"
            type="category"
            tick={{ fill: "hsl(var(--muted-foreground))", fontSize: 10 }}
            axisLine={{ stroke: "hsl(var(--border))" }}
            tickLine={{ stroke: "hsl(var(--border))" }}
            width={160}
          />
          <Tooltip
            contentStyle={{
              backgroundColor: "hsl(var(--card))",
              border: "1px solid hsl(var(--border))",
              borderRadius: "8px",
              color: "hsl(var(--foreground))",
            }}
            formatter={(value: number) => [`${value.toFixed(2)}%`, "Peso"]}
            labelFormatter={(label) => label}
            labelStyle={{ color: "hsl(var(--foreground))", fontWeight: 600 }}
          />
          <Bar dataKey="Percentuale" radius={[0, 4, 4, 0]}>
            {chartData.map((_, index) => (
              <Cell
                key={`cell-${index}`}
                fill={CHART_COLORS[Math.min(index % CHART_COLORS.length, CHART_COLORS.length - 1)]}
              />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}
