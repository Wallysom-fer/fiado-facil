import { useParams, useSearchParams } from 'react-router-dom'
import Alerta from '../components/Alerta'
import Link from '../components/Link'
import Loading from '../components/Loading'
import { useCarregar } from '../hooks/useCarregar'
import { clienteService } from '../services/clienteService'
import { formatarData } from '../utils/formatarData'
import { formatarMoeda } from '../utils/formatarMoeda'

const MENSAGENS = {
  criado: 'Cliente cadastrado com sucesso!',
  atualizado: 'Dados do cliente atualizados com sucesso!',
}

export default function ClienteDetalhe() {
  const { id } = useParams()
  const [query] = useSearchParams()
  const cliente = useCarregar(() => clienteService.obter(id), id)
  const historico = useCarregar(() => clienteService.historico(id), id)

  const erro = cliente.erro || historico.erro
  if (cliente.carregando && !cliente.dados) return <Loading />
  if (!cliente.dados) {
    return (
      <>
        <Alerta>{erro}</Alerta>
        <Link para="/clientes" className="link-voltar">← Voltar</Link>
      </>
    )
  }

  const c = cliente.dados
  return (
    <>
      <Link para="/clientes" className="link-voltar">← Voltar</Link>
      {MENSAGENS[query.get('ok')] && <Alerta tipo="sucesso">{MENSAGENS[query.get('ok')]}</Alerta>}

      <div className="cabecalho-pagina cabecalho-cliente">
        <div>
          <h1>{c.nome}</h1>
          <p className="subtitulo">{c.telefone}</p>
          {c.observacao && <p className="observacao">{c.observacao}</p>}
        </div>
        <div className={`saldo-destaque ${c.saldo_devedor > 0 ? '' : 'saldo-quitado'}`}>
          <span>Saldo Devedor</span>
          <strong>{formatarMoeda(c.saldo_devedor)}</strong>
        </div>
      </div>

      <div className="acoes acoes-inicio">
        <Link para={`/compras/nova?cliente=${c.id}`} className="btn btn-primario">Registrar fiado</Link>
        <Link para={`/pagamentos?cliente=${c.id}`} className="btn btn-claro">Registrar pagamento</Link>
        <Link para={`/clientes/${c.id}/editar`} className="btn btn-neutro">Editar</Link>
      </div>

      <section className="cartao" aria-labelledby="titulo-historico">
        <h2 id="titulo-historico">Histórico</h2>
        <Alerta>{historico.erro}</Alerta>
        {historico.carregando && !historico.dados && <Loading />}
        {historico.dados?.length === 0 && <p className="vazio">Este cliente ainda não possui movimentações.</p>}
        <ul className="lista">
          {historico.dados?.map((m) => (
            <li key={`${m.tipo}-${m.id}`} className="lista-item">
              <Link para={`/compras/${m.compra_id}`} className="lista-link">
                <div>
                  <strong>{m.tipo === 'compra' ? `Compra: ${m.descricao}` : m.descricao}</strong>
                  <small>{formatarData(m.data)}</small>
                </div>
                <span className={m.tipo === 'compra' ? 'valor-devido' : 'valor-pago'}>
                  {formatarMoeda(m.valor)}
                </span>
              </Link>
            </li>
          ))}
        </ul>
      </section>
    </>
  )
}
