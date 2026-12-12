export const API_BASE = __DEV__ ? 'http://10.0.2.2:8000' : 'https://your-api';

export async function request(path, { method = 'GET', body, token } = {}) {
    const res = await fetch(`${API_BASE}${path}`, {
        method,
        headers: {
            'Content-Type': 'application/json',
            ...(token ? { Authorization: `Bearer ${token}` } : {})
        },
        ...(body ? { body: JSON.stringify(body) } : {})
    })

    const data = await res.json().catch(() => null)

    if (!res.ok) {
        const message = Array.isArray(data?.detail)
            ? data.detail.map((d) => d.msg).join(' ') || `Request failed (${res.status})`
            : data?.detail || `Request failed (${res.status})`;
        const error = new Error(message);
        error.status = res.status;
        error.data = data;
        throw error;
    }
    return data;
}