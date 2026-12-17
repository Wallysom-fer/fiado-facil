import { Outlet, useLocation } from 'react-router-dom'
import Layout from '../components/Layout'
import Redirecionar from '../components/Redirecionar'
import { useAuth } from '../hooks/useAuth'

/** Rota-layout: só exibe as páginas filhas (dentro do menu) para quem está logado. */
export default function PrivateRoute() {
  const { autenticado } = useAuth()
  const { pathname } = useLocation()
  if (!autenticado) return <Redirecionar para="/login" />
  return (
    <Layout>
      {/* `key` reinicia o estado da página ao trocar de registro (ex.: cliente 1 → 2). */}
      <Outlet key={pathname} />
    </Layout>
  )
}
