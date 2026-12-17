import { Outlet } from 'react-router-dom'
import Redirecionar from '../components/Redirecionar'
import { useAuth } from '../hooks/useAuth'

/** Login e cadastro: quem já está autenticado vai direto para o início. */
export default function PublicRoute() {
  const { autenticado } = useAuth()
  return autenticado ? <Redirecionar para="/" /> : <Outlet />
}
