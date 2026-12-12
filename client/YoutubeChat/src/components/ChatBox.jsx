import React, { useEffect, useRef, useState } from 'react'
import { FlatList, Pressable, Text, TextInput, View } from 'react-native'

import { sendMessage } from '../api/chat'
import { getToken } from '../api/storage'

let nextId = 0
const makeId = () => {
  nextId += 1
  return String(nextId)
}

const ChatBox = ({ videoId }) => {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [sending, setSending] = useState(false)
  const [error, setError] = useState(null)
  const listRef = useRef(null)

  useEffect(() => {
    listRef.current?.scrollToEnd({ animated: true })
  }, [messages, sending])

  const handleSend = async () => {
    const msg = input.trim()
    if (!msg || sending) return

    setMessages((current) => [...current, { id: makeId(), role: 'user', text: msg }])
    setInput('')
    setError(null)
    setSending(true)

    try {
      const token = await getToken()
      const result = await sendMessage(msg, videoId, token)
      setMessages((current) => [...current, {
        id: makeId(),
        role: 'assistant',
        text: result.answer || '',
        sources: result.sources || [],
      }])
    } catch (e) {
      if (e.status === 404) setError('Ingest a video first.')
      else if (e.status === 401) setError('Session expired. Log in again.')
      else setError('Could not reach the server.')
    } finally {
      setSending(false)
    }
  }

  const renderItem = ({ item }) => (
    <View className={`mb-4 ${item.role === 'user' ? 'items-end' : 'items-start'}`}>
      <View className={`max-w-[80%] rounded-lg px-4 py-3 ${item.role === 'user' ? 'bg-neutral-900 dark:bg-neutral-100' : 'border-2 border-neutral-200 bg-white dark:border-neutral-700 dark:bg-neutral-900'}`}>
        <Text className={`text-base leading-6 ${item.role === 'user' ? 'text-white dark:text-neutral-900' : 'text-neutral-900 dark:text-neutral-100'}`}>
          {item.text}
        </Text>
      </View>
      {item.sources?.length ? (
        <Text
          className='mt-1 text-xs text-neutral-500 dark:text-neutral-400'
          maxFontSizeMultiplier={1.3}
        >
          sources: {item.sources.map((source) => `${Number(source.start).toFixed(1)}s`).join(', ')}
        </Text>
      ) : null}
    </View>
  )

  return (
    <View className='flex-1 min-h-0 pt-2'>
      <FlatList
        ref={listRef}
        data={messages}
        keyExtractor={(item) => item.id}
        renderItem={renderItem}
        style={{ flex: 1 }}
        keyboardShouldPersistTaps='handled'
        keyboardDismissMode='on-drag'
        contentContainerStyle={{ flexGrow: 1, paddingBottom: 12 }}
        ListEmptyComponent={
          <View className='flex-1 items-center justify-center px-5'>
            <Text className='text-center text-sm text-neutral-500 dark:text-neutral-400'>
              Ask something about the video.
            </Text>
          </View>
        }
        ListFooterComponent={sending ? (
          <Text className='mb-2 text-sm text-neutral-500 dark:text-neutral-400'>Thinking...</Text>
        ) : null}
      />

      {error ? (
        <Text accessibilityRole='alert' className='mb-2 text-sm text-red-600 dark:text-red-400'>
          {error}
        </Text>
      ) : null}

      <View className='flex-row items-end gap-2 pb-4 shrink-0'>
        <TextInput
          className='min-h-12 max-h-32 flex-1 rounded-lg border-2 border-neutral-200 bg-white px-4 py-3 text-base text-neutral-900 dark:border-neutral-700 dark:bg-neutral-900 dark:text-neutral-100'
          placeholder='Ask about this video'
          value={input}
          onChangeText={(text) => {
            setInput(text)
            setError(null)
          }}
          multiline
          returnKeyType='send'
          onSubmitEditing={handleSend}
          editable={!sending}
        />
        <Pressable
          accessibilityRole='button'
          accessibilityLabel='Send message'
          className='h-12 items-center justify-center rounded-lg bg-neutral-900 px-5 dark:bg-neutral-100'
          disabled={sending}
          onPress={handleSend}
        >
          <Text className='text-base font-semibold text-white dark:text-neutral-900' maxFontSizeMultiplier={1.3}>
            {sending ? 'Sending' : 'Send'}
          </Text>
        </Pressable>
      </View>
    </View>
  )
}

export default ChatBox
