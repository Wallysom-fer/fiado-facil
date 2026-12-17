import Alerta from '../components/Alerta'
import Link from '../components/Link'
import Loading from '../components/Loading'
import { useCarregar } from '../hooks/useCarregar'
import { compraService } from '../services/compraService'
import { formatarData } from '../utils/formatarData'
import { formatarMoeda } from '../utils/formatarMoeda'

export default function Compras() {
  const { dados: compras, erro, carregando } = useCarregar(() => compraService.listar())

  return (
    <>
      <div className="cabecalho-pagina">
        <div>
          <h1>Compras</h1>
          <p className="subtitulo">Todas as compras fiadas registradas.</p>
        </div>
        <Link para="/compras/nova" className="btn btn-primario">
          + Registrar fiado
        </Link>
      </div>

      <Alerta>{erro}</Alerta>
      {carregando && !compras && <Loading />}

      {compras && (
        <div className="tabela-container">
          <table className="tabela">
            <thead>
              <tr>
                <th>Data</th>
                <th>Cliente</th>
                <th>Produtos</th>
                <th>Total</th>
                <th>Saldo</th>
                <th>Ações</th>
              </tr>
            </thead>
            <tbody>
              {compras.length === 0 && (
                <tr>
                  <td colSpan={6} className="vazio">Nenhuma compra registrada ainda.</td>
                </tr>
              )}
              {compras.map((c) => (
                <tr key={c.id}>
                  <td data-rotulo="Data">{formatarData(c.data_compra)}</td>
                  <td data-rotulo="Cliente">{c.cliente_nome}</td>
                  <td data-rotulo="Produtos">{c.descricao_resumo}</td>
                  <td data-rotulo="Total">{formatarMoeda(c.valor_total)}</td>
                  <td data-rotulo="Saldo">
                    <span className={`selo ${c.saldo_restante > 0 ? 'selo-vermelho' : 'selo-verde'}`}>
                      {c.saldo_restante > 0 ? formatarMoeda(c.saldo_restante) : 'Quitada'}
                    </span>
                  </td>
                  <td data-rotulo="Ações">
                    <Link para={`/compras/${c.id}`} className="btn btn-neutro btn-pequeno">Ver</Link>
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
