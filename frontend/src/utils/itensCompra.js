import { arredondar, lerValor } from './formatarMoeda'

let contador = 0

/** Linha em branco do formulário de itens (valores como texto digitado). */
export function novoItem() {
  contador += 1
  return { chave: contador, descricao: '', quantidade: '1', valor: '' }
}

export function subtotalItem(item) {
  const qtd = Number(item.quantidade)
  const valor = lerValor(item.valor)
  if (!Number.isInteger(qtd) || qtd <= 0 || !(valor > 0)) return 0
  return arredondar(qtd * valor)
}

export function totalItens(itens) {
  return arredondar(itens.reduce((soma, i) => soma + subtotalItem(i), 0))
}

/** Valida os itens (RN03–RN05) e devolve o payload da API ou uma mensagem de erro. */
export function prepararItens(itens) {
  if (itens.length === 0) return { erro: 'Adicione pelo menos um item à compra.' }
  const payload = []
  for (const [i, item] of itens.entries()) {
    const n = i + 1
    const qtd = Number(item.quantidade)
    const valor = lerValor(item.valor)
    if (!item.descricao.trim()) return { erro: `Informe a descrição do item ${n}.` }
    if (!Number.isInteger(qtd) || qtd <= 0)
      return { erro: `A quantidade do item ${n} deve ser um número inteiro maior que zero.` }
    if (!(valor > 0)) return { erro: `O valor do item ${n} deve ser maior que zero.` }
    payload.push({ descricao: item.descricao.trim(), quantidade: qtd, valor_unitario: valor })
  }
  return { itens: payload }
}
