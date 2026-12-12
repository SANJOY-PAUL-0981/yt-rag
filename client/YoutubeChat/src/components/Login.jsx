import { View, Text, TextInput, Pressable } from 'react-native'
import React from 'react'

const Login = () => {
  return (
    <View>
      <Text>Welcome Back</Text>
      <Text>Login to continue using your account</Text>

      <View>
        <View>
          <Text>Email</Text>
          <TextInput
            placeholder='abc@gmail.com'
            className='border-2' />
        </View>

        <View>
          <Text>Password</Text>
          <TextInput
            placeholder='********'
            className='border-2' />
        </View>

        <Pressable>
          <Text>LogIn</Text>
        </Pressable>
      </View>
    </View>
  )
}

export default Login