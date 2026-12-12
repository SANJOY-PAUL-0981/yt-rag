import * as Keychain from 'react-native-keychain';

const SERVICE = 'youtubechat.session';

export const saveToken = (token) =>
  Keychain.setGenericPassword('access_token', token, { service: SERVICE });

export const getToken = async () => {
  const credentials = await Keychain.getGenericPassword({ service: SERVICE });
  return credentials ? credentials.password : null;
};

export const clearToken = () =>
  Keychain.resetGenericPassword({ service: SERVICE });
