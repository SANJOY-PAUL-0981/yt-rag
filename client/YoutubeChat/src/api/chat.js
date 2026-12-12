import { request } from './client';

export const ingestVideo = (url, token) =>
  request('/ingest_video', { method: 'POST', body: { url }, token });

export const sendMessage = (msg, videoId, token) =>
  request('/send', {
    method: 'POST',
    body: { msg, ...(videoId ? { video_id: videoId } : {}) },
    token,
  });
