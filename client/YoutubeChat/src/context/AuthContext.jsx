import React, { createContext, useContext, useEffect, useState } from 'react';

import { me } from '../api/auth';
import { clearToken, getToken, saveToken } from '../api/storage';

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [ready, setReady] = useState(false);

  useEffect(() => {
    let cancelled = false;

    const restore = async () => {
      try {
        const token = await getToken();
        if (token) {
          try {
            const profile = await me(token);
            if (!cancelled) setUser(profile);
          } catch {
            await clearToken();
          }
        }
      } catch {
        // Keychain unavailable: treat as signed out.
      } finally {
        if (!cancelled) setReady(true);
      }
    };

    restore();
    return () => {
      cancelled = true;
    };
  }, []);

  const signIn = async (data) => {
    await saveToken(data.access_token);
    setUser(data.user);
  };

  const signOut = async () => {
    await clearToken();
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, ready, signIn, signOut }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => useContext(AuthContext);
