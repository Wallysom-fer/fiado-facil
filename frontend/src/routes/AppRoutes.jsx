import { Route, Routes } from 'react-router-dom'
import Link from '../components/Link'
import Cadastro from '../pages/Cadastro'
import ClienteDetalhe from '../pages/ClienteDetalhe'
import ClienteForm from '../pages/ClienteForm'
import Clientes from '../pages/Clientes'
import CompraDetalhe from '../pages/CompraDetalhe'
import CompraForm from '../pages/CompraForm'
import Compras from '../pages/Compras'
import Dashboard from '../pages/Dashboard'
import Login from '../pages/Login'
import Pagamentos from '../pages/Pagamentos'
import PrivateRoute from './PrivateRoute'
import PublicRoute from './PublicRoute'

function NaoEncontrada() {
  return (
    <>
      <h1>Página não encontrada</h1>
      <p className="subtitulo">O endereço acessado não existe.</p>
      <Link para="/" className="link-voltar">
        ← Ir para o início
      </Link>
    </>
  )
}

export default function AppRoutes() {
  return (
    <Routes>
      <Route element={<PublicRoute />}>
        <Route path="/login" element={<Login />} />
        <Route path="/cadastro" element={<Cadastro />} />
      </Route>

      <Route element={<PrivateRoute />}>
        <Route path="/" element={<Dashboard />} />
        <Route path="/clientes" element={<Clientes />} />
        <Route path="/clientes/novo" element={<ClienteForm />} />
        <Route path="/clientes/:id" element={<ClienteDetalhe />} />
        <Route path="/clientes/:id/editar" element={<ClienteForm />} />
        <Route path="/compras" element={<Compras />} />
        <Route path="/compras/nova" element={<CompraForm />} />
        <Route path="/compras/:id" element={<CompraDetalhe />} />
        <Route path="/pagamentos" element={<Pagamentos />} />
        <Route path="*" element={<NaoEncontrada />} />
      </Route>
    </Routes>
  )
}
