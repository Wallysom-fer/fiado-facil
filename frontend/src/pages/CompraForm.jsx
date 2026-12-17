import { useNavigate, useSearchParams } from 'react-router-dom'
import { useState } from 'react'
import Alerta from '../components/Alerta'
import ItensCompraForm from '../components/ItensCompraForm'
import Link from '../components/Link'
import Loading from '../components/Loading'
import { useCarregar } from '../hooks/useCarregar'
import { clienteService } from '../services/clienteService'
import { compraService } from '../services/compraService'
import { hojeISO } from '../utils/formatarData'
import { novoItem, prepararItens } from '../utils/itensCompra'

function Formulario({ clientes, clienteInicial }) {
  const navegar = useNavigate()
  const [clienteId, setClienteId] = useState(clienteInicial ?? '')
  const [itens, setItens] = useState(() => [novoItem()])
  const [data, setData] = useState(hojeISO())
  const [observacao, setObservacao] = useState('')
  const [erro, setErro] = useState('')
  const [enviando, setEnviando] = useState(false)

  async function salvar(e) {
    e.preventDefault()
    if (!clienteId) return setErro('Selecione o cliente.')
    const preparo = prepararItens(itens)
    if (preparo.erro) return setErro(preparo.erro)
    if (!data) return setErro('Informe a data da compra.')

    setEnviando(true)
    setErro('')
    try {
      const compra = await compraService.registrar({
        cliente_id: Number(clienteId),
        itens: preparo.itens,
        data_compra: data,
        observacao: observacao.trim() || null,
      })
      navegar(`/compras/${compra.id}?ok=criada`)
    } catch (err) {
      setErro(err.message)
      setEnviando(false)
    }
  }

  return (
    <>
      <h1>Registrar Fiado</h1>
      <p className="subtitulo">Adicione uma nova compra fiada.</p>

      {clientes.length === 0 ? (
        <div className="cartao formulario">
          <p className="vazio">Você precisa cadastrar um cliente antes de registrar um fiado.</p>
          <div className="acoes">
            <Link para="/clientes/novo" className="btn btn-primario">Cadastrar cliente</Link>
          </div>
        </div>
      ) : (
        <form className="cartao formulario formulario-largo" onSubmit={salvar} noValidate>
          <div className="campo">
            <label htmlFor="cliente">Cliente</label>
            <select id="cliente" value={clienteId} onChange={(e) => setClienteId(e.target.value)}>
              <option value="">Selecione um cliente…</option>
              {clientes.map((c) => (
                <option key={c.id} value={c.id}>{c.nome}</option>
              ))}
            </select>
          </div>

          <ItensCompraForm itens={itens} onChange={setItens} />

          <div className="campo">
            <label htmlFor="data">Data da compra</label>
            <input id="data" type="date" value={data} onChange={(e) => setData(e.target.value)} />
          </div>
          <div className="campo">
            <label htmlFor="obs">Observação (opcional)</label>
            <textarea id="obs" rows={3} value={observacao} onChange={(e) => setObservacao(e.target.value)} />
          </div>

          <Alerta>{erro}</Alerta>
          <div className="acoes">
            <Link para={clienteInicial ? `/clientes/${clienteInicial}` : '/compras'} className="btn btn-neutro">
              Cancelar
            </Link>
            <button type="submit" className="btn btn-primario" disabled={enviando}>
              {enviando ? 'Salvando…' : 'Salvar'}
            </button>
          </div>
        </form>
      )}
    </>
  )
}

export default function CompraForm() {
  const [query] = useSearchParams()
  const { dados, erro, carregando } = useCarregar(() => clienteService.listar())
  if (carregando && !dados) return <Loading />
  if (!dados) return <Alerta>{erro}</Alerta>
  return <Formulario clientes={dados} clienteInicial={query.get('cliente') ?? undefined} />
}
