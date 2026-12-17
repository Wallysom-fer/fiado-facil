import { useNavigate, useParams } from 'react-router-dom'
import { useState } from 'react'
import Alerta from '../components/Alerta'
import ConfirmDialog from '../components/ConfirmDialog'
import Link from '../components/Link'
import Loading from '../components/Loading'
import { useCarregar } from '../hooks/useCarregar'
import { clienteService } from '../services/clienteService'
import { formatarTelefone } from '../utils/formatarTelefone'

function Formulario({ cliente }) {
  const navegar = useNavigate()
  const editando = Boolean(cliente)
  const [nome, setNome] = useState(cliente?.nome ?? '')
  const [telefone, setTelefone] = useState(cliente?.telefone ?? '')
  const [observacao, setObservacao] = useState(cliente?.observacao ?? '')
  const [erro, setErro] = useState('')
  const [enviando, setEnviando] = useState(false)
  const [confirmandoExclusao, setConfirmandoExclusao] = useState(false)

  const voltar = editando ? `/clientes/${cliente.id}` : '/clientes'

  async function salvar(e) {
    e.preventDefault()
    if (!nome.trim()) return setErro('Informe o nome completo do cliente.')
    if (!telefone.trim()) return setErro('Informe o telefone do cliente.')

    setEnviando(true)
    setErro('')
    const dados = { nome: nome.trim(), telefone: telefone.trim(), observacao: observacao.trim() || null }
    try {
      const salvo = editando
        ? await clienteService.atualizar(cliente.id, dados)
        : await clienteService.criar(dados)
      navegar(`/clientes/${salvo.id}?ok=${editando ? 'atualizado' : 'criado'}`)
    } catch (err) {
      setErro(err.message)
      setEnviando(false)
    }
  }

  async function excluir() {
    setEnviando(true)
    try {
      await clienteService.excluir(cliente.id)
      navegar('/clientes?ok=excluido')
    } catch (err) {
      setConfirmandoExclusao(false)
      setErro(err.message)
      setEnviando(false)
    }
  }

  return (
    <>
      <h1>{editando ? 'Editar Cliente' : 'Cadastrar Cliente'}</h1>
      <p className="subtitulo">
        {editando ? 'Atualize os dados do cliente.' : 'Informe os dados do novo cliente.'}
      </p>

      <form className="cartao formulario" onSubmit={salvar} noValidate>
        <div className="campo">
          <label htmlFor="nome">Nome completo</label>
          <input id="nome" value={nome} maxLength={100} onChange={(e) => setNome(e.target.value)} autoFocus />
        </div>
        <div className="campo">
          <label htmlFor="telefone">Telefone</label>
          <input
            id="telefone"
            type="tel"
            inputMode="tel"
            placeholder="(84) 98765-4321"
            value={telefone}
            onChange={(e) => setTelefone(formatarTelefone(e.target.value))}
          />
        </div>
        <div className="campo">
          <label htmlFor="observacao">Observação (opcional)</label>
          <textarea id="observacao" rows={3} value={observacao} onChange={(e) => setObservacao(e.target.value)} />
        </div>

        <Alerta>{erro}</Alerta>
        <div className="acoes acoes-entre">
          {editando ? (
            <button type="button" className="btn btn-perigo-claro" onClick={() => setConfirmandoExclusao(true)} disabled={enviando}>
              Excluir cliente
            </button>
          ) : (
            <span />
          )}
          <div className="acoes">
            <Link para={voltar} className="btn btn-neutro">
              Cancelar
            </Link>
            <button type="submit" className="btn btn-primario" disabled={enviando}>
              {enviando ? 'Salvando…' : 'Salvar'}
            </button>
          </div>
        </div>
      </form>

      {confirmandoExclusao && (
        <ConfirmDialog
          titulo="Excluir cliente?"
          mensagem={`Deseja realmente excluir ${cliente.nome}? Clientes com compras registradas não podem ser excluídos.`}
          confirmarTexto="Excluir"
          perigo
          processando={enviando}
          onConfirmar={excluir}
          onCancelar={() => setConfirmandoExclusao(false)}
        />
      )}
    </>
  )
}

export default function ClienteForm() {
  const { id } = useParams()
  const { dados, erro, carregando } = useCarregar(
    () => (id ? clienteService.obter(id) : Promise.resolve(null)),
    id ?? 'novo',
  )

  if (carregando) return <Loading />
  if (erro) {
    return (
      <>
        <Alerta>{erro}</Alerta>
        <Link para="/clientes" className="link-voltar">← Voltar</Link>
      </>
    )
  }
  return <Formulario cliente={dados} />
}
