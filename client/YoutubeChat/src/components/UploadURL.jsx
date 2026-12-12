import { View, Text, TextInput, Pressable } from 'react-native';
import React, { useState } from 'react';

const UploadURL = ({ onSubmit, error }) => {
  const [url, setUrl] = useState('');
  const [localError, setLocalError] = useState(null);

  const handleSubmit = () => {
    if (!url.trim()) {
      setLocalError('Paste a YouTube link first.');
      return;
    }
    setLocalError(null);
    onSubmit?.(url.trim());
  };

  return (
    <View className='flex-1 items-center justify-center px-5'>
      <View className='w-full max-w-sm'>
        <Text className='text-2xl font-semibold text-neutral-900 dark:text-neutral-100' maxFontSizeMultiplier={1.3}>
          Paste Video URL
        </Text>
        <TextInput
          placeholder='Paste youtube video link'
          className='mt-6 h-12 w-full rounded-lg border-2 border-neutral-200 bg-white px-4 text-base text-neutral-900 dark:border-neutral-700 dark:bg-neutral-900 dark:text-neutral-100'
          value={url}
          onChangeText={(text) => {
            setUrl(text);
            setLocalError(null);
          }}
          autoCapitalize='none'
          autoCorrect={false}
          keyboardType='url'
          returnKeyType='done'
          onSubmitEditing={handleSubmit}
        />
        <Pressable
          className='mt-4 h-12 w-full items-center justify-center rounded-lg bg-neutral-900 dark:bg-neutral-100'
          onPress={handleSubmit}
        >
          <Text className='text-base font-semibold text-white dark:text-neutral-900' maxFontSizeMultiplier={1.3}>
            Chat
          </Text>
        </Pressable>
        {error || localError ? (
          <Text accessibilityRole='alert' className='mt-2 text-sm text-red-600 dark:text-red-400'>
            {error || localError}
          </Text>
        ) : null}
      </View>
    </View>
  );
};

export default UploadURL;
