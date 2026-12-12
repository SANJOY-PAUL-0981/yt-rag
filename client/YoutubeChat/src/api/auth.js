import { request } from './client';

export const signup = (values) =>
  request('/auth/signup', { method: 'POST', body: values });

export const login = (values) =>
  request('/auth/login', { method: 'POST', body: values });

export const me = (token) => request('/auth/me', { token });
