import { api } from './api'

export const authService = {
  entrar: (email, senha) =>
    api('/auth/login', { metodo: 'POST', corpo: { email, senha }, publica: true }),
  cadastrar: (nome, email, senha) =>
    api('/auth/cadastro', { metodo: 'POST', corpo: { nome, email, senha }, publica: true }),
}
