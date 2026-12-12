import { ActivityIndicator, Text, Pressable, View, KeyboardAvoidingView, Platform } from 'react-native'
import React, { useState } from 'react'
import { SafeAreaView } from 'react-native-safe-area-context';
import { useNavigation } from '@react-navigation/native'

import { request } from '../api/client'
import { ingestVideo } from '../api/chat'
import { getToken } from '../api/storage'
import { useAuth } from '../context/AuthContext'
import UploadURL from "../components/UploadURL"
import ChatBox from "../components/ChatBox"

const Chat = () => {
  const navigation = useNavigation()
  const { signOut } = useAuth()
  const [loggingOut, setLoggingOut] = useState(false)
  const [phase, setPhase] = useState('url')
  const [videoId, setVideoId] = useState(null)
  const [ingestError, setIngestError] = useState(null)

  const handleIngest = async (url) => {
    setIngestError(null)
    setPhase('loading')

    try {
      const token = await getToken()
      const result = await ingestVideo(url, token)
      setVideoId(result.video_id)
      setPhase('chat')
    } catch (e) {
      if (e.status === 401) setIngestError('Session expired. Log in again.')
      else if (e.status === 502) setIngestError('Could not ingest that video.')
      else setIngestError('Could not reach the server.')
      setPhase('url')
    }
  }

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
    <KeyboardAvoidingView
      style={{ flex: 1 }}
      behavior={Platform.OS === 'ios' ? 'height' : undefined}
      keyboardVerticalOffset={0}
    >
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

          {phase === 'url' ? (
            <UploadURL onSubmit={handleIngest} error={ingestError} />
          ) : null}

          {phase === 'loading' ? (
            <View className='flex-1 items-center justify-center'>
              <ActivityIndicator size='large' />
              <Text className='mt-4 text-sm text-neutral-500 dark:text-neutral-400'>
                Getting your video ready...
              </Text>
            </View>
          ) : null}

          {phase === 'chat' ? <ChatBox videoId={videoId} /> : null}
        </View>
      </SafeAreaView>
    </KeyboardAvoidingView>
  )
}

export default Chat
