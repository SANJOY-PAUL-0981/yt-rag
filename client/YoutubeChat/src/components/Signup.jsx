import { View, Text, TextInput, Pressable } from 'react-native'
import React from 'react'

const Signup = () => {
  return (
    <View>
      <Text>SignUp</Text>
      <Text>Create your account to get started!</Text>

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
          <Text>SignUp</Text>
        </Pressable>
      </View>
    </View>
  )
}

export default Signup