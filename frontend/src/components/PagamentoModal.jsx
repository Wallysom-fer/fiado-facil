import { useState } from 'react'
import { pagamentoService } from '../services/pagamentoService'
import { hojeISO } from '../utils/formatarData'
import { formatarMoeda, lerValor } from '../utils/formatarMoeda'
import Alerta from './Alerta'
import Modal from './Modal'

const paraTexto = (n) => Number(n).toFixed(2).replace('.', ',')

/** Registra um pagamento (parcial ou total) de uma compra específica (RF14). */
export default function PagamentoModal({ compra, onFechar, onSucesso }) {
  const [valor, setValor] = useState(paraTexto(compra.saldo_restante))
  const [data, setData] = useState(hojeISO())
  const [observacao, setObservacao] = useState('')
  const [erro, setErro] = useState('')
  const [enviando, setEnviando] = useState(false)

  async function salvar(e) {
    e.preventDefault()
    const valorNumerico = lerValor(valor)
    if (!(valorNumerico > 0)) return setErro('Informe um valor pago maior que zero.')
    if (valorNumerico > compra.saldo_restante + 0.001)
      return setErro(`O valor excede o saldo restante (${formatarMoeda(compra.saldo_restante)}).`)
    if (!data) return setErro('Informe a data do pagamento.')

    setEnviando(true)
    setErro('')
    try {
      const pagamento = await pagamentoService.registrar({
        compra_id: compra.id,
        valor_pago: valorNumerico,
        data_pagamento: data,
        observacao: observacao.trim() || null,
      })
      onSucesso(pagamento)
    } catch (err) {
      setErro(err.message)
      setEnviando(false)
    }
  }

  return (
    <Modal titulo="Registrar pagamento" onFechar={onFechar}>
      <p className="modal-texto">
        Saldo restante da compra: <strong>{formatarMoeda(compra.saldo_restante)}</strong>
      </p>
      <form onSubmit={salvar} noValidate>
        <div className="campo">
          <label htmlFor="pm-valor">Valor pago (R$)</label>
          <input id="pm-valor" inputMode="decimal" value={valor} onChange={(e) => setValor(e.target.value)} autoFocus />
        </div>
        <div className="campo">
          <label htmlFor="pm-data">Data do pagamento</label>
          <input id="pm-data" type="date" value={data} onChange={(e) => setData(e.target.value)} />
        </div>
        <div className="campo">
          <label htmlFor="pm-obs">Observação (opcional)</label>
          <textarea id="pm-obs" rows={2} value={observacao} onChange={(e) => setObservacao(e.target.value)} />
        </div>
        <Alerta>{erro}</Alerta>
        <div className="acoes">
          <button type="button" className="btn btn-neutro" onClick={onFechar} disabled={enviando}>
            Cancelar
          </button>
          <button type="submit" className="btn btn-primario" disabled={enviando}>
            {enviando ? 'Salvando…' : '✓ Salvar pagamento'}
          </button>
        </div>
      </form>
    </Modal>
  )
}