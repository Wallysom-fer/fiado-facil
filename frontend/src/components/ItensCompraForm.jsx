import { formatarMoeda } from '../utils/formatarMoeda'
import { novoItem, subtotalItem, totalItens } from '../utils/itensCompra'

export default function ItensCompraForm({ itens, onChange }) {
  const alterar = (chave, campo, valor) =>
    onChange(itens.map((i) => (i.chave === chave ? { ...i, [campo]: valor } : i)))
  const remover = (chave) => onChange(itens.filter((i) => i.chave !== chave))

  return (
    <fieldset className="itens">
      <legend>Produtos</legend>

      {itens.map((item, indice) => (
        <div className="item-linha" key={item.chave}>
          <div className="campo item-descricao">
            <label htmlFor={`desc-${item.chave}`}>{indice === 0 ? 'Produto' : `Produto ${indice + 1}`}</label>
            <input
              id={`desc-${item.chave}`}
              value={item.descricao}
              placeholder="Ex: Leite e Pão"
              maxLength={150}
              onChange={(e) => alterar(item.chave, 'descricao', e.target.value)}
            />
          </div>
          <div className="campo item-qtd">
            <label htmlFor={`qtd-${item.chave}`}>Qtd.</label>
            <input
              id={`qtd-${item.chave}`}
              type="number"
              min="1"
              step="1"
              inputMode="numeric"
              value={item.quantidade}
              onChange={(e) => alterar(item.chave, 'quantidade', e.target.value)}
            />
          </div>
          <div className="campo item-valor">
            <label htmlFor={`val-${item.chave}`}>Valor unit. (R$)</label>
            <input
              id={`val-${item.chave}`}
              inputMode="decimal"
              value={item.valor}
              placeholder="80,00"
              onChange={(e) => alterar(item.chave, 'valor', e.target.value)}
            />
          </div>
          <div className="item-subtotal">
            <span>Subtotal</span>
            <strong>{formatarMoeda(subtotalItem(item))}</strong>
          </div>
          <button
            type="button"
            className="btn btn-neutro btn-pequeno item-remover"
            onClick={() => remover(item.chave)}
            disabled={itens.length === 1}
            aria-label={`Remover produto ${indice + 1}`}
          >
            ✕
          </button>
        </div>
      ))}

      <div className="itens-rodape">
        <button type="button" className="btn btn-claro btn-pequeno" onClick={() => onChange([...itens, novoItem()])}>
          + Adicionar produto
        </button>
        <p className="itens-total">
          Total da compra: <strong>{formatarMoeda(totalItens(itens))}</strong>
        </p>
      </div>
    </fieldset>
  )
}