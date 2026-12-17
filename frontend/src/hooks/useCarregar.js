import { useCallback, useEffect, useRef, useState } from 'react'

/**
 * Carrega dados assíncronos. `buscar` retorna uma Promise; a busca é refeita
 * quando `chave` muda ou quando `recarregar()` é chamado.
 *
 * Enquanto uma nova `chave` carrega, os dados da chave anterior são descartados
 * (evita exibir dados de outro registro) — a menos que `manter` seja true.
 */
export function useCarregar(buscar, chave = '', { manter = false } = {}) {
  const [estado, setEstado] = useState({ dados: null, erro: '', carregando: true, chave: null })
  const [versao, setVersao] = useState(0)
  const buscarRef = useRef(buscar)

  useEffect(() => {
    buscarRef.current = buscar
  })

  useEffect(() => {
    let cancelado = false
    buscarRef
      .current()
      .then((dados) => {
        if (!cancelado) setEstado({ dados, erro: '', carregando: false, chave })
      })
      .catch((e) => {
        if (!cancelado) setEstado({ dados: null, erro: e.message, carregando: false, chave })
      })
    return () => {
      cancelado = true
    }
  }, [chave, versao])

  const recarregar = useCallback(() => {
    setEstado((e) => ({ ...e, carregando: true }))
    setVersao((v) => v + 1)
  }, [])

  const atual = estado.chave === chave
  return {
    dados: atual || manter ? estado.dados : null,
    erro: atual ? estado.erro : '',
    carregando: !atual || estado.carregando,
    recarregar,
  }
}