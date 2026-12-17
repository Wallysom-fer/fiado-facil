/** "2026-11-05T10:00:00" -> "05/11/2026" (sem converter fuso horário). */
export function formatarData(iso) {
  if (!iso) return ''
  const [ano, mes, dia] = String(iso).slice(0, 10).split('-')
  return `${dia}/${mes}/${ano}`
}

/** Data de hoje no formato aceito por <input type="date"> (AAAA-MM-DD). */
export function hojeISO() {
  const d = new Date()
  const mes = String(d.getMonth() + 1).padStart(2, '0')
  const dia = String(d.getDate()).padStart(2, '0')
  return `${d.getFullYear()}-${mes}-${dia}`
}
