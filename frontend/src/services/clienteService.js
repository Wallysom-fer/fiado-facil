import { api } from './api'

export const clienteService = {
  listar: (busca) => api('/clientes', { query: { busca } }),
  obter: (id) => api(`/clientes/${id}`),
  historico: (id) => api(`/clientes/${id}/historico`),
  criar: (dados) => api('/clientes', { metodo: 'POST', corpo: dados }),
  atualizar: (id, dados) => api(`/clientes/${id}`, { metodo: 'PUT', corpo: dados }),
  excluir: (id) => api(`/clientes/${id}`, { metodo: 'DELETE' }),
}