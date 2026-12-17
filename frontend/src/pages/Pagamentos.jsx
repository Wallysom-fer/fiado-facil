import { useSearchParams } from 'react-router-dom'
import { useState } from 'react'
import Alerta from '../components/Alerta'
import Link from '../components/Link'
import Loading from '../components/Loading'
import { useCarregar } from '../hooks/useCarregar'
import { clienteService } from '../services/clienteService'
import { compraService } from '../services/compraService'
import { pagamentoService } from '../services/pagamentoService'
import { formatarData, hojeISO } from '../utils/formatarData'
import { formatarMoeda, lerValor } from '../utils/formatarMoeda'

const paraTexto = (n) => Number(n).toFixed(2).replace('.', ',')

export default function Pagamentos() {
  const [query] = useSearchParams()
  const [clienteId, setClienteId] = useState(query.get('cliente') ?? '')
  const [compraEscolhida, setCompraEscolhida] = useState('')
  const [valor, setValor] = useState('')
  const [data, setData] = useState(hojeISO())
  const [observacao, setObservacao] = useState('')
  const [erro, setErro] = useState('')
  const [sucesso, setSucesso] = useState('')
  const [enviando, setEnviando] = useState(false)

  const clientes = useCarregar(() => clienteService.listar())
  const compras = useCarregar(
    () => (clienteId ? compraService.listar(clienteId) : Promise.resolve([])),
    String(clienteId),
  )
  const pagamentos = useCarregar(() => pagamentoService.listar())

  // Só compras com saldo podem receber pagamento (RN10).
  const abertas = (compras.dados ?? []).filter((c) => c.saldo_restante > 0)
  const compra = abertas.find((c) => String(c.id) === String(compraEscolhida)) ?? abertas[0]

  function trocarCliente(id) {
    setClienteId(id)
    setCompraEscolhida('')
    setValor('')
    setSucesso('')
  }

  async function salvar(e) {
    e.preventDefault()
    setSucesso('')
    if (!clienteId) return setErro('Selecione o cliente.')
    if (!compra) return setErro('Este cliente não possui compras com saldo a pagar.')
    const valorNumerico = lerValor(valor)
    if (!(valorNumerico > 0)) return setErro('Informe um valor pago maior que zero.')
    if (valorNumerico > compra.saldo_restante + 0.001)
      return setErro(`O valor excede o saldo da compra (${formatarMoeda(compra.saldo_restante)}).`)
    if (!data) return setErro('Informe a data do pagamento.')

    setEnviando(true)
    setErro('')
    try {
      await pagamentoService.registrar({
        compra_id: compra.id,
        valor_pago: valorNumerico,
        data_pagamento: data,
        observacao: observacao.trim() || null,
      })
      setSucesso(`Pagamento de ${formatarMoeda(valorNumerico)} registrado com sucesso!`)
      setValor('')
      setObservacao('')
      setCompraEscolhida('')
      compras.recarregar()
      pagamentos.recarregar()
    } catch (err) {
      setErro(err.message)
    } finally {
      setEnviando(false)
    }
  }

  if (clientes.carregando && !clientes.dados) return <Loading />

  return (
    <>
      <h1>Registrar Pagamento</h1>
      <p className="subtitulo">Informe o pagamento de um cliente.</p>

      <form className="cartao formulario" onSubmit={salvar} noValidate>
        <Alerta tipo="sucesso">{sucesso}</Alerta>

        <div className="campo">
          <label htmlFor="cliente">Cliente</label>
          <select id="cliente" value={clienteId} onChange={(e) => trocarCliente(e.target.value)}>
            <option value="">Selecione um cliente…</option>
            {clientes.dados?.map((c) => (
              <option key={c.id} value={c.id}>
                {c.nome}{c.saldo_devedor > 0 ? ` — deve ${formatarMoeda(c.saldo_devedor)}` : ''}
              </option>
            ))}
          </select>
        </div>

        {clienteId && !compras.carregando && abertas.length === 0 && (
          <Alerta tipo="info">Este cliente não possui compras com saldo a pagar.</Alerta>
        )}

        {abertas.length > 0 && (
          <div className="campo">
            <label htmlFor="compra">Compra</label>
            <select id="compra" value={compra?.id ?? ''} onChange={(e) => setCompraEscolhida(e.target.value)}>
              {abertas.map((c) => (
                <option key={c.id} value={c.id}>
                  {formatarData(c.data_compra)} — {c.descricao_resumo} (saldo {formatarMoeda(c.saldo_restante)})
                </option>
              ))}
            </select>
          </div>
        )}

        <div className="campo">
          <label htmlFor="valor">Valor pago (R$)</label>
          <div className="campo-senha">
            <input id="valor" inputMode="decimal" placeholder="50,00" value={valor} onChange={(e) => setValor(e.target.value)} />
            {compra && (
              <button type="button" className="btn btn-claro" onClick={() => setValor(paraTexto(compra.saldo_restante))}>
                Quitar
              </button>
            )}
          </div>
        </div>
        <div className="campo">
          <label htmlFor="data">Data do pagamento</label>
          <input id="data" type="date" value={data} onChange={(e) => setData(e.target.value)} />
        </div>
        <div className="campo">
          <label htmlFor="obs">Observação (opcional)</label>
          <textarea id="obs" rows={2} value={observacao} onChange={(e) => setObservacao(e.target.value)} />
        </div>

        <Alerta>{erro || clientes.erro || compras.erro}</Alerta>
        <button type="submit" className="btn btn-primario btn-bloco" disabled={enviando || !compra}>
          {enviando ? 'Salvando…' : '✓ Salvar Pagamento'}
        </button>
      </form>

      <section className="cartao" aria-labelledby="titulo-recebidos">
        <h2 id="titulo-recebidos">Pagamentos recebidos</h2>
        <Alerta>{pagamentos.erro}</Alerta>
        {pagamentos.carregando && !pagamentos.dados && <Loading />}
        {pagamentos.dados?.length === 0 && <p className="vazio">Nenhum pagamento registrado ainda.</p>}
        <ul className="lista">
          {pagamentos.dados?.map((p) => (
            <li key={p.id} className="lista-item">
              <Link para={`/compras/${p.compra_id}`} className="lista-link">
                <div>
                  <strong>{p.cliente_nome}</strong>
                  <small>{formatarData(p.data_pagamento)}</small>
                </div>
                <span className="valor-pago">{formatarMoeda(p.valor_pago)}</span>
              </Link>
            </li>
          ))}
        </ul>
      </section>
    </>
  )
}
