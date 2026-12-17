const API_URL = (import.meta.env.VITE_API_URL || 'http://localhost:8000').replace(/\/$/, '')

export const CHAVE_TOKEN = 'fiadofacil.token'

export class ApiError extends Error {
  constructor(mensagem, status) {
    super(mensagem)
    this.name = 'ApiError'
    this.status = status
  }
}

let aoSessaoExpirar = () => {}

/** Registra a função chamada quando a API responde 401 numa rota autenticada. */
export function definirAoSessaoExpirar(fn) {
  aoSessaoExpirar = fn
}

export function lerToken() {
  try {
    return localStorage.getItem(CHAVE_TOKEN)
  } catch {
    return null
  }
}

/**
 * Chamada HTTP padrão: envia o JWT, converte erros em ApiError com
 * mensagem em português e devolve o JSON (ou null em respostas 204).
 */
export async function api(caminho, { metodo = 'GET', corpo, query, publica = false } = {}) {
  const url = new URL(API_URL + caminho)
  Object.entries(query ?? {}).forEach(([k, v]) => {
    if (v !== undefined && v !== null && v !== '') url.searchParams.set(k, v)
  })

  const headers = {}
  if (corpo !== undefined) headers['Content-Type'] = 'application/json'
  const token = lerToken()
  if (token && !publica) headers.Authorization = `Bearer ${token}`

  let resposta
  try {
    resposta = await fetch(url, {
      method: metodo,
      headers,
      body: corpo !== undefined ? JSON.stringify(corpo) : undefined,
    })
  } catch {
    throw new ApiError('Não foi possível conectar ao servidor. Tente novamente.', 0)
  }

  if (resposta.status === 204) return null
  const dados = await resposta.json().catch(() => null)

  if (!resposta.ok) {
    if (resposta.status === 401 && !publica) aoSessaoExpirar()
    const detalhe = typeof dados?.detail === 'string' ? dados.detail : null
    throw new ApiError(detalhe || 'Ocorreu um erro inesperado.', resposta.status)
  }
  return dados
}
