import {
  ResponsiveContainer,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
} from 'recharts'

function EvaluationChart({ data }) {
  return (
    <ResponsiveContainer width="100%" height="100%">
      <AreaChart data={data}>
        <defs>
          <linearGradient id="activityGradient" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#5689fa" stopOpacity={0.25} />
            <stop offset="100%" stopColor="#5689fa" stopOpacity={0} />
          </linearGradient>
        </defs>

        <CartesianGrid stroke="#222d40" strokeDasharray="3 3" vertical={false} />
        <XAxis dataKey="day" stroke="#75839a" tickLine={false} axisLine={false} />
        <YAxis stroke="#75839a" tickLine={false} axisLine={false} />

        <Tooltip
          contentStyle={{
            background: '#111b2c',
            border: '1px solid #2a3850',
            borderRadius: '8px',
            color: '#fff',
          }}
        />

        <Area
          type="monotone"
          dataKey="tests"
          stroke="#5689fa"
          strokeWidth={2}
          fill="url(#activityGradient)"
        />
      </AreaChart>
    </ResponsiveContainer>
  )
}

export default EvaluationChart
