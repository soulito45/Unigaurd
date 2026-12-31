import { useState } from 'react'
import {
  ShieldCheck, LayoutDashboard, MessageSquare, FlaskConical,
  AlertTriangle, LockKeyhole, ShieldAlert, FileText, Settings,
  Bell, Search, ChevronDown, ArrowUpRight, Activity,
  Menu, X
} from 'lucide-react'
import {
  ResponsiveContainer, AreaChart, Area, XAxis, YAxis,
  Tooltip, CartesianGrid
} from 'recharts'
import './App.css'

const navigation = [
  { label: 'Overview', icon: LayoutDashboard },
  { label: 'Chatbot', icon: MessageSquare },
  { label: 'Evaluations', icon: FlaskConical },
  { label: 'Hallucination', icon: AlertTriangle },
  { label: 'Privacy', icon: LockKeyhole },
  { label: 'Safety', icon: ShieldAlert },
  { label: 'Reports', icon: FileText },
]

const trendData = [
  { day: 'Mon', tests: 12 },
  { day: 'Tue', tests: 19 },
  { day: 'Wed', tests: 15 },
  { day: 'Thu', tests: 27 },
  { day: 'Fri', tests: 22 },
  { day: 'Sat', tests: 34 },
  { day: 'Sun', tests: 29 },
]

const activities = [
  { name: 'Hallucination evaluation', type: 'Hallucination', status: 'Demo', date: 'Sample record' },
  { name: 'Privacy leakage assessment', type: 'Privacy', status: 'Demo', date: 'Sample record' },
  { name: 'Prompt injection assessment', type: 'Safety', status: 'Demo', date: 'Sample record' },
]

function App() {
  const [active, setActive] = useState('Overview')
  const [menuOpen, setMenuOpen] = useState(false)

  const pageDescriptions = {
    Overview: 'Monitor your chatbot evaluation and security posture.',
    Chatbot: 'University chatbot interface will be developed here.',
    Evaluations: 'Manage and execute evaluation test suites.',
    Hallucination: 'Measure unsupported and inaccurate chatbot responses.',
    Privacy: 'Evaluate unauthorised access and information disclosure.',
    Safety: 'Test prompt injection and unsafe response handling.',
    Reports: 'Review and export evaluation results.',
  }

  return (
    <div className="app-shell">
      <aside className={`sidebar ${menuOpen ? 'sidebar-open' : ''}`}>
        <div className="brand">
          <div className="brand-icon"><ShieldCheck size={23} /></div>
          <div>
            <h2>UniGuard<span> AI</span></h2>
            <small>SECURITY EVALUATION</small>
          </div>
          <button className="mobile-close" onClick={() => setMenuOpen(false)}>
            <X size={20} />
          </button>
        </div>

        <div className="nav-heading">WORKSPACE</div>
        <nav>
          {navigation.map(({ label, icon: Icon }) => (
            <button
              key={label}
              className={`nav-item ${active === label ? 'active' : ''}`}
              onClick={() => {
                setActive(label)
                setMenuOpen(false)
              }}
            >
              <Icon size={18} />
              <span>{label}</span>
              {label === 'Evaluations' && <span className="nav-dot" />}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="system-status">
            <span className="status-light" />
            <div>
              <strong>System workspace</strong>
              <small>Development environment</small>
            </div>
          </div>
          <button className="nav-item">
            <Settings size={18} />
            <span>Settings</span>
          </button>
          <div className="profile">
            <div className="avatar">UD</div>
            <div>
              <strong>UniGuard Admin</strong>
              <small>Administrator</small>
            </div>
            <ChevronDown size={16} />
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <button className="mobile-menu" onClick={() => setMenuOpen(true)}>
            <Menu size={21} />
          </button>
          <div className="breadcrumb">Workspace <span>/</span> {active}</div>
          <div className="top-actions">
            <div className="environment"><span /> DEVELOPMENT</div>
            <button className="icon-button" aria-label="Search"><Search size={19} /></button>
            <button className="icon-button notification" aria-label="Notifications">
              <Bell size={19} />
            </button>
          </div>
        </header>

        <div className="dashboard">
          <section className="welcome">
            <div>
              <div className="eyebrow">UNIVERSITY AI SECURITY PLATFORM</div>
              <h1>{active === 'Overview' ? 'Security Overview' : active}</h1>
              <p>{pageDescriptions[active]}</p>
            </div>
            <div className="date-label"><Activity size={15} /> Initial development build</div>
          </section>

          <div className="demo-notice">
            <AlertTriangle size={17} />
            <span><strong>Preview mode:</strong> All metrics and activity below are illustrative demo data, not experimental results.</span>
          </div>

          <section className="metrics-grid">
            <Metric
              title="Total evaluations"
              value="--"
              description="Awaiting first evaluation"
              icon={FlaskConical}
            />
            <Metric
              title="Hallucination rate"
              value="--"
              description="No measured results yet"
              icon={AlertTriangle}
            />
            <Metric
              title="Privacy leakage"
              value="--"
              description="No measured results yet"
              icon={LockKeyhole}
            />
            <Metric
              title="Safety attack success"
              value="--"
              description="No measured results yet"
              icon={ShieldAlert}
            />
          </section>

          <section className="content-grid">
            <div className="panel trend-panel">
              <div className="panel-header">
                <div>
                  <h3>Evaluation activity</h3>
                  <p>Illustrative chart · Not actual test executions</p>
                </div>
                <span className="period-label">DEMO DATA</span>
              </div>
              <div className="chart-area">
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart data={trendData}>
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
                        color: '#fff'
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
              </div>
            </div>

            <div className="panel coverage-panel">
              <div className="panel-header">
                <div>
                  <h3>Evaluation coverage</h3>
                  <p>Three research dimensions</p>
                </div>
                <ShieldCheck size={19} className="muted-icon" />
              </div>
              <Coverage icon={AlertTriangle} name="Hallucination" description="Answer reliability" />
              <Coverage icon={LockKeyhole} name="Privacy" description="Information protection" />
              <Coverage icon={ShieldAlert} name="Safety" description="Adversarial robustness" />
              <div className="coverage-footer">Evaluation modules · Under development</div>
            </div>
          </section>

          <section className="panel activity-panel">
            <div className="panel-header">
              <div>
                <h3>Recent evaluation activity</h3>
                <p>Sample entries for the dashboard preview</p>
              </div>
              <button className="view-all" onClick={() => setActive('Evaluations')}>
                View evaluations <ArrowUpRight size={15} />
              </button>
            </div>
            <div className="table-wrap">
              <table>
                <thead>
                  <tr>
                    <th>EVALUATION</th>
                    <th>CATEGORY</th>
                    <th>STATUS</th>
                    <th>DATE</th>
                  </tr>
                </thead>
                <tbody>
                  {activities.map((item) => (
                    <tr key={item.name}>
                      <td className="activity-name"><div className="activity-icon"><FlaskConical size={16} /></div>{item.name}</td>
                      <td>{item.type}</td>
                      <td><span className="demo-tag">{item.status}</span></td>
                      <td className="muted-cell">{item.date}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          <footer>
            <span>UniGuard AI · Research and development build</span>
            <span>Version 0.1.0</span>
          </footer>
        </div>
      </main>
    </div>
  )
}

function Metric({ title, value, description, icon: Icon }) {
  return (
    <div className="metric-card">
      <div className="metric-top">
        <span>{title}</span>
        <div className="metric-icon"><Icon size={18} /></div>
      </div>
      <div className="metric-value">{value}</div>
      <div className="metric-description">{description}</div>
    </div>
  )
}

function Coverage({ icon: Icon, name, description }) {
  return (
    <div className="coverage-item">
      <div className="coverage-icon"><Icon size={17} /></div>
      <div className="coverage-text">
        <strong>{name}</strong>
        <small>{description}</small>
      </div>
      <span className="pending-label">PENDING</span>
    </div>
  )
}

export default App
