import Modal from './Modal'

export default function ConfirmDialog({
  titulo,
  mensagem,
  confirmarTexto = 'Confirmar',
  perigo = false,
  processando = false,
  onConfirmar,
  onCancelar,
}) {
  return (
    <Modal titulo={titulo} onFechar={onCancelar}>
      <p className="modal-texto">{mensagem}</p>
      <div className="acoes">
        <button type="button" className="btn btn-neutro" onClick={onCancelar} disabled={processando}>
          Cancelar
        </button>
        <button
          type="button"
          className={`btn ${perigo ? 'btn-perigo' : 'btn-primario'}`}
          onClick={onConfirmar}
          disabled={processando}
        >
          {processando ? 'Aguarde…' : confirmarTexto}
        </button>
      </div>
    </Modal>
  )
}
