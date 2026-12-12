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
    <SafeAreaView style={{ flex: 1 }}>

      {
        authFormState == "login" ?
          <View className='flex-1 bg-white dark:bg-neutral-950 px-5 pt-16'>
            <Login />

            <Text className='mt-8 text-sm text-neutral-500 dark:text-neutral-400'>
              Don't have an account?{' '}
              <Text
                className='font-semibold text-blue-600 dark:text-blue-400'
                onPress={handleAuthState}
              >
                Sign up
              </Text>
            </Text>
          </View>
          :
          <View className='flex-1 bg-white dark:bg-neutral-950 px-5 pt-16'>
            <Signup />

            <Text className='mt-8 text-sm text-neutral-500 dark:text-neutral-400'>
              Already have an account?{' '}
              <Text
                className='font-semibold text-blue-600 dark:text-blue-400'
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
