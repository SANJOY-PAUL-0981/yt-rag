import { View, Text } from 'react-native'
import React from 'react'
import { SafeAreaView } from 'react-native-safe-area-context';
import { useState } from 'react';

import Signup from "../components/Signup"
import Login from "../components/Login"

const Auth = () => {
  const [authFormState, useAuthFormState] = useState("login")

  const handleAuthState = () => {
    if (authFormState == "login") {
      useAuthFormState("signup")
    }else{
      useAuthFormState("login")
    }
  }

  return (
    <SafeAreaView>

      {
        authFormState == "login" ?
          <View>
            <Login />

            <Text>
              Don't have an account?{' '}
              <Text
                style={{ color: 'blue' }}
                onPress={handleAuthState}
              >
                Sign up
              </Text>
            </Text>
          </View>
          :
          <View>
            <Signup />

            <Text>
              Already have an account?{' '}
              <Text
                style={{ color: 'blue' }}
                onPress={handleAuthState}
              >
                LogIn
              </Text>
            </Text>
          </View>
      }
    </SafeAreaView>
  )
}

export default Auth