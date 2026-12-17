import { useCallback, useEffect, useMemo, useState } from 'react'
import { AuthContext } from '../hooks/useAuth'
import { CHAVE_TOKEN, definirAoSessaoExpirar } from '../services/api'
import { authService } from '../services/authService'

const CHAVE_USUARIO = 'fiadofacil.usuario'

function lerSessao() {
  try {
    const token = localStorage.getItem(CHAVE_TOKEN)
    const usuario = JSON.parse(localStorage.getItem(CHAVE_USUARIO) || 'null')
    return token && usuario ? usuario : null
  } catch {
    return null
  }
}

function limparSessao() {
  try {
    localStorage.removeItem(CHAVE_TOKEN)
    localStorage.removeItem(CHAVE_USUARIO)
  } catch {
    /* armazenamento indisponível: nada a limpar */
  }
}

export function AuthProvider({ children }) {
  const [usuario, setUsuario] = useState(lerSessao)

  const sair = useCallback(() => {
    limparSessao()
    setUsuario(null)
  }, [])

  const entrar = useCallback(async (email, senha) => {
    const resposta = await authService.entrar(email, senha)
    try {
      localStorage.setItem(CHAVE_TOKEN, resposta.access_token)
      localStorage.setItem(CHAVE_USUARIO, JSON.stringify(resposta.usuario))
    } catch {
      /* sem armazenamento: a sessão dura até recarregar a página */
    }
    setUsuario(resposta.usuario)
  }, [])

  // Token expirado/inválido em qualquer chamada → volta para o login.
  useEffect(() => {
    definirAoSessaoExpirar(sair)
  }, [sair])

  const valor = useMemo(
    () => ({ usuario, autenticado: Boolean(usuario), entrar, sair }),
    [usuario, entrar, sair],
  )
  return <AuthContext.Provider value={valor}>{children}</AuthContext.Provider>
}