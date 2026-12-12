import { View, Text, TextInput, Pressable } from 'react-native';

const UploadURL = () => {
  return (
    <View className='flex-1 items-center justify-center px-5'>
      <View className='w-full max-w-sm'>
        <Text className='text-2xl font-semibold text-neutral-900 dark:text-neutral-100'>Paste Video URL</Text>
        <TextInput
          placeholder='Paste youtube video link'
          className='mt-6 h-12 w-full rounded-lg border-2 border-neutral-200 bg-white px-4 text-base text-neutral-900 dark:border-neutral-700 dark:bg-neutral-900 dark:text-neutral-100'
        />
        <Pressable className='mt-4 h-12 w-full items-center justify-center rounded-lg bg-neutral-900 dark:bg-neutral-100'>
          <Text className='text-base font-semibold text-white dark:text-neutral-900'>Chat</Text>
        </Pressable>
      </View>
    </View>
  );
};

export default UploadURL;
