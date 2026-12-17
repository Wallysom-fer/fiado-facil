export default function Logo({ tema = 'escuro' }) {
  return (
    <span className={`logo logo-${tema}`}>
      <svg viewBox="0 0 32 32" width="34" height="34" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
        <path d="M3 5h4l3 14h14l2.5-9H8" />
        <circle cx="12" cy="25" r="1.8" fill="currentColor" />
        <circle cx="23" cy="25" r="1.8" fill="currentColor" />
      </svg>
      <span className="logo-texto">
        Fiado<span className="logo-destaque">Fácil</span>
      </span>
    </span>
  )
}
