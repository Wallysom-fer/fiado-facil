import { useParams, useSearchParams } from 'react-router-dom'
import { useState } from 'react'
import Alerta from '../components/Alerta'
import Link from '../components/Link'
import Loading from '../components/Loading'
import PagamentoModal from '../components/PagamentoModal'
import { useCarregar } from '../hooks/useCarregar'
import { compraService } from '../services/compraService'
import { formatarData } from '../utils/formatarData'
import { formatarMoeda } from '../utils/formatarMoeda'

export default function CompraDetalhe() {
  const { id } = useParams()
  const [query] = useSearchParams()
  const { dados: compra, erro, carregando, recarregar } = useCarregar(() => compraService.obter(id), id)
  const [pagando, setPagando] = useState(false)
  const [sucesso, setSucesso] = useState(query.get('ok') === 'criada' ? 'Compra registrada com sucesso!' : '')

  if (carregando && !compra) return <Loading />
  if (!compra) {
    return (
      <>
        <Alerta>{erro}</Alerta>
        <Link para="/compras" className="link-voltar">← Voltar</Link>
      </>
    )
  }

  function aoPagar(pagamento) {
    setPagando(false)
    setSucesso(`Pagamento de ${formatarMoeda(pagamento.valor_pago)} registrado com sucesso!`)
    recarregar()
  }

  const quitada = compra.saldo_restante <= 0
  return (
    <>
      <Link para={`/clientes/${compra.cliente_id}`} className="link-voltar">← Voltar ao cliente</Link>
      <Alerta tipo="sucesso">{sucesso}</Alerta>
      <Alerta>{erro}</Alerta>

      <div className="cabecalho-pagina cabecalho-cliente">
        <div>
          <h1>Compra de {formatarData(compra.data_compra)}</h1>
          <p className="subtitulo">
            Cliente: <Link para={`/clientes/${compra.cliente_id}`} className="link-destaque">{compra.cliente_nome}</Link>
          </p>
          {compra.observacao && <p className="observacao">{compra.observacao}</p>}
        </div>
        <div className={`saldo-destaque ${quitada ? 'saldo-quitado' : ''}`}>
          <span>{quitada ? 'Compra quitada' : 'Saldo restante'}</span>
          <strong>{formatarMoeda(compra.saldo_restante)}</strong>
        </div>
      </div>

      {!quitada && (
        <div className="acoes acoes-inicio">
          <button type="button" className="btn btn-primario" onClick={() => setPagando(true)}>
            Registrar pagamento
          </button>
        </div>
      )}

      <section className="cartao" aria-labelledby="titulo-itens">
        <h2 id="titulo-itens">Produtos</h2>
        <div className="tabela-container sem-borda">
          <table className="tabela">
            <thead>
              <tr><th>Produto</th><th>Qtd.</th><th>Valor unit.</th><th>Subtotal</th></tr>
            </thead>
            <tbody>
              {compra.itens.map((i) => (
                <tr key={i.id}>
                  <td data-rotulo="Produto">{i.descricao}</td>
                  <td data-rotulo="Qtd.">{i.quantidade}</td>
                  <td data-rotulo="Valor unit.">{formatarMoeda(i.valor_unitario)}</td>
                  <td data-rotulo="Subtotal">{formatarMoeda(i.subtotal)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <dl className="resumo">
          <div><dt>Valor total</dt><dd>{formatarMoeda(compra.valor_total)}</dd></div>
          <div><dt>Total pago</dt><dd className="valor-pago">{formatarMoeda(compra.total_pago)}</dd></div>
          <div><dt>Saldo restante</dt><dd className={quitada ? 'valor-pago' : 'valor-devido'}>{formatarMoeda(compra.saldo_restante)}</dd></div>
        </dl>
      </section>

      <section className="cartao" aria-labelledby="titulo-pagamentos">
        <h2 id="titulo-pagamentos">Pagamentos recebidos</h2>
        {compra.pagamentos.length === 0 ? (
          <p className="vazio">Nenhum pagamento registrado para esta compra.</p>
        ) : (
          <ul className="lista">
            {compra.pagamentos.map((p) => (
              <li key={p.id} className="lista-item lista-link">
                <div>
                  <strong>Pagamento recebido</strong>
                  <small>{formatarData(p.data_pagamento)}{p.observacao ? ` · ${p.observacao}` : ''}</small>
                </div>
                <span className="valor-pago">{formatarMoeda(p.valor_pago)}</span>
              </li>
            ))}
          </ul>
        )}
      </section>

      {pagando && <PagamentoModal compra={compra} onFechar={() => setPagando(false)} onSucesso={aoPagar} />}
    </>
  )
}
