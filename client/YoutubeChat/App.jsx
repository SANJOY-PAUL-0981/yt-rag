import './global.css';
import React from 'react';
import { SafeAreaProvider } from 'react-native-safe-area-context';

import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { NavigationContainer } from '@react-navigation/native';

import Auth from "./src/screens/Auth"
import Chat from "./src/screens/Chat"
import { AuthProvider, useAuth } from "./src/context/AuthContext"

const Stack = createNativeStackNavigator();

const StackNavigator = () => {
  const { user, ready } = useAuth()

  if (!ready) return null

  return (
    <Stack.Navigator initialRouteName={user ? 'Chat' : 'Auth'}>
      <Stack.Screen
        name="Auth"
        component={Auth}
        options={{headerShown: false}} />

      <Stack.Screen
        name="Chat"
        component={Chat}
        options={{headerShown: false}} />
    </Stack.Navigator>
  );
}



const App = () => {
  return (
    <SafeAreaProvider>
      <AuthProvider>
        <NavigationContainer>
          <StackNavigator />
        </NavigationContainer>
      </AuthProvider>
    </SafeAreaProvider>
  );
};

export default App;
