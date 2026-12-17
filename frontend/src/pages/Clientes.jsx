import { useSearchParams } from 'react-router-dom'
import { useEffect, useState } from 'react'
import Alerta from '../components/Alerta'
import Link from '../components/Link'
import Loading from '../components/Loading'
import { useCarregar } from '../hooks/useCarregar'
import { clienteService } from '../services/clienteService'
import { formatarMoeda } from '../utils/formatarMoeda'

export default function Clientes() {
  const [query] = useSearchParams()
  const [busca, setBusca] = useState('')
  const [termo, setTermo] = useState('')

  // Aguarda o usuário parar de digitar antes de consultar a API (RF06).
  useEffect(() => {
    const t = setTimeout(() => setTermo(busca.trim()), 300)
    return () => clearTimeout(t)
  }, [busca])

  const { dados: clientes, erro, carregando } = useCarregar(() => clienteService.listar(termo), termo, { manter: true })

  return (
    <>
      <div className="cabecalho-pagina">
        <div>
          <h1>Clientes</h1>
          <p className="subtitulo">Gerencie seus clientes e veja quanto eles devem.</p>
        </div>
        <Link para="/clientes/novo" className="btn btn-primario">
          + Novo Cliente
        </Link>
      </div>

      {query.get('ok') === 'excluido' && <Alerta tipo="sucesso">Cliente excluído com sucesso.</Alerta>}
      <input
        className="busca"
        type="search"
        placeholder="Pesquisar por nome…"
        aria-label="Pesquisar clientes por nome"
        value={busca}
        onChange={(e) => setBusca(e.target.value)}
      />

      <Alerta>{erro}</Alerta>
      {carregando && !clientes && <Loading />}

      {clientes && (
        <div className="tabela-container">
          <table className="tabela">
            <thead>
              <tr>
                <th>Nome</th>
                <th>Telefone</th>
                <th>Saldo Devedor</th>
                <th>Ações</th>
              </tr>
            </thead>
            <tbody>
              {clientes.length === 0 && (
                <tr>
                  <td colSpan={4} className="vazio">
                    {termo ? 'Nenhum cliente encontrado para essa pesquisa.' : 'Você ainda não cadastrou clientes.'}
                  </td>
                </tr>
              )}
              {clientes.map((c) => (
                <tr key={c.id}>
                  <td data-rotulo="Nome">{c.nome}</td>
                  <td data-rotulo="Telefone">{c.telefone}</td>
                  <td data-rotulo="Saldo devedor">
                    <span className={`selo ${c.saldo_devedor > 0 ? 'selo-vermelho' : 'selo-verde'}`}>
                      {formatarMoeda(c.saldo_devedor)}
                    </span>
                  </td>
                  <td data-rotulo="Ações">
                    <div className="tabela-acoes">
                      <Link para={`/clientes/${c.id}`} className="btn btn-neutro btn-pequeno">
                        Ver
                      </Link>
                      <Link para={`/clientes/${c.id}/editar`} className="btn btn-neutro btn-pequeno">
                        Editar
                      </Link>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </>
  )
}
