import { api } from './api'

export const pagamentoService = {
  listar: (clienteId) => api('/pagamentos', { query: { cliente_id: clienteId } }),
  registrar: (dados) => api('/pagamentos', { metodo: 'POST', corpo: dados }),
}
