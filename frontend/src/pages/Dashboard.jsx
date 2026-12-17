import Alerta from '../components/Alerta'
import Link from '../components/Link'
import Loading from '../components/Loading'
import { useAuth } from '../hooks/useAuth'
import { useCarregar } from '../hooks/useCarregar'
import { dashboardService } from '../services/dashboardService'
import { formatarData } from '../utils/formatarData'
import { formatarMoeda } from '../utils/formatarMoeda'

export default function Dashboard() {
  const { usuario } = useAuth()
  const { dados, erro, carregando } = useCarregar(() => dashboardService.obter())
  const primeiroNome = usuario?.nome?.split(' ')[0] ?? ''

  return (
    <>
      <h1>Olá, {primeiroNome}!</h1>
      <p className="subtitulo">Confira um resumo das suas vendas fiadas.</p>

      <Alerta>{erro}</Alerta>
      {carregando && !dados && <Loading />}

      {dados && (
        <>
          <section className="indicadores" aria-label="Indicadores">
            <div className="indicador indicador-verde">
              <strong>{formatarMoeda(dados.total_a_receber)}</strong>
              <span>Total a receber</span>
            </div>
            <div className="indicador indicador-azul">
              <strong>{dados.total_clientes}</strong>
              <span>Clientes cadastrados</span>
            </div>
            <div className="indicador indicador-lilas">
              <strong>{dados.total_compras}</strong>
              <span>Compras fiadas</span>
            </div>
          </section>

          <div className="dashboard-grade">
            <section className="cartao" aria-labelledby="titulo-recentes">
              <div className="cartao-cabecalho">
                <h2 id="titulo-recentes">Últimos registros</h2>
                <Link para="/compras" className="link-destaque">
                  Ver todos →
                </Link>
              </div>
              {dados.registros_recentes.length === 0 ? (
                <p className="vazio">Nenhuma compra registrada ainda.</p>
              ) : (
                <ul className="lista">
                  {dados.registros_recentes.map((r) => (
                    <li key={r.id} className="lista-item">
                      <Link para={`/compras/${r.id}`} className="lista-link">
                        <div>
                          <strong>{r.cliente_nome}</strong>
                          <small>{r.descricao_resumo}</small>
                        </div>
                        <span className="lista-data">{formatarData(r.data_compra)}</span>
                        <span className="selo selo-vermelho">{formatarMoeda(r.valor_total)}</span>
                      </Link>
                    </li>
                  ))}
                </ul>
              )}
            </section>

            <div className="atalhos">
              <Link para="/clientes/novo" className="atalho atalho-escuro">
                Cadastrar Cliente
              </Link>
              <Link para="/compras/nova" className="atalho atalho-claro">
                Registrar Fiado
              </Link>
            </div>
          </div>
        </>
      )}
    </>
  )
}
