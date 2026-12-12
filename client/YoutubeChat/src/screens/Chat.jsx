import { Text, Pressable, View } from 'react-native'
import React, { useState } from 'react'
import { SafeAreaView } from 'react-native-safe-area-context';
import { useNavigation } from '@react-navigation/native'

import { request } from '../api/client'
import { getToken } from '../api/storage'
import { useAuth } from '../context/AuthContext'
import UploadURL from "../components/UploadURL"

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
        <View className='flex-row items-center justify-end'>
          <Pressable
            className='h-11 items-center justify-center rounded-lg border-2 border-neutral-200 bg-white px-4 dark:border-neutral-700 dark:bg-neutral-900'
            disabled={loggingOut}
            onPress={handleLogout}
          >
            <Text className='text-sm font-semibold text-neutral-900 dark:text-neutral-100'>
              {loggingOut ? 'Logging out' : 'Log out'}
            </Text>
          </Pressable>
        </View>

        <UploadURL />
      </View>
    </SafeAreaView>
  )
}

export default Chat
