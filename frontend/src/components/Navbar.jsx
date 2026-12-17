import { useLocation } from 'react-router-dom'
import { useAuth } from '../hooks/useAuth'
import Link from './Link'
import Logo from './Logo'

const icone = (d) => (
  <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    {d}
  </svg>
)

const ITENS = [
  {
    para: '/',
    rotulo: 'Início',
    exato: true,
    icone: icone(<path d="M3 11l9-8 9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z" />),
  },
  {
    para: '/clientes',
    rotulo: 'Clientes',
    icone: icone(<><circle cx="12" cy="8" r="4" /><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7" /></>),
  },
  {
    para: '/compras',
    rotulo: 'Compras',
    exceto: '/compras/nova',
    icone: icone(<><path d="M6 3h12v18l-3-2-3 2-3-2-3 2z" /><path d="M9 8h6M9 12h6" /></>),
  },
  {
    para: '/compras/nova',
    rotulo: 'Registrar fiado',
    exato: true,
    icone: icone(<path d="M12 5v14M5 12h14" />),
  },
  {
    para: '/pagamentos',
    rotulo: 'Pagamentos',
    icone: icone(<><rect x="3" y="5" width="18" height="14" rx="2" /><path d="M3 10h18" /></>),
  },
]

function ativo(item, caminho) {
  if (item.exato) return caminho === item.para
  if (item.exceto && caminho === item.exceto) return false
  return caminho === item.para || caminho.startsWith(`${item.para}/`)
}

export default function Navbar() {
  const { sair, usuario } = useAuth()
  const { pathname: caminho } = useLocation()

  return (
    <aside className="navbar">
      <div className="navbar-topo">
        <Link para="/" aria-label="FiadoFácil — início">
          <Logo tema="claro" />
        </Link>
      </div>

      <nav aria-label="Principal">
        <ul className="navbar-lista">
          {ITENS.map((item) => (
            <li key={item.para}>
              <Link
                para={item.para}
                className={`navbar-item ${ativo(item, caminho) ? 'ativo' : ''}`}
                aria-current={ativo(item, caminho) ? 'page' : undefined}
              >
                {item.icone}
                {item.rotulo}
              </Link>
            </li>
          ))}
          <li>
            <button type="button" className="navbar-item navbar-sair" onClick={sair}>
              Sair
            </button>
          </li>
        </ul>
      </nav>

      <div className="navbar-rodape">
        {usuario && <strong>{usuario.nome}</strong>}
        Organização
        <br />
        para o seu negócio!
      </div>
    </aside>
  )
}