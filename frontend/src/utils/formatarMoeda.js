const formatador = new Intl.NumberFormat('pt-BR', {
  style: 'currency',
  currency: 'BRL',
})

/** 80 -> "R$ 80,00" */
export function formatarMoeda(valor) {
  return formatador.format(Number(valor) || 0)
}

/**
 * Converte o texto digitado ("80,50", "1.250,00", "80.5") em número.
 * Retorna NaN quando o texto não representa um valor válido.
 */
export function lerValor(texto) {
  let t = String(texto ?? '').trim().replace(/^R\$\s*/, '')
  if (!t) return NaN
  if (t.includes(',')) t = t.replace(/\./g, '').replace(',', '.')
  const n = Number(t)
  return Number.isFinite(n) ? n : NaN
}

/** Arredonda para centavos evitando erros como 0.1 * 3 = 0.30000000000000004. */
export function arredondar(valor) {
  return Math.round((Number(valor) + Number.EPSILON) * 100) / 100
}
