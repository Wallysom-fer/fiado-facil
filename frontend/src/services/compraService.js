import { api } from './api'

export const compraService = {
  listar: (clienteId) => api('/compras', { query: { cliente_id: clienteId } }),
  obter: (id) => api(`/compras/${id}`),
  registrar: (dados) => api('/compras', { metodo: 'POST', corpo: dados }),
}
