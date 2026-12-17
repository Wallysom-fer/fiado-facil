import { useState } from 'react'
import Alerta from '../components/Alerta'
import Link from '../components/Link'
import Logo from '../components/Logo'
import { useAuth } from '../hooks/useAuth'

export default function Login() {
  const { entrar } = useAuth()
  const [email, setEmail] = useState('')
  const [senha, setSenha] = useState('')
  const [mostrar, setMostrar] = useState(false)
  const [erro, setErro] = useState('')
  const [enviando, setEnviando] = useState(false)

  async function enviar(e) {
    e.preventDefault()
    if (!email.trim() || !senha) return setErro('Informe o e-mail e a senha.')
    setEnviando(true)
    setErro('')
    try {
      await entrar(email.trim(), senha)
    } catch (err) {
      setErro(err.message)
      setEnviando(false)
    }
  }

  return (
    <div className="auth-fundo">
      <form className="auth-cartao" onSubmit={enviar} noValidate>
        <div className="auth-logo">
          <Logo />
        </div>
        <p className="auth-subtitulo">Entre para organizar as vendas do seu negócio</p>

        <div className="campo">
          <label htmlFor="email">E-mail</label>
          <input
            id="email"
            type="email"
            autoComplete="email"
            placeholder="seu@email.com"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            autoFocus
          />
        </div>

        <div className="campo">
          <label htmlFor="senha">Senha</label>
          <div className="campo-senha">
            <input
              id="senha"
              type={mostrar ? 'text' : 'password'}
              autoComplete="current-password"
              placeholder="Digite sua senha"
              value={senha}
              onChange={(e) => setSenha(e.target.value)}
            />
            <button
              type="button"
              className="btn btn-neutro"
              onClick={() => setMostrar((m) => !m)}
              aria-pressed={mostrar}
            >
              {mostrar ? 'Ocultar' : 'Mostrar'}
            </button>
          </div>
        </div>

        <Alerta>{erro}</Alerta>

        <button type="submit" className="btn btn-primario btn-bloco" disabled={enviando}>
          {enviando ? 'Entrando…' : 'Entrar'}
        </button>
        <p className="auth-rodape">
          Ainda não tem conta? <Link para="/cadastro">Cadastre-se</Link>
        </p>
      </form>
    </div>
  )
}
