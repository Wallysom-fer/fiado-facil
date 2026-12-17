import { useState } from 'react'
import Alerta from '../components/Alerta'
import Link from '../components/Link'
import Logo from '../components/Logo'
import { useAuth } from '../hooks/useAuth'
import { authService } from '../services/authService'

export default function Cadastro() {
  const { entrar } = useAuth()
  const [nome, setNome] = useState('')
  const [email, setEmail] = useState('')
  const [senha, setSenha] = useState('')
  const [confirmacao, setConfirmacao] = useState('')
  const [erro, setErro] = useState('')
  const [enviando, setEnviando] = useState(false)

  async function enviar(e) {
    e.preventDefault()
    if (!nome.trim() || !email.trim()) return setErro('Informe o nome e o e-mail.')
    if (senha.length < 6) return setErro('A senha deve ter pelo menos 6 caracteres.')
    if (senha !== confirmacao) return setErro('As senhas não conferem.')

    setEnviando(true)
    setErro('')
    try {
      await authService.cadastrar(nome.trim(), email.trim(), senha)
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
        <p className="auth-subtitulo">Crie sua conta para controlar seus fiados</p>

        <div className="campo">
          <label htmlFor="nome">Nome</label>
          <input id="nome" autoComplete="name" value={nome} onChange={(e) => setNome(e.target.value)} maxLength={100} autoFocus />
        </div>
        <div className="campo">
          <label htmlFor="email">E-mail</label>
          <input id="email" type="email" autoComplete="email" placeholder="seu@email.com" value={email} onChange={(e) => setEmail(e.target.value)} />
        </div>
        <div className="campo">
          <label htmlFor="senha">Senha</label>
          <input id="senha" type="password" autoComplete="new-password" placeholder="Mínimo de 6 caracteres" value={senha} onChange={(e) => setSenha(e.target.value)} />
        </div>
        <div className="campo">
          <label htmlFor="confirmacao">Confirmar senha</label>
          <input id="confirmacao" type="password" autoComplete="new-password" value={confirmacao} onChange={(e) => setConfirmacao(e.target.value)} />
        </div>

        <Alerta>{erro}</Alerta>
        <button type="submit" className="btn btn-primario btn-bloco" disabled={enviando}>
          {enviando ? 'Criando conta…' : 'Criar conta'}
        </button>
        <p className="auth-rodape">
          Já tem conta? <Link para="/login">Entrar</Link>
        </p>
      </form>
    </div>
  )
}
