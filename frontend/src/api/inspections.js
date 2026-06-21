import { request } from './http'

export function listInspections() {
  return request('/api/v1/inspections')
}
