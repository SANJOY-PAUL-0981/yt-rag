import { View, Text, TextInput, Pressable } from 'react-native'
import React from 'react'
import { useState } from 'react'
import { useAuth } from "../context/AuthContext"
import { useNavigation } from '@react-navigation/native'
import { signup } from '../api/auth'

const Signup = () => {
  const navigation = useNavigation()
  const { signIn } = useAuth()
  const [values, setValues] = useState({ email: '', password: '' })
  const [errors, setErrors] = useState({})
  const [submitting, setSubmitting] = useState(false)

  const setField = (field) => (text) => {
    setValues((current) => ({ ...current, [field]: text }))
    setErrors((current) => ({ ...current, [field]: undefined }))
  }

  const handleSubmit = async () => {
    const nextErrors = {}

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(values.email.trim())) {
      nextErrors.email = 'Enter a valid email address.'
    }
    if (values.password.length < 8) {
      nextErrors.password = 'Use at least 8 characters.'
    }

    setErrors(nextErrors)
    if (Object.keys(nextErrors).length > 0 || submitting) return;
    setSubmitting(true)

    try {
      const data = await signup(values)
      await signIn(data)
      navigation.replace('Chat')
    } catch (error) {
      if (error.status === 401) {
        setErrors((c) => ({ ...c, password: 'Invalid email or password.' }))
      } else if (error.status === 422) {
        const field = error.data?.detail?.[0]?.loc?.includes('password') ? 'password' : 'email'
        setErrors((c) => ({ ...c, [field]: error.message }))
      } else {
        setErrors((c) => ({ ...c, email: 'Could not reach the server.' }))
      }
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <View>
      <Text className='text-2xl font-semibold text-neutral-900 dark:text-neutral-100'>SignUp</Text>
      <Text className='mt-2 text-sm text-neutral-500 dark:text-neutral-400'>Create your account to get started!</Text>

      <View className='mt-10'>
        <View className='mb-6'>
          <Text className='mb-2 text-sm text-neutral-600 dark:text-neutral-400'>Email</Text>
          <TextInput
            placeholder='abc@gmail.com'
            className='h-12 rounded-lg border-2 border-neutral-200 bg-white px-4 text-base text-neutral-900 dark:border-neutral-700 dark:bg-neutral-900 dark:text-neutral-100'
            value={values.email}
            onChangeText={setField('email')}
          />
          {errors.email ? (
            <Text className='mt-2 text-sm text-red-600 dark:text-red-400'>{errors.email}</Text>
          ) : null}
        </View>

        <View className='mb-6'>
          <Text className='mb-2 text-sm text-neutral-600 dark:text-neutral-400'>Password</Text>
          <TextInput
            placeholder='********'
            className='h-12 rounded-lg border-2 border-neutral-200 bg-white px-4 text-base text-neutral-900 dark:border-neutral-700 dark:bg-neutral-900 dark:text-neutral-100'
            value={values.password}
            onChangeText={setField('password')}
          />
          {errors.password ? (
            <Text className='mt-2 text-sm text-red-600 dark:text-red-400'>{errors.password}</Text>
          ) : null}
        </View>

        <Pressable className='mt-2 h-12 items-center justify-center rounded-lg bg-neutral-900 dark:bg-neutral-100'
          disabled={submitting}
          onPress={handleSubmit}>
          <Text className='text-base font-semibold text-white dark:text-neutral-900'>SignUp</Text>
        </Pressable>
      </View>
    </View>
  )
}

export default Signup
