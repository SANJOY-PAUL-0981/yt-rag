import { Text, Pressable, View } from 'react-native'
import React, { useState } from 'react'
import { SafeAreaView } from 'react-native-safe-area-context';
import { useNavigation } from '@react-navigation/native'

import { request } from '../api/client'
import { getToken } from '../api/storage'
import { useAuth } from '../context/AuthContext'

const Chat = () => {
  const navigation = useNavigation()
  const { user, signOut } = useAuth()
  const [loggingOut, setLoggingOut] = useState(false)

  const handleLogout = async () => {
    if (loggingOut) return
    setLoggingOut(true)

    try {
      const token = await getToken()
      if (token) {
        await request('/auth/logout', { method: 'POST', token })
      }
    } catch {
      // Clear the local session anyway so the flow stays testable offline.
    } finally {
      await signOut()
      navigation.replace('Auth')
    }
  }

  return (
    <SafeAreaView style={{ flex: 1 }}>
      <View className='flex-1 bg-white dark:bg-neutral-950 px-5 pt-16'>
        <Text className='text-2xl font-semibold text-neutral-900 dark:text-neutral-100'>Chat</Text>
        <Text className='mt-2 text-sm text-neutral-500 dark:text-neutral-400'>
          Signed in as {user?.email ?? 'unknown'}
        </Text>

        <Pressable
          className='mt-10 h-12 items-center justify-center rounded-lg border-2 border-neutral-200 bg-white dark:border-neutral-700 dark:bg-neutral-900'
          disabled={loggingOut}
          onPress={handleLogout}
        >
          <Text className='text-base font-semibold text-neutral-900 dark:text-neutral-100'>
            {loggingOut ? 'Logging out' : 'Log out'}
          </Text>
        </Pressable>
      </View>
    </SafeAreaView>
  )
}

export default Chat
