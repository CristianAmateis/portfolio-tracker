"use client"

import { Treemap, ResponsiveContainer, Tooltip } from "recharts"
import type { GeoExposure } from "@/lib/types"

interface TreemapChartProps {
  data: GeoExposure[]
}

const COLORS = [
  "hsl(217, 91%, 60%)",
  "hsl(217, 91%, 50%)",
  "hsl(217, 91%, 45%)",
  "hsl(217, 91%, 40%)",
  "hsl(217, 91%, 35%)",
  "hsl(142, 71%, 45%)",
  "hsl(142, 71%, 40%)",
  "hsl(47, 96%, 53%)",
  "hsl(280, 65%, 60%)",
  "hsl(12, 76%, 61%)",
]

interface TreemapContentProps {
  x: number
  y: number
  width: number
  height: number
  name: string
  value: number
  index: number
}

const CustomizedContent = ({ x, y, width, height, name, value, index }: TreemapContentProps) => {
  const showLabel = width > 60 && height > 40

  return (
    <g>
      <rect
        x={x}
        y={y}
        width={width}
        height={height}
        fill={COLORS[index % COLORS.length]}
        stroke="hsl(var(--background))"
        strokeWidth={2}
        rx={4}
      />
      {showLabel && (
        <>
          <text
            x={x + width / 2}
            y={y + height / 2 - 8}
            textAnchor="middle"
            fill="#fff"
            fontSize={width > 80 ? 12 : 10}
            fontWeight={600}
          >
            {name.length > 12 ? `${name.slice(0, 10)}...` : name}
          </text>
          <text
            x={x + width / 2}
            y={y + height / 2 + 10}
            textAnchor="middle"
            fill="rgba(255,255,255,0.8)"
            fontSize={width > 80 ? 11 : 9}
          >
            {value.toFixed(1)}%
          </text>
        </>
      )}
    </g>
  )
}

export function TreemapChart({ data }: TreemapChartProps) {
  const treemapData = data
    .filter((item) => item.Percentuale > 0.1)
    .map((item) => ({
      name: item.Regione,
      value: item.Percentuale,
    }))

  return (
    <div className="w-full h-[400px]">
      <ResponsiveContainer width="100%" height="100%">
        <Treemap
          data={treemapData}
          dataKey="value"
          aspectRatio={4 / 3}
          stroke="hsl(var(--background))"
          content={<CustomizedContent x={0} y={0} width={0} height={0} name="" value={0} index={0} />}
        >
          <Tooltip
            contentStyle={{
              backgroundColor: "hsl(var(--card))",
              border: "1px solid hsl(var(--border))",
              borderRadius: "8px",
              color: "hsl(var(--foreground))",
            }}
            formatter={(value: number) => [`${value.toFixed(2)}%`, "Esposizione"]}
          />
        </Treemap>
      </ResponsiveContainer>
    </div>
  )
}
