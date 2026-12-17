import { api } from './api'

export const dashboardService = {
  obter: () => api('/dashboard'),
}
