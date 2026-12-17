import { Link as RouterLink } from 'react-router-dom'

/** Atalho para o <Link> do react-router (prop `para` = destino). */
export default function Link({ para, children, ...resto }) {
  return (
    <RouterLink to={para} {...resto}>
      {children}
    </RouterLink>
  )
}
